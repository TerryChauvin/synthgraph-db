<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/reverse_microemulsion.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/reverse_microemulsion.md">Español</a></p>

# Synthèse en microémulsion inverse (micelles inverses)

`reverse_microemulsion` · [Retour aux grilles de méthode](README.md)

> La réaction a lieu dans des gouttelettes d'eau nanométriques dispersées dans une huile.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 7 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Pileni M.-P., The role of soft colloidal templates in controlling the size and shape of inorganic nanocrystals, Nature Materials 2, 145–150, 2003. | revue | [DOI](https://doi.org/10.1038/nmat817) | pas encore |
| R2 | Eastoe J., Hollamby M. J., Hudson L., Recent advances in nanoparticle synthesis with reversed micelles, Advances in Colloid and Interface Science 128–130, 5–15, 2006. | revue | [DOI](https://doi.org/10.1016/j.cis.2006.11.009) | pas encore |
| R3 | Ganguli A. K., Ganguly A., Vaidya S., Microemulsion-based synthesis of nanocrystalline materials, Chemical Society Reviews 39, 474–485, 2010. | revue | [DOI](https://doi.org/10.1039/b814613f) | pas encore |
| R4 | Malik M. A., Wani M. Y., Hashim M. A., Microemulsion method: A novel route to synthesize organic and inorganic nanomaterials, Arabian Journal of Chemistry, 2010 (en ligne). | revue | [DOI](https://doi.org/10.1016/j.arabjc.2010.09.027) | pas encore |
| R5 | Arriagada F. J., Osseo-Asare K., Synthesis of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: Effects of the Water/Surfactant Molar Ratio and Ammonia Concentration, Journal of Colloid and Interface Science 211, 210–220, 1999. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1006/jcis.1998.5985) | pas encore |
| R6 | Osseo-Asare K., Arriagada F. J., Growth Kinetics of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: A Reverse Micellar Pseudophase Reaction Model, Journal of Colloid and Interface Science 218, 68–76, 1999. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1006/jcis.1999.6232) | pas encore |
| R7 | Lin C.-H., Chang J.-H., Yeh Y.-Q., Wu S.-H., Liu Y.-H., Mou C.-Y., Formation of hollow silica nanospheres by reverse microemulsion, Nanoscale 7, 9614–9626, 2015. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/c5nr01395j) | pas encore |
| R8 | Kembuan C., Saleh M., Rühle B., Resch-Genger U., Graf C., Coating of upconversion nanoparticles with silica nanoshells of 5–250 nm thickness, Beilstein Journal of Nanotechnology 10, 2410–2421, 2019. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3762/bjnano.10.231) | pas encore |
| R9 | Finnie K. S., Bartlett J. R., Barbé C. J. A., Kong L., Formation of silica nanoparticles in microemulsions, Langmuir 23, 3017–3024, 2007. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/la0624283) | pas encore |

## Explication

Synthèse de nanoparticules dans les gouttelettes d'eau nanométriques d'une microémulsion eau-dans-huile, thermodynamiquement stable, formée d'une phase huileuse (cyclohexane, n-heptane, isooctane), d'un tensioactif (AOT, CTAB, Triton X-100, Igepal CO-520) et souvent d'un cotensioactif (alcool à chaîne moyenne). Les réactifs aqueux sont apportés par deux microémulsions mélangées ou par ajout direct ; les échanges entre gouttelettes par collision font réagir les réactifs, et la taille des gouttelettes, fixée surtout par le rapport molaire eau/tensioactif (w0 ou R), contrôle en partie la taille des particules. Le même milieu sert à déposer une coquille de silice par hydrolyse du TEOS catalysée par l'ammoniac. Conditions : température ambiante à 80 °C, pression atmosphérique.

**Ce que la grille couvre.** Inclus : microémulsions eau-dans-huile et micelles inverses (y compris eau dans CO2 supercritique), précipitation, réduction ou hydrolyse dans les gouttelettes, enrobage de cœurs par silice ou polymère dans le même milieu. Exclus : microémulsion directe huile-dans-eau et émulsions cinétiquement stables (macroémulsions, miniémulsions de polymérisation : polymerization), gabarit de tensioactif en phase aqueuse pour silices mésoporeuses (templating), enrobage de Stöber en milieu alcoolique homogène (sol_gel). Une calcination ultérieure pour retirer le tensioactif ou cristalliser relève de thermal_treatment.

