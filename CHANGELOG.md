# Changelog

## 1.6.2
- **card-mod / UIX enfin appliqués** ([#22](https://github.com/kaaribou/holm-mymenu/issues/22)) : la carte recréait son cadre `<ha-card>` à chaque rendu, ce qui effaçait le style posé par card-mod / UIX. Le cadre est maintenant créé une seule fois ; seul son contenu est mis à jour.
- **Choisir les onglets** ([#22](https://github.com/kaaribou/holm-mymenu/issues/22)) : nouvelles options `tabs` (« Onglets affichés ») et `admin_tabs` (« Onglets réservés aux administrateurs »), réglables par cases à cocher dans l'éditeur. Avec un seul onglet visible, la barre d'onglets disparaît. Si l'onglet à l'ouverture est caché, la carte s'ouvre sur le premier onglet visible.
- README : installation par le **Marketplace** de Home Assistant et ajout de la carte sur une installation neuve (tableau de bord à créer d'abord), d'après la proposition de [@rastafioul](https://github.com/rastafioul) ([#23](https://github.com/kaaribou/holm-mymenu/pull/23)).
- Traductions dans les 8 langues. Redémarrage de Home Assistant conseillé (numéro de version de la carte).

## 1.6.1
- **card-mod / UIX** ([carburant-holm#20](https://github.com/kaaribou/carburant-holm/issues/20)) : la carte expose sa configuration en `_config` et `config` (en plus de `_c`). card-mod et UIX y cherchent `card_mod:` pour styler la carte ; ils ne la trouvaient pas et ignoraient les styles.
- README : nouvelle entrée de dépannage.

## 1.6.0
- **Photos hors de `www`** ([#20](https://github.com/kaaribou/holm-mymenu/issues/20)) : dossier privé `.storage/holm_mymenu_media/` au lieu de `www/holm_mymenu/` (servi aussi par `/local`, sans authentification). Les photos existantes y sont déplacées au démarrage ; l'ancien dossier est supprimé s'il est vide. Les adresses enregistrées (`/holm_mymenu_media/…`) ne changent pas.
- `/holm_mymenu_media/<fichier>` est servi par une vue qui exige un utilisateur connecté (en-tête, adresse signée) ou le jeton `t` remis à la carte par `holm_mymenu/subscribe` (`media_token`, aléatoire, renouvelé à chaque démarrage). La carte l'ajoute aux photos ; l'image des capteurs de repas (`entity_picture`) aussi. Noms de fichiers contrôlés (pas de chemin).
- **Fenêtres** ([#21](https://github.com/kaaribou/holm-mymenu/issues/21)) : une fenêtre contenant un champ de saisie, une liste ou une case ne se ferme plus au clic à côté ; les fenêtres de consultation, si. Le clic à côté ne ferme que s'il a commencé sur le fond (une sélection de texte relâchée hors de la fenêtre ne ferme plus rien).
- Redémarrage de Home Assistant nécessaire.

## 1.5.0
- **Carte sans planning** ([#16](https://github.com/kaaribou/holm-mymenu/issues/16)) : nouvelle option `show_planning` (« Afficher le planning », cochée par défaut). Décochée, la vue complète n'affiche que les **Repas à préparer** : onglet **À préparer** à la place de Semaine, plus de grille, de Suggérer, d'Ajouter au calendrier ni de « Placer dans le planning » ; **À préparer** devient le bouton principal de la fiche recette ; l'onglet Courses génère la liste à partir des seuls repas à préparer. Le planning existant est conservé.
- Nouvelle option `include_plan` de `holm_mymenu/shopping/generate` (vrai par défaut) ; avec `false`, la liste n'a pas de période.
- Traductions dans les 8 langues. Redémarrage de Home Assistant nécessaire.

## 1.4.0
- **Repas à préparer** ([#16](https://github.com/kaaribou/holm-mymenu/issues/16)) : sous le planning, une liste de plats prévus sans jour ni créneau. Nombre de personnes par plat, **Placer dans le planning** (ou glisser sur un repas), **✓ Préparé** (le plat entre dans l'historique), **Retirer**. Bouton **À préparer** dans la fiche d'une recette. Dans l'onglet Courses, **Inclure les repas à préparer** ajoute leurs ingrédients à la liste générée.
- **Catégories de recettes** ([#18](https://github.com/kaaribou/holm-mymenu/issues/18)) : pastilles par catégorie (avec « Sans catégorie ») en haut de l'onglet Recettes, écran **Gérer** pour créer une catégorie vide, renommer (sur toutes les recettes, avec fusion) ou retirer une catégorie. Choix de la catégorie parmi les existantes dans la fiche d'une recette.
- **Parcourir mes recettes** ([#18](https://github.com/kaaribou/holm-mymenu/issues/18)) en ajoutant un repas : sous la recherche, les recettes par catégorie (et favoris), avec durée et catégorie.
- **Historique des repas préparés** et nouvelles commandes WebSocket `holm_mymenu/queue/*`, `holm_mymenu/category/*`, option `include_queue` de `holm_mymenu/shopping/generate` ; l'état de la carte contient `queue`, `cooked` et `recipe_categories`.

## 1.3.1
- Préparation de l'entrée dans le catalogue de la Marketplace : validation automatique (Hassfest et HACS) ; textes Telegram inutilisés retirés des fichiers de traduction, qui n'acceptent que les clés de Home Assistant.
- Aucun changement de fonctionnement.

## 1.3.0
- **Aujourd'hui + 6 jours** ([#13](https://github.com/kaaribou/holm-mymenu/issues/13)) : bouton dans l'onglet Semaine (et la vue Semaine en consultation) pour passer de la semaine du lundi au dimanche à une période qui commence aujourd'hui ; choix retenu par l'appareil, nouvelle option `week_start: monday | today` (éditeur visuel compris). L'export calendrier suit la période affichée.
- **Suggérer des repas** ([#15](https://github.com/kaaribou/holm-mymenu/issues/15)) : remplit les repas vides de la période (à partir d'aujourd'hui) avec ses propres recettes, sans doublon, en évitant celles des 14 derniers jours et en favorisant favorites, recettes souvent planifiées et bien notées ; proposition modifiable (🎲 autre recette, ✕ ne pas remplir) avant de planifier. Les repas déjà prévus ne sont jamais remplacés (nouvelle commande `holm_mymenu/plan/fill`).
- **Filtres de recettes** : catégorie, temps maximum (total, ou préparation + cuisson) et note minimum, dans l'onglet Recettes et dans les suggestions ; les suggestions écartent par défaut entrées, desserts, accompagnements…
- **Ingrédients à éviter** dans les suggestions, enregistrés dans l'intégration (partagés entre appareils, commande `holm_mymenu/settings/avoid`). Simple filtre sur le nom des ingrédients, sans promesse « compatible allergies ».

## 1.2.0
- **8 langues** : traductions allemand, espagnol, italien, néerlandais, portugais et polonais ajoutées (configuration, options, entités, actions), en plus du français et de l'anglais. Carte HOLM My Menu traduite elle aussi (éditeur compris), avec une nouvelle option `language` ; elle suit sinon la langue du profil Home Assistant (anglais si la langue n'est pas traduite).
- README en anglais (`README.en.md`).

## 1.1.9

- **Liste de courses entre deux dates** ([#12](https://github.com/kaaribou/holm-mymenu/issues/12)) : dans l'onglet Courses, un choix **Semaine / Dates**. En mode Dates, choisissez **Du** et **Au** (31 jours au maximum) pour préparer par exemple un week-end prolongé du samedi au mardi, à cheval sur deux semaines.
- La période s'affiche partout avec le bon libellé : « Semaine du … » pour une semaine du lundi au dimanche, sinon « Courses du … au … » (liste, copie, e-mail, Telegram, notifications, rappels).
- Nouvelle action **`holm_mymenu.generate_shopping_list`** (`start`, `end` facultatifs, semaine en cours par défaut) pour générer la liste depuis une automatisation.
- L'intégration refuse une période inversée ou de plus de 31 jours.

## 1.1.8

- **Recherche Jow** ([#10](https://github.com/kaaribou/holm-mymenu/issues/10)) : à côté de Marmiton, un sélecteur Marmiton / Jow dans « Ajouter une recette » et dans les résultats, et une ligne « Chercher sur Jow » dans le champ de recherche des repas. Import avec photo, ingrédients, étapes et temps ; les quantités (données par Jow pour une personne) sont ramenées au nombre de personnes par défaut. ⚠️ Jow n'a pas d'API officielle : cette recherche peut cesser de fonctionner si Jow modifie son site.
- **Dupliquer une recette** ([#11](https://github.com/kaaribou/holm-mymenu/issues/11)) : copie complète « … (revisitée) », ouverte directement en modification, avec un lien « Inspirée de » vers l'original, qui reste intact.
- Unité « pinc. » reconnue comme une pincée.

## 1.1.7

- **Export vers Mealie** : une toque discrète sur la fiche d'une recette l'envoie vers Mealie. Une recette web est importée par Mealie depuis sa page d'origine (photo, étapes, temps) ; une recette PDF ou saisie à la main est envoyée au format `schema.org/Recipe` avec sa photo. Pas de doublon : une recette déjà présente dans Mealie s'ouvre directement.
- **Correction** : après un rechargement de l'intégration, les rappels et la synchronisation Telegram redémarrent (ils restaient arrêtés jusqu'au redémarrage de Home Assistant), et les actions `get_shopping_list` / `set_shopping_item` agissent sur les données courantes.
- **Import PDF** : suppression des modes « lien » et « dossier partagé », inutilisables faute d'options ; l'import par fichier depuis la carte est inchangé.
- **Correction** : le texte non classé d'un PDF s'affiche bien ligne par ligne dans l'éditeur.
- Nettoyage du code (fonctions et imports inutilisés), version unifiée.
- ⚠️ La version 1.1.6 ajoute la dépendance `pypdf` : Home Assistant l'installe au redémarrage qui suit la mise à jour.

## 1.1.6

- **Courses** : regroupement des ingrédients équivalents pour l’affichage sans perdre les articles originaux, catégories personnalisables, exclusions temporaires et restauration des articles. La période de génération est conservée dans les messages envoyés.
- **Telegram** : envoi interactif de la liste par chat ou sujet de supergroupe, boutons de cochage synchronisés avec Home Assistant, pagination des listes longues et actualisation des messages existants. Les rappels restent indépendants de cette liste.
- **Rappels** : programmation ponctuelle, quotidienne ou hebdomadaire selon le fuseau horaire Home Assistant, avec notifications HA, Telegram et e-mail SMTP ; option « uniquement si nécessaire », test manuel et protection contre les doublons de déclenchement.
- **Calendriers** : export manuel du planning vers une entité calendrier Home Assistant (local, Google Calendar ou CalDAV) ; ajout des repas manquants ou synchronisation des événements HOLM, avec confirmation préalable aux suppressions. Les autres rendez-vous restent intacts.
- **Recettes PDF** : import d’un PDF texte (8 Mo et 15 pages maximum), transfert par fragments, extraction des données de recette et, si disponible, d’une illustration intégrée. **OCR supprimé** : les documents scannés sans texte sélectionnable ne sont plus acceptés.
- **Correction** : l’envoi de la liste de courses par e-mail ne plante plus lorsque le titre est enrichi avec la période (variable `title` initialisée).
- **Documentation** : commentaires des fonctions Telegram, rappels, API WebSocket et export calendrier harmonisés ; README enrichi pour les intégrations de notification, l’import PDF et les calendriers.

## 1.1.5
- **Plusieurs recettes dans un même repas : toutes les photos s'affichent** (#6). Avec deux recettes illustrées, le fond du repas est partagé en deux, en diagonale ; avec trois, en trois bandes, et un badge « +1 », « +2 »… indique les photos en plus. Dans la vue Semaine comme dans le menu du jour.
- iPhone / iPad : la carte ne garde plus une hauteur figée quand elle est rafraîchie dans un onglet caché.

## 1.1.4
- **iPhone / iPad : la page ne remonte plus toute seule.** Changer d'onglet, cocher un article ou ouvrir un élément pouvait faire remonter la page d'un coup sur iOS (Safari et application Home Assistant). La carte garde maintenant sa hauteur pendant qu'elle se redessine, et la position de défilement est conservée.

## 1.1.3

- Le dossier des photos `www/holm_mymenu/` est créé dès l'installation, et les photos sont servies par l'intégration elle-même (`/holm_mymenu_media/…`) : elles s'affichent même si le dossier `www` n'existait pas au démarrage de Home Assistant. Les adresses déjà enregistrées sont converties automatiquement.

## 1.1.2

- Sur téléphone et tablette, les listes de recettes et d'ingrédients n'ont plus de zone de défilement imbriquée : la page défile normalement au doigt, et la suite se charge à l'approche du bas. Sur ordinateur, la zone de défilement reste, et la page reprend la main une fois en haut ou en bas de la liste.

## 1.1.1

- « Prendre une photo » ouvre maintenant l'appareil photo **dans la carte** (déclencheur, caméra avant/arrière). L'application mobile Home Assistant ouvrait la galerie à la place. Si l'accès à la caméra est refusé, la carte revient au sélecteur du système.

## 1.1.0

- **Envoi de la liste par e-mail à plusieurs personnes** (#5, #4) : carnet d'adresses (nom + adresse) dans la fenêtre d'envoi ; un seul message, mis en forme par rayon, vers toutes les adresses cochées, avec les réglages de l'intégration SMTP de Home Assistant. Envoi possible en notification vers les téléphones et tablettes (entités `notify`). L'ancienne action `notify.<service>`, déclarée obsolète par Home Assistant, n'est plus utilisée.
- **Photo d'une recette** prise avec l'appareil ou choisie dans la galerie, réduite puis enregistrée localement (#3). Même chose sur la fiche d'un ingrédient.
- **Ajout d'un ingrédient par son code-barre** : caméra, photo du code ou saisie du numéro, puis fiche Open Food Facts (#2).
- **Statistiques** : onglet « Stats » et vue `view: stats` — chiffres clés, recettes les plus planifiées, ingrédients les plus utilisés, repas par semaine, origine des recettes, taille de la base (#1). Le compteur des recettes est conservé indéfiniment.
- L'unité « fluid ounce » des recettes Mealie est reconnue ; les ingrédients concernés sont réparés au démarrage.
- L'option de carte `notify_service` est retirée (remplacée par la fenêtre d'envoi).

## 1.0.1

- La carte est maintenant déclarée automatiquement comme **ressource Lovelace** (mode stockage), avec un numéro de version qui change à chaque mise à jour. Corrige l'erreur « Custom element doesn't exist: holm-mymenu-card » qui pouvait apparaître au rechargement, sur ordinateur comme sur mobile, notamment dans une carte à onglets.

## 1.0.0 — première version

- Intégration `holm_mymenu` : base locale de recettes, d'ingrédients, de menus (midi et soir) et de liste de courses, stockée dans Home Assistant.
- Recettes :
  - recherche **Marmiton** puis choix d'un résultat ;
  - import depuis n'importe quel lien de recette (schema.org) ;
  - import de vos recettes **Mealie** ;
  - saisie à la main.
- Les ingrédients des recettes sont reconnus (quantité, unité, nom) et reliés automatiquement à la base, avec le rayon deviné.
- Ingrédients **Open Food Facts** : recherche de produits, fiche complète (marque, conditionnement, Nutri-Score, Éco-Score, NOVA, valeurs nutritionnelles, composition, allergènes, labels) et photo enregistrée localement.
- Planning de la semaine : plusieurs recettes, ingrédients et notes par repas, glisser-déposer, copie, portions ajustables.
- Liste de courses générée depuis le planning : quantités mises à l'échelle et additionnées, rangées par rayon, articles ajoutés à la main ; envoi par notification (e-mail…), par la messagerie de l'appareil, ou copie.
- Carte `holm-mymenu-card` incluse, sans ressource à ajouter : vues **Complet**, **Menu du jour** et **Semaine** (consultation), choix des repas affichés, listes chargées au fil du défilement.
- Capteurs `sensor.holm_mymenu_midi`, `sensor.holm_mymenu_soir` et `sensor.holm_mymenu_next`.
