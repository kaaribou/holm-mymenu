# 🍽️ HOLM My Menu

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/)
![Version](https://img.shields.io/github/v/release/kaaribou/holm-mymenu)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.8%2B-03a9f4)

🇫🇷 Français · [🇬🇧 English](README.en.md)

**Les menus de la semaine, vos recettes et la liste de courses, directement dans Home Assistant.**

HOLM My Menu est une intégration **Home Assistant** pensée comme un Mealie en plus simple. Vous gardez vos recettes, vous planifiez le midi et le soir, et la liste de courses se fait toute seule. Les recettes viennent de **Marmiton**, de **Jow**, d'un simple lien ou de votre **Mealie**. Les produits viennent d'**Open Food Facts**, avec leur photo et leur fiche complète.

> ✨ **Une seule carte pour tout faire, zéro YAML.** La carte est fournie par l'intégration : aucune ressource Lovelace à ajouter.

![Les recettes](docs/images/apercu.jpg)

![La semaine](docs/images/semaine.jpg)

| Une recette | Un repas | Un produit |
|---|---|---|
| ![Recette](docs/images/recette.jpg) | ![Repas](docs/images/repas.jpg) | ![Produit](docs/images/ingredient.jpg) |

### En bref

- 📅 **Planning de la semaine**, midi et soir :
  - plusieurs recettes, ingrédients et notes dans un même repas (un plat, du pain et un yaourt, par exemple) ;
  - glisser un repas sur un autre pour les échanger, avec Ctrl pour copier ;
  - nombre de personnes réglable repas par repas.
- 📖 **Recettes** :
  - **recherche Marmiton ou Jow**, puis choix du résultat : la recette est importée avec sa photo, ses ingrédients et ses étapes ;
  - import depuis **n'importe quel lien** de recette (tous les sites qui publient le format schema.org) ;
  - import de vos recettes **Mealie**, et export vers Mealie des recettes trouvées ailleurs (Marmiton, lien, PDF, à la main) ;
  - saisie à la main, favoris, portions ajustables ;
  - **dupliquer une recette** pour en faire une version revisitée, sans toucher à l'original.
- 🥫 **Ingrédients reliés à vos recettes** :
  - chaque ligne d'une recette est comprise (« 600 g de bœuf haché » donne 600 g de *Bœuf haché*) et reliée à votre base ;
  - le rayon est deviné automatiquement.
- 🔎 **Open Food Facts** : un produit que vous n'avez pas encore se cherche en tapant 3 lettres. Vous obtenez :
  - la photo du produit, enregistrée sur votre Home Assistant ;
  - la marque et le conditionnement ;
  - le Nutri-Score, l'Éco-Score et NOVA ;
  - les valeurs nutritionnelles, la composition, les allergènes et les labels.
- 🛒 **Liste de courses** :
  - générée pour la semaine choisie **ou entre deux dates** (un week-end prolongé du samedi au mardi, par exemple), avec les quantités mises à l'échelle et additionnées (1 l + 30 cl de lait = 1,3 l) ;
  - rangée par rayon, avec des articles ajoutés à la main et des cases à cocher en magasin ;
  - **envoi par e-mail à plusieurs personnes** grâce au carnet d'adresses, par Telegram et/ou en notification sur les téléphones ; copie ou vidage en un geste ;
  - regroupement des variantes d'ingrédients (œufs, lardons, beurre doux…), catégories personnalisées, exclusions temporaires par semaine et restauration des articles ;
  - liste Telegram interactive avec boutons de validation synchronisés avec Home Assistant.
- 📷 **Photos et code-barre** : photo d'une recette prise avec le téléphone ou choisie dans la galerie ; ajout d'un produit en **scannant son code-barre**.
- 📊 **Statistiques** : recettes les plus planifiées, ingrédients les plus utilisés, repas par semaine, taille de la base.
- 🖼️ **Quatre vues pour la carte** :
  - **Complet** pour tout gérer ;
  - **Menu du jour** et **Semaine** en simple consultation, idéales pour une tablette murale. Un toucher sur un plat ou un produit l'affiche en grand ;
  - **Statistiques**.
- 📆 **Export du planning vers un calendrier Home Assistant**, local ou distant (Google Calendar, CalDAV) : ajout des repas, mise à jour des événements HOLM existants et synchronisation sans doublons.
- 🔔 **Rappels programmables** : courses, menus, préparation des recettes ou message personnalisé ; envoi ponctuel, quotidien ou hebdomadaire par notification Home Assistant, Telegram ou e-mail.
- 📄 **Import de recettes depuis un PDF texte** : lecture locale avec `pypdf`, sans service OCR ni serveur externe. Les PDF scannés sans texte sélectionnable ne sont pas pris en charge.
- 🧩 **Capteurs** pour vos automatisations : menu du midi, menu du soir et prochain repas.


### 🆕 Nouveautés de la 1.6.2

- 🎨 **card-mod et UIX s'appliquent vraiment** ([#22](https://github.com/kaaribou/holm-mymenu/issues/22)) : la carte redessinait entièrement son cadre à chaque mise à jour, ce qui effaçait le style ajouté avec `card_mod:` / `uix:`. Le cadre est maintenant conservé et votre style tient.
- 🗂️ **Choisir les onglets** ([#22](https://github.com/kaaribou/holm-mymenu/issues/22)) : affichez seulement les onglets utiles, et réservez-en certains aux administrateurs (par exemple Rappels et Statistiques). Voir [Choisir les onglets](#choisir-les-onglets).
- 📦 **Installation par le Marketplace** de Home Assistant, et ajout de la carte sur une installation neuve : merci à [@rastafioul](https://github.com/rastafioul) ([#23](https://github.com/kaaribou/holm-mymenu/pull/23)).
- Mise à jour : redémarrez Home Assistant, puis rafraîchissez le navigateur (Ctrl+F5) ; dans l'application mobile, réinitialisez le cache du frontend.

### Nouveautés de la 1.6.1

- 🎨 **card-mod et UIX fonctionnent sur la carte** ([carburant-holm#20](https://github.com/kaaribou/carburant-holm/issues/20)) : les styles ajoutés avec `card_mod:` étaient ignorés, car ces outils ne trouvaient pas la configuration de la carte. Ils la trouvent maintenant.
- Mise à jour : rafraîchissez le navigateur (Ctrl+F5) ; dans l'application mobile, réinitialisez le cache du frontend.

### Nouveautés de la 1.6.0

- 🔒 **Les photos ne sont plus publiques** ([#20](https://github.com/kaaribou/holm-mymenu/issues/20)) : elles étaient rangées dans `www/holm_mymenu/`, donc lisibles par n'importe qui connaissant l'adresse, sans connexion (Spook le signalait). Elles sont maintenant dans le dossier privé `.storage/holm_mymenu_media/` et ne s'affichent qu'aux utilisateurs connectés à Home Assistant. Les photos existantes y sont **déplacées automatiquement** au démarrage, et le dossier `www/holm_mymenu/` est supprimé s'il est vide.
- 🖱️ **Un clic à côté ne ferme plus un formulaire** ([#21](https://github.com/kaaribou/holm-mymenu/issues/21)) : une fenêtre qui contient des champs (modifier un ingrédient, une recette, un article…) ne se ferme plus quand on clique à côté ; on la ferme avec la croix, Annuler ou Enregistrer. Les fenêtres de consultation (fiche d'une recette…) se ferment toujours d'un clic à côté. Et une sélection de texte relâchée hors de la fenêtre ne la ferme plus.
- Mise à jour : **redémarrez Home Assistant**, puis rafraîchissez le navigateur (Ctrl+F5).

### Nouveautés de la 1.5.0

- 🙈 **Carte sans planning** ([#16](https://github.com/kaaribou/holm-mymenu/issues/16)) : décochez **Afficher le planning** (`show_planning: false`) si vous n'utilisez que les **Repas à préparer**. L'onglet Semaine devient **À préparer**, et la liste de courses se génère à partir de ces seuls repas. Rien n'est supprimé : recochez l'option pour retrouver votre planning. Voir [Sans planning](#sans-planning-repas-à-préparer-seulement).
- Mise à jour : **redémarrez Home Assistant**, puis rafraîchissez le navigateur (Ctrl+F5).

![La carte sans planning](docs/images/sans-planning.png)

### Nouveautés de la 1.4.0

- 🍲 **Repas à préparer** ([#16](https://github.com/kaaribou/holm-mymenu/issues/16)) : une liste de plats prévus pour les prochains jours, **sans jour ni créneau**. Leurs ingrédients vont dans la liste de courses ; vous choisissez au dernier moment, puis ✓ quand c'est cuisiné. Voir [Repas à préparer](#repas-à-préparer).
- 📁 **Catégories de recettes** ([#18](https://github.com/kaaribou/holm-mymenu/issues/18)) : des pastilles en haut de l'onglet Recettes, comme des dossiers (Soupes, Poisson, Desserts…), avec un écran pour les créer, les renommer ou les supprimer. Voir [Catégories](#catégories-de-recettes).
- 📚 **Parcourir mes recettes** en ajoutant un repas : sous la recherche, les recettes rangées par catégorie, avec leur durée.
- 🧾 **Historique des repas préparés**, lisible par vos automatisations et vos agents (commandes WebSocket documentées plus bas).

| Repas à préparer | Parcourir mes recettes |
|---|---|
| ![Repas à préparer](docs/images/repas-a-preparer.png) | ![Parcourir mes recettes](docs/images/parcourir.png) |

### Nouveautés de la 1.3.0

- 📅 **Aujourd'hui et les 6 jours suivants** ([#13](https://github.com/kaaribou/holm-mymenu/issues/13)) : un bouton à côté de « Aujourd'hui » fait passer le planning de la semaine du lundi au dimanche à une vue qui commence aujourd'hui. Le choix est retenu par l'appareil ; l'option `week_start: today` en fait le réglage par défaut.
- ✨ **Suggérer des repas** ([#15](https://github.com/kaaribou/holm-mymenu/issues/15)) : le bouton **Suggérer** de l'onglet Semaine remplit les repas vides avec **vos propres recettes**, sans doublon, en évitant celles des 14 derniers jours et en favorisant vos favorites. Chaque proposition se change d'un toucher (🎲) ou se retire avant de planifier. Les repas déjà prévus ne sont jamais remplacés.
- 🔍 **Filtres de recettes** : catégorie, temps maximum et note minimum, dans l'onglet Recettes comme dans les suggestions (qui écartent par défaut les entrées et les desserts).
- 🚫 **Ingrédients à éviter** dans les suggestions, partagés entre tous vos appareils. C'est un simple filtre sur le nom des ingrédients, pas une garantie : vérifiez toujours la recette en cas d'allergie.

![Suggérer des repas](docs/images/suggerer.jpg)

### Nouveautés de la 1.2.0

- 🌍 **8 langues** : l'intégration (configuration, options, entités, actions) est traduite en français, anglais, allemand, espagnol, italien, néerlandais, portugais et polonais, selon la langue de Home Assistant. La carte **HOLM My Menu** aussi, éditeur compris ; son option `language` permet d'imposer une langue.
- 🇬🇧 README en anglais.

---

## Sommaire

- [Installation](#installation)
- [Configuration](#configuration)
- [La carte `holm-mymenu-card`](#la-carte-holm-mymenu-card)
- [Recettes](#recettes)
- [Ingrédients et Open Food Facts](#ingrédients-et-open-food-facts)
- [Liste de courses](#liste-de-courses)
- [Export vers un calendrier](#export-vers-un-calendrier)
- [Rappels et notifications](#rappels-et-notifications)
- [Statistiques](#statistiques)
- [Capteurs](#capteurs)
- [Commandes WebSocket](#commandes-websocket-automatisations-agents-ia)
- [FAQ / dépannage](#faq--dépannage)
- [Crédits & licence](#crédits--licence)

---

## Installation

### Via le Marketplace (recommandé)

Depuis Home Assistant 2026, le **Marketplace** (intégré à Home Assistant) remplace HACS :

1. <img src="docs/images/parametres.png" height="20" alt="Paramètres"> **Paramètres → Marketplace**.
2. En haut, à côté de la recherche, touchez l'icône **Ajouter grâce à un lien** et indiquez le dépôt `https://github.com/kaaribou/holm-mymenu`.
3. Ouvrez **HOLM My Menu** → **Télécharger**.
4. **Redémarrez** Home Assistant, puis passez à la [Configuration](#configuration).

> Avec une version plus ancienne qui utilise encore HACS : HACS → menu **⋮** → **Dépôts personnalisés** → dépôt `https://github.com/kaaribou/holm-mymenu`, type **Intégration** → **Ajouter**, puis **HOLM My Menu** → **Télécharger** et redémarrez.

### Manuelle

Copiez le dossier `custom_components/holm_mymenu` dans `/config/custom_components/`, puis redémarrez Home Assistant.

> La carte `holm-mymenu-card` est incluse : l'intégration l'ajoute elle-même aux ressources Lovelace et met sa version à jour. **Rien à déclarer à la main.**

---

## Configuration

1. **Paramètres → Appareils et services → Ajouter une intégration → HOLM My Menu.**
2. Indiquez le **nombre de personnes par défaut**.
3. Facultatif, dans **Configurer** (les options de l'intégration) :
   - **Adresse de Mealie** (ex. `http://192.168.1.10:9925`) et **jeton d'API Mealie** (Mealie → Profil → Jetons d'API), pour importer vos recettes Mealie et y envoyer les vôtres ;
   - le nombre de personnes par défaut peut être changé à tout moment.

### Notifications par e-mail : SMTP

Pour envoyer la liste de courses ou les rappels par e-mail, configurez d'abord l'intégration [**SMTP** de Home Assistant](https://www.home-assistant.io/integrations/smtp/). Elle fournit le serveur, le port, les identifiants et l'expéditeur ; HOLM réutilise ces réglages et permet de choisir les destinataires dans son carnet d'adresses.

### Notifications et courses interactives : Telegram

1. Configurez l'intégration [**Telegram Bot** de Home Assistant](https://www.home-assistant.io/integrations/telegram_bot/) avec votre bot et autorisez les discussions (chats) destinataires. HOLM n'a pas besoin d'un deuxième jeton Telegram.
2. Vérifiez que Home Assistant dispose du service `telegram_bot.send_message` et que le bot peut publier dans le chat ou le groupe choisi.
3. Dans l'onglet **Courses** de HOLM, ouvrez l'envoi de la liste, sélectionnez la destination Telegram (identifiant du chat et, pour un sujet de supergroupe, identifiant du fil), puis publiez.
4. Le message affiche les catégories et les quantités ; ses boutons permettent de cocher ou décocher les articles. Les changements sont répercutés dans la liste HOLM et les messages publiés sont mis à jour.

### Notifications natives Home Assistant 
Pour les notifications sur téléphone, installez l'[**application compagnon Home Assistant**](https://www.home-assistant.io/integrations/mobile_app/) et activez les notifications de l'appareil. Vous pourrez ensuite sélectionner les entités de notification disponibles.

Tout est stocké localement dans Home Assistant (`.storage/holm_mymenu`), et les photos dans le dossier privé `.storage/holm_mymenu_media/` (pas dans `www` : elles ne sont pas publiques). Ce dossier est créé par l'intégration et ses photos sont servies par elle-même, à l'adresse `/holm_mymenu_media/…`, seulement aux utilisateurs connectés : la carte les affiche avec un jeton que l'intégration lui remet (renouvelé à chaque redémarrage), les capteurs de repas aussi pour leur image.

---

## La carte `holm-mymenu-card`

### Ajouter la carte

1. Il faut un **tableau de bord modifiable**. Sur une installation neuve, le tableau de bord *Aperçu* est généré automatiquement et n'accepte pas de carte : créez-en un d'abord.
   - <img src="docs/images/parametres.png" height="20" alt="Paramètres"> **Paramètres** → <img src="docs/images/tableauDeBord.png" height="20" alt="Tableaux de bord"> **Tableaux de bord** → **Ajouter un tableau de bord** (en bas à droite) ;
   - effacez la recherche s'il y en a une, choisissez **Nouveau tableau de bord vide**, remplissez les champs et validez.
2. Ouvrez ce tableau de bord, touchez le crayon <img src="docs/images/crayon.png" height="20" alt="Modifier"> **Modifier** → **Ajouter une carte** (ou **Nouvelle section**) → onglet **Par carte**.
3. Cherchez **HOLM** : **HOLM – My Menu** apparaît, touchez-la.
4. Réglez-la (voir les options ci-dessous) et **Enregistrez**.

En YAML :

```yaml
type: custom:holm-mymenu-card
```

| Option | Valeurs | Par défaut | Rôle |
|---|---|---|---|
| `title` | texte | `Menus` | Titre de la carte |
| `view` | `full`, `today`, `week`, `stats` | `full` | **Complet** (gestion), **Menu du jour** ou **Semaine** (consultation), **Statistiques** |
| `tab` | `week`, `recipes`, `ingredients`, `shopping`, `reminders`, `stats` | `week` | Onglet affiché à l'ouverture (vue complète) |
| `tabs` | liste parmi `week`, `recipes`, `ingredients`, `shopping`, `reminders`, `stats` | tous | Onglets affichés dans la vue complète (voir [Choisir les onglets](#choisir-les-onglets)) |
| `admin_tabs` | même liste | aucun | Onglets visibles seulement par les administrateurs |
| `today_slots` | `[midi]`, `[soir]`, `[midi, soir]` | les deux | Repas affichés, dans toutes les vues |
| `week_start` | `monday`, `today` | `monday` | Planning du lundi au dimanche, ou à partir d'aujourd'hui (7 jours) ; le bouton de la carte permet de basculer |
| `list_height` | nombre (px), `0` = sans limite | `620` | Hauteur des listes de recettes et d'ingrédients sur ordinateur (sur mobile, c'est la page qui défile) ; la suite se charge au fil du défilement |
| `show_frame` | `true` / `false` | `true` | Afficher le fond et le cadre de la carte |
| `show_planning` | `true` / `false` | `true` | Vue complète : afficher le planning. Avec `false`, seulement les repas à préparer (voir [Sans planning](#sans-planning-repas-à-préparer-seulement)) |
| `language` | `fr` · `en` · `de` · `es` · `it` · `nl` · `pt` · `pl` | langue du profil | Langue de la carte |

Toutes ces options se règlent aussi dans l'éditeur visuel.

### Vue complète

Six onglets : **Semaine**, **Recettes**, **Ingrédients**, **Courses**, **Rappels** et **Stats** (vous pouvez en cacher : voir [Choisir les onglets](#choisir-les-onglets)).

![Recettes](docs/images/recettes.jpg)

Touchez un repas pour le remplir. Le champ de recherche propose en même temps :

1. vos recettes et vos ingrédients ;
2. une recherche Marmiton ou Jow ;
3. des produits Open Food Facts ;
4. l'ajout d'un ingrédient ou d'une note libre.

**Parcourir mes recettes** (sous le champ, quand il est vide) déplie vos recettes rangées par catégorie : touchez une pastille (**Toutes**, **Favoris**, une catégorie ou **Sans catégorie**), puis la recette. Chaque ligne indique sa durée et sa catégorie. La fenêtre se souvient de la dernière catégorie choisie ; touchez la barre pour replier la liste et revoir vos favoris.

Dans la fenêtre d'un repas, les recettes, les ingrédients et les notes sont séparés. Un toucher ouvre le détail, et la flèche ← ramène au repas.

**Suggérer** propose une recette pour chaque repas vide de la période affichée (à partir d'aujourd'hui), choisie parmi vos recettes selon les filtres (catégorie, temps, note, favoris) et les ingrédients à éviter. Changez une proposition avec 🎲, retirez-la avec ✕, puis **Planifier** : seuls les repas vides sont remplis.

### Choisir les onglets

Dans l'éditeur de la carte, deux colonnes de cases à cocher :

![Choisir les onglets](docs/images/onglets.png)

| Élément | Rôle |
|---|---|
| **Onglets affichés** (`tabs`) | Décochez un onglet pour le retirer de la carte, pour tout le monde. Tout coché (par défaut) = les six onglets. |
| **Onglets réservés aux administrateurs** (`admin_tabs`) | Un onglet coché ici n'apparaît que pour les utilisateurs **administrateurs** de Home Assistant ; les autres membres de la famille ne le voient pas. |
| **Semaine / À préparer** | Le premier onglet : *Semaine*, ou *À préparer* quand le planning est désactivé. |

```yaml
type: custom:holm-mymenu-card
admin_tabs: [reminders, stats]       # Rappels et Statistiques : administrateurs seulement
# tabs: [week, recipes, shopping]    # n'afficher que ces onglets
```

- S'il ne reste **qu'un onglet**, la barre d'onglets disparaît.
- Si l'**onglet à l'ouverture** (`tab`) est caché, la carte s'ouvre sur le premier onglet visible.
- Il s'agit d'un **affichage** : un utilisateur non administrateur garde ses droits dans Home Assistant (services, automatisations).

### Repas à préparer

Sous le planning de l'onglet **Semaine**, le cadre **Repas à préparer** rassemble les plats prévus pour les prochains jours **sans leur donner de jour** : vous faites les courses pour cinq plats, et chaque soir vous choisissez selon l'envie et le temps.

| Élément | Rôle |
|---|---|
| **Repas à préparer** (titre) | Le nombre de plats en attente ; un toucher replie ou déplie le cadre (choix retenu par l'appareil) |
| **Ajouter** | Cherche une recette (ou la parcourt par catégorie) et l'ajoute à la liste |
| Photo et nom | Ouvrent la recette, au nombre de personnes choisi |
| **− N pers. +** | Nombre de personnes pour ce plat : les quantités de la liste de courses suivent |
| 📅 **Placer dans le planning** | Choisir un jour et un repas : le plat quitte la liste et rejoint le planning |
| ✓ **Préparé** | Le plat est cuisiné : il quitte la liste et entre dans l'historique (statistiques, et **Suggérer** évite de le reproposer pendant 14 jours, comme un repas du planning) |
| ✕ **Retirer** | Le plat ne sera finalement pas fait |

Sur ordinateur, vous pouvez aussi **glisser un plat sur un repas** du planning. **Suggérer** ne propose pas les plats déjà dans cette liste. Depuis la fiche d'une recette, le bouton **À préparer** l'ajoute directement, au nombre de personnes affiché.

Dans l'onglet **Courses**, la case **Inclure les repas à préparer (N)** (cochée par défaut, choix retenu par l'appareil) ajoute leurs ingrédients à la liste générée, quelle que soit la période choisie. La ligne d'état de la liste l'indique (« + 3 repas à préparer »).

![Courses avec les repas à préparer](docs/images/courses-repas-a-preparer.png)

### Sans planning (repas à préparer seulement)

Vous ne donnez jamais de jour à vos repas ? Décochez **Afficher le planning (sinon : repas à préparer seulement)** dans l'éditeur de la carte (`show_planning: false`). La vue complète change ainsi :

| Élément | Sans planning |
|---|---|
| Onglet **À préparer** (à la place de **Semaine**) | Seulement le cadre **Repas à préparer**, toujours déplié, avec **Ajouter** mis en avant |
| Repas à préparer | − N pers. +, ✓ **Préparé** et ✕ **Retirer** comme d'habitude ; le bouton 📅 **Placer dans le planning** disparaît |
| Fiche d'une recette | **À préparer** devient le bouton principal ; **Planifier** disparaît |
| Onglet **Courses** | Plus de choix de semaine ou de dates : la ligne « Liste à partir des repas à préparer (N) » et **Générer**, qui reprend les ingrédients de ces seuls repas, au nombre de personnes choisi |
| Disparus | La grille des 7 jours, **Suggérer**, **Ajouter au calendrier** et la bascule Lundi / Aujourd'hui |

Les recettes, les ingrédients, les rappels et les statistiques ne changent pas. Votre planning n'est pas effacé : recochez l'option pour le retrouver. Les vues **Menu du jour** et **Semaine** (consultation) restent liées au planning.

![Sans planning, l'onglet Courses](docs/images/courses-sans-planning.png)

### Vues « Menu du jour » et « Semaine »

En simple consultation, sans risque de modification. La photo de la recette est en haut, les ingrédients en dessous avec leur photo. Un toucher affiche la recette ou la fiche produit en grand.

| Menu du jour | Semaine |
|---|---|
| ![Menu du jour](docs/images/menu-du-jour.jpg) | ![Semaine](docs/images/semaine-consultation.jpg) |

```yaml
type: custom:holm-mymenu-card
view: today        # ou week
title: Au menu aujourd'hui
today_slots: [soir]
show_frame: false
```

---

## Recettes

### Catégories de recettes

En haut de l'onglet **Recettes**, une pastille par catégorie, avec le nombre de recettes : un toucher n'affiche que celle-ci, comme un dossier ; un second toucher revient à **Toutes**. **Sans catégorie** regroupe les recettes à ranger.

- **Ranger une recette** : dans sa fiche, **Modifier** → **Catégorie**. Le champ propose vos catégories (pastilles sous le champ, ou liste en tapant) ; un nouveau nom crée une nouvelle catégorie.
- **Gérer** ouvre la liste des catégories :
  - renommer une catégorie la renomme sur toutes ses recettes (en reprenant le nom d'une catégorie existante, les deux sont fusionnées) ;
  - 🗑 retire la catégorie : ses recettes sont conservées, sans catégorie ;
  - **Créer** ajoute une catégorie vide, prête à recevoir des recettes.
- Les majuscules ne comptent pas : « soupes » et « Soupes » sont la même catégorie.
- Les recettes importées gardent la catégorie donnée par le site (Marmiton, Jow, Mealie…) quand il y en a une.
- Sous chaque recette de la liste, sa catégorie est rappelée quand aucune pastille n'est choisie.

![Catégories de recettes](docs/images/categories.png)

### Ajouter une recette

Bouton **Ajouter** de l'onglet Recettes :

- **Recherche** : choisissez **Marmiton** ou **Jow**, tapez « lasagnes », choisissez un résultat, c'est importé. Vous pouvez passer d'un site à l'autre sans retaper la recherche.
- **Lien** : collez l'adresse d'une recette, de Marmiton ou d'un autre site qui publie le format schema.org (la plupart des sites de cuisine).
- **Mealie** : cochez les recettes à importer (adresse et jeton dans les options de l'intégration). Les recettes déjà importées sont signalées.

### Recettes Jow

Les recettes [Jow](https://jow.fr) sont importées avec leur photo, leurs ingrédients, leurs étapes et leurs temps. Jow les décrit pour une personne : HOLM ramène les quantités au nombre de personnes par défaut de l'intégration (4 si vous ne l'avez pas changé).

![Recherche Jow](docs/images/recherche-jow.jpg)

> ⚠️ **Jow ne propose pas d'API officielle.** La recherche passe par l'interface publique, non documentée, qu'utilise le site jow.fr lui-même. Jow peut la modifier **à tout moment et sans prévenir** : la recherche Jow peut alors cesser de fonctionner jusqu'à la mise à jour suivante de HOLM My Menu. Vos recettes déjà importées, elles, ne sont pas touchées. Le même risque existe, à moindre échelle, pour la page de recherche Marmiton.

### Dupliquer une recette

Sur la fiche d'une recette, **Dupliquer** crée une copie complète (ingrédients, étapes, temps, portions, photo) nommée « … (revisitée) » et l'ouvre aussitôt en modification : renommez-la et adaptez-la. L'original reste intact, et la copie affiche un lien **Inspirée de …** vers lui. Les repas déjà planifiés gardent la recette d'origine.

![Une recette revisitée](docs/images/dupliquer.jpg)

### Envoyer une recette vers Mealie

Quand l'adresse et le jeton Mealie sont renseignés, une petite toque 👨‍🍳 discrète apparaît au bout de la ligne d'informations d'une recette (temps, catégorie…).

- **Recette venue d'une page web (Marmiton, lien)** : Mealie importe lui-même la page d'origine, avec sa photo, ses étapes et ses temps. Si la page lui est inaccessible, HOLM lui envoie sa propre copie de la recette.
- **Recette PDF ou saisie à la main** : HOLM l'envoie au format standard `schema.org/Recipe`, puis sa photo.
- **Pas de doublon** : une recette déjà envoyée (ou importée de Mealie) porte une coche verte ; la toque ouvre alors directement la recette dans Mealie.
- Le jeton doit pouvoir créer des recettes (c'est le cas d'un jeton personnel). L'export de recettes saisies à la main nécessite **Mealie 2.0 ou plus récent**.
- **PDF** : choisissez un document contenant du texte sélectionnable (voir la procédure ci-dessous).
- **À la main** : nom, portions, temps, une ligne par ingrédient, une ligne par étape, et une **photo** : *Choisir une photo* (galerie du téléphone ou fichier) ou *Prendre une photo* avec l'appareil. Elle est réduite avant l'envoi et enregistrée sur votre Home Assistant.

### Importer une recette depuis un PDF

1. Ouvrez la vue **Complet**, onglet **Recettes**, puis cliquez sur **Ajouter** et choisissez **PDF**.
2. Sélectionnez un fichier `.pdf` de **8 Mo maximum** et **15 pages maximum**. Le document doit contenir du texte sélectionnable : un scan constitué uniquement d’images ne fonctionne pas, car **l’OCR a été supprimé**.
3. Laissez HOLM transférer le document par fragments et analyser son texte. Le formulaire de recette est prérempli à partir des informations reconnues ; le **nom du fichier** sert de titre initial et une illustration intégrée au PDF peut être proposée.
4. Vérifiez le titre, les portions, les ingrédients et les étapes, corrigez-les si nécessaire, puis **enregistrez la recette**. L’analyse ne l’enregistre pas automatiquement.

Le transfert est limité à deux documents simultanés par connexion ; les fragments restent temporairement en mémoire (expiration après 10 minutes d’inactivité). Le PDF original n’est pas conservé. L’image éventuelle n’est enregistrée qu’avec la recette.

Dans la fiche d'une recette, vous pouvez :

- changer le nombre de personnes : les quantités suivent ;
- la planifier sur un repas des deux prochaines semaines ;
- la mettre en favori, la modifier ou ouvrir la recette d'origine ;
- toucher un ingrédient pour ouvrir sa fiche.

---

## Ingrédients et Open Food Facts

![Ingrédients](docs/images/ingredients.jpg)

- Les ingrédients sont créés automatiquement à l'import des recettes, sans doublon (« oignons » et « oignon » donnent le même ingrédient).
- **Ajouter** cherche dans votre base et sur Open Food Facts. Choisissez un produit : sa fiche complète et sa photo sont enregistrées.
- **Scanner** lit le code-barre d'un produit avec la caméra du téléphone ; vous pouvez aussi photographier le code ou taper son numéro (directement dans la recherche, par exemple `3017620422003`). La fiche Open Food Facts s'affiche, un toucher l'ajoute.
  - Sur iPhone et iPad, la lecture passe par une petite bibliothèque chargée depuis Internet au moment du scan.
- Dans la fiche d'un ingrédient, vous pouvez :
  - modifier le nom, le rayon, la marque, le conditionnement et une note ;
  - choisir ou prendre une photo ;
  - associer un produit Open Food Facts, ou en changer ;
  - voir les recettes qui l'utilisent.

---

## Liste de courses

| La liste | L'envoi |
|---|---|
| ![Courses](docs/images/courses.jpg) | ![Envoi](docs/images/envoi.jpg) |

- Choisissez la semaine et touchez **Générer** : les ingrédients des repas prévus sont mis à l'échelle du nombre de personnes, additionnés et rangés par rayon.
- **Courses sur plusieurs jours, à cheval sur deux semaines** : passez de **Semaine** à **Dates**, choisissez **Du** et **Au** (31 jours au maximum), puis **Générer**. La période choisie (« du sam. 31 oct. au mar. 3 nov. ») s'affiche dans la liste et dans tous les envois : e-mail, Telegram, notifications et rappels.
- Depuis une automatisation, l'action `holm_mymenu.generate_shopping_list` génère la liste pour la semaine en cours, ou pour les dates indiquées (`start`, `end`).
- Les articles déjà cochés et ceux ajoutés à la main sont conservés quand vous régénérez la liste.
- **Envoyer par mail** ouvre la fenêtre d'envoi :
  - un **carnet d'adresses** (Marie, Paul, Léa…) : cochez les personnes, ajoutez-en ou retirez-en ; vos choix sont retenus pour la fois suivante ;
  - **un seul e-mail** part vers toutes les adresses cochées, mis en forme par rayon avec une case à cocher par article. Il utilise les réglages de votre intégration **SMTP** de Home Assistant (serveur, identifiants, expéditeur) : rien à ressaisir, et aucune adresse à déclarer comme destinataire SMTP ;
  - les **téléphones et tablettes** (entités de notification) peuvent aussi être cochés : ils reçoivent la liste en notification ;
  - **Ouvrir ma messagerie** prépare le même message dans la messagerie de l'appareil, avec les adresses cochées.
- Les articles similaires sont regroupés pour l'affichage, sans perdre les entrées d'origine : par exemple **œuf/œufs**, **lardon/lardons/lardon nature ou fumé** et **beurre/beurre doux**. Les quantités compatibles sont additionnées.
- Vous pouvez **personnaliser les catégories**, modifier ou retirer un article de la liste sans supprimer l'ingrédient de sa recette, et **exclure des articles pour une période** puis les restaurer individuellement ou tous ensemble.
- L’envoi **Telegram** propose une liste interactive, synchronisée avec les cases à cocher dans HOLM. Le message conserve les rayons, les quantités et les dates de la période de courses. Les longues listes sont réparties en plusieurs messages ; les boutons agissent sur tous les articles regroupés et les messages existants sont actualisés lorsque la liste change.
- **Copier** met la liste dans le presse-papiers. **Vider la liste** repart de zéro.

---

## Export vers un calendrier

Le planning HOLM peut être **exporté manuellement** vers un calendrier déjà configuré dans Home Assistant : un calendrier local, **Google Calendar** ou un calendrier distant **CalDAV**. HOLM utilise l'entité `calendar.*` fournie par l'intégration de calendrier ; il ne demande pas de compte Google ni d'identifiants CalDAV supplémentaires.

### Préparer le calendrier

1. Ajoutez l'intégration correspondant à votre calendrier : [**Local Calendar**](https://www.home-assistant.io/integrations/local_calendar/), [**Google Calendar**](https://www.home-assistant.io/integrations/google/) ou [**CalDAV**](https://www.home-assistant.io/integrations/caldav/).
2. Vérifiez que le calendrier cible apparaît comme entité `calendar.*` dans Home Assistant et qu'il autorise la création d'événements.
3. Dans HOLM My Menu, ouvrez le planning et la fonction d'**export calendrier**. Choisissez le calendrier de destination, la période et, si souhaité, un préfixe pour les titres.

### Fonctionnement de l'export

- HOLM crée **un événement par repas** (midi ou soir) contenant les recettes prévues et, lorsqu'elles existent, leurs URL d'origine.
- Horaires actuels : **12 h–13 h** pour le midi et **19 h–20 h** pour le soir, dans le fuseau horaire de Home Assistant.
- La période sélectionnée peut couvrir **32 jours maximum**.
- **Ajouter les événements manquants** : conserve les événements HOLM déjà présents et n'ajoute que ceux qui manquent.
- **Synchroniser** : crée les événements absents, met à jour ceux qui ont changé et peut supprimer les événements HOLM devenus inutiles, **uniquement après confirmation**.
- Les événements créés portent un identifiant HOLM dans leur description : la synchronisation n'altère pas les autres rendez-vous du calendrier.

> La mise à jour et la suppression dépendent des fonctionnalités prises en charge par l'intégration du calendrier choisi. Si elles sont indisponibles, HOLM signale l'impossibilité de synchroniser au lieu de recréer les événements en double. L'export est **déclenché par l'utilisateur**, ce n'est pas une synchronisation automatique permanente ni une importation bidirectionnelle des rendez-vous.

---

## Rappels et notifications

HOLM permet de programmer des rappels pour **faire les courses**, **consulter les menus**, **préparer une recette** ou envoyer un **message personnalisé** (par exemple « Acheter les pommes de terre à la ferme »).

- **Fréquence** : une seule fois (date précise), chaque jour ou chaque semaine, avec choix de l’heure et, pour les rappels hebdomadaires, des jours. Les horaires utilisent le fuseau horaire de Home Assistant.
- **Canaux** : notification Home Assistant sur téléphone, Telegram (chat ou sujet) et e-mail via SMTP. Plusieurs destinataires peuvent être sélectionnés.
- **Courses** : le rappel et les messages envoyés mentionnent la période correspondant à la liste sélectionnée.
- **Gestion** : création, modification, suppression et test d’un rappel depuis l’interface HOLM.
- **Déclenchement** : vérification toutes les 30 secondes ; un rappel programmé n’est envoyé qu’une fois par minute prévue, y compris après redémarrage. En cas d’échec, le statut indique l’erreur mais l’envoi n’est pas automatiquement retenté pendant cette minute.
- **Condition « uniquement si nécessaire »** : pour les courses, pas de rappel si aucun article n’est en attente ; pour le planning, pas de rappel si tous les repas des sept prochains jours sont prévus. Les rappels de préparation restent des consignes saisies manuellement.
- **Telegram** : les rappels sont des messages distincts de la liste de courses interactive. Un sujet de supergroupe peut être ciblé avec son identifiant de fil.

Les paramètres des canaux sont ceux des intégrations [SMTP](https://www.home-assistant.io/integrations/smtp/), [Telegram Bot](https://www.home-assistant.io/integrations/telegram_bot/) et [Mobile App](https://www.home-assistant.io/integrations/mobile_app/) de Home Assistant : HOLM ne stocke pas de mot de passe SMTP ni de jeton Telegram supplémentaire.

---

## Statistiques

![Statistiques](docs/images/stats.jpg)

L'onglet **Stats** (ou une carte dédiée avec `view: stats`) montre :

- les chiffres clés : recettes (favorites, jamais planifiées), ingrédients (avec fiche produit, avec photo), repas planifiés, place occupée par la base et les photos ;
- les **recettes les plus planifiées**, avec le nombre de fois et la dernière date ; un toucher ouvre la recette ;
- les **ingrédients les plus utilisés** (selon les recettes planifiées) ;
- les **repas planifiés par semaine** sur les 8 dernières semaines ;
- l'origine des recettes (Marmiton, Jow, Mealie, lien, revisitée, à la main).

Le compteur est conservé indéfiniment, même quand l'historique du planning est nettoyé.

```yaml
type: custom:holm-mymenu-card
view: stats
title: Nos habitudes
```

---

## Capteurs

| Entité | État | Attributs |
|---|---|---|
| `sensor.holm_mymenu_midi` | menu du midi | `date`, `slot`, `recipes` (nom, durée, portions), `entries` |
| `sensor.holm_mymenu_soir` | menu du soir | idem |
| `sensor.holm_mymenu_next` | prochain repas prévu | idem |

L'image de l'entité est la photo de la recette. Exemple : annoncer le menu du soir sur l'enceinte de la cuisine.

```yaml
automation:
  - alias: Annonce du menu du soir
    triggers:
      - trigger: time
        at: "18:30:00"
    conditions:
      - condition: not
        conditions:
          - condition: state
            entity_id: sensor.holm_mymenu_soir
            state: Rien de prévu
    actions:
      - action: tts.speak
        target:
          entity_id: tts.google_translate_fr_fr
        data:
          media_player_entity_id: media_player.cuisine
          message: "Ce soir au menu : {{ states('sensor.holm_mymenu_soir') }}"
```

---

## Commandes WebSocket (automatisations, agents IA)

Toutes les fonctions de la carte passent par des commandes WebSocket `holm_mymenu/…`, utilisables par vos scripts ou un agent IA. Nouveautés de la 1.4.0 :

| Commande | Paramètres | Rôle |
|---|---|---|
| `holm_mymenu/queue/add` | `recipe_id`, `servings` (facultatif) | Ajoute un repas à préparer |
| `holm_mymenu/queue/update` | `item_id`, `servings` | Change le nombre de personnes |
| `holm_mymenu/queue/plan` | `item_id`, `day` (AAAA-MM-JJ), `slot` (`midi`/`soir`) | Place le repas dans le planning |
| `holm_mymenu/queue/done` | `item_id`, `day` (facultatif) | Repas préparé : historique |
| `holm_mymenu/queue/remove` | `item_id` | Retire le repas |
| `holm_mymenu/category/add` | `name` | Crée une catégorie vide |
| `holm_mymenu/category/rename` | `old`, `new` (vide = retirer) | Renomme, fusionne ou retire une catégorie |
| `holm_mymenu/shopping/generate` | `start`, `end`, `include_queue` (vrai par défaut), `include_plan` (vrai par défaut ; faux : seulement les repas à préparer) | Génère la liste de courses |

L'état envoyé par `holm_mymenu/subscribe` contient aussi `queue` (repas à préparer), `cooked` (derniers repas préparés : recette, date, personnes) et `recipe_categories`. Chaque recette porte `category`, `prep`, `cook` et `total` (minutes).

---

## FAQ / dépannage

**« Custom element doesn't exist: holm-mymenu-card ».**
Vérifiez dans *Paramètres → Tableaux de bord → ⋮ → Ressources* que `/holm_mymenu_static/holm-mymenu-card.js` est présent (l'intégration l'ajoute au démarrage ; en mode YAML, ajoutez-le vous-même en type *module*). Puis rechargez avec **Ctrl + Maj + R**. Dans l'application mobile : Paramètres → Application compagnon → Débogage → **Réinitialiser le cache du frontend**.

**Mes styles `card_mod:` ne s'appliquent pas.**
Mettez à jour en 1.6.2 ou plus : avant, la carte redessinait son cadre et effaçait le style. Le style s'écrit sur `ha-card` (avec `card_mod:` ou `uix:`), par exemple :
```yaml
type: custom:holm-mymenu-card
card_mod:
  style: |
    ha-card { background: transparent; }
```
Après la mise à jour, rafraîchissez (Ctrl + Maj + R). Pour cacher des onglets à certains utilisateurs, inutile de passer par un style : utilisez [`admin_tabs`](#choisir-les-onglets).

**Je ne peux pas ajouter la carte (pas de bouton Modifier, ou on me propose de « prendre le contrôle »).**
Le tableau de bord *Aperçu* d'une installation neuve est généré automatiquement. Créez un tableau de bord vide (voir [Ajouter la carte](#ajouter-la-carte)), ou prenez le contrôle de l'Aperçu.

**La recherche Open Food Facts ne répond pas.**
Open Food Facts est un service gratuit, parfois saturé. Réessayez un peu plus tard. Vous pouvez aussi ajouter l'ingrédient sans produit et l'associer plus tard depuis sa fiche.

**Une recette Marmiton ne s'importe pas.**
Marmiton peut changer sa page. Essayez l'import par **Lien** ; sinon, ouvrez une issue avec l'adresse de la recette.

**La recherche Jow ne répond plus.**
Jow n'a pas d'API officielle et peut changer la sienne sans prévenir (voir [Recettes Jow](#recettes-jow)). Essayez l'import par **Lien** avec l'adresse d'une recette jow.fr, et ouvrez une issue : la recherche sera adaptée.

**L'export calendrier refuse une mise à jour ou une suppression.**
Le calendrier cible doit permettre l'opération demandée. Essayez le mode d'ajout des événements manquants ou vérifiez les droits du calendrier dans Home Assistant. La suppression d'anciens événements HOLM exige une confirmation explicite.

**Un PDF scanné ne s’importe pas.**
HOLM lit les PDF qui contiennent du texte exploitable. L’OCR a été retiré : convertissez d’abord le scan en PDF avec texte sélectionnable. Vérifiez également les limites de **8 Mo et 15 pages**, puis contrôlez le brouillon de recette avant enregistrement.

**Telegram n'envoie pas la liste ou les boutons ne répondent pas.**
Vérifiez l'intégration [Telegram Bot](https://www.home-assistant.io/integrations/telegram_bot/), les chats autorisés, les droits du bot dans le groupe et, le cas échéant, l'identifiant du sujet. Le service `telegram_bot.send_message` doit être disponible.

**L'envoi par e-mail échoue.**
L'envoi utilise l'intégration **SMTP** de Home Assistant : vérifiez qu'elle est configurée et qu'elle fonctionne. Pour Gmail, il faut un *mot de passe d'application*. Sans intégration SMTP, utilisez « Ouvrir ma messagerie ».

**Le scanner ne s'ouvre pas.**
Le navigateur doit avoir l'autorisation d'utiliser la caméra, et Home Assistant doit être ouvert en HTTPS. Sinon, *Photographier le code* ou tapez son numéro.

**Mobile : à la première photo, l'application revient à l'accueil de Home Assistant.**
C'est l'application Home Assistant qui se recharge après la demande d'autorisation de la caméra. Choisissez « Pendant l'utilisation de l'application » : la question ne revient plus, et il suffit de rouvrir la page des menus cette fois-là.

**Mealie : « Jeton Mealie refusé ».**
Créez un nouveau jeton dans Mealie (Profil → Jetons d'API) et collez-le dans les options de l'intégration.

**Les photos sont-elles stockées chez moi ?**
Oui. Les photos des recettes et des produits sont copiées dans le dossier privé `.storage/holm_mymenu_media/` : la carte ne dépend pas de sites extérieurs pour les afficher, et les photos ne sont pas accessibles sans connexion.

---

## Un petit merci ?

HOLM My Menu vous fait gagner du temps chaque semaine ? Vous pouvez m'offrir une bière 🍺

[![Offrez-moi une bière](https://img.shields.io/badge/Offrez--moi_une_bi%C3%A8re-PayPal-0070ba?logo=paypal&logoColor=white)](https://paypal.me/kaaribou)

---

## Crédits & licence

- Données produits : [Open Food Facts](https://fr.openfoodfacts.org) (licence ODbL).
- Recettes : [Marmiton](https://www.marmiton.org), [Jow](https://jow.fr) (non affilié, interface non officielle) et les sites d'origine, pour votre usage personnel ; [Mealie](https://mealie.io) pour l'import et l'export.
- Code : licence **MIT** — © kaaribou.

Voir le [CHANGELOG](CHANGELOG.md).

Fait partie de **HOLM — Home Orchestration & Living Management** : la gestion et l'orchestration intelligente de la maison.

Les autres projets : [Volets HOLM](https://github.com/kaaribou/volets-holm) · [Climat HOLM](https://github.com/kaaribou/climat-holm) · [Carburant HOLM](https://github.com/kaaribou/carburant-holm) · [HOLM LaMetric](https://github.com/kaaribou/lametric-holm) · [HOLM Lektrico](https://github.com/kaaribou/lektrico-holm) · [HOLM HP/HC](https://github.com/kaaribou/holm-tarif) · [HOLM GitHub](https://github.com/kaaribou/github-holm) · [HOLM Cars](https://github.com/kaaribou/holm-cars) · [HOLM Navbar Card](https://github.com/kaaribou/holm-navbar-card) · [HOLM Climate Card](https://github.com/kaaribou/climate-card-holm) · [HOLM Music Card](https://github.com/kaaribou/holm-music-card) · [HOLM Sentinel Card](https://github.com/kaaribou/holm-sentinel-card) · [HOLM Security Card](https://github.com/kaaribou/holm-security-card) · [HOLM Recordings Card](https://github.com/kaaribou/holm-recordings-card) · [HOLM Covers Card](https://github.com/kaaribou/holm-covers-card) · [HOLM Runtime Card](https://github.com/kaaribou/holm-runtime-card) · [HOLM Power Flow Card](https://github.com/kaaribou/holm-power-flow-card) · [HOLM Energy Cards](https://github.com/kaaribou/holm-energy-cards) · [HOLM Radiator Card](https://github.com/kaaribou/holm-radiator-card) · [HOLM Floor Card](https://github.com/kaaribou/holm-floor-card) · [HOLM Ecojoko Card](https://github.com/kaaribou/holm-ecojoko-card) · [HOLM Smoke Card](https://github.com/kaaribou/holm-smoke-card) · [HOLM Family Card](https://github.com/kaaribou/holm-family-card) · [HOLM Live Power Card](https://github.com/kaaribou/holm-live-power-card) · [HOLM Solar Optimizer Card](https://github.com/kaaribou/holm-solar-optimizer-card) · [HOLM Govee Light Card](https://github.com/kaaribou/holm-govee-light-card) · [HOLM Leapmotor Card](https://github.com/kaaribou/holm-leapmotor-card).
