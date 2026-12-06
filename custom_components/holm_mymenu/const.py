"""Constantes de HOLM My Menu."""
DOMAIN = "holm_mymenu"
VERSION = "1.6.0"
STORAGE_KEY = "holm_mymenu"
STORAGE_VERSION = 1
SLOTS = ("midi", "soir")
CARD_URL = "/holm_mymenu_static/holm-mymenu-card.js"
STATIC_PATH = "/holm_mymenu_static"
MEDIA_PATH = "/holm_mymenu_media"  # adresse des photos des recettes et ingrédients
# dossier des photos : privé (hors de « www », lisible par tous sans connexion, #20) ;
# servies seulement aux utilisateurs connectés ou avec le jeton de la carte (MEDIA_TOKEN_PARAM)
MEDIA_DIR = ".storage/holm_mymenu_media"
MEDIA_OLD_DIR = "www/holm_mymenu"  # emplacement jusqu'à la 1.5.0
MEDIA_TOKEN_PARAM = "t"
USER_AGENT = "HOLM-MyMenu/1.0 (Home Assistant; https://github.com/kaaribou/holm-mymenu)"
CONF_MEALIE_URL = "mealie_url"
CONF_MEALIE_TOKEN = "mealie_token"
CONF_SERVINGS = "servings"
SIGNAL_UPDATED = "holm_mymenu_updated"

# Rayons pour la liste de courses (ordre d'affichage)
AISLES = [
    ("fruits_legumes", "Fruits & légumes"),
    ("boucherie", "Viandes & poissons"),
    ("cremerie", "Crèmerie & œufs"),
    ("fromage", "Fromages"),
    ("boulangerie", "Boulangerie"),
    ("epicerie", "Épicerie"),
    ("epicerie_sucree", "Épicerie sucrée"),
    ("condiments", "Condiments, épices & herbes"),
    ("surgeles", "Surgelés"),
    ("boissons", "Boissons"),
    ("maison", "Maison & hygiène"),
    ("autre", "Divers"),
]
