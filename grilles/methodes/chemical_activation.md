<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/chemical_activation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/chemical_activation.md">Español</a></p>

# Activation chimique (KOH, NaOH, K2CO3, ZnCl2, H3PO4) et physique (CO2, vapeur) des carbones

`chemical_activation` · [Retour aux grilles de méthode](README.md)

> Un agent comme KOH ou ZnCl2 creuse des pores dans un carbone pendant le chauffage.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 5 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Marsh H., Rodríguez-Reinoso F., Activated Carbon, Elsevier, 2006. | livre de référence | [DOI](https://doi.org/10.1016/B978-0-08-044463-5.X5013-4) | pas encore |
| R2 | Wang J., Kaskel S., KOH activation of carbon-based materials for energy storage, Journal of Materials Chemistry 22 (2012) 23710–23725. | revue | [DOI](https://doi.org/10.1039/c2jm34066f) | pas encore |
| R3 | Lillo-Ródenas M. A., Cazorla-Amorós D., Linares-Solano A., Understanding chemical reactions between carbons and NaOH and KOH: an insight into the chemical activation mechanism, Carbon 41 (2003) 267–275. | article fondateur | [DOI](https://doi.org/10.1016/S0008-6223(02)00279-8) | pas encore |
| R4 | Lillo-Ródenas M. A., Juan-Juan J., Cazorla-Amorós D., Linares-Solano A., About reactions occurring during chemical activation with hydroxides, Carbon 42 (2004) 1371–1375. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.carbon.2004.01.008) | pas encore |
| R5 | Molina-Sabio M., Rodríguez-Reinoso F., Role of chemical activation in the development of carbon porosity, Colloids and Surfaces A 241 (2004) 15–25. | revue | sans lien | pas encore |
| R6 | Prauchner M. J., Rodríguez-Reinoso F., Chemical versus physical activation of coconut shell: a comparative study, Microporous and Mesoporous Materials 152 (2012). | article sur l'effet d'un paramètre | sans lien | pas encore |

## Explication

Un précurseur carboné (biomasse brute, charbon déjà carbonisé, polymère, nanotubes, graphène) est mélangé ou imprégné avec un agent activant puis chauffé sous gaz inerte : les hydroxydes et carbonates alcalins (KOH, NaOH, K2CO3, 600–900 °C) gazéifient le carbone en formant carbonates et métal alcalin qui s'intercale, ZnCl2 et H3PO4 (400–600 °C) déshydratent la biomasse et figent un squelette poreux. Après lavage, on obtient des carbones activés de 1000 à plus de 3000 m²/g, surtout microporeux. L'activation physique gazéifie partiellement un charbon par CO2 ou vapeur d'eau (800–950 °C) ; elle est incluse ici parce qu'elle répond à la même question (créer la porosité par consommation contrôlée du carbone).

**Ce que la grille couvre.** Inclus : activation en une étape (précurseur brut + agent) ou en deux étapes (carbonisation puis activation), mélange solide ou imprégnation par solution, activation physique au CO2 ou à la vapeur, activation combinée. Exclus ou à cumuler : la carbonisation préalable relève de pyrolysis_carbonization (à cumuler) ; l'activation de MOF au sens « départ du solvant des pores » n'est pas une activation chimique (étape `activate` d'une voie MOF) ; l'oxydation de surface par HNO3 relève de post_synthetic_modification. Proposition à trancher : le vocabulaire ne connaît pas `physical_activation` ; on la range ici plutôt que de créer une méthode à part.

**Étapes habituelles** : `pyrolyze`, puis `impregnate`, puis `mix`, puis `grind`, puis `dry`, puis `activate`, puis `cool`, puis `wash`, puis `etch`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseur carboné et son état (brut, charbon carbonisé à quelle température, nanocarbone)**<br/>`precursor_identity` |  | impregnate | Le même agent ne produit pas la même porosité sur une biomasse brute, sur un charbon déjà carbonisé ou sur un carbone très ordonné : Lillo-Ródenas et al. et les études sur nanotubes montrent que l'organisation structurale du précurseur règle sa réactivité vis-à-vis de KOH et NaOH. Pour une activation en deux étapes, la température de carbonisation préalable est indispensable (c'est une autre voie de l'article, à citer). | R3, R2, R4 |
| **Agent activant (KOH, NaOH, K2CO3, ZnCl2, H3PO4, CO2, vapeur d'eau) et sa forme (solide, solution, gaz)**<br/>`activating_agent` |  | impregnate | Les mécanismes diffèrent : KOH et NaOH gazéifient le carbone et intercalent le métal alcalin (porosité surtout microporeuse, surfaces jusqu'à ≈ 3000 m²/g) ; ZnCl2 et H3PO4 agissent par déshydratation et réticulation à plus basse température et donnent davantage de mésopores ; CO2 et la vapeur gazéifient lentement. Molina-Sabio et Rodríguez-Reinoso comparent ces agents sur un même précurseur. | R5, R1, R2 |
| **Rapport d'imprégnation (masse d'agent / masse de précurseur)**<br/>`mass_ratio_agent_precursor` | g/g | impregnate | C'est le levier principal de la porosité : pour KOH, des rapports de 1 à 6 font croître la surface et le volume microporeux puis élargissent les pores et font chuter le rendement ; pour H3PO4 et ZnCl2, le rapport règle la proportion de mésopores. Lillo-Ródenas et al. citent ce rapport en tête des variables. Il doit être donné sur une base claire (agent anhydre, précurseur sec ou carbonisé). | R4, R5, R2 |
| **Mode de mise en contact (mélange physique des solides, imprégnation par solution : concentration, durée, température)**<br/>`mixing_method` |  | impregnate | Un mélange physique de pastilles de KOH et de charbon, une imprégnation par solution suivie d'évaporation, ou une imprégnation de biomasse par H3PO4 pendant des heures à 85 °C ne mettent pas l'agent au même contact du carbone ; Lillo-Ródenas et al. identifient le mode de mélange comme une variable majeure de la porosité. Concentration et durée de l'imprégnation sont souvent omises. | R4, R5 |
| **Température d'activation**<br/>`temperature` | °C | activate | Pour KOH, les réactions produisant K2CO3 puis potassium métallique s'enchaînent entre ≈ 400 et 800 °C ; au-delà de 700 °C, le potassium s'intercale et élargit les pores. Chaque agent a sa fenêtre (H3PO4 vers 400–500 °C, ZnCl2 500–700 °C, CO2 et vapeur 800–950 °C). Quelques dizaines de degrés changent la distribution des pores et le rendement. | R3, R2, R1 |
| **Durée du palier d'activation**<br/>`duration` | h | activate | La durée fixe l'avancement de la gazéification : pour l'activation physique, la porosité suit le taux de consommation du carbone (burn-off), qui croît avec le temps ; pour KOH, des durées de 1 à 3 h sont usuelles et des durées plus longues élargissent les pores. L'audit v2 n'a vu aucune étape `activate` décrite, signe que l'action est sous-employée par les extracteurs. | R1, R2 |
| **Atmosphère (N2, Ar ; CO2 ou vapeur et leur pression partielle pour l'activation physique)**<br/>`atmosphere` |  | activate | En activation chimique, le gaz inerte évacue H2, CO et H2O produits et protège de l'oxydation ; en activation physique, la nature et la pression partielle de l'oxydant (CO2 pur, vapeur dans N2) fixent la vitesse de gazéification. L'atmosphère détermine donc à la fois le mécanisme et la sécurité. | R1, R6 |
| **Nacelle ou creuset (nickel, argent, acier inoxydable, alumine, quartz) et tube du four**<br/>`crucible_material` |  | activate | KOH et NaOH fondus attaquent l'alumine, la silice et le quartz : la nacelle se corrode, contamine le carbone en Al ou Si et le tube du four est endommagé ; on utilise du nickel, de l'argent ou de l'acier. Le potassium métallique formé réagit violemment avec l'eau et l'air au déchargement : le matériau du creuset et les précautions sont des données de reproductibilité et de sécurité, rarement fournies. | R2 |
| **Activation physique : taux de consommation du carbone (burn-off)**<br/>`burn_off` | % | activate | En activation au CO2 ou à la vapeur, la porosité est une fonction du burn-off : à faible taux, les micropores s'ouvrent ; au-delà de 50 % environ, ils s'élargissent et les parois se consomment. Marsh et Rodríguez-Reinoso l'utilisent comme variable de référence ; c'est le paramètre qui rend comparables des activations menées à des températures et durées différentes. | R1, R6 |
| **Lavage acide après activation (HCl ou autre : concentration, volume, durée, température)**<br/>`molar_concentration` | mol/L | etch | Les résidus (K2CO3, K2O, ZnO, polyphosphates) bouchent les pores, ajoutent de la masse inerte et faussent la surface massique ; le lavage acide (souvent HCl 1–2 mol/L) les dissout. Un lavage insuffisant laisse plusieurs pour-cent de cendres. Les conditions de ce lavage sont souvent résumées par « washed with HCl and water ». | R2, R1 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Séchage du mélange imprégné avant activation**<br/>`temperature` | °C | dry | L'eau résiduelle fait mousser le mélange KOH-carbone en début de chauffage et projette la charge ; un séchage incomplet change aussi la réaction initiale. La température et la durée de séchage sont rarement données. | R2 |
| **Vitesse de montée jusqu'à l'activation**<br/>`heating_rate` | °C/min | activate | La rampe règle la fusion de l'agent (KOH fond vers 360 °C) et sa répartition avant les réactions de gazéification, ainsi que la décomposition de la biomasse brute en activation en une étape. Souvent omise ou réduite à « 5 °C/min » sans palier intermédiaire. | R2, R4 |
| **Débit de gaz (inerte ou oxydant)**<br/>`gas_flow` | mL/min | activate | En activation physique, le débit d'oxydant règle la vitesse de gazéification et l'homogénéité dans le lit ; en activation chimique, il évacue les vapeurs de potassium et l'hydrogène. Pour l'activation physique, ce débit est en pratique essentiel. | R1, R6 |
| **Refroidissement sous inerte et déchargement**<br/>`cooling` |  | cool | Les carbones activés au KOH contiennent du potassium métallique ou intercalé et peuvent être pyrophoriques ; un déchargement chaud sous air brûle une partie du carbone et oxyde la surface. Refroidir sous inerte et passiver avant l'ouverture est une précaution à décrire. | R2 |
| **Critère de fin de lavage (pH du filtrat, conductivité, absence de chlorure)**<br/>`ph` |  | wash | Le lavage à l'eau jusqu'à pH neutre retire l'acide et les sels ; un critère explicite rend l'état final reproductible, en particulier pour les usages électrochimiques sensibles aux impuretés. Souvent donné de façon qualitative. | R2 |

## Résultats à relever sur le produit

- Rendement de l'activation (masse de carbone activé / masse de précurseur ou de charbon) `yield` (%)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Ouvrage de référence : chapitres sur l'activation thermique ou physique (CO2, vapeur, cinétique de gazéification) et chimique, caractérisation de la porosité. DOI relevé dans la bibliographie d'un article (d-nb.info) ; il désigne un chapitre de l'ouvrage, à vérifier.
- **R2** : Revue de l'activation par KOH : mécanismes, effets du rapport, de la température et du précurseur sur la porosité et la chimie de surface, procédés de mise en œuvre.
- **R3** : Article de référence sur le mécanisme de l'activation par les hydroxydes (réactions avec le carbone, rôle de la température). DOI relevé dans la bibliographie d'articles en accès libre.
- **R4** : Rappelle l'influence du rapport agent/charbon, du mode de mélange et de la nature du précurseur sur la porosité des carbones activés par hydroxydes.
- **R5** : Compare les agents d'activation chimique (ZnCl2, H3PO4, KOH) et l'effet du rapport d'imprégnation sur la distribution des pores. Référence relevée dans la bibliographie d'un article ; DOI non relevé.
- **R6** : Compare sur la coque de noix de coco l'activation physique au CO2 et chimique par H3PO4 ou ZnCl2 : pertes de masse plus faibles et proportion de mésopores plus élevée en activation chimique. Pages et DOI non relevés.

</details>
