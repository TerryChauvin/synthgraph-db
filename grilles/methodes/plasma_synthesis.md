<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/plasma_synthesis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/plasma_synthesis.md">Español</a></p>

# Synthèse et traitement par plasma (plasma froid, décharge, arc, plasma-liquide)

`plasma_synthesis` · [Retour aux grilles de méthode](README.md)

> Un gaz ionisé fournit l'énergie qui décompose les précurseurs ou modifie la surface.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 7 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Kortshagen U. R., Sankaran R. M., Pereira R. N., et al., Nonthermal plasma synthesis of nanocrystals: fundamental principles, materials, and applications, Chemical Reviews 116(18), 11061-11127, 2016. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.6b00039) | pas encore |
| R2 | Mariotti D., Sankaran R. M., Microplasmas for nanomaterials synthesis, Journal of Physics D: Applied Physics 43(32), 323001, 2010. | revue | [DOI](https://doi.org/10.1088/0022-3727/43/32/323001) | pas encore |
| R3 | Mariotti D., Sankaran R. M., Perspectives on atmospheric-pressure plasmas for nanofabrication, Journal of Physics D: Applied Physics 44(17), 174023, 2011. | revue | [DOI](https://doi.org/10.1088/0022-3727/44/17/174023) | pas encore |
| R4 | Bruggeman P. J., Kushner M. J., Locke B. R., Gardeniers J. G. E., Graham W. G., Graves D. B., et al., Plasma-liquid interactions: a review and roadmap, Plasma Sources Science and Technology 25, 053002, 2016. | revue | [DOI](https://doi.org/10.1088/0963-0252/25/5/053002) | pas encore |
| R5 | Yu F., Liu M., Ma C., Di L., Dai B., Zhang L., A review on the promising plasma-assisted preparation of electrocatalysts, Nanomaterials 9(10), 1436, 2019. | revue | [DOI](https://doi.org/10.3390/nano9101436) | pas encore |
| R6 | Xiao D., Ruan Q., Bao D.-L., Luo Y., Huang C., Tang S., Shen J., Cheng C., Chu P. K., Effects of ion energy and density on the plasma etching-induced surface area, edge electrical field, and multivacancies in MoSe2 nanosheets for enhancement of the hydrogen evolution reaction, Small 16(25), e2001470, 2020. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/smll.202001470) | pas encore |
| R7 | Corbella C., Portal S., Kundrapu M. N., Keidar M., Nanosynthesis by atmospheric arc discharges excited with pulsed-DC power: a review, Nanotechnology 33(34), 2022. | revue | [DOI](https://doi.org/10.1088/1361-6528/ac6bad) | pas encore |

## Explication

Un gaz partiellement ionisé, entretenu par un champ électrique continu, radiofréquence, micro-ondes ou pulsé, fournit des électrons énergétiques, des ions, des radicaux et des photons qui dissocient des précurseurs, nucléent des particules en phase gazeuse, réduisent des ions métalliques dans un liquide au contact du plasma ou modifient la surface d'un solide (gravure, lacunes, dopage, greffage). Dans les plasmas froids, les électrons sont à quelques eV alors que le gaz reste proche de l'ambiante, et les particules en croissance peuvent être chauffées bien au-dessus de la température du gaz ; dans les arcs et plasmas thermiques, tout le milieu est à plusieurs milliers de kelvins. Les produits types sont des nanocristaux sans ligands (Si, métaux, nitrures), des carbones (nanotubes et graphène d'arc), des colloïdes métalliques et des catalyseurs à lacunes ou dopés en surface.

**Ce que la grille couvre.** Inclus : synthèse de nanoparticules en phase gazeuse dans un plasma froid ou thermique, décharge d'arc entre électrodes (nanotubes, fullerènes, cœurs-coquilles), microplasmas et plasmas en contact avec un liquide ou immergés (solution plasma) pour réduire des sels, traitements de surface par plasma d'un solide déjà formé (gravure Ar, création de lacunes d'oxygène, dopage N ou P, oxydation, réduction H2, exfoliation assistée par plasma) en DBD, RF, micro-ondes ou jet. Exclus : la PECVD qui fait croître un film à partir de précurseurs gazeux sur substrat (chemical_vapor_deposition) ; la pulvérisation magnétron et l'arc cathodique utilisés pour déposer un film (physical_vapor_deposition) ; l'ALD assistée par plasma (atomic_layer_deposition) ; l'ablation laser en liquide (laser_ablation). Un traitement plasma de quelques minutes appliqué à un catalyseur synthétisé autrement est une voie plasma_synthesis rattachée comme branche ou étape de post-traitement de la voie d'origine.

**Étapes habituelles** : `dissolve`, puis `transfer`, puis `degas`, puis `plasma_treat`, puis `wash`, puis `centrifuge`, puis `dry`, puis `collect`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type de source plasma et mode de couplage (DBD, RF capacitif ou inductif, micro-ondes, décharge DC, arc, microplasma, jet, plasma en solution)**<br/>`plasma_source_type` |  | plasma_treat | Les sources diffèrent par la densité électronique, la température électronique, la température du gaz et l'énergie des ions qui atteignent l'échantillon : un plasma RF basse pression, une décharge à barrière diélectrique à pression atmosphérique et un arc ne produisent ni les mêmes espèces ni les mêmes effets thermiques. Le mot « plasma » seul ne permet pas de reproduire un traitement ; il faut le type de décharge, le couplage et la géométrie des électrodes. | R1, R2, R4 |
| **Gaz plasmagène et composition (Ar, N2, H2, O2, NH3, mélanges)**<br/>`atmosphere` |  | plasma_treat | Le gaz fixe la chimie du traitement : l'argon agit surtout par bombardement et gravure physique (lacunes d'oxygène dans Co3O4 par arrachement d'oxygène du réseau), l'azote ou l'ammoniac dopent en azote, l'hydrogène réduit, l'oxygène oxyde et greffe des fonctions oxygénées. Un même catalyseur traité sous Ar ou sous N2 donne deux matériaux différents. Les mélanges doivent être donnés avec leurs proportions. | R5, R6, R1 |
| **Pression de travail**<br/>`pressure` | Pa ou mbar | plasma_treat | La pression fixe le libre parcours moyen, l'énergie des ions qui frappent la surface et le régime de la décharge : à basse pression (quelques Pa à quelques centaines de Pa), plasma diffus et ions énergétiques ; à pression atmosphérique, risques d'instabilité et d'échauffement que les microplasmas contournent. Une recette de traitement ne se transpose pas d'un régime à l'autre. | R2, R3, R1 |
| **Puissance de la décharge (consigne et, si possible, puissance absorbée)**<br/>`power` | W | plasma_treat | La puissance fixe la densité d'espèces réactives et l'énergie apportée à la surface : pour MoSe2, un traitement à 20 W crée trous et lacunes favorables à la réaction de dégagement d'hydrogène, alors que des puissances plus fortes endommagent le matériau. Puissance et durée sont liées : un état de surface donné s'obtient avec une puissance plus forte et une durée plus courte, ou l'inverse. La puissance de consigne du générateur diffère souvent de celle absorbée par le plasma. | R6, R5, R1 |
| **Tension et courant de décharge (arc, décharge DC, plasma en solution)**<br/>`potential_current` | V et A | plasma_treat | Pour les arcs et les décharges en contact avec un liquide, la tension et le courant fixent l'érosion des électrodes, la température du plasma et le flux d'électrons qui réduit les ions métalliques à l'interface plasma-liquide ; ils remplacent la puissance comme consigne. En arc pulsé, l'amplitude, la fréquence et le rapport cyclique règlent la température et la densité du plasma. | R7, R4, R2 |
| **Durée du traitement ou de la synthèse**<br/>`duration` | s ou min | plasma_treat | La durée de traitement fixe la concentration de lacunes, le taux de dopage ou la profondeur de gravure ; au-delà d'un optimum, la surface est trop endommagée, s'amorphise ou perd son activité. En synthèse plasma-liquide, la quantité de particules croît avec le temps. Les traitements courts (secondes à minutes) rendent cette donnée critique. | R5, R6 |
| **Temps de séjour des particules dans la zone de plasma (synthèse en phase gazeuse)**<br/>`residence_time` | ms | plasma_treat | Dans les réacteurs à écoulement, le temps passé par les particules dans la décharge, fixé par le débit, la pression et la longueur de la zone active, détermine leur taille et leur cristallinité ; la charge négative des particules limite leur agglomération pendant ce temps. C'est la variable de contrôle de taille la plus directe en synthèse de nanocristaux par plasma froid, rarement donnée explicitement. | R1, R3 |
| **Précurseur gazeux ou vaporisé (SiH4, métallocènes, hydrocarbures) et sa dilution**<br/>`precursor_identity` |  | plasma_treat | En synthèse en phase gazeuse, la nature et la pression partielle du précurseur fixent la vitesse de nucléation et de croissance, la composition et le dopage (le plasma facilite l'incorporation de dopants grâce à l'écart de potentiel chimique entre phase gazeuse et surface). Le précurseur est sans objet pour un simple traitement de surface. | R1 |
| **Électrodes : matériau, forme, écartement, électrode consommable**<br/>`electrode_material` |  | plasma_treat | Dans les arcs et les plasmas en solution, les électrodes s'érodent et fournissent de la matière : une électrode de graphite dopée en métal produit des nanotubes, une électrode métallique libère des particules ou des ions qui contaminent ou constituent le produit. Le matériau, le diamètre et l'écartement des électrodes fixent aussi la stabilité de la décharge. | R7, R4 |
| **Liquide au contact du plasma (eau, éthanol, liquide ionique)**<br/>`solvent` |  | plasma_treat | À l'interface plasma-liquide, électrons solvatés, radicaux (OH, H) et espèces azotées réagissent avec les solutés ; la nature du liquide fixe les réactions secondaires (formation de H2O2, acidification par NOx, décomposition du solvant organique) qui modifient la réduction des sels et la stabilité des colloïdes. Sans objet pour les traitements en phase gazeuse. | R4, R2 |
| **Concentration du précurseur métallique et des stabilisants dans le liquide**<br/>`molar_concentration` | mmol/L | dissolve | En électrochimie plasma-liquide, la concentration en sel métallique (HAuCl4, AgNO3) et en stabilisant (fructose, citrate) fixe la vitesse de réduction et la taille des particules, comme dans une réduction chimique dont le réducteur serait le flux d'électrons du plasma. Le pH et la conductivité de la solution changent la décharge elle-même. | R2, R4 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Débit des gaz**<br/>`gas_flow` | sccm ou L/min | plasma_treat | Le débit fixe le renouvellement des espèces et, en synthèse en phase gazeuse, le temps de séjour des particules dans la décharge ; à pression atmosphérique, des débits élevés stabilisent la décharge mais réduisent le temps disponible pour la nucléation. Il est souvent omis pour les traitements de surface. | R1, R3 |
| **Fréquence d'excitation (RF 13,56 MHz, micro-ondes 2,45 GHz, kHz pour les DBD)**<br/>`frequency` | Hz | plasma_treat | La fréquence fixe le mode de chauffage des électrons, la densité du plasma et la formation de la gaine devant l'échantillon, donc l'énergie des ions ; elle distingue aussi les décharges DBD (kHz) des sources RF et micro-ondes. Elle est souvent implicite. | R1, R7 |
| **Régime pulsé : fréquence d'impulsion, rapport cyclique, durée d'impulsion**<br/>`pulse_parameters` | kHz, % | plasma_treat | La modulation de la décharge fait varier périodiquement la température et la densité du plasma ; elle permet de contrôler la croissance des particules et d'utiliser la puissance plus efficacement, et change la nature des nanostructures produites par arc. À puissance moyenne égale, un plasma pulsé et un plasma continu ne donnent pas le même produit. | R7 |
| **Position de l'échantillon : distance à l'électrode ou à la buse, dans la décharge ou en aval**<br/>`distance` | mm | plasma_treat | Un échantillon placé dans la lueur reçoit ions et électrons ; placé en aval (plasma déporté), il ne reçoit surtout que des radicaux à durée de vie suffisante. Pour un jet ou une DBD, la distance à la buse ou à l'électrode fixe le flux d'espèces et l'échauffement. Elle est souvent omise. | R4, R3 |
| **Polarisation de l'échantillon ou énergie des ions**<br/>`substrate_bias` | V ou eV | plasma_treat | L'énergie et la densité des ions qui frappent la surface fixent la gravure, la création de trous traversants et de lacunes : une étude sur MoSe2 relie ces deux grandeurs, simulées, à l'activité catalytique obtenue. Polariser l'échantillon donne un réglage de l'énergie indépendant de la puissance. | R6 |
| **Température de l'échantillon ou du gaz pendant le traitement**<br/>`temperature` | °C | plasma_treat | Même en plasma froid, l'échantillon s'échauffe par recombinaison et bombardement ; les particules en croissance peuvent dépasser de beaucoup la température du gaz, ce qui permet de cristalliser à faible température apparente. Distinguer une modification due au plasma d'un simple recuit demande de connaître cette température, qui n'est presque jamais mesurée. | R1 |
| **Quantité traitée et disposition (masse de poudre, épaisseur de lit, électrode sur support)**<br/>`mass` | mg | plasma_treat | Le plasma ne traite que la surface exposée : une poudre étalée en couche fine et une poudre en tas ne reçoivent pas la même dose, d'où des échantillons hétérogènes. Les traitements sur électrode autosupportée (mousse, tissu de carbone) sont plus uniformes. La quantité traitée est rarement donnée. | R5 |

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Revue de fond de la synthèse de nanocristaux en plasma froid : chauffage sélectif des particules au-dessus de la température du gaz, charge des particules limitant l'agglomération, dopage facilité, réacteurs, matériaux produits ; liste complète des auteurs à reprendre depuis l'article.
- **R2** : Revue des microplasmas pour la synthèse de nanomatériaux, en phase gazeuse et au contact de liquides (réduction directe de sels métalliques aqueux en colloïdes) ; caractéristiques des décharges et perspectives de montée en échelle.
- **R3** : Discute les instabilités et l'échauffement des plasmas à haute pression, la stabilisation par les microplasmas, la nucléation en phase gazeuse et le couplage avec l'eau ou l'éthanol ; utile pour la pression, les débits et le temps de séjour.
- **R4** : Revue et feuille de route des interactions plasma-liquide : types de décharges en contact ou dans le liquide, transport et réactions des espèces à l'interface, applications dont la synthèse de nanoparticules.
- **R5** : Revue en libre accès des préparations et modifications d'électrocatalyseurs par plasma : gravure, lacunes d'oxygène (Co3O4 traité sous Ar), dopage N par plasma N2 ou N2/H2, dépôt de métaux par plasma en solution.
- **R6** : Relie l'énergie et la densité des ions du plasma (puissance, 20 W optimal) à la gravure, aux lacunes multiples et à l'activité HER de MoSe2, avec simulation du plasma.
- **R7** : Revue de la synthèse par arc à pression atmosphérique en régime pulsé (cœurs-coquilles, dichalcogénures, nanotubes, graphène) : rôle de la fréquence, du rapport cyclique et de l'amplitude, de la composition du plasma et de la puissance consommée.

</details>
