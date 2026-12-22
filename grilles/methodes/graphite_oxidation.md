<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/graphite_oxidation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/graphite_oxidation.md">Español</a></p>

# Oxydation du graphite en oxyde de graphène (Hummers et variantes), et réduction éventuelle

`graphite_oxidation` · [Retour aux grilles de méthode](README.md)

> Un oxydant fort en milieu acide transforme le graphite en oxyde de graphène (Hummers et variantes).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 19 essentiels, 7 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | W. S. Hummers Jr., R. E. Offeman, Preparation of graphitic oxide, Journal of the American Chemical Society 80(6), 1339, 1958. | article fondateur | [DOI](https://doi.org/10.1021/ja01539a017) | pas encore |
| R2 | D. C. Marcano et al., Improved synthesis of graphene oxide, ACS Nano 4(8), 4806–4814, 2010. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nn1006368) | pas encore |
| R3 | D. R. Dreyer, S. Park, C. W. Bielawski, R. S. Ruoff, The chemistry of graphene oxide, Chemical Society Reviews 39(1), 228–240, 2010. | revue | [DOI](https://doi.org/10.1039/B917103G) | pas encore |
| R4 | A. M. Dimiev, J. M. Tour, Mechanism of graphene oxide formation, ACS Nano 8, 3060–3068, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nn500606a) | pas encore |
| R5 | S. Pei, H.-M. Cheng, The reduction of graphene oxide, Carbon 50, 3210–3228, 2012. | revue | [DOI](https://doi.org/10.1016/j.carbon.2011.11.010) | pas encore |
| R6 | S. Stankovich, D. A. Dikin, R. D. Piner, K. A. Kohlhaas, A. Kleinhammes, Y. Jia, Y. Wu, S. T. Nguyen, R. S. Ruoff, Synthesis of graphene-based nanosheets via chemical reduction of exfoliated graphite oxide, Carbon 45, 1558–1565, 2007. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.carbon.2007.02.034) | pas encore |

## Explication

