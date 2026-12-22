<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/EPR.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/EPR.md">Español</a></p>

# Résonance paramagnétique électronique (RPE, ESR) en onde continue

`EPR` · [Retour aux grilles de mesure](README.md)

> Détecte les électrons non appariés : radicaux, lacunes, ions de métaux de transition.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 10 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Weil J. A., Bolton J. R., Electron Paramagnetic Resonance: Elementary Theory and Practical Applications, 2e édition, Wiley-Interscience, Hoboken, 2007. | livre de référence | [lien](https://www.wiley-vch.de/en/areas-interest/natural-sciences/electron-paramagnetic-resonance-978-0-471-75496-1) | pas encore |
| R2 | Stoll S., Schweiger A., EasySpin, a comprehensive software package for spectral simulation and analysis in EPR, Journal of Magnetic Resonance 178 (2006) 42–55. | article fondateur | [DOI](https://doi.org/10.1016/j.jmr.2005.08.013) | pas encore |
| R3 | Eaton G. R., Eaton S. S., Barr D. P., Weber R. T., Quantitative EPR, Springer, Vienne, 2010. | livre de référence | [DOI](https://doi.org/10.1007/978-3-211-92948-3) | pas encore |
| R4 | Kon H., Recommendation for EPR/ESR nomenclature and conventions for presenting experimental data in publications (Recommendations 1989), Pure and Applied Chemistry 61 (1989) 2195–2200. | recommandation | [DOI](https://doi.org/10.1351/pac198961122195) | pas encore |

## Explication

Un échantillon contenant des espèces à électrons non appariés (ions de métaux de transition et de terres rares, radicaux, électrons piégés, lacunes chargées) est placé dans une cavité résonante soumise à une micro-onde de fréquence fixe (bande X vers 9,4 GHz, Q vers 34 GHz) ; on balaye le champ magnétique et on enregistre, par détection synchrone d'une modulation de champ, la dérivée de l'absorption. La position (facteur g), les structures hyperfines et fines et la forme des raies identifient l'espèce et son environnement ; l'intégrale double, comparée à un étalon, donne le nombre de spins.

**Ce que la grille couvre.** Inclus : RPE en onde continue en bandes X et Q, à température ambiante ou cryogénique, sous irradiation (photo-RPE), avec piégeage de radicaux (DMPO, TEMP), quantification de spins. Exclus : RPE pulsée (ESEEM, HYSCORE, DEER) et double résonance (ENDOR), à traiter comme variantes si elles apparaissent ; RMN (grille NMR) ; magnétométrie (grille magnetometry).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Paramètres de structure fine (D, E) d'un centre à grand spin** `epr_zfs_parameter` | MHz ou cm−1 | Obtenus par simulation du spectre de poudre avec un hamiltonien de spin incluant le terme de structure fine (EasySpin) ; hypothèses : spin et symétrie du centre, distribution de D et E, largeurs. Le signe de D demande souvent une mesure à basse température ou à haute fréquence. | R2, R1 |
| **État d'oxydation ou de spin d'un ion paramagnétique** `oxidation_state` |  | Déduit de la présence d'un signal caractéristique (Cu2+ à quatre raies hyperfines, Fe3+ à g ≈ 4,3, Mn2+ à six raies, Ti3+ sous g = 2) et de son absence pour les états diamagnétiques ou silencieux en RPE. Hypothèses : température suffisamment basse pour voir l'espèce, pas de saturation ; l'absence de signal ne prouve pas l'absence de l'ion. | R1 |
| **Signal attribué à des lacunes d'oxygène ou électrons piégés** `oxygen_vacancy_evidence` |  | Raie isotrope vers g ≈ 2,00 attribuée à des électrons piégés sur des lacunes ; son intensité relative sert d'indicateur de concentration. Hypothèse d'attribution discutée (radicaux carbonés, O2−, centres de surface donnent des signaux voisins) : il faut g mesuré avec étalon, température et puissance, et idéalement une quantification de spins. | R1, R3 |
| **Facteur g** `g_factor` | sans unité |  |  |
| **Concentration de spins** `spin_concentration` | spins/g |  |  |

## Réglages

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Fréquence micro-onde mesurée (bande)**<br/>`microwave_frequency` | GHz | acquisition | Le facteur g se calcule par g = hν/(μB·B) : sans la fréquence mesurée au fréquencemètre, un champ de résonance ne donne pas g. Changer de bande sépare les effets de g (qui varient avec le champ) des couplages hyperfins (qui n'en dépendent pas). Donnée dans les 2 mesures v2. | R1, R4 |
| **Puissance micro-onde (ou atténuation)**<br/>`microwave_power` | mW | acquisition | Le signal croît comme la racine de la puissance tant que l'espèce n'est pas saturée ; au-delà, il plafonne puis s'élargit, et des espèces à relaxation lente (radicaux, électrons piégés à basse température) disparaissent relativement aux autres. Une quantification ou une comparaison d'intensités demande une puissance sous la saturation, vérifiée par une courbe de saturation (Eaton et coll.). Donnée dans 2 mesures v2 (hors grille). | R3, R4 |
| **Amplitude de modulation du champ**<br/>`modulation_amplitude` | G ou mT | acquisition | Une amplitude de modulation trop grande devant la largeur de raie déforme et élargit la raie et efface les structures hyperfines ; une amplitude trop petite réduit le signal. L'intensité varie avec l'amplitude, si bien que deux spectres ne se comparent qu'à amplitude égale. La recommandation IUPAC demande de la rapporter ; donnée dans 2 mesures v2 (hors grille). | R3, R4 |
| **Température de mesure (et mode de régulation)**<br/>`measurement_temperature` | K | acquisition | L'intensité d'un paramagnétique varie en 1/T (loi de Curie) ; beaucoup d'ions (Co2+, Ti3+, Fe2+…) ont une relaxation si rapide qu'ils ne sont visibles qu'à 4–77 K ; la saturation dépend aussi de la température. Un spectre à l'ambiante et un spectre à 77 K ne comparent pas les mêmes espèces. Donnée dans les 2 mesures v2. | R1, R4 |
| **Étalon de champ et de g (DPPH, Mn2+ dans MgO, gaussmètre)**<br/>`calibration_reference` |  | étalonnage | Le champ affiché par l'électroaimant n'est pas exact à mieux que quelques gauss sans étalonnage ; les signaux de lacunes ou d'électrons piégés près de g = 2,00 se distinguent par des écarts de quelques millièmes, de l'ordre de l'erreur de calage. La recommandation IUPAC demande la méthode de mesure de g et son incertitude. | R4, R1 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Spectromètre et cavité (type de résonateur, facteur de qualité)**<br/>`instrument_model` |  | instrument | Le résonateur (rectangulaire, cylindrique, à double cavité) fixe la distribution du champ micro-onde B1 et du champ de modulation dans l'échantillon, donc l'intensité par spin : Eaton et coll. en font un facteur majeur de la quantification. La recommandation IUPAC de Kon demande de préciser le type de résonateur. | R3, R4 |
| **Fréquence de modulation**<br/>`modulation_frequency` | kHz | acquisition | 100 kHz est l'usage ; pour des raies très fines, la fréquence de modulation ajoute des bandes latérales et élargit la raie. Elle entre aussi dans la réponse du détecteur, donc dans la quantification. | R3 |
| **Plage de champ balayée (centre et largeur)**<br/>`field_range` | G ou mT | acquisition | Les espèces à grand spin (Fe3+ à g ≈ 4,3, Mn2+ avec ses transitions interdites, centres à structure fine) s'étendent sur des milliers de gauss ; un balayage étroit centré sur g ≈ 2 ne les voit pas et ne permet pas de conclure à leur absence. La double intégration demande des bases de chaque côté du signal. Donnée dans 2 mesures v2 (hors grille). | R1, R3 |
| **Constante de temps, temps de conversion et nombre de balayages**<br/>`signal_time_constant` | ms | acquisition | Une constante de temps trop longue devant la durée de balayage d'une raie la déplace et la déforme ; le filtrage fait partie des éléments que la recommandation IUPAC demande de rapporter. Le nombre de balayages fixe le bruit, donc la limite de détection des espèces minoritaires. | R4, R3 |
| **Étalon de concentration de spins (nature, quantité, même géométrie et mêmes réglages)**<br/>`spin_quantification_standard` | spins | étalonnage | Le nombre de spins se déduit du rapport des intégrales doubles de l'échantillon et d'un étalon mesuré dans le même tube, à la même position et avec les mêmes réglages ; Eaton et coll. détaillent le choix de l'étalon, la position dans la cavité et les corrections de spin et de température. Essentiel quand une concentration de spins ou de lacunes est donnée. | R3 |
| **Préparation (masse, hauteur dans le tube, dilution, solvant gelé, dégazage)**<br/>`sample_preparation` |  | échantillon | La masse et la hauteur d'échantillon dans la cavité conditionnent l'intensité, et une poudre conductrice ou un solvant polaire (eau) absorbent la micro-onde et réduisent le facteur de qualité. Pour comparer des intensités entre échantillons, il faut la masse ; elle est rarement donnée. | R3, R4 |
| **Tube ou cellule (quartz, diamètre, cellule plate pour solutions aqueuses)**<br/>`sample_container` |  | échantillon | Un tube en verre ordinaire donne lui-même un signal ; un tube trop large chargé d'eau détruit la résonance de la cavité. Le diamètre fixe aussi le volume actif, donc la sensibilité et la quantification. | R3 |
| **Irradiation in situ (source, longueur d'onde, puissance, durée) pour la photo-RPE**<br/>`in_situ_irradiation`<br/>*seulement si : RPE sous irradiation (photo-RPE)* |  | acquisition | En photocatalyse, les signaux d'électrons piégés (Ti3+) ou de trous apparaissent sous irradiation et décroissent à l'arrêt : leur intensité dépend de la source, de la puissance et du temps d'irradiation avant la mesure. Sans ces réglages, l'effet d'un dopage sur la séparation des charges ne se compare pas. | R1 |
| **Piège à radicaux (DMPO, TEMP, BMPO) : concentration, solvant, temps avant mesure**<br/>`spin_trap` | mmol/L | échantillon | Les adduits DMPO–OH ou DMPO–OOH servent à identifier les espèces actives ; leur signal dépend de la concentration de piège, du solvant (eau ou méthanol pour le superoxyde), du temps d'irradiation et de la stabilité de l'adduit. Un signal DMPO–OH peut aussi venir de la décomposition d'autres adduits. Essentiel pour toute conclusion sur les radicaux formés. | R1 |
| **Simulation ou ajustement des spectres (hamiltonien de spin, logiciel, paramètres ajustés)**<br/>`fitting` |  | traitement des données | Les valeurs de g, des couplages hyperfins et des paramètres de structure fine (D, E) d'une poudre ne se lisent pas directement sur la dérivée : elles viennent d'une simulation, aujourd'hui souvent avec EasySpin. Le modèle (spin, isotopes, largeurs, distribution de paramètres) doit être donné pour que les valeurs soient reproduites. | R2, R1 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Manuel de référence : facteur g, couplages hyperfins, structure fine, effets de la température et de la relaxation, applications en chimie. Fond pour toute la grille.
- **R2** : Logiciel de simulation des spectres RPE en solution et à l'état solide, utilisé pour tirer g, A, D et E des spectres de poudre.
- **R3** : Ouvrage sur la quantification : choix de l'étalon, résonateur (Q, B1, champ de modulation), saturation par la puissance, position de l'échantillon, réglages d'acquisition.
- **R4** : Recommandation IUPAC sur la terminologie et les données à donner dans une publication RPE : matrice et concentration, température et sa régulation, résonateur, fréquence, puissance et saturation, modulation, méthode de mesure de g et incertitude, filtrage.

</details>
