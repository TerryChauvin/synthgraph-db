<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/solid_state_reaction.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/solid_state_reaction.md">Español</a></p>

# Réaction à l'état solide (voie céramique)

`solid_state_reaction` · [Retour aux grilles de méthode](README.md)

> Des poudres pesées, mélangées et pressées réagissent à haute température (voie céramique).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 8 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2e édition, Wiley, 2014. | livre de référence | sans lien | pas encore |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2e édition, CRC Press, 2003. | livre de référence | [DOI](https://doi.org/10.1201/9781315274126) | pas encore |
| R3 | Miura A., Bartel C. J., Goto Y., Mizuguchi Y., Moriyoshi C., Kuroiwa Y., Wang Y., Yaguchi T., Shirai M., Nagao M., Rosero-Navarro N. C., Tadanaga K., Ceder G., Sun W., Observing and modeling the sequential pairwise reactions that drive solid-state ceramic synthesis, Advanced Materials 33 (2021) e2100312. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/adma.202100312) | pas encore |
| R4 | Bianchini M., Wang J., Clément R. J., Ouyang B., Xiao P., Kitchaev D., Shi T., Zhang Y., Wang Y., Kim H., Zhang M., Bai J., Wang F., Sun W., Ceder G., The interplay between thermodynamics and kinetics in the solid-state synthesis of layered oxides, Nature Materials 19 (2020) 1088–1095. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/s41563-020-0688-6) | pas encore |
| R5 | Liu K. et al., Excess lithium salt functions more than compensating for lithium loss when synthesizing Li6.5La3Ta0.5Zr1.5O12 in alumina crucible, Journal of Power Sources 260 (2014) 109–114. | article sur l'effet d'un paramètre | [lien](https://www.sciencedirect.com/science/article/abs/pii/S0378775314002584) | pas encore |
| R6 | Badami P., Smetaczek S., Limbeck A., Rettenwander D. et al., Facile synthesis of Al-stabilized lithium garnets by a solution-combustion technique for all solid-state batteries, Materials Advances 2 (2021) 5181–5188. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/D1MA00393C) | pas encore |
| R7 | Ionic conductivity and air stability of Al-doped Li7La3Zr2O12 sintered in alumina and Pt crucibles, ACS Applied Materials & Interfaces 8 (2016) 5335 et suivantes. | article sur l'effet d'un paramètre | [lien](https://pubs.acs.org/aamick/article/8/8/5335/768547/Ionic-Conductivity-and-Air-Stability-of-Al-Doped) | pas encore |

## Explication

Des précurseurs en poudre (oxydes, carbonates, hydroxydes, nitrates, peroxydes) pesés en proportions stœchiométriques sont mélangés intimement, souvent pressés, puis chauffés à haute température (typiquement 700–1500 °C) pour réagir par diffusion aux interfaces entre grains. La réaction passe par une suite d'intermédiaires formés entre paires de précurseurs ; elle est lente et demande souvent plusieurs cycles chauffage-broyage. Elle donne des oxydes complexes polycristallins (pérovskites, spinelles, grenats, oxydes lamellaires pour batteries, luminophores).

**Ce que la grille couvre.** Inclus : mélange des poudres (mortier, broyeur à billes en voie sèche ou humide, simple homogénéisation), pastillage, calcinations et recalcinations avec broyages intermédiaires, réaction sous gaz contrôlé, excès volontaire d'un élément volatil. Exclus ou à cumuler : un broyage énergétique qui fait réagir les poudres à froid relève de mechanochemical ; un mélange préparé en solution (citrate, coprécipitation) puis calciné relève de la voie de solution correspondante ; la densification d'une pastille (frittage, pressage à chaud) se décrit avec la grille thermal_treatment, à cumuler. Les réglages communs à tout traitement thermique (mesure de température, type de four) sont dans thermal_treatment ; on garde ici ceux qui font la réaction.

**Étapes habituelles** : `dry`, puis `grind`, puis `ball_mill`, puis `mix`, puis `press`, puis `calcine`, puis `cool`, puis `sinter`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature des précurseurs (oxyde, carbonate, hydroxyde, peroxyde, nitrate ; polymorphe)**<br/>`precursor_identity` |  | mix | Le choix du précurseur change le chemin réactionnel, pas seulement la vitesse : Miura et al. montrent qu'en remplaçant BaCO3 par BaO2 la synthèse de YBa2Cu3O6+x passe par un eutectique à basse température et se fait en 30 min au lieu de plus de 12 h. Un carbonate doit se décomposer avant de réagir, ce qui retarde la réaction et dégage du CO2. Le précurseur exact est indispensable, avec son polymorphe pour les oxydes (anatase ou rutile, γ- ou α-Al2O3). | R3, R4, R1 |
| **Prétraitement des précurseurs avant pesée (séchage, décarbonatation : par exemple La2O3 à 900–1000 °C)**<br/>`precursor_pretreatment` |  | dry | Plusieurs oxydes (La2O3, Nd2O3, MgO, CaO) captent eau et CO2 de l'air et pèsent plus que leur oxyde : sans calcination préalable, la stœchiométrie pesée est fausse de plusieurs pour-cent. Les carbonates et nitrates hydratés doivent aussi être séchés. Les articles de grenats LLZO préchauffent systématiquement La2O3 ; beaucoup d'autres l'omettent, ce qui explique des phases secondaires. | R1, R6 |
| **Excès volontaire d'un élément volatil (Li, Na, K, Bi, Pb…) en pourcentage de la stœchiométrie**<br/>`volatile_excess` | % | mix | Les oxydes de lithium, de sodium, de bismuth ou de plomb se volatilisent à haute température ; on ajoute couramment 5 à 15 % d'excès pour compenser. Liu et al. montrent que, pour un grenat Li6,5La3Ta0,5Zr1,5O12 en creuset d'alumine, l'excès de sel de lithium fait plus que compenser la perte : il réagit avec le creuset et fait diffuser de l'aluminium dans le produit. L'excès doit être chiffré et rapporté à un élément précis. | R5, R6 |
| **Mode de mélange (mortier, broyeur à billes sec ou humide, mélangeur) et liquide de broyage**<br/>`mixing_method` |  | ball_mill | L'homogénéité du mélange fixe les distances de diffusion et donc la température et le nombre de cycles nécessaires : un broyage humide de plusieurs heures dans l'isopropanol ou l'éthanol donne un mélange bien plus intime qu'un broyage manuel de 15 min. Le liquide peut dissoudre un précurseur (LiOH dans l'eau) et le faire ségréger au séchage. Les réglages détaillés du broyeur suivent la grille mechanochemical quand le broyage est énergétique. | R1, R2, R6 |
| **Creuset ou nacelle (alumine, platine, MgO, zircone, or) et contact avec la poudre**<br/>`crucible_material` |  | calcine | À haute température, le creuset réagit avec certaines poudres : l'alumine apporte de l'aluminium aux composés de lithium (le dopage Al de LLZO a d'abord été un accident de creuset), le platine s'allie aux métaux réduits, la silice réagit avec les alcalins. Les grenats calcinés en creuset de platine ou d'alumine n'ont pas la même densité ni la même conductivité. Le creuset est souvent omis ou réduit à « crucible ». | R5, R6, R7 |
| **Température de calcination (réaction)**<br/>`temperature` | °C | calcine | La température fixe la vitesse de diffusion (loi d'Arrhenius) et la phase thermodynamiquement stable ; quelques dizaines de degrés séparent souvent une phase pure d'un mélange, ou un polymorphe d'un autre (LLZO quadratique vers 700–900 °C, cubique au-dessus de 1000 °C avec Al). Elle doit être donnée pour chaque palier et chaque cycle. | R1, R4, R6 |
| **Durée de palier de chaque calcination**<br/>`duration` | h | calcine | La conversion progresse avec la racine du temps dans les modèles diffusionnels ; les intermédiaires non équilibrés peuvent persister des heures. Bianchini et al. observent des phases métastables formées en quelques minutes avant la phase P2 d'équilibre : une durée trop courte fige un intermédiaire. La durée de chaque cycle est nécessaire. | R4, R1 |
| **Atmosphère (air statique, O2, N2, Ar, gaz réducteur) et renouvellement**<br/>`atmosphere` |  | calcine | L'atmosphère fixe l'état d'oxydation (Ni3+ de LiNiO2 sous O2, Fe2+ de LiFePO4 sous inerte ou réducteur), la stœchiométrie en oxygène (YBCO) et l'élimination du CO2 issu des carbonates. Un « air » statique dans un four fermé n'est pas un flux d'air. L'atmosphère est implicite dans beaucoup d'articles, ce qui suffit à empêcher la reproduction des oxydes à valence mixte. | R1, R3 |
| **Refroidissement (dans le four, vitesse contrôlée, trempe à l'air ou dans l'eau)**<br/>`cooling` | °C/min | cool | Une trempe fige la phase et le désordre de haute température ; un refroidissement lent laisse s'ordonner les cations, se reprendre l'oxygène (YBCO) ou se former une phase de basse température. Le mode de refroidissement change donc la phase et les propriétés, alors qu'il est souvent omis (« cooled to room temperature »). | R1, R2 |
| **Nombre de cycles calcination-broyage intermédiaire**<br/>`repetitions` |  | grind | La couche de produit formée entre les grains ralentit la diffusion ; le broyage intermédiaire renouvelle les interfaces et homogénéise. Deux ou trois cycles sont courants ; le nombre et les conditions de chaque cycle (température, durée, broyage) sont nécessaires, et sont souvent condensés en « with intermediate grindings ». | R1, R2 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pureté et fournisseur des précurseurs**<br/>`reagent_purity` | % | mix | À haute température, les impuretés de quelques centaines de ppm (Si, Na, Fe) agissent comme dopants, fondants ou aides au frittage et modifient phases et conductivités ; pour les luminophores et les électrolytes solides, une pureté de 99,9 % ou plus est souvent nécessaire. La pureté est souvent donnée dans la section Matériaux, mais pas toujours pour chaque précurseur. | R1, R2 |
| **Granulométrie ou surface spécifique des poudres de départ**<br/>`precursor_particle_size` | µm | mix | La réaction est limitée par la diffusion sur des distances de l'ordre de la taille des grains : des poudres submicroniques réagissent à plus basse température et en moins de cycles que des poudres de 10 µm. West et Rahaman le présentent comme un facteur de premier ordre. Rarement donnée au-delà de la référence du fournisseur. | R1, R2 |
| **Durée de mélange ou de broyage**<br/>`duration` | h | ball_mill | La durée conditionne l'homogénéité et la réduction de taille des grains, donc la réactivité ; un broyage trop long contamine par usure des billes. Souvent donnée pour le broyeur, presque jamais pour le mortier. | R2 |
| **Pastillage avant réaction : pression et dimensions de la pastille**<br/>`pressure` | MPa | press | Presser la poudre multiplie les contacts entre grains et accélère la réaction ; la pastille limite aussi la surface exposée, donc la perte d'éléments volatils. La pression est souvent donnée en tonnes sans diamètre de matrice, ce qui empêche de la convertir en MPa. | R1, R2 |
| **Couvercle, poudre mère sacrificielle ou enveloppe autour de l'échantillon**<br/>`crucible_cover` |  | calcine | Couvrir l'échantillon ou l'enfouir dans une poudre de même composition crée une atmosphère saturée en espèce volatile et limite les pertes de lithium ou de bismuth ; Badami et al. couvrent leurs pastilles de LLZO de poudre mère dans un creuset de MgO couvert. Cette précaution change la composition finale et est souvent mentionnée en passant, sans quantités. | R6, R5 |
| **Vitesse de montée en température**<br/>`heating_rate` | °C/min | calcine | La rampe décide quels intermédiaires se forment en premier et combien de temps ils vivent ; elle règle aussi la vitesse de décarbonatation et de départ d'eau, donc la porosité et la fissuration des pastilles. Bianchini et al. et Miura et al. suivent par diffraction in situ ces séquences dépendantes du chauffage. Souvent omise. | R4, R3 |
| **Débit du gaz de balayage**<br/>`gas_flow` | mL/min | calcine | Le débit évacue le CO2 et l'eau dégagés et renouvelle l'oxygène ; un débit faible laisse une pression partielle de CO2 qui ralentit la décarbonatation et favorise des carbonates résiduels (Li2CO3 en surface des oxydes de lithium). Rarement chiffré. | R1 |
| **Masse de poudre par lot et hauteur du lit dans le creuset**<br/>`mass` | g | calcine | Un lit épais échange mal avec le gaz (CO2 qui reste, oxygène qui manque) et perd moins d'éléments volatils qu'un lit mince ; le résultat peut donc changer avec l'échelle. La masse est utile pour transposer une recette et rarement donnée. | R1 |

## Résultats à relever sur le produit

- Perte de masse au cours de la réaction et masse finale `yield` (%)

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Manuel de référence de la chimie du solide : méthode céramique, facteurs de réactivité (surface de contact, diffusion, taille des grains, nombre de broyages), atmosphère et récipients. Référence relevée dans la bibliographie de Miura et al. (2021) ; page d'éditeur non consultée, ISBN et DOI non relevés.
- **R2** : Ouvrage de référence sur la préparation des poudres céramiques, leur mélange, leur mise en forme et leur frittage ; sert pour le mélange, le pastillage, le refroidissement et les cycles.
- **R3** : Montre par diffraction in situ que la réaction procède par paires d'interfaces et que le choix du précurseur (BaO2 au lieu de BaCO3) change le chemin et ramène la synthèse de YBCO de plus de 12 h à 30 min.
- **R4** : Suit par diffraction synchrotron in situ la formation de NaxCoO2 et NaxMnO2 : intermédiaires métastables O3, O3', P3 formés en minutes avant la phase P2 d'équilibre ; guide le choix des précurseurs, des températures et des durées. Version auteur en accès libre sur eScholarship.
- **R5** : Montre que l'excès de sel de lithium réagit avec le creuset d'alumine et fait diffuser Al3+ dans le grenat, en plus de compenser la volatilisation. Liste complète des auteurs et DOI non relevés.
- **R6** : Article en accès libre qui documente des précautions typiques : 10 % d'excès de lithium, pastilles couvertes de poudre mère dans un creuset de MgO couvert, palier à 950 °C pour éliminer LiOH et Li2CO3 ; tableau comparatif de conditions de voies solides (broyage, températures, creusets).
- **R7** : Compare des pastilles de LLZO frittées en creuset de platine et d'alumine : densité relative (≈ 96 % en platine), conductivité ionique et stabilité à l'air différentes. Auteurs non relevés sur la page consultée : à compléter.

</details>
