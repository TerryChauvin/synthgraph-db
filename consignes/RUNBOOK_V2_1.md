# Consignes d'extraction, v2.1 (format 4)

Ce document **complète** `consignes/RUNBOOK.md` et `consignes/RUNBOOK_V2.md`. Leurs règles restent valables, mais ce document l'emporte en cas de différence. Il applique les décisions de l'utilisateur du 14/12/2026 : `grilles/A_TRANCHER.md`, `audits/v2/decisions_v2_1.md`. Les numéros entre parenthèses renvoient à ces décisions.

## 1. Fichiers et contrôle

- Sortie : `donnees/extractions_v2/<PMCID>.json`, avec `"format": 4`.
- Contrôle, à relancer jusqu'à 0 erreur : `SYNTHESE_EXTRACT_DIR=extractions_v2 SYNTHESE_DB=synthese_v2.db python3 -I programmes/load.py check <PMCID>`.
- Vocabulaire : `vocabulaire/contexte_agents.md` (version 3), à lire en entier avant d'écrire.
- Les grilles de référence `grilles/methodes/<méthode>.md` et `grilles/mesures/<technique>.md` justifient chaque case. Ouvre celles des méthodes et des techniques de l'article.

## 2. Grilles

### 2.1 Grille de synthèse (C1)

Pour chaque étape, le contrôle demande deux séries de cases :
- les **cases de l'action**, enrichies en v2.1 : par exemple `dissolve` (volume, température, agitation), `wash` (solvant, nombre de lavages, volume), `dry` (température, durée, atmosphère), `add` (débit, température, mode d'ajout), `filter` (taille de pore, type de filtre) ;
- les **paramètres essentiels de la grille de chaque méthode** de la voie (`methods`) qui sont rattachés à cette action. Dans le vocabulaire, ils apparaissent sous la méthode, par action.

Chaque case doit être dans l'un de ces trois cas :
1. **extraite** : paramètre de même nom, avec un suffixe de précision permis (`temperature_final`) ;
2. **non citée** (`not_stated`) : l'article ne donne pas l'information. Ces trous seront étudiés plus tard ;
3. **sans objet** (`not_applicable`, T1, C4) : la case n'a pas de sens pour cette voie.
   - Si la grille donne une condition (case marquée `*` dans le vocabulaire, attribut `applicable_if`) et que cette condition n'est pas remplie, une chaîne suffit : `"not_applicable": ["segmentation_fluid"]`.
   - Sinon, il faut une raison : `{"name": "stirring_speed", "why": "dépôt sous vide, pas de liquide"}`.
   - Ne mets jamais en « sans objet » une information que l'article aurait pu donner : c'est un trou, donc `not_stated`.

L'identité et la pureté des réactifs ne sont pas des cases. Ce sont des champs du réactif (8) : `name`, `amount`, `purity`, `supplier`, chacun avec sa citation. Si la quantité, la pureté ou le fournisseur sont à des endroits différents de l'article, utilise `amount_quote`, `purity_quote` et `supplier_quote`.

La calcination ou le recuit final est une étape de la méthode `thermal_treatment`, ajoutée à `methods` (4). Seul le retrait d'un gabarit reste dans `templating`.

### 2.2 Grille de mesure

Les réglages attendus d'une technique sont les **réglages essentiels de sa grille** (liste sous la technique dans le vocabulaire). La règle est la même que pour la synthèse : chaque réglage est dans `settings`, dans `not_stated` ou dans `not_applicable`.

- **Un réglage = une grandeur** (40). « 40 kV, 40 mA » donne deux réglages, sauf si le vocabulaire définit un réglage composé, comme `xray_tube_voltage_current`. Les réglages fourre-tout `measurement_conditions`, `method` et `analysis_method` sont obsolètes et refusés. Utilise à la place `concentration_assay`, `probe_configuration`, `density_principle`, `scattering_mode`, `profilometer_principle`, `apatite_detection` ou `uptake_detection`.
- **EDS** (30, 31) : la mesure EDS porte `"linked_measurement": "<id de la mesure MEB ou MET>"`. Les teneurs en C, N, O, B et F sont marquées semi-quantitatives au chargement. Indique l'élément dans le champ `element` du résultat.

## 3. Nouvelles clés du format 4

### 3.1 Voie de référence pour les témoins (C2)

Un témoin commercial ou un échantillon de référence que les auteurs n'ont pas synthétisé (P25, Pt/C commercial, antibiotique de référence) reçoit **sa propre voie** :

```json
{"label": "P25", "kind": "reference", "material": {"name": "TiO2 P25"}, "quote": "…",
 "supplier": "Evonik", "supplier_quote": "commercial TiO2 (P25, Evonik)",
 "characterizations": [...], "outcomes": [...]}
```

Cette voie n'a pas d'étapes, pas de `methods` et pas de rendement. Ses résultats ne vont **jamais** sur la voie du matériau synthétisé. `comparisons` reste réservé aux valeurs de la littérature. Si l'article ne nomme pas le fournisseur, mets `"not_stated": ["supplier"]`.

### 3.2 Mesures de niveau article (C3)

