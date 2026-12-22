<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/XAS.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/XAS.md">Español</a></p>

# Spectroscopie d'absorption des rayons X (XANES et EXAFS)

`XAS` · [Retour aux grilles de mesure](README.md)

> Donne l'état d'oxydation et les voisins d'un élément choisi, le plus souvent au synchrotron.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 8 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Newville M., Fundamentals of XAFS, Reviews in Mineralogy and Geochemistry 78 (2014) 33–74. | revue | [DOI](https://doi.org/10.2138/rmg.2014.78.2) | pas encore |
| R2 | Calvin S., XAFS for Everyone, CRC Press, 2013. | livre de référence | [lien](https://www.crcpress.com/9781439878637) | pas encore |
| R3 | Ravel B., Newville M., ATHENA, ARTEMIS, HEPHAESTUS: data analysis for X-ray absorption spectroscopy using IFEFFIT, Journal of Synchrotron Radiation 12 (2005) 537–541. | article fondateur | [DOI](https://doi.org/10.1107/S0909049505012719) | pas encore |
| R4 | International XAFS Society, Report of the International XAFS Society Standards and Criteria Committee, adopté le 25 juillet 2000. | recommandation | [lien](https://docs.xrayabsorption.org/StandardsCriteria_Reports/StandardsCriteria_2000.pdf) | pas encore |
| R5 | International XAFS Society Standards and Criteria Committee, Error Reporting Recommendations: A Report, adopté le 26 juillet 2000. | recommandation | [lien](https://docs.xrayabsorption.org/StandardsCriteria_Reports/SC00_error_reporting.pdf) | pas encore |
| R6 | Kraft S., Stümpel J., Becker P., Kuetgens U., High resolution x-ray absorption spectroscopy with absolute energy calibration for the determination of absorption edge energies, Review of Scientific Instruments 67 (1996) 681–687. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1063/1.1146657) | pas encore |

## Explication

On mesure le coefficient d'absorption μ(E) d'un élément en balayant l'énergie des photons X (rayonnement synchrotron le plus souvent) autour et au-dessus d'un seuil d'absorption (K, L3…). La région du seuil (XANES, quelques dizaines d'eV) renseigne sur l'état d'oxydation et la géométrie de coordination ; les oscillations au-delà (EXAFS, jusqu'à plusieurs centaines d'eV) donnent, par ajustement à des chemins de diffusion calculés, le nombre de voisins, les distances et le désordre autour de l'atome absorbeur. La mesure est moyenne sur tous les atomes de l'élément sondé, cristallisés ou non.

**Ce que la grille couvre.** Inclus : XANES et EXAFS en transmission, fluorescence ou rendement d'électrons, mesures in situ et operando, spectres de laboratoire. Exclus : XPS (photoémission, surface), diffusion totale et PDF (grille total_scattering_pdf), XMCD et RIXS (à traiter comme variantes si elles apparaissent). La composition de volume se mesure par elemental_analysis, pas par le saut d'absorption.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Caractéristique d'un spectre XANES ou EXAFS (pré-pic, raie blanche, nombre de coordination, distance, σ²)** `xas_feature` | eV, Å, sans unité | XANES : position et aire du pré-pic, position et hauteur de la raie blanche après normalisation. EXAFS : N, R, σ² et ΔE0 tirés de l'ajustement de χ(k) par l'équation EXAFS sur des chemins calculés (FEFF). Hypothèses : modèle structural pertinent, S0² transférable de la référence, harmonicité des vibrations ; N et σ² corrélés, incertitudes typiques de 10 à 20 % sur N. Une distance lue directement sur la transformée de Fourier n'est pas une distance interatomique (décalage de phase). | R1, R3, R5 |
| **État d'oxydation moyen de l'élément absorbeur** `oxidation_state` |  | Interpolation de la position du seuil (E0 défini de façon constante) entre références d'états connus, ou combinaison linéaire de spectres de références. Hypothèses : relation linéaire entre position du seuil et état d'oxydation à géométrie comparable (les changements de coordination déplacent aussi le seuil), étalonnage en énergie commun. Donne une moyenne sur tous les atomes de l'élément. | R2, R1, R6 |
| **Indice de lacunes d'oxygène autour du métal** `oxygen_vacancy_evidence` |  | Baisse du nombre de coordination métal–oxygène ajusté ou changement de forme du pré-pic. Hypothèse forte : N est corrélé à σ² et à S0², et une baisse de N peut traduire du désordre ou la taille des particules (atomes de surface) plutôt que des lacunes ; à confronter à une autre preuve. | R1, R5 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Élément et seuil mesurés (K, L3, L2…)**<br/>`edge` |  | acquisition | Le seuil fixe l'énergie, la profondeur de pénétration et la nature des transitions : un seuil K de métal 3d sonde les états p (pré-pic quadrupolaire et dipolaire selon la centrosymétrie), un seuil L3 sonde directement les états d. Les spectres de deux seuils d'un même élément ne se comparent pas. Le seuil est toujours donné dans l'échantillon v2 (5 mesures sur 5). | R1, R2 |
| **Ligne de lumière, anneau et source (aimant de courbure, onduleur), ou source de laboratoire**<br/>`beamline` |  | instrument | La ligne fixe le flux, la résolution en énergie, la taille du faisceau et les détecteurs disponibles ; elle est le moyen le plus court de décrire l'instrument quand le reste manque. Deux lignes différentes donnent, pour une même feuille de référence, des formes de spectre légèrement différentes, d'où l'intérêt de la nommer. Elle est donnée dans 4 mesures v2 sur 5. | R4, R1 |
| **Mode de détection (transmission, fluorescence avec type de détecteur, rendement total d'électrons)**<br/>`xas_detection_mode` |  | acquisition | La transmission convient aux échantillons concentrés d'épaisseur adaptée ; la fluorescence aux éléments dilués, mais elle souffre d'auto-absorption sur échantillon concentré, qui écrase les oscillations EXAFS et la raie blanche ; le rendement d'électrons ne sonde que quelques nanomètres de surface. Un même matériau peut ainsi donner des nombres de coordination différents selon le mode. Le mode est souvent donné, mais pas le détecteur ni la correction d'auto-absorption. | R1, R2 |
| **Préparation (pastille diluée dans BN ou cellulose, masse, épaisseur ou saut d'absorption visé, uniformité, cellule in situ)**<br/>`sample_preparation` |  | échantillon | En transmission, il faut un saut d'absorption Δμt proche de 1 et une absorption totale μt inférieure à environ 4, sur une épaisseur uniforme et sans trous ; des grains trop gros ou une pastille inhomogène déforment l'amplitude EXAFS (effet d'épaisseur). Newville donne l'ordre de grandeur de l'épaisseur utile (7 µm pour Fe métal, 10 à 25 µm pour beaucoup d'oxydes). La préparation n'est décrite que dans 3 mesures v2 sur 5. | R1, R2 |
| **Étalonnage en énergie (feuille de référence mesurée simultanément, énergie attribuée, critère : premier point d'inflexion)**<br/>`calibration_reference` | eV | étalonnage | La position du seuil sert à déduire l'état d'oxydation, avec des déplacements de 1 à 3 eV par unité de charge : une dérive du monochromateur de quelques dixièmes d'eV suffit à fausser la conclusion. L'usage est de mesurer en même temps une feuille métallique et de caler son premier point d'inflexion sur une valeur tabulée ; les valeurs tabulées elles-mêmes varient (Kraft et coll. trouvent par exemple 7110,75 eV pour la feuille de Fe, différent des tables anciennes). Il faut donc donner la référence et la valeur retenue ; l'étalonnage est cité comme réglage hors grille dans 6 mesures v2. | R6, R3, R1 |
| **Domaine en énergie et en k (k maximal exploitable)**<br/>`scan_range` | eV ou Å−1 | acquisition | Le domaine en k fixe la résolution en distance (ΔR ≈ π/2Δk) et le nombre de paramètres ajustables (Nidp ≈ 2ΔkΔR/π) : deux distances proches ne se séparent qu'avec un k maximal suffisant (12–14 Å−1). Un spectre arrêté à 10 Å−1 ne permet pas les mêmes conclusions. Le domaine n'est souvent donné que pour la transformée de Fourier, pas pour l'acquisition. | R1, R5 |
| **Normalisation (domaines de pré-seuil et de post-seuil, ordre des polynômes, définition de E0)**<br/>`xas_normalization` | eV | traitement des données | La hauteur de la raie blanche, l'intensité des pré-pics et les fractions obtenues par combinaison linéaire dépendent des droites de pré-seuil et de post-seuil choisies ; E0 (premier point d'inflexion, mi-hauteur du saut, ou maximum de la dérivée) change de 1 à 2 eV selon la définition. Une position de seuil donnée sans sa définition ne se compare pas à une autre. Ces choix sont presque toujours omis. | R1, R3 |
| **Transformée de Fourier (domaine en k, pondération k^n, fenêtre et dk, domaine en R ajusté)**<br/>`ft_window`<br/>*seulement si : analyse EXAFS* | Å−1, Å | traitement des données | La forme et la position des pics de \|χ(R)\| dépendent de la pondération (k1, k2, k3) et de la fenêtre ; les distances lues sur la transformée sont décalées de 0,3 à 0,5 Å par la phase et ne sont pas des distances interatomiques. Le domaine ajusté fixe le nombre de points indépendants. Les recommandations de l'IXAS demandent de rapporter ces domaines ; ils manquent souvent. | R5, R1 |
| **Ajustement EXAFS (modèle structural et chemins FEFF, S0² et sa source, paramètres libres et contraints, Nidp, facteur R, χ² réduit) ou combinaison linéaire XANES**<br/>`fitting`<br/>*seulement si : analyse EXAFS ou combinaison linéaire* |  | traitement des données | Les nombres de coordination dépendent de S0² (fixé sur une référence ou ajusté) et sont corrélés à σ² ; les distances dépendent de ΔE0. Un ajustement avec plus de paramètres libres que de points indépendants n'a pas de sens, d'où la demande de l'IXAS de rapporter le facteur R, le χ² réduit et les incertitudes. L'ajustement est mentionné dans 11 lignes v2, mais rarement avec ses contraintes. | R5, R3, R1 |
| **Composés de référence (oxydes, sels, feuille métallique) mesurés dans les mêmes conditions**<br/>`reference_compounds`<br/>*seulement si : comparaison à des composés de référence* |  | étalonnage | L'état d'oxydation se déduit en plaçant le seuil de l'échantillon entre ceux de références d'état connu, et les combinaisons linéaires demandent des références de toutes les espèces présentes ; une référence manquante ou mesurée sur une autre ligne fausse les fractions. Le choix des références est rarement justifié dans les articles de matériaux. | R2, R1 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Monochromateur (cristal et réflexion, par exemple Si(111) ou Si(311))**<br/>`monochromator` |  | instrument | La réflexion du cristal fixe la résolution en énergie : Si(311) résout mieux les pré-pics que Si(111), au prix du flux. Les intensités et largeurs de pré-pic, utilisées pour juger la symétrie du site et l'état d'oxydation, dépendent de cette résolution, comme Kraft et coll. le montrent avec un monochromateur à quatre réflexions. Il est rarement donné, la ligne servant d'indication implicite. | R6, R1 |
| **Réjection des harmoniques (miroirs, désaccord du second cristal)**<br/>`harmonic_rejection` |  | instrument | Les harmoniques (souvent la troisième avec Si(111)) traversent l'échantillon sans être absorbées au seuil : elles réduisent l'amplitude apparente des oscillations EXAFS et la hauteur de la raie blanche, ce qui fait sous-estimer les nombres de coordination. Newville la range parmi les erreurs systématiques qui dégradent l'EXAFS. Rarement rapportée hors des articles de spécialistes. | R1 |
| **Température de mesure**<br/>`measurement_temperature` | K | acquisition | Le désordre thermique augmente le facteur de Debye-Waller σ² et amortit les oscillations à grand k ; une mesure à 10–80 K donne des couches lointaines qu'on ne voit plus à l'ambiante. σ² et le nombre de coordination étant fortement corrélés dans l'ajustement, comparer deux échantillons mesurés à des températures différentes peut faire croire à un changement de coordination. | R1, R2 |
| **Atmosphère ou conditions in situ pendant la mesure (air, gaz, potentiel, cellule)**<br/>`atmosphere` |  | échantillon | Un catalyseur réduit ou une électrode lithiée s'oxyde à l'air en quelques minutes, et le faisceau intense d'un onduleur peut réduire certains ions (photoréduction). L'état d'oxydation mesuré n'est celui du matériau qu'avec ses conditions de mesure ; les mesures in situ doivent en donner le gaz, la température et la cellule. | R1, R4 |
| **Pas d'échantillonnage (pré-seuil, XANES, EXAFS) et temps de comptage**<br/>`scan_step` | eV | acquisition | Un pas de 0,2 à 0,5 eV est nécessaire dans le XANES pour décrire les pré-pics ; un pas plus grossier lisse les détails. Dans l'EXAFS, l'échantillonnage est habituellement constant en k (environ 0,05 Å−1) et le temps de comptage croît avec k pour compenser l'amortissement. Ces choix fixent le bruit à grand k, donc la fiabilité des couches lointaines. | R1 |
| **Nombre de spectres moyennés et contrôle de leur reproductibilité**<br/>`number_of_scans` |  | acquisition | Moyenner plusieurs balayages réduit le bruit statistique, et comparer les balayages successifs révèle une dérive ou une photoréduction sous le faisceau. ATHENA fournit l'alignement et la fusion avec écart-type point par point à cet effet. Le nombre de balayages est rarement donné. | R3, R1 |
| **Extraction de χ(k) (algorithme, Rbkg, pondération en k, domaine de la spline)**<br/>`exafs_background_removal` | Å | traitement des données | Le fond atomique soustrait (spline AUTOBK avec un rayon Rbkg typiquement d'environ 1 Å) détermine ce qui reste à faible R : un Rbkg trop grand mange la première couche, trop petit laisse des pics parasites. Le choix est décrit par Ravel et Newville pour ATHENA ; il conditionne l'amplitude de la première couche. | R3, R1 |
| **Logiciels de traitement et de calcul (ATHENA, ARTEMIS, Larch, version de FEFF)**<br/>`software` |  | traitement des données | Les algorithmes de normalisation, de fond et les chemins théoriques changent d'un logiciel ou d'une version de FEFF à l'autre ; Ravel et Newville insistent sur la publication complète des paramètres d'analyse pour qu'un tiers la refasse. Le logiciel est souvent cité, la version de FEFF rarement. | R3 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Chapitre de référence (prépublication de l'auteur accessible) : principe, équation EXAFS, modes de mesure, préparation des échantillons en transmission (Δμt ≈ 1, μt < 4), erreurs systématiques, analyse. Sert de fond pour toute la grille.
- **R2** : Manuel complet XANES et EXAFS (préparation, modes, références, ajustement, études de cas) ; deuxième édition en 2024.
- **R3** : Logiciels de référence pour l'étalonnage, l'alignement, la fusion, la normalisation, l'extraction du fond et l'ajustement sur chemins FEFF ; plaide pour la publication complète des paramètres d'analyse.
- **R4** : Recommandations de la société savante sur les lignes de lumière, l'analyse des données et le compte rendu des mesures XAFS.
- **R5** : Terminologie et méthodes communes pour estimer et rapporter les incertitudes des ajustements EXAFS (points indépendants, facteur R, χ² réduit).
- **R6** : Étalonnage absolu en énergie et remesure des énergies de seuil de feuilles métalliques ; montre les écarts avec les valeurs tabulées et l'effet de la résolution du monochromateur.

</details>
