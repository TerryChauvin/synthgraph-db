<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/impedance_spectroscopy.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/impedance_spectroscopy.md">Español</a></p>

# Spectroscopie d'impédance d'un solide entre deux contacts (électrolytes solides, céramiques, diélectriques)

`impedance_spectroscopy` · [Retour aux grilles de mesure](README.md)

> Sépare la conduction des grains, des joints et des électrodes d'un solide avec un courant alternatif.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 3 recommandés |
| **Sources** | 2, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Irvine J. T. S., Sinclair D. C., West A. R., Electroceramics: characterization by impedance spectroscopy, Advanced Materials 2 (1990) 132–138. | article fondateur | [DOI](https://doi.org/10.1002/adma.19900020304) | pas encore |
| R2 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | revue | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | pas encore |

## Explication

On applique à une pastille ou un film placé entre deux électrodes une petite tension (ou un courant) sinusoïdale de fréquence variable et l'on mesure l'impédance complexe Z(ω). Les contributions du volume des grains, des joints de grains et des interfaces électrode-échantillon se séparent par leurs constantes de temps (capacités typiques de l'ordre du pF, du nF et du µF) et s'ajustent par un circuit équivalent. La conductivité se calcule à partir des résistances et de la géométrie, son évolution avec la température donne l'énergie d'activation (loi d'Arrhenius). La validité repose sur la linéarité, la stationnarité et une géométrie bien connue.

**Ce que la grille couvre.** Inclus : impédance de pastilles d'électrolytes solides (Li+, Na+, O2−, H+), de céramiques électroniques et diélectriques, de films entre électrodes, en fonction de la température et de l'atmosphère ; mesures de permittivité basse fréquence. Exclus : l'impédance d'une électrode dans un électrolyte liquide (Rs, Rct : electrochemistry), la permittivité micro-onde (microwave_vna), la résistivité continue à quatre pointes (electrical_measurement).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Conductivité ionique (volume, joints de grains, totale)** `conductivity` | S/cm | σ = L/(R·A) avec la résistance de la contribution concernée tirée de l'ajustement et le facteur géométrique ; la conductivité « spécifique » des joints de grains exige un modèle de microstructure (brick-layer). | R1 |
| **Résistances de volume, de joints de grains et d'interface** `impedance_resistance` | Ω | Diamètres des arcs du diagramme de Nyquist ou résistances du circuit équivalent ajusté. | R1, R2 |
| **Énergie d'activation de la conduction** `activation_energy` | eV | Pente de ln(σT) (ou ln σ) en fonction de 1/T (loi d'Arrhenius) sur un domaine sans transition de phase. | R1 |
| **Permittivité relative et pertes diélectriques** `dielectric` |  | ε′ = C·L/(ε0·A) tirée de la capacité ajustée ou de la partie imaginaire de l'admittance ; tan δ = ε″/ε′ à fréquence donnée. | R1 |

## Réglages

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Plage de fréquences balayée et nombre de points par décade**<br/>`frequency_range` | Hz | acquisition | La plage décide quelles contributions sont visibles : le demi-cercle du volume d'un bon conducteur ionique peut sortir au-delà de 1 MHz à température ambiante, et la réponse des électrodes bloquantes n'apparaît qu'aux basses fréquences. Citée dans les 3 mesures v2. | R1, R2 |
| **Amplitude du signal alternatif**<br/>`ac_amplitude` | mV | acquisition | L'analyse suppose une réponse linéaire : l'amplitude doit être assez faible pour rester linéaire (typiquement 10 à 100 mV sur une pastille) mais assez grande pour un bon rapport signal/bruit sur un échantillon résistif. Lazanas et Prodromidis rappellent de vérifier la linéarité. Absente dans 1 mesure v2 sur 3. | R2 |
| **Électrodes de contact : nature (Au, Pt, Ag pulvérisés ou en pâte, Li), dépôt, recuit, pression de serrage**<br/>`electrode_contacts` |  | échantillon | Des électrodes bloquantes (Au, Pt) font apparaître une capacité interfaciale aux basses fréquences ; des électrodes non bloquantes (Li sur un conducteur Li+) donnent une résistance d'interface. Un contact mal adhérent ajoute un arc parasite que l'on peut confondre avec les joints de grains. Citées dans les 3 mesures v2. | R1 |
| **Préparation de la pastille ou du film : pressage (pression, durée), frittage, densité relative, polissage**<br/>`sample_preparation` |  | échantillon | La conductivité totale d'un électrolyte solide dépend fortement de la densité relative et de la microstructure (porosité, joints de grains) : une pastille simplement pressée à froid et une pastille frittée à 95 % ne donnent pas la même conductivité. La densité relative doit accompagner toute conductivité. Citée dans les 3 mesures v2. | R1 |
| **Épaisseur et surface des électrodes utilisées pour le facteur géométrique L/A**<br/>`thickness_used` | mm ; cm² | traitement des données | σ = L/(R·A) : une erreur sur l'épaisseur ou sur la surface des électrodes (souvent plus petite que la face de la pastille) se reporte directement sur la conductivité. | R1 |
| **Températures de mesure, temps de stabilisation et sens du programme (chauffe ou refroidissement)**<br/>`measurement_temperature` | °C | acquisition | La conductivité ionique varie de plusieurs ordres de grandeur avec la température ; chaque point doit être stabilisé, et une hystérésis entre chauffe et refroidissement révèle une transition de phase ou une perte de solvant. Citée dans les 3 mesures v2. | R1 |
| **Atmosphère de mesure (air sec, argon, boîte à gants, humidité contrôlée)**<br/>`atmosphere` |  | acquisition | Les électrolytes sulfures s'hydrolysent à l'air, les conducteurs protoniques dépendent de l'humidité, les oxydes conducteurs mixtes de la pression d'oxygène ; la conductivité mesurée n'a de sens que dans l'atmosphère déclarée. Vue hors grille dans 1 mesure v2. | R1 |
| **Circuit équivalent ajusté (R‖CPE en série…), logiciel et attribution des arcs**<br/>`fitting`<br/>*seulement si : circuit équivalent ajusté* |  | traitement des données | Plusieurs circuits ajustent également bien un même spectre ; l'attribution d'un arc au volume ou aux joints de grains se justifie par l'ordre de grandeur de sa capacité (pF pour le volume, nF pour les joints, µF pour l'électrode, Irvine et al.). Le circuit et les capacités ajustées doivent être publiés avec les résistances. Vu hors grille dans 2 mesures v2. | R1, R2 |

### Recommandés (3)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Analyseur d'impédance et corrections (circuit ouvert, court-circuit, câbles, cellule)**<br/>`instrument_correction` |  | étalonnage | Aux hautes fréquences, l'inductance des câbles et la capacité parasite de la cellule déforment le spectre ; les corrections de circuit ouvert et de court-circuit sont nécessaires pour séparer un demi-cercle de volume au-delà de 1 MHz. | R2 |
| **Validation des spectres (transformée de Kramers-Kronig, répétabilité, stationnarité)**<br/>`data_validation` |  | traitement des données | Un échantillon qui évolue pendant le balayage (réaction avec l'électrode, absorption d'eau) donne un spectre non causal ; le test de Kramers-Kronig détecte ces dérives avant tout ajustement. | R2 |
| **Polarisation continue superposée**<br/>`dc_bias` | V | acquisition | Sur une jonction ou un semi-conducteur, une polarisation continue change les capacités de zone de charge d'espace et les résistances ; sur une pastille d'électrolyte, on mesure normalement à polarisation nulle, ce qu'il faut dire. | R2 |

<details>
<summary>Ce que chaque source apporte (2)</summary>

- **R1** : Article de référence de l'impédance des céramiques : séparation des contributions du volume, des joints de grains et des électrodes par leurs capacités (ordres de grandeur pF, nF, µF) et leurs fréquences caractéristiques.
- **R2** : Tutoriel complet : linéarité et amplitude du signal, stationnarité, validation des spectres (Kramers-Kronig), circuits équivalents et éléments à phase constante, exemples en énergie et en capteurs.

</details>
