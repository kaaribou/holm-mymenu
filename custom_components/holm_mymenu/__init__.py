"""HOLM My Menu — recettes, ingrédients, menus de la semaine et liste de courses."""
from __future__ import annotations

import hashlib
import hmac
import logging
import os
import re
import secrets
import shutil

from aiohttp import web

from homeassistant.components.frontend import add_extra_js_url
from homeassistant.components.http import KEY_AUTHENTICATED, HomeAssistantView, StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import CARD_URL, CONF_SERVINGS, DOMAIN, MEDIA_DIR, MEDIA_OLD_DIR, MEDIA_PATH, MEDIA_TOKEN_PARAM, STATIC_PATH, VERSION
from .reminders import ReminderManager
from .store import MenuStore
from .websocket import async_register
from .telegram_sync import TelegramShoppingSync, register_shopping_services

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    store = MenuStore(hass, int(entry.options.get(CONF_SERVINGS, 4)))
    await store.async_load()
    store.data.setdefault("reminders", [])
    first = DOMAIN not in hass.data
    token = (hass.data.get(DOMAIN) or {}).get("media_token") or secrets.token_urlsafe(24)
    hass.data[DOMAIN] = {"store": store, "options": dict(entry.options), "media_token": token}
    # Rappels et synchro Telegram : recréés à chaque chargement (un rechargement de
    # l'intégration les arrête dans async_unload_entry, ils doivent donc repartir ici).
    reminders = ReminderManager(hass, store)
    hass.data[DOMAIN]["reminders"] = reminders
    await reminders.async_start()
    telegram_sync = TelegramShoppingSync(hass, store)
    hass.data[DOMAIN]["telegram_sync"] = telegram_sync
    await telegram_sync.async_start()
    if first:
        async_register(hass)
        register_shopping_services(hass)
        # dossier des photos : privé (#20) ; les photos de l'ancien dossier www/holm_mymenu y sont déplacées
        media = hass.config.path(MEDIA_DIR)
        await hass.async_add_executor_job(_move_media, hass.config.path(MEDIA_OLD_DIR), media)
        await hass.http.async_register_static_paths([
            StaticPathConfig(STATIC_PATH, os.path.join(os.path.dirname(__file__), "www"), False),
        ])
        hass.http.register_view(MediaView(media))
        card = os.path.join(os.path.dirname(__file__), "www", "holm-mymenu-card.js")
        digest = await hass.async_add_executor_job(_file_hash, card)
        url = f"{CARD_URL}?v={VERSION}-{digest}"
        if not await _register_resource(hass, url):
            add_extra_js_url(hass, url)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_options_updated))
    return True


def _move_media(old: str, new: str) -> None:
    """Jusqu'à la 1.5.0, les photos étaient dans www/holm_mymenu : lisibles par tous sans connexion (#20)."""
    os.makedirs(new, exist_ok=True)
    if not os.path.isdir(old):
        return
    moved = 0
    for e in os.scandir(old):
        if e.is_file():
            dst = os.path.join(new, e.name)
            try:
                if os.path.exists(dst):
                    os.remove(e.path)
                else:
                    shutil.move(e.path, dst)
                    moved += 1
            except OSError as err:
                _LOGGER.warning("Photo %s non déplacée : %s", e.path, err)
    try:
        if not os.listdir(old):
            os.rmdir(old)
    except OSError:
        pass
    if moved:
        _LOGGER.info("%d photo(s) déplacée(s) de %s vers le dossier privé %s", moved, old, new)


class MediaView(HomeAssistantView):
    """Photos des recettes et ingrédients : utilisateur connecté, adresse signée, ou jeton remis à la carte."""

    url = MEDIA_PATH + "/{name}"
    name = "holm_mymenu:media"
    requires_auth = False   # vérifié ici : la carte affiche les photos en arrière-plan CSS, sans en-tête d'authentification

    def __init__(self, folder: str) -> None:
        self._folder = folder

    async def get(self, request: web.Request, name: str) -> web.StreamResponse:
        hass = request.app["hass"]
        token = (hass.data.get(DOMAIN) or {}).get("media_token") or ""
        given = request.query.get(MEDIA_TOKEN_PARAM, "")
        if not request.get(KEY_AUTHENTICATED) and not (token and given and hmac.compare_digest(given, token)):
            return web.Response(status=401)
        if not re.fullmatch(r"[\w.-]+", name) or name.startswith("."):
            return web.Response(status=404)
        path = os.path.join(self._folder, name)
        if not await hass.async_add_executor_job(os.path.isfile, path):
            return web.Response(status=404)
        return web.FileResponse(path, headers={"Cache-Control": "private, max-age=86400"})


async def _register_resource(hass: HomeAssistant, url: str) -> bool:
    """Déclare la carte comme ressource Lovelace (mode stockage) ; met à jour la version si besoin.

    Une ressource est relue à chaque ouverture du tableau de bord : le navigateur ne peut pas
    garder une ancienne version de la page sans la carte. Renvoie False en mode YAML.
    """
    try:
        data = hass.data.get("lovelace")
        resources = getattr(data, "resources", None) or (data.get("resources") if isinstance(data, dict) else None)
        if resources is None or not hasattr(resources, "async_create_item"):
            return False
        if not getattr(resources, "loaded", True):
            await resources.async_load()
            resources.loaded = True
        mine = [r for r in resources.async_items() if str(r.get("url", "")).split("?")[0] == CARD_URL]
        if not mine:
            await resources.async_create_item({"res_type": "module", "url": url})
        else:
            if mine[0].get("url") != url:
                await resources.async_update_item(mine[0]["id"], {"res_type": "module", "url": url})
            for extra in mine[1:]:
                await resources.async_delete_item(extra["id"])
        return True
    except Exception as err:  # noqa: BLE001 — repli sur add_extra_js_url
        _LOGGER.debug("Ressource Lovelace non enregistrée (%s), chargement par extra_js_url", err)
        return False


def _file_hash(path: str) -> str:
    """Empreinte courte de la carte : le navigateur recharge la carte dès qu'elle change."""
    try:
        with open(path, "rb") as f:
            return hashlib.sha1(f.read()).hexdigest()[:8]
    except OSError:
        return "0"


async def _options_updated(hass: HomeAssistant, entry: ConfigEntry) -> None:
    hass.data[DOMAIN]["options"] = dict(entry.options)
    hass.data[DOMAIN]["store"].servings = int(entry.options.get(CONF_SERVINGS, 4))


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    unloaded = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unloaded and DOMAIN in hass.data:
        reminders = hass.data[DOMAIN].pop("reminders", None)
        if reminders:
            await reminders.async_stop()
        sync = hass.data[DOMAIN].pop("telegram_sync", None)
        if sync:
            await sync.async_stop()
    return unloaded
