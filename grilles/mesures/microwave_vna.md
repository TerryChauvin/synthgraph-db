<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/microwave_vna.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/microwave_vna.md">Español</a></p>

# Mesure hyperfréquence à l'analyseur de réseau vectoriel : permittivité, perméabilité et perte par réflexion des absorbeurs

`microwave_vna` · [Retour aux grilles de mesure](README.md)

> Mesure la réponse d'un matériau aux micro-ondes, par exemple pour les absorbeurs d'ondes.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 2 recommandés |
| **Sources** | 2, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Nicolson A. M., Ross G. F., Measurement of the intrinsic properties of materials by time-domain techniques, IEEE Transactions on Instrumentation and Measurement 19 (1970) 377–382. | article fondateur | [DOI](https://doi.org/10.1109/TIM.1970.4313932) | pas encore |
| R2 | ASTM D7449/D7449M-22a, Standard Test Method for Measuring Relative Complex Permittivity and Relative Magnetic Permeability of Solid Materials at Microwave Frequencies Using Coaxial Air Line, ASTM International, 2022. | norme | [lien](https://webstore.ansi.org/standards/astm/astmd7449d7449m22a) | pas encore |

## Explication

Un échantillon (le plus souvent la poudre dispersée dans une matrice de paraffine, pressée en tore coaxial ou en plaquette pour guide d'onde) est placé dans une ligne de transmission reliée à un analyseur de réseau vectoriel ; on mesure les paramètres S (réflexion S11, transmission S21) sur une plage de fréquences, typiquement 2–18 GHz. Un algorithme (Nicolson-Ross-Weir ou itératif) en extrait la permittivité et la perméabilité complexes. La perte par réflexion d'une couche adossée à un métal est ensuite calculée par la théorie des lignes de transmission pour des épaisseurs choisies : c'est une propriété d'une couche d'épaisseur et de taux de charge donnés, non une propriété intrinsèque de la poudre.

**Ce que la grille couvre.** Inclus : ligne coaxiale, guide d'onde rectangulaire, espace libre, sonde coaxiale ouverte, calcul de la perte par réflexion, de la bande d'absorption et de l'épaisseur d'accord, mesures de blindage (efficacité de blindage par S21). Exclus : la permittivité basse fréquence par impédance (impedance_spectroscopy), les mesures magnétiques statiques (magnetometry).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Permittivité (ε′, ε″) et perméabilité (µ′, µ″) complexes, tangentes de pertes, constante d'atténuation** `electromagnetic_parameter` |  | Extraites des paramètres S par l'algorithme déclaré ; tan δε = ε″/ε′, tan δµ = µ″/µ′ ; α calculée à partir de ε et µ. | R1, R2 |
| **Perte par réflexion minimale et sa fréquence** `microwave_reflection_loss` | dB | Minimum de RL(f, d) calculée par la ligne de transmission pour une couche adossée à un métal ; préciser l'épaisseur et le taux de charge. | R1 |
| **Bande d'absorption efficace (RL < −10 dB)** `microwave_absorption_bandwidth` | GHz | Largeur de la plage de fréquences où RL reste sous le seuil, à épaisseur donnée ; limitée par la plage mesurée. | R1 |
| **Épaisseur d'accord** `microwave_matching_thickness` | mm | Épaisseur simulée qui donne le minimum de RL à une fréquence donnée (condition d'accord d'impédance ou du quart d'onde). | R1 |

## Réglages

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Plage de fréquences et nombre de points**<br/>`frequency_range` | GHz | acquisition | Les grandeurs publiées (bande d'absorption, minimum de perte par réflexion) n'existent qu'à l'intérieur de la plage mesurée ; une ligne coaxiale couvre ≈ 1 à plus de 20 GHz selon ses dimensions, un guide d'onde une seule bande (X : 8,2–12,4 GHz). Citée dans les 2 mesures v2. | R2, R1 |
| **Taux de charge de la poudre dans la matrice (% massique) et nature de la matrice (paraffine, résine époxy)**<br/>`filler_loading`<br/>*seulement si : matériau dispersé dans une matrice* | % massique | échantillon | La permittivité et la perméabilité effectives dépendent de la fraction de poudre et de la percolation des particules conductrices ; un même matériau donne des pertes par réflexion très différentes à 10, 30 ou 50 % massique. C'est la case qui conditionne le plus la comparaison entre articles. | R2 |
| **Préparation de l'éprouvette (mélange, fusion de la paraffine, pressage, usinage, défauts)**<br/>`sample_preparation` |  | échantillon | Un entrefer entre l'éprouvette et les conducteurs de la ligne ou une éprouvette inhomogène faussent fortement la permittivité extraite ; la norme ASTM D7449 traite la mise en place de l'éprouvette comme une source majeure d'erreur. Citée dans les 2 mesures v2. | R2 |
| **Géométrie de l'éprouvette (tore : diamètres intérieur et extérieur, par exemple 3,04/7,00 mm ; épaisseur) **<br/>`specimen_geometry` | mm | échantillon | Les dimensions doivent correspondre à la ligne ; l'épaisseur de l'éprouvette fixe la limite basse en fréquence (déphasage minimal) et l'apparition de résonances à demi-longueur d'onde qui rendent instable l'extraction NRW. Citée dans les 2 mesures v2. | R2, R1 |
| **Montage de mesure (ligne coaxiale, guide d'onde, espace libre) et analyseur**<br/>`test_fixture` |  | instrument | La ligne coaxiale est préférée pour une mesure large bande sur un petit échantillon (ASTM D7449) ; le guide d'onde exige des plaquettes plus grandes et une bande par guide ; l'espace libre mesure des plaques entières. Le montage conditionne les erreurs systématiques. | R2 |
| **Étalonnage de l'analyseur et des plans de référence (SOLT, TRL), dé-embarquement**<br/>`calibration` |  | étalonnage | Les paramètres S doivent être ramenés aux faces de l'éprouvette ; une erreur de plan de référence se traduit par une erreur de phase et donc de permittivité. La procédure d'étalonnage doit être déclarée. | R2 |
| **Algorithme d'extraction de ε et µ (Nicolson-Ross-Weir, itératif NIST, hypothèse µ = 1)**<br/>`permittivity_extraction_algorithm` |  | traitement des données | L'algorithme NRW donne ε et µ simultanément mais devient instable aux fréquences où l'éprouvette fait un multiple de demi-longueur d'onde ; les méthodes itératives qui supposent µ = 1 ne conviennent pas aux absorbeurs magnétiques. Le choix explique des pics artificiels dans les courbes de permittivité. | R1, R2 |
| **Modèle de calcul de la perte par réflexion (ligne de transmission, couche adossée à un métal) et épaisseurs simulées**<br/>`reflection_loss_model`<br/>*seulement si : perte par réflexion rapportée* | mm | traitement des données | RL = 20 log\|(Zin − Z0)/(Zin + Z0)\| avec Zin = Z0 √(µr/εr) tanh(j 2πfd √(µr εr)/c) : le résultat dépend de l'épaisseur d choisie et suppose une couche homogène sur plaque métallique en incidence normale. La RL est donc une propriété de cette couche (épaisseur, taux de charge), pas de la poudre ; les épaisseurs simulées et leur pas doivent être donnés. | R1 |

### Recommandés (2)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Température de mesure**<br/>`measurement_temperature` | °C | acquisition | La permittivité des matrices polymères et des matériaux magnétiques varie avec la température ; la paraffine se ramollit vers 50 °C. Mesures normalement à l'ambiante, à déclarer. | R2 |
| **Nombre d'éprouvettes mesurées**<br/>`replicates` |  | acquisition | La dispersion entre éprouvettes du même mélange (homogénéité, mise en place) est souvent supérieure aux écarts entre matériaux voisins ; une seule éprouvette ne permet pas d'interpréter une différence de quelques dB. | R2 |

<details>
<summary>Ce que chaque source apporte (2)</summary>

- **R1** : Origine de la méthode Nicolson-Ross(-Weir) : permittivité et perméabilité complexes tirées des paramètres de réflexion et de transmission (S11, S21) d'un échantillon placé dans une ligne TEM.
- **R2** : Norme de la mesure en ligne coaxiale (≈ 1 à plus de 20 GHz selon la ligne et l'échantillon) : limites haute (modes supérieurs) et basse (déphasage minimal mesurable) en fréquence, matériaux isotropes non gyromagnétiques.

</details>