Une mesure décrite une fois pour toute la série, par exemple dans la section « Characterization », va dans la liste de premier niveau `"article_measurements"`. Elle a le même format qu'une entrée de `characterizations` (`id`, `technique`, `settings`, `not_stated`…). Un résultat de **n'importe quelle voie** peut la viser avec `measured_by`.

Si une voie a été mesurée autrement (par exemple à une autre tension), elle reçoit sa propre mesure avec `"overrides": "<id de la mesure d'article>"`. Ses `settings` remplacent alors ceux de la mesure commune. Ne recopie jamais une mesure commune sur chaque voie.

### 3.3 Unités (T7, R2)

- Recopie **l'unité de l'article**, quelle qu'elle soit (M, mmol/L, mg/mL, tr/min…). `load.py` convertit lui-même en SI : température, durée, pression, vitesse de chauffe et concentrations.
- Si l'article ne donne pas d'unité mais qu'elle est **sans ambiguïté** (« 2θ = 25.3 », « calcined at 550 for 2 h »), ajoute-la avec `"unit_inferred": true`, **et** ouvre un doute dont le texte contient « unité ». Si elle est ambiguë (« concentration of 5 »), ne mets pas d'unité et ouvre seulement le doute.
- Choix du nom selon la grandeur : `molar_concentration` ou `mass_concentration`, `centrifuge_speed` (tr/min) ou `centrifuge_rcf` (× g), `pore_volume_ratio` (sans unité, rapporté au volume poreux) ou `liquid_solid_ratio` (mL/g), `relative_humidity` (et non `atmosphere`).

### 3.4 Valeurs lues sur une figure (R1)

`from_figure` donne la figure de l'article (`"Fig. 3b"`, `"Figure S4"`), jamais `true`. Une valeur lisible sur une figure, comme la tension MEB affichée sur le bandeau d'une image, est extraite de cette façon : elle n'est pas « non citée ».

### 3.5 Rendements et grandeurs mesurées sur le produit (T3)

Le rendement, la charge réelle en métal, le taux d'échange, le taux de conversion et la croissance par cycle (ALD) sont des **résultats** (`outcomes`), pas des paramètres d'étape.

### 3.6 Sources de la méthode

`method_sources[].role` prend l'une de ces valeurs : `protocole_complet`, `protocole_adapte`, `methode_mesure`, `donnee_comparaison`, `fondement_theorique`, `materiau_de_depart`. `autre` est refusé. Les propriétés de `comparisons` sont des noms du vocabulaire.

## 4. Règles de classement

### Méthode (16, 1, 2, 3)

| Cas | Méthode |
|---|---|
| Un seul cation constitutif ; un autre cation à moins de 5 % at. des cations | `precipitation`, réactif au rôle `dopant` |
| Au moins deux cations à 5 % at. ou plus | `coprecipitation` |
| Extrait biologique, seul réducteur ou seul stabilisant | `green_synthesis` |
| Extrait présent mais NaBH4, citrate, hydrazine ou une base fait la réaction | méthode du vrai réactif, extrait au rôle d'additif |
| SILAR, dépôt électrophorétique | `solution_film_deposition` (préciser la variante dans `method`) |
| Pechini ou voie citrate | `sol_gel`, sauf auto-inflammation décrite → `solution_combustion` |
| MOF ou COF cristallisé en solution à 40 °C au plus, sans enceinte fermée | `room_temperature_crystallization` |
| Activation au CO2, à la vapeur ou à l'air | `physical_activation` (KOH, ZnCl2, H3PO4 → `chemical_activation`) |

Calcule la fraction de dopant à partir des quantités extraites (moles du sel × nombre de cations). Si les quantités manquent, garde le mot de l'auteur et ouvre un doute. `load.py` ne fait pas ce calcul : il demanderait les masses molaires.

### Technique (42)

| Cas | Technique |
|---|---|
| Impédance d'une électrode dans un électrolyte liquide | `electrochemistry` |
| Impédance d'un solide entre deux contacts, sans liquide | `impedance_spectroscopy` |
| Isotherme de CO2 à 273 K exploitée pour les micropores (NLDFT, Dubinin) | `BET` |
| Isotherme de CO2 à 273 K exploitée pour la capacité ou la sélectivité | `vapor_adsorption_test` |
| ATG, ATD, DSC | `thermal_analysis` (l'ancien nom `TGA` reste un synonyme) |

### Propriété

- **Taille issue de la DRX** (Scherrer, Williamson-Hall) : toujours `crystallite_size`, même si l'auteur écrit « particle size » (26). La citation garde son mot. Le contrôle refuse `particle_size` lié à une mesure DRX.
- **Affinement structural** (Rietveld ou PDF) : `structure_fit` ; c'est la technique liée qui dit lequel (28).
- **Magnétisme** : `saturation_magnetization`, `remanent_magnetization`, `coercivity`, `blocking_temperature` (35). `magnetic` est obsolète.
- **RPE** : `g_factor`, `spin_concentration`.

## 5. Réponse finale

Comme en v2, avec en plus :
- le nombre de cases `not_applicable` ;
- le nombre de voies `reference` ;
- le nombre de mesures de niveau article ;
- le nombre d'unités ajoutées (`unit_inferred`).
