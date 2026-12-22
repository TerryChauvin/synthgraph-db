<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/hot_injection.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/hot_injection.md">Español</a></p>

# Injection à chaud (synthèse colloïdale)

`hot_injection` · [Retour aux grilles de méthode](README.md)

> Un précurseur est injecté d'un coup dans un solvant très chaud : tous les cristaux naissent presque en même temps.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 14 essentiels, 5 recommandés |
| **Sources** | 11, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | LaMer V. K., Dinegar R. H., Theory, Production and Mechanism of Formation of Monodispersed Hydrosols, Journal of the American Chemical Society 72, 4847–4854, 1950. | article fondateur | [DOI](https://doi.org/10.1021/ja01167a001) | pas encore |
| R2 | Murray C. B., Norris D. J., Bawendi M. G., Synthesis and characterization of nearly monodisperse CdE (E = S, Se, Te) semiconductor nanocrystallites, Journal of the American Chemical Society 115, 8706–8715, 1993. | article fondateur | [DOI](https://doi.org/10.1021/ja00072a025) | pas encore |
| R3 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | revue | [DOI](https://doi.org/10.1002/anie.200603148) | pas encore |
| R4 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | revue | [DOI](https://doi.org/10.1002/smll.201002022) | pas encore |
| R5 | Mourdikoudis S., Liz-Marzán L. M., Oleylamine in Nanoparticle Synthesis, Chemistry of Materials 25, 1465–1476, 2013. | revue | [DOI](https://doi.org/10.1021/cm4000476) | pas encore |
| R6 | Yu W. W., Peng X., Formation of high-quality CdS and other II–VI semiconductor nanocrystals in noncoordinating solvents: tunable reactivity of monomers, Angewandte Chemie International Edition 41, 2368–2371, 2002. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/1521-3773(20020703)41:13<2368::AID-ANIE2368>3.0.CO;2-G) | pas encore |
| R7 | Wang F., Tang R., Buhro W. E., The trouble with TOPO; identification of adventitious impurities beneficial to the growth of cadmium selenide quantum dots, rods, and wires, Nano Letters 8, 3521–3524, 2008. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nl801692g) | pas encore |
| R8 | Purification of Oleylamine for Materials Synthesis and Spectroscopic Diagnostics for trans Isomers, Chemistry of Materials 31, 1223–1230, 2019 (auteurs non relevés sur la page consultée). | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.chemmater.8b04198) | pas encore |
| R9 | Zhang J., Crisp R. W., Gao J., Kroupa D. M., Beard M. C., Luther J. M., Synthetic Conditions for High-Accuracy Size Control of PbS Quantum Dots, Journal of Physical Chemistry Letters 6, 1830–1833, 2015. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.jpclett.5b00689) | pas encore |
| R10 | Protesescu L., Yakunin S., Bodnarchuk M. I., Krieg F., Caputo R., Hendon C. H., Yang R. X., Walsh A., Kovalenko M. V., Nanocrystals of Cesium Lead Halide Perovskites (CsPbX3, X = Cl, Br, and I): Novel Optoelectronic Materials Showing Bright Emission with Wide Color Gamut, Nano Letters 15, 3692–3696, 2015. | article fondateur | [DOI](https://doi.org/10.1021/nl5048779) | pas encore |
| R11 | Vighnesh K., Wang S., Liu H., Rogach A. L., Hot-Injection Synthesis Protocol for Green-Emitting Cesium Lead Bromide Perovskite Nanocrystals, ACS Nano, 2022. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsnano.2c11689) | pas encore |

## Explication

Synthèse de nanocristaux colloïdaux par injection rapide d'un précurseur (souvent l'anion : chalcogène complexé par une phosphine, silylamide, oléate de césium) dans un solvant chaud (120–350 °C) contenant l'autre précurseur et des ligands (acides gras, amines, phosphines, oxydes de phosphine). L'injection crée une sursaturation brutale suivie d'une bouffée de nucléation ; la chute de température et la consommation des monomères arrêtent la nucléation, puis les germes croissent (séparation nucléation-croissance de LaMer). La taille se règle par la température, la concentration en ligand, le rapport des précurseurs et la durée de croissance. Produits : points quantiques II-VI, IV-VI, III-V, pérovskites halogénées, oxydes et métaux.

