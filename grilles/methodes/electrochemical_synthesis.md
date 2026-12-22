<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/electrochemical_synthesis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/electrochemical_synthesis.md">Español</a></p>

# Synthèse électrochimique (électrodépôt, anodisation, électrosynthèse)

`electrochemical_synthesis` · [Retour aux grilles de méthode](README.md)

> Un courant ou un potentiel fait croître le matériau sur une électrode (électrodépôt, anodisation).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 13 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | M. Paunovic, M. Schlesinger, Fundamentals of Electrochemical Deposition, 2e édition, John Wiley & Sons, 2006 (ISBN 978-0-471-71221-3). | livre de référence | [lien](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0471712213,descCd-authorInfo.html) | pas encore |
| R2 | G. H. A. Therese, P. V. Kamath, Electrochemical synthesis of metal oxides and hydroxides, Chemistry of Materials 12(5), 1195–1204, 2000. | revue | [DOI](https://doi.org/10.1021/cm990447a) | pas encore |
| R3 | I. Gurrappa, L. Binder, Electrodeposition of nanostructured coatings and their characterization — a review, Science and Technology of Advanced Materials 9(4), 043001, 2008. | revue | [DOI](https://doi.org/10.1088/1468-6996/9/4/043001) | pas encore |
| R4 | P. Roy, S. Berger, P. Schmuki, TiO2 nanotubes: synthesis and applications, Angewandte Chemie International Edition, 2011. | revue | [lien](https://www.sigmaaldrich.com/CZ/en/tech-docs/paper/473880) | pas encore |
| R5 | H. Masuda, K. Fukuda, Ordered metal nanohole arrays made by a two-step replication of honeycomb structures of anodic alumina, Science 268, 1466, 1995. | article fondateur | sans lien | pas encore |
| R6 | J. Heinze, B. A. Frontana-Uribe, S. Ludwigs, Electrochemistry of conducting polymers — persistent models and new concepts, Chemical Reviews 110(8), 4724–4771, 2010. | revue | [DOI](https://doi.org/10.1021/cr900226k) | pas encore |

## Explication

Formation d'un matériau par transfert d'électrons à une électrode sous potentiel ou courant imposé : réduction cathodique de cations en métal ou alliage (électrodépôt), précipitation d'un hydroxyde ou d'un oxyde par génération électrochimique de base à la cathode (réduction des nitrates, de l'eau ou de O2), oxydation anodique d'un métal en oxyde compact ou poreux (anodisation de l'aluminium ou du titane), dépôt anodique d'oxydes, électropolymérisation. La quantité formée suit la loi de Faraday au rendement près ; la morphologie dépend du surpotentiel, de la densité de courant, du transport de matière et de la chimie du bain. Domaine usuel : 0–90 °C, pression atmosphérique, électrolytes aqueux, organiques ou liquides ioniques.

**Ce que la grille couvre.** Inclus : électrodépôt potentiostatique, galvanostatique, pulsé ou par voltampérométrie cyclique ; électrogénération de base ; anodisation en une ou deux étapes ; électropolymérisation (pyrrole, aniline, EDOT) sur électrode ; électrosynthèse en solution (particules formées par dissolution anodique). Exclus : dépôt sans courant par réduction chimique (chemical_reduction ou chemical_bath_deposition), dépôt électrophorétique de particules déjà formées (à signaler, voir journal), activation ou cyclage d'une électrode déjà formée avant mesure (action electrochemical_conditioning), polymérisation chimique oxydante (polymerization), recuit ultérieur (action anneal, méthode thermal_treatment), fabrication de l'électrode de test (device_fabrication).

**Étapes habituelles** : `polish`, puis `etch`, puis `wash`, puis `dissolve`, puis `degas`, puis `electrodeposit`, puis `dry`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Configuration de la cellule (2 ou 3 électrodes, compartiment séparé ou non, volume)**<br/>`cell_configuration` |  | electrodeposit | En montage à trois électrodes, le potentiel de l'électrode de travail est connu ; en montage à deux électrodes (anodisation, électrodépôt galvanostatique), seule la tension totale l'est, qui inclut la chute ohmique et le potentiel de la contre-électrode. Un compartiment séparé évite que les produits de la contre-électrode (O2, Cl2, protons) contaminent le dépôt. Les articles omettent souvent le nombre d'électrodes en anodisation. | R1, R2 |
| **Électrode de travail ou substrat (nature, état cristallin, épaisseur)**<br/>`substrate` |  | electrodeposit | La nature du substrat fixe la nucléation (surtension de nucléation, épitaxie, adhérence) et, en anodisation, c'est le métal lui-même qui est converti : la pureté de l'aluminium ou du titane (99,99 % contre alliage) change l'ordre des pores et la composition de l'oxyde. Le substrat est presque toujours nommé, sa pureté moins souvent. | R1, R5, R4 |
| **Surface géométrique exposée de l'électrode de travail**<br/>`electrode_area` | cm² | electrodeposit | Sans surface, un courant imposé ne se convertit pas en densité de courant, qui est la grandeur qui gouverne la morphologie, et une masse déposée ne se convertit pas en charge surfacique. La partie masquée (ruban, résine) doit être exclue. Souvent absente quand l'auteur donne un courant en mA. | R1, R3 |
| **Préparation de surface (polissage, dégraissage, décapage, électropolissage, activation)**<br/>`substrate_cleaning` |  | polish | Une couche d'oxyde natif ou une contamination organique bloque la nucléation, donne un dépôt non adhérent ou des îlots ; en anodisation de l'aluminium, l'électropolissage préalable conditionne l'ordre des pores. Les étapes (papier SiC, pâte diamant, acétone, HCl dilué, électropolissage dans HClO4/éthanol) sont souvent données mais sans durées ni concentrations. | R1, R5 |
| **Électrode de référence (nature, remplissage, pont)**<br/>`reference_electrode` |  | electrodeposit | Un potentiel imposé n'a de sens que rapporté à sa référence (ECS, Ag/AgCl dans KCl 3 mol/L ou saturé, ERH) ; deux références Ag/AgCl de remplissages différents diffèrent de plusieurs dizaines de millivolts, assez pour changer la composition d'un alliage ou la phase d'un oxyde. Sans objet en mode galvanostatique à deux électrodes. | R1, R2 |
| **Composition du bain (sels, concentrations, électrolyte support, complexants)**<br/>`electrolyte_composition` | mol/L | dissolve | La concentration en ions électroactifs fixe le courant limite de diffusion et la vitesse de dépôt ; les complexants (citrate, ammoniaque, cyanure) rapprochent les potentiels de dépôt de deux métaux et rendent possibles les alliages ; l'électrolyte support assure la conductivité. Pour l'électrogénération de base, la concentration en nitrate commande la vitesse de production d'OH⁻. Les concentrations sont en général données, l'électrolyte support moins souvent. | R1, R2, R3 |
| **pH du bain**<br/>`ph` |  | dissolve | Le pH fixe la spéciation des cations, la concurrence du dégagement d'hydrogène (donc le rendement faradique) et, près de la cathode, la précipitation d'hydroxydes inclus dans un dépôt métallique ; en électrogénération de base, c'est la montée locale du pH qui forme l'hydroxyde. Le pH dérive pendant un dépôt long sans tampon ; sa valeur initiale est souvent seule donnée. | R1, R2 |
| **Température du bain**<br/>`temperature` | °C | electrodeposit | La température accélère la diffusion et les cinétiques de transfert, change la conductivité et la solubilité ; en anodisation de l'aluminium, une température plus élevée accélère la dissolution de l'oxyde et élargit les pores, d'où le travail à 0–10 °C pour les films ordonnés. Souvent donnée comme « ambiante ». | R1, R5 |
| **Mode de commande (potentiostatique, galvanostatique, pulsé, voltampérométrie cyclique, tension constante)**<br/>`electrical_control_mode` |  | electrodeposit | À potentiel imposé, le courant décroît à mesure que le dépôt change la surface ; à courant imposé, le potentiel dérive et peut atteindre la réduction d'autres espèces ; en courant pulsé, les temps d'arrêt laissent la couche de diffusion se reconstituer et favorisent des grains fins. Le mode change donc la composition et la microstructure à charge égale. Il est en général déductible du texte. | R1, R3 |
| **Potentiel, tension, courant ou densité de courant imposés (avec la référence)**<br/>`potential_current` | V ou mA/cm² | electrodeposit | Le surpotentiel ou la densité de courant fixent le rapport entre nucléation et croissance (fort surpotentiel : nombreux germes, grains fins ; faible : gros cristaux), la composition des alliages et des oxydes ; en anodisation, la tension fixe la distance entre pores de l'alumine, qui lui est à peu près proportionnelle, ou le diamètre des nanotubes de TiO2. La valeur est presque toujours donnée, la référence moins souvent. | R1, R3, R4, R5 |
| **Durée du dépôt ou de l'anodisation (ou nombre de cycles)**<br/>`duration` | min | electrodeposit | La durée fixe, avec le courant, la charge passée et donc l'épaisseur ou la masse du dépôt ; en anodisation, elle fixe la longueur des pores ou des tubes jusqu'à l'équilibre entre croissance et dissolution chimique. Presque toujours donnée. | R1, R4 |

### Recommandés (13)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Contre-électrode (nature, surface)**<br/>`counter_electrode` |  | electrodeposit | Une contre-électrode soluble (anode du métal déposé) maintient la concentration du bain, une contre-électrode inerte (Pt, graphite) y produit O2 ou Cl2 et acidifie la solution ; une contre-électrode trop petite limite le courant et déforme la distribution de potentiel. Le terme existe comme réglage de mesure dans le vocabulaire, pas comme paramètre de synthèse. | R1 |
| **Additifs du bain (brillanteur, niveleur, tensioactif, fluorure, eau en milieu organique)**<br/>`bath_additive` |  | dissolve | Les additifs organiques (saccharine, thiourée) s'adsorbent et affinent le grain des dépôts métalliques jusqu'à l'échelle nanométrique ; en anodisation du titane, la teneur en fluorure et en eau d'un électrolyte à l'éthylène glycol décide de la formation de nanotubes, de leur diamètre et de leur longueur. Essentiel quand présent ; la teneur en eau est souvent omise. | R3, R4 |
| **Paramètres de pulsation (durées de marche et d'arrêt, rapport cyclique, courant de crête)**<br/>`pulse_parameters` | ms | electrodeposit | En électrodépôt pulsé, la durée de marche fixe la densité de courant de crête et la nucléation, la durée d'arrêt la relaxation de la couche de diffusion ; le rapport cyclique décide de la densité de courant moyenne. La taille de grain des dépôts nanocristallins en dépend. Sans objet en courant continu. | R3 |
| **Vitesse de balayage ou de montée en tension (dépôt par voltampérométrie, rampe d'anodisation)**<br/>`potential_sweep_rate` | mV/s | electrodeposit | Pour un dépôt par voltampérométrie cyclique ou une électropolymérisation, la vitesse de balayage et le nombre de cycles fixent la quantité déposée et sa structure ; en anodisation, une rampe de tension au démarrage évite le claquage diélectrique et la croissance désordonnée. Souvent donnée pour la voltampérométrie, rarement pour l'anodisation. | R6, R4 |
| **Charge passée par unité de surface**<br/>`charge_density` | C/cm² | electrodeposit | La charge surfacique, lue sur le coulomètre ou intégrée du chronoampérogramme, est la mesure la plus directe de la quantité déposée en mode potentiostatique, où le courant varie ; avec la loi de Faraday et le rendement faradique, elle donne la masse et l'épaisseur. Rarement donnée, alors que certains auteurs arrêtent le dépôt à charge fixe. | R1 |
| **Hydrodynamique (agitation, électrode tournante, circulation) ou bain immobile**<br/>`stirring_speed` | rpm | electrodeposit | L'agitation amincit la couche de diffusion et relève le courant limite, ce qui change la morphologie (dendrites en régime de diffusion pure, dépôts compacts sous agitation) et la composition des alliages ; elle évacue les bulles d'hydrogène qui créent des piqûres. Un bain immobile est souvent sous-entendu sans être dit. | R1 |
| **Désaération du bain (N2, Ar) ou travail à l'air**<br/>`atmosphere` |  | degas | L'oxygène dissous se réduit à la cathode en concurrence avec le dépôt, élève le pH local et oxyde les métaux non nobles ; en électrogénération de base, sa réduction peut au contraire servir de source d'OH⁻. Le dégazage (durée, gaz) est rarement indiqué. | R2, R1 |
| **Distance entre électrodes**<br/>`distance` | cm | electrodeposit | La distance fixe la résistance de l'électrolyte entre électrodes, donc la chute ohmique en montage à deux électrodes et l'uniformité du dépôt ; en anodisation à tension constante, elle change la tension réellement vue par l'interface. Souvent absente. | R1 |
| **Anodisation en deux étapes : retrait de la première couche (solution, température, durée)**<br/>`first_layer_removal` |  | etch | Dans l'anodisation en deux étapes, la première couche d'alumine est dissoute (par exemple dans un mélange H3PO4/CrO3 à chaud) pour laisser une empreinte ordonnée qui guide la seconde anodisation : c'est ce qui donne les réseaux de pores hexagonaux réguliers. Sans objet en une étape ; essentiel pour reproduire un réseau ordonné. | R5 |
| **Rendement faradique ou masse déposée mesurée**<br/>`faradaic_efficiency` | % | electrodeposit | Le rendement faradique (masse pesée sur masse calculée par la loi de Faraday) dit quelle part de la charge a servi au dépôt et quelle part au dégagement d'hydrogène ou à des réactions parasites ; sans lui, la charge ne donne pas l'épaisseur. Il est rarement mesuré. | R1, R2 |
| **Rinçage après dépôt**<br/>`wash_solvent` |  | wash | Un rinçage immédiat à l'eau déionisée retire l'électrolyte qui sinon cristallise ou attaque le dépôt au séchage ; les films d'hydroxyde ou de polymère fragiles peuvent se décoller sous un rinçage vigoureux. Souvent mentionné sans détail. | R2 |
| **Température de séchage du dépôt**<br/>`temperature` | °C | dry | Les hydroxydes électrodéposés perdent de l'eau et les oxydes amorphes peuvent cristalliser au séchage ; un séchage sous azote limite l'oxydation des dépôts métalliques. Un recuit ultérieur à plus haute température relève de l'action anneal. | R2 |
| **Masse déposée par unité de surface (ou épaisseur)**<br/>`areal_density` | mg/cm² | electrodeposit | La masse surfacique (pesée avant et après) ou l'épaisseur mesurée caractérise le produit et sert à normaliser les performances (capacité spécifique, activité catalytique) ; elle est indispensable pour transposer un dépôt à une autre surface. Souvent donnée dans la partie électrochimie plutôt que dans la synthèse. | R1 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Ouvrage de référence de l'électrodépôt : cellule et électrodes, cinétique de nucléation et de croissance, transport de matière, loi de Faraday, additifs, alliages. Fond de la grille ; contenu non consulté au-delà des notices.
- **R2** : Revue de l'électrosynthèse d'oxydes et d'hydroxydes : électrogénération de base, oxydation anodique, synthèse en courant alternatif. Source pour le pH, le bain et l'atmosphère.
- **R3** : Revue en accès libre des dépôts nanostructurés : rôle de la densité de courant, du courant pulsé et des additifs sur la taille de grain.
- **R4** : Revue de l'anodisation du titane en nanotubes de TiO2 (électrolyte fluoré, tension, durée) ; source pour les paramètres d'anodisation. DOI, volume et pages non vus.
- **R5** : Article fondateur de l'anodisation en deux étapes de l'aluminium donnant des réseaux de pores ordonnés ; source pour le retrait de la première couche. DOI non vu.
- **R6** : Revue de l'électrochimie des polymères conducteurs, dont l'électropolymérisation ; source pour la vitesse de balayage et le nombre de cycles. Seule la notice a été vue.

</details>
