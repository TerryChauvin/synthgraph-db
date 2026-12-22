<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/electrospinning.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/electrospinning.md">Español</a></p>

# Électrofilage (electrospinning) et traitements thermiques des fibres

`electrospinning` · [Retour aux grilles de méthode](README.md)

> Une haute tension étire une solution de polymère en fibres très fines.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 14 essentiels, 9 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Xue J., Wu T., Dai Y., Xia Y., Electrospinning and electrospun nanofibers: methods, materials, and applications, Chemical Reviews, 2019. | revue | [lien](https://pmc.ncbi.nlm.nih.gov/articles/PMC6589095/) | pas encore |
| R2 | Szewczyk P. K., Stachewicz U., The impact of relative humidity on electrospun polymer fibers: from structural changes to fiber morphology, Advances in Colloid and Interface Science 286, 102315, 2020. | revue | [DOI](https://doi.org/10.1016/j.cis.2020.102315) | pas encore |
| R3 | Chinnappan B. A., Krishnaswamy M., Xu H., Hoque M. E., Electrospinning of biomedical nanofibers/nanomembranes: effects of process parameters, Polymers 14(18), 3719, 2022. | revue | [DOI](https://doi.org/10.3390/polym14183719) | pas encore |
| R4 | Ahmadi Bonakdar M., Rodrigue D., Electrospinning: processes, structures, and materials, Macromol 4(1), 4, 2024. | revue | [DOI](https://doi.org/10.3390/macromol4010004) | pas encore |

## Explication

Une solution (ou un fondu) de polymère, contenant éventuellement des précurseurs inorganiques ou des particules, est poussée à débit constant dans une aiguille portée à haute tension (typiquement 10 à 30 kV) face à un collecteur à la masse ; le cône de Taylor émet un jet chargé qui s'étire par instabilité de fouettement pendant que le solvant s'évapore, et des fibres de quelques dizaines de nanomètres à quelques micromètres se déposent en mat. Les fibres de céramique ou de carbone s'obtiennent ensuite par stabilisation, calcination ou carbonisation. Le diamètre et la morphologie (perles, pores, cœur-coquille, alignement) dépendent conjointement de la solution, du procédé et de l'environnement.

**Ce que la grille couvre.** Inclus : électrofilage en solution ou en fondu, à aiguille unique, coaxial, côte à côte ou sans aiguille, sur collecteur plan, tambour tournant ou électrodes parallèles, avec les étapes de préparation de la solution et les traitements thermiques qui transforment les fibres (stabilisation sous air, calcination, carbonisation). Exclus : la pulvérisation électrostatique de gouttelettes (electrospraying), qui suit le même montage mais produit des particules, à classer en spray ou solution_film_deposition selon l'usage ; le filage en voie humide ou par soufflage sans champ électrique ; la carbonisation d'un polymère non filé (pyrolysis_carbonization). La synthèse du sol précurseur relève de sol_gel quand elle est décrite séparément.

**Étapes habituelles** : `dissolve`, puis `stir`, puis `age`, puis `electrospin`, puis `dry`, puis `calcine`, puis `pyrolyze`.

## Paramètres

### Essentiels (14)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Polymère porteur : nature et masse molaire**<br/>`polymer_molecular_weight` | g/mol | dissolve | La masse molaire fixe le degré d'enchevêtrement des chaînes à une concentration donnée, condition pour que le jet ne se fragmente pas en gouttes : à masse molaire trop faible on obtient des perles ou de l'électropulvérisation, à masse molaire plus élevée des fibres continues et plus lisses. Le même polymère (PVP, PAN, PVA) existe en plusieurs grades, et le grade est souvent omis alors qu'il change la concentration utile d'un facteur important. | R1, R3, R4 |
| **Concentration du polymère dans la solution**<br/>`mass_concentration` | % massique ou g/mL | dissolve | Concentration, masse molaire et viscosité sont liées : en dessous d'une concentration critique d'enchevêtrement, le jet se brise en perles ; au-dessus, le diamètre des fibres augmente avec la concentration ; trop haute, la solution bouche l'aiguille. Il existe donc une concentration optimale par couple polymère-solvant. Préciser si le pourcentage est massique ou masse par volume. | R1, R3, R4 |
| **Solvant ou mélange de solvants**<br/>`solvent` |  | dissolve | La volatilité du solvant fixe la solidification du jet (un solvant trop peu volatil donne des fibres mouillées et collées, trop volatil bouche l'aiguille) ; sa constante diélectrique et sa conductivité fixent l'étirement électrique ; sa miscibilité avec l'eau détermine la séparation de phase induite par l'humidité et la porosité de surface. Les mélanges (DMF/THF, éthanol/eau) doivent être donnés avec leurs proportions. | R1, R2, R4 |
| **Rapport précurseur inorganique ou charge / polymère**<br/>`mass_ratio` | rapport massique | dissolve | Pour les fibres de céramique ou de carbone dopé, la proportion de sel métallique, d'alcoxyde ou de particules par rapport au polymère fixe le retrait à la calcination, la continuité des fibres finales, leur porosité et la taille des cristallites. Une charge trop élevée rend la solution non filable ou donne des fibres cassantes. Elle est souvent donnée en masses absolues sans volume de solvant, ce qui empêche de recalculer la concentration. | R1 |
| **Tension appliquée (et polarité)**<br/>`potential_current` | kV | electrospin | La tension, rapportée à la distance (champ en kV/cm), fournit la force électrostatique qui étire le jet : au-dessus du seuil de formation du cône de Taylor, une tension plus élevée tend à amincir les fibres, mais trop élevée elle déstabilise le cône, multiplie les jets et peut augmenter les perles. Il existe une plage optimale propre à chaque solution. La polarité et une éventuelle tension négative sur le collecteur doivent être précisées. | R1, R3, R4 |
| **Débit de la solution (pousse-seringue)**<br/>`addition_rate` | mL/h | electrospin | Le débit (souvent 0,1 à 2 mL/h) doit équilibrer la quantité de solution emportée par le jet : trop élevé, il donne des fibres plus grosses, humides et perlées ; trop faible, le cône se rétracte et le jet s'interrompt. En filage coaxial, les débits du cœur et de la gaine fixent le rapport des épaisseurs. | R1, R3, R4 |
| **Distance pointe de l'aiguille - collecteur**<br/>`distance` | cm | electrospin | La distance fixe le champ électrique à tension donnée et le temps de vol du jet, donc le temps d'évaporation du solvant : trop courte, les fibres arrivent humides et fusionnent ; plus longue, elles sont plus fines et plus sèches. Une plage de 10 à 20 cm est courante, 13 à 15 cm étant souvent donnée comme optimale pour les polymères biomédicaux. | R3, R1 |
| **Configuration de la filière (aiguille simple, coaxiale, côte à côte, multi-aiguilles, sans aiguille)**<br/>`spinneret_configuration` |  | electrospin | Une filière coaxiale permet d'obtenir des fibres cœur-coquille ou creuses après retrait du cœur, une filière côte à côte des fibres Janus ; les dispositifs sans aiguille changent le champ et la production. La morphologie finale ne se reproduit pas sans cette information, ni sans les débits de chaque canal. | R1, R4 |
| **Collecteur : nature (plaque, tambour, disque, électrodes parallèles, liquide) et support de dépôt**<br/>`collector_type` |  | electrospin | Un collecteur plan donne un mat aléatoire, un tambour ou un disque tournant à grande vitesse aligne les fibres, deux électrodes parallèles séparées par un espace produisent des fibres alignées suspendues. Le support posé sur le collecteur (feuille d'aluminium, papier, substrat conducteur) fixe la décharge des fibres et l'épaisseur du mat. L'alignement change les propriétés mécaniques et électriques du mat. | R4, R1 |
| **Humidité relative pendant le filage**<br/>`humidity` | % | electrospin | L'humidité relative gouverne l'évaporation du solvant et la dissipation des charges ; elle agit sur presque toutes les propriétés des fibres : morphologie, porosité de surface par séparation de phase, diamètre, propriétés mécaniques, mouillabilité, phase cristalline. Une forte humidité donne des fibres plus épaisses ou poreuses selon le couple polymère-solvant, une humidité trop faible des ruptures. C'est le paramètre le plus souvent absent et l'une des premières causes de non-reproductibilité. | R2, R1, R3 |
| **Température de stabilisation sous air (fibres de PAN et polymères carbonisables)**<br/>`temperature` | °C | calcine | La stabilisation oxydante (typiquement 230 à 300 °C sous air pour le PAN) cyclise et réticule le polymère pour qu'il ne fonde pas à la carbonisation ; trop basse ou trop courte, les fibres fusionnent, trop haute elles brûlent partiellement. Elle doit être donnée avec la durée et la rampe. | R1 |
| **Vitesse de chauffe de la stabilisation et de la calcination**<br/>`heating_rate` | °C/min | calcine | Une montée lente (1 à 5 °C/min) laisse le temps aux réactions exothermiques de stabilisation et au départ des organiques sans faire fondre ni rompre les fibres ; une montée rapide donne des fibres fragmentées ou creuses par dégazage. La rampe fixe aussi la taille des grains des fibres céramiques. | R1 |
| **Température de calcination (fibres céramiques) ou de carbonisation (fibres de carbone)**<br/>`temperature` | °C | pyrolyze | La température finale fixe la phase cristalline et la taille de cristallite des fibres d'oxyde, le degré de graphitisation et la conductivité des fibres de carbone, la teneur en azote ou en hétéroatomes restants. Elle s'accompagne d'un retrait qui réduit le diamètre des fibres de moitié ou plus. | R1 |
| **Atmosphère du traitement thermique (air, N2, Ar, NH3)**<br/>`atmosphere` |  | pyrolyze | Sous air, le polymère brûle et laisse des fibres d'oxyde ; sous gaz inerte, il se carbonise et peut réduire les cations en métal ou en carbure dans une matrice de carbone ; sous NH3, il se dope en azote. L'atmosphère choisit donc le matériau final à partir des mêmes fibres. | R1 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Proportions d'un mélange de solvants**<br/>`volume_ratio` | v/v | dissolve | Changer la proportion d'un cosolvant volatil change la vitesse d'évaporation et la morphologie (fibres lisses, poreuses, rubans) sans changer le polymère ; c'est un levier courant de réglage, souvent cité sans unité (masse ou volume). | R2, R4 |
| **Conductivité de la solution (sels ou acides ajoutés)**<br/>`solution_conductivity` | µS/cm | dissolve | Une conductivité plus élevée augmente la densité de charge du jet et son étirement : l'ajout de sels ou d'acides minéraux donne des fibres plus fines et supprime les perles. Les précurseurs métalliques ajoutés pour les fibres inorganiques changent fortement la conductivité. Elle n'est presque jamais mesurée. | R1, R3 |
| **Viscosité de la solution mesurée**<br/>`solution_viscosity` | Pa·s | dissolve | La viscosité résume l'effet conjoint de la concentration et de la masse molaire et permet de transposer une recette d'un lot de polymère à un autre. Elle intervient avec l'humidité dans la formation de pores et de fibres aplaties. Elle est rarement mesurée. | R2, R3 |
| **Durée et température d'agitation pour dissoudre et homogénéiser**<br/>`duration` | h | stir | Les polymères de haute masse molaire (PAN, PVP) demandent des heures d'agitation, souvent à chaud, pour une dissolution complète ; une solution mal dissoute contient des gels qui bouchent l'aiguille et créent des défauts. Pour les sols d'alcoxydes, le temps entre préparation et filage (vieillissement) fait monter la viscosité par condensation. | R1 |
| **Diamètre interne de l'aiguille (calibre)**<br/>`dimension` | mm ou gauge | electrospin | Le diamètre de l'orifice fixe la taille du cône de Taylor et la stabilité du jet ; une aiguille plus fine donne en général des fibres plus fines et moins de perles, mais se bouche plus facilement avec les solutions concentrées ou chargées. Le calibre est souvent donné en gauge, à convertir. | R4, R3 |
| **Vitesse de rotation ou vitesse linéaire du collecteur tournant**<br/>`collector_rotation_speed`<br/>*seulement si : collecteur tournant* | rpm | electrospin | Au-delà d'une vitesse de surface proche de celle du jet, le collecteur étire et aligne les fibres ; en deçà, l'orientation reste aléatoire. La vitesse linéaire (diamètre du tambour × vitesse) est la grandeur transposable, le diamètre du tambour étant souvent omis. | R4 |
| **Température ambiante de la chambre de filage**<br/>`temperature` | °C | electrospin | Une température plus élevée abaisse la viscosité et accélère l'évaporation, ce qui donne en général des fibres plus fines ; elle interagit avec l'humidité. Elle est rarement contrôlée et rarement rapportée. | R3, R4 |
| **Durée de filage (épaisseur ou masse du mat)**<br/>`duration` | h | electrospin | La durée fixe la masse et l'épaisseur du mat collecté, donc la quantité de matériau disponible et l'épaisseur des électrodes autoportantes ; un mat épais isole le collecteur et modifie le dépôt des dernières fibres. Elle est utile pour reproduire la masse surfacique. | R4 |
| **Durée du palier de calcination ou de carbonisation**<br/>`duration` | h | pyrolyze | La durée du palier règle la croissance des grains et le frittage entre fibres ; un palier long rend les fibres céramiques plus cristallines mais plus cassantes. | R1 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Revue de fond de l'électrofilage : principe et montage, paramètres de procédé (tension, débit, distance), de solution (conductivité accrue par des sels) et d'environnement (humidité, température), matériaux organiques et inorganiques, fibres céramiques et de carbone par traitement thermique. DOI non affiché sur la page consultée (version PMC).
- **R2** : Revue consacrée à l'humidité relative, montrée comme déterminante pour la morphologie, la mécanique, la mouillabilité, la phase et le potentiel de surface des fibres, sur plus de 20 polymères ; insiste sur son rôle dans la répétabilité du procédé.
- **R3** : Revue des effets des paramètres : concentration optimale, masse molaire et conductivité, tension et débit, distance optimale de 13 à 15 cm, humidité (fibres plus épaisses) et température (fibres plus fines).
- **R4** : Revue récente classant les paramètres en solution (masse molaire, concentration, conductivité, tension de surface, solvant), procédé (débit, tension, distance, diamètre de l'aiguille, type de collecteur fixe ou mobile) et ambiance (température, humidité, vitesse de l'air) ; structures obtenues (cœur-coquille, creuses, poreuses, alignées) et collecteurs.

</details>
