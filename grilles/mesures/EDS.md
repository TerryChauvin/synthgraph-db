<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/EDS.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/EDS.md">Español</a></p>

# Spectroscopie de rayons X à dispersion d'énergie (EDS/EDX) au MEB et au MET

`EDS` · [Retour aux grilles de mesure](README.md)

> Identifie et dose les éléments d'une zone vue au microscope électronique.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 10 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| D1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | livre de référence | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | pas encore |
| D2 | ISO 22309:2011, Microbeam analysis — Quantitative analysis using energy-dispersive spectrometry (EDS) for elements with an atomic number of 11 (Na) or above, 2e éd. | norme | [lien](https://www.iso.org/standard/57850.html) | pas encore |
| D3 | Newbury D. E., Ritchie N. W. M., Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35 (2013). | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/sca.21041) | pas encore |
| D4 | Cliff G., Lorimer G. W., The quantitative analysis of thin specimens, Journal of Microscopy 103 (1975) 203–207. | article fondateur | sans lien | pas encore |
| D6 | ISO 15632:2021, Microbeam analysis — Selected instrumental performance parameters for the specification and checking of energy-dispersive X-ray spectrometers. | norme | [lien](https://webstore.ansi.org/standards/iso/iso167002016) | pas encore |
| D7 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revue | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | pas encore |

## Explication

Le faisceau d'électrons d'un MEB, d'un MET ou d'un STEM ionise les couches internes des atomes ; les rayons X caractéristiques émis (raies K, L, M) sont collectés par un détecteur à semi-conducteur (aujourd'hui surtout à dérive de silicium, SDD) qui en mesure l'énergie. Les raies identifient les éléments, leurs intensités donnent après correction la composition (en pour cent massique ou atomique) en un point, sur une zone, le long d'une ligne ou en cartographie. Sur un échantillon massif au MEB, la quantification passe par des corrections de matrice (ZAF, φ(ρz)) ; sur une lame mince au MET, par le rapport de Cliff-Lorimer ou la méthode ζ.

**Ce que la grille couvre.** Inclus : analyses ponctuelles, de zone, en ligne et cartographies EDS au MEB et au MET/STEM, qualitatives ou quantitatives, avec ou sans étalons. Exclus : la spectrométrie à dispersion de longueur d'onde (WDS, microsonde), l'EELS, la fluorescence X (XRF, rattachée à elemental_analysis) et l'XPS. Le réglage de l'imagerie associée relève des grilles SEM et TEM.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Composition élémentaire locale ou moyenne (pour cent massique ou atomique, rapports atomiques, cartographie)** `elemental_composition` | % massique ; % atomique | Intensités nettes des raies (après soustraction du fond de freinage et déconvolution des recouvrements) converties en concentrations par corrections de matrice ZAF ou φ(ρz) au MEB, ou par k-facteurs (C_A/C_B = k_AB·I_A/I_B, Cliff-Lorimer) au MET ; quantitatif pour Z ≥ 11 sur surface plane et homogène, semi-quantitatif pour les éléments légers et les échantillons rugueux. Une cartographie renseigne sur la répartition, pas sur une teneur précise par pixel. | D2, D3, D4, D1 |
| **Absence d'éléments étrangers détectables** `purity` |  | Absence de raies d'autres éléments au-dessus de la limite de détection (de l'ordre de 0,1 à 1 % massique selon l'élément et le temps de comptage) ; les raies du support (Cu de la grille, Si du substrat, Au de la métallisation) doivent être exclues explicitement. | D2, D1 |

## Réglages

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Tension d'accélération**<br/>`accelerating_voltage` | kV | acquisition | Une raie n'est excitée efficacement que si l'énergie des électrons dépasse nettement son énergie critique : à 5 kV les raies K des métaux de transition ne sont pas excitées et il faut recourir aux raies L, souvent superposées ; à 20 kV le volume analysé dépasse le micromètre et inclut le substrat sous un film mince ou une petite particule. Citée dans 9 mesures v2 sur 31. | D1, D3 |
| **État de l'échantillon analysé : surface plane polie, poudre compactée, particules isolées, film sur substrat, lame mince et son épaisseur**<br/>`specimen_geometry` |  | échantillon | Les corrections de matrice supposent une surface plane, polie et homogène sur tout le volume d'interaction ; sur une poudre rugueuse, une particule plus petite que ce volume ou un film mince, la quantification standard est fausse et donne souvent des totaux et des rapports aberrants. ISO 22309 et Newbury & Ritchie insistent sur cette condition, que la plupart des articles de chimie des matériaux ignorent. | D2, D3 |
| **Métallisation : nature et épaisseur (carbone, or, platine)**<br/>`conductive_coating`<br/>*seulement si : échantillon non conducteur* | nm | échantillon | La couche conductrice absorbe une partie des rayons X peu énergétiques, ajoute ses propres raies (Au M, Pt M superposées à P K et Zr L) et interdit de doser l'élément du dépôt (carbone). Le dépôt doit être identique sur étalons et échantillon pour une analyse avec étalons. | D1, D2 |
| **Type et taille de la zone analysée : point, zone (dimensions), ligne, cartographie (pixels, temps par pixel), nombre de zones**<br/>`analysis_area` | µm | acquisition | Une analyse ponctuelle sur une particule choisie ne décrit pas la composition moyenne d'une poudre hétérogène ; une cartographie montre la répartition mais quantifie mal chaque pixel. La composition publiée doit dire sur quoi elle porte et combien de zones ont été moyennées. | D2, D1 |
| **Méthode de quantification : sans étalons (standardless) ou avec étalons, correction ZAF ou φ(ρz), Cliff-Lorimer (facteurs k calculés ou mesurés), méthode ζ ; normalisation à 100 %**<br/>`quantification_method`<br/>*seulement si : teneurs quantitatives rapportées* |  | traitement des données | Newbury & Ritchie montrent que l'analyse avec étalons et SDD est nettement plus exacte que les procédures sans étalons, dont les écarts sont masqués par la normalisation à 100 %. Au MET, les facteurs k calculés (Cliff-Lorimer) sont moins exacts que les facteurs mesurés. ISO 22309 décrit les deux approches et vise des fractions massiques jusqu'à 1 %. La méthode est presque toujours omise. | D3, D2, D4 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Détecteur : type (SDD, Si(Li)), surface active, fenêtre (sans fenêtre, polymère ultramince), nombre de détecteurs, résolution en énergie (Mn Kα)**<br/>`detector` |  | instrument | La fenêtre fixe la détection des éléments légers (B, C, N, O) ; la résolution en énergie fixe la séparation de raies voisines (S Kα et Mo Lα, Ti Kβ et V Kα) ; la surface active fixe le taux de comptage et le temps de cartographie. ISO 15632 définit les paramètres de performance à déclarer. Newbury & Ritchie montrent que le SDD a rendu possibles des analyses quantitatives de qualité si la procédure est suivie. | D6, D3 |
| **Angle d'émergence (take-off) et géométrie détecteur–échantillon, inclinaison de l'échantillon**<br/>`takeoff_angle` | ° | instrument | L'absorption des rayons X dans l'échantillon dépend du trajet de sortie, fixé par l'angle d'émergence ; c'est une entrée obligatoire des corrections de matrice, et une surface rugueuse ou inclinée le rend indéterminé, d'où des erreurs fortes sur les raies peu énergétiques (O K, Al K). Vu hors grille dans une mesure v2. | D1, D2 |
| **Distance de travail (MEB) à la valeur analytique de la colonne**<br/>`working_distance` | mm | instrument | L'angle d'émergence et l'angle solide de collecte ne valent leur valeur nominale qu'à la distance de travail analytique prévue par le constructeur ; ailleurs, les intensités et donc la quantification changent. Vu hors grille dans une mesure v2. | D1 |
| **Courant de sonde et sa stabilité**<br/>`beam_current` | nA | acquisition | Le courant fixe le taux de comptage et le temps mort ; une analyse avec étalons suppose un courant identique et mesuré (cage de Faraday) entre étalon et échantillon. Un courant élevé échauffe et fait migrer des ions mobiles (Na, K, halogènes) dans les verres et les matériaux hybrides, ce qui fausse leur teneur (Egerton et al.). Vu hors grille dans une mesure v2. | D1, D7 |
| **Temps de comptage vivant (live time) par spectre ou temps d'acquisition d'une cartographie**<br/>`exposure_time` | s | acquisition | La limite de détection et l'incertitude statistique dépendent du nombre de coups dans chaque raie : un spectre de quelques secondes ne permet pas de doser un élément mineur, et une cartographie rapide ne montre que les éléments majeurs. ISO 22309 relie le temps de comptage à la précision visée. | D2, D3 |
| **Temps mort ou taux de comptage d'entrée**<br/>`dead_time` | % | acquisition | Un temps mort trop élevé multiplie les pics d'empilement (somme de deux photons) et dégrade la résolution, ce qui crée de faux éléments et fausse les intensités ; les bonnes pratiques recommandent de rester dans la plage de fonctionnement linéaire du traitement d'impulsions décrite par ISO 15632. | D6, D1 |
| **Nombre d'analyses moyennées et dispersion**<br/>`replicates` |  | acquisition | La dispersion entre zones renseigne sur l'homogénéité réelle du matériau ; une seule analyse ne distingue pas l'hétérogénéité de l'incertitude de mesure. | D2 |
| **Étalonnage en énergie (gain et zéro sur Cu, Co) et vérification de la résolution**<br/>`calibration` |  | étalonnage | Une échelle d'énergie décalée de quelques eV fait attribuer une raie à un mauvais élément par l'identification automatique ; ISO 15632 décrit la vérification des performances du spectromètre. Les erreurs d'identification automatique sont fréquentes pour les raies L et M voisines. | D6, D3 |
| **Raies utilisées pour chaque élément (K, L, M), traitement des recouvrements et éléments exclus ou fixés (O par stœchiométrie, C)**<br/>`analyzed_lines` |  | traitement des données | Le choix de la raie change l'absorption et la précision ; l'oxygène est souvent calculé par stœchiométrie plutôt que mesuré, ce qui doit être dit car cela impose une valence. ISO 22309 ne couvre que les éléments de numéro atomique supérieur ou égal à 11 : les teneurs en C, N, O, F publiées sont au mieux semi-quantitatives. | D2, D3 |
| **Logiciel d'acquisition et de quantification (AZtec, Esprit, TEAM, DTSA-II) et version**<br/>`software` |  | traitement des données | Les logiciels des constructeurs implantent des bases de données et des corrections différentes pour la quantification sans étalons ; DTSA-II (NIST) permet de simuler un spectre et de vérifier une analyse. Vu hors grille dans une mesure v2. | D3, D1 |

> Teneurs en éléments légers (C, N, O, B, F) marquées semi-quantitatives (31, ISO 22309).

> Mesure MEB ou MET hôte : champ linked_measurement de la mesure EDS (30).

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **D1** : Ouvrage de référence de la microanalyse X au MEB : génération des rayons X, détecteurs, identification des raies, artefacts (pics d'empilement, d'échappement), corrections de matrice, analyse des particules et des surfaces rugueuses, cartographie.
- **D2** : Norme de l'analyse quantitative EDS au MEB ou à la microsonde, avec ou sans étalons, jusqu'à 1 % massique, limitée aux éléments à partir du sodium.
- **D3** : Évaluation de l'exactitude de l'EDS au MEB avec détecteur SDD : bonne exactitude de l'analyse avec étalons, écarts plus grands des procédures sans étalons, conditions nécessaires (surface plane, tension, raies). Pagination non relevée sur la page consultée.
- **D4** : Méthode des rapports d'intensités et des facteurs k pour la quantification EDS sur lames minces au MET. Vue citée dans des articles de Microscopy and Microanalysis et de Microscopy (Oxford).
- **D6** : Paramètres de performance d'un spectromètre EDS à spécifier et vérifier (résolution en énergie, plage, taux de comptage). Titre vu dans une notice de l'ANSI ; document non consulté.
- **D7** : Échauffement, charge, radiolyse et contamination sous le faisceau, qui modifient la composition analysée (migration d'ions, dépôt de carbone).

</details>
