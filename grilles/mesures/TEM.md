<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/TEM.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/TEM.md">Español</a></p>

# Microscopie électronique en transmission (MET conventionnelle, haute résolution, STEM) et mesure de taille par comptage

`TEM` · [Retour aux grilles de mesure](README.md)

> Montre l'intérieur des particules, leurs plans atomiques et leur taille par comptage.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 8 recommandés |
| **Sources** | 8, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| T1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | livre de référence | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | pas encore |
| T2 | ISO 21363:2020, Nanotechnologies — Measurements of particle size and shape distributions by transmission electron microscopy, 1re éd. | norme | [lien](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+21363-2020.pdf) | pas encore |
| T3 | Rice S. B., Chan C., Brown S. C., Eschbach P., Han L., Ensor D. S., Stefaniak A. B., Bonevich J., Vladár A. E., Hight Walker A. R., Zheng J., Starnes C., Stromberg A., Ye J., Grulke E. A., Particle size distributions by transmission electron microscopy: an interlaboratory comparison case study, Metrologia 50 (2013) 663–678. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1088/0026-1394/50/6/663) | pas encore |
| T4 | Pyrz W. D., Buttrey D. J., Particle size determination using TEM: a discussion of image acquisition and analysis for the novice microscopist, Langmuir 24 (2008) 11350–11360. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/la801367j) | pas encore |
| T5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revue | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | pas encore |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/nmeth.2089) | pas encore |
| T7 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norme | [lien](https://www.iso.org/standard/51257.html) | pas encore |
| T8 | De Temmerman P.-J., Mast J., Evaluation of a TEM based approach for size measurement of particulate (nano)materials, Materials 12 (2019) 2274. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3390/ma12142274) | pas encore |

## Explication

Un faisceau d'électrons de 80 à 300 kV traverse un échantillon mince (moins de 100 nm environ) ; l'image se forme par contraste d'amplitude (épaisseur, masse, diffraction) en champ clair ou sombre, par contraste de phase en haute résolution (HRTEM, franges du réseau), ou, en balayage (STEM), par collection des électrons diffusés aux grands angles (HAADF, contraste en Z). La MET donne la morphologie, la taille et la distribution de tailles de nanoparticules par comptage, les distances interréticulaires locales, les défauts et, couplée à l'EDS ou l'EELS, la composition locale.

