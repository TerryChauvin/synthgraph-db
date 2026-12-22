<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/biomineralization.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/biomineralization.md">Español</a></p>

# Biominéralisation et minéralisation biomimétique

`biomineralization` · [Retour aux grilles de méthode](README.md)

> Un minéral se forme dans des conditions proches du vivant, avec un organisme ou une molécule qui le guide.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 8 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | T. Kokubo, H. Takadama, How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27(15), 2907–2915, 2006. | article fondateur | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | pas encore |
| R2 | ISO 23317:2025, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials, Organisation internationale de normalisation, 2025 (remplace ISO 23317:2014). | norme | [lien](https://www.iso.org/standard/82119.html) | pas encore |
| R3 | F. Baino, S. Yamaguchi, The use of simulated body fluid (SBF) for assessing materials bioactivity in the context of tissue engineering: review and challenges, Biomimetics 5(4), 57, 2020. | revue | [DOI](https://doi.org/10.3390/biomimetics5040057) | pas encore |
| R4 | P. Habibovic, F. Barrère, C. A. van Blitterswijk, K. de Groot, P. Layrolle, Biomimetic hydroxyapatite coating on metal implants, Journal of the American Ceramic Society 85(3), 517–522, 2002. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1111/j.1151-2916.2002.tb00126.x) | pas encore |
| R5 | M. J. Olszta, X. Cheng, S. S. Jee, R. Kumar, Y.-Y. Kim, M. J. Kaufman, E. P. Douglas, L. B. Gower, Bone structure and formation: a new perspective, Materials Science and Engineering R: Reports 58(3–5), 77–116, 2007. | revue | [DOI](https://doi.org/10.1016/j.mser.2007.05.001) | pas encore |
| R6 | S. V. Dorozhkin, Calcium orthophosphates (CaPO4): occurrence and properties, Progress in Biomaterials 5, 9–70, 2016 (en ligne 2015). | revue | [DOI](https://doi.org/10.1007/s40204-015-0045-z) | pas encore |

## Explication

Formation d'un minéral (apatite et autres phosphates de calcium, carbonate de calcium, silice, oxydes de fer) dans des conditions proches des conditions physiologiques, soit par un système biologique (cellules, bactéries, enzymes, protéines, matrice de collagène), soit par une solution métastable qui imite un fluide biologique (fluide corporel simulé, SBF) sur un substrat ou un gabarit. La sursaturation est faible et la nucléation hétérogène, guidée par la chimie de surface du substrat, par des macromolécules ou par des précurseurs amorphes ; les produits sont des couches d'apatite carbonatée, des composites minéral-matrice et des particules de morphologie contrôlée. Domaine : 20–40 °C, pH 7–7,6, pression atmosphérique, durées de quelques heures à plusieurs semaines.

**Ce que la grille couvre.** Inclus : revêtement biomimétique d'apatite par trempage dans un SBF (simple ou concentré), minéralisation intra- et extrafibrillaire du collagène (dont le procédé par précurseur liquide induit par un polymère), précipitation de carbonate de calcium induite par des bactéries ou des enzymes (uréase), minéralisation dans des cellules ou des hydrogels. Exclus : l'essai de bioactivité par immersion dans un SBF d'un matériau déjà fait (technique de mesure SBF_immersion, pas une synthèse), la précipitation d'hydroxyapatite par une base à pH élevé (precipitation), la voie hydrothermale ou sol-gel, la synthèse par extrait de plante réducteur (green_synthesis).

**Étapes habituelles** : `polish`, puis `etch`, puis `functionalize`, puis `dissolve`, puis `adjust_ph`, puis `add`, puis `transfer`, puis `age`, puis `wash`, puis `dry`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Solution minéralisante (type de SBF ou recette, concentrations ioniques, ordre de dissolution)**<br/>`mineralizing_solution` | mmol/L | dissolve | Les recettes de SBF diffèrent (SBF « corrigé » de Kokubo, SBF révisé, solutions sans tampon, milieux de culture) par leurs concentrations en Ca²⁺, HPO4²⁻, HCO3⁻ et Mg²⁺, ce qui change la sursaturation vis-à-vis de l'apatite et la vitesse de dépôt ; l'ordre de dissolution des sels et l'ajustement du pH à 36,5 °C évitent une précipitation pendant la préparation. Les articles écrivent souvent « SBF préparé selon Kokubo » sans dire quelle version. | R1, R2, R3 |
| **Facteur de concentration de la solution (1×, 1,5×, 5×, 10× SBF)**<br/>`solution_concentration_factor` |  | dissolve | Les revêtements biomimétiques rapides utilisent des solutions plusieurs fois plus concentrées que le plasma pour déposer une couche en heures plutôt qu'en semaines : la phase déposée (apatite, phosphate octocalcique, phosphate amorphe), sa cristallinité et son adhérence changent avec ce facteur. Les procédés en deux étapes enchaînent une solution concentrée de germination puis une solution de croissance. | R4, R3 |
| **Tampon (Tris/HCl, HEPES, aucun) et concentration**<br/>`buffer` | mmol/L | adjust_ph | Le tampon maintient le pH près de 7,4 ; le Tris complexe faiblement le calcium et son pKa dépend fortement de la température, l'HEPES se comporte autrement, et une solution non tamponnée dérive par perte de CO2. Changer de tampon change le dépôt. Souvent sous-entendu par la recette. | R3, R1 |
| **pH de la solution (et température à laquelle il est ajusté)**<br/>`ph` |  | adjust_ph | La sursaturation vis-à-vis de l'apatite croît très vite avec le pH : quelques dixièmes d'unité au-dessus de 7,4 suffisent à provoquer une précipitation homogène dans la solution au lieu d'un dépôt sur le substrat. Le pH doit être ajusté à la température d'usage (36,5 °C pour le SBF), ce que les articles précisent rarement. | R2, R3 |
| **Substrat ou gabarit (métal, verre bioactif, polymère, collagène, hydrogel, cellules)**<br/>`substrate` |  | transfer | La nucléation hétérogène dépend des groupes de surface (Ti–OH, Si–OH, carboxylates, phosphates) et de la charge : sans groupe fonctionnel adapté, un métal ou un polymère ne se couvre pas en solution diluée. Pour un gabarit organique (fibrilles de collagène), sa nature, sa densité et son état de réticulation conditionnent la minéralisation intrafibrillaire. | R1, R5, R4 |
| **Prétraitement du substrat (polissage, décapage, traitement alcalin et thermique, fonctionnalisation)**<br/>`substrate_cleaning` |  | etch | Le traitement du titane par NaOH concentré puis chauffage, ou une fonctionnalisation par groupes carboxyle ou phosphate, crée les sites qui déclenchent la nucléation de l'apatite ; sans ce prétraitement, le même substrat reste nu dans le même SBF. Les concentrations, températures et durées de ces traitements sont à relever comme une étape à part entière. | R1, R4 |
| **Température d'immersion ou d'incubation**<br/>`temperature` | °C | age | La solubilité des phosphates de calcium diminue quand la température monte, donc la sursaturation augmente ; le SBF est défini à 36,5 °C, et une immersion à 37 °C contre l'ambiante change la vitesse de dépôt. Les étuves et bains doivent être précisés. | R2, R1 |
| **Rapport volume de solution / surface de l'échantillon**<br/>`solution_volume_to_area` | mL/mm² | transfer | Une petite quantité de solution s'épuise en ions et son pH dérive, surtout au contact de matériaux qui libèrent des ions ; la norme et les recommandations de Kokubo fixent le volume en fonction de la surface (Vs = Sa/10, Vs en mL et Sa en mm²). Les matériaux poreux ou en poudre, de grande surface, sont hors du domaine de cette règle. Le volume est souvent donné, la surface rarement. | R2, R1, R3 |
| **Durée d'immersion ou d'incubation**<br/>`duration` | j | age | La couche passe par une période d'induction, une nucléation puis une croissance qui l'épaissit ; quelques heures en solution concentrée, une à quatre semaines en SBF simple. La phase et la cristallinité évoluent avec la durée (phosphate amorphe puis apatite). Toujours donnée. | R1, R4 |
| **Renouvellement de la solution (fréquence) ou circulation**<br/>`solution_renewal` | h | age | Renouveler la solution toutes les 24 à 48 h compense l'épuisement en calcium et phosphate et la dérive du pH ; une circulation continue (régime dynamique) se rapproche des conditions in vivo et change la couche formée. Sans cette information, une immersion de deux semaines n'est pas reproductible. Souvent omis. | R3, R1 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Additif de contrôle (polyaspartate, protéines non collagéniques, citrate, Mg²⁺) et concentration**<br/>`growth_modifier` |  | dissolve | Un polyélectrolyte acide (polyaspartate) stabilise un précurseur amorphe liquide qui s'infiltre dans les fibrilles de collagène avant de cristalliser : c'est ce qui permet la minéralisation intrafibrillaire ; Mg²⁺ et le citrate inhibent ou orientent la cristallisation. Essentiel quand présent, avec sa masse molaire et sa concentration. | R5, R6 |
| **Agent biologique (souche bactérienne, lignée cellulaire, enzyme : nature, concentration, milieu de culture)**<br/>`biological_agent` |  | add | Quand la minéralisation est induite par un organisme ou une enzyme (bactérie uréolytique, ostéoblastes, uréase), la souche ou la lignée, la densité cellulaire ou l'activité enzymatique et le milieu fixent la vitesse de production des ions et le site de dépôt. Sans objet pour un SBF seul ; essentiel pour une voie biologique. | R6, R5 |
| **Régime hydrodynamique (statique, agité, sous flux)**<br/>`stirring_speed` | rpm | age | En statique, des précipités formés dans la solution se déposent sur la face supérieure de l'échantillon et peuvent être confondus avec une couche formée par nucléation de surface ; une agitation ou un flux homogénéisent la solution. La position de l'échantillon (vertical, face vers le bas) et le régime doivent être notés. | R3 |
| **Récipient (polyéthylène, polystyrène, verre) et fermeture**<br/>`reactor_type` |  | age | Le verre libère du silicate et offre des sites de nucléation qui consomment les ions de la solution ; les recommandations préconisent des récipients en plastique fermés pour limiter aussi l'échange de CO2 avec l'air. Rarement précisé. | R1, R2 |
| **Atmosphère d'incubation (air, 5 % CO2, flacon fermé)**<br/>`atmosphere` |  | age | Le système carbonate-bicarbonate de la solution s'équilibre avec le CO2 de l'atmosphère : un flacon ouvert perd du CO2 et monte en pH, un incubateur à 5 % de CO2 le stabilise. L'atmosphère conditionne donc la carbonatation de l'apatite et la dérive du pH. Souvent implicite. | R3 |
| **Suivi de la solution (pH, concentrations en Ca et P au cours de l'immersion)**<br/>`solution_monitoring` |  | age | Le suivi du pH et des concentrations en calcium et phosphate montre si la solution s'est épuisée ou a précipité dans le volume, ce qui distingue une vraie croissance de surface d'un dépôt de précipités. Il fait partie des contrôles recommandés pour interpréter une couche. | R3, R2 |
| **Rinçage après retrait (eau déionisée, doux)**<br/>`wash_solvent` |  | wash | Un rinçage doux à l'eau déionisée retire les sels de la solution sans arracher une couche encore peu adhérente ; un rinçage vigoureux ou à l'éthanol change la masse et l'épaisseur mesurées. Souvent mentionné sans détail. | R2 |
| **Température de séchage**<br/>`temperature` | °C | dry | Les phosphates de calcium hydratés (phosphate octocalcique, brushite) et le phosphate amorphe se transforment ou se déshydratent au séchage à chaud ; un séchage à l'ambiante ou en dessiccateur conserve la phase formée. Les composites organiques demandent souvent une lyophilisation. | R6 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Article de référence du SBF : composition, préparation, rapport volume/surface, corrélation entre formation d'apatite in vitro et bioactivité in vivo ; base de la solution minéralisante et des conditions d'immersion. Sa portée prédictive est discutée (Bohner et coll.).
- **R2** : Norme de préparation du SBF et d'essai de formation d'apatite sur matériaux massifs ; exclut les matériaux poreux et particulaires. Seules les notices de catalogue ont été vues.
- **R3** : Revue en accès libre des formulations de SBF et des paramètres d'essai (formulation, circulation, renouvellement, géométrie, tampon) et de leurs effets ; source principale pour les paramètres de solution et de régime.
- **R4** : Revêtement biomimétique en deux étapes (solution sursaturée de germination puis de croissance) sur titane et tantale poreux ; source pour le facteur de concentration et le substrat. Copie en dépôt institutionnel.
- **R5** : Revue de la minéralisation du collagène et du procédé par précurseur liquide induit par un polymère (PILP) : rôle du gabarit et des additifs polyanioniques dans la minéralisation intrafibrillaire.
- **R6** : Revue en accès libre des phosphates de calcium (phases, solubilités, stabilité, biominéralisation) ; source pour les phases hydratées et les additifs.

</details>
