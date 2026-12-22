<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/coprecipitation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/coprecipitation.md">Español</a></p>

# Coprécipitation (plusieurs cations)

`coprecipitation` · [Retour aux grilles de méthode](README.md)

> Plusieurs métaux dissous ensemble précipitent en même temps, pour un mélange homogène (ferrites, hydroxydes lamellaires).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 16 essentiels, 6 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | F. Cavani, F. Trifirò, A. Vaccari, Hydrotalcite-type anionic clays: preparation, properties and applications, Catalysis Today 11(2), 173–301, 1991. | revue | [DOI](https://doi.org/10.1016/0920-5861(91)80068-k) | pas encore |
| R2 | F. L. Theiss, G. A. Ayoko, R. L. Frost, Synthesis of layered double hydroxides containing Mg2+, Zn2+, Ca2+ and Al3+ layer cations by co-precipitation methods — A review, Applied Surface Science 383, 200–213, 2016. | revue | [DOI](https://doi.org/10.1016/j.apsusc.2016.04.150) | pas encore |
| R3 | M. V. Bukhtiyarova, A review on effect of synthesis conditions on the formation of layered double hydroxides, Journal of Solid State Chemistry, 2019 (en ligne 2018). | revue | [DOI](https://doi.org/10.1016/j.jssc.2018.10.018) | pas encore |
| R4 | R. Massart, Preparation of aqueous magnetic liquids in alkaline and acidic media, IEEE Transactions on Magnetics MAG-17(2), 1247–1248, 1981. | article fondateur | sans lien | pas encore |
| R5 | S. Laurent, D. Forge, M. Port, A. Roch, C. Robic, L. Vander Elst, R. N. Muller, Magnetic iron oxide nanoparticles: synthesis, stabilization, vectorization, physicochemical characterizations, and biological applications, Chemical Reviews 108(6), 2064–2110, 2008. | revue | [DOI](https://doi.org/10.1021/cr068445e) | pas encore |
| R6 | H.-C. Roth, S. P. Schwaminger, M. Schindler, F. E. Wagner, S. Berensmeier, Influencing factors in the CO-precipitation process of superparamagnetic iron oxide nano particles: a model based study, Journal of Magnetism and Magnetic Materials 377, 81–89, 2015. | article sur l'effet d'un paramètre | sans lien | pas encore |
| R7 | S. P. Schwaminger, C. Syhr, S. Berensmeier, Controlled synthesis of magnetic iron oxide nanoparticles: magnetite or maghemite?, Crystals 10(3), 214, 2020. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3390/cryst10030214) | pas encore |

## Explication

Précipitation simultanée de plusieurs cations, dissous ensemble, par une base, un carbonate ou un oxalate, pour obtenir une phase mixte homogène à l'échelle atomique : hydroxydes doubles lamellaires (HDL, hydrotalcites), ferrites spinelles (Fe3O4, MFe2O4), précurseurs d'oxydes mixtes ou de catalyseurs. L'homogénéité de composition exige que tous les cations précipitent dans le même domaine de pH, d'où le rôle central du mode d'ajout (pH constant ou croissant), du rapport des cations et de l'atmosphère. Domaine usuel : ambiante à 90 °C, pression atmosphérique, suivi ou non d'un vieillissement et d'une calcination.

**Ce que la grille couvre.** Inclus : coprécipitation à pH constant (ajout simultané, faible sursaturation) ou à pH croissant (forte sursaturation) ; méthode de Massart pour la magnétite et les ferrofluides ; coprécipitation d'oxalates ou de carbonates précurseurs d'oxydes mixtes ; précipitation homogène (urée) de HDL. Exclus : un seul cation dans la phase (precipitation), vieillissement ou cristallisation en autoclave au-dessus de 100 °C (ajouter hydrothermal comme seconde méthode), dépôt sur un support préformé (impregnation, ou deposition-precipitation à signaler), calcination ultérieure (action calcine, méthode thermal_treatment), synthèse en microémulsion (reverse_microemulsion).

**Étapes habituelles** : `dissolve`, puis `degas`, puis `add`, puis `adjust_ph`, puis `stir`, puis `age`, puis `centrifuge`, puis `filter`, puis `wash`, puis `dry`.

## Paramètres

### Essentiels (16)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Sels métalliques (nature, contre-ion, hydratation de chacun)**<br/>`precursor_identity` |  | dissolve | Chaque sel apporte un contre-ion qui peut s'intercaler (nitrate, chlorure dans un HDL) ou rester adsorbé, et un degré d'hydratation qui fixe la quantité réelle de cation pesée ; pour les ferrites, l'état d'oxydation du sel de fer (FeCl2·4H2O, FeSO4·7H2O, FeCl3·6H2O) conditionne directement la stœchiométrie Fe²⁺/Fe³⁺. Un sel de Fe²⁺ partiellement oxydé au stockage fausse ce rapport. Les articles omettent souvent l'hydratation ou mélangent les fournisseurs dans une même phrase. | R1, R5 |
| **Rapport molaire des cations en solution (par exemple Mg/Al, Fe³⁺/Fe²⁺, Ni/Fe)**<br/>`molar_ratio_cations` | mol/mol | dissolve | Le rapport des cations fixe la composition visée et la densité de charge des feuillets d'un HDL (M²⁺/M³⁺ entre 2 et 4 pour une phase pure ; en dehors apparaissent des hydroxydes séparés) ; pour la magnétite, un rapport Fe³⁺/Fe²⁺ de 2 est la stœchiométrie, et s'en écarter change la taille, l'aimantation et la part de maghémite. Le rapport dans le solide peut différer de celui de la solution si un cation précipite mal : il faut le distinguer du rapport mesuré (résultat, par ICP ou EDS). | R1, R2, R6 |
| **Concentration totale en cations**<br/>`molar_concentration` | mol/L | dissolve | La concentration totale en sels fixe la sursaturation et, pour les oxydes de fer, la taille et l'aimantation : un plan d'expériences a montré que des concentrations plus élevées en sels de fer donnent des particules plus grosses et une aimantation à saturation plus forte. Pour les HDL, elle commande la vitesse de nucléation et la taille des plaquettes. Elle est souvent donnée par sel et non en total. | R6, R3 |
| **Agent précipitant (NaOH, NH3, Na2CO3, mélange NaOH/Na2CO3, urée, oxalate)**<br/>`precipitant_agent` |  | add | La base décide de l'anion disponible et du pH atteignable : un mélange NaOH/Na2CO3 donne un HDL carbonaté, l'ammoniaque complexe Ni, Co, Cu ou Zn et peut laisser une partie de ces cations en solution, ce qui déplace la composition du solide ; l'urée libère la base lentement et donne des HDL mieux cristallisés. Pour les ferrites, NaOH et NH4OH ne donnent pas la même taille ni la même surface. | R1, R2, R5 |
| **Concentration de la solution de précipitant**<br/>`molar_concentration` | mol/L | add | Elle règle la sursaturation au point d'ajout et, à pH constant, le volume de base consommé ; une base très concentrée crée des zones locales de pH élevé où un cation précipite avant l'autre, d'où des phases ségrégées. Pour la magnétite, la concentration de base contribue à l'excès d'hydroxyde qui oriente vers la magnétite plutôt que la maghémite. | R2, R7 |
| **Rapport molaire base / cations (par exemple OH⁻/Fe)**<br/>`molar_ratio_base_metal` | mol/mol | add | La quantité de base par rapport aux cations fixe le pH final quand celui-ci n'est pas régulé, et donc la complétude de la précipitation ; pour les oxydes de fer, un rapport hydroxyde/fer hyperstœchiométrique (noté 1,4:1 dans l'étude citée) donne des particules plus grosses, et des conditions très alcalines favorisent la magnétite même sans atmosphère inerte. C'est la grandeur à comparer d'un article à l'autre. | R6, R7 |
| **Anion interlamellaire visé et sa source (HDL)**<br/>`interlayer_anion` |  | add | Pour un HDL, l'anion compensateur (CO3²⁻, NO3⁻, Cl⁻, anion organique) est une partie de la formule : il fixe l'espacement basal, la capacité d'échange et la décomposition thermique. Il vient soit du précipitant (carbonate), soit des sels métalliques, soit d'un sel ajouté en excès ; sans le dire, on ne sait pas quel HDL a été préparé. Sans objet pour les ferrites et les oxydes mixtes. | R1, R2, R3 |
| **Mode de coprécipitation (pH constant par ajout simultané, pH croissant, ajout inverse)**<br/>`addition_order` |  | add | À pH constant (ajout simultané des cations et de la base à un pied d'eau régulé), la sursaturation reste faible et les cations précipitent ensemble : c'est la voie usuelle des HDL bien cristallisés. À pH croissant (base dans les sels), les cations précipitent successivement selon leur pH d'hydroxyde et la phase peut être hétérogène ; l'ajout inverse (sels dans la base) donne une forte sursaturation et de petites particules. Le texte dit souvent seulement « ajouté goutte à goutte » sans préciser lequel des deux reçoit l'autre. | R2, R3, R1 |
| **Débit d'ajout (sels et base)**<br/>`addition_rate` | mL/min | add | À pH constant, le débit des sels fixe la vitesse de nucléation et la taille des cristallites ; trop rapide, la régulation de pH ne suit plus et des écarts locaux séparent les cations. Pour la magnétite, un ajout rapide de base sépare mieux nucléation et croissance. Le débit chiffré manque souvent ; « goutte à goutte » est noté comme mode d'ajout. | R2, R3 |
| **pH de coprécipitation (consigne régulée ou final)**<br/>`ph` |  | adjust_ph | Le pH doit être au-dessus du pH de précipitation du cation le plus soluble sans redissoudre un hydroxyde amphotère : environ 9–10 pour Mg-Al, 7–8 pour Zn-Al, au-dessus de 10 pour la magnétite. Hors de cette fenêtre, la composition du solide s'écarte de celle de la solution ou des phases annexes apparaissent. Il faut savoir s'il est régulé (pH-stat), final ou initial. | R2, R3, R5 |
| **Température de coprécipitation**<br/>`temperature` | °C | add | Pour les ferrites, la température de réaction (ambiante à 90 °C) agit sur la taille et l'aimantation ; pour les HDL, une précipitation à chaud améliore la cristallinité mais peut favoriser des phases secondaires. Elle figure parmi les facteurs significatifs des modèles d'expériences sur la magnétite. | R6, R3 |
| **Atmosphère (N2, Ar, air) pendant la coprécipitation**<br/>`atmosphere` |  | degas | Pour les ferrites contenant Fe²⁺, l'oxygène oxyde la magnétite en maghémite ou déplace la stœchiométrie : l'atmosphère inerte est classique dans la méthode de Massart, même si des conditions très alcalines limitent l'oxydation. Pour les HDL, l'atmosphère inerte empêche l'entrée du CO2 de l'air et donc la contamination par le carbonate. Les articles écrivent souvent « sous azote » sans dire si les solutions ont été dégazées. | R4, R5, R7, R2 |
| **Durée du vieillissement (mûrissement) dans les eaux mères**<br/>`duration` | h | age | Pour les HDL, la cristallinité augmente avec la durée de vieillissement, et sans vieillissement la distribution des tailles de cristallites est plus large ; les oxydes amorphes formés au début se transforment en HDL par dissolution-reprécipitation. Pour la magnétite, un vieillissement à chaud fait croître les particules. Durée souvent donnée, température moins souvent. | R3, R2 |
| **Température de vieillissement**<br/>`temperature` | °C | age | Le vieillissement des HDL se fait souvent entre 60 et 100 °C en récipient ouvert : la température y commande la vitesse de mûrissement et la taille finale des plaquettes. Au-delà de 100 °C en enceinte fermée, il s'agit d'un traitement hydrothermal à rattacher à la méthode hydrothermal et à sa grille. | R2, R3 |
| **Lavage : solvant, nombre de lavages et critère de fin (pH, conductivité)**<br/>`wash_endpoint` |  | wash | Les ions sodium et l'excès d'anion restent adsorbés sur les feuillets d'un HDL ou à la surface des ferrites ; mal retirés, ils faussent l'analyse élémentaire, la capacité d'échange et la phase obtenue après calcination (spinelles contenant du sodium, frittage). Un critère mesuré (pH neutre, conductivité) vaut mieux qu'un nombre de lavages. Pour un HDL échangé ensuite, le lavage doit aussi éviter le CO2. | R1, R2 |
| **Température de séchage**<br/>`temperature` | °C | dry | Un HDL perd son eau interlamellaire vers 100–200 °C et peut voir son espacement basal se contracter ; une magnétite séchée à l'air chaud s'oxyde en surface en maghémite. Le séchage fait donc partie de la définition du produit. Le mode (étuve, vide, lyophilisation) est à noter avec la température. | R1, R7 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pureté et fournisseur des réactifs**<br/>`reagent_purity` | % | dissolve | Une impureté cationique à quelques dixièmes de pour cent se coprécipite avec la phase et devient un dopant involontaire ; un sel de fer(II) vieilli contient déjà du fer(III). Pour les HDL destinés à l'échange anionique, des traces de carbonate dans la soude du commerce suffisent à saturer l'espace interlamellaire. Pureté et fournisseur sont souvent groupés dans la partie Matériels. | R1, R2 |
| **Solvant et traitement de l'eau (déionisée, décarbonatée, désoxygénée)**<br/>`solvent` |  | dissolve | Pour un HDL destiné à intercaler un anion autre que le carbonate, l'eau doit être décarbonatée (bouillie, purgée à l'azote) car le carbonate a une affinité bien plus forte que nitrate ou chlorure pour l'espace interlamellaire ; pour la magnétite, l'eau désoxygénée limite l'oxydation de Fe²⁺. Ce prétraitement de l'eau est rarement explicité. | R1, R2, R7 |
| **Vitesse et mode d'agitation**<br/>`stirring_speed` | rpm | stir | La coprécipitation exige un micromélange rapide des deux flux pour que tous les cations voient le même pH ; une agitation faible laisse des gradients et des domaines enrichis en un cation. Les synthèses de magnétite sont réputées sensibles à l'agitation (variabilité d'un lot à l'autre). Valeur souvent absente. | R5, R6 |
| **Agent de surface ou stabilisant ajouté in situ (acide oléique, citrate, dextrane, PEG)**<br/>`growth_modifier` |  | add | Un ligand présent pendant la coprécipitation (citrate, acide oléique, polymère) limite la croissance et l'agrégation des ferrites et stabilise le ferrofluide ; ajouté après, il ne change que la dispersion. Le moment d'ajout et la quantité doivent être notés, car ils changent la taille et la dispersibilité. | R5, R4 |
| **Mode de séparation (centrifugation, filtration, décantation magnétique)**<br/>`separation_mode` |  | centrifuge | La décantation magnétique des ferrites ne retient que les particules assez grosses ou agrégées pour répondre à l'aimant, et la centrifugation à faible accélération perd les fines : la population récupérée n'est pas toute la population formée. Préciser vitesse ou accélération, durée, ou intensité de l'aimant. | R5 |
| **Mode de séchage**<br/>`drying_mode` |  | dry | Lyophilisation ou séchage sous vide à basse température conservent la surface des HDL et limitent l'oxydation des ferrites ; un séchage à l'étuve à l'air favorise l'agrégation dure et l'oxydation de surface. Souvent absent des articles. | R1, R7 |

## Résultats à relever sur le produit

- Rendement `yield` (%)

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Revue de référence des hydroxydes doubles lamellaires (plus de 5 000 citations) : formule générale, préparation par coprécipitation, rôle du rapport des cations et de l'anion interlamellaire. Fond de la grille pour les HDL ; pas de handbook en accès libre trouvé pour la coprécipitation en général.
- **R2** : Revue pédagogique de la coprécipitation des HDL Mg-Al, Zn-Al, Ca-Al : pH constant ou variable, urée, traitement hydrothermal ; utilisée pour le mode d'ajout, le pH, le vieillissement et le lavage.
- **R3** : Revue consacrée à l'effet des conditions de synthèse (sursaturation, pH, température, vieillissement, anion) sur la formation des HDL ; source des effets de la concentration, de la température et du vieillissement. Volume et pages non vus.
- **R4** : Article fondateur de la coprécipitation de la magnétite en milieu alcalin et de la préparation de ferrofluides ioniques sans stabilisant organique. Les sources secondaires divergent sur la première page (1247 ou 131) ; DOI non vu.
- **R5** : Revue de référence des oxydes de fer magnétiques : coprécipitation, effet du rapport Fe³⁺/Fe²⁺, de la base, du pH, de la température et des stabilisants ajoutés in situ.
- **R6** : Plan d'expériences sur la coprécipitation de la magnétite : concentration en sels, température, rapport OH/Fe et rapport Fe³⁺/Fe²⁺ ; tailles de 3 à 17 nm, effet de la concentration et d'un rapport hydroxyde/fer hyperstœchiométrique (1,4:1) sur la taille et l'aimantation. DOI non vu.
- **R7** : Relie la part de magnétite et de maghémite aux conditions de coprécipitation ; montre qu'en milieu très alcalin la magnétite se forme même sans atmosphère inerte. Source pour l'atmosphère, la base et le séchage.

</details>
