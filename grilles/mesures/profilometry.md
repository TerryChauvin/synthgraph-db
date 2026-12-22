<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/profilometry.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/profilometry.md">Español</a></p>

# Profilométrie de surface (à stylet, optique interférométrique ou confocale) : rugosité et épaisseur de film par marche

`profilometry` · [Retour aux grilles de mesure](README.md)

> Mesure la rugosité d'une surface ou l'épaisseur d'un film à partir d'une marche.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 7 recommandés |
| **Sources** | 8, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| F1 | Leach R. K., The Measurement of Surface Texture using Stylus Instruments, Measurement Good Practice Guide No. 37, issue 2, National Physical Laboratory, Teddington (1re édition 2001). | livre de référence | [lien](https://eprintspublications.npl.co.uk/2041/1/mgpg37.pdf) | pas encore |
| F2 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997, ISO 13565-2 et -3). | norme | [lien](https://www.iso.org/standard/72226.html) | pas encore |
| F3 | ISO 21920-3:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 3: Specification operators (remplace ISO 4288). | norme | [lien](https://www.ptb.de/cms/en/ptb/fachabteilungen/abt5/fb-51/ag-514/ag-514-rauheitskenngroessen/rauheitsmesstechniknormen515.html) | pas encore |
| F4 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | norme | [lien](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | pas encore |
| F5 | ISO 25178-601:2025, Geometrical product specifications (GPS) — Surface texture: Areal — Part 601: Design and characteristics of contact (stylus) instruments, 2e éd. (remplace ISO 3274:1996). | norme | [lien](https://www.iso.org/standard/79673.html) | pas encore |
| F6 | ISO 5436-1:2000, Geometrical Product Specifications (GPS) — Surface texture: Profile method; Measurement standards — Part 1: Material measures. | norme | [lien](https://www.iso.org/committee/54924/x/catalogue/p/0/u/0/w/1/d/0) | pas encore |
| F7 | ISO 12179, Geometrical product specifications (GPS) — Surface texture: Profile method — Calibration of contact (stylus) instruments (édition 2021 retirée, remplacée par l'édition 2026). | norme | [lien](https://www.iso.org/standard/72758.html) | pas encore |
| F8 | Palová K., Kelemenová T., Kelemen M., Measuring procedures for evaluating the surface roughness of machined parts, Applied Sciences 13(16) (2023) 9385. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3390/app13169385) | pas encore |

## Explication

Un profilomètre à stylet déplace une pointe de diamant de rayon micrométrique sur la surface sous une force faible et enregistre son déplacement vertical, avec une résolution verticale nanométrique sur des longueurs de quelques millimètres ; un profilomètre optique (interférométrie en lumière blanche, microscopie confocale ou variation focale) reconstitue sans contact une carte de hauteurs. On en tire la rugosité selon des paramètres normalisés (Ra, Rq, Rz en profil ; Sa, Sq, Sz en surface) après séparation de la forme, de l'ondulation et de la rugosité par filtrage, et l'épaisseur d'un film par la hauteur d'une marche entre film et substrat.

**Ce que la grille couvre.** Inclus : profilométrie de contact à stylet (profil 2D ou surfacique par balayages juxtaposés), interférométrie optique en lumière blanche, microscopie confocale et variation focale employées pour la topographie ; rugosité et hauteur de marche. Exclus : la microscopie à force atomique (AFM), l'ellipsométrie et la réflectométrie pour l'épaisseur de films, la mesure de courbure pour les contraintes. Le vocabulaire range aujourd'hui la profilométrie optique et à stylet sous un seul nom avec le réglage method ; la grille garde ce choix.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Rugosité de surface** `roughness` | nm ; µm | Paramètre normalisé calculé sur le profil ou la surface filtrés : Ra (moyenne arithmétique des écarts), Rq (moyenne quadratique), Rz (hauteur maximale) selon ISO 21920-2, ou Sa, Sq, Sz selon ISO 25178-2 ; dépend des coupures λs/λc, de la longueur évaluée et du rayon de pointe ou de l'objectif. | F2, F4, F3 |
| **Épaisseur de film par hauteur de marche (extension proposée)** `thickness_layers` | nm ; µm | Différence des niveaux moyens de part et d'autre d'une marche film/substrat, mesurée hors de la zone de transition sur plusieurs marches ; le vocabulaire ne rattache pas encore thickness_layers à la profilométrie. | F6, F1 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Principe : stylet (contact), interférométrie en lumière blanche (CSI), confocale, variation focale, laser**<br/>`profilometer_principle` |  | instrument | Les principes ne mesurent pas la même surface : le stylet filtre mécaniquement les creux plus étroits que sa pointe, les méthodes optiques sont faussées par les matériaux transparents ou de réflectivité hétérogène (films minces transparents, interfaces métal/oxyde) et par les pentes fortes. Une même surface donne des rugosités différentes selon la méthode. Citée dans les 2 mesures v2. | F1, F5 |
| **Stylet : rayon et angle de cône de la pointe**<br/>`stylus_tip_radius`<br/>*seulement si : profilomètre à stylet* | µm | instrument | La pointe agit comme un filtre mécanique : un rayon de 2 µm (valeur courante, employée par exemple par Palová et al.) ne pénètre pas dans les creux plus étroits et sous-estime la rugosité des surfaces fines. Les normes de profil associent un rayon de pointe à chaque combinaison de filtres (λs, λc) ; sans rayon, une rugosité au stylet n'est pas comparable à une autre. | F1, F5, F8 |
| **Profilomètre optique : objectif (grossissement, ouverture numérique), mode d'interférométrie**<br/>`objective`<br/>*seulement si : profilomètre optique* |  | instrument | L'ouverture numérique fixe la résolution latérale et la pente maximale mesurable ; le grossissement fixe le champ et la taille de pixel. Comme le rayon de pointe pour le stylet, l'objectif fixe la plus petite longueur d'onde de rugosité vue. | F4 |
| **Longueur d'évaluation (profil) ou surface mesurée, nombre de profils**<br/>`scan_size` | mm ; µm | acquisition | Les normes de profil fixent la longueur d'évaluation comme un multiple de la longueur de coupure (cinq longueurs de base par défaut) ; une rugosité mesurée sur 100 µm et sur 4 mm ne recouvre pas les mêmes longueurs d'onde. Une surface ou plusieurs profils parallèles donnent une moyenne plus représentative qu'un profil unique. | F3, F1 |
| **Filtrage : longueurs de coupure λs et λc (profil) ou opérateurs S et L / échelles d'imbrication (surface), filtre gaussien, retrait de forme**<br/>`filter_cutoff`<br/>*seulement si : rugosité rapportée* | mm ; µm | traitement des données | La rugosité est par définition la partie du profil entre les coupures λs et λc ; changer λc change Ra sur une même surface, ce que Palová et al. montrent sur des profils non périodiques. ISO 21920-3 (qui remplace ISO 4288) fixe les règles de choix des coupures et ISO 25178-2 les surfaces filtrées S-L. Les articles de chimie des matériaux ne les donnent presque jamais. | F3, F2, F4, F8 |
| **Paramètre rapporté : Ra, Rq, Rz (profil) ; Sa, Sq, Sz (surface)**<br/>`roughness_parameter`<br/>*seulement si : rugosité rapportée* | nm ; µm | traitement des données | Les paramètres ne sont pas interchangeables : Rz, hauteur pic-creux, est plusieurs fois plus grand que Ra pour la même surface. ISO 21920-2 (profil, remplace ISO 4287) et ISO 25178-2 (surface) en donnent les définitions ; « roughness = 50 nm » sans paramètre n'est pas interprétable. | F2, F4 |
| **Épaisseur de film : création de la marche (masquage au dépôt, rayure, gravure, ruban décollé) et nombre de marches mesurées**<br/>`step_height_preparation`<br/>*seulement si : épaisseur mesurée sur une marche* |  | échantillon | Une rayure au scalpel peut entamer le substrat ou laisser des bourrelets, un masque peut créer un bord épaissi par ombrage : la hauteur de la marche dépend de sa préparation. La hauteur doit être évaluée de part et d'autre de la marche en excluant la zone de transition, comme pour les étalons de hauteur de marche d'ISO 5436-1. | F6, F1 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Instrument (constructeur et modèle)**<br/>`instrument_model` |  | instrument | Le modèle fixe la résolution verticale, la plage de mesure et les options de filtrage par défaut du logiciel ; il permet de retrouver les caractéristiques nominales décrites par ISO 25178-601 pour les instruments à stylet. | F5 |
| **Stylet : force d'appui**<br/>`stylus_force` | mg ; mN | acquisition | Une force trop élevée raye ou enfonce les films mous (polymères, couches poreuses, hydrogels), ce qui fausse la hauteur de marche et la rugosité et peut abîmer l'échantillon ; le guide de bonnes pratiques du NPL décrit cet effet et l'usure de la pointe. | F1 |
| **Vitesse de déplacement du stylet ou du balayage**<br/>`scan_speed` | µm/s | acquisition | Au stylet, une vitesse trop élevée fait décoller la pointe sur les aspérités ; une étude de procédures de mesure de rugosité de pièces usinées trouve un effet significatif de la vitesse de balayage sur Ra, Rz, Sa et Sz. | F8, F1 |
| **Pas d'échantillonnage latéral (points par profil, espacement des profils)**<br/>`sampling_interval` | µm | acquisition | Le pas doit être petit devant la longueur de coupure λs pour que le filtrage soit correct ; la même étude montre que l'espacement des points affecte tous les paramètres de profil et de surface. | F8, F3 |
| **Retrait de la forme et de l'inclinaison (droite, polynôme, plan), masquage, interpolation des points non mesurés**<br/>`image_processing` |  | traitement des données | Le retrait de forme précède le filtrage et modifie la rugosité ; une courbure de substrat non retirée apparaît comme une ondulation. En profilométrie optique, les points non mesurés (pentes fortes, faible réflectivité) sont souvent interpolés, ce qui lisse la surface. | F4, F1 |
| **Étalonnage vertical et latéral sur étalons de hauteur de marche et de rugosité (ISO 5436-1), vérification selon ISO 12179**<br/>`calibration` |  | étalonnage | L'amplification verticale du capteur et la linéarité latérale s'étalonnent sur des étalons matériels de hauteur de marche et de rugosité (ISO 5436-1) ; ISO 12179 décrit l'étalonnage des instruments à stylet. Une épaisseur de film de 50 nm n'est traçable qu'avec un étalon de hauteur du même ordre. | F6, F7 |
| **Logiciel d'analyse (logiciel du constructeur, MountainsMap, Gwyddion)**<br/>`software` |  | traitement des données | Les réglages de filtrage par défaut diffèrent d'un logiciel à l'autre ; ISO 5436-2 prévoit des étalons logiciels pour vérifier les calculs de paramètres. Cité dans les 2 mesures v2. | F1, F2 |

<details>
<summary>Ce que chaque source apporte (8)</summary>

- **F1** : Guide de bonnes pratiques du laboratoire national britannique : instruments à stylet (ISO 3274), pointes et forces, filtres et coupures, paramètres de profil (ISO 4287), étalons (ISO 5436-1) et sources d'erreur. Référence de fond accessible ; il ne couvre pas les méthodes optiques. Date de l'issue 2 non relevée.
- **F2** : Définitions des paramètres de rugosité de profil (Ra, Rq, Rz…), qui remplacent celles d'ISO 4287 encore citées par la plupart des articles.
- **F3** : Règles de choix des opérateurs de spécification (longueurs de coupure, longueur d'évaluation) ; titre et remplacement vus sur la page des normes de rugosité de la PTB.
- **F4** : Paramètres surfaciques (Sa, Sq, Sz…) et surfaces filtrées S-L et S-F pour les mesures de topographie 3D (optiques ou à stylet).
- **F5** : Conception et caractéristiques métrologiques des instruments à stylet, applicables aussi aux mesures de profil.
- **F6** : Étalons matériels (hauteur de marche, rugosité) et leur méthode d'évaluation, à laquelle se ramène la mesure d'une épaisseur de film par marche.
- **F7** : Étalonnage et ajustage des caractéristiques métrologiques des instruments à stylet à l'aide d'étalons.
- **F8** : Étude au stylet (pointe de 2 µm, 60°) sur un étalon de rugosité montrant l'effet significatif de la vitesse de balayage et de l'espacement des points sur Ra, Rz, Sa et Sz, l'effet du choix de la coupure et le nombre minimal de mesures ; applique ISO 21920-3.

</details>
