<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/solution_combustion.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/solution_combustion.md">Español</a></p>

# Synthèse par combustion en solution (auto-combustion)

`solution_combustion` · [Retour aux grilles de méthode](README.md)

> Un mélange de nitrates et de combustible s'enflamme et donne un oxyde en quelques secondes.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 10 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Varma A., Mukasyan A. S., Rogachev A. S., Manukyan K. V., Solution combustion synthesis of nanoscale materials, Chemical Reviews 116 (2016) 14493–14586. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.6b00279) | pas encore |
| R2 | Chick L. A., Pederson L. R., Maupin G. D., Bates J. L., Thomas L. E., Exarhos G. J., Glycine-nitrate combustion synthesis of oxide ceramic powders, Materials Letters 10 (1990) 6–12. | article fondateur | [DOI](https://doi.org/10.1016/0167-577X(90)90003-5) | pas encore |
| R3 | Mukasyan A. S., Epstein P., Dinka P., Solution combustion synthesis of nanomaterials, Proceedings of the Combustion Institute 31 (2007) 1789–1795. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.proci.2006.07.052) | pas encore |
| R4 | Kang W., Ozgur D. O., Varma A., Solution combustion synthesis of high surface area CeO2 nanopowders for catalytic applications: reaction mechanism and properties, ACS Applied Nano Materials 1 (2018) 675–685. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsanm.7b00154) | pas encore |
| R5 | Carlos E., Martins R., Fortunato E., Branquinho R., Solution combustion synthesis: towards a sustainable approach for metal oxides, Chemistry – A European Journal 26 (2020) 9099–9125. | revue | [DOI](https://doi.org/10.1002/chem.202000678) | pas encore |
| R6 | Mimani T., Patil K. C., Solution combustion synthesis of nanoscale oxides and their composites, Materials Physics and Mechanics 4 (2001) 134–137. | article sur l'effet d'un paramètre | [lien](https://www.ipme.ru/e-journals/MPM/no_2401/mimani/mimani.pdf) | pas encore |

## Explication

Une solution aqueuse (ou un gel) contenant des sels oxydants, presque toujours des nitrates métalliques, et un combustible organique (urée, glycine, acide citrique, hydrazides) est chauffée : l'eau s'évapore, un gel se forme, puis une réaction redox exothermique s'amorce vers 150–300 °C et s'auto-entretient en quelques secondes. Les températures de flamme atteignent 1000–1500 °C, mais brièvement, et l'abondant dégagement gazeux (N2, CO2, H2O) produit des poudres d'oxydes volumineuses, nanocristallines et poreuses ; selon le rapport combustible/oxydant on obtient aussi des métaux ou des phases réduites.

**Ce que la grille couvre.** Inclus : combustion en volume dans un four préchauffé ou sur plaque chauffante, mode autopropagé, combustion assistée par micro-ondes, voies glycine-nitrate, urée-nitrate, citrate-nitrate (« sol-gel auto-combustion »), combustibles mélangés, ajout de nitrate d'ammonium. Exclus : une résine citrate ou Pechini décomposée progressivement sans inflammation relève de sol_gel ; la combustion à l'état solide de poudres (SHS) n'est pas couverte ; la pyrolyse de gouttelettes en flamme relève de spray_pyrolysis. La calcination éventuelle après combustion se décrit avec la grille thermal_treatment.

**Étapes habituelles** : `dissolve`, puis `mix`, puis `adjust_ph`, puis `stir`, puis `evaporate`, puis `combust`, puis `cool`, puis `grind`, puis `calcine`.

## Paramètres

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Sels oxydants (nitrates hydratés, nitrate d'ammonium cérique…) et leur hydratation**<br/>`precursor_identity` |  | dissolve | Le nitrate est l'oxydant de la réaction ; sa nature (nitrate simple, nitrate d'ammonium cérique) et son nombre d'eaux d'hydratation fixent la valence oxydante apportée, la température d'amorçage et l'eau à évaporer. Kang et al. obtiennent des CeO2 différents avec le nitrate de cérium et le nitrate d'ammonium cérique. Un sel noté sans hydratation fausse le calcul du rapport combustible/oxydant. | R4, R1 |
| **Combustible (urée, glycine, acide citrique, hydrazine, combustibles mélangés)**<br/>`fuel_identity` |  | dissolve | Le combustible joue trois rôles : réducteur, complexant des cations (glycine et acide citrique gardent les cations en solution et évitent leur ségrégation) et source de gaz. Il fixe la température d'inflammation, la température adiabatique et le volume de gaz : à φ égal, la glycine brûle plus chaud que l'acide citrique et donne des surfaces spécifiques plus faibles. Chick et al. obtiennent avec la glycine des poudres plus homogènes et moins carbonées qu'avec le citrate amorphe. | R1, R2, R5 |
| **Rapport combustible / oxydant φ (et méthode de calcul : valences de Jain)**<br/>`fuel_to_oxidizer_ratio` | mol/mol | mix | φ = 1 correspond à la stœchiométrie où l'oxygène de l'air n'est pas nécessaire ; φ < 1 (pauvre) ou φ > 1 (riche) change la température de combustion, le volume de gaz et l'atmosphère locale. Varma et al. montrent pour le système nitrate de fer-glycine que la température adiabatique varie de 600 à 1200 K avec φ et que les phases d'équilibre changent ; en milieu riche, on peut obtenir des métaux (Ni au lieu de NiO). Il faut la valeur, la convention (valences totales oxydantes et réductrices) et les quantités qui la fondent, car les articles utilisent des définitions différentes. | R1, R4, R3 |
| **Quantité d'eau de la solution (concentration en cations)**<br/>`molar_concentration` | mol/L | dissolve | L'eau absorbe une partie de la chaleur de réaction : Varma et al. montrent que sa quantité influence à la fois la température de combustion et la phase (Fe3O4 ou Fe2O3 dans le même système). Une solution plus diluée met aussi plus de temps à former le gel. Le volume d'eau est souvent omis (« dissolved in a minimum amount of water »). | R1 |
| **Mode d'amorçage (four préchauffé, plaque chauffante, micro-ondes, inflammation locale)**<br/>`heating_mode` |  | combust | L'amorçage dans un four préchauffé (combustion en volume, tout le gel à la fois) et sur plaque chauffante (front autopropagé depuis le fond) ne donnent pas les mêmes températures maximales ni les mêmes durées ; le micro-ondes chauffe dans la masse. Varma et al. décrivent ces modes ; des études comparatives rapportent des surfaces spécifiques nettement plus faibles en micro-ondes. Le mode doit être explicite. | R1, R3 |
| **Température du four ou de la plaque à l'amorçage**<br/>`temperature` | °C | combust | Typiquement 300 à 600 °C : une température plus haute accélère la déshydratation et l'inflammation, et le produit reste plus longtemps chaud après la combustion, ce qui fait croître les cristallites et réduit la surface. Il faut la consigne et, si possible, le moment d'introduction (four déjà chaud ou montée depuis l'ambiante). | R1, R6 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Oxydant supplémentaire (nitrate d'ammonium) : rapport au nitrate métallique**<br/>`molar_ratio_ammonium_nitrate_metal` | mol/mol | mix | Le nitrate d'ammonium sert d'agent générateur de gaz et d'oxydant d'appoint : il augmente le volume de gaz et peut abaisser la taille des cristallites, ou au contraire élever la température. Kang et al. obtiennent un CeO2 de 7,9 nm avec un rapport nitrate d'ammonium/nitrate métallique de 4 ; Mimani et Patil l'ajoutent pour faire brûler la glycine avec l'aluminium. Sa quantité doit être donnée. | R4, R6 |
| **pH de la solution (ajusté à l'ammoniaque pour les citrates)**<br/>`ph` |  | adjust_ph | Le pH conditionne la complexation des cations par le combustible (acide citrique déprotoné) et donc l'homogénéité du gel ; l'ammoniaque ajoutée change aussi le bilan redox. Carlos et al. soulignent que le choix d'un combustible acide ou basique sert à régler le pH et l'interaction avec les cations. | R5, R1 |
| **Formation du gel : température et durée d'évaporation avant combustion**<br/>`temperature` | °C | evaporate | Une évaporation lente à 80–100 °C forme un gel visqueux homogène ; une évaporation rapide peut laisser cristalliser des sels séparés ou déclencher une combustion partielle. La teneur en eau résiduelle au moment de l'inflammation module la température atteinte. Ces conditions sont souvent résumées par « heated until a gel formed ». | R1, R2 |
| **Régime observé (flamme ou couvant, explosif, durée de la combustion)**<br/>`combustion_mode` |  | combust | Le régime observé renseigne sur la température atteinte : Mimani et Patil décrivent une combustion couvante sans flamme avec la glycine et le nitrate d'ammonium, Chick et al. une combustion rapide avec flamme à 1100–1450 °C. Rapporter le régime et la durée permet au lecteur de vérifier qu'il a reproduit la réaction et non une simple décomposition. | R6, R2 |
| **Température maximale mesurée pendant la combustion (thermocouple, pyromètre)**<br/>`combustion_temperature` | °C | combust | La température réelle de la réaction, mesurée et non calculée, explique la cristallinité, la taille des cristallites et le carbone résiduel ; Mukasyan et al. et Varma et al. la mesurent par thermocouple dans le gel. Elle est rarement rapportée, alors que la température adiabatique calculée surestime souvent la réalité à cause des pertes. | R3, R1 |
| **Taille du lot (masse de précurseurs, volume de solution)**<br/>`mass` | g | combust | Les pertes de chaleur relatives diminuent quand le lot grossit : la température atteinte et donc la taille des cristallites changent avec l'échelle. Chick et al. brûlent environ 40 mL de solution à la fois et mettent en garde contre les quantités plus grandes ou confinées. La taille du lot est aussi une donnée de sécurité. | R2, R1 |
| **Récipient (matériau, volume, forme, couvert ou non)**<br/>`reactor_type` |  | combust | Le récipient (bécher en acier inoxydable, creuset en porcelaine ou en alumine, plat en Pyrex) fixe les pertes thermiques, la projection de la mousse et une éventuelle contamination ; un récipient trop petit déborde et perd du produit. Les dégagements de NOx et les projections imposent une hotte : c'est aussi une donnée de sécurité. | R2, R6 |
| **Atmosphère de combustion (air, inerte)**<br/>`atmosphere` |  | combust | En combustion pauvre ou stœchiométrique sous air, l'oxygène extérieur participe ; sous inerte ou en milieu riche, on peut stabiliser des métaux ou des oxydes réduits. Varma et al. discutent l'effet de l'oxygène de l'air sur l'équilibre ; l'atmosphère est implicite (air) dans presque tous les articles. | R1 |
| **Carbone résiduel du produit brut (analyse CHN, ATG)**<br/>`residual_carbon` | % massique | collect | Une combustion riche en combustible laisse du carbone qui colore la poudre, fausse la composition et peut réduire le produit à la calcination suivante ; Chick et al. comparent le carbone résiduel des voies glycine-nitrate et citrate. Sa mesure permet de décider si une calcination est nécessaire. | R2, R1 |
| **Broyage de la mousse après combustion (moyen, durée)**<br/>`duration` | min | grind | La mousse friable est presque toujours broyée au mortier ; ce broyage change la taille des agglomérats mesurée et la surface accessible, sans toucher aux cristallites. Il est rarement décrit au-delà de « ground ». | R6 |

## Résultats à relever sur le produit

- Masse de produit récupérée et rendement `yield` (g)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Revue de référence de la méthode : thermodynamique et cinétique des solutions réactives, rôle de φ et de la quantité d'eau sur la température et les phases (Fe2O3 ou Fe3O4), modes de chauffage (plaque, four préchauffé), mécanismes. Sert de fond pour la grille ; aucun handbook en accès libre n'a été trouvé.
- **R2** : Article fondateur du procédé glycine-nitrate : auto-inflammation vers 180 °C, flamme à 1100–1450 °C, comparaison avec le citrate amorphe (homogénéité, carbone résiduel, taille). Accès gratuit indiqué par l'éditeur (« complimentary access »).
- **R3** : Modes de combustion (volume, autopropagé) et mesure des profils de température dans les solutions réactives. DOI relevé dans la bibliographie d'un article en accès libre (PMC10446917).
- **R4** : Étude systématique de l'oxydant (nitrate de cérium, nitrate d'ammonium cérique), du combustible (glycine, hydrazine), de φ (0,5–3) et du nitrate d'ammonium sur la température, les gaz, la taille des cristallites et la surface.
- **R5** : Revue des paramètres critiques (type de combustible, rapport φ selon Jain et al. 1981, pH, combustion des films minces) ; utile pour la convention de calcul de φ.
- **R6** : Protocoles nitrate-nitrate d'ammonium-glycine dans un four préchauffé à 400 °C, combustion couvante, rôle de l'oxydant supplémentaire pour l'alumine, comparaison glycine-urée sur la surface.

</details>