**Ce que la grille couvre.** Inclus : toute voie colloïdale où un réactif est injecté d'un coup dans un milieu déjà chaud, y compris l'injection d'un précurseur de coquille (croissance de coquille par injection unique) et les synthèses en quelques secondes des pérovskites CsPbX3. Exclus : chauffage progressif de tous les réactifs depuis l'ambiante (heat_up) ; ajout lent et continu au pousse-seringue pendant la croissance (addition_rate dans une voie heat_up ou hot_injection selon l'article ; à signaler) ; injection à température ambiante ou reprécipitation par anti-solvant (room_temperature_solution) ; réacteur continu (flow_synthesis). Une voie peut porter aussi thermal_decomposition si le précurseur injecté est un précurseur moléculaire unique qui se décompose.

**Étapes habituelles** : `dissolve`, puis `mix`, puis `degas`, puis `heat`, puis `inject`, puis `react`, puis `quench`, puis `cool`, puis `add`, puis `centrifuge`, puis `wash`, puis `disperse`, puis `store`, puis `collect`.

## Paramètres

### Essentiels (14)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature exacte des deux précurseurs (source de cation et d'anion, forme chimique, préparation du précurseur complexé)**<br/>`precursor_identity` |  | dissolve | La réactivité des précurseurs fixe la vitesse de formation des monomères, donc le nombre de germes : remplacer le diméthylcadmium par CdO ou un carboxylate, ou TOPSe par une sélénourée, change la taille obtenue à température égale. La préparation du précurseur complexé (oléate de césium ou de plomb formé in situ, complexe phosphine-chalcogène) fait partie de la définition du réactif et doit être donnée. | R2, R6, R10 |
| **Pureté, grade, fournisseur et lot des solvants et ligands (TOPO, oléylamine, acide oléique, octadécène)**<br/>`reagent_purity` | % | dissolve | Les impuretés phosphorées du TOPO commercial (oxyde de di-n-octylphosphine, acides phosphiniques et phosphoniques) varient d'un lot à l'autre et décident de la forme : points, bâtonnets ou fils de CdSe ; d'où des synthèses irreproductibles d'un lot de TOPO à l'autre. L'oléylamine est souvent de grade technique (70 % ou 80–90 %) avec des isomères et des carbamates. Le grade et le fournisseur sont le minimum ; une purification déclarée est préférable. | R7, R8, R5 |
| **Solvant de réaction (coordinant ou non) et volume**<br/>`solvent` |  | mix | Un solvant non coordinant comme l'octadécène permet de régler la réactivité des monomères par la seule concentration en ligand, alors qu'un solvant coordinant (TOPO, oléylamine) se lie aux précurseurs et aux surfaces. Le point d'ébullition limite la température d'injection et de croissance. | R6, R3 |
| **Nature et quantité des ligands (acide gras, amine, phosphine) et rapport ligand/métal**<br/>`ligand_concentration` | mol/mol | mix | Augmenter l'acide libre augmente la solubilité du soluté, diminue le nombre de germes et donne des nanocristaux plus gros et plus dispersés ; pour PbS, la position du premier pic excitonique varie linéairement avec la quantité d'acide oléique à température d'injection donnée, ce qui en fait le levier de taille le plus fin. Pour CsPbX3, le rapport acide oléique/oléylamine fixe la forme. Une quantité de ligand donnée en volume sans grade est ambiguë. | R9, R10, R6 |
| **Concentration des précurseurs dans le ballon et dans la solution injectée**<br/>`molar_concentration` | mol/L | mix | La concentration fixe la sursaturation initiale, donc le nombre de germes et la taille finale à conversion complète ; une concentration plus élevée donne en général des cristaux plus petits mais plus nombreux, avec un risque de nucléation prolongée. Elle conditionne aussi la mise à l'échelle. | R4, R3 |
| **Rapport molaire cation/anion des précurseurs**<br/>`molar_ratio` |  | mix | Le précurseur en défaut limite la taille finale et l'excès de l'autre reste en solution ou en surface ; pour les pérovskites et les chalcogénures, le rapport change aussi la composition de surface et la luminescence. Il est souvent calculable mais rarement écrit. | R9, R10 |
| **Dégazage : température, durée et vide (ou purge) avant l'injection**<br/>`temperature` | °C | degas | Le chauffage sous vide (typiquement 100–120 °C pendant 30 min à 1 h) retire l'eau, l'oxygène et l'acide acétique ou l'eau formés par la complexation des oxydes et acétates ; un dégazage insuffisant laisse de l'eau qui hydrolyse les précurseurs ou oxyde les surfaces, et change la réactivité. Le protocole détaillé de CsPbBr3 en fait un facteur externe de reproductibilité. | R11, R10 |
| **Atmosphère pendant la réaction (azote, argon, rampe de Schlenk, boîte à gants pour les précurseurs)**<br/>`atmosphere` |  | inject | Les précurseurs phosphine-chalcogène, silylés ou organométalliques s'oxydent ou s'hydrolysent à l'air ; une fuite d'air pendant la croissance dégrade le rendement quantique et peut changer la phase. La préparation des précurseurs en boîte à gants ou non est une information utile. | R2, R11 |
| **Température d'injection (température du ballon au moment de l'injection)**<br/>`temperature` | °C | inject | La température d'injection fixe la réactivité au moment de la nucléation : pour CsPbX3, la taille (4–15 nm) se règle par la température (140–200 °C) plutôt que par la durée, la croissance se faisant en 1–3 s ; pour PbS, chaque température d'injection (95 à 185 °C) donne sa propre droite taille/acide oléique. Elle n'est citée que dans une des trois étapes d'injection des extractions v2. | R10, R9, R2 |
| **Mode d'injection (rapide d'un coup à la seringue, durée de l'injection, aiguille et diamètre)**<br/>`addition_mode` |  | inject | La séparation nucléation-croissance suppose une injection en moins d'une seconde dans un milieu bien agité ; une injection lente prolonge la nucléation et élargit la distribution de tailles. C'est le point le plus difficile à reproduire et à mettre à l'échelle, d'où l'intérêt de seringues automatisées. | R4, R1, R3 |
| **Température de croissance après l'injection (si différente de la température d'injection)**<br/>`temperature_growth`<br/>*seulement si : si différente de la température d'injection* | °C | react | La croissance se conduit souvent plus bas que l'injection (CdTe injecté vers 240 °C et crû à 190–220 °C) ; une croissance trop chaude déclenche un mûrissement d'Ostwald qui élargit la distribution, une croissance trop froide laisse des monomères non consommés. Les auteurs ajustent parfois cette température en cours de synthèse en suivant la largeur de la bande d'absorption. | R2, R4 |
| **Durée de croissance entre l'injection et l'arrêt**<br/>`duration` | s | react | Pour les chalcogénures, la taille croît pendant des minutes à des heures et des aliquotes donnent une série de tailles ; pour CsPbX3, l'essentiel se joue en quelques secondes et l'arrêt doit suivre en moins de 5 s. La durée doit être donnée avec son point de départ (fin d'injection). | R10, R11, R2 |
| **Arrêt de la réaction (bain de glace, retrait du chauffage, ajout de solvant froid) et délai**<br/>`cooling` |  | quench | Pour les synthèses rapides, la trempe immédiate dans l'eau glacée arrête la croissance et évite des phases parasites ; un refroidissement à l'air laisse la croissance continuer pendant des minutes. Le mode et le délai sont nécessaires pour reproduire la taille. | R11, R10 |
| **Purification : anti-solvant (nature, rapport de volume) et solvant de redispersion**<br/>`antisolvent` | v/v | add | L'anti-solvant polaire (acétone, méthanol, acétate de méthyle) précipite les nanocristaux mais retire aussi une partie des ligands de surface ; pour les pérovskites halogénées, un anti-solvant trop polaire les dégrade. La teneur en ligand après purification change le rendement quantique et la stabilité colloïdale. | R11, R2 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Volume et température de la solution injectée**<br/>`volume` | mL | inject | Une solution froide de quelques millilitres injectée dans quelques dizaines de millilitres fait chuter la température de plusieurs dizaines de degrés, ce qui fait partie du mécanisme d'arrêt de la nucléation ; le rapport des volumes fixe l'amplitude de cette chute. Rarement précisé, il se déduit souvent des quantités. | R2, R4 |
| **Agitation (vitesse, type d'agitateur, taille du ballon)**<br/>`stirring_speed` | rpm | react | Le mélange de la solution injectée conditionne l'homogénéité de la sursaturation, donc la largeur de la distribution de tailles ; il dépend de la vitesse, de la géométrie du barreau et du ballon, ce qui explique une partie des difficultés de mise à l'échelle. | R4 |
| **Centrifugation (vitesse ou accélération, durée) et sélection de taille éventuelle**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugation et la précipitation sélective en taille retirent les plus petites ou les plus grosses particules ; la distribution publiée peut dépendre autant de cette étape que de la synthèse. La précipitation sélective est explicitement utilisée dans la voie de référence de CdSe. | R2, R11 |
| **Nombre de cycles de précipitation et redispersion**<br/>`repetitions` |  | wash | Chaque cycle retire des ligands libres et liés ; deux ou trois cycles sont courants, au-delà la stabilité colloïdale et le rendement quantique baissent. Donné dans environ la moitié des lavages des extractions v2. | R11 |
| **Conservation (solvant, concentration, atmosphère, lumière, température, durée avant mesure)**<br/>`storage_conditions` |  | store | Les nanocristaux évoluent après synthèse (oxydation, perte de ligands, transformation de phase des pérovskites) ; le délai et les conditions entre synthèse et mesure expliquent des écarts de rendement quantique. Le protocole de CsPbBr3 range ces conditions parmi les facteurs de reproductibilité. | R11 |

## Résultats à relever sur le produit

- Rendement chimique (fraction du précurseur limitant convertie) `yield` (%)

<details>
<summary>Ce que chaque source apporte (11)</summary>

- **R1** : Modèle de nucléation en bouffée suivie d'une croissance contrôlée, à la base de toutes les synthèses de nanocristaux monodisperses.
- **R2** : Article fondateur de l'injection à chaud : injection rapide d'organométalliques dans un solvant coordinant chaud, nucléation discrète, croissance contrôlée, réglage de la température de croissance, précipitation sélective en taille ; températures d'injection et de croissance par composition.
- **R3** : Revue de référence sur la synthèse de nanocristaux monodisperses (injection à chaud, chauffage progressif, décomposition thermique, polyol) et sur les mécanismes de nucléation et de focalisation de taille. Tient lieu de handbook.
- **R4** : Revue des mécanismes des deux méthodes (nucléation en bouffée, croissance limitée par la diffusion, focalisation) et explication théorique du rôle de la sursaturation, de la concentration et du mélange.
- **R5** : Rôles de l'oléylamine (solvant, ligand, réducteur, complexant formant des précurseurs secondaires) ; qualité commerciale et impuretés. Citée pour reagent_purity.
- **R6** : Introduit l'octadécène non coordinant : la réactivité des monomères, donc la taille, se règle par la concentration en acide oléique (plus d'acide, cristaux plus gros).
- **R7** : Les impuretés phosphorées du TOPO commercial varient d'un lot à l'autre et décident de la croissance de points, bâtonnets ou fils de CdSe ; identification par RMN 31P et réajout contrôlé dans du TOPO purifié pour rendre les synthèses reproductibles.
- **R8** : Compare l'oléylamine technique à 70 % à des qualités plus pures, identifie isomères trans et carbamates formés avec le CO2 de l'air, et propose une purification ; justifie de déclarer grade et lot. Auteurs à relever depuis le PC.
- **R9** : Relation linéaire reproductible entre la quantité d'acide oléique et la position du pic excitonique de PbS pour des températures d'injection de 95 à 185 °C ; la taille est fixée par l'acide oléique à température d'injection donnée.
- **R10** : Voie de référence des CsPbX3 : oléate de césium injecté dans PbX2 solubilisé par oléylamine/acide oléique dans l'octadécène à 140–200 °C ; croissance en 1–3 s, taille réglée par la température plutôt que par la durée.
- **R11** : Protocole détaillé et facteurs de reproductibilité intrinsèques et extrinsèques : préparation des précurseurs, trempe au bain de glace en moins de 5 s, purification et conservation.

</details>
