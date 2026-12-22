<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/green_synthesis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/green_synthesis.md">Español</a></p>

# Synthèse dite verte par extrait biologique

`green_synthesis` · [Retour aux grilles de méthode](README.md)

> Un extrait de plante, d'algue ou de micro-organisme sert de réducteur et de stabilisant.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 13 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | S. Iravani, Green synthesis of metal nanoparticles using plants, Green Chemistry 13, 2638–2650, 2011. | revue | [DOI](https://doi.org/10.1039/C1GC15386B) | pas encore |
| R2 | A. K. Mittal, Y. Chisti, U. C. Banerjee, Synthesis of metallic nanoparticles using plant extracts, Biotechnology Advances 31(2), 346–356, 2013. | revue | [DOI](https://doi.org/10.1016/j.biotechadv.2013.01.003) | pas encore |
| R3 | S. Ahmed, M. Ahmad, B. L. Swami, S. Ikram, A review on plants extract mediated synthesis of silver nanoparticles for antimicrobial applications: a green expertise, Journal of Advanced Research 7(1), 17–28, 2016. | revue | [DOI](https://doi.org/10.1016/j.jare.2015.02.007) | pas encore |
| R4 | S. Drummer, T. Madzimbamuto, M. Chowdhury, Green synthesis of transition-metal nanoparticles and their oxides: a review, Materials 14(11), 2700, 2021. | revue | [DOI](https://doi.org/10.3390/ma14112700) | pas encore |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | revue | [DOI](https://doi.org/10.1002/anie.200802248) | pas encore |

## Explication

Synthèse de nanoparticules métalliques (Ag, Au, Pd, Cu) ou d'oxydes (ZnO, CuO, Fe3O4, NiO) dans laquelle un extrait biologique, le plus souvent un extrait aqueux ou alcoolique de plante, plus rarement un micro-organisme, une algue ou une biomolécule, joue le rôle de réducteur, de complexant ou de stabilisant. Les polyphénols, flavonoïdes, terpénoïdes, protéines et sucres de l'extrait réduisent le cation ou le complexent avant précipitation et restent adsorbés sur les particules. La préparation de l'extrait fait partie de la synthèse : sa composition, mal définie et variable selon l'espèce, l'organe, la saison et l'extraction, est la première source d'irreproductibilité. Domaine usuel : ambiante à 90 °C, pression atmosphérique.

**Ce que la grille couvre.** Inclus : préparation de l'extrait (collecte, prétraitement, extraction, filtration, conservation, dosage) quand elle est décrite dans l'article, puis réaction de l'extrait avec le sel métallique, séparation et séchage ; synthèses par micro-organismes ou biomolécules isolées utilisées comme réducteur. La préparation de l'extrait peut aussi être rangée dans une voie precursor_preparation séparée : la grille s'applique alors à la paire. Exclus : réducteur chimique de synthèse (chemical_reduction), précipitation par une base seule même en présence d'un extrait en faible quantité (precipitation ou coprecipitation, à trancher par l'utilisateur), carbonisation d'une biomasse (pyrolysis_carbonization), minéralisation par organismes vivants (biomineralization), calcination ultérieure (action calcine, méthode thermal_treatment).

**Étapes habituelles** : `collect`, puis `wash`, puis `dry`, puis `grind`, puis `solvent_extraction`, puis `filter`, puis `store`, puis `dissolve`, puis `mix`, puis `adjust_ph`, puis `heat`, puis `react`, puis `centrifuge`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Source biologique : espèce (nom botanique complet) ou souche, organe utilisé**<br/>`biological_source` |  | collect | La nature et la teneur des réducteurs (polyphénols, flavonoïdes, terpénoïdes, protéines) varient d'une espèce, d'une variété et d'un organe (feuille, écorce, fruit, graine, pelure) à l'autre : deux extraits « de feuilles de neem » de cultivars différents ne réduisent pas le même sel à la même vitesse. Le nom vernaculaire seul ne suffit pas ; il faut le nom latin, l'organe et, pour un micro-organisme, la souche avec son numéro de collection. | R1, R2, R4 |
| **Solvant d'extraction (eau, éthanol, méthanol, mélange)**<br/>`solvent` |  | solvent_extraction | Le solvant sélectionne les familles extraites : l'eau extrait sucres, protéines et polyphénols hydrosolubles, l'éthanol ou le méthanol davantage de flavonoïdes et de terpénoïdes. Il change le pouvoir réducteur de l'extrait et la couronne organique des particules. Il est le plus souvent donné. | R2, R4 |
| **Rapport matière / solvant d'extraction**<br/>`solid_to_liquid_ratio` | g/mL | solvent_extraction | Le rapport masse de matière sur volume de solvant fixe la concentration de l'extrait, donc la quantité de réducteur apportée par millilitre ; sans lui, les volumes d'extrait du protocole n'ont pas de sens chimique. Les valeurs usuelles vont de 1 à 20 g pour 100 mL. Souvent donné, mais parfois pour la matière fraîche sans le préciser. | R3, R4 |
| **Température d'extraction**<br/>`temperature` | °C | solvent_extraction | Une ébullition extrait davantage mais dégrade une partie des polyphénols ; une macération à l'ambiante donne un extrait différent. La température d'extraction fait donc varier le pouvoir réducteur d'un extrait de même origine. Souvent donnée (« bouilli 10 min »), parfois seulement par le mot « décoction ». | R4 |
| **Durée d'extraction**<br/>`duration` | min | solvent_extraction | Avec la température, la durée fixe le taux d'extraction et la dégradation des molécules réductrices ; une extraction de 10 min à l'ébullition et une macération de 24 h ne sont pas interchangeables. Elle est présente dans la plupart des articles qui décrivent l'extraction. | R4 |
| **Sel métallique (nature, hydratation)**<br/>`precursor_identity` |  | dissolve | Le sel fixe le cation et son contre-ion ; pour les oxydes (ZnO à partir d'acétate ou de nitrate de zinc), le contre-ion change la vitesse d'hydrolyse et la morphologie. La forme hydratée détermine la quantité réelle pesée. Toujours donné, souvent sans hydratation. | R4, R3 |
| **Concentration du sel métallique**<br/>`molar_concentration` | mmol/L | dissolve | La concentration du sel (souvent 1 mmol/L pour AgNO3) agit sur la taille, la forme et la stabilité des particules avec le pH, la température et la quantité d'extrait. Une concentration trop forte devant la quantité de réducteur laisse du sel non réduit ou donne des agrégats. | R3, R4 |
| **Rapport volumique extrait / solution métallique**<br/>`volume_ratio` | mL/mL | mix | C'est la grandeur que les auteurs font varier le plus souvent : plus d'extrait apporte plus de réducteur et de stabilisant, ce qui accélère la réduction et diminue en général la taille, jusqu'à un excès qui favorise l'agrégation. Sans la concentration de l'extrait (rapport matière/solvant), ce rapport reste relatif. | R3, R4 |
| **pH du mélange réactionnel**<br/>`ph` |  | adjust_ph | Le pH change l'état de protonation des polyphénols (les phénolates réduisent bien plus vite), la spéciation du cation et la charge de surface : un pH basique accélère la réduction et donne de plus petites particules d'argent, et pour les oxydes c'est souvent l'ajout de base qui fait précipiter. Les revues le classent parmi les facteurs majeurs ; il est souvent ajusté sans valeur précise ou non mesuré. | R4, R3 |
| **Température de réaction**<br/>`temperature` | °C | react | La température accélère la réduction et la nucléation ; à l'ambiante, la formation des particules d'argent peut prendre des heures, à 60–90 °C quelques minutes, avec des tailles différentes. Elle est citée avec le pH et la concentration comme facteur principal de taille et de forme. | R4, R1 |
| **Durée de réaction**<br/>`duration` | min | react | La réduction par extrait est lente et progressive ; la durée fixe la conversion et le mûrissement. Beaucoup d'articles suivent la bande plasmonique en UV-visible et arrêtent quand elle ne croît plus : ce critère doit être noté avec la durée. | R3 |

### Recommandés (13)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Origine, date de récolte, identification et spécimen de référence**<br/>`source_collection` |  | collect | La composition des plantes varie avec la région et la saison, ce qui limite la reproductibilité des synthèses vertes ; un lieu, une date de récolte et un spécimen d'herbier ou une identification par un botaniste permettent de retrouver une matière comparable. Les articles indiquent souvent un marché local ou un campus sans date. | R2, R4 |
| **Prétraitement de la matière (lavage, séchage : mode, température, durée ; broyage, granulométrie)**<br/>`source_pretreatment` |  | dry | Le séchage au soleil, à l'ombre ou à l'étuve dégrade plus ou moins les polyphénols thermosensibles ; le broyage et la granulométrie fixent la surface d'extraction. Une matière fraîche et une matière séchée ne donnent pas le même extrait à masse égale (teneur en eau). Le prétraitement est souvent résumé par « séchée et broyée ». | R4, R2 |
| **Technique d'extraction (décoction, macération, Soxhlet, ultrasons, micro-ondes)**<br/>`extraction_technique` |  | solvent_extraction | Le mode d'extraction (agitation, reflux, Soxhlet, ultrasons) change le rendement d'extraction et la composition à température et durée égales ; les extractions assistées par ultrasons ou micro-ondes sont plus rapides et moins dégradantes. Souvent implicite dans le texte. | R4 |
| **Clarification de l'extrait (papier filtre, membrane, centrifugation)**<br/>`extract_filtration` |  | filter | Des débris végétaux ou des colloïdes organiques laissés dans l'extrait servent de germes, s'incorporent au produit et faussent les analyses (FTIR, ATG). Le type de filtre (Whatman n° 1, membrane de 0,45 µm) ou la centrifugation est en général donné et doit être relevé. | R3 |
| **Conservation de l'extrait (température, durée avant usage)**<br/>`extract_storage` |  | store | Les polyphénols s'oxydent et l'extrait fermente à l'ambiante : un extrait gardé une semaine à 4 °C n'a plus le même pouvoir réducteur qu'un extrait frais. Les articles disent souvent « conservé au réfrigérateur » sans durée. | R4 |
| **Caractérisation de l'extrait (teneur en polyphénols totaux, matière sèche, criblage phytochimique)**<br/>`extract_standardization` | mg/mL | store | Sans dosage, la quantité de réducteur apportée reste inconnue et les synthèses ne se comparent pas ; une teneur en polyphénols totaux (Folin-Ciocalteu), une matière sèche par millilitre ou un profil chromatographique rendent l'extrait standardisable. Les revues insistent sur ce manque de caractérisation, que les articles comblent rarement au-delà d'un criblage qualitatif. | R4, R1 |
| **Ordre et mode d'ajout (extrait dans le sel, ou inverse ; goutte à goutte)**<br/>`addition_order` |  | mix | Ajouter l'extrait goutte à goutte au sel maintient un excès de cation au début, l'inverse un excès de réducteur ; comme pour toute réduction, cela change le nombre de germes. Souvent implicite. | R5 |
| **Critère de fin de réaction (changement de couleur, plateau de la bande plasmonique)**<br/>`reaction_endpoint` |  | react | Le virage de couleur (jaune-brun pour l'argent, rouge pour l'or) et le plateau de la bande plasmonique servent de critère d'arrêt ; ils indiquent le moment où la conversion est jugée complète. Sans critère ni durée, le protocole ne peut être arrêté au même stade. | R3, R1 |
| **Agitation pendant la réaction**<br/>`stirring_speed` | rpm | react | L'agitation homogénéise le mélange d'un extrait souvent visqueux et coloré ; certains protocoles laissent reposer à l'obscurité, d'autres agitent, avec des cinétiques différentes. Valeur souvent absente. | R4 |
| **Exposition à la lumière (obscurité, lumière solaire, lampe)**<br/>`irradiation` |  | react | La réduction de l'argent par les extraits est photo-assistée : une exposition au soleil accélère la réaction, l'obscurité la ralentit et évite la photoréduction non contrôlée. Le mot « à l'obscurité » ou « au soleil » est à relever. | R3 |
| **Séparation : vitesse (ou accélération) et durée de centrifugation**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugation récupère les particules et une partie de la matière organique de l'extrait ; trop faible, elle perd les fines, et des débris organiques sédimentent avec les particules. L'accélération en g est plus transposable que la vitesse. | R3 |
| **Solvant et nombre de lavages**<br/>`wash_solvent` |  | wash | Le lavage décide de la quantité de matière organique de l'extrait qui reste en surface ; or cette couronne porte une partie de l'activité antibactérienne ou antioxydante rapportée. Un lavage insuffisant fausse aussi l'analyse élémentaire et la masse de nanoparticules testée. | R4 |
| **Température de séchage**<br/>`temperature` | °C | dry | Le séchage à l'étuve carbonise ou dégrade partiellement la couronne organique au-dessus de 100 °C et peut agréger les particules ; la lyophilisation la conserve. Pour les oxydes, une calcination ultérieure relève de l'action calcine. | R4 |

## Résultats à relever sur le produit

- Rendement (masse de produit, conversion du sel) `yield` (%)

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Revue critique très citée des plantes utilisées et des mécanismes de formation des nanoparticules par extraits végétaux ; fond de la grille. Aucun handbook consacré à la synthèse verte n'a été trouvé.
- **R2** : Revue des métabolites réducteurs (alcaloïdes, phénols, terpénoïdes) et des conditions de synthèse ; source pour la source biologique et le solvant d'extraction.
- **R3** : Revue en accès libre des synthèses d'argent par extraits de plantes : préparation des extraits, rapports extrait/sel, suivi UV-visible, séparation. Les excerpts consultés ne détaillaient pas l'effet du pH et de la température.
- **R4** : Revue en accès libre de la synthèse verte des métaux de transition et de leurs oxydes : effet de la concentration, de la température, du pH et de la calcination, variabilité des extraits.
- **R5** : Cadre général de la réduction en solution (nucléation, croissance, rôle de l'ordre et de la vitesse d'ajout) applicable aux réducteurs biologiques.

</details>
