<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/solvothermal.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/solvothermal.md">Español</a></p>

# Synthèse solvothermale

`solvothermal` · [Retour aux grilles de méthode](README.md)

> Même principe que l'hydrothermal, avec un solvant autre que l'eau (alcool, DMF) ou un mélange.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 14 essentiels, 9 recommandés |
| **Sources** | 10, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Byrappa K., Yoshimura M., Handbook of Hydrothermal Technology, 2e édition, William Andrew (Elsevier), 2013. | livre de référence | [DOI](https://doi.org/10.1016/C2009-0-20354-0) | pas encore |
| R2 | Demazeau G., Solvothermal reactions: an original route for the synthesis of novel materials, Journal of Materials Science 43, 2104–2114, 2008. | revue | [lien](https://www.mdpi.com/2304-6740/9/6/40) | pas encore |
| R3 | Walton R. I., Subcritical solvothermal synthesis of condensed inorganic materials, Chemical Society Reviews 31, 230–238, 2002. | revue | [DOI](https://doi.org/10.1039/b105762f) | pas encore |
| R4 | Modeshia D. R., Walton R. I., Solvothermal synthesis of perovskites and pyrochlores: crystallisation of functional oxides under mild conditions, Chemical Society Reviews 39, 4303–4325, 2010. | revue | [DOI](https://doi.org/10.1039/b904702f) | pas encore |
| R5 | Stock N., Biswas S., Synthesis of Metal-Organic Frameworks (MOFs): Routes to Various MOF Topologies, Morphologies, and Composites, Chemical Reviews 112, 933–969, 2012. | revue | [DOI](https://doi.org/10.1021/cr200304e) | pas encore |
| R6 | Annis J. W., Fisher J. M., Thompsett D., Walton R. I., Solvothermal Synthesis Routes to Substituted Cerium Dioxide Materials, Inorganics 9(6), 40, 2021. | revue | [DOI](https://doi.org/10.3390/inorganics9060040) | pas encore |
| R7 | Muller D. A., Musser A. J., Milner P. J. et coll., Kinetic Trapping of Photoluminescent Frameworks During High-Concentration Synthesis of Non-Emissive Metal-Organic Frameworks, Chemistry of Materials 35, 10086–10098, 2023 (liste complète des auteurs non relevée). | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.chemmater.3c02121) | pas encore |
| R8 | Łuczak J., Kroczewska M., Baluk M., Sowik J., Mazierski P., Zaleska-Medynska A., Morphology control through the synthesis of metal-organic frameworks, Advances in Colloid and Interface Science 314, 102864, 2023. | revue | [DOI](https://doi.org/10.1016/j.cis.2023.102864) | pas encore |
| R9 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | pas encore |
| R10 | Trunschke A., Synthesis of Inorganic Materials by Solvothermal Methods, support de cours Modern Methods in Heterogeneous Catalysis Research, Fritz-Haber-Institut, 2008. | revue | [lien](https://www.fhi.mpg.de/1073012/Annette_Trunschke_Solvothermal_synthesis_12_08.pdf) | pas encore |

## Explication

Réaction ou cristallisation dans un solvant non aqueux ou mixte (alcools, polyols, DMF, DEF, amines, toluène, mélanges eau-alcool) en récipient fermé chauffé au-dessus du point d'ébullition du solvant, sous pression autogène. Le solvant n'est pas inerte : sa polarité, sa viscosité, son pouvoir coordinant, réducteur (alcools, polyols) ou basique (DMF qui se décompose en diméthylamine) participent à la réaction. Domaine courant : 80–250 °C, en autoclave chemisé PTFE ou en flacon de verre scellé. Produits typiques : MOF et polymères de coordination, oxydes et chalcogénures nanométriques, pérovskites, nanoparticules métalliques.

**Ce que la grille couvre.** Inclus : récipient fermé avec solvant majoritairement non aqueux ou mélange eau-solvant organique (dont le cas eau-éthanol), chauffé en étuve, bloc ou four ; flacons en verre scellés (synthèse de MOF à 80–120 °C) compris. Exclus : eau seule ou avec cosolvant minoritaire (hydrothermal) ; chauffage micro-ondes (microwave_assisted) ; reflux ou ballon ouvert à pression atmosphérique (solution_reflux, heat_up, hot_injection) ; liquide ionique ou solvant eutectique comme milieu (deep_eutectic_solvent_synthesis, qui couvre l'ionothermal) ; réacteur continu (flow_synthesis). Quand un article dit « solvothermal » pour un ballon à reflux, la voie relève de solution_reflux.

**Étapes habituelles** : `dissolve`, puis `sonicate`, puis `mix`, puis `add`, puis `stir`, puis `transfer`, puis `solvothermal_treatment`, puis `cool`, puis `centrifuge`, puis `filter`, puis `wash`, puis `dry`, puis `activate`, puis `collect`.

## Paramètres

### Essentiels (14)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature exacte des précurseurs (sel métallique et contre-ion, hydratation, ligand organique et sa forme acide ou sel)**<br/>`precursor_identity` |  | dissolve | En milieu organique, le contre-ion et l'eau d'hydratation apportent l'essentiel de l'eau et de l'acidité du système : un nitrate hexahydraté et un chlorure anhydre ne donnent pas la même spéciation, ni pour un MOF ni pour un oxyde formé par solvolyse. Pour un MOF, la forme du ligand (acide libre ou sel de sodium) change la déprotonation nécessaire. L'état d'hydratation manque souvent. | R5, R6 |
| **Solvant (nature, et pour un mélange : composition)**<br/>`solvent` |  | mix | Le solvant fixe la solubilité, la constante diélectrique, la viscosité et la pression autogène à une température donnée, et il réagit : les alcools et polyols réduisent les cations nobles, le DMF s'hydrolyse en diméthylamine qui déprotone le ligand des MOF, les amines coordonnent les surfaces. Changer de solvant change souvent la phase ou la morphologie, comme le montrent les synthèses d'oxydes de cérium substitués et les MOF. Le solvant est en général donné, mais pas toujours sa qualité. | R2, R3, R7, R8 |
| **Rapport des solvants d'un mélange (par exemple eau/éthanol, DMF/éthanol/eau)**<br/>`volume_ratio` | v/v | mix | La proportion d'eau dans un alcool ou un amide règle la vitesse d'hydrolyse et de condensation, donc la cristallinité et la taille ; pour les oxydes complexes, un cosolvant modifie le faciès des cristaux. Les articles écrivent parfois « eau/éthanol » sans proportion, ce qui ne se reproduit pas. | R6, R4 |
| **Concentration des précurseurs dans le récipient**<br/>`molar_concentration` | mol/L | mix | Les MOF se synthétisent classiquement en conditions diluées (de l'ordre de 0,01 M) pour rester sous contrôle thermodynamique ; en concentrant, des phases cinétiques différentes apparaissent, en partie parce que la quantité de base issue de la décomposition du DMF rapportée au ligand diminue. Pour les oxydes, la concentration fixe le nombre de germes et la taille. | R7, R5 |
| **Rapports molaires (métal/ligand, métal/métal, base ou acide ajouté/métal)**<br/>`molar_ratio` |  | mix | Le rapport métal/ligand d'un MOF ou d'un polymère de coordination détermine la topologie obtenue et la présence de phases parasites ; pour un oxyde mixte, il faut souvent un excès d'un cation. Ce rapport est la donnée la plus directement réutilisable et doit être donné explicitement, pas seulement en masses. | R5, R4 |
| **Modulateur ou additif acido-basique (acide monocarboxylique, HCl, amine, base) : nature et équivalents**<br/>`modulator` | équiv. | add | Les modulateurs entrent en compétition avec le ligand et déplacent les équilibres de déprotonation : ils fixent le nombre de germes, donc la taille et la forme des cristaux de MOF, et la densité de défauts. Le type (acide ou basique) et la quantité (souvent 10 à 100 équivalents) changent la morphologie. Une quantité exprimée sans base de calcul (par métal ou par ligand) est inutilisable. | R8, R5 |
| **Agent de surface ou ligand stabilisant (PVP, oléylamine, acide oléique, CTAB) : nature et quantité**<br/>`capping_agent` |  | add | Pour les nanoparticules d'oxydes ou de métaux, le ligand adsorbé limite la croissance de certaines faces et empêche l'agrégation ; sa nature et son rapport au métal fixent la taille et la forme, et il reste en surface du produit (ce qui pèse sur la catalyse ou la conduction). La masse molaire d'un polymère est souvent omise. | R4, R8 |
| **Volume intérieur du récipient**<br/>`autoclave_volume` | mL | solvothermal_treatment | Indispensable pour calculer le taux de remplissage, donc la pression ; il change aussi la masse thermique et le profil réel de chauffe. Il est donné dans moins de la moitié des étapes solvothermales des extractions v2. | R1 |
| **Taux de remplissage du récipient**<br/>`fill_fraction` | % | solvothermal_treatment | Les solvants organiques ont des pressions de vapeur plus élevées et des points critiques plus bas que l'eau (méthanol et éthanol vers 240 °C, contre 374 °C pour l'eau) : à 200–250 °C, un récipient trop rempli d'alcool approche le domaine critique et la pression augmente vite. Le remplissage conditionne donc la pression, l'état du fluide et la sécurité ; aucune étape solvothermale des extractions v2 ne le cite explicitement. | R2, R10, R1 |
| **Température du traitement (consigne et appareil de chauffe)**<br/>`temperature` | °C | solvothermal_treatment | La température agit sur la solubilité et la cinétique, mais aussi sur la chimie du solvant : décomposition du DMF en diméthylamine, pouvoir réducteur des polyols, conversion de phases cinétiques en phase stable (CORN-MOF-1 transformé en M2(dobdc) par chauffage prolongé dans le DMF à 150 °C). Pour les oxydes complexes, les pérovskites cristallisent dès 200 °C environ. Il faut la consigne et l'appareil. | R7, R4, R3 |
| **Durée du palier**<br/>`duration` | h | solvothermal_treatment | La durée sépare souvent un produit cinétique d'un produit thermodynamique : une phase piégée cinétiquement se convertit en phase stable après plusieurs jours dans le DMF chaud. Pour les nanoparticules, elle contrôle le mûrissement et la taille. Dire si la montée est comprise. | R7, R3 |
| **Mode et vitesse de refroidissement**<br/>`cooling` |  | cool | Un refroidissement lent et programmé sert à faire croître des monocristaux de MOF ; un refroidissement rapide arrête la croissance des nanoparticules et peut éviter une reprécipitation d'espèces solubles à chaud. Il est cité dans 2 étapes solvothermales sur 7 des extractions v2. | R5, R1 |
| **Solvants de lavage et d'échange (DMF puis méthanol, éthanol, acétone)**<br/>`wash_solvent` |  | wash | Pour un MOF, l'échange du solvant de synthèse par un solvant volatil avant activation conditionne la porosité accessible : un DMF résiduel bloque les pores ou provoque l'effondrement au séchage. Pour des nanoparticules, le solvant de lavage retire plus ou moins de ligand de surface. | R5 |
| **Activation ou séchage final : température, durée, vide ou gaz**<br/>`temperature` | °C | activate | Pour un solide poreux, l'activation (par exemple 120–200 °C sous vide dynamique) libère les pores ; trop chaude, elle effondre la charpente ou réduit des sites métalliques. Pour un solide dense, il suffit de la température de séchage. La surface spécifique publiée n'est reproductible qu'avec ces conditions. | R5 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pureté, grade et fournisseur des réactifs et du solvant (dont teneur en eau et date d'ouverture du DMF)**<br/>`reagent_purity` | % | dissolve | Les solvants amides vieillis contiennent déjà de la diméthylamine et de l'acide formique ; les solvants « secs » ou de qualité technique n'apportent pas la même eau. Ces impuretés jouent le rôle de base, de modulateur ou de réactif d'hydrolyse et expliquent des écarts entre lots. Le grade est le minimum à demander. | R7 |
| **Eau totale du milieu (eau ajoutée, eau d'hydratation des sels, eau du solvant)**<br/>`water_content` | mol/mol | mix | En solvolyse non aqueuse, l'eau est un réactif : sa quantité, et la température à laquelle elle est ajoutée, changent la taille, la forme et l'assemblage des particules d'oxyde (étude de l'eau dans la voie polyol). Elle est rarement chiffrée en solvothermal, alors qu'elle se recalcule à partir de l'hydratation des sels et des volumes. | R9 |
| **Ordre d'ajout et mode de dissolution (sonication, agitation, chauffage doux) avant scellage**<br/>`addition_order` |  | mix | Dissoudre le sel et le ligand séparément puis les mélanger, ou l'inverse, change le complexe intermédiaire ; une sonication peut déjà former des germes. Le critère « solution limpide » avant scellage est une information utile et souvent présente ; l'ordre ne l'est pas toujours. | R4 |
| **Type et matériau du récipient fermé (autoclave chemisé PTFE, flacon de verre à bouchon vissé, tube scellé)**<br/>`reactor_type` |  | solvothermal_treatment | Les MOF se préparent souvent en flacon de verre de 20 mL à 80–120 °C, les oxydes en autoclave chemisé PTFE à 150–250 °C : le récipient limite la pression admissible et la température (PTFE au-delà d'environ 220–250 °C), et le verre peut libérer de la silice en milieu basique. Les autoclaves de laboratoire doivent être choisis avec leurs limites techniques et un disque de rupture. | R1, R10 |
| **Atmosphère de l'espace de tête (air, gaz inerte) et dégazage du solvant**<br/>`atmosphere` |  | solvothermal_treatment | Pour les métaux, chalcogénures et oxydes à valence basse, l'oxygène dissous et celui de l'espace de tête changent la phase (oxydation partielle) ; dans un solvant réducteur, l'air peut au contraire limiter la réduction. La plupart des articles ne le précisent pas. | R3 |
| **Vitesse de montée en température ou introduction dans une étuve préchauffée**<br/>`heating_rate` | °C/min | solvothermal_treatment | Le temps de montée d'un autoclave ou d'un flacon fixe la température de nucléation réelle ; pour les MOF cristallisés en quelques heures, une rampe lente favorise de gros monocristaux. Non cité dans les extractions v2 : au moins préciser si l'étuve était préchauffée. | R1 |
| **Agitation pendant le traitement (statique ou agité)**<br/>`stirring_speed` | rpm | solvothermal_treatment | La croissance de monocristaux de MOF se fait en conditions statiques ; une agitation donne des poudres microcristallines et change la taille. Le caractère statique est rarement déclaré. | R5 |
| **Pression autogène estimée ou mesurée**<br/>`pressure` | MPa | solvothermal_treatment | La pression dépend du solvant, de la température, du remplissage et des gaz formés (CO2, NH3, amines) ; elle n'est presque jamais mesurée mais doit l'être quand un réacteur instrumenté est utilisé, car elle explique des écarts entre autoclaves et elle conditionne la sécurité. | R2, R10 |
| **Nombre de lavages ou d'échanges de solvant et leur durée**<br/>`repetitions` |  | wash | L'échange de solvant d'un MOF demande plusieurs renouvellements sur un à plusieurs jours ; un nombre insuffisant laisse du solvant lourd dans les pores, ce qui fait varier la surface BET entre laboratoires. | R5 |

## Résultats à relever sur le produit

- Rendement (par rapport au métal ou au ligand limitant) `yield` (%)

<details>
<summary>Ce que chaque source apporte (10)</summary>

- **R1** : Référence de fond pour l'appareillage (autoclaves, chemisages, sécurité) et la physico-chimie de la cristallisation en enceinte fermée, valable aussi pour les solvants non aqueux. Pas de handbook dédié au solvothermal trouvé en accès libre.
- **R2** : Revue de définition de la voie solvothermale (rôle du solvant, de la température et de la pression), vue dans la bibliographie de R6 ; DOI non affiché sur la page consultée.
- **R3** : Revue critique sur la cristallisation solvothermale de solides denses (oxydes fonctionnels) et sur les mécanismes de formation à partir de mélanges hétérogènes ; sert pour le rôle du solvant, de la température et de la durée.
- **R4** : Revue critique (232 références) sur la cristallisation d'oxydes mixtes dès 200 °C, le contrôle de la forme par solvants et additifs, et les compositions accessibles ; sert pour solvants mixtes, rapports de cations et additifs.
- **R5** : Revue de référence sur la synthèse des MOF (solvothermale, micro-ondes, électrochimique, mécanochimique) et sur les paramètres de composition et de procédé ; DOI et titre vus dans plusieurs bibliographies (PMC6358622, PMC7469125).
- **R6** : Revue en accès libre : tendances vers le contrôle du faciès par solvants non aqueux et additifs pour les oxydes de cérium substitués ; illustre l'effet du solvant et des précurseurs.
- **R7** : Synthèse solvothermale concentrée de M2(dobdc) : une phase cinétique (CORN-MOF-1) apparaît, attribuée en partie à la moindre quantité relative de diméthylamine issue de la décomposition du DMF ; chauffage prolongé dans le DMF à 150 °C pour revenir à la phase stable. Effets de la concentration, du solvant et de la durée.
- **R8** : Revue en accès libre sur l'effet du pH, des modulateurs acides ou basiques, de la température, du solvant, des tensioactifs et des liquides ioniques sur la morphologie des MOF, par mécanisme (nucléation, croissance, modulation de coordination).
- **R9** : Montre en milieu polyol (reflux) que la quantité d'eau et sa température d'injection fixent taille et morphologie des oxydes de fer ; transposé ici au rôle de l'eau en solvolyse non aqueuse.
- **R10** : Support de cours (non relu par des pairs) : définitions (pression autogène, minéralisateur), diagramme pression–remplissage de l'eau d'après Rabenau, solvants autres que l'eau, règles de sécurité (limites techniques de l'autoclave, disques de rupture).

</details>
