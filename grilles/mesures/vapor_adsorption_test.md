<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/vapor_adsorption_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/vapor_adsorption_test.md">Español</a></p>

# Essai d'adsorption d'un gaz ou d'une vapeur (isotherme, percée en colonne, cyclage) pour une application

`vapor_adsorption_test` · [Retour aux grilles de mesure](README.md)

> Mesure ce qu'un matériau retient d'un gaz ou d'une vapeur, à l'équilibre ou en colonne.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 5 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Thommes M., Kaneko K., Neimark A. V., Olivier J. P., Rodriguez-Reinoso F., Rouquerol J., Sing K. S. W., Physisorption of gases, with special reference to the evaluation of surface area and pore size distribution (IUPAC Technical Report), Pure and Applied Chemistry 87 (2015) 1051–1069. | recommandation | [lien](https://www.posmat.cefetmg.br/wp-content/uploads/sites/120/2017/11/IUPAC_Recommendations_gas_sorption_2015.pdf) | pas encore |
| R2 | Wilkins N. S., Rajendran A., Measurement of competitive CO2 and N2 adsorption on Zeolite 13X for post-combustion CO2 capture, Adsorption 25 (2019) 115–133. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1007/s10450-018-00004-2) | pas encore |
| R3 | Canivet J., Fateeva A., Guo Y., Coasne B., Farrusseng D., Water adsorption in MOFs: fundamentals and applications, Chemical Society Reviews 43 (2014) 5594–5617. | revue | [DOI](https://doi.org/10.1039/C4CS00078A) | pas encore |
| R4 | Nuhnen A., Janiak C., A practical guide to calculate the isosteric heat/enthalpy of adsorption via adsorption isotherms in metal–organic frameworks, MOFs, Dalton Transactions 49 (2020) 10295–10307. | revue | [DOI](https://doi.org/10.1039/D0DT01784A) | pas encore |

## Explication

On mesure la quantité d'un gaz (CO2, CH4, H2) ou d'une vapeur (eau, solvant organique) retenue par un solide à une température proche de celle de l'usage, soit à l'équilibre en fonction de la pression (isotherme volumétrique ou gravimétrique, sorption dynamique de vapeur), soit en écoulement à travers un lit fixe (courbe de percée), soit au cours de cycles adsorption-désorption. Les résultats sont des capacités, des sélectivités, des enthalpies d'adsorption, des temps de percée et des rétentions de capacité ; ils dépendent de l'activation du solide, de la température, de la pression partielle et, en lit, de la cinétique et de l'hydrodynamique.

**Ce que la grille couvre.** Inclus : isothermes de CO2, CH4, H2, N2 entre ≈ 195 et 350 K pour le stockage ou la séparation, sorption d'eau et de vapeurs organiques (gravimétrique, DVS, volumétrique), courbes de percée en lit fixe de mélanges, cyclage thermique ou en pression. Exclus : l'isotherme cryogénique exploitée pour la texture (BET) ; l'adsorption d'un soluté en phase liquide (adsorption_test) ; la chimisorption programmée en température (TPD_TPR).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Capacité d'adsorption à pression et température données** `adsorption_capacity` | mmol/g | Quantité adsorbée lue sur l'isotherme, ou intégrale de la courbe de percée n = (F/m)·∫(1 − C/C0) dt moins le temps mort ; préciser excès ou absolue, gaz pur ou mélange. | R2, R4 |
| **Temps de percée** `breakthrough_time` | min | Temps où la concentration en sortie atteint un seuil (souvent 5 % de C0) ; dépend de la masse, du débit et de la cinétique, d'où l'expression par gramme d'adsorbant. | R2 |
| **Enthalpie isostérique d'adsorption (Qst)** `thermodynamic_parameter` | kJ/mol | Clausius-Clapeyron sur deux ou trois isothermes ajustées à températures voisines, ou méthode du viriel, à quantité adsorbée constante ; ne pas extrapoler à recouvrement nul hors des données. | R4 |
| **Rétention de capacité après n cycles** `retention_stability` | % | Capacité au cycle n rapportée à la capacité initiale, à conditions de régénération déclarées. | R3 |
| **Allure de l'isotherme de vapeur (marche, hystérésis, classification IUPAC)** `isotherm_type` |  | Lecture qualitative : position de la marche d'adsorption d'eau en humidité relative (hydrophilie), présence d'hystérésis ; renseigne sur le mécanisme de remplissage. | R3, R1 |
| **Sélectivité d'adsorption entre deux gaz (IAST ou rapport des capacités)** `adsorption_selectivity` |  | Rapport (q1/q2)/(p1/p2) calculé par la théorie de la solution adsorbée idéale à partir d'isothermes de gaz purs ajustées, ou mesuré en percée de mélange ; préciser la composition et la pression. | R2 |

## Réglages

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Gaz ou vapeur adsorbé (et composition du mélange pour une percée)**<br/>`adsorbate` |  | instrument | La capacité et la sélectivité dépendent entièrement de la molécule et, pour un mélange, de la composition (CO2/N2 15/85 pour un gaz de combustion, humidité relative de l'air) ; une capacité de CO2 pur n'est pas une capacité en mélange. Cité dans les 7 mesures v2. | R2, R3 |
| **Température de l'isotherme ou du lit**<br/>`measurement_temperature` | K | acquisition | L'adsorption physique est exothermique : la capacité diminue quand la température augmente ; deux à trois isothermes à températures voisines servent à calculer l'enthalpie isostérique. La température du lit en percée varie pendant l'adsorption (front thermique). Citée dans les 7 mesures v2. | R4, R2 |
| **Domaine de pression ou de pression relative (humidité relative) et nombre de points**<br/>`pressure_range` | kPa | acquisition | Une capacité n'a de sens qu'à une pression donnée (CO2 à 0,15 bar pour un gaz de combustion, à 1 bar pour un criblage) ; pour l'eau, la position de la marche d'adsorption en humidité relative est la grandeur d'intérêt et doit être couverte par assez de points. Cité dans 6 mesures v2 sur 7. | R4, R3 |
| **Activation avant mesure (température, durée, vide ou gaz de balayage)**<br/>`pretreatment` |  | échantillon | Comme pour la physisorption, l'eau ou le solvant résiduels occupent les sites et les pores ; pour l'eau elle-même, l'état initial (sec ou pré-humidifié) change l'isotherme. Les MOF peuvent se dégrader au premier contact avec l'eau : l'activation et l'état initial sont indissociables de la mesure. Cité dans les 7 mesures v2. | R3, R1 |
| **Masse d'adsorbant (et, en colonne, masse et hauteur de lit, diamètre de colonne)**<br/>`adsorbent_dose` | g | échantillon | En isotherme, la masse est la base de la capacité ; en percée, elle fixe avec le débit le temps de percée et le temps de séjour, et la géométrie du lit (rapport hauteur/diamètre, compacité) contrôle la dispersion axiale. Absente dans 5 mesures v2 sur 7, ce qui empêche de convertir un temps de percée en capacité. | R2 |
| **Débit total et gaz porteur en percée ou en cyclage**<br/>`carrier_gas_flow`<br/>*seulement si : mesure dynamique (courbe de percée)* | mL/min | acquisition | Le débit fixe la vitesse superficielle et donc la forme du front ; un débit trop élevé élargit la percée par limitation de transfert de matière et avance le temps de percée. La capacité tirée de la percée suppose un bilan de matière exact à ce débit. Absent dans 4 mesures v2 sur 7. | R2 |
| **Principe de mesure (volumétrique, gravimétrique, DVS, percée en lit fixe) et appareil**<br/>`measurement_mode` |  | instrument | La volumétrie et la gravimétrie mesurent la quantité en excès et doivent corriger la poussée ou le volume mort ; la percée mesure une capacité dynamique en mélange, qui diffère de la capacité d'équilibre si la cinétique est lente. Wilkins et Rajendran montrent que la percée donne une capacité fiable pour CO2 mais pas pour N2 sur la zéolithe 13X. | R2 |
| **Régénération entre cycles (température, vide, gaz de purge, durée) et nombre de cycles**<br/>`regeneration_procedure`<br/>*seulement si : cycles d'adsorption et de désorption* |  | acquisition | La rétention de capacité après cycles dépend de la sévérité de la régénération : une désorption incomplète fait chuter la capacité apparente, une régénération trop chaude dégrade le solide. Le nombre de cycles et la condition de régénération doivent accompagner toute rétention de capacité. | R3, R2 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Critère d'équilibre de chaque point (stabilité de masse ou de pression, durée)**<br/>`equilibration_interval` | min | acquisition | La sorption d'eau dans les micropores et les changements de structure (respiration de MOF) sont lents : un critère trop court sous-estime la capacité et crée de fausses hystérésis. Les appareils DVS utilisent un seuil de variation de masse par minute qu'il faut déclarer. | R3 |
| **Quantité en excès ou absolue, et correction de poussée ou de volume de squelette**<br/>`excess_absolute_correction` |  | traitement des données | À haute pression (stockage de H2 ou CH4), l'écart entre quantité en excès et quantité absolue devient important ; la correction suppose un volume de squelette (pycnométrie He) et une densité de phase adsorbée. Une capacité de stockage sans cette précision n'est pas comparable. | R4 |
| **Modèle d'isotherme ajusté (Langmuir simple ou double site, Toth, viriel) et méthode d'ajustement**<br/>`isotherm_fit_model` |  | traitement des données | La sélectivité IAST et l'enthalpie isostérique se calculent à partir d'isothermes ajustées ; le modèle et le domaine de pression conditionnent le résultat, et l'extrapolation hors du domaine mesuré est à proscrire (Nuhnen et Janiak). | R4, R2 |
| **Mode de détection et de calcul (capteur de pression, microbalance, spectromètre de masse ou analyseur en sortie de colonne)**<br/>`uptake_detection` |  | traitement des données | En percée, la concentration en sortie est suivie par spectrométrie de masse, chromatographie ou analyseur infrarouge ; le temps mort du montage et l'étalonnage du détecteur entrent dans le bilan de matière. Cité dans les 7 mesures v2. | R2 |
| **Blanc du montage (colonne vide ou remplie d'inerte, volume mort)**<br/>`blank_reference` |  | étalonnage | Le temps de percée d'un lit vide ou rempli de billes inertes donne le temps mort à soustraire avant de calculer la capacité ; sans lui, la capacité est surestimée, d'autant plus que la masse d'adsorbant est faible. | R2 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Recommandations IUPAC en vigueur : classification des isothermes (I à VI) et des boucles d'hystérésis (H1 à H5), choix de l'adsorbable (N2 à 77 K, Ar à 87 K, CO2 à 273 K), critères de choix du domaine BET pour les solides microporeux, méthodes NLDFT/QSDFT, limites de la méthode BJH. Référence de fond de la grille BET.
- **R2** : Compare isothermes volumétriques et gravimétriques et courbes de percée en colonne (22 °C, 0,98 bar) : la percée donne une capacité fiable pour CO2 mais pas pour N2 ; la désorption d'un lit saturé estime mieux l'adsorption compétitive.
- **R3** : Revue de l'adsorption d'eau dans les MOF : stabilité à l'eau, mécanismes (remplissage continu ou par marche, hystérésis, irréversibilité), cyclage et applications (pompes à chaleur, conduction protonique) ; plus de 60 MOF.
- **R4** : Calcul de l'enthalpie isostérique d'adsorption à partir de deux ou trois isothermes à températures voisines (Clausius-Clapeyron sur ajustement double-site, ou méthode du viriel) ; ne pas extrapoler hors du domaine mesuré.

</details>
