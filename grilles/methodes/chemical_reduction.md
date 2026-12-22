<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/chemical_reduction.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/chemical_reduction.md">Español</a></p>

# Réduction chimique en solution (nanoparticules métalliques)

`chemical_reduction` · [Retour aux grilles de méthode](README.md)

> Un réducteur transforme un sel métallique en nanoparticules de métal, avec un stabilisant qui limite leur taille.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 13 recommandés |
| **Sources** | 10, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | J. Turkevich, P. C. Stevenson, J. Hillier, A study of the nucleation and growth processes in the synthesis of colloidal gold, Discussions of the Faraday Society 11, 55–75, 1951. | article fondateur | [DOI](https://doi.org/10.1039/DF9511100055) | pas encore |
| R2 | G. Frens, Controlled nucleation for the regulation of the particle size in monodisperse gold suspensions, Nature Physical Science 241, 20–22, 1973. | article fondateur | [DOI](https://doi.org/10.1038/physci241020a0) | pas encore |
| R3 | M. Brust, M. Walker, D. Bethell, D. J. Schiffrin, R. Whyman, Synthesis of thiol-derivatised gold nanoparticles in a two-phase liquid–liquid system, Journal of the Chemical Society, Chemical Communications, 801–802, 1994. | article fondateur | [DOI](https://doi.org/10.1039/C39940000801) | pas encore |
| R4 | J. Kimling, M. Maier, B. Okenve, V. Kotaidis, H. Ballot, A. Plech, Turkevich method for gold nanoparticle synthesis revisited, The Journal of Physical Chemistry B 110(32), 15700–15707, 2006. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/jp061667w) | pas encore |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | revue | [DOI](https://doi.org/10.1002/anie.200802248) | pas encore |
| R6 | F. Fiévet, S. Ammar-Merah, R. Brayner, F. Chau, M. Giraud, F. Mammeri, J. Peron, J.-Y. Piquemal, L. Sicard, G. Viau, The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | revue | [DOI](https://doi.org/10.1039/C7CS00777A) | pas encore |
| R7 | J. Polte, Fundamental growth principles of colloidal metal nanoparticles – a new perspective, CrystEngComm 17, 6809–6830, 2015. | revue | [DOI](https://doi.org/10.1039/C5CE01014D) | pas encore |
| R8 | N. G. Bastús, J. Comenge, V. Puntes, Kinetically controlled seeded growth synthesis of citrate-stabilized gold nanoparticles of up to 200 nm: size focusing versus Ostwald ripening, Langmuir 27(17), 11098–11105, 2011. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/la201938u) | pas encore |
| R9 | Y. Sun, Y. Xia, Shape-controlled synthesis of gold and silver nanoparticles, Science 298(5601), 2176, 2002. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1126/science.1077229) | pas encore |
| R10 | J. S. Correa et al., Are we facing a reproducibility crises in materials synthesis? A systematic review of Turkevich AuNP synthesis and CVD MoS2 growth, prépublication arXiv:2607.14849, 2026. | revue | [lien](https://arxiv.org/abs/2607.14849) | pas encore |

## Explication

Réduction d'un sel ou complexe métallique (Au, Ag, Pt, Pd, Cu, Ni, alliages) en solution par un réducteur chimique (citrate, borohydrure, ascorbate, hydrazine, polyol, amine) en présence d'un stabilisant qui limite la croissance et l'agrégation. La taille et la forme résultent du rapport entre vitesse de réduction et vitesse de croissance, de l'adsorption sélective du stabilisant sur certaines faces et de la stabilité colloïdale des germes. Méthodes types : Turkevich-Frens (citrate, eau bouillante), Brust-Schiffrin (NaBH4, biphasique eau-toluène, thiol), polyol (éthylène glycol chaud, PVP), croissance sur germes ; de 0 °C à environ 200 °C, pression atmosphérique.

**Ce que la grille couvre.** Inclus : réduction en phase aqueuse, organique ou biphasique, procédé polyol en récipient ouvert, croissance sur germes (seeded growth) et dépôt de nanoparticules métalliques sur un support par réduction in situ. Exclus : réducteur d'origine biologique, extrait de plante ou de micro-organisme (green_synthesis), réduction en autoclave fermé (solvothermal), décomposition thermique de carbonyles ou d'organométalliques (thermal_decomposition), injection à chaud de nanocristaux (hot_injection), réduction de l'oxyde de graphène seule (graphite_oxidation ou post_synthetic_modification), réduction sous gaz à haute température (thermal_treatment). La réduction sous ultrasons associe sonochemical.

**Étapes habituelles** : `dissolve`, puis `heat`, puis `add`, puis `react`, puis `cool`, puis `centrifuge`, puis `wash`, puis `disperse`, puis `store`.

## Paramètres

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseur métallique (HAuCl4·3H2O, AgNO3, H2PtCl6, K2PdCl4…)**<br/>`precursor_identity` |  | dissolve | Le potentiel de réduction et la cinétique dépendent du complexe de départ : AuCl4⁻ s'hydrolyse en AuCl3(OH)⁻ et en espèces moins réactives quand le pH monte, les chlorures de palladium et de platine se réduisent bien plus lentement que AgNO3. Le contre-ion (Cl⁻, NO3⁻) s'adsorbe sur certaines faces et intervient dans le contrôle de forme (attaque oxydante par Cl⁻/O2 en polyol). L'hydratation de HAuCl4 (hygroscopique) fausse la masse pesée si elle n'est pas donnée. | R5, R6 |
| **Concentration du précurseur métallique**<br/>`molar_concentration` | mmol/L | dissolve | La concentration en métal fixe le nombre de germes et la quantité disponible pour la croissance : en méthode citrate, les protocoles classiques travaillent vers 0,25 mmol/L de HAuCl4, et l'augmenter sans changer le reste donne des particules plus grosses ou polydisperses. En croissance sur germes, c'est le rapport précurseur/germes qui fixe la taille finale. Souvent donnée en masse et volume séparés. | R2, R4, R8 |
| **Solvant ou système de phases (eau, polyol, eau-toluène)**<br/>`solvent` |  | dissolve | Le solvant peut être lui-même le réducteur (éthylène glycol, qui s'oxyde en glycolaldéhyde à chaud) et fixe la température maximale ; en Brust-Schiffrin, la réduction a lieu à l'interface d'un système biphasique et les particules finissent dans la phase organique. La qualité de l'eau (ultrapure, résistivité) compte pour l'or et l'argent. Le type d'eau est souvent omis. | R3, R6 |
| **Réducteur (nature)**<br/>`reducing_agent` |  | add | Un réducteur fort (NaBH4) donne une nucléation rapide et de petites particules de 1–5 nm, un réducteur faible (citrate, ascorbate à pH acide, polyol) une croissance plus lente et des tailles de 10 à 100 nm ou des formes contrôlées. Le citrate est à la fois réducteur, stabilisant et tampon de pH dans la méthode de Turkevich. La nature du réducteur est presque toujours donnée. | R1, R5, R7 |
| **Rapport molaire réducteur / métal**<br/>`molar_ratio_reducer_metal` | mol/mol | add | Dans la méthode citrate, faire varier le rapport citrate/or est le levier historique du contrôle de taille (environ 15 à 150 nm), avec des particules plus polydisperses aux faibles rapports ; une étude systématique a cartographié ce domaine de 9 à 120 nm. Avec NaBH4, un excès est nécessaire car le borohydrure s'hydrolyse dans l'eau. Ce rapport se calcule si les deux quantités sont données. | R2, R4 |
| **Stabilisant ou agent de forme (citrate, PVP, thiol, CTAB, oléylamine)**<br/>`capping_agent` |  | add | Le stabilisant empêche l'agrégation et, par adsorption sélective sur certaines faces, oriente la forme (PVP sur les faces {100} de l'argent, CTAB pour les bâtonnets d'or). Il reste à la surface du produit et conditionne la dispersibilité, l'activité catalytique et la toxicité. Pour un polymère, la masse molaire fait partie de son identité. | R3, R5, R9 |
| **Rapport molaire stabilisant / métal**<br/>`molar_ratio_capping_metal` | mol/mol | add | Le rapport PVP/AgNO3 décide en procédé polyol entre cubes, fils et particules multimaclées ; en Brust-Schiffrin, le rapport thiol/or fixe la taille (plus de thiol, plus petites particules). Pour un polymère, le rapport s'exprime en unités de répétition, ce qu'il faut préciser. | R3, R9, R6 |
| **Ordre d'ajout (réducteur dans le sel chaud, ou inverse)**<br/>`addition_order` |  | add | Ajouter l'or au citrate bouillant (méthode dite inverse) au lieu du citrate à l'or change le pH vu par l'or au moment de la nucléation et, selon les travaux qui l'emploient, la taille et la polydispersité ; de même, en polyol, l'ordre d'ajout du PVP et du sel métallique change la nucléation. L'ordre est souvent implicite. | R4, R7 |
| **Mode d'ajout (en une fois, rapide, goutte à goutte, pousse-seringue)**<br/>`addition_mode` |  | add | Un ajout rapide en une fois sépare nucléation et croissance et donne une distribution étroite ; un ajout lent du précurseur (pousse-seringue en polyol) maintient une faible concentration et favorise la croissance anisotrope (fils, cubes). Le mode est souvent qualitatif (« rapidly ») ; le débit chiffré est rare. | R5, R6 |
| **pH du milieu de réduction**<br/>`ph` |  | react | Le pH change la spéciation de l'or (AuCl4⁻ réactif à pH acide, complexes hydroxylés moins réactifs au-dessus de pH 6–7), le pouvoir réducteur de l'ascorbate et du citrate, et la charge des particules. Dans la méthode citrate, il est fixé par la quantité de citrate et explique une part de l'effet du rapport citrate/or ; en croissance sur germes, il est réglé pour éviter la nucléation secondaire. Rarement mesuré. | R8, R4, R7 |
| **Température de réduction**<br/>`temperature` | °C | react | La température fixe la vitesse de réduction : la méthode citrate exige l'ébullition (environ 100 °C), le procédé polyol 140–200 °C, la réduction par NaBH4 se fait souvent à 0 °C ou à l'ambiante. Quelques degrés de moins changent le nombre de germes et la taille. La mesure (dans le liquide ou consigne de la plaque) est rarement précisée. | R1, R4, R6 |
| **Durée de réaction après ajout**<br/>`duration` | min | react | La réduction et la croissance se poursuivent après le virage de couleur ; un arrêt trop tôt laisse du précurseur, un chauffage prolongé fait mûrir ou agréger les particules et, en polyol, transforme des germes multimaclés. Les articles donnent parfois seulement le critère visuel (« jusqu'à couleur rouge vin »), à noter tel quel. | R1, R6 |

### Recommandés (13)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nettoyage de la verrerie (eau régale, piranha, rinçage)**<br/>`glassware_cleaning` |  | dissolve | Des traces métalliques ou organiques sur la verrerie servent de germes hétérogènes et changent la taille et la polydispersité des colloïdes d'or et d'argent ; les protocoles de référence lavent à l'eau régale puis à l'eau ultrapure. La variabilité d'un lot à l'autre de la méthode de Turkevich est attribuée en partie à ces facteurs non contrôlés. Rarement décrit dans les articles. | R4, R10 |
| **Pureté, fournisseur et lot des réactifs**<br/>`reagent_purity` | % | dissolve | Des impuretés à l'état de traces changent la forme : des ions iodure ou argent dans le tensioactif ou des traces de fer dans l'éthylène glycol modifient la croissance anisotrope ; la qualité du PVP (masse molaire) et l'âge de l'éthylène glycol changent la cinétique du procédé polyol. Le fournisseur est souvent donné sans grade ni masse molaire du polymère. | R5, R6 |
| **Préparation de la solution de réducteur (fraîche, glacée, concentration, âge)**<br/>`reducer_solution_preparation` |  | add | NaBH4 se décompose dans l'eau en quelques minutes à l'ambiante ; les protocoles imposent une solution fraîche et glacée, sans quoi la quantité de réducteur actif est inconnue. L'ascorbate s'oxyde à l'air, le citrate en solution peut être contaminé. Cette information est souvent présente sous forme d'adjectif (« freshly prepared, ice-cold ») et doit être relevée. | R3, R5 |
| **Agent de transfert de phase (TOAB) et quantité**<br/>`phase_transfer_agent` |  | add | Dans la méthode de Brust-Schiffrin, le bromure de tétraoctylammonium transfère AuCl4⁻ dans le toluène avant réduction ; sa quantité et sa purification ultérieure changent la taille et la pureté (il reste partiellement adsorbé). Sans objet pour les voies monophasiques ; essentiel pour les voies biphasiques. | R3 |
| **Croissance sur germes : nature, quantité et âge des germes**<br/>`seed_to_precursor_ratio` | mol/mol | add | En croissance sur germes, le rapport précurseur/germes fixe la taille finale et l'âge de la solution de germes (minutes à heures) change leur réactivité ; la température, le rapport et le pH sont réglés pour éviter une nucléation secondaire. Sans objet en synthèse en une étape ; essentiel en croissance sur germes. | R8, R5 |
| **Débit d'ajout**<br/>`addition_rate` | mL/min | add | En procédé polyol, le débit d'injection du sel et du stabilisant fixe la concentration instantanée en atomes et donc le mode de croissance ; en croissance sur germes, il évite la nucléation secondaire. Donné seulement quand un pousse-seringue est employé. | R5, R8 |
| **Chauffage et préchauffage du milieu (montée, durée de préchauffage du polyol)**<br/>`heating_rate` | °C/min | heat | En procédé polyol, la durée de préchauffage de l'éthylène glycol avant ajout fixe la quantité de glycolaldéhyde formé, donc le pouvoir réducteur ; le gradient de température local et le mode de chauffage (bain d'huile, plaque, manteau) expliquent une partie de la variabilité de la méthode citrate. Presque jamais donné. | R6, R4 |
| **Vitesse d'agitation**<br/>`stirring_speed` | rpm | react | L'efficacité du mélange au moment de l'ajout du réducteur crée ou non des gradients locaux de concentration ; elle est citée parmi les causes de variabilité de la méthode de Turkevich. En système biphasique, l'agitation fixe la surface d'échange entre phases. Valeur souvent absente. | R4, R3 |
| **Atmosphère (air, N2, Ar) et exposition à la lumière**<br/>`atmosphere` |  | react | L'oxygène dissous, avec les chlorures, attaque les germes maclés en procédé polyol et change la forme ; le cuivre et le nickel métalliques s'oxydent à l'air pendant la synthèse et le lavage. Les sels et colloïdes d'argent sont photosensibles : un travail à l'abri de la lumière est parfois requis. Rarement précisé quand la réaction se fait à l'air. | R5, R6 |
| **Arrêt de la réaction (refroidissement à l'air, bain de glace)**<br/>`cooling` |  | cool | Un refroidissement rapide fige la taille et la forme, un refroidissement lent prolonge la croissance et le mûrissement ; en polyol, la trempe dans un bain froid sert à arrêter la croissance anisotrope à un stade donné. Souvent cité (« laissé refroidir »), sans vitesse. | R6 |
| **Purification : vitesse (ou accélération) et durée de centrifugation**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugation trie par taille et par forme (elle sert d'ailleurs à séparer fils et particules en polyol) et retire l'excès de stabilisant ; trop forte, elle agrège irréversiblement des particules mal stabilisées. L'accélération en g est plus transposable que la vitesse en tr/min, qui dépend du rotor. | R6, R9 |
| **Solvant et nombre de lavages**<br/>`wash_solvent` |  | wash | Le lavage retire le réducteur et le stabilisant en excès (PVP, CTAB, TOAB) qui changent l'activité de surface, la toxicité et les spectres ; un lavage trop poussé déstabilise le colloïde. Pour le polyol, l'acétone ou l'éthanol font précipiter les particules couvertes de PVP. Le nombre de lavages manque souvent. | R3, R6 |
| **Conservation du colloïde (température, lumière, durée avant usage)**<br/>`storage_conditions` |  | store | Les colloïdes d'argent et de cuivre s'oxydent et s'agrègent au stockage, ceux d'or stabilisés par le citrate évoluent lentement ; la conservation à 4 °C et à l'obscurité et l'âge au moment des mesures conditionnent les propriétés rapportées. Rarement donné. | R7 |

## Résultats à relever sur le produit

- Rendement ou conversion du précurseur, concentration finale du colloïde `yield` (%)

<details>
<summary>Ce que chaque source apporte (10)</summary>

- **R1** : Article fondateur de la réduction de HAuCl4 par le citrate dans l'eau bouillante ; étude de la nucléation et de la croissance par microscopie électronique.
- **R2** : Montre que le rapport citrate/or règle le nombre de germes et donc la taille des colloïdes d'or ; base du paramètre rapport réducteur/métal.
- **R3** : Méthode biphasique eau-toluène (transfert de phase, NaBH4, thiol) donnant des particules d'or de 1–3 nm ; source pour l'agent de transfert de phase, le rapport thiol/or et le solvant.
- **R4** : Cartographie l'espace des conditions de la réduction par le citrate et l'ascorbate (tailles de 9 à 120 nm) ; cité pour la variabilité liée aux gradients de température et à l'efficacité du mélange.
- **R5** : Revue de référence sur la nucléation, la croissance et le contrôle de forme des nanocristaux métalliques : précurseur, réducteur, stabilisant, cinétique, attaque oxydante, impuretés. Fond de la grille.
- **R6** : Revue complète du procédé polyol par l'équipe qui l'a créé : rôle du polyol réducteur, de la température, du stabilisant, de l'ajout, de l'oxygène et des ions ; source pour les paramètres propres au polyol.
- **R7** : Revue en accès libre (CC BY) qui explique la taille finale par la stabilité colloïdale des germes plutôt que par la nucléation : justifie l'attention au pH, au réducteur et au stabilisant.
- **R8** : Croissance sur germes jusqu'à 200 nm : la température, le rapport précurseur/germes et le pH sont réglés pour empêcher la nucléation secondaire. Source pour la croissance sur germes et le pH.
- **R9** : Nanocubes d'argent par procédé polyol (éthylène glycol, PVP) ; le rapport molaire PVP/AgNO3 commande la forme et la taille.
- **R10** : Revue systématique de la reproductibilité de la méthode de Turkevich : peu d'articles évaluent la reproductibilité de la synthèse elle-même. Prépublication non relue par les pairs ; liste complète des auteurs non vue.

</details>
