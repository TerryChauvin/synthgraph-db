<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/exfoliation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/exfoliation.md">Español</a></p>

# Exfoliation de matériaux lamellaires (liquide, mécanique, électrochimique, par intercalation)

`exfoliation` · [Retour aux grilles de méthode](README.md)

> Un cristal en couches (graphite, MoS2) est séparé en feuillets très minces.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 17 essentiels, 5 recommandés |
| **Sources** | 10, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Nicolosi V., Chhowalla M., Kanatzidis M. G., Strano M. S., Coleman J. N., Liquid exfoliation of layered materials, Science 340, 1226419, 2013. | revue | sans lien | pas encore |
| R2 | Hernandez Y., Nicolosi V., Lotya M., Blighe F. M., Sun Z., De S., et al., Coleman J. N., High-yield production of graphene by liquid-phase exfoliation of graphite, Nature Nanotechnology 3(9), 563-568, 2008. | article fondateur | [DOI](https://doi.org/10.1038/nnano.2008.215) | pas encore |
| R3 | Coleman J. N., et al., Two-dimensional nanosheets produced by liquid exfoliation of layered materials, Science 331(6017), 568-571, 2011. | article fondateur | [DOI](https://doi.org/10.1126/science.1194975) | pas encore |
| R4 | Backes C., Szydłowska B. M., Harvey A., Yuan S., Vega-Mayoral V., Davies B. R., et al., Coleman J. N., Production of highly monolayer enriched dispersions of liquid-exfoliated nanosheets by liquid cascade centrifugation, ACS Nano 10(1), 1589-1601, 2016. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsnano.5b07228) | pas encore |
| R5 | Paton K. R., Varrla E., Backes C., Smith R. J., Khan U., O'Neill A., et al., Coleman J. N., Scalable production of large quantities of defect-free few-layer graphene by shear exfoliation in liquids, Nature Materials 13(6), 624-630, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/nmat3944) | pas encore |
| R6 | Novoselov K. S., Geim A. K., Morozov S. V., Jiang D., Zhang Y., Dubonos S. V., Grigorieva I. V., Firsov A. A., Electric field effect in atomically thin carbon films, Science 306(5696), 666-669, 2004. | article fondateur | [DOI](https://doi.org/10.1126/science.1102896) | pas encore |
| R7 | Eda G., Yamaguchi H., Voiry D., Fujita T., Chen M., Chhowalla M., Photoluminescence from chemically exfoliated MoS2, Nano Letters 11(12), 5111-5116, 2011. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nl201874w) | pas encore |
| R8 | Parvez K., Wu Z.-S., Li R., Liu X., Graf R., Feng X., Müllen K., Exfoliation of graphite into graphene in aqueous solutions of inorganic salts, Journal of the American Chemical Society 136(16), 6083-6091, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ja5017156) | pas encore |
| R9 | Backes C., Smith R. J., McEvoy N., et al., Coleman J. N., Edge and confinement effects allow in situ measurement of size and thickness of liquid-exfoliated nanosheets, Nature Communications 5, 4576, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/ncomms5576) | pas encore |
| R10 | Paredes J. I., Villar-Rodil S., Biomolecule-assisted exfoliation and dispersion of graphene and other two-dimensional materials: a review of recent progress and applications, Nanoscale 8(34), 15389-15413, 2016. | revue | [DOI](https://doi.org/10.1039/c6nr02039a) | pas encore |

## Explication

Un cristal lamellaire (graphite, MoS2, WS2, h-BN, MXènes, argiles, oxydes lamellaires, MOF ou COF lamellaires) est séparé en feuillets d'une à quelques couches en surmontant les interactions entre couches : par cisaillement ou cavitation dans un liquide dont l'énergie de surface est proche de celle du matériau (exfoliation liquide), par clivage au ruban adhésif (exfoliation mécanique), par insertion d'ions ou de molécules entre les couches suivie d'une dispersion (intercalation chimique ou électrochimique). Les dispersions obtenues sont polydisperses en épaisseur et en taille latérale et sont presque toujours triées par centrifugation. La méthode donne des feuillets sans défaut de plan basal (voie liquide) ou des feuillets fonctionnalisés ou de phase métastable (voies par intercalation, 1T-MoS2).

**Ce que la grille couvre.** Inclus : exfoliation liquide aux ultrasons (bain ou sonde) ou par cisaillement (mélangeur à rotor), dans un solvant ou dans l'eau avec tensioactif, polymère ou biomolécule ; tri par centrifugation en cascade ; exfoliation mécanique au ruban adhésif ; intercalation au n-butyllithium ou par d'autres ions suivie de dispersion dans l'eau ; exfoliation électrochimique anodique ou cathodique ; délamination des MXènes après gravure. Exclus : l'oxydation du graphite en oxyde de graphite (graphite_oxidation), même si l'exfoliation de l'oxyde suit, sauf si l'article décrit l'exfoliation comme étape distincte ; la gravure de la phase MAX en MXène relève d'une étape etch d'une voie propre ; la croissance de feuillets par CVD (chemical_vapor_deposition) ; l'exfoliation thermique par choc thermique d'un oxyde (thermal_treatment) ; l'exfoliation par plasma (plasma_synthesis).

**Étapes habituelles** : `disperse`, puis `intercalate`, puis `exfoliate`, puis `sonicate`, puis `centrifuge`, puis `wash`, puis `filter`, puis `dry`, puis `anneal`, puis `collect`.

## Paramètres

### Essentiels (17)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Matériau lamellaire de départ : nature, origine (naturel, synthétique), fournisseur, taille des cristallites, prétraitement**<br/>`layered_precursor` |  | disperse | La taille latérale des cristallites de départ borne celle des feuillets, et leur cristallinité, leur pureté et un éventuel prétraitement (graphite expansé, recuit) changent le rendement d'exfoliation. Deux poudres de MoS2 de fournisseurs différents ne donnent pas les mêmes dispersions. Les articles citent souvent le matériau sans granulométrie ni grade. | R1, R2, R5 |
| **Concentration initiale de matériau lamellaire dans le liquide**<br/>`mass_concentration` | mg/mL | disperse | La concentration initiale (souvent 5 à 100 mg/mL) fixe, avec l'énergie apportée, la concentration de feuillets obtenue et le rendement ; trop faible, peu de matière est exfoliée, trop forte, les particules s'écrantent mutuellement. En cisaillement, la vitesse de production croît avec la concentration initiale selon une loi d'échelle établie. Ne pas confondre avec la concentration finale de la dispersion, qui est un résultat. | R5, R2 |
| **Liquide d'exfoliation (NMP, DMF, IPA, eau, mélanges eau-alcool)**<br/>`solvent` |  | disperse | L'exfoliation liquide fonctionne quand l'énergie de surface du solvant (ou ses paramètres de solubilité de Hansen) est proche de celle du matériau, ce qui annule le coût énergétique de séparation des couches : NMP pour le graphène, solvants de paramètre de Hildebrand voisin de 21 MPa^1/2 pour MoO3. Des mélanges eau-alcool (10 à 30 % d'IPA ou de tert-butanol) peuvent remplacer les solvants toxiques. Le solvant résiduel adsorbé est difficile à retirer et modifie les propriétés mesurées. | R2, R3, R1 |
| **Tensioactif, polymère ou biomolécule stabilisant : nature et concentration**<br/>`dispersant` |  | disperse | En milieu aqueux, un tensioactif (cholate de sodium, SDS), un polymère ou une biomolécule (protéines, ADN, polysaccharides) s'adsorbe sur les feuillets et les stabilise par répulsion électrostatique ou stérique ; sa nature et sa concentration fixent la concentration de feuillets atteinte et restent en partie sur le produit. Les biomolécules sont de plus en plus utilisées pour des applications biomédicales. | R10, R1 |
| **Appareil d'ultrasons : bain ou sonde, fréquence, diamètre de la sonde, mode pulsé**<br/>`sonicator_type` |  | sonicate | Une sonde concentre l'énergie dans un petit volume et exfolie beaucoup plus vite qu'un bain, mais casse davantage les feuillets et peut libérer du titane ; dans un bain, l'énergie dépend de la position du flacon et du niveau d'eau. Le mode pulsé (cycles marche-arrêt) limite l'échauffement. Le seul terme « sonication » ne suffit pas. | R1, R2 |
| **Puissance ou amplitude des ultrasons**<br/>`power` | W ou % | sonicate | La puissance fixe l'intensité de la cavitation, donc la vitesse d'exfoliation et la fragmentation latérale des feuillets : plus de puissance donne plus de matière exfoliée mais des feuillets plus petits. Une amplitude en pourcentage n'a de sens qu'avec le modèle de l'appareil ; la puissance délivrée (calorimétrique) est la donnée transposable. Elle est absente de 25 des 30 étapes de sonication des extractions v2. | R1, R2 |
| **Durée de sonication ou de cisaillement**<br/>`duration` | h | sonicate | La concentration de feuillets exfoliés croît avec la durée, tandis que leur taille latérale diminue par fragmentation : la durée règle donc le compromis entre rendement et taille. Des durées de 1 à plusieurs dizaines d'heures sont courantes. | R1, R2, R4 |
| **Cisaillement : vitesse du rotor, diamètre du rotor, taux de cisaillement**<br/>`shear_rate` | tr/min, mm, s^-1 | exfoliate | En exfoliation par cisaillement, les feuillets ne se séparent qu'au-delà d'un taux de cisaillement local d'environ 10^4 s^-1, qui dépend de la vitesse et du diamètre du rotor ; la production suit des lois d'échelle en vitesse, durée, concentration et volume, ce qui permet de passer du laboratoire à des centaines de litres. Vitesse sans diamètre ne donne pas le cisaillement. | R5 |
| **Accélération de centrifugation (en g) de chaque étape de tri**<br/>`centrifuge_rcf` | g | centrifuge | La centrifugation fixe la taille et l'épaisseur des feuillets conservés : en cascade à vitesses croissantes, chaque fraction recueillie entre deux vitesses a une taille et une épaisseur moyennes distinctes, jusqu'à des dispersions enrichies à 75 % en monocouches de WS2. Une vitesse en tr/min sans le rotor ne permet pas de calculer l'accélération en g. Le paramètre est cité dans environ la moitié des centrifugations des extractions v2. | R4, R9 |
| **Durée de chaque centrifugation**<br/>`duration` | min | centrifuge | Avec l'accélération, la durée fixe la taille de coupure de la sédimentation ; deux protocoles à la même vitesse mais de durées différentes ne retiennent pas les mêmes feuillets. La température de la centrifugeuse joue aussi par la viscosité du solvant. | R4 |
| **Fraction conservée (surnageant, culot entre deux vitesses, proportion prélevée)**<br/>`fraction_collected` |  | centrifuge | Selon que l'on garde le surnageant d'une seule centrifugation, le culot redispersé ou la fraction comprise entre deux vitesses, on obtient des feuillets de tailles et d'épaisseurs différentes. Les articles écrivent souvent « le surnageant a été recueilli » sans dire quelle proportion du volume. Sans cette information, les propriétés dépendantes de la taille (photoluminescence, activité des bords) ne sont pas reproductibles. | R4, R9 |
| **Agent intercalant : nature (n-butyllithium, sels d'alkylammonium, ions), concentration, rapport au matériau**<br/>`intercalant` | mol/L ou rapport molaire | intercalate | L'intercalation au lithium transfère des électrons au feuillet et fait passer MoS2 de la phase semi-conductrice 2H à la phase métallique 1T ; la quantité de lithium inséré fixe ce taux de conversion et le rendement de monocouches. Le n-butyllithium est pyrophorique et demande une atmosphère inerte stricte. La concentration et le rapport au matériau sont souvent donnés, la quantité réellement insérée rarement. | R7 |
| **Durée de l'intercalation**<br/>`duration` | h | intercalate | L'insertion du lithium dans MoS2 est lente (souvent un à plusieurs jours à température ambiante ou modérée) ; une intercalation incomplète laisse des multicouches, une intercalation prolongée ou à chaud peut décomposer le matériau en Li2S et métal. | R7 |
| **Atmosphère de l'intercalation et de l'exfoliation (boîte à gants, Ar)**<br/>`atmosphere` |  | intercalate | Les réactifs organolithiens et les composés intercalés réagissent violemment avec l'eau et l'oxygène ; l'atmosphère inerte est une condition de sécurité autant que de reproductibilité. Les feuillets de MXènes ou de phosphore noir s'oxydent aussi à l'air et dans l'eau aérée. | R7 |
| **Électrolyte de l'exfoliation électrochimique : nature et concentration**<br/>`electrolyte_composition` | mol/L | exfoliate | En exfoliation anodique du graphite, les anions de l'électrolyte (sulfate de 0,1 mol/L de (NH4)2SO4, Na2SO4, K2SO4) s'intercalent, puis le dégagement gazeux décolle les couches ; la nature de l'anion fixe le rendement, la taille et le taux d'oxydation des feuillets. En exfoliation cathodique, des cations organiques ou lithium jouent ce rôle. | R8 |
| **Tension ou courant appliqué (et séquence, ex. préimprégnation à basse tension)**<br/>`potential_current` | V ou mA | exfoliate | La tension (souvent +10 V en anodique, après une étape à faible tension pour mouiller l'électrode) fixe la vitesse d'intercalation et l'oxydation des feuillets : trop élevée, elle produit des feuillets oxydés et défectueux ; la polarité choisit le mécanisme (anions ou cations). La géométrie (distance entre électrodes, contre-électrode de platine) complète la consigne. | R8 |
| **Substrat de l'exfoliation mécanique (ex. Si avec 285 ou 90 nm de SiO2) et ruban utilisé**<br/>`substrate` |  | exfoliate | En clivage au ruban adhésif, le substrat de dépôt et l'épaisseur d'oxyde fixent le contraste optique qui permet de repérer les monocouches, et l'adhérence au substrat fixe la taille des feuillets transférés ; le type de ruban laisse plus ou moins de résidus de colle. Ces feuillets de très haute qualité mais en très petite quantité servent aux mesures de propriétés intrinsèques. | R6 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Volume de liquide traité**<br/>`volume` | mL | disperse | À puissance de sonde égale, l'énergie délivrée par unité de volume diminue quand le volume augmente ; en cisaillement, le volume intervient dans la loi d'échelle de la production (de quelques centaines de mL à des centaines de litres). Il permet de rapporter la puissance au volume. | R5 |
| **Température de la dispersion pendant la sonication (bain de refroidissement)**<br/>`temperature` | °C | sonicate | La sonication échauffe fortement la dispersion ; la cavitation est moins efficace à chaud et les solvants comme le NMP se dégradent, ce qui laisse des résidus sur les feuillets. Un bain glacé ou une circulation de refroidissement doit être indiqué. | R1 |
| **Température de l'intercalation**<br/>`temperature` | °C | intercalate | La température accélère l'insertion mais favorise la décomposition ; elle doit être donnée avec la durée pour que le degré d'intercalation soit reproductible. | R7 |
| **Recuit après exfoliation (restauration de phase, élimination du solvant ou du tensioactif)**<br/>`temperature` | °C | anneal | Les feuillets de MoS2 exfoliés au lithium sont majoritairement en phase métallique 1T ; un recuit doux restaure progressivement la phase semi-conductrice 2H, et au-delà de 300 °C la photoluminescence de bande interdite réapparaît. Le recuit retire aussi le solvant ou le tensioactif adsorbé. La phase des feuillets mesurés dépend donc de ce recuit. | R7 |
| **Lavage des feuillets (retrait du lithium, du tensioactif ou de l'électrolyte)**<br/>`wash_solvent` |  | wash | Les résidus de lithium, de sels, de tensioactif ou de solvant à haut point d'ébullition restent sur les feuillets et faussent les mesures électriques, catalytiques et biologiques ; le nombre de cycles de lavage ou la dialyse doivent être donnés. | R7, R8 |

## Résultats à relever sur le produit

- Rendement d'exfoliation (masse de feuillets dispersés / masse de matériau de départ) et fraction de monocouches `yield` (% massique)

<details>
<summary>Ce que chaque source apporte (10)</summary>

- **R1** : Revue de fond de l'exfoliation en voie liquide (sonication, cisaillement, intercalation, échange d'ions) pour graphène, dichalcogénures, nitrure de bore et oxydes. Référence vue dans des listes de références (Science 340, 1226419) ; DOI non affiché sur les pages consultées.
- **R2** : Article fondateur : exfoliation du graphite en monocouches dans des solvants dont l'énergie de surface est proche de celle du graphène (NMP), dispersions de l'ordre de 0,01 mg/mL, rendement de monocouches d'environ 1 % en masse.
- **R3** : Étend l'exfoliation en solvant à MoS2, WS2, MoSe2, MoTe2, TaSe2, NbSe2, NiTe2, BN et Bi2Te3, déposables en films ou en composites.
- **R4** : Établit la centrifugation en cascade pour trier les feuillets par taille et épaisseur et enrichir les dispersions de WS2 jusqu'à 75 % de monocouches ; métriques spectroscopiques de taille et d'épaisseur.
- **R5** : Montre que l'exfoliation par mélangeur à fort cisaillement commence au-delà d'un taux de cisaillement local d'environ 10^4 s^-1 et établit les lois d'échelle de production jusqu'à des centaines de litres ; applicable à BN et MoS2.
- **R6** : Article fondateur de l'obtention de films de graphite de quelques couches par clivage mécanique et de leur caractérisation électrique (accès gratuit après inscription chez l'éditeur).
- **R7** : Montre que l'exfoliation par intercalation de lithium fait apparaître une phase métallique métastable et qu'un recuit doux restaure la phase semi-conductrice, avec retour de la photoluminescence au-delà de 300 °C.
- **R8** : Exfoliation électrochimique rapide du graphite dans des solutions aqueuses de sels inorganiques ((NH4)2SO4, Na2SO4, K2SO4) ; effet de l'électrolyte et de la tension sur le rendement et la qualité des feuillets.
- **R9** : Relie le spectre d'extinction d'une dispersion de MoS2 à la concentration, à la taille latérale et à l'épaisseur moyennes des feuillets : permet de vérifier l'effet du tri par centrifugation.
- **R10** : Revue des additifs (tensioactifs, biomolécules) qui aident l'exfoliation et la stabilisation colloïdale des matériaux 2D en milieu aqueux, et de leurs effets sur les applications.

</details>
