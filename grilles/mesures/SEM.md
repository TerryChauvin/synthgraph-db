<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/SEM.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/SEM.md">Español</a></p>

# Microscopie électronique à balayage (MEB, MEB-FEG, MEB environnemental)

`SEM` · [Retour aux grilles de mesure](README.md)

> Montre la forme et la taille des grains en surface, avec un faisceau d'électrons.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 9 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| M1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | livre de référence | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | pas encore |
| M2 | ISO 16700:2016, Microbeam analysis — Scanning electron microscopy — Guidelines for calibrating image magnification, 2e éd. | norme | [lien](https://www.iso.org/standard/65375.html) | pas encore |
| M3 | ISO 19749:2021, Nanotechnologies — Measurements of particle size and shape distributions by scanning electron microscopy, 1re éd. | norme | [lien](https://www.iso.org/standard/66235.html) | pas encore |
| M4 | NIST, SRM NIST Standard Reference Materials Catalog, NIST Special Publication 260-176, édition de janvier 2025 (RM 8820, étalon de grossissement pour MEB). | livre de référence | [lien](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-176-2025.pdf) | pas encore |
| M5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revue | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | pas encore |
| M6 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norme | [lien](https://www.iso.org/standard/51257.html) | pas encore |
| M7 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | norme | [DOI](https://doi.org/10.1520/E0112-24) | pas encore |
| M8 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/nmeth.2089) | pas encore |
| M9 | ASTM E766, Standard Practice for Calibrating the Magnification of a Scanning Electron Microscope (version E766-14(2019)), ASTM International. | norme | [lien](https://webstore.ansi.org/standards/iso/iso167002016) | pas encore |

## Explication

Un faisceau d'électrons focalisé (0,5 à 30 kV) balaie la surface de l'échantillon ; on forme l'image avec les électrons secondaires (topographie, très sensibles à la surface), les électrons rétrodiffusés (contraste de numéro atomique et d'orientation) ou les électrons transmis (mode STEM dans le MEB). Le MEB donne la morphologie, la taille et la distribution de tailles de particules, de grains ou de pores, l'épaisseur d'un film sur une coupe, et, couplé à un spectromètre X, la composition locale (grille EDS). Les canons à émission de champ atteignent une résolution de l'ordre du nanomètre.

**Ce que la grille couvre.** Inclus : imagerie en électrons secondaires et rétrodiffusés, sous vide poussé, vide partiel ou en mode environnemental, sur poudres, films, coupes et fractures ; mesure de tailles par analyse d'images ; observation de coupes transverses pour l'épaisseur. Exclus : la microanalyse X (EDS), la diffraction des électrons rétrodiffusés (EBSD, à ajouter si présente), la microscopie à faisceau d'ions (FIB) utilisée seulement pour préparer des lames (décrite dans sample_preparation).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Morphologie (forme, texture de surface, agrégation, porosité visible)** `morphology` |  | Observation d'images en électrons secondaires ; l'apparence dépend de la tension, du détecteur et de la métallisation. | M1 |
| **Taille de particule ou de grain** `particle_size` | nm ; µm | Statistique d'un descripteur mesuré sur N objets (diamètre équivalent, Feret, intercept moyen pour les grains selon ASTM E112) ; limitée par la résolution du canon et la métallisation pour les objets de quelques dizaines de nanomètres. | M3, M7 |
| **Dispersion de taille** `size_dispersity` | nm ; % | Écart-type ou coefficient de variation de la distribution mesurée ; dépend du nombre d'objets et de l'échantillonnage des champs. | M3 |
| **Rapport d'aspect de fils, bâtonnets ou plaquettes** `aspect_ratio` |  | Longueur / diamètre mesurés objet par objet ; la longueur est sous-estimée si l'objet est incliné ou cassé. | M3 |
| **Épaisseur d'un film ou d'une couche** `thickness_layers` | nm ; µm | Mesure sur une coupe transverse vue de profil (sans inclinaison) ou corrigée de l'inclinaison ; plusieurs points pour l'uniformité. | M1 |
| **Nombre d'objets par unité de surface** `areal_number_density` | µm⁻² | Comptage sur une surface d'image étalonnée ; préciser la surface totale analysée. | M3 |
| **Taille de pores ou de macropores visibles** `pore_diameter` | nm ; µm | Mesure directe sur image de surface ou de coupe ; ne voit que les pores ouverts en surface et au-dessus de la résolution. | M1 |
| **Formation d'une couche d'apatite (essai SBF)** `apatite_formation` |  | Observation de globules ou d'une couche couvrante après immersion ; qualitatif, à confirmer par XRD ou EDS (rapport Ca/P). | M1 |
| **Réponse biologique observée (morphologie de bactéries ou de cellules, adhésion)** `biological` |  | Observation après fixation et séchage des cellules ; la préparation (fixation, déshydratation, séchage critique) conditionne l'aspect. | M1 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Tension d'accélération (ou énergie d'atterrissage avec décélération du faisceau)**<br/>`accelerating_voltage` | kV | acquisition | La tension fixe le volume d'interaction : à 20 kV les électrons pénètrent de l'ordre du micromètre et l'image de petites particules ou de films minces devient floue et transparente, alors qu'à 1–5 kV on voit l'extrême surface avec moins de charge sur les isolants. La même poudre peut ainsi paraître lisse ou rugueuse selon la tension (Goldstein et al.). Citée dans 10 mesures v2 sur 55 seulement. | M1, M5 |
| **Préparation : poudre sur adhésif carbone ou dispersion déposée sur silicium, fracture, polissage, coupe transverse (clivage, FIB, polissage ionique), lyophilisation ou séchage critique des matériaux humides**<br/>`sample_preparation` |  | échantillon | Une poudre saupoudrée sur adhésif montre des agrégats, une dispersion diluée déposée sur un substrat lisse montre des particules isolées mesurables ; un gel séché à l'air s'effondre alors qu'un gel séché au point critique garde sa porosité. ISO 19749 fait de la préparation la première source d'écart entre mesures. Citée dans 20 mesures v2 sur 57. | M3, M1 |
| **Métallisation : nature (Au, Au-Pd, Pt, C, Ir), méthode (pulvérisation, évaporation) et épaisseur ou durée**<br/>`conductive_coating` | nm | échantillon | Les isolants se chargent et donnent des images déformées sans dépôt conducteur ; mais un dépôt d'or de 5 à 20 nm granuleux ajoute sa propre texture et grossit les petites particules d'environ deux fois son épaisseur, ce qui biaise les tailles de l'ordre de 10–50 nm. Le carbone gêne moins l'EDS des éléments lourds mais masque le carbone de l'échantillon. Souvent omis ou cité sans épaisseur. | M1 |
| **Grossissement ou largeur de champ et taille de pixel des images mesurées**<br/>`magnification` |  | acquisition | Le grossissement nominal dépend du format d'affichage et ne se compare pas d'un instrument à l'autre ; la largeur du champ et la taille du pixel sont les grandeurs utiles. ISO 19749 exige assez de pixels par particule pour que la segmentation ne biaise pas les petites tailles. Vu hors grille dans 4 mesures v2. | M3, M2 |
| **Nombre de particules, grains ou pores mesurés**<br/>`particles_counted`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Comme en MET, la précision de la moyenne et surtout de la largeur dépend du nombre d'objets : la notice d'ISO 13322 (édition 2004) indique des milliers de particules pour des moyennes en volume répétables. Donné dans une seule mesure v2 sur 55. | M6, M3 |
| **Méthode de mesure : manuelle ou automatique (seuillage, segmentation), logiciel (ImageJ, Nano Measurer), méthode des intercepts pour les grains (ASTM E112)**<br/>`size_analysis_method`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Pour une céramique frittée, la taille moyenne des grains par intercept linéaire diffère du diamètre équivalent en aire d'un facteur géométrique (ASTM E112 donne les conversions) ; pour des particules, le seuil de segmentation fixe le bord. La méthode doit être donnée pour qu'une taille de grain ou de particule soit comparable. | M7, M8, M3 |
| **Grandeur mesurée : diamètre équivalent en aire, Feret maximal ou minimal, longueur et diamètre de fils, intercept moyen**<br/>`size_descriptor`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Pour des objets non sphériques ou des agrégats, les descripteurs donnent des valeurs très différentes ; ISO 19749 les définit et exige de déclarer celui qui est employé. Les articles écrivent « average size » sans le dire. | M3, M6 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Microscope (constructeur, modèle) et canon (tungstène, LaB6, émission de champ)**<br/>`instrument_model` |  | instrument | Un MEB à filament de tungstène ne résout pas des particules de 10 nm qu'un MEB à émission de champ résout : la plus petite taille mesurable dépend du canon et de la colonne. Le modèle est en général cité et sert à juger de la crédibilité d'une taille annoncée. | M1 |
| **Détecteur : électrons secondaires (Everhart-Thornley, dans la lentille), électrons rétrodiffusés, électrons transmis (STEM)**<br/>`detector` |  | acquisition | Le détecteur choisit le contraste : topographique en secondaires, chimique en rétrodiffusés (une phase lourde paraît claire), avec des résolutions différentes. Une frontière de particule ou une distinction entre deux phases n'est interprétable qu'avec le détecteur. Souvent visible dans le bandeau des images mais rarement écrit. | M1 |
| **Distance de travail**<br/>`working_distance` | mm | acquisition | Une courte distance améliore la résolution, une longue la profondeur de champ ; elle conditionne aussi l'efficacité des détecteurs placés dans la lentille. Elle figure dans le bandeau des images et se transcrit facilement. | M1 |
| **Courant de sonde ou taille de spot, diaphragme**<br/>`beam_current` | nA ; pA | acquisition | Le courant fixe le compromis entre bruit de l'image et diamètre de sonde (résolution) et la dose reçue : un fort courant charge les isolants et endommage les polymères et les matériaux hybrides (Egerton et al.). | M1, M5 |
| **Mode de vide : vide poussé, vide partiel (low vacuum), environnemental (ESEM) avec pression et gaz**<br/>`chamber_pressure` | Pa | acquisition | Le vide partiel évite la métallisation des isolants et permet d'observer des échantillons hydratés, au prix d'une résolution dégradée par la diffusion du faisceau dans le gaz ; un échantillon hydraté observé sous vide poussé se rétracte ou se fissure. Vu hors grille dans une mesure v2. | M1 |
| **Étalonnage du grossissement (ISO 16700, ASTM E766) sur un matériau de référence (NIST RM 8820, réseaux certifiés)**<br/>`calibration` |  | étalonnage | L'échelle d'un MEB dérive avec la distance de travail, la tension et l'état de la colonne ; ISO 16700 et ASTM E766 décrivent l'étalonnage sur un matériau de référence, et le NIST RM 8820 couvre les grossissements de moins de 10 à plus de 100 000. Sans étalonnage, l'incertitude d'échelle de quelques pour cent s'ajoute à toute taille publiée. | M2, M4, M9 |
| **Inclinaison de l'échantillon (et correction de projection appliquée aux hauteurs ou épaisseurs)**<br/>`tilt_angle` | ° | acquisition | Une épaisseur de film ou une hauteur de nanofil mesurée sur une image inclinée est raccourcie d'un facteur sin ou cos de l'angle : sans l'angle et la correction, la valeur est fausse de plusieurs dizaines de pour cent aux inclinaisons usuelles (30–52°). | M1 |
| **Nombre d'images et de zones analysées, choix des champs**<br/>`fields_of_view` |  | acquisition | Une image « représentative » choisie par l'auteur ne renseigne pas sur l'homogénéité ; ISO 19749 demande un échantillonnage des champs sans biais pour une distribution de tailles. Rarement indiqué. | M3 |
| **Statistique rapportée : moyenne ± écart-type, médiane, loi ajustée, histogramme**<br/>`size_statistic_reported` |  | traitement des données | La forme de la distribution (souvent lognormale) et la définition de l'incertitude changent la lecture de « 120 ± 30 nm » ; un histogramme avec le nombre d'objets permet de juger la largeur. | M3 |

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **M1** : Ouvrage de référence du MEB : interactions électron-matière et volume d'interaction, détecteurs, formation et interprétation des images, préparation, métallisation, vide partiel, microanalyse X.
- **M2** : Méthode d'étalonnage du grossissement des images de MEB avec un matériau de référence (certifié de préférence).
- **M3** : Norme de mesure des distributions de taille et de forme de nanoparticules au MEB : préparation, acquisition, analyse d'images, descripteurs, rapport.
- **M4** : Le RM 8820 sert à l'étalonnage des échelles X et Y des MEB, de moins de 10 à plus de 100 000 fois, à basse et haute tension, et à la mesure de non-linéarité.
- **M5** : Dommages et artefacts sous le faisceau au MEB (charge, échauffement, contamination hydrocarbonée) et moyens de les limiter.
- **M6** : Analyse d'images statiques pour la granulométrie, valable pour les images optiques et électroniques : étalonnage, particules jointives, nombre de particules (ordres de grandeur cités dans la notice de l'édition 2004).
- **M7** : Méthodes de comparaison, planimétrique (Jeffries) et des intercepts pour la taille moyenne de grains, avec conversions entre mesures ; applicable aux céramiques à structure semblable.
- **M8** : Référence du logiciel ImageJ employé pour mesurer les tailles.
- **M9** : Pratique américaine d'étalonnage du grossissement du MEB, équivalente à ISO 16700 ; titre vu dans la notice de l'ANSI, document non consulté.

</details>
