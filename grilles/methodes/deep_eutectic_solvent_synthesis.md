<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/deep_eutectic_solvent_synthesis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/deep_eutectic_solvent_synthesis.md">Español</a></p>

# Synthèse en solvant eutectique profond (et ionothermale)

`deep_eutectic_solvent_synthesis` · [Retour aux grilles de méthode](README.md)

> Le solvant est un mélange eutectique (chlorure de choline et urée, par exemple), qui peut aussi guider la structure.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 8 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Abbott A. P., Capper G., Davies D. L., Rasheed R. K., Tambyrajah V., Novel solvent properties of choline chloride/urea mixtures, Chemical Communications, 70–71, 2003. | article fondateur | [DOI](https://doi.org/10.1039/b210714g) | pas encore |
| R2 | Smith E. L., Abbott A. P., Ryder K. S., Deep Eutectic Solvents (DESs) and Their Applications, Chemical Reviews 114, 11060–11082, 2014. | revue | [DOI](https://doi.org/10.1021/cr300162p) | pas encore |
| R3 | Wagle D. V., Zhao H., Baker G. A., Deep Eutectic Solvents: Sustainable Media for Nanoscale and Functional Materials, Accounts of Chemical Research 47, 2299–2308, 2014. | revue | [DOI](https://doi.org/10.1021/ar5000488) | pas encore |
| R4 | Hammond O. S., Bowron D. T., Edler K. J., The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition from Ionic Mixture to Aqueous Solution, Angewandte Chemie International Edition 56, 9782–9785, 2017. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/anie.201702486) | pas encore |
| R5 | Cooper E. R., Andrews C. D., Wheatley P. S., Webb P. B., Wormald P., Morris R. E., Ionic liquids and eutectic mixtures as solvent and template in synthesis of zeolite analogues, Nature 430, 1012–1016, 2004. | article fondateur | [DOI](https://doi.org/10.1038/nature02860) | pas encore |
| R6 | Söldner A., Zach J., Iwanow M., Gärtner T., Schlosser M., Pfitzner A., König B., Preparation of Magnesium, Cobalt and Nickel Ferrite Nanoparticles from Metal Oxides using Deep Eutectic Solvents, Chemistry – A European Journal 22, 13108–13113, 2016. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/chem.201602821) | pas encore |
| R7 | Hong S., Díez A. M., Adeyemi A. N., Sousa J. P. S., Salonen L. M., Lebedev O. I., Kolen'ko Y. V., Zaikina J. V., Deep Eutectic Solvent Synthesis of Perovskite Electrocatalysts for Water Oxidation, ACS Applied Materials & Interfaces, 2022. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsami.1c24223) | pas encore |
| R8 | Natural Deep Eutectic Solvents in the Synthesis of Inorganic Nanoparticles (revue en accès libre sur PMC, auteurs non relevés). | revue | [lien](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862785/) | pas encore |
| R9 | Richter J., Ruck M., Synthesis and Dissolution of Metal Oxides in Ionic Liquids and Deep Eutectic Solvents, Molecules 25(1), 78, 2019. | revue | [DOI](https://doi.org/10.3390/molecules25010078) | pas encore |

## Explication

Synthèse dans un solvant eutectique profond (DES : accepteur de liaison hydrogène, souvent le chlorure de choline, mélangé à un donneur comme l'urée, l'éthylène glycol, la glycérine ou un acide carboxylique, liquide à basse température) ou dans un liquide ionique (voie ionothermale). Le milieu dissout des sels et même des oxydes métalliques, sert de gabarit ou d'agent structurant, et peut réagir (libération d'ammoniac par l'urée, réduction par les polyols). Deux usages principaux : (a) solution de précurseurs dans le DES, puis traitement thermique en creuset ouvert (200–900 °C) qui décompose le solvant et cristallise un oxyde ; (b) synthèse ionothermale en récipient chauffé (100–250 °C) à pression faible, où le DES ou le liquide ionique est à la fois solvant et gabarit (zéotypes, MOF).

**Ce que la grille couvre.** Inclus : DES de type I à IV, solvants eutectiques naturels, liquides ioniques utilisés comme milieu de réaction ; dissolution de précurseurs, chauffage en solution (ouvert ou fermé), calcination de la solution ou du gel obtenu, précipitation par anti-solvant (eau, éthanol). Exclus : DES utilisé seulement comme électrolyte d'électrodépôt (electrochemical_synthesis), comme solvant d'extraction d'une biomasse (precursor_preparation) ou comme simple agent de lavage ; liquide ionique ajouté en faible quantité comme additif à une voie hydrothermale (hydrothermal, avec l'additif en réactif). La calcination finale fait partie de la voie quand elle décompose le DES qui porte les précurseurs ; une calcination d'un solide déjà isolé relève de thermal_treatment.

**Étapes habituelles** : `mix`, puis `heat`, puis `dissolve`, puis `stir`, puis `add`, puis `react`, puis `solvothermal_treatment`, puis `calcine`, puis `cool`, puis `centrifuge`, puis `wash`, puis `dry`, puis `grind`, puis `collect`.

## Paramètres

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Composants du DES ou du liquide ionique (accepteur et donneur de liaison hydrogène, ou cation et anion)**<br/>`des_composition` |  | mix | Chaque couple donne un liquide différent : acidité (acides carboxyliques), basicité et dégagement d'ammoniac (urée), pouvoir réducteur (polyols), complexation des métaux (chlorures). La solubilité des oxydes métalliques dépend fortement du donneur, et les meilleurs ferrites spinelles s'obtiennent par exemple avec chlorure de choline/acide maléique. Le nom commercial ou un acronyme (« reline ») sans composition ne suffit pas. | R1, R2, R6 |
| **Rapport molaire accepteur/donneur du DES**<br/>`molar_ratio` | mol/mol | mix | Le point de fusion bas n'existe qu'autour de la composition eutectique (1:2 pour chlorure de choline/urée, 1:1 pour chlorure de choline/acide malonique, fusion vers 10 °C) ; hors de ce rapport, le mélange peut rester solide ou cristalliser et la solubilité des précurseurs change. Le rapport doit être donné en moles, pas en masses. | R1, R7 |
| **Teneur en eau du DES (eau ajoutée, séchage des composants, eau d'hydratation des sels)**<br/>`water_content` | % massique | dry | Le chlorure de choline est très hygroscopique et les sels hydratés apportent de l'eau. La structure du DES chlorure de choline/urée change dès de faibles hydratations, se maintient en partie jusqu'à environ 42 % massique d'eau, puis devient une simple solution aqueuse vers 51 % : les auteurs recommandent explicitement de toujours déclarer la teneur en eau. Elle change la solubilité, la viscosité et l'hydrolyse des précurseurs. | R4 |
| **Nature des précurseurs métalliques (oxyde, chlorure, nitrate, acétate ; état d'hydratation)**<br/>`precursor_identity` |  | dissolve | Les DES dissolvent des oxydes simples (Mn2O3, Fe2O3, ZnO) aussi bien que des sels ; la spéciation obtenue (chlorocomplexes, carboxylates) et l'anion apporté changent la décomposition ultérieure et la pureté de la phase. Dissoudre un oxyde plutôt qu'un sel permet d'éviter les nitrates mais peut demander un autre DES. | R6, R7, R9 |
| **Charge en précurseurs dans le DES (mol/kg de DES ou masse de précurseurs par masse de DES)**<br/>`molar_concentration` | mol/kg | dissolve | La quantité de métal par masse de solvant fixe la quantité de matière organique à brûler par gramme d'oxyde, donc l'exotherme, la température locale et l'agrégation pendant la calcination ; près de la limite de solubilité, une précipitation partielle compromet l'homogénéité cationique d'un oxyde mixte. À exprimer par rapport au DES, pas seulement en masses. | R7, R6 |
| **Rapport des cations dissous (oxydes mixtes, dopage)**<br/>`metal_ratio` | mol/mol | dissolve | L'intérêt de la voie DES pour les pérovskites et les spinelles est de mélanger les cations au niveau moléculaire ; le rapport doit être celui de la phase visée, et sa vérification après calcination (chlorures volatils, ségrégation) fait partie du contrôle. | R7, R6 |
| **Traitement ionothermal ou chauffage en solution : température**<br/>`temperature` | °C | react | À chaud, l'urée d'un DES se décompose en libérant de l'ammoniac, ce qui sert de base ou d'agent structurant mais change la composition du milieu ; les liquides ioniques imidazolium donnent des charpentes différentes selon la température. La température doit être celle du milieu, souvent visqueux et mal agité. | R3, R5 |
| **Traitement ionothermal ou chauffage en solution : durée**<br/>`duration` | h | react | La durée contrôle l'avancement de la décomposition des composants (et donc la quantité d'ammoniac ou d'ammonium libérée) et la cristallisation ; dans un milieu visqueux, la diffusion lente allonge les durées par rapport à l'eau. | R5, R3 |
| **Calcination de la solution DES : température(s) de palier (dont palier intermédiaire de décomposition)**<br/>`temperature` | °C | calcine | La décomposition du DES (souvent en une étape principale en TGA) se fait entre 200 et 400 °C, puis la cristallisation de l'oxyde demande parfois plus ; les ferrites spinelles et pérovskites s'obtiennent ainsi à des températures nettement plus basses qu'en voie solide. La température de palier fixe la taille de cristallite et la présence d'oxychlorures ou de carbonates résiduels. | R6, R7, R9 |
| **Calcination : vitesse de montée**<br/>`heating_rate` | °C/min | calcine | La combustion de plusieurs grammes de matière organique par gramme d'oxyde est exothermique : une montée rapide provoque un emballement local, des débordements et une agrégation, une montée lente laisse le solvant s'évaporer ou se décomposer progressivement. | R6, R7 |
| **Calcination : durée de chaque palier**<br/>`duration` | h | calcine | Le palier doit être assez long pour brûler le carbone résiduel et transformer les intermédiaires (chlorures, carbonates) ; un palier trop long fait croître les cristallites et réduit la surface spécifique. | R7 |
| **Atmosphère de calcination ou de réaction (air statique, flux d'air, gaz inerte)**<br/>`atmosphere` |  | calcine | Sous air, la matière organique brûle et l'oxyde se forme ; sous gaz inerte, il reste du carbone et une phase réduite (métal, carbure, oxyde à basse valence) peut apparaître. Le renouvellement de l'atmosphère évacue NH3, HCl et les gaz de combustion qui sinon modifient la phase. | R6, R7 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Préparation du DES : température et durée de mélange jusqu'au liquide limpide**<br/>`temperature` | °C | heat | Le DES se forme en chauffant (souvent 60–80 °C) les deux solides jusqu'à un liquide homogène ; un chauffage trop fort ou trop long amorce la décomposition de l'urée ou l'estérification des acides par la choline, qui changent la composition réelle avant même l'ajout des précurseurs. | R1, R2 |
| **Pureté, fournisseur et séchage préalable des composants**<br/>`reagent_purity` | % | dry | Les composants du DES sont souvent de qualité « synthèse » et contiennent de l'eau ; un séchage sous vide avant usage, ou son absence, explique des écarts de viscosité et de réactivité entre laboratoires. | R2, R4 |
| **Dissolution des précurseurs : température, durée et agitation**<br/>`temperature` | °C | dissolve | La dissolution des oxydes est lente et se fait typiquement à 60–80 °C (70 °C pour Mn2O3 et des chlorures dans chlorure de choline/acide malonique) ; une dissolution incomplète laisse des grains d'oxyde de départ qui réapparaissent dans le produit. | R7, R6 |
| **Agent structurant ou additif ajouté au DES ou au liquide ionique (ammonium, fluorure, eau ajoutée)**<br/>`structure_directing_agent` | mol/mol | add | En voie ionothermale, le cation du liquide ionique ou un produit de décomposition du DES (ammonium issu de l'urée) sert d'agent structurant et se retrouve dans les pores du zéotype ; de petites quantités d'eau ou de fluorure changent la charpente obtenue. Ces ajouts sont décisifs quand ils existent. | R5, R3 |
| **Récipient (creuset ouvert, ballon, autoclave) et rapport masse de solution/volume du creuset**<br/>`reactor_type` |  | calcine | En calcination de la solution, un creuset ouvert peu rempli (7 g de solution dans un creuset de 30 mL) laisse s'échapper NH3 et les produits organiques ; un creuset trop rempli ou couvert piège les gaz, favorise les chlorures résiduels et les débordements. En ionothermal, la faible pression de vapeur permet de travailler à pression ambiante, mais l'eau et les produits de décomposition imposent parfois un récipient fermé. | R7, R5 |
| **Refroidissement après calcination ou après traitement**<br/>`cooling` |  | cool | Le refroidissement dans le four ou à l'air change peu les oxydes stables, mais peut fixer ou non une phase métastable et l'état d'oxydation des cations à valence variable ; il est cité dans peu de voies. | aucune |
| **Anti-solvant ou eau ajouté pour précipiter ou récupérer le produit (nature, volume)**<br/>`antisolvent` | mL | add | Dans la variante sans calcination, l'ajout d'eau ou d'éthanol à un oxyde dissous dans le DES fait reprécipiter des nanostructures dont la forme dépend de l'anti-solvant ; c'est aussi l'étape qui sépare le produit du DES. | R8 |
| **Lavage du produit (solvants, nombre de cycles) pour retirer le DES ou le liquide ionique**<br/>`wash_solvent` |  | wash | Le DES et les chlorures résiduels restent adsorbés et faussent l'analyse élémentaire et la surface spécifique ; un lavage à l'eau puis à l'éthanol est le plus courant. Dans les synthèses ionothermales, le liquide ionique récupéré peut être recyclé. | R9, R5 |

## Résultats à relever sur le produit

- Rendement et masse obtenue (échelle de la préparation) `yield` (%)

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **R1** : Article fondateur des solvants eutectiques profonds : mélange d'urée et de sels d'ammonium quaternaire liquide à l'ambiante, diagramme de fusion, propriétés de solvant.
- **R2** : Revue de référence (tient lieu de handbook) : classification des DES (types I à IV), propriétés physiques, solubilité des sels et des oxydes métalliques, applications au traitement des métaux et comme milieu de synthèse. Pas de handbook dédié trouvé.
- **R3** : Rôles multiples du DES en synthèse de nanomatériaux : gabarit supramoléculaire, source de métal ou de carbone, agent sacrificiel (libération d'ammoniac par l'urée), agent redox ; importance de régler ses propriétés physico-chimiques.
- **R4** : Diffusion totale des neutrons sur chlorure de choline/urée/eau : la structure change dès de faibles hydratations, persiste jusqu'à environ 42 % massique d'eau et disparaît vers 51 % ; les auteurs demandent que la teneur en eau soit toujours déclarée.
- **R5** : Article fondateur de la synthèse ionothermale : un liquide ionique imidazolium sert de solvant et de gabarit pour quatre charpentes aluminophosphates selon les conditions, à pression ambiante, et un eutectique chlorure de choline/urée donne une nouvelle charpente ; recyclage du liquide ionique.
- **R6** : Des oxydes simples dissous dans des DES naturels donnent des ferrites spinelles MFe2O4 après calcination à basse température ; le choix du DES (chlorure de choline/acide maléique le meilleur) décide de la pureté de phase ; décomposition des mélanges sous air en une étape principale en TGA.
- **R7** : Protocole détaillé : DES chlorure de choline/acide malonique 1:1 (fusion vers 10 °C), dissolution de Mn2O3 et de chlorures à 70 °C, calcination en creuset ouvert sous air à 200–400 °C pour chasser NH3, 7 g de solution dans un creuset de 30 mL ; pérovskites La pures à l'échelle du gramme.
- **R8** : Revue des DES naturels pour la synthèse de nanoparticules métalliques et d'oxydes : classification, propriétés utiles, voie anti-solvant (ZnO dissous dans chlorure de choline/urée puis reprécipité par l'eau ou l'éthanol). Auteurs et année à relever depuis le PC.
- **R9** : Revue en accès libre sur la dissolution et la synthèse d'oxydes métalliques en liquides ioniques et DES (exemples ionothermaux à 170–280 °C, calcinations ultérieures), et sur la nécessité de séparer le produit du milieu ionique.

</details>
