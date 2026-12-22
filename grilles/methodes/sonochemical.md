<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/sonochemical.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/sonochemical.md">Español</a></p>

# Synthèse sonochimique

`sonochemical` · [Retour aux grilles de méthode](README.md)

> Des ultrasons puissants créent des bulles qui implosent et déclenchent la réaction.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 10 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | K. S. Suslick, Sonochemistry, Science 247(4949), 1439–1445, 1990. | article fondateur | [DOI](https://doi.org/10.1126/science.247.4949.1439) | pas encore |
| R2 | J. H. Bang, K. S. Suslick, Applications of ultrasound to the synthesis of nanostructured materials, Advanced Materials 22(10), 1039–1059, 2010. | revue | [DOI](https://doi.org/10.1002/adma.200904093) | pas encore |
| R3 | T. J. Mason, J. P. Lorimer, D. M. Bates, Quantifying sonochemistry: casting some light on a 'black art', Ultrasonics 30(1), 40–42, 1992. | article sur l'effet d'un paramètre | sans lien | pas encore |
| R4 | S. Koda, T. Kimura, T. Kondo, H. Mitome, A standard method to calibrate sonochemical efficiency of an individual reaction system, Ultrasonics Sonochemistry 10(3), 2003. | recommandation | [DOI](https://doi.org/10.1016/S1350-4177(03)00084-1) | pas encore |
| R5 | M. Plattes, C. Köhler, T. Gallé, Disequilibrium calorimetry for determination of ultrasonic power in sonochemistry, MethodsX, 2017. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.mex.2017.08.003) | pas encore |

## Explication

Synthèse en solution sous ultrasons de puissance (environ 20 kHz à 1 MHz) : la cavitation acoustique, c'est-à-dire la croissance puis l'implosion de bulles, crée des points chauds transitoires de plusieurs milliers de kelvins et de centaines de bars, des radicaux (H·, OH· dans l'eau) et des micro-jets et ondes de choc. Ces effets réduisent ou oxydent des sels, décomposent des précurseurs volatils, accélèrent hydrolyse et précipitation et dispersent les particules. Produits : métaux, oxydes, sulfures, carbures amorphes ou nanocristallins, composites ; la température globale du liquide reste en général entre 0 et 80 °C.

**Ce que la grille couvre.** Inclus : synthèses où la sonication est le moteur de la réaction ou de la précipitation (corne ou sonde, bain de forte puissance, réacteur à plaque), y compris réduction sonochimique de sels et décomposition de carbonyles. Exclus : sonication de simple dispersion, de mélange ou de lavage dans une autre voie (action sonicate de cette voie, pas cette méthode), exfoliation de matériaux lamellaires par ultrasons (exfoliation), pulvérisation ultrasonore suivie de pyrolyse (spray_pyrolysis), électrochimie sous ultrasons (electrochemical_synthesis avec sonochemical en seconde méthode). Si l'ultrason accompagne une précipitation ou une réduction, porter les deux méthodes et appliquer les deux grilles.

**Étapes habituelles** : `dissolve`, puis `degas`, puis `add`, puis `sonicate`, puis `age`, puis `centrifuge`, puis `wash`, puis `dry`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseurs (nature, hydratation, pureté)**<br/>`precursor_identity` |  | dissolve | La sonochimie distingue les précurseurs volatils, qui entrent dans la bulle et s'y décomposent en phase gazeuse (carbonyles métalliques, donnant des produits amorphes), et les sels non volatils, qui réagissent à l'interface ou en solution avec les radicaux : le précurseur détermine donc le site de réaction et le produit. Le précurseur est presque toujours donné. | R1, R2 |
| **Concentration des précurseurs**<br/>`molar_concentration` | mol/L | dissolve | La concentration fixe la quantité de précurseur disponible par bulle et la vitesse de nucléation ; un soluté concentré change aussi la tension de surface et la viscosité, donc la cavitation. Elle se combine à la puissance par unité de volume pour comparer deux protocoles. | R2 |
| **Solvant (nature, pression de vapeur, viscosité)**<br/>`solvent` |  | dissolve | Un solvant à forte pression de vapeur remplit la bulle de vapeur qui amortit l'implosion et abaisse la température du point chaud ; les solvants peu volatils (décane, huiles) donnent des conditions plus extrêmes. L'eau produit H· et OH·, les alcools des radicaux réducteurs secondaires. Le solvant est en général donné, sa qualité (dégazé ou non) rarement. | R1, R2, R3 |
| **Gaz dissous ou de balayage (Ar, N2, air, H2) et prétraitement**<br/>`atmosphere` |  | degas | Le gaz dissous entre dans la bulle : un gaz monoatomique à faible conductivité thermique (argon) donne un point chaud plus chaud que l'air ou l'azote, et l'oxygène oxyde les produits ou piège les radicaux. Le bullage avant et pendant la sonication fait donc partie de la recette. Il est souvent omis quand l'auteur travaille à l'air. | R1, R3 |
| **Dispositif ultrasonore (corne ou sonde immergée, bain, réacteur), modèle**<br/>`ultrasound_device` |  | sonicate | Une corne immergée concentre une forte intensité près de son extrémité, un bain répartit une puissance faible et inégale selon la position du récipient : à puissance nominale égale, la puissance réellement transmise diffère d'un ordre de grandeur. Le modèle et le type sont souvent donnés, la position du récipient dans un bain presque jamais. | R3, R2 |
| **Fréquence ultrasonore**<br/>`frequency` | kHz | sonicate | La fréquence fixe la taille de résonance des bulles et le rendement sonochimique : l'efficacité mesurée par dosimétrie à l'iodure dépend de la fréquence mais peu de la géométrie de la cellule et de l'instrument. Les cornes travaillent vers 20 kHz, les réacteurs à plaque de 200 kHz à 1 MHz. Fréquence souvent absente pour les bains. | R4, R1 |
| **Puissance acoustique transmise (mesurée par calorimétrie) ou intensité**<br/>`acoustic_power` | W | sonicate | La puissance électrique affichée ou un pourcentage d'amplitude ne disent pas quelle énergie atteint le liquide ; la calorimétrie (montée en température initiale du liquide, P = m·cp·dT/dt) donne la puissance acoustique, à rapporter au volume (W/mL) ou à la surface émettrice (W/cm²). Des mesures comparées de trois sonicateurs à 20 kHz ont montré des écarts importants, et la calorimétrie elle-même sous-estime la puissance si la sonde se refroidit. Presque jamais mesurée dans les articles. | R3, R5, R4 |
| **Volume de liquide soniqué**<br/>`volume` | mL | sonicate | La puissance par unité de volume, et non la puissance seule, gouverne la densité de cavitation et l'échauffement : doubler le volume à puissance égale divise par deux l'énergie reçue par millilitre. Le volume est souvent déductible des quantités mais pas toujours donné. | R3, R5 |
| **Température du liquide pendant la sonication (régulation, bain de refroidissement)**<br/>`temperature` | °C | sonicate | La température globale change la pression de vapeur du solvant et donc l'intensité des implosions : un liquide plus froid donne une cavitation plus violente, d'où l'usage de bains de glace ou de cellules à circulation. Sans régulation, un liquide soniqué s'échauffe de plusieurs dizaines de degrés en quelques minutes, ce qui change aussi les vitesses de précipitation. Souvent donnée comme température de départ seulement. | R1, R3 |
| **Durée de sonication**<br/>`duration` | min | sonicate | La durée fixe l'énergie totale délivrée et la quantité de radicaux produits ; au-delà de la conversion, la sonication prolongée fragmente ou agrège les particules et érode la sonde (contamination par le titane). La durée est presque toujours donnée (citée dans 28 étapes sonicate sur 30 en v2). | R2 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Puissance nominale ou amplitude réglée**<br/>`power` | W | sonicate | À défaut de mesure calorimétrique, la puissance nominale ou l'amplitude (en % ou en µm) avec le modèle d'appareil permet de reproduire le réglage sur le même instrument. Elle n'est cependant pas transposable d'un appareil à l'autre. Citée dans environ un cas sur six pour l'action sonicate dans les extractions v2. | R3 |
| **Diamètre de l'extrémité de la sonde**<br/>`probe_tip_diameter` | mm | sonicate | Le diamètre de la sonde fixe la surface émettrice, donc l'intensité (W/cm²) pour une puissance donnée, et le volume de liquide efficacement traité ; une même puissance sur une sonde de 3 mm ou de 13 mm ne produit pas la même cavitation. Souvent omis. | R3, R2 |
| **Récipient : forme, volume, matériau, profondeur d'immersion de la sonde**<br/>`vessel_geometry` |  | sonicate | Le champ acoustique dépend de la forme et du volume du récipient et de la profondeur d'immersion de la sonde (ondes stationnaires, réflexions) ; dans un bain, la position du récipient change la puissance reçue. La dosimétrie à l'iodure sert justement à étalonner chaque montage. Rarement décrit. | R4, R3 |
| **Mode pulsé (durée de marche et d'arrêt, rapport cyclique)**<br/>`pulse_parameters` | s/s | sonicate | Le mode pulsé limite l'échauffement et l'érosion de la sonde mais réduit l'énergie délivrée au prorata du rapport cyclique ; une sonication de 30 min en cycles 5 s/5 s n'apporte que la moitié de l'énergie d'une sonication continue. Souvent indiqué sans durée totale effective. | R2 |
| **Additifs (tensioactif, polymère, alcool piégeur de radicaux, réducteur auxiliaire)**<br/>`growth_modifier` |  | add | Les alcools et tensioactifs ajoutés à l'eau s'accumulent à l'interface des bulles et transforment les radicaux OH· en radicaux réducteurs, ce qui accélère la réduction des métaux ; les polymères stabilisent les particules formées. Leur nature et leur concentration sont essentielles quand ils sont présents. | R2 |
| **pH de la solution**<br/>`ph` |  | dissolve | Quand la sonication accompagne une hydrolyse ou une précipitation d'oxyde, le pH fixe la spéciation et la solubilité comme dans une précipitation classique ; il change aussi pendant la sonication de l'eau (formation de H2O2, de HNO3 sous air). Souvent omis. | R2 |
| **Étalonnage du montage (dosimétrie à l'iodure, de Fricke, ou calorimétrie)**<br/>`sonochemical_efficiency` | mol/J | sonicate | Une dosimétrie à l'iodure de potassium (0,1 mol/L) ramenée à l'énergie calorimétrique donne une efficacité sonochimique qui permet de comparer des montages différents ; c'est la méthode d'étalonnage proposée comme standard. Les articles de synthèse ne la donnent presque jamais. | R4, R5 |
| **Séparation : vitesse et durée de centrifugation**<br/>`centrifuge_speed` | rpm | centrifuge | Les produits sonochimiques sont souvent de très petites particules ou des amorphes difficiles à sédimenter ; la vitesse et la durée de centrifugation décident de la fraction récupérée. Souvent absentes. | R2 |
| **Solvant et nombre de lavages**<br/>`wash_solvent` |  | wash | Le lavage retire les sous-produits de décomposition du solvant et des précurseurs (organiques, H2O2) adsorbés sur des particules de grande surface. Le nombre de lavages est rarement donné. | R2 |
| **Température de séchage**<br/>`temperature` | °C | dry | Les produits sonochimiques sont souvent amorphes ou mal cristallisés : un séchage à chaud peut les faire cristalliser ou s'oxyder, si bien que la phase rapportée dépend du séchage. À noter avec le mode de séchage. | R1 |

## Résultats à relever sur le produit

- Rendement `yield` (%)

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Revue fondatrice de la sonochimie : cavitation, points chauds, rôle du solvant, du gaz dissous et de la température globale. Fond de la grille ; aucun handbook en accès libre trouvé.
- **R2** : Revue de la synthèse de nanomatériaux par sonochimie (précurseurs volatils ou non, additifs, produits amorphes) ; copie de l'auteur en ligne, l'éditeur est payant.
- **R3** : Compare la puissance réellement transmise par trois sonicateurs à 20 kHz et l'effet de la puissance, du gaz dissous, de la température et du solvant : base de la mesure calorimétrique de la puissance. DOI non vu.
- **R4** : Méthode d'étalonnage proposée comme standard (dosimétrie KI 0,1 mol/L rapportée à l'énergie calorimétrique) ; l'efficacité dépend de la fréquence mais peu de la cellule et de l'instrument. Ce n'est pas une norme ISO : le type « norme » signale une recommandation de méthode, à confirmer par l'utilisateur.
- **R5** : Montre que la calorimétrie classique sous-estime la puissance ultrasonore (5,71 W contre 4,20 W) et propose une méthode plus reproductible ; justifie de distinguer puissance nominale et puissance mesurée.

</details>