Oxydation chimique du graphite en milieu acide concentré par un oxydant fort, le plus souvent KMnO4 dans H2SO4 (méthode de Hummers, avec NaNO3, ou variante de Tour avec H3PO4 sans NaNO3), plus rarement KClO3 dans HNO3 (Brodie, Staudenmaier). Le graphite passe par un composé d'intercalation au sulfate, puis par un oxyde de graphite « vierge » dont la formation, contrôlée par la diffusion, est l'étape lente, puis devient de l'oxyde de graphène au contact de l'eau ; on purifie ensuite par lavages et dialyse et on exfolie en feuillets par ultrasons. Le produit porte époxydes, hydroxyles, carbonyles et carboxyles (rapport C/O de l'ordre de 2) ; il est souvent réduit ensuite par voie chimique ou thermique en oxyde de graphène réduit.

**Ce que la grille couvre.** Inclus : toutes les variantes d'oxydation du graphite en milieu acide (Hummers, Hummers modifiée, Tour, Brodie, Staudenmaier), la pré-oxydation éventuelle, la purification, l'exfoliation en oxyde de graphène, et la réduction de cet oxyde quand elle fait partie de la même voie (réducteur chimique en solution ou réduction thermique). Exclus : exfoliation du graphite sans oxydation (exfoliation), graphène par CVD (chemical_vapor_deposition), réduction hydrothermale en autoclave (ajouter hydrothermal comme seconde méthode et sa grille), oxyde de graphène acheté (commercial_material), fonctionnalisation ultérieure de l'oxyde de graphène (post_synthetic_modification).

**Étapes habituelles** : `mix`, puis `add`, puis `stir`, puis `react`, puis `quench`, puis `wash`, puis `centrifuge`, puis `dialyze`, puis `sonicate`, puis `dry`, puis `reduce`.

## Paramètres

### Essentiels (19)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Graphite de départ (naturel en paillettes, synthétique, expansé ; fournisseur, pureté)**<br/>`graphite_source` |  | mix | La cristallinité, les défauts et la morphologie du graphite changent la vitesse d'intercalation de l'oxydant et le degré d'oxydation atteint : des graphites naturels et synthétiques de fournisseurs différents, oxydés de la même façon, donnent des rapports C/O différents. Les articles donnent souvent le fournisseur sans le type ni la référence du produit. | R4, R3 |
| **Taille des paillettes de graphite (maille, µm)**<br/>`graphite_particle_size` | µm | mix | L'oxydation progresse depuis les bords des paillettes vers le centre par diffusion : des paillettes plus grandes s'oxydent plus lentement et de façon moins homogène, et la taille des feuillets d'oxyde de graphène obtenus en dépend en partie (la littérature n'est pas unanime sur la relation). La taille est souvent donnée en mesh, à relever telle quelle. | R4, R2 |
| **Milieu acide (H2SO4 concentré, mélange H2SO4/H3PO4 et proportion, HNO3) et volume par gramme de graphite**<br/>`acid_medium` | mL/g | mix | L'acide sulfurique concentré forme le composé d'intercalation et dissout l'oxydant ; le mélange 9:1 H2SO4/H3PO4 de la variante de Tour donne un oxyde plus hydrophile et plus oxydé, avec moins de défauts en trous. Le volume d'acide par gramme de graphite fixe la viscosité et l'homogénéité du milieu. Les proportions sont en général données, la concentration de l'acide pas toujours. | R1, R2, R4 |
| **Nitrate de sodium (présence et masse par gramme de graphite)**<br/>`sodium_nitrate_ratio` | g/g | add | Le NaNO3 de la méthode d'origine produit de l'acide nitrique in situ qui aide l'intercalation, mais libère des gaz toxiques (NO2, N2O4) et laisse des ions ; les variantes sans nitrate compensent par plus de KMnO4 ou par H3PO4. Sa présence ou son absence distingue deux familles de protocoles et doit être explicite. | R1, R2 |
| **Oxydant (nature) et rapport massique oxydant / graphite**<br/>`oxidant_to_graphite_ratio` | g/g | add | La quantité de KMnO4 (3 équivalents massiques dans la méthode d'origine, 6 dans la variante de Tour) fixe le degré d'oxydation jusqu'à un plateau : au-delà d'environ 4 équivalents, le rapport C/O ne change plus beaucoup. Moins d'oxydant laisse un oxyde partiellement oxydé et du graphite non exfoliable. Le rapport se calcule si les masses sont données. | R1, R2, R4 |
| **Ajout de l'oxydant (par portions, durée totale d'ajout)**<br/>`addition_rate` | g/min | add | KMnO4 dans H2SO4 concentré forme Mn2O7, explosif au contact de matières organiques ou au-dessus d'environ 55 °C : l'oxydant est ajouté lentement, par petites portions, pour contenir l'exotherme. Un ajout trop rapide est dangereux et change aussi le degré d'oxydation local. Le mode (« lentement », « par portions ») est souvent donné, la durée totale moins souvent. | R1, R3 |
| **Température pendant l'ajout de l'oxydant (bain de glace, limite)**<br/>`temperature` | °C | add | La méthode d'origine maintient le mélange sous 20 °C pendant l'ajout pour la sécurité et pour contrôler l'intercalation ; un dépassement accélère l'oxydation de façon non contrôlée. Le bain de glace est souvent mentionné, la température limite plus rarement. | R1 |
| **Température d'oxydation**<br/>`temperature` | °C | react | L'oxydation proprement dite se fait vers 35 °C (Hummers) ou 50 °C (Tour) ; comme l'étape lente est contrôlée par la diffusion de l'oxydant dans les galeries, la température commande le degré d'oxydation atteint en un temps donné et la quantité de défauts. Souvent donnée. | R1, R2, R4 |
| **Durée d'oxydation**<br/>`duration` | h | react | La conversion du composé d'intercalation en oxyde de graphite progresse avec le temps (30 min dans la méthode d'origine, 12 h dans la variante de Tour) ; une durée trop courte laisse un cœur graphitique, une durée plus longue augmente l'oxydation et la fragmentation des feuillets. Presque toujours donnée. | R1, R2, R4 |
| **Dilution à l'eau (volume, vitesse d'ajout, température atteinte, maintien)**<br/>`dilution_procedure` | mL | add | L'ajout d'eau sur l'acide concentré est très exothermique (la méthode d'origine monte vers 98 °C et maintient 15 min) ; c'est l'étape où l'oxyde de graphite « vierge » s'hydrolyse en oxyde de graphène (hydrolyse des sulfates covalents) et où l'ordre entre feuillets se perd. Verser l'eau sur l'acide ou l'acide sur la glace donne des chemins thermiques différents. Volume souvent donné, température rarement. | R1, R4, R2 |
| **Arrêt de l'oxydation par H2O2 (concentration, volume)**<br/>`quenching_agent` | mL | quench | Le peroxyde d'hydrogène réduit le permanganate et le MnO2 résiduels en Mn²⁺ soluble (virage au jaune vif) ; sans cette étape ou avec trop peu de H2O2, des oxydes de manganèse restent dans le produit et faussent analyses et propriétés. Le volume et la concentration (30 %, 3 %) sont souvent donnés. | R1, R2 |
| **Lavages (HCl dilué, eau, éthanol ; nombre)**<br/>`wash_solvent` |  | wash | Un lavage à HCl dilué (5–10 %) retire les ions métalliques, notamment le manganèse, que l'eau seule élimine mal parce que l'oxyde de graphène gonfle et se gélifie ; les lavages à l'eau retirent ensuite l'acide. Le manganèse et le soufre résiduels changent les propriétés électrochimiques et catalytiques rapportées. | R2, R3 |
| **Critère de fin de purification (pH du surnageant, conductivité, absence de sulfate), durée de dialyse**<br/>`wash_endpoint` |  | dialyze | La purification jusqu'à un pH proche de la neutralité ou par dialyse de plusieurs jours retire l'acide et les sels ; un oxyde mal lavé reste acide, s'agrège et contient des sulfates qui se décomposent au chauffage. Le critère (pH du surnageant, test au chlorure de baryum) est plus transposable qu'un nombre de lavages. | R3, R2 |
| **Exfoliation : puissance (et type) de sonication**<br/>`power` | W | sonicate | La sonication sépare les feuillets de l'oxyde de graphite mais les fragmente : la taille latérale des feuillets diminue avec l'énergie délivrée. Bain ou sonde, puissance et volume changent l'énergie reçue d'un ordre de grandeur ; la puissance manque dans la plupart des étapes de sonication. | R3, R6 |
| **Exfoliation : durée de sonication**<br/>`duration` | min | sonicate | Avec la puissance, la durée fixe le degré d'exfoliation et la taille des feuillets ; une exfoliation incomplète laisse des particules multicouches, une sonication prolongée réduit les feuillets à des fragments submicroniques. Presque toujours donnée. | R6, R3 |
| **Réduction : réducteur (hydrazine, NaBH4, acide ascorbique, HI) ou réduction thermique**<br/>`reducing_agent` |  | reduce | Le réducteur détermine quels groupes oxygénés sont retirés, le rapport C/O final, l'incorporation d'hétéroatomes (azote avec l'hydrazine) et la conductivité ; la réduction thermique sous gaz inerte agit autrement (dégagement de CO et CO2, exfoliation). Sans objet si la voie s'arrête à l'oxyde de graphène. | R5, R6 |
| **Réduction : rapport réducteur / oxyde de graphène**<br/>`mass_ratio_reducer_go` | g/g | reduce | La quantité de réducteur par masse d'oxyde fixe le degré de réduction atteint en un temps donné ; un défaut laisse un oxyde partiellement réduit, un excès peut introduire des impuretés. Ce rapport se calcule si la concentration de la dispersion et la quantité de réducteur sont données. | R6, R5 |
| **Réduction : température**<br/>`temperature` | °C | reduce | La réduction par l'hydrazine se fait vers 80–100 °C, la réduction thermique de 200 à plus de 1000 °C : la température fixe le rapport C/O final et la restauration du réseau sp². Pour la réduction thermique, l'atmosphère et la rampe sont aussi à noter. | R5, R6 |
| **Réduction : durée**<br/>`duration` | h | reduce | À réducteur et température donnés, la durée fixe le degré de réduction atteint : la réduction par l'hydrazine à 100 °C demande de l'ordre de la journée pour atteindre un rapport C/O élevé, et un arrêt plus précoce laisse un matériau intermédiaire, moins conducteur. Souvent donnée, parfois seulement par un critère visuel (précipité noir). | R6, R5 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pré-oxydation ou prétraitement du graphite (K2S2O8/P2O5, expansion thermique)**<br/>`graphite_pretreatment` |  | mix | Une pré-oxydation ou une expansion préalable ouvre les galeries et facilite l'intercalation, ce qui donne un oxyde plus complètement oxydé avec moins de graphite résiduel. Quand elle est faite, ses réactifs, température et durée sont à relever comme une étape propre. | R3, R4 |
| **Agitation de la pâte réactionnelle**<br/>`stirring_speed` | rpm | react | Le mélange devient une pâte épaisse où l'oxydant diffuse mal ; une agitation mécanique ou magnétique efficace homogénéise l'oxydation et évite les points chauds. La vitesse est rarement donnée ; l'agitateur (mécanique, magnétique) au moins l'est parfois. | R2 |
| **Seuil de coupure de la membrane de dialyse**<br/>`dimension`<br/>*seulement si : purification par dialyse* | kDa | dialyze | Le seuil de la membrane décide des petits fragments oxydés (débris d'oxydation) retirés avec les sels ; ces débris adsorbés modifient les propriétés optiques et la réduction ultérieure. Souvent donné quand la dialyse est employée. | R3 |
| **Centrifugation d'élimination des particules non exfoliées (vitesse, durée)**<br/>`centrifuge_speed` | rpm | centrifuge | Une centrifugation douce après exfoliation retire l'oxyde de graphite non exfolié et le graphite résiduel ; elle sélectionne donc la population de feuillets gardée. À distinguer des centrifugations de lavage, plus fortes. | R3 |
| **Concentration de la dispersion d'oxyde de graphène**<br/>`mass_concentration` | mg/mL | sonicate | La concentration de la dispersion conditionne l'exfoliation, la stabilité colloïdale et la réduction qui suit (agrégation plus rapide en dispersion concentrée) ; elle est mesurée par pesée d'un extrait sec. Elle permet aussi de convertir des volumes de dispersion en masses d'oxyde. | R6 |
| **Séchage de l'oxyde de graphène (lyophilisation, vide, étuve) et température**<br/>`drying_mode` |  | dry | L'oxyde de graphène est thermiquement instable (perte des groupes oxygénés dès 150–200 °C) et se réempile au séchage : la lyophilisation donne une poudre redispersable, un séchage à l'étuve un film compact moins dispersable, et un chauffage trop fort le réduit partiellement. Mode et température sont à relever ensemble. | R3, R5 |
| **Réduction : pH de la dispersion (ajout d'ammoniaque)**<br/>`ph` |  | reduce | En réduction chimique, les feuillets perdent leurs groupes chargés et s'agrègent ; un pH basique (ammoniaque) maintient la répulsion électrostatique et donne une dispersion stable d'oxyde réduit. Le pH change aussi la cinétique de certains réducteurs. | R5 |

## Résultats à relever sur le produit

- Rendement (masse d'oxyde de graphène par masse de graphite) `yield` (%)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Méthode d'origine : graphite, NaNO3 et KMnO4 dans H2SO4 concentré, ajout sous refroidissement, oxydation vers 35 °C, dilution, arrêt par H2O2. Base des paramètres d'oxydation.
- **R2** : Variante sans NaNO3, avec 6 équivalents de KMnO4 et un mélange H2SO4/H3PO4 9:1 : plus de matériau hydrophile oxydé, pas de gaz toxiques. Seul le premier auteur a été vu dans les pages consultées (article du groupe de J. M. Tour).
- **R3** : Revue critique de référence : méthodes de Brodie, Staudenmaier, Hummers, sécurité de Mn2O7, structure, purification et réduction de l'oxyde de graphène. Fond de la grille ; aucun handbook en accès libre trouvé.
- **R4** : Trois étapes : composé d'intercalation, oxyde de graphite vierge (étape lente contrôlée par la diffusion), hydrolyse au contact de l'eau ; justifie la taille des paillettes, la durée, la température et l'étape de dilution.
- **R5** : Revue des techniques et mécanismes de réduction de l'oxyde de graphène (chimique, thermique, autres) ; source pour les paramètres de réduction.
- **R6** : Exfoliation de l'oxyde de graphite par ultrasons et réduction par l'hydrazine hydratée ; source pour l'exfoliation et le rapport réducteur/oxyde. Copie de l'auteur en ligne.

</details>
