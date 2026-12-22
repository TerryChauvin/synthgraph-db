<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/atomic_layer_deposition.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/atomic_layer_deposition.md">Español</a></p>

# Dépôt de couches atomiques (ALD, thermique ou assisté par plasma)

`atomic_layer_deposition` · [Retour aux grilles de méthode](README.md)

> Deux gaz réagissent tour à tour avec la surface : le film pousse couche par couche.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 8 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | George S. M., Atomic layer deposition: an overview, Chemical Reviews 110(1), 111-131, 2010. | revue | [DOI](https://doi.org/10.1021/cr900056b) | pas encore |
| R2 | Puurunen R. L., Surface chemistry of atomic layer deposition: a case study for the trimethylaluminum/water process, Journal of Applied Physics 97(12), 121301, 2005. | revue | [DOI](https://doi.org/10.1063/1.1940727) | pas encore |
| R3 | Sønsteby H. H., Yanguas-Gil A., Elam J. W., Consistency and reproducibility in atomic layer deposition, Journal of Vacuum Science & Technology A 38(2), 020804, 2020. | revue | [DOI](https://doi.org/10.1116/1.5140603) | pas encore |
| R4 | Li J., Chai G., Wang X., Atomic layer deposition of thin films: from a chemistry perspective, International Journal of Extreme Manufacturing 5, 032003, 2023. | revue | [DOI](https://doi.org/10.1088/2631-7990/acd88e) | pas encore |

## Explication

Le substrat est exposé alternativement à deux réactifs gazeux (ou plus), séparés par des purges de gaz inerte ; chaque demi-réaction de surface s'arrête d'elle-même quand les sites réactifs sont saturés, si bien qu'un cycle dépose une quantité fixe de matière (croissance par cycle, souvent 0,5 à 2 Å). L'épaisseur se règle par le nombre de cycles, avec une conformité exceptionnelle sur des surfaces tridimensionnelles et des poudres. Le procédé type est Al2O3 à partir de triméthylaluminium et d'eau, entre environ 100 et 300 °C ; l'ALD assistée par plasma remplace un coréactif par des espèces de plasma (O2, N2, H2).

**Ce que la grille couvre.** Inclus : ALD thermique, ALD assistée par plasma (PEALD), ALD spatiale, ALD sur poudres ou en lit fluidisé, superscycles pour films dopés ou mixtes, dépôt de couches moléculaires (MLD) quand il suit le même principe d'impulsions autolimitées, et le recuit post-dépôt qui fait partie de la recette. Exclus : la CVD, où les réactifs sont présents en même temps dans le réacteur (chemical_vapor_deposition) ; une ALD dont les purges sont trop courtes ou la température hors fenêtre produit en partie une croissance de type CVD, ce que la grille doit permettre de repérer ; l'imprégnation en solution de précurseurs sur un support (impregnation) ; la PVD (physical_vapor_deposition). Le greffage en solution couche par couche (SILAR, couche par couche de polyélectrolytes) relève de self_assembly ou de solution_film_deposition.

**Étapes habituelles** : `wash`, puis `etch`, puis `ald_cycles`, puis `anneal`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseur métallique ou du premier élément : nature, pureté, fournisseur**<br/>`precursor_identity` |  | ald_cycles | Le précurseur (triméthylaluminium, TDMAT, TTIP, diéthylzinc, amidinates, cyclopentadiényles) fixe la fenêtre de température, l'encombrement stérique des ligands et donc la croissance par cycle, ainsi que les impuretés résiduelles (C, N, Cl). Deux précurseurs du même métal donnent des films de densité et de cristallinité différentes. La nature est presque toujours donnée, la pureté et le fournisseur plus rarement. | R1, R4, R2 |
| **Coréactif : nature (H2O, O3, plasma O2, NH3, H2S) et pureté**<br/>`co_reactant` |  | ald_cycles | Le coréactif détermine la chimie de la seconde demi-réaction, la teneur en hydrogène et en carbone du film, la croissance par cycle et la cristallinité : l'ozone et le plasma O2 oxydent plus complètement que l'eau, au prix d'une possible oxydation du substrat. Un changement de coréactif équivaut à un autre procédé. | R1, R4 |
| **Température de la source de précurseur (bulleur, réservoir) et de la ligne**<br/>`precursor_source_temperature` | °C | ald_cycles | Les précurseurs peu volatils (TTIP, amidinates, β-dicétonates) sont chauffés pour fournir une dose suffisante en un temps d'impulsion raisonnable ; la dose délivrée suit la pression de vapeur, donc la température du réservoir. Une ligne plus froide que le réservoir fait condenser le précurseur. Sans cette température, un temps d'impulsion ne correspond à aucune dose. | R3, R4 |
| **Température du substrat ou du réacteur pendant les cycles**<br/>`temperature` | °C | ald_cycles | Les réactions ne sont autolimitées que dans une plage de température, la fenêtre ALD : en dessous, condensation du précurseur ou réaction incomplète ; au-dessus, décomposition thermique (composante CVD) ou désorption. Dans la fenêtre même, la croissance par cycle peut varier avec la densité d'hydroxyles de surface. La température fixe aussi la cristallinité (TiO2 amorphe ou anatase). | R2, R4, R1 |
| **Durée d'impulsion de chaque réactif**<br/>`pulse_time` | s | ald_cycles | L'impulsion doit apporter une dose suffisante pour saturer toute la surface ; la preuve est la courbe de saturation, croissance par cycle en fonction du temps d'impulsion. Les durées usuelles vont de quelques dizaines de millisecondes sur plaquette à plusieurs secondes ou minutes sur poudre ou structures à fort rapport d'aspect. Une impulsion sous-saturante rend la croissance dépendante du réacteur. | R3, R4 |
| **Durée de purge après chaque impulsion**<br/>`purge_time` | s | ald_cycles | Une purge insuffisante laisse le réactif précédent dans la phase gazeuse ou adsorbé physiquement ; les deux réactifs se rencontrent alors et une composante CVD s'ajoute, avec des gradients d'épaisseur le long du réacteur. La croissance par cycle doit être indépendante de la durée de purge. Une croissance linéaire avec le nombre de cycles ne prouve pas à elle seule que la purge est suffisante. | R3 |
| **Nombre de cycles**<br/>`repetitions` | cycles | ald_cycles | Le nombre de cycles est la consigne d'épaisseur ; mais la croissance n'est linéaire qu'après une période de nucléation qui dépend du substrat (retard de croissance sur surfaces peu réactives, croissance en îlots au début). Pour les dépôts de nanoparticules ou de quelques cycles sur catalyseur, c'est le nombre de cycles et non l'épaisseur qui décrit l'échantillon. | R2, R3 |
| **Rapport des sous-cycles dans un supercycle (films dopés, mixtes ou nanolaminés)**<br/>`supercycle_ratio` | sans unité | ald_cycles | Pour un oxyde dopé (ZnO:Al) ou ternaire, la composition est réglée par le rapport des sous-cycles (par exemple 1 cycle Al pour 20 cycles Zn) et par leur ordre ; la composition obtenue ne suit pas linéairement ce rapport, car la croissance d'un sous-cycle dépend de la surface laissée par l'autre. Sans ce rapport, la composition n'est pas reproductible. | R3 |
| **Substrat : nature, terminaison de surface, géométrie (plaquette, poudre, membrane)**<br/>`substrate` |  | ald_cycles | La croissance initiale dépend de la densité et de la nature des sites réactifs (OH, Si-H) : le nom chimique du substrat ne suffit presque jamais, sa terminaison et son orientation modulent la nucléation. Pour une poudre, la surface spécifique fixe la dose nécessaire. | R3, R2 |
| **Prétraitement du substrat (attaque HF, plasma, recuit, exposition préalable)**<br/>`substrate_cleaning` |  | etch | Le prétraitement (attaque humide, plasma, recuit, exposition préalable à un gaz) fixe la terminaison de surface et donc la nucléation : un silicium désoxydé à HF (Si-H) retarde la croissance d'Al2O3 par rapport à un oxyde hydroxylé. Le conditionnement du réacteur par les dépôts précédents agit aussi. Ce point est rarement décrit. | R3 |
| **Puissance et durée de l'étape plasma (PEALD)**<br/>`power` | W, s | ald_cycles | En PEALD, la puissance et la durée de l'exposition au plasma fixent la quantité d'espèces réactives (radicaux O, N, H) et le bombardement ionique : elles permettent de déposer à basse température, mais peuvent endommager ou oxyder le substrat. La source (couplage inductif, plasma déporté) doit être précisée. | R4, R1 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Temps d'exposition en mode statique (vanne de pompage fermée)**<br/>`exposure_time` | s | ald_cycles | Pour les poudres, les membranes et les structures à fort rapport d'aspect, on ferme le pompage pendant l'impulsion pour laisser diffuser le précurseur au fond des pores ; le temps d'exposition fixe la profondeur de pénétration et l'uniformité dans le volume. Il remplace alors la durée d'impulsion comme paramètre de dose. | R3, R1 |
| **Pression du réacteur pendant le procédé**<br/>`pressure` | Pa ou Torr | ald_cycles | La pression (typiquement 0,1 à 10 Torr en réacteur à flux visqueux) fixe la diffusion des précurseurs, la durée nécessaire aux purges et la dose réelle par impulsion. Elle aide à transposer une recette d'un réacteur à un autre. | R3 |
| **Débit du gaz vecteur et de purge**<br/>`gas_flow` | sccm | ald_cycles | Le débit de gaz inerte transporte le précurseur et balaie le réacteur ; il fixe, avec la pression, le temps de séjour et l'efficacité des purges. En réacteur à flux transverse, il conditionne les profils d'épaisseur le long du substrat. | R3 |
| **Type de réacteur (flux transverse, douche, lit fluidisé, spatial, thermique ou plasma)**<br/>`reactor_type` |  | ald_cycles | La géométrie du réacteur règle le transport des précurseurs et la compétition entre ligands, ce qui produit des profils de saturation différents ; une recette optimisée dans un réacteur à flux transverse ne sature pas forcément dans un autre. L'ALD spatiale atteint la saturation par la vitesse de défilement plutôt que par le temps d'impulsion. | R3 |
| **Masse de poudre ou surface traitée (ALD sur poudres)**<br/>`mass` | g ou m2 | ald_cycles | Sur une poudre ou un support poreux, la dose nécessaire à la saturation est proportionnelle à la surface totale, produit de la masse par la surface spécifique ; une même recette sur 0,1 g ou 10 g ne sature pas de la même façon. La masse traitée permet aussi d'estimer la charge en métal déposée. | R1, R3 |
| **Épaisseur obtenue et méthode de mesure**<br/>`thickness` | nm | ald_cycles | L'épaisseur mesurée (ellipsométrie, réflectivité X, MET en coupe) confirme la croissance par cycle et la conformité ; pour les films très minces, la méthode et le modèle optique changent la valeur de plusieurs ångströms. Elle doit être donnée avec la méthode. | R3 |
| **Température du recuit post-dépôt**<br/>`temperature` | °C | anneal | Beaucoup d'oxydes déposés par ALD à basse température sont amorphes et ne cristallisent qu'au recuit, avec une phase qui dépend de l'épaisseur et du substrat ; le recuit réduit aussi les impuretés de ligand. Donner la température, la durée et l'atmosphère. | R4 |
| **Atmosphère du recuit post-dépôt**<br/>`atmosphere` |  | anneal | Un recuit sous air ou O2 complète l'oxydation et élimine le carbone résiduel, un recuit sous forming gas réduit les métaux ou passive les interfaces ; l'atmosphère change la stœchiométrie et les défauts du film final. | R4 |

## Résultats à relever sur le produit

- Croissance par cycle mesurée `growth_per_cycle` (Å/cycle)

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Revue de fond de l'ALD (plus de 5 000 citations) : principe des réactions séquentielles autolimitées, procédé TMA/H2O, ALD assistée par plasma, ALD sur poudres et polymères, procédés métalliques et nitrures.
- **R2** : Revue de la chimie de surface de l'ALD : conditions des réactions autolimitées, mécanismes de chimisorption, causes de la saturation et d'une croissance inférieure à une monocouche par cycle, effet de la température et du nombre de cycles sur la croissance par cycle, mode de croissance.
- **R3** : Revue consacrée à la reproductibilité de l'ALD : dispersion des croissances par cycle publiées pour TMA/H2O (environ 1 à 3 Å), effet des purges insuffisantes (composante CVD), courbes de saturation, rôle du substrat, du prétraitement et du conditionnement du réacteur, supercycles ; recommandations de description des procédés.
- **R4** : Revue récente en libre accès centrée sur la chimie des précurseurs et des coréactifs, la saturation de la chimisorption, la fenêtre ALD et la dépendance en température de la croissance par cycle.

</details>