**Ce que la grille couvre.** Inclus : imagerie en champ clair et sombre, HRTEM et transformée de Fourier d'image, STEM (HAADF, ABF, BF), tomographie électronique, cryo-MET de matériaux, mesure de distributions de tailles et de formes par analyse d'images. Exclus et traités à part : la diffraction en aire sélectionnée (SAED), la microanalyse X (EDS), la microscopie à balayage (SEM, y compris le mode STEM-in-SEM quand il ne sert qu'à l'imagerie de surface). L'EELS n'a pas de grille propre ; à ajouter si le corpus en contient.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Taille de particule** `particle_size` | nm | Statistique (moyenne ou médiane) d'un descripteur (diamètre équivalent en aire, Feret) mesuré sur N particules ; pondérée en nombre. Projection 2D d'un objet 3D ; les particules agrégées ou jointives doivent être séparées ou exclues. À distinguer de la taille de cristallite (XRD) et de la taille hydrodynamique (DLS). | T2, T3, T7 |
| **Dispersion de taille** `size_dispersity` | nm ; % | Écart-type ou coefficient de variation de la distribution mesurée, ou paramètre de forme de la loi lognormale ajustée ; sa précision dépend fortement du nombre de particules comptées. | T3, T7 |
| **Morphologie (forme, facettes, creux, cœur-coquille, agrégation)** `morphology` |  | Description qualitative ou descripteurs de forme (rapport d'aspect, circularité) ; une image 2D ne distingue pas un disque d'une sphère sans inclinaison ou tomographie. | T2, T1 |
| **Rapport d'aspect** `aspect_ratio` |  | Longueur / largeur (Feret maximal / minimal) mesuré particule par particule puis moyenné. | T2 |
| **Distance interréticulaire locale (franges HRTEM, FFT)** `d_spacing` | nm | Distance moyenne entre franges mesurée sur un profil de plusieurs périodes ou inverse de la position d'une tache de la FFT ; exige un étalonnage de l'échelle. | T1 |
| **Épaisseur ou nombre de couches (feuillets vus par la tranche, coquilles)** `thickness_layers` | nm | Comptage des franges des bords repliés de feuillets ou mesure de l'épaisseur d'une coquille sur un profil d'intensité ; sujet au biais de sélection des bords visibles. | T1 |
| **Cristallinité locale (franges visibles, domaines, joints)** `crystallinity` |  | Observation de franges de réseau continues (monocristal), de domaines (polycristal) ou d'absence de franges (amorphe) ; qualitatif et sensible aux dommages d'irradiation. | T1, T5 |
| **Distance entre particules dans un assemblage** `interparticle_spacing` | nm | Distance centre à centre ou bord à bord mesurée sur des paires voisines ; préciser laquelle. | T2 |
| **Diamètre de pores observé** `pore_diameter` | nm | Mesure directe sur image de canaux ou de pores ; échantillonnage local, à comparer à la physisorption. | T1 |
| **Paramètre de maille local** `lattice_parameter` | Å | Déduit de distances de franges indexées ; précision limitée par l'étalonnage de l'échelle. | T1 |
| **Indices de lacunes (contraste HAADF, distances élargies)** `oxygen_vacancy_evidence` |  | Interprétation de contrastes locaux en STEM ou de distances de franges ; à recouper avec XPS, RPE ou XAS. | T1 |
| **Nombre d'objets par unité de surface** `areal_number_density` | µm⁻² | Comptage des objets sur une surface connue d'image étalonnée ; dépend de la préparation pour une poudre dispersée. | T2 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Tension d'accélération**<br/>`accelerating_voltage` | kV | instrument | Elle fixe la longueur d'onde, donc la résolution limite et la pénétration, et le type de dommage : au-dessus d'un seuil propre à chaque élément les atomes sont déplacés (cas des atomes légers comme le carbone des feuillets), en dessous la radiolyse des matériaux isolants et organiques domine (Egerton et al.). Citée dans 26 mesures v2 sur 52 seulement. | T1, T5 |
| **Mode d'imagerie : champ clair, champ sombre, HRTEM, STEM-HAADF, STEM-ABF, tomographie**<br/>`imaging_mode` |  | acquisition | Le contraste, et donc la frontière apparente d'une particule, dépend du mode : en champ clair une particule cristalline peut paraître plus petite ou plus grande selon son orientation en condition de diffraction, alors qu'en HAADF le contraste croît avec le numéro atomique et l'épaisseur. Pyrz & Buttrey montrent que le choix entre champ clair et champ sombre change le contraste particule/fond et la distribution de tailles mesurée. | T4, T1 |
| **Préparation : solvant de dispersion, concentration, sonication (durée, puissance), dépôt (goutte, trempage), séchage ; ou coupe ultramicrotomique, amincissement ionique, FIB**<br/>`sample_preparation` |  | échantillon | La dispersion décide si l'on observe des particules isolées ou des agrégats formés au séchage (effet « tache de café »), ce qui change la morphologie apparente et la possibilité de compter ; la sonication peut casser des feuillets ou des fibres. ISO 21363 et Rice et al. (2013) imposent une préparation qui sépare les particules sans tri par taille. Citée dans 14 mesures v2 sur 53. | T2, T3, T8 |
| **Grossissement des images utilisées pour la mesure (ou taille de pixel)**<br/>`magnification` |  | acquisition | Le grossissement fixe la taille du pixel et donc la résolution de la mesure de taille : ISO 21363 et Pyrz & Buttrey demandent un nombre minimal de pixels par particule, faute de quoi le seuillage arrondit la frontière et biaise les petites tailles ; à l'inverse un fort grossissement réduit le nombre de particules par image et la statistique. | T2, T4 |
| **Nombre de particules mesurées pour la distribution**<br/>`particles_counted`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | L'incertitude sur la moyenne décroît comme 1/√N et celle sur les percentiles bien plus lentement : la notice de la norme ISO 13322 (édition 2004) indique que pour une distribution lognormale d'écart-type géométrique 1,6, il faut plus de 6 000 particules pour un diamètre moyen en volume répétable et plus de 60 000 pour un D90 fiable. Les articles comptent le plus souvent quelques centaines de particules au plus, ce qui suffit pour une moyenne en nombre mais pas pour une largeur précise. Donné dans 3 mesures v2 sur 52. | T7, T2, T3 |
| **Méthode de mesure : manuelle (diamètre tracé à la main) ou automatique (seuillage, segmentation, séparation des particules jointives), logiciel (ImageJ/Fiji, ParticleSizer, DigitalMicrograph)**<br/>`size_analysis_method`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Le choix du seuil fixe la position du bord d'une particule à faible contraste ; la mesure manuelle dépend de l'opérateur, l'automatique du traitement des particules qui se touchent. Rice et al. et De Temmerman & Mast montrent que des procédures automatisées et documentées réduisent la dispersion entre laboratoires. Vu hors grille dans 3 mesures v2. | T3, T8, T6, T4 |
| **Grandeur de taille mesurée : diamètre équivalent en aire, diamètre de Feret maximal ou minimal, longueur et largeur, épaisseur**<br/>`size_descriptor`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Pour des particules non sphériques, les descripteurs diffèrent fortement (un bâtonnet a un Feret maximal égal à sa longueur et un diamètre équivalent bien plus petit) ; ISO 21363 distingue descripteurs de taille et de forme. Une « taille de particule » sans descripteur n'est pas comparable à une taille DLS, SAXS ou BET. | T2, T7 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Microscope (constructeur et modèle), canon (LaB6, émission de champ), correcteur d'aberration, caméra ou détecteurs**<br/>`instrument_model` |  | instrument | Le modèle et le canon fixent la résolution ponctuelle et la cohérence : une affirmation de résolution de colonnes atomiques ou de distances de 0,1 nm n'est crédible qu'avec un instrument corrigé ou adapté. Le nom du microscope est en général donné, ce qui en fait un repère pour juger les autres réglages omis. | T1 |
| **Grille support : métal (Cu, Ni, Au, Mo), film (carbone continu, carbone à trous ou dentelle, carbone ultrafin, graphène, Si3N4), traitement (plasma, fonctionnalisation)**<br/>`support_grid` |  | échantillon | Le film support ajoute un bruit de fond amorphe qui gêne la mesure des plus petites particules et la HRTEM ; une grille de cuivre interdit de doser le cuivre en EDS. Le traitement de surface de la grille change l'étalement de la goutte et l'agrégation au séchage : Rice et al. utilisent des grilles de silicium fonctionnalisées pour séparer les particules. | T3, T1 |
| **Étalonnage du grossissement et de la taille de pixel : réplique de réseau croisé, franges d'un cristal connu, étalon de nanoparticules (RM 8012 or 30 nm), date de l'étalonnage**<br/>`calibration` |  | étalonnage | Le grossissement nominal d'un MET peut s'écarter de plusieurs pour cent de la valeur réelle selon l'excitation des lentilles et la hauteur de l'échantillon ; ISO 21363 fait de l'étalonnage une étape préalable, et Rice et al. emploient le matériau de référence NIST RM 8012. Sans étalonnage, une taille moyenne au nanomètre près n'est pas traçable. | T2, T3 |
| **Dose ou densité de courant, mode faible dose, durée d'exposition, refroidissement du porte-objet**<br/>`electron_dose` | e⁻/Å² | acquisition | Le faisceau peut faire croître, coalescer, réduire ou amorphiser les particules pendant l'observation (oxydes réductibles, halogénures, MOF, nanoparticules de métaux nobles) : la taille mesurée peut être celle d'un produit modifié par la mesure. Egerton et al. décrivent ces mécanismes et Pyrz & Buttrey rappellent que le choix du grossissement fixe aussi la dose. Presque jamais rapportée. | T5, T4 |
| **Nombre d'images et de zones de la grille analysées, choix des champs (aléatoire ou systématique)**<br/>`fields_of_view` |  | acquisition | Une distribution de tailles n'est représentative que si les images couvrent plusieurs zones de la grille choisies sans biais : les petites particules se concentrent souvent au bord des gouttes, les grosses au centre. Rice et al. vérifient l'homogénéité d'une image à l'autre par analyse de variance ; un article qui compte 100 particules sur une seule image ne décrit qu'un champ. | T3, T2 |
| **Statistique rapportée : moyenne ± écart-type, médiane, mode, paramètres d'une loi ajustée (lognormale, gaussienne), pondération (nombre)**<br/>`size_statistic_reported` |  | traitement des données | Les distributions de nanoparticules sont généralement asymétriques ; Rice et al. trouvent la loi lognormale la mieux adaptée, avec des paramètres d'incertitude plus faibles que la loi normale. « 5 ± 1 nm » peut désigner un écart-type, une demi-largeur ou une incertitude sur la moyenne : la définition change l'interprétation de la dispersion. | T3, T2 |
| **HRTEM : mesure des distances de franges (profil sur n franges, transformée de Fourier de l'image), étalonnage de l'échelle sur une distance connue**<br/>`lattice_fringe_measurement` |  | traitement des données | Une distance de franges mesurée sur une seule période est imprécise de l'ordre de la taille du pixel ; la moyenne sur dix franges ou la position des taches de la FFT est plus fiable. Comme en SAED, l'échelle doit être étalonnée pour attribuer une distance de 0,35 nm à l'anatase (101) plutôt qu'à une autre phase. Les articles donnent souvent une valeur à trois chiffres sans méthode. | T1 |
| **Température du porte-objet (ambiante, cryogénique) et environnement (MET environnemental, cellule liquide)**<br/>`measurement_temperature` | °C | acquisition | Le refroidissement réduit les dommages de radiolyse des matériaux sensibles ; une cellule liquide ou gazeuse change la résolution et peut provoquer des réactions induites par le faisceau. Vu hors grille dans une mesure v2. | T5 |

<details>
<summary>Ce que chaque source apporte (8)</summary>

- **T1** : Manuel de référence : formation des images (amplitude, phase, Z-contraste), HRTEM, STEM, préparation des échantillons, étalonnage, interprétation des franges.
- **T2** : Norme de mesure des distributions de taille et de forme par MET : préparation, conditions d'étalonnage, capture d'images, nombre de particules à compter, fond uniforme, descripteurs de taille et de forme, rapport ; sept études de cas.
- **T3** : Comparaison de huit laboratoires sur l'or NIST RM 8012 (30 nm) avec capture et analyse automatisées : loi lognormale préférée, incertitude de la distribution, contrôle de l'homogénéité entre images ; base de la norme ISO 21363.
- **T4** : Effet du mode d'imagerie (champ clair ou sombre), du grossissement et de la méthode d'analyse (manuelle ou automatique) sur la résolution, le contraste, le nombre de particules, la frontière particule/fond, les dommages et la distribution de tailles obtenue.
- **T5** : Mécanismes de dommages (échauffement, charge, radiolyse, déplacement, pulvérisation, contamination) et stratégies de réduction de dose.
- **T6** : Référence du logiciel ImageJ, le plus cité pour la mesure de tailles sur images.
- **T7** : Norme générale d'analyse d'images (optique ou électronique) pour la granulométrie : étalonnage, résolution, particules jointives ; la notice de l'édition 2004 indique plus de 6 000 particules pour un diamètre moyen en volume répétable (σg = 1,6) et plus de 61 000 pour un D90.
- **T8** : Validation d'une procédure normalisée (préparation, imagerie, analyse avec ParticleSizer) sur des matériaux de référence certifiés ; montre que la préparation et l'acquisition dominent l'incertitude devant l'analyse d'image.

</details>
