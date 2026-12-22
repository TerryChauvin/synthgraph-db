<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/optical_microscopy.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/optical_microscopy.md">Español</a></p>

# Microscopie optique (champ clair, champ sombre, lumière polarisée, contraste interférentiel, réflexion ou transmission)

`optical_microscopy` · [Retour aux grilles de mesure](README.md)

> Montre la forme et la taille d'objets de l'ordre du micromètre ou plus, avec de la lumière.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 6 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| O1 | Murphy D. B., Davidson M. W., Fundamentals of Light Microscopy and Electronic Imaging, 2e éd., Wiley-Blackwell, 2012. | livre de référence | [DOI](https://doi.org/10.1002/9781118382905) | pas encore |
| O2 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norme | [lien](https://www.iso.org/standard/51257.html) | pas encore |
| O3 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | norme | [DOI](https://doi.org/10.1520/E0112-24) | pas encore |
| O4 | Blake P., Hill E. W., Castro Neto A. H., Novoselov K. S., Jiang D., Yang R., Booth T. J., Geim A. K., Making graphene visible, Applied Physics Letters 91 (2007) 063124. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1063/1.2768624) | pas encore |
| O5 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/nmeth.2089) | pas encore |
| O6 | Geim A. K., Novoselov K. S., The rise of graphene, Nature Materials 6 (2007) 183. | revue | [lien](https://arxiv.org/pdf/cond-mat/0702595) | pas encore |

## Explication

Un objectif forme une image agrandie de l'échantillon éclairé en transmission ou en réflexion ; le contraste vient de l'absorption, de la réflexion, de la biréfringence (lumière polarisée), de la diffusion (champ sombre) ou de différences de chemin optique (contraste de phase, contraste interférentiel). La résolution latérale est limitée par la diffraction à environ 0,61 λ/ON, soit 0,2 à 0,3 µm au mieux en lumière visible. La technique sert à observer et mesurer des objets de quelques micromètres et plus (cristaux, grains, fibres, feuillets 2D sur substrat), à identifier des phases biréfringentes ou cristal-liquides et à estimer le nombre de couches de feuillets 2D par leur contraste optique.

**Ce que la grille couvre.** Inclus : microscopie optique droite ou inversée, stéréomicroscope, observation en réflexion de feuillets sur substrat, observation entre polariseurs croisés, mesure de tailles par analyse d'images, métallographie optique. Exclus : la microscopie de fluorescence et confocale utilisée pour des essais biologiques (biological_test), la microscopie Raman ou de photoluminescence (Raman, PL), la profilométrie optique (profilometry).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Morphologie (forme de cristaux, de grains, de feuillets ; textures en lumière polarisée)** `morphology` |  | Observation qualitative ; limitée aux objets de taille supérieure à la résolution (≈ 0,61 λ/ON) ; les textures biréfringentes entre polariseurs croisés indiquent un ordre orientationnel. | O1 |
| **Taille d'objets micrométriques ou de grains** `particle_size` | µm | Statistique d'un descripteur mesuré sur N objets après étalonnage sur micromètre objet (ISO 13322-1) ; taille moyenne de grain par intercepts ou planimétrie (ASTM E112). | O2, O3 |
| **Nombre de couches de feuillets 2D estimé par contraste optique (extension proposée)** `thickness_layers` |  | Contraste optique feuillet/substrat comparé à un modèle de Fresnel ou à des feuillets étalonnés, pour une épaisseur de SiO2 et une longueur d'onde données (Blake et al.) ; le vocabulaire ne rattache pas encore thickness_layers à la microscopie optique. | O4 |
| **Rapport d'aspect de cristaux, fibres ou feuillets (extension proposée)** `aspect_ratio` |  | Longueur / largeur mesurées objet par objet ; non rattaché à cette technique dans le vocabulaire actuel. | O2 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mode d'observation : champ clair ou sombre, transmission ou réflexion, polariseurs croisés (avec ou sans lame), contraste de phase, contraste interférentiel (DIC)**<br/>`illumination_mode` |  | acquisition | Le mode change ce qui est vu : une phase biréfringente ou une texture de cristal liquide n'apparaît qu'entre polariseurs croisés, un objet transparent est quasi invisible en champ clair et visible en contraste de phase, un feuillet sur substrat n'est visible qu'en réflexion par interférence. Une conclusion de phase ou de morphologie est liée au mode employé. | O1, O4 |
| **Objectif : grossissement, ouverture numérique, immersion (air, huile)**<br/>`objective` |  | instrument | L'ouverture numérique fixe la résolution (≈ 0,61 λ/ON) et la profondeur de champ : une taille de quelques centaines de nanomètres mesurée à l'objectif × 10 n'est pas résolue. Pour le contraste optique de feuillets 2D, l'ouverture numérique change aussi l'angle d'incidence moyen et donc le contraste calculé. Le grossissement de l'objectif est souvent donné, son ouverture rarement. | O1, O4 |
| **Étalonnage de l'échelle sur un micromètre objet (réticule certifié) pour chaque objectif**<br/>`calibration` |  | étalonnage | Les barres d'échelle insérées par le logiciel supposent un étalonnage fait avec le même objectif, le même adaptateur et la même caméra ; un changement d'adaptateur fausse toutes les tailles. ASTM E112 et ISO 13322-1 font de l'étalonnage sur un micromètre objet une étape obligatoire. | O3, O2 |
| **Préparation : dispersion sur lame (milieu, lamelle), dépôt de feuillets sur substrat, coupe, polissage et attaque métallographique**<br/>`sample_preparation` |  | échantillon | Pour des grains, le polissage et l'attaque chimique révèlent les joints et conditionnent la mesure de taille (ASTM E112) ; pour des particules, la dispersion décide si elles sont isolées ou agrégées ; pour des feuillets, le substrat et sa propreté conditionnent leur visibilité. Citée dans une des 2 mesures v2. | O3, O2 |
| **Feuillets 2D : substrat d'observation et épaisseur de la couche diélectrique (SiO2 de 90 ou 300 nm sur Si, autre)**<br/>`substrate` |  | échantillon | Le contraste d'un feuillet de graphène sur SiO2/Si vient d'une interférence dans la couche d'oxyde : Blake et al. montrent qu'il dépend fortement de l'épaisseur de SiO2 et de la longueur d'onde, avec des optimums vers 90 et 280–300 nm ; Geim & Novoselov notent qu'une monocouche peut devenir invisible avec 315 nm au lieu de 300 nm. Le nombre de couches estimé par contraste optique n'a aucun sens sans cette épaisseur. | O4, O6 |
| **Nombre d'objets mesurés et de champs analysés**<br/>`particles_counted`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | Comme pour toute granulométrie par images, la précision dépend du nombre d'objets : la notice d'ISO 13322 (édition 2004) indique des milliers d'objets pour une moyenne en volume répétable ; ASTM E112 fixe un nombre minimal d'intercepts ou de grains par champ et un nombre de champs. | O2, O3 |
| **Méthode de mesure : manuelle, seuillage automatique, intercepts ou planimétrie (grains), logiciel (ImageJ)**<br/>`size_analysis_method`<br/>*seulement si : taille de particules mesurée sur les images* |  | traitement des données | La méthode des intercepts et la méthode planimétrique de Jeffries ne donnent pas la même grandeur ; ASTM E112 donne les conversions. Pour des particules, le seuil fixe le bord. Le logiciel et la procédure permettent de refaire la mesure. | O3, O5, O2 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Grossissement total ou largeur de champ et taille de pixel de la caméra**<br/>`magnification` |  | acquisition | Le grossissement total (objectif × tube × caméra) n'est utile que converti en taille de pixel sur l'échantillon ; c'est elle qui borne la précision d'une mesure de taille sur l'image. ISO 13322-1 demande une résolution suffisante pour séparer les particules jointives. | O2, O1 |
| **Lumière blanche ou filtre monochromatique (longueur d'onde, largeur de bande), source**<br/>`illumination_wavelength` | nm | acquisition | Le contraste optique d'un feuillet mince varie avec la longueur d'onde : un filtre vert ou bleu rend visibles des feuillets invisibles en lumière blanche sur certains oxydes (Blake et al.). La longueur d'onde fixe aussi la limite de résolution. | O4, O1 |
| **Caméra : type, nombre de pixels, réglages d'exposition et de balance des blancs**<br/>`detector` |  | instrument | Une mesure de contraste optique (rapport d'intensités feuillet/substrat) exige une réponse linéaire de la caméra et une exposition fixe ; la compression et la balance automatique des blancs faussent ces rapports. Pour une simple observation morphologique, la caméra importe peu. | O1, O4 |
| **Grandeur mesurée : diamètre équivalent, Feret, longueur et largeur, taille latérale de feuillet, numéro de grosseur de grain ASTM**<br/>`size_descriptor` |  | traitement des données | Les feuillets et cristaux sont rarement isotropes ; ISO 13322-1 définit les descripteurs, ASTM E112 le numéro de grosseur de grain. Une taille sans descripteur ne se compare pas à une taille MEB ou par diffraction laser. | O2, O3 |
| **Feuillets 2D : calcul du contraste optique (C = (I_substrat − I_feuillet)/I_substrat), canal couleur, référence de calibration du nombre de couches**<br/>`optical_contrast_method` |  | traitement des données | Blake et al. montrent que le contraste mesuré peut servir d'outil quantitatif du nombre de couches, à condition de le comparer à un modèle de Fresnel ou à des feuillets étalonnés (AFM, Raman) sur le même substrat et dans le même canal. Un nombre de couches « estimé par contraste » sans cette référence n'est qu'une indication. | O4 |
| **Logiciel d'acquisition et d'analyse d'images**<br/>`software` |  | traitement des données | L'analyse d'images (seuillage, séparation, mesure) dépend des algorithmes du logiciel ; ImageJ est le plus cité et permet de publier la macro employée. | O5 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **O1** : Ouvrage de référence de la microscopie optique : formation des images, objectifs et ouverture numérique, résolution, modes de contraste (champ sombre, phase, DIC, polarisation), caméras et imagerie numérique.
- **O2** : Norme de granulométrie par analyse d'images fixes (optiques ou électroniques) : étalonnage, résolution, particules jointives, comptage complet des pixels ; la notice de l'édition 2004 donne les nombres de particules nécessaires (plus de 6 000 pour une moyenne en volume, plus de 61 000 pour un D90, σg = 1,6).
- **O3** : Méthodes de comparaison, planimétrique et des intercepts pour la taille de grain, étalonnage, préparation des micrographies, statistique et conversions ; applicable aux matériaux non métalliques d'aspect semblable.
- **O4** : Montre que la visibilité optique du graphène dépend fortement de l'épaisseur de SiO2 et de la longueur d'onde (optimums vers 90 et 300 nm), modélise le contraste par les lois de Fresnel et l'utilise pour compter les couches ; version arXiv libre.
- **O5** : Référence du logiciel ImageJ.
- **O6** : Indique que la découverte du graphène a reposé sur sa visibilité en microscopie optique sur une épaisseur de SiO2 bien choisie, et qu'une différence de 5 % (315 nm au lieu de 300 nm) rend une monocouche invisible. Pagination finale vue dans des bibliographies (Nat. Mater. 6, 183) ; DOI non relevé.

</details>
