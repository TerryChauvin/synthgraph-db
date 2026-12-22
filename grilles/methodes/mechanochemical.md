<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/mechanochemical.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/mechanochemical.md">Español</a></p>

# Mécanochimie (broyage réactif, mécanosynthèse, broyage assisté par liquide)

`mechanochemical` · [Retour aux grilles de méthode](README.md)

> Les chocs d'un broyeur font réagir les poudres, avec peu ou pas de solvant.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 7 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Baláž P., Achimovičová M., Baláž M., Billik P., Cherkezova-Zheleva Z., Criado J. M., Delogu F., Dutková E., Gaffet E., Gotor F. J., Kumar R., Mitov I., Rojac T., Senna M., Streletskii A., Wieczorek-Ciurowa K., Hallmarks of mechanochemistry: from nanoparticles to technology, Chemical Society Reviews 42 (2013) 7571–7637. | revue | [DOI](https://doi.org/10.1039/c3cs35468g) | pas encore |
| R2 | Suryanarayana C., Mechanical alloying and milling, Progress in Materials Science 46 (2001) 1–184. | revue | [DOI](https://doi.org/10.1016/S0079-6425(99)00010-9) | pas encore |
| R3 | Burmeister C. F., Kwade A., Process engineering with planetary ball mills, Chemical Society Reviews 42 (2013) 7660–7667. | revue | [DOI](https://doi.org/10.1039/c3cs35455e) | pas encore |
| R4 | James S. L., Adams C. J., Bolm C., Braga D., Collier P., Friščić T., Grepioni F., Harris K. D. M., Hyett G., Jones W., Krebs A., Mack J., Maini L., Orpen A. G., Parkin I. P., Shearouse W. C., Steed J. W., Waddell D. C., Mechanochemistry: opportunities for new and cleaner synthesis, Chemical Society Reviews 41 (2012) 413–447. | revue | [DOI](https://doi.org/10.1039/C1CS15171A) | pas encore |
| R5 | Friščić T., Childs S. L., Rizvi S. A. A., Jones W., The role of solvent in mechanochemical and sonochemical cocrystal formation: a solubility-based approach for predicting cocrystallisation outcome, CrystEngComm 11 (2009) 418–426. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/B815174A) | pas encore |
| R6 | Friščić T., New opportunities for materials synthesis using mechanochemistry, Journal of Materials Chemistry 20 (2010) 7599–7605. | revue | [DOI](https://doi.org/10.1039/c0jm00872a) | pas encore |

## Explication

L'énergie mécanique des chocs et du cisaillement dans un broyeur (planétaire, vibrant, attriteur) ou au mortier fracture les grains, crée défauts et surfaces fraîches et amène les réactifs en contact intime, ce qui provoque une réaction chimique à température proche de l'ambiante (mécanosynthèse d'oxydes, de sulfures, d'alliages, de MOF, de cocristaux) ou rend le mélange bien plus réactif pour un recuit ultérieur (activation mécanique). Le broyage peut être à sec, assisté par une petite quantité de liquide (LAG) ou par des ions et du liquide (ILAG). Les produits sont des poudres nanocristallines ou amorphes, souvent avec un cœur cristallin et une surface désordonnée.

**Ce que la grille couvre.** Inclus : broyage réactif, mécanosynthèse, alliage mécanique, activation mécanique avant recuit, broyage assisté par liquide, synthèses métathétiques en matrice saline. Exclus ou à cumuler : un simple mélange de poudres sans réaction relève de physical_mixing (ou du mélange d'une solid_state_reaction) ; un broyage de réduction de taille d'un produit déjà formé est une étape `ball_mill` d'une autre voie ; le recuit après broyage se décrit avec thermal_treatment ; l'exfoliation par broyage relève de exfoliation.

**Étapes habituelles** : `dry`, puis `mix`, puis `ball_mill`, puis `grind`, puis `collect`, puis `wash`, puis `calcine`.

## Paramètres

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Réactifs solides (nature, hydratation, polymorphe) et stœchiométrie**<br/>`precursor_identity` |  | mix | Les réactions mécanochimiques dépendent de la dureté, de la fragilité et de la réactivité des réactifs : un hydrate apporte de l'eau qui agit comme liquide de broyage, un oxyde dur s'active moins qu'un sel mou. Baláž et al. soulignent le rôle des défauts créés dans chaque réactif. La nature exacte, avec l'hydratation, et les quantités sont indispensables. | R1, R4 |
| **Type de broyeur et modèle (planétaire, vibrant ou mélangeur, attriteur, mortier manuel ou automatique)**<br/>`mill_type` |  | ball_mill | L'énergie transmise par choc et son mode (impact ou frottement) diffèrent fortement d'un broyeur à l'autre : un broyeur vibrant à 30 Hz et un planétaire à 400 tr/min ne sont pas interchangeables, et un temps de broyage n'a de sens que pour un appareil donné. Burmeister et Kwade montrent que l'énergie transférée dépend de la géométrie du broyeur planétaire. Le modèle exact est souvent donné ; le type seul ne suffit pas. | R3, R2 |
| **Vitesse de rotation (tr/min) ou fréquence d'oscillation (Hz)**<br/>`milling_speed` | rpm | ball_mill | L'énergie des chocs croît fortement avec la vitesse ; au-delà d'une vitesse critique, les billes restent collées à la paroi et l'efficacité chute. La vitesse fixe aussi l'échauffement de la jarre. Pour un planétaire, le rapport entre vitesse du plateau et des jarres compte aussi. Paramètre souvent donné, parfois sans unité claire (tr/min du plateau ou des jarres). | R3, R2 |
| **Durée de broyage effective (hors pauses) et durée totale**<br/>`duration` | h | ball_mill | Le degré de conversion, l'amorphisation et la taille des cristallites évoluent avec le temps de broyage ; au-delà d'un optimum, la contamination augmente et certaines phases métastables se décomposent. Les protocoles à cycles (par exemple 15 min de broyage, 15 min de pause) doivent distinguer durée effective et durée totale, ce que les articles font rarement. | R2, R1 |
| **Rapport massique billes / poudre (BPR)**<br/>`mass_ratio` | g/g | ball_mill | Le rapport billes/poudre fixe l'énergie reçue par gramme de poudre : Suryanarayana rapporte des valeurs très dispersées d'un laboratoire à l'autre, 10:1 étant courant en broyeur planétaire ; à rapport élevé, la réaction est plus rapide mais la contamination aussi. Il est donné dans moins de la moitié des articles de l'usage réel (2 cités sur 12 étapes `ball_mill` dans l'audit v2). | R2, R3 |
| **Matériau de la jarre et des billes, diamètre et nombre de billes, volume de la jarre**<br/>`milling_media` |  | ball_mill | La densité du matériau des billes (acier, zircone, carbure de tungstène, agate) et leur diamètre règlent l'énergie de chaque choc ; leur nombre règle la fréquence des chocs. Le matériau détermine aussi la contamination : fer avec l'acier, zirconium avec la zircone, silicium avec l'agate. Ces données sont souvent incomplètes (matériau donné, diamètre et nombre omis). | R3, R2, R1 |
| **Atmosphère dans la jarre (air, argon en boîte à gants, jarre scellée)**<br/>`atmosphere` |  | ball_mill | Les surfaces fraîches créées par le broyage sont très réactives : sous air, les métaux s'oxydent et les sulfures ou hydrures se dégradent ; l'humidité de l'air hydrate certains produits. Suryanarayana décrit la contamination atmosphérique comme une cause majeure d'écarts en mécanosynthèse. La jarre chargée en boîte à gants doit être précisée. | R2, R1 |
| **Broyage assisté par liquide : nature du liquide et rapport η (µL de liquide par mg de solide)**<br/>`lag_liquid_ratio` | µL/mg | ball_mill | Une petite quantité de liquide (η ≈ 0,1–1 µL/mg) accélère fortement les réactions et peut changer le produit (polymorphe, solvate, topologie de MOF) ; Friščić et al. ont défini η pour rendre ces conditions comparables et montrent le rôle de la solubilité des réactifs dans le liquide. Au-delà de quelques µL/mg, on passe en suspension. Le liquide et son volume sont souvent donnés en gouttes. | R5, R4, R6 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Taux de remplissage de la jarre (billes + poudre / volume de la jarre)**<br/>`jar_fill_fraction` | % | ball_mill | Une jarre trop pleine limite la course des billes, une jarre trop vide gaspille les chocs contre la paroi ; Burmeister et Kwade identifient le taux de remplissage parmi les paramètres principaux du broyage planétaire (souvent un tiers du volume). Il se déduit du volume de jarre, du nombre de billes et de la masse de poudre, qui doivent donc être donnés. | R3 |
| **Agent de contrôle (acide stéarique, éthanol, hexane) et quantité**<br/>`process_control_agent` | % massique | ball_mill | Pour les poudres ductiles (métaux), un agent de contrôle limite le soudage à froid entre grains et sur les billes ; sa quantité règle l'équilibre fracture-soudage, mais il peut apporter du carbone ou de l'oxygène au produit. Suryanarayana le décrit comme un paramètre à part entière. | R2 |
| **Programme de broyage (durée des cycles, pauses, inversion du sens de rotation)**<br/>`milling_cycle` | min | ball_mill | Les pauses limitent l'échauffement de la jarre, qui s'échauffe nettement en broyage continu et modifier la réaction (déshydratation, décomposition, recristallisation) ; l'inversion du sens homogénéise. Le programme exact est nécessaire pour reproduire l'histoire thermique de la poudre. | R3, R1 |
| **Température de la jarre ou refroidissement (cryobroyage)**<br/>`temperature` | °C | ball_mill | La température moyenne de la jarre et les points chauds au contact des billes influencent la cinétique et la stabilité des phases ; le cryobroyage à l'azote liquide favorise l'amorphisation et limite le soudage. Baláž et al. discutent ces effets thermiques. Rarement mesurée. | R1, R2 |
| **Masse de poudre par jarre**<br/>`mass` | g | ball_mill | Avec le rapport billes/poudre et le volume de la jarre, la masse de poudre permet de reconstituer le remplissage et l'énergie par gramme ; elle conditionne aussi le passage à l'échelle. Souvent manquante quand seul le BPR est donné. | R3 |
| **Lavage après broyage (élimination d'une matrice saline ou d'un sous-produit) : solvant et nombre de lavages**<br/>`wash_solvent` |  | wash | Dans les synthèses métathétiques (par exemple MCl2 + Na2S → MS + 2 NaCl), le sel formé sépare les nanoparticules et doit être dissous ensuite ; le solvant et le nombre de lavages fixent la pureté et peuvent oxyder ou agglomérer le produit. Pour les MOF, le lavage retire le ligand non réagi. | R1, R4 |
| **Contamination par l'usure des billes et de la jarre (Fe, Zr, W, Si mesurés)**<br/>`milling_contamination` | % massique | collect | L'usure apporte des impuretés qui peuvent atteindre plusieurs pour-cent après de longs broyages en acier ; elles modifient les propriétés magnétiques, catalytiques ou électrochimiques. Burmeister et Kwade et Baláž et al. la traitent comme un résultat à mesurer ; elle est rarement chiffrée. | R3, R1, R2 |

## Résultats à relever sur le produit

- Masse récupérée et rendement (pertes par collage aux parois) `yield` (%)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Revue de fond (822 références) : activation mécanique, défauts, transformations de phase, nanoparticules à cœur cristallin et surface désordonnée, contamination, aspects industriels.
- **R2** : Monographie de référence sur l'alliage mécanique : types de broyeurs, variables du procédé (vitesse, durée, BPR, milieu, atmosphère, agent de contrôle, température), contamination. DOI relevé dans la bibliographie de Do et Friščić (ACS Cent. Sci. 2017).
- **R3** : Paramètres de procédé d'un broyeur planétaire : propriétés des billes, taux de remplissage, vitesse, transfert d'énergie (simulations DEM), usure et contamination.
- **R4** : Revue critique couvrant alliages, oxydes, MOF, cocristaux et synthèse organique par broyage, définition du broyage assisté par liquide (LAG).
- **R5** : Introduit le paramètre η (volume de liquide par masse de solide) pour décrire le broyage assisté par liquide et relie l'issue de la réaction à la solubilité des réactifs. DOI relevé dans la bibliographie de Do et Friščić (ACS Cent. Sci. 2017).
- **R6** : Présente le broyage assisté par liquide (LAG) et par ions et liquide (ILAG) pour les matériaux organiques et métallo-organiques.

</details>