**Étapes habituelles** : `dissolve`, puis `mix`, puis `disperse`, puis `add`, puis `stir`, puis `react`, puis `age`, puis `centrifuge`, puis `wash`, puis `dry`, puis `collect`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Tensioactif (nature, masse molaire ou degré d'éthoxylation, fournisseur)**<br/>`surfactant` |  | mix | La nature du tensioactif fixe la rigidité du film interfacial, donc la vitesse d'échange entre gouttelettes qui gouverne la croissance ; elle fait partie des cinq paramètres dominants de la taille relevés dans les revues (avec le solvant, les concentrations, les additifs ioniques et w0). Pour les éthoxylés (Igepal, Triton), le degré d'éthoxylation et le fournisseur changent la région d'existence de la microémulsion. | R2, R3, R1 |
| **Cotensioactif (n-hexanol, n-butanol, pentanol) : nature et rapport au tensioactif**<br/>`cosurfactant`<br/>*seulement si : microémulsion à quatre constituants* | mol/mol | mix | Avec les tensioactifs ioniques comme le CTAB, le cotensioactif est nécessaire pour former la microémulsion ; il assouplit le film, accélère l'échange entre gouttelettes et change la taille et la forme des particules. Sa quantité est parfois omise alors qu'elle déplace les limites de phase. | R3, R4 |
| **Phase huileuse continue (cyclohexane, n-heptane, isooctane, décane)**<br/>`solvent` |  | mix | La longueur de chaîne de l'huile change la pénétration dans le film de tensioactif et la taille des gouttelettes ; pour les sphères de silice creuses, changer l'alcane, son volume molaire ou ajouter un cosolvant suffit à régler la taille. Le solvant est en général donné. | R7, R2 |
| **Rapport molaire eau/tensioactif w0 (ou R), en comptant l'eau des solutions aqueuses ajoutées**<br/>`water_to_surfactant_ratio` | mol/mol | mix | w0 fixe le rayon des gouttelettes et l'état de l'eau (liée ou libre, transition vers w0 ≈ 1 pour le NP-5) ; la taille des particules en dépend, mais pas toujours de façon monotone : pour la silice, elle décroît avec R à faible ammoniac et passe par un minimum à forte concentration d'ammoniac. Chaque ajout de solution aqueuse augmente w0 et peut créer des micelles vides qui nucléent des particules sans cœur lors d'un enrobage. Beaucoup d'articles donnent des volumes sans le rapport. | R5, R1, R8 |
| **Concentration du tensioactif dans l'huile**<br/>`surfactant_concentration` | % massique | mix | À w0 constant, elle fixe le nombre de gouttelettes, donc le nombre de germes et, pour un enrobage, le rapport micelles/cœurs à garder constant pour éviter les particules sans cœur. Il existe une concentration minimale (environ 1,1 % massique pour NP-5/cyclohexane) en dessous de laquelle la phase aqueuse n'est pas solubilisée. | R5, R8 |
| **Concentration des réactifs dans la phase aqueuse dispersée**<br/>`molar_concentration` | mol/L | dissolve | La concentration en sel dans les gouttelettes détermine le nombre d'ions par gouttelette et donc, selon le mécanisme, la taille finale ; plusieurs études montrent que la taille des particules d'argent varie autant avec la concentration des réactifs qu'avec w0. Les sels ajoutés changent aussi la stabilité de la microémulsion. | R4, R2 |
| **Agent précipitant, réducteur ou catalyseur (NH3, NaOH, NaBH4, hydrazine) : nature et concentration dans la phase aqueuse**<br/>`precipitant_concentration` | % massique | add | Pour la silice, la concentration d'ammoniac dans la pseudo-phase aqueuse réduit le domaine d'existence de la microémulsion et change la dépendance de la taille à R ; une eau ammoniacale trop concentrée accélère l'hydrolyse du TEOS et produit des particules de silice sans cœur. En milieu acide (pH 1) ou basique (pH 11), la cinétique et la porosité de la silice diffèrent complètement. | R5, R8, R9 |
| **Rapports molaires (eau/TEOS h, réactifs entre eux, précurseur de coquille/cœurs)**<br/>`molar_ratio` |  | add | Le rapport eau/TEOS règle les vitesses relatives d'hydrolyse et de condensation, donc la taille des particules et l'épaisseur d'une coquille ; la quantité de TEOS par cœur fixe l'épaisseur visée (de 5 à plusieurs dizaines de nanomètres par ajouts successifs). | R6, R8, R4 |
| **Mode de mise en contact des réactifs (mélange de deux microémulsions, ajout d'une solution aqueuse ou d'un réactif pur à une microémulsion, ajouts successifs)**<br/>`addition_mode` |  | add | Mélanger deux microémulsions de même w0 ou ajouter directement un réactif ne donne pas les mêmes tailles ni polydispersités, parce que la répartition des réactifs entre gouttelettes et le w0 effectif diffèrent. Pour les coquilles épaisses, des ajouts par étapes en ajustant les volumes de tensioactif et d'huile gardent le rapport micelles/particules. | R1, R8, R4 |
| **Température de réaction**<br/>`temperature` | °C | react | La région d'existence d'une microémulsion à tensioactif non ionique dépend fortement de la température ; quelques degrés peuvent faire passer à une émulsion trouble ou à une séparation de phases. La température change aussi la vitesse d'échange entre gouttelettes et l'hydrolyse. Elle est souvent décrite comme « ambiante » sans valeur. | R3, R2 |
| **Durée de réaction ou de vieillissement**<br/>`duration` | h | age | La croissance de la silice en microémulsion est lente : dans des conditions typiques, la taille terminale n'est atteinte qu'après plusieurs jours, et la vitesse de croissance diminue quand R augmente. Une durée de 24 h contre 72 h donne des tailles différentes. | R6, R5 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Ordre d'ajout (cœurs, tensioactif, eau ammoniacale, TEOS ; ou microémulsion A dans B)**<br/>`addition_order` |  | add | Pour l'enrobage de nanoparticules hydrophobes, le tensioactif doit d'abord échanger les ligands de surface avant l'ajout de l'eau ammoniacale et du TEOS ; inverser l'ordre laisse des cœurs non enrobés ou agrégés. | R8 |
| **Enrobage : concentration et taille des cœurs dispersés dans l'huile**<br/>`core_particle_concentration` | g/L | disperse | Le rapport du nombre de cœurs au nombre de micelles décide si la silice croît sur les cœurs ou nuclée dans des micelles vides ; pour des cœurs de 24 nm à 3 g/L avec un rapport eau ammoniacale/Igepal de 1:9,5 en masse, moins de 1 % de particules sans cœur sont formées. | R8 |
| **Agitation pendant la réaction**<br/>`stirring_speed` | rpm | stir | L'agitation homogénéise la microémulsion après chaque ajout ; une agitation trop forte peut incorporer de l'air ou déstabiliser des systèmes proches d'une limite de phase. Rarement chiffrée (2 étapes sur 6 des extractions v2). | aucune |
| **Rupture de la microémulsion pour récupérer les particules (acétone, éthanol, méthanol : nature et volume)**<br/>`destabilizing_agent` | mL | add | L'ajout d'un solvant polaire casse la microémulsion et précipite les particules ; il conditionne l'agrégation des particules et la quantité de tensioactif entraînée, qui reste en surface si les lavages sont insuffisants. | R8, R4 |
| **Séparation (centrifugation : vitesse, durée)**<br/>`centrifuge_speed` | rpm | centrifuge | Les particules de quelques dizaines de nanomètres demandent des accélérations élevées ; une centrifugation insuffisante perd la fraction fine et change la distribution de tailles. | aucune |
| **Lavages (solvants, nombre de cycles) pour retirer tensioactif et huile**<br/>`wash_solvent` |  | wash | Le tensioactif résiduel modifie la charge de surface, la dispersibilité et la toxicité, et brûle en laissant du carbone si le produit est calciné ; les lavages successifs à l'éthanol et à l'eau sont le contrôle principal. Les solvants de lavage sont cités dans la moitié des voies v2, le nombre de cycles aussi. | R4 |
| **Séchage (mode et température) ou conservation en suspension**<br/>`drying_mode` |  | dry | Les nanoparticules de silice ou d'oxyde séchées s'agrègent irréversiblement ; beaucoup de protocoles les conservent en suspension dans l'éthanol ou l'eau, ce qui doit être dit pour interpréter les mesures de taille. | aucune |

## Résultats à relever sur le produit

- Rendement et concentration de produit par volume de microémulsion `yield` (%)

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **R1** : Revue de référence sur les micelles inverses comme nanoréacteurs : paramètres de contrôle de la taille (w0, adsorption des sels et molécules, mode de préparation) et limites du contrôle de forme.
- **R2** : Revue : la croissance dépend des échanges entre micelles ; cinq paramètres dominants de la taille (type de solvant, tensioactif et cotensioactif, concentration des réactifs, additifs ioniques, w0). Couvre aussi les microémulsions eau dans CO2 supercritique.
- **R3** : Revue tutorielle sur la structure et la dynamique des microémulsions et les facteurs (composants, w0, température) qui contrôlent taille et forme ; tient lieu de handbook.
- **R4** : Revue en accès libre : mécanismes de formation (nucléation, échange, croissance), rôle de w0 et de la concentration des réactifs (exemple de l'argent), cotensioactifs, rapport eau/TEOS pour Pd/SiO2.
- **R5** : Système NP-5/cyclohexane/eau ammoniacale : domaine d'existence réduit par l'ammoniac, concentration minimale de tensioactif (environ 1,1 % massique), transition eau liée/libre vers R ≈ 1, taille de silice (30–70 nm) dépendant de R et de l'ammoniac avec un minimum à forte concentration.
- **R6** : Cinétique de croissance : taille terminale atteinte après plusieurs jours ([TEOS] 0,024 M, h = 7,8), vitesse de croissance du premier ordre décroissant avec R ; modèle de pseudo-phase.
- **R7** : Igepal CA-520 : croissance en quatre étapes suivie par SAXS in situ ; la taille se règle par l'alcane (longueur de chaîne, volume molaire), le cosolvant et le rapport de tensioactifs.
- **R8** : Enrobage en microémulsion inverse (Igepal CO-520, cyclohexane, eau ammoniacale) : rapport eau ammoniacale/tensioactif, concentration des cœurs (3 g/L) et ajouts par étapes pour éviter les particules sans cœur ; une eau ammoniacale trop concentrée accélère l'hydrolyse du TEOS. Tableaux de composition par étape.
- **R9** : TMOS en microémulsion à pH 1,05 et 10,85 : sphères d'environ 5 nm microporeuses (510 m2/g) en milieu acide contre environ 11 nm denses en milieu basique ; effet du pH de la phase aqueuse sur l'hydrolyse et la porosité.

</details>
