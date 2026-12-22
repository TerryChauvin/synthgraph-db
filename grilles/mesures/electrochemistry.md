<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/electrochemistry.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/electrochemistry.md">Español</a></p>

# Mesures électrochimiques d'électrodes : voltampérométrie, charge-décharge galvanostatique, polarisation, électrocatalyse, capteurs

`electrochemistry` · [Retour aux grilles de mesure](README.md)

> Mesure les performances d'une électrode : capacité, cyclage, électrocatalyse, détection.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 19 essentiels, 4 recommandés |
| **Sources** | 8, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Elgrishi N., Rountree K. J., McCarthy B. D., Rountree E. S., Eisenhart T. T., Dempsey J. L., A practical beginner's guide to cyclic voltammetry, Journal of Chemical Education 95 (2018) 197–206. | revue | [DOI](https://doi.org/10.1021/acs.jchemed.7b00361) | pas encore |
| R2 | Wei C., Rao R. R., Peng J., Huang B., Stephens I. E. L., Risch M., Xu Z. J., Shao-Horn Y., Recommended practices and benchmark activity for hydrogen and oxygen electrocatalysis in water splitting and fuel cells, Advanced Materials 31 (2019) 1806296. | revue | [DOI](https://doi.org/10.1002/adma.201806296) | pas encore |
| R3 | Stoller M. D., Ruoff R. S., Best practice methods for determining an electrode material's performance for ultracapacitors, Energy & Environmental Science 3 (2010) 1294–1301. | revue | [DOI](https://doi.org/10.1039/C0EE00074D) | pas encore |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1149/2.0691614jes) | pas encore |
| R5 | Gogotsi Y., Penner R. M., Energy storage in nanomaterials – capacitive, pseudocapacitive, or battery-like?, ACS Nano 12 (2018) 2081–2083. | revue | [DOI](https://doi.org/10.1021/acsnano.8b01914) | pas encore |
| R6 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | revue | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | pas encore |
| R7 | Zheng W., iR compensation for electrocatalysis studies: considerations and recommendations, ACS Energy Letters 8 (2023) 1952–1958. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsenergylett.3c00366) | pas encore |
| R8 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | revue | [DOI](https://doi.org/10.1021/acscatal.6b00183) | pas encore |

## Explication

L'électrode contenant le matériau (électrode de travail) est polarisée dans un électrolyte, en montage à trois électrodes (référence et contre-électrode) ou en cellule complète à deux électrodes, et l'on mesure le courant en fonction du potentiel (voltampérométrie cyclique ou linéaire, polarisation), le potentiel en fonction du temps à courant imposé (charge-décharge galvanostatique, chronopotentiométrie) ou le courant à potentiel imposé (chronoampérométrie). On en tire des capacités, des capacités spécifiques, des rendements coulombiques, des surtensions, des pentes de Tafel, des nombres d'électrons échangés ou des sensibilités de capteur. Toutes ces grandeurs dépendent de la préparation de l'électrode (masse, formulation, support), de l'électrolyte, de l'échelle de potentiel et des corrections appliquées (chute ohmique, courant capacitif).

**Ce que la grille couvre.** Inclus : CV, LSV, voltampérométrie différentielle à impulsions, GCD, cyclage de batteries et de supercondensateurs en demi-cellule ou cellule complète de laboratoire, électrocatalyse (HER, OER, ORR, CO2RR) sur électrode fixe ou tournante (RDE, RRDE), Mott-Schottky, capteurs électrochimiques, impédance faite sur une électrode dans un électrolyte liquide (Rs, Rct). Exclus : l'impédance d'une pastille d'électrolyte solide entre contacts bloquants (impedance_spectroscopy), la résistivité d'un film ou d'une pastille (electrical_measurement), le test d'un dispositif complet fini (cellule solaire, LED, batterie commerciale : device_test), l'électrosynthèse (electrochemical_synthesis).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Capacité spécifique d'une électrode de batterie** `specific_capacity` | mAh/g | Charge passée pendant une demi-période galvanostatique Q = I·t rapportée à la masse de matière active, au cycle et au régime indiqués. | R4, R5 |
| **Capacité spécifique (comportement capacitif)** `specific_capacitance` | F/g | GCD : C = I·Δt/(m·ΔV) hors chute IR ; CV : C = ∫I dV/(2·m·v·ΔV) ; préciser électrode ou cellule (facteur 4 en cellule symétrique). | R3, R5 |
| **Rendement coulombique** `coulombic_efficiency` | % | Rapport de la charge de décharge à la charge de charge (ou l'inverse pour une anode) au même cycle. | R4 |
| **Rétention de capacité ou d'activité après n cycles ou t heures** `retention_stability` | % | Capacité ou courant au cycle n rapporté à la valeur initiale (ou au maximum, à préciser), sous le protocole déclaré. | R4, R2 |
| **Surtension à densité de courant donnée et pente de Tafel** `overpotential_tafel` | mV ; mV/déc | η = E(RHE) − E° à j donnée (souvent 10 mA/cm²) après correction iR ; pente de Tafel = dη/dlog j dans une zone cinétique sans limitation de transport. | R2, R7 |
| **Potentiel caractéristique (pics redox, plateau, potentiel de début)** `voltage_window_potential` | V | Lecture sur la CV ou la courbe galvanostatique, avec l'échelle de référence ; le potentiel de début dépend du seuil de courant choisi. | R1 |
| **Résistances tirées d'une impédance d'électrode (Rs, Rct)** `impedance_resistance` | Ω | Ajustement d'un circuit équivalent (Randles avec élément à phase constante) au spectre mesuré à un potentiel donné. | R6 |
| **Nombre d'électrons échangés (ORR)** `electron_transfer_number` |  | Pente de Koutecky-Levich (1/j vs ω^−1/2) ou rapport des courants disque et anneau en RRDE n = 4·Id/(Id + Ir/N) avec l'efficacité de collecte N. | R2 |
| **Proportion de peroxyde formée (RRDE)** `peroxide_yield` | % | %HO2− = 200·(Ir/N)/(Id + Ir/N) au potentiel indiqué. | R2 |
| **Densité de courant limite (RDE)** `limiting_current_density` | mA/cm² | Plateau de la LSV à un potentiel et une vitesse de rotation donnés, rapporté à la surface géométrique. | R2 |
| **Capacité de double couche (Cdl)** `double_layer_capacitance` | mF/cm² | Pente de (ja − jc)/2 en fonction de la vitesse de balayage dans une zone non faradique. | R2 |
| **Potentiel de bande plate (Mott-Schottky)** `band_edge_potential` | V | Intersection de 1/C² en fonction du potentiel avec l'axe des potentiels, à fréquence fixée ; suppose une jonction idéale. |  |
| **Rendement faradique, activité massique ou spécifique** `catalytic_performance` | % ; A/g | Charge convertie en produit dosé rapportée à la charge totale ; courant à potentiel donné rapporté à la masse ou à l'ECSA. | R2, R8 |
| **Sensibilité, limite de détection et domaine linéaire d'un capteur** `analytical_sensitivity` | µA/(µM·cm²) | Pente de la droite d'étalonnage du courant en fonction de la concentration ; LOD = 3σ(blanc)/pente. |  |
| **Coefficient de diffusion apparent (Randles-Sevcik, GITT)** `diffusion_coefficient` | cm²/s | Pente du courant de pic en fonction de v^1/2 (Randles-Sevcik) ou analyse des transitoires GITT ; suppose une surface et une concentration connues. | R1 |

## Réglages

### Essentiels (19)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Technique (CV, LSV, GCD, chronoampérométrie, chronopotentiométrie, DPV, EIS, RDE/RRDE, Mott-Schottky) et potentiostat**<br/>`electrochemical_technique` |  | acquisition | La même grandeur (capacité, activité) prend des valeurs différentes selon qu'elle est tirée d'une CV ou d'une GCD, d'une LSV ou d'une mesure à l'état stationnaire ; la technique fixe donc la définition du résultat. Le modèle de potentiostat dit la précision du courant et la compensation ohmique disponible. | R1, R2 |
| **Montage : deux ou trois électrodes, type de cellule (bécher, cellule en H, pile bouton CR2032, cellule Swagelok), séparateur, volume d'électrolyte**<br/>`cell_configuration` |  | instrument | En trois électrodes, on mesure une seule électrode et la fenêtre de potentiel est celle de cette électrode ; en deux électrodes (supercondensateur symétrique, pile bouton), la capacité et la tension portent sur la cellule entière. Stoller et Ruoff montrent que les mesures en trois électrodes surestiment la capacité d'un matériau de supercondensateur ; Long et al. standardisent l'assemblage des piles boutons (séparateur, volume d'électrolyte, pression) pour rendre les cyclages reproductibles. | R3, R4 |
| **Formulation de l'électrode : rapport matière active / additif conducteur / liant, nature du liant et du solvant, encre (Nafion), séchage, calandrage, épaisseur**<br/>`electrode_formulation`<br/>*seulement si : électrode à matériau actif déposé* |  | échantillon | Le carbone conducteur et le liant ajoutent leur propre capacité ou masquent celle du matériau ; un rapport 80/10/10 et un rapport 60/30/10 ne donnent pas la même capacité spécifique. L'épaisseur et la porosité de l'électrode commandent le transport ionique, et donc la tenue en régime. Pour l'électrocatalyse, la charge de catalyseur, le Nafion et le séchage de l'encre changent l'homogénéité du film et l'activité apparente (Wei et al.). | R3, R2, R4 |
| **Support ou collecteur de courant de l'électrode de travail (carbone vitreux, mousse de nickel, papier carbone, feuille de Cu ou d'Al, FTO)**<br/>`current_collector` |  | échantillon | Une mousse de nickel est elle-même active en OER et en milieu alcalin, et sa grande surface augmente le courant capacitif ; le carbone vitreux poli est inerte. Le support peut donc contribuer au courant attribué au matériau ; il faut le dire et, idéalement, mesurer le support nu. | R2 |
| **Masse de matière active (mg) ou charge surfacique (mg/cm²) de l'électrode de travail**<br/>`active_mass_loading`<br/>*seulement si : électrode à matériau actif déposé* | mg/cm² | échantillon | Toutes les grandeurs spécifiques (F/g, mAh/g, A/g) sont rapportées à cette masse ; une électrode très peu chargée (< 1 mg/cm²) donne des capacités spécifiques flatteuses qui ne se retrouvent pas dans une électrode réaliste (Stoller et Ruoff). Citée dans 33 mesures v2 sur 40, mais souvent sans préciser si la masse inclut le carbone et le liant. | R3, R5 |
| **Surface géométrique de l'électrode de travail**<br/>`active_area` | cm² | échantillon | Les densités de courant d'électrocatalyse (mA/cm²) et les surtensions à 10 mA/cm² sont rapportées à la surface géométrique ; sur une mousse ou un papier carbone, la surface réelle est beaucoup plus grande, d'où l'intérêt de donner aussi l'ECSA. Sans surface, une densité de courant ne se convertit pas en courant. | R2 |
| **Électrolyte : nature, concentration, pH, solvant et additifs, pureté**<br/>`electrolyte` |  | instrument | Le pH déplace les potentiels thermodynamiques (−0,059 V par unité de pH à 25 °C vs ENH) ; les impuretés de fer dans KOH changent l'activité OER des oxydes de nickel ; en batterie, le sel, les solvants et les additifs (FEC, VC) déterminent l'interphase et la tenue en cyclage. Citée dans 38 mesures v2 sur 40. | R2, R1 |
| **Gaz de saturation ou de barbotage de l'électrolyte (O2, N2, Ar, CO2) et durée**<br/>`purge_gas` |  | acquisition | En ORR, l'électrolyte saturé en O2 donne le courant faradique et la mesure sous N2 ou Ar donne le fond capacitif à soustraire ; en HER et OER, un électrolyte non désaéré ajoute la réduction de O2. Le gaz fixe la concentration de réactif dissous. | R2 |
| **Électrode de référence (Ag/AgCl, ECS, Hg/HgO, Li/Li+, RHE) et sa solution de remplissage**<br/>`reference_electrode` |  | instrument | Le potentiel n'a de sens que par rapport à une référence ; Hg/HgO convient en milieu alcalin, Ag/AgCl en milieu acide ou neutre, Li/Li+ en demi-pile de lithium, où la contre-électrode sert aussi de référence. Citée dans les 40 mesures v2. | R1, R2 |
| **Conversion d'échelle de potentiel (vers RHE ou ENH) : équation, valeur de la référence et étalonnage**<br/>`reference_conversion`<br/>*seulement si : potentiels convertis vers une autre référence (RHE…)* | V | traitement des données | Les surtensions d'électrocatalyse sont données vs RHE : E(RHE) = E(réf) + E°(réf) + 0,059 pH ; une valeur de E°(réf) ou un pH inexact déplace toutes les surtensions. Wei et al. recommandent d'étalonner la référence contre une électrode à hydrogène réversible dans l'électrolyte utilisé plutôt que d'appliquer une valeur tabulée. | R2 |
| **Contre-électrode (fil ou grille de Pt, tige de graphite, Li métal) et séparation éventuelle**<br/>`counter_electrode` |  | instrument | Une contre-électrode de platine peut se dissoudre et se redéposer sur l'électrode de travail pendant une HER ou un long cyclage, ce qui fausse l'activité d'un catalyseur sans métal noble ; Wei et al. recommandent le graphite ou un compartiment séparé. Citée dans les 40 mesures v2. | R2 |
| **Fenêtre de potentiel ou tensions de coupure**<br/>`potential_window` | V | acquisition | La capacité d'une électrode augmente avec la largeur de la fenêtre, qui peut englober des réactions parasites (dégagement de gaz, décomposition de l'électrolyte) ; en batterie, les tensions de coupure fixent la capacité accessible et la dégradation. Absente dans 19 mesures v2 sur 40. | R5, R4 |
| **Vitesse de balayage en potentiel**<br/>`scan_rate`<br/>*seulement si : voltampérométrie* | mV/s | acquisition | En CV, le courant capacitif croît avec la vitesse et le courant diffusionnel avec sa racine carrée ; la capacité tirée d'une CV diminue quand la vitesse augmente. En électrocatalyse, une LSV trop rapide ajoute du courant capacitif à la courbe de polarisation. Absente dans 30 mesures v2 sur 40, c'est la case la plus omise. | R1, R2 |
| **Densité de courant de charge-décharge ou régime C (et sa base : par g de matière active, par cm²)**<br/>`current_density`<br/>*seulement si : mesure galvanostatique* | A/g | acquisition | La capacité baisse quand le courant augmente (tenue en régime) ; une capacité sans courant n'est pas interprétable. Le régime C dépend de la capacité prise comme référence (théorique ou mesurée), qu'il faut indiquer. Absente dans 24 mesures v2 sur 40. | R3, R4 |
| **Protocole de cyclage ou de stabilité : cycles de formation, nombre de cycles, repos, régimes successifs, durée de chronopotentiométrie**<br/>`cycling_protocol`<br/>*seulement si : cyclage ou essai de stabilité* |  | acquisition | La rétention de capacité dépend du nombre et du régime des cycles de formation et des tensions de coupure ; une stabilité d'électrocatalyseur de 10 h à 10 mA/cm² n'est pas comparable à 1 000 cycles de CV accélérés. Long et al. montrent qu'un protocole fixé et des cycles de formation définis sont indispensables pour comparer des piles boutons. | R4, R2 |
| **Vitesse de rotation de l'électrode tournante (RDE, RRDE)**<br/>`rotation_rate`<br/>*seulement si : électrode tournante (RDE, RRDE)* | rpm | acquisition | Le courant limité par la diffusion varie comme la racine carrée de la vitesse de rotation (Levich) ; l'analyse de Koutecky-Levich et le nombre d'électrons exigent plusieurs vitesses. Vue hors grille dans 5 mesures v2. | R2 |
| **Correction de chute ohmique : résistance non compensée (méthode : EIS, interruption de courant), pourcentage compensé, en direct ou a posteriori**<br/>`ir_compensation` | % | traitement des données | À 10–100 mA/cm², une résistance non compensée de quelques ohms déplace le potentiel de dizaines de mV : la surtension et la pente de Tafel publiées dépendent de la correction. Zheng (2023) recommande de dire comment Ru est mesurée et quelle fraction est compensée ; une compensation à 100 % en direct peut faire osciller le potentiostat. | R7, R2 |
| **Formule et base de calcul de la capacité ou de la capacité spécifique (CV ou GCD, masse d'une électrode ou des deux, exclusion de la chute IR, F/g ou mAh/g)**<br/>`capacity_calculation_basis`<br/>*seulement si : capacité ou capacitance rapportée* |  | traitement des données | Une capacité spécifique tirée d'une GCD par C = I·Δt/(m·ΔV) change d'un facteur 4 selon qu'on rapporte à une électrode ou à la cellule symétrique ; Gogotsi et Penner rappellent qu'une capacité en F/g n'a de sens que pour une réponse capacitive (V linéaire en t) et qu'un matériau de type batterie se décrit en mAh/g. La formule doit être explicite. | R5, R3 |
| **Normalisation de l'activité électrocatalytique (surface géométrique, masse, ECSA par Cdl, BET) et méthode d'ECSA (domaine non faradique, vitesses, capacité spécifique de référence)**<br/>`activity_normalization`<br/>*seulement si : activité électrocatalytique rapportée* |  | traitement des données | La même courbe donne des classements de catalyseurs différents selon la normalisation ; l'ECSA par capacité de double couche suppose une capacité spécifique de référence par cm² de surface réelle, rarement justifiée pour le matériau étudié. Wei et al. demandent de déclarer la normalisation et la méthode d'estimation de surface. | R2, R8 |

### Recommandés (4)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Potentiel imposé (chronoampérométrie, impédance, électrolyse) et son échelle**<br/>`applied_potential` | V | acquisition | Une stabilité ou un rendement faradique n'a de sens qu'au potentiel donné ; une impédance d'électrode dépend du potentiel continu auquel elle est mesurée. Vu hors grille dans 5 mesures v2. | R2, R6 |
| **Correction du courant de fond (soustraction du courant capacitif, de la mesure sous N2, moyenne des balayages aller et retour)**<br/>`background_correction` |  | traitement des données | En ORR et OER, le courant capacitif de la couche et du support s'ajoute au courant faradique ; Wei et al. recommandent de soustraire la courbe sous gaz inerte ou de moyenner les balayages pour obtenir l'activité intrinsèque. | R2 |
| **Température de la cellule**<br/>`measurement_temperature` | °C | acquisition | La conductivité de l'électrolyte, la cinétique et les potentiels d'équilibre dépendent de la température ; un cyclage de batterie à 25 ou à 45 °C donne des dégradations différentes. Vue hors grille dans 14 mesures v2, c'est le réglage hors grille le plus fréquent. | R4 |
| **Nombre d'électrodes ou de cellules mesurées et dispersion**<br/>`replicates` |  | acquisition | Long et al. montrent que la dispersion entre piles boutons nominalement identiques est importante et exige plusieurs cellules et une statistique ; une seule cellule ne permet pas d'affirmer qu'un dopage améliore la rétention de quelques pour-cent. | R4 |

<details>
<summary>Ce que chaque source apporte (8)</summary>

- **R1** : Guide de la voltampérométrie cyclique : rôle de la vitesse de balayage, de l'électrolyte support, de la référence et de son étalonnage, de la chute ohmique, et lecture des voltampérogrammes.
- **R2** : Protocoles pour HER, HOR, OER et ORR : conception de la cellule, électrodes de référence et contre-électrodes, préparation de l'électrode de travail, correction ohmique et du courant capacitif, estimation de la surface, activités spécifiques et massiques de référence.
- **R3** : Méthodes de mesure des supercondensateurs : montage à deux électrodes de préférence à trois, masse et épaisseur d'électrode comparables à un dispositif réel ; une électrode très mince ou très peu chargée surestime la capacité.
- **R4** : Standardise l'assemblage des piles boutons et les protocoles de cyclage (formation, régimes, nombre de cellules) ; montre que la reproductibilité des piles boutons exige des paramètres d'assemblage fixés et une statistique sur plusieurs cellules.
- **R5** : Éditorial qui rappelle qu'une capacité en F/g n'a de sens que pour un comportement capacitif ; un matériau de type batterie se décrit en mAh/g ; critères de forme des voltampérogrammes et des courbes galvanostatiques.
- **R6** : Tutoriel complet : linéarité et amplitude du signal, stationnarité, validation des spectres (Kramers-Kronig), circuits équivalents et éléments à phase constante, exemples en énergie et en capteurs.
- **R7** : Recommandations sur la mesure de la résistance non compensée et le choix de la compensation (en direct ou a posteriori, pourcentage) : une correction mal déclarée change la surtension rapportée.
- **R8** : Perspective sur la comparaison équitable des catalyseurs (hétérogènes, moléculaires, électrocatalyse) : mesures en régime cinétique, normalisation par site, matériaux de référence, documentation et partage des données.

</details>
