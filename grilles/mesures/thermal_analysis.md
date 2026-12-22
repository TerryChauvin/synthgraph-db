<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/thermal_analysis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/thermal_analysis.md">Español</a></p>

# Analyse thermique (ATG, ATD, DSC)

`thermal_analysis` · [Retour aux grilles de mesure](README.md)

> Suit la masse et les échanges de chaleur pendant une chauffe (ATG, ATD, DSC).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 3 essentiels, 10 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Vyazovkin S., Chrissafis K., Di Lorenzo M. L., Koga N., Pijolat M., Roduit B., Sbirrazzuoli N., Suñol J. J., ICTAC Kinetics Committee recommendations for collecting experimental thermal analysis data for kinetic computations, Thermochimica Acta 590 (2014). | recommandation | [DOI](https://doi.org/10.1016/j.tca.2014.05.036) | pas encore |
| R2 | ISO 11358-1:2022, Plastics — Thermogravimetry (TG) of polymers — Part 1: General principles, ISO/TC 61/SC 5, 2022. | norme | [lien](https://www.iso.org/standard/79999.html) | pas encore |
| R3 | ASTM E1131-25, Standard Test Method for Compositional Analysis by Thermogravimetry, ASTM International, 2025. | norme | [DOI](https://doi.org/10.1520/E1131-25) | pas encore |
| R4 | Vyazovkin S. et al., ICTAC Kinetics Committee recommendations for performing kinetic computations on thermal analysis data, Thermochimica Acta (2011). | recommandation | sans lien | pas encore |

## Explication

L'ATG enregistre la masse d'un échantillon pendant un programme de température sous une atmosphère contrôlée ; la dérivée (DTG) sépare les étapes de perte de masse (eau, solvant, ligand, décomposition, combustion du carbone). L'analyse thermique différentielle (ATD) et la calorimétrie différentielle à balayage (DSC), souvent mesurées simultanément, détectent les effets thermiques sans perte de masse (fusion, transition vitreuse, cristallisation, transition de phase). Le couplage à un spectromètre de masse ou infrarouge identifie les gaz dégagés. Les températures caractéristiques dépendent de la vitesse de chauffe, de la masse, du creuset et du gaz.

**Ce que la grille couvre.** Inclus : ATG seule ou couplée (ATG-ATD, ATG-DSC, ATG-SM, ATG-IR), DSC seule, mesures isothermes, analyse de composition (taux de charge organique, teneur en carbone, cendres) et cinétique de décomposition. Exclus : la calcination de synthèse elle-même (thermal_treatment) ; la TPR et la TPD (TPD_TPR), qui suivent un gaz consommé ou désorbé plutôt qu'une masse ; la diffraction en température (XRD).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Perte de masse par étape et résidu final** `mass_loss_residue` | % | Différence de masse entre deux paliers de la courbe ATG (bornes lues sur la DTG), rapportée à la base déclarée ; le résidu est la masse finale, supposée être l'oxyde ou le métal stable dans l'atmosphère utilisée. | R3, R2 |
| **Température de décomposition ou de stabilité thermique** `decomposition_temperature` | °C | Onset, maximum de DTG ou T à x % de perte selon la définition déclarée, à vitesse de chauffe donnée. | R1 |
| **Température de fusion, de cristallisation ou de transition vitreuse (DSC/ATD)** `melting_glass_transition` | °C | Pic endothermique (fusion), exothermique (cristallisation) ou marche de ligne de base (transition vitreuse, point milieu ou onset) sur le signal DSC/ATD, à vitesse donnée. | R1, R2 |
| **Température d'une transition de phase solide-solide** `phase_transition_temperature` | °C | Pic ou épaulement DSC/ATD sans perte de masse associée ; la réversibilité se vérifie au refroidissement. | R1 |
| **Teneur en molécule chargée ou greffée déduite de la perte de masse** `bioactive_loading` | % massique | Perte attribuée à la molécule (bornes de température déclarées) moins la perte du support seul mesuré dans les mêmes conditions, convertie en mg/g ou mmol/g. | R3 |
| **Énergie d'activation de décomposition** `activation_energy` | kJ/mol | Méthodes isoconversionnelles (Friedman, Ozawa-Flynn-Wall, Kissinger-Akahira-Sunose) sur plusieurs vitesses de chauffe, en fonction du taux de conversion. | R4 |

## Réglages

### Essentiels (3)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Gaz de balayage (N2, Ar, air, O2) et changements de gaz au cours du programme**<br/>`atmosphere` |  | acquisition | Sous gaz inerte, un ligand organique se pyrolyse en laissant du carbone ; sous air, il brûle et la perte totale est plus grande ; un oxyde réductible peut perdre de l'oxygène sous gaz inerte. La méthode ASTM E1131 fonde même l'analyse de composition sur une bascule inerte → oxydant. Absente dans 4 mesures v2 sur 14. | R1, R3 |
| **Vitesse de chauffe (et paliers isothermes)**<br/>`heating_rate` | °C/min | acquisition | Plus la vitesse est élevée, plus les étapes se décalent vers les hautes températures (souvent de plusieurs dizaines de degrés entre 2 et 20 °C/min) et se recouvrent ; une température de décomposition n'est comparable qu'à vitesse égale. Une étude cinétique exige plusieurs vitesses (méthodes isoconversionnelles). Citée dans 12 mesures v2 sur 14. | R1, R4 |
| **Plage de température (début, fin) du programme**<br/>`temperature_range` | °C | acquisition | La fin du programme décide si la décomposition est complète et si le résidu est l'oxyde final ; un programme arrêté à 600 °C peut laisser des carbonates ou du carbone. Citée dans 12 mesures v2 sur 14. | R3, R2 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Débit du gaz de balayage**<br/>`carrier_gas_flow` | mL/min | acquisition | Le débit évacue les produits de décomposition : trop faible, il laisse une pression partielle de gaz dégagés (H2O, CO2) qui décale les étapes réversibles vers les hautes températures ; il modifie aussi la poussée apparente. Les recommandations ICTAC le classent parmi les conditions à fixer et déclarer. | R1, R2 |
| **Masse initiale de l'échantillon**<br/>`sample_mass` | mg | échantillon | Une masse élevée crée des gradients de température et retient les gaz dégagés, ce qui élargit et décale les étapes ; une masse trop faible rend imprécise une petite perte (taux de greffage de quelques %). Les recommandations ICTAC conseillent de petites masses et de vérifier l'absence d'effet de masse. | R1 |
| **Creuset (alumine, platine, aluminium ; ouvert, couvert, percé)**<br/>`sample_container` |  | instrument | Un creuset couvert ou percé retient les gaz et modifie les étapes ; le platine catalyse l'oxydation de certains composés et s'allie aux métaux réduits ; l'aluminium ne dépasse pas ≈ 600 °C. Le creuset fait partie des conditions qui changent la cinétique observée. | R1 |
| **Préparation et état de l'échantillon (séchage préalable, broyage, poudre ou film, stockage)**<br/>`sample_preparation` |  | échantillon | L'eau adsorbée pendant le stockage donne une première perte (25–150 °C) qui change le pourcentage des étapes suivantes s'il est rapporté à la masse initiale ; la granulométrie modifie la diffusion des gaz. Vue hors grille dans 3 mesures v2. | R1, R2 |
| **Appareil (ATG seule ou simultanée ATG-DSC/ATD, couplage SM ou IR)**<br/>`instrument_model` |  | instrument | Un appareil simultané rattache chaque perte de masse à un effet thermique (endothermique ou exothermique), ce qui distingue déshydratation, décomposition et combustion ; le couplage SM/IR identifie les gaz. L'appareil dit quelles grandeurs on peut attendre. | R1 |
| **Étalonnage en température (points de fusion, points de Curie) et en masse**<br/>`calibration` |  | étalonnage | La température mesurée par le thermocouple diffère de celle de l'échantillon ; l'étalonnage par métaux de référence ou par points de Curie corrige ce décalage, qui dépend du débit et de la vitesse de chauffe. La norme ISO 11358 décrit ces étalonnages. | R2, R1 |
| **Correction de ligne de base (creuset vide dans les mêmes conditions)**<br/>`blank_reference` |  | étalonnage | La poussée du gaz varie avec la température et donne une prise de masse apparente de quelques dixièmes de mg ; un blanc dans les mêmes conditions est soustrait. Sans lui, un faible taux de greffage ou de charge est mal mesuré. | R2 |
| **Base de calcul des pourcentages (masse initiale, masse sèche à 150 °C, résidu)**<br/>`mass_loss_reference_basis` |  | traitement des données | Une teneur organique ou un taux de greffage calculé sur la masse initiale ou sur la masse sèche diffère de la part d'eau physisorbée ; le choix doit être dit pour convertir la perte en mmol/g de ligand. | R3 |
| **Définition de la température caractéristique (onset, pic DTG, T5 %, T10 %)**<br/>`characteristic_temperature_definition` |  | traitement des données | La « température de décomposition » peut être la température d'onset (intersection des tangentes), le maximum de DTG ou la température à 5 ou 10 % de perte ; ces définitions diffèrent de dizaines de degrés. Sans la définition, la stabilité thermique de deux matériaux n'est pas comparable. | R1, R2 |
| **Méthode d'analyse cinétique (Kissinger, Friedman, Ozawa-Flynn-Wall, ajustement de modèle) et vitesses utilisées**<br/>`kinetic_method` |  | traitement des données | Une énergie d'activation tirée d'une seule courbe par ajustement d'un modèle est peu fiable ; l'ICTAC recommande les méthodes isoconversionnelles sur au moins trois vitesses de chauffe. La méthode et les vitesses conditionnent la valeur publiée. | R4, R1 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Recommandations ICTAC : la masse d'échantillon, la forme des particules, le type de creuset, la nature et le débit du gaz et la vitesse de chauffe changent la courbe ATG/DSC ; elles doivent être choisies et déclarées. Référence de fond de la grille TGA.
- **R2** : Conditions générales de l'analyse thermogravimétrique (étalonnage en température et en masse, gaz, vitesse de chauffe, forme de l'échantillon) ; écrite pour les polymères mais transposable.
- **R3** : Analyse de composition par ATG avec bascule de gaz inerte vers gaz réactif : matières volatiles, matière combustible (carbone), cendres ; illustre pourquoi l'atmosphère et le moment du changement de gaz définissent le résultat.
- **R4** : Recommandations ICTAC sur le calcul : méthodes isoconversionnelles à plusieurs vitesses de chauffe plutôt qu'un ajustement sur une seule courbe ; vue citée dans les recommandations de 2014.

</details>
