<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/chromatography_ms.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/chromatography_ms.md">Español</a></p>

# Chromatographie et spectrométrie de masse (GC, HPLC, LC-MS/MS, GC-MS, chromatographie d'exclusion stérique)

`chromatography_ms` · [Retour aux grilles de mesure](README.md)

> Sépare puis identifie et dose les molécules d'un mélange (GC, HPLC, masse).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 8 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Commission européenne, SANTE/11312/2021 v2, Analytical quality control and method validation procedures for pesticide residues analysis in food and feed, en vigueur au 1er janvier 2024. | norme | [lien](https://food.ec.europa.eu/document/download/d4786faf-c574-4222-a5c6-45086b3920b8_en) | pas encore |
| R2 | Matuszewski B. K., Constanzer M. L., Chavez-Eng C. M., Strategies for the assessment of matrix effect in quantitative bioanalytical methods based on HPLC−MS/MS, Analytical Chemistry 75 (2003) 3019–3030. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ac020361s) | pas encore |
| R3 | ISO 16014-1:2019, Plastics — Determination of average molecular weight and molecular weight distribution of polymers using size-exclusion chromatography — Part 1: General principles, ISO, 2019. | norme | [lien](https://committee.iso.org/standard/74995.html) | pas encore |
| R4 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 juin 2024). | norme | [lien](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | pas encore |
| R5 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommandation | [DOI](https://doi.org/10.1351/pac199567101699) | pas encore |

## Explication

Les constituants d'un mélange sont séparés par leur partage entre une phase stationnaire (colonne) et une phase mobile (gaz porteur en GC, solvant en HPLC), puis détectés (ionisation de flamme, conductivité thermique, UV, indice de réfraction, spectrométrie de masse). Le temps de rétention et, en spectrométrie de masse, les ions observés identifient les composés ; l'aire du pic, rapportée à un étalonnage, donne leur quantité. En chromatographie d'exclusion stérique, la séparation se fait par taille hydrodynamique et donne la distribution des masses molaires d'un polymère.

**Ce que la grille couvre.** Inclus : dosage des produits d'un essai catalytique ou photocatalytique, des résidus de pesticides et de médicaments libérés par un support, des ligands ou monomères ; GC, GC-MS, HPLC-UV, LC-MS/MS en MRM, chromatographie ionique, SEC/GPC. Exclus : la conduite de l'essai catalytique ou de libération lui-même (grilles catalytic_test, release_test), qui renvoie ici pour l'analyse ; spectrométrie de masse sans séparation pour l'analyse élémentaire (ICP-MS, grille elemental_analysis) ; TOC (grille TOC_analysis).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Concentration résiduelle d'un analyte dans une matrice** `residue_concentration` | mg/kg | Aire du pic convertie par étalonnage en matrice ou avec étalon interne, rapportée à la masse de matrice extraite, éventuellement corrigée du recouvrement. Hypothèses : recouvrement et effet de matrice évalués (SANTE), identification confirmée. | R1, R2 |
| **Demi-vie de dissipation d'un résidu** `dissipation_half_life` | jours | Ajustement d'une cinétique du premier ordre C = C0·exp(−kt) sur les concentrations mesurées au cours du temps, t1/2 = ln 2/k. Hypothèse d'un ordre un ; un ajustement biphasique peut être nécessaire. Aucune source de méthode spécifique relevée dans ce lot (à compléter). |  |
| **Taux de recouvrement** `analytical_recovery` | % | Quantité trouvée sur quantité ajoutée à une matrice blanche dopée, à plusieurs niveaux ; le guide SANTE la définit comme recouvrement apparent (biais relatif = recouvrement − 100 %). | R1, R2 |
| **Limite de quantification** `limit_of_quantification` | mg/kg ou µg/L | Plus bas niveau validé avec recouvrement et fidélité acceptables (approche SANTE), ou 10σ/S (ICH Q2(R2)) ; préciser l'approche. | R1, R4 |
| **Limite de détection** `limit_of_detection` | mg/kg ou µg/L | Rapport signal sur bruit de 3 ou 3,3σ/S ; à distinguer de la limite de quantification. | R4, R5 |
| **Domaine linéaire** `linear_range` | µg/L | Plage d'étalonnage où la réponse est linéaire (résidus aléatoires), en solvant ou en matrice selon l'étalonnage. | R4 |
| **Sensibilité (pente de l'étalonnage)** `analytical_sensitivity` |  | Pente de la droite aire–concentration ; comparer les pentes en solvant et en matrice mesure l'effet de matrice. | R2, R4 |
| **Tolérance aux interférents** `interference_tolerance` |  | Absence de signal interférent au temps de rétention et aux transitions de l'analyte dans les blancs de matrice (spécificité). | R1, R4 |
| **Masses molaires moyennes (Mn, Mw) et dispersité d'un polymère** `molecular_weight` | g/mol | Calculées à partir de la distribution d'élution et d'une courbe d'étalonnage établie avec des étalons étroits (masses relatives, en équivalent polystyrène par exemple) ou par diffusion de lumière (masses absolues), selon ISO 16014. Hypothèse, en étalonnage conventionnel, d'un même volume hydrodynamique à masse égale que l'étalon. | R3 |
| **Pureté ou sélectivité (pourcentage d'aire)** `purity` | % | Pourcentage d'aire d'un pic ; ne vaut une pureté massique que si les facteurs de réponse sont égaux ou corrigés. | R1 |
| **Concentration d'un composé en solution (produit, réactif résiduel, molécule libérée)** `solution_concentration` | mmol/L | Lue sur l'étalonnage (externe ou interne) ; sert à calculer conversions, rendements et sélectivités dans les essais catalytiques. | R1, R4 |
| **Quantité de molécule chargée sur un support** `bioactive_loading` | mg/g | Dosage de la molécule extraite du support ou restée dans le surnageant, rapporté à la masse de support ; hypothèse d'une extraction complète ou d'un bilan de matière fermé. | R1 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type de séparation et appareil (GC, HPLC/UHPLC, chromatographie ionique, SEC) et couplage**<br/>`chromatography_type` |  | instrument | Le type de séparation fixe ce qui peut être dosé (volatils en GC, polaires ou thermolabiles en HPLC, ions en chromatographie ionique, masses molaires en SEC) et les gammes de concentration. Le vocabulaire range toutes ces variantes sous une seule technique : la variante doit être nommée. | R1, R3 |
| **Colonne (phase stationnaire, longueur, diamètre interne, granulométrie ou épaisseur de film, précolonne)**<br/>`column` |  | instrument | La phase stationnaire et les dimensions fixent la sélectivité et l'efficacité : deux composés coélués sur une colonne C18 se séparent sur une autre phase. Les temps de rétention ne se transposent qu'à colonne identique. Donnée dans 5 mesures v2 sur 6. | R1, R2 |
| **Phase mobile (solvants, proportions, additifs, pH) ou gaz porteur**<br/>`mobile_phase`<br/>*seulement si : chromatographie liquide* |  | acquisition | En HPLC, la composition et le pH de la phase mobile changent la rétention des composés ionisables et l'efficacité de l'ionisation électrospray ; les additifs (acide formique, acétate d'ammonium) conditionnent la sensibilité en LC-MS. En GC, le gaz porteur (He, H2, N2) fixe l'efficacité optimale. Donnée dans 3 mesures v2 (hors grille). | R1, R2 |
| **Gaz porteur (He, H2, N2) et sa pureté**<br/>`carrier_gas`<br/>*seulement si : chromatographie en phase gazeuse* |  | acquisition | En HPLC, la composition et le pH de la phase mobile changent la rétention des composés ionisables et l'efficacité de l'ionisation électrospray ; les additifs (acide formique, acétate d'ammonium) conditionnent la sensibilité en LC-MS. En GC, le gaz porteur (He, H2, N2) fixe l'efficacité optimale. Donnée dans 3 mesures v2 (hors grille). | R1, R2 |
| **Programme d'élution (gradient de solvant ou programme de température du four)**<br/>`elution_program` |  | acquisition | Le gradient de phase mobile en HPLC et la rampe de température du four en GC déterminent temps de rétention et résolution ; sans eux, l'identification par temps de rétention et la séparation des isomères ne se reproduisent pas. Rarement détaillé dans les articles de matériaux. | R1 |
| **Détecteur (FID, TCD, UV à λ, indice de réfraction, diffusion de lumière, spectromètre de masse et analyseur)**<br/>`detector` |  | instrument | La réponse dépend du détecteur et du composé : un FID répond à peu près au nombre de carbones, un UV seulement aux chromophores, un TCD est nécessaire pour H2, CO, O2. Quantifier par les aires suppose des facteurs de réponse propres au détecteur. Donné dans 5 mesures v2 sur 6. | R1, R3 |
| **Source d'ionisation et polarité (ESI+, ESI−, APCI, impact électronique 70 eV)**<br/>`ionization_mode`<br/>*seulement si : détection par spectrométrie de masse* |  | acquisition | En spectrométrie de masse, la source et la polarité fixent quels composés sont vus et sous quelle forme (ion moléculaire, adduits, fragments) ; l'ionisation électrospray est très sensible aux effets de matrice étudiés par Matuszewski et coll. Essentiel dès qu'il y a couplage à la masse. Donné dans 1 mesure v2 (hors grille). | R2, R1 |
| **Transitions suivies en MRM (ion précurseur, ion produit, énergie de collision ; quantification et confirmation)**<br/>`mrm_transitions`<br/>*seulement si : MS/MS en mode MRM* | m/z | acquisition | En LC-MS/MS, la sélectivité repose sur les transitions choisies et sur le rapport des ions de quantification et de confirmation ; le guide SANTE en fait un critère d'identification des résidus. Essentiel pour toute quantification en MRM. | R1 |
| **Préparation (prélèvement, filtration, extraction de type QuEChERS, purification, dilution, conservation)**<br/>`sample_preparation` |  | échantillon | Dans un essai catalytique, le catalyseur doit être retiré et la réaction arrêtée au prélèvement ; dans un dosage de résidus, l'extraction et la purification fixent le recouvrement et l'effet de matrice. Une mauvaise préparation donne des concentrations biaisées malgré un étalonnage parfait. Donnée dans 4 mesures v2 (hors grille). | R1, R2 |
| **Étalonnage (étalons externes en solvant ou en matrice, plage, nombre de niveaux, facteurs de réponse ; étalons de masse molaire en SEC)**<br/>`calibration` |  | étalonnage | La concentration se lit sur l'étalonnage : un étalonnage en solvant pur appliqué à un extrait de matrice ignore l'effet de matrice, que le guide SANTE demande d'évaluer et de compenser (étalonnage en matrice). En SEC, les masses molaires sont relatives aux étalons (polystyrène le plus souvent) sauf détection par diffusion de lumière (ISO 16014). Donné dans 7 lignes v2 sur 10. | R1, R3, R4 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Débit de phase mobile ou de gaz porteur**<br/>`flow_rate` | mL/min | acquisition | Le débit fixe les temps de rétention et, en LC-MS, l'efficacité de désolvatation de la source. Donné dans 2 mesures v2 (hors grille). | R1 |
| **Température de la colonne (HPLC, SEC) ou de l'injecteur et du détecteur (GC)**<br/>`measurement_temperature` | °C | acquisition | La rétention varie avec la température de colonne en HPLC, et la SEC se fait à température contrôlée (parfois élevée pour les polyoléfines) ; en GC, une température d'injecteur trop basse condense les composés lourds. Donnée dans 2 mesures v2 (hors grille). | R3, R1 |
| **Volume injecté et mode d'injection (division, sans division en GC)**<br/>`injection_volume` | µL | acquisition | Le volume injecté et le rapport de division en GC fixent la quantité arrivant au détecteur, donc la sensibilité et la linéarité ; un volume trop grand déforme les pics. Donné dans 1 mesure v2 (hors grille). | R1 |
| **Conditions de la source (gaz et températures de séchage, tension capillaire, gaz de collision)**<br/>`ms_source_conditions` |  | acquisition | La réponse en électrospray dépend de ces réglages, qui varient entre appareils ; ils servent surtout à reproduire une méthode sur le même modèle. Donnés dans 2 mesures v2 (hors grille). | R2 |
| **Étalon interne (nature, quantité, étalon isotopiquement marqué)**<br/>`internal_standard` |  | étalonnage | Un étalon interne corrige les variations d'injection et de préparation ; en LC-MS, un analogue marqué isotopiquement compense aussi l'effet de matrice. En GC de produits catalytiques, il permet de convertir les aires en quantités sans dépendre du volume injecté. | R2, R1 |
| **Évaluation de l'effet de matrice (ajout après extraction, comparaison des pentes)**<br/>`matrix_effect_assessment` | % | étalonnage | En électrospray, les coextraits suppriment ou exaltent l'ionisation de l'analyte ; Matuszewski et coll. proposent de comparer des solutions dopées avant et après extraction et des étalons purs pour séparer recouvrement d'extraction et effet de matrice. Sans cette évaluation, une concentration de résidu peut être biaisée de plusieurs dizaines de pourcents. | R2, R1 |
| **Critères d'identification (fenêtre de temps de rétention, rapport d'ions, spectre de bibliothèque)**<br/>`identification_criteria` |  | traitement des données | L'attribution d'un pic à un composé repose sur la concordance du temps de rétention avec un étalon et, en masse, sur les ions et leurs rapports ; le guide SANTE fixe ces critères pour les résidus. Pour des produits de dégradation inconnus, une simple correspondance de bibliothèque GC-MS n'est qu'une hypothèse. | R1 |
| **Répétitions (injections, préparations indépendantes)**<br/>`replicates` |  | acquisition | La fidélité (écart-type relatif) et les limites de détection se calculent sur des répétitions déclarées ; le guide SANTE et ICH Q2(R2) en font des éléments de validation. Rarement données dans les articles de matériaux. | R1, R4 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Guide européen de validation et de contrôle qualité des dosages de résidus par chromatographie : étalonnage, effet de matrice, recouvrement apparent, critères d'identification (temps de rétention, ions), limites de quantification. Pas de handbook de chromatographie consulté dans ce lot.
- **R2** : Méthode de référence pour séparer recouvrement d'extraction et effet de matrice (dopage avant et après extraction, étalons purs) ; notions d'effet de matrice absolu et relatif.
- **R3** : Principes de la SEC : appareillage, étalonnage par étalons de polymères ou détection par diffusion de lumière (partie 5), calcul des masses molaires moyennes et des distributions, rapport d'essai. Titre complet reconstitué d'après les fiches des organismes de normalisation : à vérifier.
- **R4** : Validation : spécificité, linéarité, exactitude, fidélité, limites de détection et de quantification.
- **R5** : Définitions IUPAC des limites de détection et de quantification.

</details>
