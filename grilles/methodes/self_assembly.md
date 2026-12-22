<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/self_assembly.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/self_assembly.md">Español</a></p>

# Auto-assemblage (induit par évaporation, colloïdal, couche par couche)

`self_assembly` · [Retour aux grilles de méthode](README.md)

> Des molécules ou des particules s'organisent seules en structure ordonnée, par exemple quand le solvant s'évapore.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 7 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Brinker C. J., Lu Y., Sellinger A., Fan H., Evaporation-induced self-assembly: nanostructures made easy, Advanced Materials 11 (1999) 579–585. | article fondateur | [DOI](https://doi.org/10.1002/(SICI)1521-4095(199905)11:7<579::AID-ADMA579>3.0.CO;2-R) | pas encore |
| R2 | Grosso D., Cagnol F., Soler-Illia G. J. de A. A., Crepaldi E. L., Amenitsch H., Brunet-Bruneau A., Bourgeois A., Sanchez C., Fundamentals of mesostructuring through evaporation-induced self-assembly, Advanced Functional Materials 14 (2004) 309–322. | revue | [DOI](https://doi.org/10.1002/adfm.200305036) | pas encore |
| R3 | Jiang P., Bertone J. F., Hwang K. S., Colvin V. L., Single-crystal colloidal multilayers of controlled thickness, Chemistry of Materials 11 (1999) 2132–2140. | article fondateur | [DOI](https://doi.org/10.1021/cm990080+) | pas encore |
| R4 | Decher G., Fuzzy nanoassemblies: toward layered polymeric multicomposites, Science 277 (1997) 1232–1237. | article fondateur | [DOI](https://doi.org/10.1126/science.277.5330.1232) | pas encore |
| R5 | Kimura T., Evaporation-induced self-assembly process controlled for obtaining highly ordered mesoporous materials with demanded morphologies, Chemical Record 16 (2016) 445–457. | revue | [DOI](https://doi.org/10.1002/tcr.201500262) | pas encore |

## Explication

Des briques (amphiphiles et oligomères inorganiques, particules colloïdales, polyélectrolytes) s'organisent en structures ordonnées par des interactions non covalentes, sous l'effet d'une force motrice imposée : évaporation du solvant, adsorption alternée, sédimentation. Dans l'auto-assemblage induit par évaporation (EISA), une solution initialement diluée (sous la concentration micellaire critique) se concentre en séchant, forme une mésophase tensioactif-oxyde que la condensation inorganique fige. Dans l'assemblage colloïdal (opales, cristaux colloïdaux), des sphères monodisperses s'empilent par dépôt convectif ou vertical ; dans l'assemblage couche par couche, des espèces de charges opposées s'adsorbent en alternance. Les produits sont surtout des films, des monolithes et des poudres mésostructurés ou des cristaux photoniques, à température ambiante ou modérée.

**Ce que la grille couvre.** Inclus : EISA (films par trempage ou centrifugation, poudres et monolithes séchés en boîte de Petri, aérosols), cristaux colloïdaux et opales, assemblage couche par couche, assemblage de micelles ou de nanoparticules par évaporation. Exclus ou à cumuler : les silices mésoporeuses précipitées en solution diluée relèvent de templating (cumuler templating quand le gabarit est retiré après EISA) ; la chimie du précurseur relève de sol_gel ; les réglages propres au dépôt (vitesse de rotation du spin coating) relèvent de solution_film_deposition, seule la vitesse de retrait, déterminante pour l'EISA en trempage, est reprise ici. Le vocabulaire actuel range aussi dans self_assembly « la cristallisation de MOF/COF à l'ambiante » : cette grille n'est pas conçue pour elle, et il est proposé de la rattacher à room_temperature_solution (point à trancher).

**Étapes habituelles** : `dissolve`, puis `mix`, puis `age`, puis `dip_coat`, puis `spin_coat`, puis `evaporate`, puis `dry`, puis `calcine`, puis `solvent_extraction`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Briques d'assemblage : gabarit amphiphile et précurseur inorganique, ou nature des colloïdes, ou polyélectrolytes**<br/>`precursor_identity` |  | dissolve | La taille et la géométrie des briques fixent la périodicité de la structure : longueur du tensioactif ou du copolymère pour une mésophase, diamètre des sphères pour une opale, nature et masse molaire des polyélectrolytes pour une multicouche. Pour l'EISA, la réactivité du précurseur doit rester faible pendant l'évaporation pour que l'organisation précède la condensation. Les articles nomment les briques mais omettent souvent la masse molaire des polymères ou la provenance des colloïdes. | R1, R2, R4 |
| **Concentration initiale (gabarit sous la CMC en EISA ; fraction volumique des colloïdes)**<br/>`molar_concentration` | mol/L | mix | En EISA, la solution de départ doit être sous la concentration micellaire critique pour que l'auto-assemblage se produise pendant l'évaporation, de façon progressive et homogène dans l'épaisseur ; la concentration initiale fixe aussi l'épaisseur du film. En dépôt vertical de colloïdes, Jiang et al. montrent que le nombre de couches est proportionnel à la fraction volumique et inversement proportionnel au diamètre des sphères. Il faut des concentrations, pas seulement des masses sans volume. | R1, R3 |
| **Rapport molaire gabarit / précurseur inorganique**<br/>`molar_ratio_template_precursor` | mol/mol | mix | Comme en solution, ce rapport fixe la fraction volumique organique et donc la mésophase obtenue au séchage (hexagonale 2D, cubique, lamellaire) ; Grosso et al. en dressent les diagrammes de textures pour les films de silice et d'oxydes de transition. Une petite variation peut faire passer d'une phase à l'autre ou à un film désordonné. | R2, R1 |
| **Rapport eau / précurseur et acidité du sol (pré-hydrolyse)**<br/>`molar_ratio_h2o_precursor` | mol/mol | age | Pour l'EISA, le sol est pré-hydrolysé en milieu acide (pH ≈ 2 pour la silice) afin de produire de petits oligomères peu condensés, encore capables de s'organiser autour des micelles ; un sol trop condensé ou trop basique fige avant l'organisation et donne un film désordonné. L'eau et l'acide apportés, et leur rapport au précurseur, sont donc des paramètres maîtres, souvent donnés en volumes de solutions sans concentration. | R1, R2 |
| **Solvant volatil (éthanol, THF…) et sa proportion**<br/>`solvent` |  | mix | La volatilité du solvant fixe la vitesse à laquelle la solution traverse le diagramme de phases ; un solvant trop volatil fige le système avant son organisation, un solvant peu volatil laisse le film trop longtemps fluide et sensible à l'humidité. La proportion eau/alcool change aussi la composition qui reste quand l'alcool est parti. | R1, R2 |
| **Humidité relative pendant le dépôt et le vieillissement du film**<br/>`humidity` | % | dip_coat | Grosso et al. montrent que l'humidité ambiante règle la quantité d'eau retenue par le film après le départ de l'alcool, donc la mobilité du système hybride : à humidité élevée le film reste modulable (« état stationnaire accordable ») et la mésophase peut s'ordonner ou changer ; à humidité faible il fige en désordre. C'est le paramètre le plus souvent omis et le plus souvent responsable d'échecs de reproduction. | R2, R5 |
| **Température de dépôt ou d'évaporation**<br/>`temperature` | °C | evaporate | La température règle à la fois la vitesse d'évaporation et celle de la condensation inorganique, dont le rapport détermine si l'organisation a le temps de se faire. Pour les poudres et monolithes séchés en boîte de Petri, elle est souvent ambiante non précisée ; pour les copolymères EO-PO, elle joue aussi sur leur solubilité. | R2, R5 |
| **Vitesse de retrait du substrat (trempage) ou de déplacement du ménisque**<br/>`deposition_rate` | mm/s | dip_coat | En trempage, l'épaisseur du film croît avec la vitesse de retrait (régime de Landau-Levich) et, aux faibles vitesses, le régime capillaire inverse la tendance ; la vitesse fixe aussi le temps de passage dans la zone de séchage et donc l'ordre. Pour les opales en dépôt vertical, la vitesse du ménisque (évaporation ou retrait) commande le nombre de couches et la qualité cristalline. | R1, R3 |
| **Substrat et sa préparation (nature, nettoyage, hydrophilie)**<br/>`substrate` |  | dip_coat | Le mouillage du substrat conditionne l'étalement uniforme de la solution et l'orientation des mésopores à l'interface ; un verre nettoyé par piranha ou plasma et un verre simplement rincé ne donnent pas la même couverture. Pour l'assemblage couche par couche, la charge de surface initiale fixe l'adsorption de la première couche. | R3, R4, R2 |
| **Colloïdes : diamètre moyen et dispersion de taille (écart-type relatif)**<br/>`particle_size_dispersity` | % | mix | Un cristal colloïdal n'apparaît qu'avec des sphères très monodisperses (dispersion de quelques pour-cent) ; au-delà, l'assemblage devient vitreux. Le diamètre fixe la position de la bande interdite photonique et l'épaisseur obtenue par couche. Les articles donnent souvent le diamètre nominal du fournisseur sans la dispersion mesurée. | R3 |
| **Nombre de couches ou de cycles de dépôt**<br/>`repetitions` |  | dip_coat | En couche par couche, l'épaisseur et la composition croissent avec le nombre de bicouches, linéairement ou exponentiellement selon les couples ; pour les films EISA déposés en plusieurs passes, chaque couche doit être consolidée avant la suivante. Le nombre est en général donné ; le temps d'adsorption et le rinçage entre couches le sont moins. | R4 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pré-vieillissement du sol avant dépôt ou coulée (durée et température)**<br/>`duration` | h | age | L'état de condensation des oligomères au moment du dépôt dépend du temps écoulé depuis le mélange ; un même sol utilisé après 1 h ou après 3 jours ne donne pas le même ordre ni la même épaisseur. Kimura souligne l'écart entre un EISA « simple » et un EISA contrôlé où chaque étape est maîtrisée. | R5, R2 |
| **pH et force ionique des solutions (assemblage électrostatique, couche par couche)**<br/>`ph` |  | mix | Pour l'assemblage couche par couche, le pH fixe le degré d'ionisation des polyélectrolytes faibles et la force ionique écrante les charges : l'épaisseur par bicouche varie fortement avec la concentration en sel. Pour les colloïdes, le pH et le sel règlent la stabilité de la suspension pendant l'assemblage. Decher décrit ces leviers. | R4, R3 |
| **Temps d'adsorption par couche et rinçage intermédiaire**<br/>`duration` | min | dip_coat | Un temps d'adsorption trop court donne des couches incomplètes ; un rinçage insuffisant laisse des polyélectrolytes non liés qui forment des complexes en solution à l'étape suivante. Decher utilise quelques minutes par couche avec rinçages ; ces durées sont souvent omises. | R4 |
| **Géométrie d'évaporation (récipient, surface, épaisseur de liquide, couvercle)**<br/>`reactor_type` |  | evaporate | Pour les poudres et monolithes EISA, la surface libre et l'épaisseur de liquide dans la boîte de Petri fixent le temps d'évaporation et le gradient de concentration dans l'épaisseur ; un couvercle ou une enceinte change tout. Pour les opales, le récipient et l'inclinaison du substrat influencent l'écoulement convectif. | R5, R3 |
| **Consolidation après dépôt (température, durée, humidité)**<br/>`temperature` | °C | age | Un traitement doux après dépôt (par exemple 24 h à humidité contrôlée puis 60–130 °C) condense le réseau inorganique et fige la mésophase avant le retrait du gabarit ; sans lui, la calcination effondre une structure encore molle. Grosso et al. détaillent ce vieillissement post-dépôt. | R2, R5 |
| **Retrait du gabarit (calcination, extraction, UV-ozone) et ses conditions**<br/>`template_removal_method` |  | calcine | Dans les films, le retrait par calcination provoque une contraction surtout perpendiculaire au substrat, qui déforme la maille et peut fermer les pores ; l'extraction ou l'UV-ozone limitent cette contraction. Les conditions détaillées relèvent de la grille templating, à appliquer quand le gabarit est retiré. | R1, R2 |
| **Épaisseur du film ou nombre de couches de colloïdes obtenu (mesuré)**<br/>`thickness` | nm | dry | L'épaisseur, mesurée par ellipsométrie ou profilométrie, est le contrôle le plus simple qu'un lecteur peut refaire pour vérifier qu'il a reproduit la concentration et la vitesse de retrait ; pour les films EISA, l'ordre dépend aussi de l'épaisseur. | R3, R2 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Article fondateur de l'EISA : solution diluée sous la CMC, concentration progressive par évaporation, sol acide peu condensé, films par trempage, particules par aérosol. DOI relevé dans la bibliographie d'un article en accès libre (PMC13387280).
- **R2** : Article de référence sur les paramètres de l'EISA : composition initiale, humidité relative, conditions de dépôt et de vieillissement, diagrammes de textures ; sert de fond pour la grille.
- **R3** : Dépôt vertical convectif de cristaux colloïdaux : contrôle de l'épaisseur par la fraction volumique et le diamètre des sphères, exigence de monodispersité.
- **R4** : Article fondateur de l'assemblage couche par couche par adsorption alternée de polyanions et polycations, étendu aux colloïdes et protéines.
- **R5** : Revue qui distingue l'EISA simple de l'EISA contrôlé et détaille les étapes physiques et chimiques à maîtriser pour les films, monolithes et poudres.

</details>
