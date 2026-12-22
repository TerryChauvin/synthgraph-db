<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/UV_vis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/UV_vis.md">Español</a></p>

# Spectroscopie UV-visible (absorption en solution, transmission de films, réflexion diffuse des poudres)

`UV_vis` · [Retour aux grilles de mesure](README.md)

> Mesure la lumière absorbée ou réfléchie, et permet d'estimer la bande interdite.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 8 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Tauc J., Grigorovici R., Vancu A., Optical properties and electronic structure of amorphous germanium, physica status solidi (b) 15 (1966) 627–637. | article fondateur | [DOI](https://doi.org/10.1002/pssb.19660150224) | pas encore |
| R2 | Zanatta A. R., Revisiting the optical bandgap of semiconductors and the proposal of a unified methodology to its determination, Scientific Reports 9 (2019) 11225. | revue | [DOI](https://doi.org/10.1038/s41598-019-47670-y) | pas encore |
| R3 | Makuła P., Pacia M., Macyk W., How to correctly determine the band gap energy of modified semiconductor photocatalysts based on UV–Vis spectra, Journal of Physical Chemistry Letters 9 (2018) 6814–6817. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.jpclett.8b02892) | pas encore |
| R4 | Kubelka P., Munk F., Ein Beitrag zur Optik der Farbanstriche, Zeitschrift für technische Physik 12 (1931) 593–601. | article fondateur | sans lien | pas encore |
| R5 | Escobedo-Morales A. et coll., Automated method for the determination of the band gap energy of pure and mixed powder samples using diffuse reflectance spectroscopy, Heliyon 5 (2019) e01505. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.heliyon.2019.e01505) | pas encore |
| R6 | Viezbicke B. D., Patel S., Davis B. E., Birnie D. P., Evaluation of the Tauc method for optical absorption edge determination: ZnO thin films as a model system, physica status solidi (b) 252 (2015) 1700–1710. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/pssb.201552007) | pas encore |
| R7 | ASTM E275-08(2022), Standard Practice for Describing and Measuring Performance of Ultraviolet and Visible Spectrophotometers, ASTM International, 2022. | norme | [lien](https://store.astm.org/e0275-08r22.html) | pas encore |
| R8 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 juin 2024, Agence européenne des médicaments). | norme | [lien](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | pas encore |
| R9 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommandation | [DOI](https://doi.org/10.1351/pac199567101699) | pas encore |

## Explication

On mesure la fraction de lumière transmise ou réfléchie par l'échantillon entre environ 200 et 800 nm (souvent jusqu'à 2500 nm), d'où l'absorbance, le coefficient d'absorption ou une fonction de rémission. Les bandes renseignent sur les transitions électroniques (bord de bande d'un semi-conducteur, plasmon d'une nanoparticule métallique, transitions d-d, transfert de charge, chromophores moléculaires) ; en solution, la loi de Beer-Lambert relie l'absorbance à la concentration. La bande interdite optique se tire du bord d'absorption par la méthode de Tauc, sur des données de transmission ou de réflexion diffuse transformées par Kubelka-Munk.

**Ce que la grille couvre.** Inclus : absorption de solutions et de dispersions colloïdales, transmission et réflexion de films, réflexion diffuse de poudres avec sphère d'intégration, dosages colorimétriques et suivi de concentration (dégradation, adsorption, libération) quand la mesure elle-même est décrite. Exclus : photoluminescence (grille PL), ellipsométrie (à traiter comme variante), mesure de l'activité photocatalytique elle-même (grille catalytic_test, qui renvoie ici pour le dosage).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Bande interdite optique** `band_gap` | eV | Intersection avec l'axe des énergies de la droite ajustée sur la partie linéaire de (αhν)^(1/n) ou de (F(R)hν)^(1/n) en fonction de hν (Tauc 1966). Hypothèses : bandes paraboliques, type de transition connu, F(R) proportionnel à α (diffusion constante, couche épaisse), une seule phase absorbante ou ligne de base adaptée (Makuła et coll., Escobedo-Morales et coll.). Zanatta propose un ajustement sigmoïde du spectre d'absorption, moins sensible au choix du domaine. | R1, R3, R5, R2 |
| **Maximum ou bord d'absorption** `absorption_peak` | nm | Lecture directe du maximum (plasmon, exciton, chromophore) ou du point d'inflexion du bord. Hypothèses : absorbance dans le domaine linéaire de l'appareil, pas de saut instrumental au changement de lampe ou de détecteur, milieu précisé. | R7 |
| **Transmittance ou réflectance** `transmittance_reflectance` | % | Rapport du signal transmis (ou réfléchi) au signal de référence (blanc, étalon de réflectance), à une longueur d'onde ou moyenné sur une plage (par exemple visible). La valeur dépend de la géométrie (totale ou spéculaire) et de l'étalon. | R7, R4 |
| **Énergie d'Urbach** `urbach_energy` | meV | Inverse de la pente de ln(α) en fonction de hν dans la queue sous le gap : α = α0 exp(hν/Eu). Hypothèse d'une queue exponentielle de densité d'états ; demande α absolu (épaisseur connue) et un domaine sans absorption de défauts discrets. Zanatta relie aussi l'élargissement du bord au désordre. | R2, R6 |
| **Indice de réfraction d'un film** `refractive_index` |  | Tiré des franges d'interférence d'un spectre de transmission d'un film d'épaisseur uniforme sur substrat transparent, ou de la combinaison transmission/réflexion. Hypothèses : film homogène et non diffusant, épaisseur connue. Aucune source de méthode n'a été relevée dans ce lot (à compléter). |  |
| **Conductivité optique** `optical_conductivity` | s−1 | Calculée à partir du coefficient d'absorption et de l'indice de réfraction (σ = αnc/4π en unités gaussiennes). Dépend de deux grandeurs elles-mêmes dérivées ; n'a de sens qu'avec α absolu. Aucune source de méthode relevée dans ce lot (à compléter). |  |
| **Concentration dosée en solution (colorant, ion, molécule libérée)** `solution_concentration` | mg/L ou mol/L | Absorbance au maximum convertie par une droite d'étalonnage (loi de Beer-Lambert A = εlc) établie sur des étalons dans la même matrice. Hypothèses : linéarité dans la plage, pas d'interférence spectrale du matériau (particules restantes, produits de dégradation absorbant à la même longueur d'onde). | R8, R7 |
| **Limite de détection d'un dosage spectrophotométrique** `limit_of_detection` | mol/L | Habituellement 3,3σ/S, où σ est l'écart-type du blanc ou des résidus de la régression et S la pente de l'étalonnage, ou rapport signal sur bruit de 3 ; Currie (IUPAC) définit les grandeurs et le rôle du blanc. Le nombre de répétitions du blanc doit être donné. | R9, R8 |
| **Limite de quantification** `limit_of_quantification` | mol/L | Habituellement 10σ/S ou rapport signal sur bruit de 10 (ICH Q2(R2)) ; même calcul et mêmes hypothèses que la limite de détection. | R8, R9 |
| **Domaine linéaire de l'étalonnage** `linear_range` | mol/L | Plage de concentrations où la réponse reste linéaire, jugée sur les résidus et non sur le seul R² ; bornée en haut par la saturation de l'absorbance. | R8 |
| **Sensibilité (pente de l'étalonnage)** `analytical_sensitivity` | L/mol | Pente de la droite absorbance–concentration, égale à εl si la loi de Beer-Lambert s'applique. | R8, R9 |
| **Taux de recouvrement d'un dosage** `analytical_recovery` | % | Quantité trouvée sur quantité ajoutée dans une matrice dopée, en %. Mesure l'exactitude dans la matrice réelle ; à donner avec le niveau de dopage et le nombre de répétitions. | R8 |
| **Tolérance aux espèces interférentes** `interference_tolerance` | rapport molaire | Concentration maximale d'une espèce coexistante qui change la réponse de moins d'un seuil fixé par l'auteur (souvent ±5 %) ; le seuil doit être précisé. | R8 |
| **Quantité de molécule chargée sur un support, par dosage du surnageant** `bioactive_loading` | mg/g | Différence entre quantité initiale et quantité restante dans le surnageant, dosées par absorbance, rapportée à la masse de support. Hypothèses : pas de perte par adsorption sur la verrerie ou dégradation, séparation complète du solide avant mesure. | R8 |
| **Stabilité (absorbance ou bande plasmon au cours du temps)** `retention_stability` | % | Rapport de l'absorbance ou de la position de bande après un temps ou un traitement à la valeur initiale ; même cuve, même dilution, même blanc. | R7 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mode de mesure (absorbance en cuve, transmission totale, réflexion spéculaire, réflexion diffuse avec sphère)**<br/>`uv_vis_measurement_mode` |  | acquisition | Une poudre ne se mesure correctement qu'en réflexion diffuse : un spectre d'« absorbance » d'une suspension mélange absorption et diffusion, ce qui déplace et élargit le bord. Un film se mesure en transmission (et réflexion) pour obtenir le coefficient d'absorption. La conversion vers la bande interdite (Tauc sur α, ou sur la fonction de Kubelka-Munk) dépend de ce mode ; il est rarement énoncé clairement. | R3, R4, R6 |
| **Préparation (solution ou dispersion, film sur substrat, poudre tassée ou diluée dans BaSO4)**<br/>`sample_preparation` |  | échantillon | En réflexion diffuse, la théorie de Kubelka-Munk suppose une couche d'épaisseur infinie et un coefficient de diffusion constant ; une couche trop mince ou une poudre non diluée et très absorbante sort de ce cadre. Pour un film, le substrat (verre, quartz, FTO) absorbe sous 300–350 nm et masque le bord des oxydes à grande bande interdite. La préparation est donnée dans 19 mesures v2 sur 45. | R5, R4 |
| **Étalon de réflectance (BaSO4, Spectralon, MgO) pour la réflexion diffuse**<br/>`reflectance_standard`<br/>*seulement si : réflectance diffuse* |  | étalonnage | La réflectance d'une poudre est mesurée relativement à un blanc supposé réfléchir 100 % ; un blanc vieilli ou absorbant dans l'UV (BaSO4 humide, MgO carbonaté) déforme la réflectance là où se trouve le bord des oxydes. Le même étalon sert souvent de diluant, ce qui change la fonction de rémission. Il est donné dans une minorité d'articles. | R4, R5 |
| **Trajet optique (cuve) ou épaisseur du film**<br/>`optical_path_length`<br/>*seulement si : mesure en transmission d'une solution ou d'une dispersion* | cm ou nm | échantillon | Le coefficient d'absorption d'un film se calcule par α = 2,303·A/d : sans l'épaisseur d, la courbe de Tauc n'a pas d'échelle absolue et le coefficient d'absorption publié n'est pas reproductible. En solution, le trajet (1 cm le plus souvent) entre dans la loi de Beer-Lambert et dans tout coefficient d'extinction. Donné dans 4 mesures v2 (hors grille). | R6, R2 |
| **Concentration de l'échantillon mesuré (solution, dispersion) ou proportion dans le diluant**<br/>`concentration`<br/>*seulement si : mesure en transmission d'une solution ou d'une dispersion* | mg/mL ou mol/L | échantillon | La loi de Beer-Lambert n'est linéaire que dans une plage d'absorbance limitée (typiquement 0,1 à 1) ; au-delà, la lumière parasite de l'appareil aplatit les bandes et déplace les maxima. Pour une dispersion, la concentration fixe la part de diffusion. Dans un dosage, elle détermine aussi la plage d'étalonnage. Donnée dans 1 mesure v2 (hors grille). | R7, R8 |
| **Méthode d'extraction de la bande interdite (Tauc sur α ou sur F(R), exposant et type de transition, autre méthode)**<br/>`band_gap_method`<br/>*seulement si : bande interdite rapportée* |  | traitement des données | La méthode de Tauc trace (αhν)^(1/n) en fonction de hν avec n = 1/2 pour une transition directe permise et n = 2 pour une indirecte : choisir le mauvais exposant change la bande interdite de plusieurs dixièmes d'eV. Pour les poudres, α est remplacé par la fonction de Kubelka-Munk F(R) = (1 − R)²/2R, sous hypothèse d'un coefficient de diffusion constant. Makuła et coll. montrent qu'un photocatalyseur modifié (sensibilisé, dopé, composite) demande de traiter l'absorption de la phase ajoutée avant l'extrapolation. La méthode est donnée dans 17 mesures v2 sur 45, le type de transition plus rarement. | R1, R2, R5, R3 |
| **Domaine d'énergie de la droite extrapolée et traitement de la queue d'Urbach**<br/>`tauc_fit_range`<br/>*seulement si : bande interdite rapportée* | eV | traitement des données | La valeur extrapolée dépend du segment linéaire choisi : Viezbicke et coll., en réajustant plus de cent courbes de Tauc publiées pour ZnO, trouvent une dispersion qui ne se resserre que pour les courbes au bord net, et proposent un critère de qualité de l'ajustement. Une queue d'absorption sous le gap (défauts, désordre) ou une seconde phase oblige à une ligne de base, comme le montrent Escobedo-Morales et coll. pour les mélanges de poudres. Ce domaine n'est presque jamais donné. | R6, R5, R2 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Spectrophotomètre (fabricant, modèle, simple ou double faisceau) et accessoire (sphère d'intégration)**<br/>`instrument_model` |  | instrument | Les spectrophotomètres changent de lampe (deutérium/halogène, vers 320–350 nm) et de détecteur (photomultiplicateur/InGaAs ou PbS, vers 800–860 nm) en cours de balayage : des sauts ou de fausses bandes apparaissent à ces longueurs d'onde et sont parfois interprétés. La sphère d'intégration (diamètre, revêtement) fixe la qualité des mesures de réflexion diffuse. ASTM E275 décrit comment vérifier les performances d'un spectrophotomètre. | R7, R4 |
| **Blanc ou ligne de base (solvant, substrat nu, solution de précurseur)**<br/>`blank_reference` |  | étalonnage | En solution, le blanc retire l'absorption du solvant et de la cuve ; pour un film, la mesure du substrat nu permet d'isoler la couche. Un blanc mal choisi (eau pour une dispersion dans un tampon, solution sans le chromogène pour un dosage) décale toute la courbe d'étalonnage. Cité dans 1 mesure v2 (hors grille). | R7 |
| **Plage de longueurs d'onde balayée**<br/>`wavelength_range` | nm | acquisition | La plage doit englober tout le bord d'absorption et une région transparente de référence au-delà ; un balayage qui s'arrête à 200 nm pour une solution aqueuse ou à 300 nm à cause du substrat ne permet pas de placer correctement la droite de Tauc. Donnée dans 17 mesures v2 sur 45. | R2, R6 |
| **Pas et vitesse de balayage**<br/>`scan_step` | nm | acquisition | Un pas de 1 nm suffit pour un bord d'absorption ; un balayage trop rapide avec une constante de temps longue déplace les bandes étroites (plasmon, excitons de nanocristaux) dans le sens du balayage. Donné dans 4 mesures v2 (hors grille). | R7 |
| **Largeur de fente (bande passante spectrale)**<br/>`spectral_resolution` | nm | instrument | Une fente large augmente le signal mais élargit les bandes fines et arrondit le bord d'absorption, ce qui décale la bande interdite apparente vers les basses énergies. Elle compte surtout pour les excitons de nanocristaux et les bandes plasmon étroites. | R7 |
| **Solvant ou milieu de dispersion**<br/>`dispersant` |  | échantillon | La position d'une bande plasmon dépend de l'indice du milieu, celle d'une bande de transfert de charge ou d'un colorant de la polarité et du pH ; le solvant fixe aussi la limite basse de transparence (eau vers 190 nm, toluène vers 285 nm). Une comparaison de maxima entre articles demande le même milieu. | R7 |
| **Température de mesure**<br/>`measurement_temperature` | °C | acquisition | La bande interdite des semi-conducteurs diminue quand la température augmente, et les équilibres chimiques suivis par colorimétrie dépendent de la température. Elle est donnée dans 4 mesures v2 (hors grille), le plus souvent pour des dosages. | R6 |
| **Logiciel ou procédure d'ajustement**<br/>`software` |  | traitement des données | Des procédures automatiques (GapExtractor, ajustement sigmoïde de Zanatta) réduisent l'arbitraire du choix de la droite ; les citer permet de refaire le calcul. Donné dans 1 mesure v2 (hors grille). | R5, R2 |

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **R1** : Article fondateur de la représentation dite de Tauc pour extraire une bande interdite optique du bord d'absorption.
- **R2** : Critique des extrapolations de α² et α^1/2 et proposition d'un ajustement sigmoïde (Boltzmann) applicable aux gaps directs, indirects et amorphes ; relie la largeur du bord au désordre.
- **R3** : Montre l'erreur commise en extrapolant la courbe de Tauc d'un photocatalyseur modifié sans tenir compte de l'absorption ajoutée ; procédure avec ligne de base.
- **R4** : Théorie à deux constantes (absorption, diffusion) de la réflexion d'une couche diffusante, à l'origine de la fonction F(R) = (1 − R)²/2R utilisée pour les poudres.
- **R5** : Montre que l'extrapolation simple de Tauc est inadaptée aux échantillons à plusieurs phases absorbantes ; propose une ligne de base et un algorithme (GapExtractor) testés sur ZnO-Al2O3, ZnO-CoO et ZnO-CdO. Seul le premier auteur a été relevé : liste complète à compléter.
- **R6** : Réajustement de nombreuses courbes de Tauc publiées pour ZnO : dispersion des gaps selon le domaine de la droite et la forme du bord, critère de qualité de l'ajustement.
- **R7** : Description des exigences de performance spectrophotométrique et vérification de l'adéquation d'un appareil à une méthode donnée ; vise surtout les spectrophotomètres dispersifs en transmission, pas la réflexion diffuse, et n'est pas un test rigoureux d'intercomparaison.
- **R8** : Ligne directrice de validation d'une méthode d'analyse : spécificité, linéarité et domaine, exactitude, fidélité, limites de détection et de quantification.
- **R9** : Définitions IUPAC des capacités de détection et de quantification, de l'étalonnage et du rôle du blanc.

</details>
