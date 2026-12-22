<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/heat_up.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/heat_up.md">Español</a></p>

# Chauffage progressif (synthèse colloïdale « heat-up »)

`heat_up` · [Retour aux grilles de méthode](README.md)

> Tous les réactifs sont mélangés à froid, puis chauffés selon une rampe contrôlée.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 7 recommandés |
| **Sources** | 11, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Park J., An K., Hwang Y., Park J.-G., Noh H.-J., Kim J.-Y., Park J.-H., Hwang N.-M., Hyeon T., Ultra-large-scale syntheses of monodisperse nanocrystals, Nature Materials 3, 891–895, 2004. | article fondateur | [DOI](https://doi.org/10.1038/nmat1251) | pas encore |
| R2 | Kwon S. G., Piao Y., Park J., Angappane S., Jo Y., Hwang N.-M., Park J.-G., Hyeon T., Kinetics of monodisperse iron oxide nanocrystal formation by « heating-up » process, Journal of the American Chemical Society 129, 12571–12584, 2007. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ja074633q) | pas encore |
| R3 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | revue | [DOI](https://doi.org/10.1002/smll.201002022) | pas encore |
| R4 | van Embden J., Chesman A. S. R., Jasieniak J. J., The heat-up synthesis of colloidal nanocrystals, Chemistry of Materials 27, 2246–2285, 2015. | revue | [DOI](https://doi.org/10.1021/cm5028964) | pas encore |
| R5 | Kwon S. G., Hyeon T., Colloidal chemical synthesis and formation kinetics of uniformly sized nanocrystals of metals, oxides, and chalcogenides, Accounts of Chemical Research 41, 1696–1709, 2008. | revue | [DOI](https://doi.org/10.1021/ar8000537) | pas encore |
| R6 | Hufschmid R., Arami H., Ferguson R. M., Gonzales M., Teeman E., Brush L. N., Browning N. D., Krishnan K. M., Synthesis of phase-pure and monodisperse iron oxide nanoparticles by thermal decomposition, Nanoscale 7, 11142–11154, 2015. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/c5nr01651g) | pas encore |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | pas encore |
| R8 | Nader K., Castellanos-Rubio I., Orue I., Iglesias-Rojas D., Barón A., Gil de Muro I., Lezama L., Insausti M., Getting insight into how iron(III) oleate precursors affect the features of magnetite nanoparticles, Journal of Solid State Chemistry 316, 123619, 2022. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.jssc.2022.123619) | pas encore |
| R9 | Sun S., Zeng H., Size-Controlled Synthesis of Magnetite Nanoparticles, Journal of the American Chemical Society 124, 8204–8205, 2002. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ja026501x) | pas encore |
| R10 | Ullrich A., Rahman M. M., Azhar A., Kühn M., Albrecht M., Synthesis of iron oxide nanoparticles by decomposition of iron-oleate: influence of the heating rate on the particle size, Journal of Nanoparticle Research 24, 183, 2022. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1007/s11051-022-05554-9) | pas encore |
| R11 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | revue | [DOI](https://doi.org/10.1002/anie.200603148) | pas encore |

## Explication

Synthèse de nanocristaux colloïdaux dans laquelle tous les réactifs (précurseur métallique, souvent un complexe métal-carboxylate ou un acétylacétonate, ligands et solvant à haut point d'ébullition) sont mélangés à basse température puis chauffés selon un programme contrôlé jusqu'à une température de vieillissement (souvent le reflux, 250–330 °C). Les monomères s'accumulent pendant la montée jusqu'à une nucléation en bouffée, suivie d'une focalisation de taille : le même cadre théorique que l'injection à chaud s'applique. La vitesse de montée, le palier intermédiaire éventuel, la température finale et la durée règlent taille et forme ; la méthode se prête à la production de dizaines de grammes.

**Ce que la grille couvre.** Inclus : chauffage d'un mélange complet depuis l'ambiante (ou après dégazage) avec rampe, paliers et reflux, y compris les variantes « non-injection » des points quantiques. Exclus : injection rapide d'un réactif dans un milieu chaud (hot_injection) ; chauffage en autoclave (solvothermal) ; reflux en solvant polaire sans programme de nucléation contrôlé (solution_reflux, par exemple voie polyol simple) ; préparation séparée du complexe métal-oléate (precursor_preparation, voie à part si les auteurs la détaillent). La voie porte aussi thermal_decomposition quand le précurseur est un complexe qui se décompose (oléate de fer).

**Étapes habituelles** : `dissolve`, puis `mix`, puis `degas`, puis `heat`, puis `react`, puis `cool`, puis `add`, puis `centrifuge`, puis `wash`, puis `disperse`, puis `store`, puis `collect`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature du précurseur métallique (oléate, acétylacétonate, carbonyle ; préparé ou commercial)**<br/>`precursor_identity` |  | mix | La température de décomposition du précurseur fixe le moment de la nucléation : le complexe oléate de fer se décompose vers 320 °C, l'acétylacétonate de fer bien plus bas, ce qui donne des programmes et des tailles différents. Un précurseur « oléate de fer » n'est pas une espèce définie : son mode de préparation change la taille et la forme des particules obtenues. | R4, R9, R7 |
| **Préparation du complexe métal-carboxylate (réactifs, solvants, lavage, séchage, vieillissement)**<br/>`metal_complex_preparation` |  | mix | Cinq préparations différentes de l'oléate de fer(III) donnent des magnétites de 10 à 40 nm et de formes cuboctaédrique, octaédrique ou sphérique ; un rapport fer/oléate inférieur ou égal à 3 donne des octaèdres. Le séchage (eau et solvant résiduels, acide libre) et le vieillissement du complexe changent sa composition. C'est la principale source d'irreproductibilité de la méthode et l'étape la plus souvent résumée en une phrase. | R9, R7, R8 |
| **Pureté et fournisseur des ligands et solvants (acide oléique, oléate de sodium, octadécène)**<br/>`reagent_purity` | % | mix | Avec un oléate de sodium de basse qualité, la sélectivité de taille et de forme des nanocubes d'oxyde de fer est en partie perdue ; l'acide oléique technique (90 %) et l'octadécène contiennent des isomères et des oxydes qui changent la cinétique. | R7 |
| **Solvant à haut point d'ébullition (1-octadécène, éther de dioctyle, docosène) et volume**<br/>`solvent` |  | mix | Le point d'ébullition du solvant fixe la température de reflux, donc le plafond de la synthèse : changer d'éther de dioctyle à l'octadécène ou à un alcane plus lourd fait varier la taille de plusieurs nanomètres, comme l'exploitent les synthèses à grande échelle de l'oxyde de fer. L'ajout du précurseur élève légèrement la température de reflux. | R1, R6, R7 |
| **Concentration du précurseur métallique**<br/>`molar_concentration` | mol/L | mix | La concentration en précurseur, avec la quantité de surfactant, la température, la rampe et la durée, fait partie des paramètres ajustés pour obtenir des tailles de 2 à 30 nm ; elle change aussi la quantité de chaleur à fournir et le temps de montée réel à l'échelle du gramme. | R6, R1 |
| **Ligand en excès (acide oléique, oléylamine, oléate de sodium) : nature et rapport au métal**<br/>`ligand_concentration` | mol/mol | mix | Un grand excès d'acide oléique (jusqu'à 25:1) retarde la nucléation et donne des particules plus grosses et uniformes, avec un compromis entre grande taille et distribution étroite ; le rapport acide oléique/oléate de sodium contrôle la forme (sphères ou cubes). Le rapport à donner est celui des moles de ligand libre par mole de métal. | R6, R7 |
| **Dégazage : température, durée et vide avant la montée**<br/>`temperature` | °C | degas | Un palier sous vide vers 100 °C pendant environ une heure retire l'eau et les solvants légers (hexane) du complexe ; l'eau résiduelle change la décomposition et peut favoriser des hydroxydes ou modifier la forme. Aucune voie heat-up ne figure dans les extractions v2 ; dans les voies par injection, le dégazage est décrit quand il existe. | R7, R6 |
| **Atmosphère (azote, argon, sous flux ou statique) pendant la montée et le reflux**<br/>`atmosphere` |  | heat | Pour les oxydes de fer, l'oxygène disponible détermine la phase (wüstite Fe1−xO, magnétite, cœur-coquille Fe1−xO\|Fe3−δO4) et donc les propriétés magnétiques ; la pureté de phase se contrôle en partie par l'atmosphère. Un flux de gaz entraîne aussi les produits volatils de décomposition. | R6, R7 |
| **Vitesse de montée vers la température de vieillissement**<br/>`heating_rate` | °C/min | heat | C'est le paramètre propre à la méthode : avec l'acétylacétonate de fer, passer de 6,4 à 0,8 °C/min fait passer la taille d'environ 6 à 27 nm ; avec l'oléate de fer, l'effet de la rampe sur la taille est mesuré entre 1 et plusieurs °C/min, et une rampe trop lente (2,2 °C/min) a donné des particules polydisperses. La rampe réelle dépend de la puissance du chauffe-ballon et du volume, et une consigne de rampe non tenue est fréquente. | R10, R7, R6 |
| **Température de vieillissement ou de reflux (mesurée dans la solution)**<br/>`temperature_final` | °C | react | La nucléation en bouffée a lieu près de la température de décomposition du complexe (vers 320 °C pour l'oléate de fer) : quelques degrés en plus ou en moins changent la vitesse de décomposition et la taille. La température de reflux réelle dépend du solvant, du précurseur ajouté et de la perte de composés volatils ; elle doit être mesurée dans la solution par un thermocouple régulé. | R2, R7, R6 |
| **Durée du palier à la température finale**<br/>`duration` | min | react | Après la nucléation, la distribution se resserre (focalisation) puis s'élargit si le palier se prolonge (mûrissement) ; la durée au reflux, avec la température et le surfactant, règle la taille et la forme des nanocristaux d'oxyde de fer. Elle doit être comptée à partir de l'atteinte de la température finale. | R2, R7, R3 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Palier intermédiaire (nucléation ou décomposition) : température et durée**<br/>`temperature_intermediate` | °C | heat | Beaucoup de protocoles marquent un palier (par exemple vers 200 °C) pour accumuler les monomères ou décomposer le précurseur avant de monter au reflux ; ce palier sépare nucléation et croissance et sa durée change la taille. Son absence doit être distinguée d'un oubli. | R11, R2, R5 |
| **Mesure et régulation de la température (thermocouple dans la solution, régulateur, chauffe-ballon)**<br/>`temperature_measurement_method` |  | heat | La rampe et la température finale ne sont reproductibles que si elles sont mesurées dans la solution et régulées ; une consigne de chauffe-ballon ou une température de bain ne disent pas la température du mélange. Les protocoles soigneux indiquent le régulateur utilisé. | R7 |
| **Agitation pendant la montée et le palier**<br/>`stirring_speed` | rpm | react | Le mélange homogénéise la température dans un ballon chauffé par le fond ; à grande échelle (dizaines de grammes), le gradient thermique et la qualité du mélange deviennent limitants pour la monodispersité. | R1, R4 |
| **Refroidissement après le palier (retrait du chauffage, air, bain)**<br/>`cooling` |  | cool | Le refroidissement lent depuis 300 °C dure plusieurs minutes pendant lesquelles la croissance continue ; il peut aussi être le moment d'une oxydation si l'atmosphère n'est pas maintenue. | R6 |
| **Oxydation ou traitement post-synthèse en solution (air, oxydant, recuit doux) pour fixer la phase**<br/>`post_oxidation` |  | react | Les oxydes de fer obtenus par décomposition contiennent souvent un cœur de wüstite ; une oxydation contrôlée après synthèse donne une phase unique et change fortement les propriétés magnétiques. Quand elle existe, elle doit être décrite comme une étape. | R6, R7 |
| **Purification : anti-solvant, rapport de volume, solvant de redispersion**<br/>`antisolvent` | v/v | add | Éthanol, acétone ou isopropanol précipitent les particules et retirent l'excès de ligand ; le choix et le nombre de cycles fixent la quantité de ligand résiduel, donc la dispersibilité et l'échange de ligands ultérieur. | R6 |
| **Centrifugation (vitesse, durée, nombre de cycles) et sélection de taille**<br/>`centrifuge_speed` | rpm | centrifuge | Comme pour l'injection à chaud, une centrifugation sélective trie les tailles ; la distribution publiée peut en dépendre. Pour les particules magnétiques, la séparation magnétique remplace parfois la centrifugation et doit alors être décrite. | R1 |

## Résultats à relever sur le produit

- Rendement et masse par lot `yield` (%)

<details>
<summary>Ce que chaque source apporte (11)</summary>

- **R1** : Article fondateur de la voie heat-up par décomposition de complexes métal-oléate : jusqu'à 40 g de nanocristaux monodisperses par lot, sans tri de taille ; taille réglée par le solvant (point d'ébullition).
- **R2** : Cinétique de la voie heat-up : décomposition du complexe oléate de fer vers 320 °C, intermédiaires servant de monomères, nucléation en bouffée puis focalisation ; modèle montrant que heat-up et injection à chaud relèvent du même cadre de LaMer.
- **R3** : Revue des mécanismes de formation dans les deux méthodes ; référence de fond pour la focalisation et le rôle de la vitesse d'apport des monomères.
- **R4** : Revue dédiée à la méthode heat-up (mécanismes, choix des précurseurs, contrôle par la rampe et la réactivité) ; tient lieu de handbook. Titre, auteurs, année et DOI relevés dans la bibliographie d'un chapitre Springer, article non ouvert.
- **R5** : Décrit la voie heat-up en trois étapes (accumulation des monomères, nucléation en bouffée au palier, croissance) et ses variantes (décomposition thermique, sol-gel non hydrolytique, réduction thermique de Pd(acac)2). Référence de fond secondaire.
- **R6** : Gabarit de synthèse de nanoparticules d'oxyde de fer de 2 à 30 nm : concentration en précurseur, surfactant en excès (jusqu'à 25:1, particules plus grosses), température, rampe et durée réglés pour la taille ; contrôle de la pureté de phase.
- **R7** : Importance relative de la pureté des réactifs (oléate de sodium de basse qualité), du rapport acide oléique/oléate de sodium, de la température de reflux et de la rampe (2,2 contre 2,6–3,3 °C/min) sur la taille (8–27 nm) et la forme ; température régulée par un contrôleur ; l'ajout du précurseur élève le reflux.
- **R8** : Cinq oléates de fer(III) préparés dans des conditions différentes donnent des magnétites de 10 à 40 nm et de formes différentes ; un rapport Fe/oléate inférieur ou égal à 3 donne des octaèdres bien facettés.
- **R9** : Voie de référence par décomposition de Fe(acac)3 en présence d'acide oléique, d'oléylamine et d'un diol, avec paliers intermédiaires et reflux ; titre, année et DOI relevés dans les bibliographies de R6 et R10.
- **R10** : Effet de la vitesse de montée (à partir de 1 °C/min, jusqu'à 318 °C) sur la taille des oxydes de fer issus de l'oléate ; rappelle que pour Fe(acac)3 la taille passe de 6,3 à 27 nm quand la rampe passe de 6,4 à 0,8 °C/min.
- **R11** : Revue de référence couvrant la décomposition de complexes métal-surfactant, les paliers de vieillissement et le mûrissement digestif ; source pour les paliers intermédiaires.

</details>
