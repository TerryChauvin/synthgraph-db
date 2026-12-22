# Grilles et format v2.1 : décisions proposées (14/12/2026)

Sources : `grilles/A_TRANCHER.md` (45 points) et `audits/v2/rapport.md` (6 défauts). Rien n'est modifié dans le dépôt tant que ces décisions ne sont pas validées. Pour valider, répondre « OK » ou donner les numéros à changer (ex. « 11 : deux grilles »).

Principe directeur appliqué partout : **un nom = un sens physique** (même unité, même grandeur), **une grille par méthode quand le geste est le même**, et **ce qui se mesure sur le produit va dans les résultats, jamais dans les paramètres d'étape**.

## A. Décisions transversales (regroupent plusieurs points)

| # | Points | Décision proposée | Pourquoi |
|---|---|---|---|
| T1 | 10, 20, 39 | Ajouter l'attribut `applicable_if` (texte court + clé machine, ex. `{"param":"flow_regime","equals":"segmented"}`) aux paramètres et réglages ; avec le troisième état `not_applicable` de la v2.1 (défaut 4). Une seule grille par méthode, pas de sous-grilles. | Les sous-grilles multiplient les grilles (PVD, exfoliation, échange d'ions, dépôt en solution) et dupliquent 70 % des cases. Le couple `applicable_if` + `not_applicable` distingue enfin « l'article ne le dit pas » (trou à combler) de « n'a pas de sens » (pas un trou), indispensable pour l'imputation future. |
| T2 | 5, 15, 24 | Créer l'action `reduce` (chimique ou sous gaz, champs `reducing_agent`, `atmosphere`, `temperature`, `duration`). Créer aussi `intercalate` et `plasma_treat`. **Pas** d'action `laser_ablate` : c'est une méthode (`laser_ablation` existe déjà). Élargir `solvent_extraction` au retrait de gabarit. | `reduce` est demandée par trois lots indépendants (GO, catalyseurs, métaux) : signe d'un vrai besoin. `laser_ablate` ferait doublon avec la méthode. |
| T3 | 6, 14, 23 | `yield`, `actual_metal_loading`, `exchange_degree`, `conversion_degree`, croissance par cycle ALD → **résultats** (propriétés du produit), retirés des grilles d'étape. La grille peut les citer en « résultat attendu » pour guider l'extracteur. | Ce sont des mesures sur le produit, pas des réglages que le chimiste choisit. Les mettre en paramètre fausserait le lien variation → effet. |
| T4 | 4, 17 | Calcination et recuit finaux décrits **uniquement** par `thermal_treatment` (cumulable) ; seule exception : la calcination de retrait de gabarit dans `templating`. | Évite 30 copies des mêmes cases ; une voie = méthode principale + `thermal_treatment` en étape. |
| T5 | 33, 34, 41 | Règle : un nom est réutilisé seulement si la grandeur et l'unité sont les mêmes ; sinon nom propre. Donc : **fusionner** `analysis_area` (EDS/XPS), `background_subtraction`, `flow_rate` (débit volumique, toute technique), `internal_standard`, `calibration_reference`, `active_area`, `adsorbate` (élargi à « espèce adsorbée ou soluté »). **Noms propres** : `takeoff_angle` reste XPS seul (OK, c'est sa définition), `objective_magnification` (Raman/optique, ≠ grandissement MEB), `excitation_source` (PL, ≠ `light_source` photocatalyse), `carrier_gas` (GC/TGA, ≠ `mobile_phase` liquide), `molecular_cross_section` (σm, au lieu de `calculation_constant`, trop générique), `particles_counted` élargi aux particules uniques. | `magnification` d'un objectif (×50) et d'un MEB (×50 000) ne se comparent pas ; `calculation_constant` viole la règle « aucun nom générique ». |
| T6 | 9 | `base_concentration` fusionné dans `precipitant_concentration` (voies liquides à précipitation) ; `mineralizer_concentration` gardé pour l'hydrothermal (le minéralisateur n'est pas toujours une base : F⁻). `structure_directing_agent` absorbe `template_or_additive` (fourre-tout). `flow_rate` et `degassing` réutilisés comme paramètres d'étape (même sens). | Deux rôles chimiques réels (précipiter / dissoudre-recristalliser) ; trois noms pour deux sens. |

## B. Points restants, un par un

| # | Sujet | Décision proposée | Pourquoi |
|---|---|---|---|
| 1 | Pechini / citrate | Accepter : `sol_gel` ; `solution_combustion` seulement si l'article décrit une auto-inflammation (combustion, flamme, « auto-ignition »). | Critère observable dans le texte, donc reproductible entre extracteurs. |
| 2 | MOF/COF à l'ambiante | Créer `room_temperature_crystallization` (solution, T ≤ 40 °C, sans enceinte fermée), définition stricte. | `self_assembly` mélange micelles et MOF : grille sans case utile (modulateur, rapport métal/ligand). |
| 3 | Activation CO2/vapeur | Méthode `physical_activation` à part. | Paramètres différents (gaz oxydant, débit, burn-off) vs agent chimique / rapport massique. |
| 7 | `jar_fill_fraction` | Accepter, distinct de `fill_fraction`. | Effets physiques opposés (énergie de broyage vs pression autogène). |
| 8 | Réactifs | Champs du réactif (`identity`, `amount`, `purity`, `supplier`), pas cases de grille ; et **une citation par champ** (cf. défaut 6). | Un réactif a plusieurs attributs ; le défaut v2 « pureté perdue » vient d'une seule citation par réactif. |
| 11 | `thermal_decomposition` | Une grille, régime `solution`/`solid` en paramètre essentiel, cases propres via `applicable_if` (T1). | Même geste chimique ; T1 gère les différences. |
| 12 | ICTAC transposé | Accepter **en recommandé, pas essentiel**, avec source marquée « transposée ». | Pertinent (masse, débit, creuset) mais non normatif pour la préparation. |
| 13, 19, 25, 37 | Sources manquantes | Accepter tel quel ; marquer ces paramètres `source: aucune` dans le JSON (visible dans les pages). Aucune affirmation sans source ne revient. | Honnêteté de la grille ; à compléter plus tard depuis le PC (handbooks payants). |
| 16 | Cas limites | Dopant < 5 % at. → `precipitation` avec réactif dopant (`coprecipitation` = ≥ 2 cations constitutifs) ; extrait végétal → `green_synthesis` seulement s'il est le seul réducteur/stabilisant ; créer `silar` et `electrophoretic_deposition` si le corpus en contient (à compter avant) ; MOF/polymères de coordination exclus de `polymerization` : confirmé. | Critères quantifiables ; évite de créer des grilles vides. |
| 18 | Koda 2003, IUPAC PANI | Type `recommandation` (nouveau) plutôt que `norme`. | Ni ISO ni ASTM ; ce sont des protocoles de référence. Voir 36. |
| 21 | Noms de réacteur | Un seul `reactor_type` (valeurs contrôlées : autoclave, four tubulaire, réacteur CVD…), + `vessel_material` séparé. | Même question pour le chimiste : « dans quoi ». La matière (PTFE, quartz) est une autre grandeur. |
| 22 | Rapport liquide/solide | Deux noms : `pore_volume_ratio` (sans dimension, imprégnation) et `liquid_solid_ratio` (mL/g). | Unités différentes, donc deux grandeurs (règle T5). |
| 26 | Taille XRD | Accepter : Scherrer → `crystallite_size`, `particle_size` retiré de XRD. | Erreur physique fréquente dans les articles ; la distinguer ajoute de la valeur. |
| 27 | Liens propriété → technique | Accepter les 6 extensions. | Toutes physiquement valides. |
| 28 | Ajustement PDF | Créer `pdf_fit`. | Rw de PDF ≠ Rwp de Rietveld (espace réel vs réciproque). |
| 29 | XRR, EELS, EBSD, SANS, GISAXS | Créer seulement celles présentes dans le corpus (compte à faire par recherche dans `corpus/text`, sans agent). | Pas de grille sans usage. |
| 30 | `host_microscope` | Lien vers la mesure MEB/MET (`measured_with`), pas réglage. | Évite de recopier tension, distance de travail ; cohérent avec les mesures de niveau article (défaut 3). |
| 31 | Éléments légers EDS | Oui : marqueur `semi_quantitative: true` automatique pour C, N, O, B, F en EDS. | Conforme ISO 22309 ; information utile au chimiste. |
| 32 | Sources à confirmer | Ajouter à la liste de vérification PC (`verifier_dois.py`). | Pas vérifiable depuis le cloud. |
| 35 | Propriétés manquantes | Créer `g_factor`, `spin_concentration`, `total_organic_carbon` ; aimantation en propriétés propres `saturation_magnetization`, `coercivity`, `blocking_temperature`, `remanent_magnetization`. | Les suffixes cassent la fusion par synonymes et la recherche. |
| 36 | Notes de fabricants | Nouveau type `note_technique` ; avec 18, les types deviennent : article, revue, livre, norme, recommandation, note_technique. | Ne pas surestimer une note commerciale en « norme ». |
| 38 | Incident lot B | Rien à décider ; contrôle de non-régression : comparer les références au commit fc260cd9 à l'intégration. | — |
| 40 | Fourre-tout remplacés | Accepter ; c'est aussi le défaut 5. | Cohérent avec l'interdiction des noms génériques. |
| 42 | Frontières | Accepter les trois : impédance électrolyte liquide → `electrochemistry` ; CO2 273 K → `BET` si le but est la porosité, `vapor_adsorption_test` si capacité/sélectivité (but déclaré par l'article) ; ATD/DSC dans `TGA` **renommée** `thermal_analysis`. | Le nom `TGA` pour une DSC induirait en erreur. |
| 43 | Perte par réflexion | Accepter ; épaisseur et taux de charge essentiels. | RL n'a pas de sens sans eux. |
| 44 | 8 propriétés nouvelles | Accepter ; remplacer le test « dans le vocabulaire » par préfixe par une égalité exacte + table de synonymes. | Le cas `yield_stress` montre que le préfixe est faux. |
| 45 | ISO 23317:2025 | Rien à décider. | — |

## C. Défauts du format v2 → v2.1

| # | Défaut | Décision proposée |
|---|---|---|
| 1 | Grilles des actions courantes trop pauvres | Remplacer les cases des actions par les grilles validées (`grilles/`) et enrichir les 15 actions les plus employées (température, durée, vitesse d'agitation, volume, débit d'ajout, nombre de lavages, solvant de lavage). Objectif mesuré : ≥ 3,3 cases par étape. |
| 2 | Témoins sans place | Voie `kind: reference` (sans étapes ; fournisseur, référence produit, pureté), portant mesures et résultats ; `comparisons` reste réservé à la littérature. |
| 3 | Mesures dupliquées | Mesures de niveau article (`article_measurements`), visables par `measured_by` depuis toute voie ; une mesure de voie peut surcharger un réglage. |
| 4 | Pas de « sans objet » | Troisième état `not_applicable`, autorisé seulement si la case porte un `applicable_if` non satisfait ou une justification courte. |
| 5 | Réglages fourre-tout | Supprimer `measurement_conditions`, `method`, `analysis_method` génériques ; refus dans `load.py` d'une valeur qui énumère plusieurs grandeurs (≥ 2 unités différentes). |
| 6 | Contrôles `load.py` | Les cinq points : nombres signés et milliers avec espace ; nombres en lettres ; citations courtes acceptées si elles sont une cellule de tableau ; une citation par champ de réactif ; contrôle des noms dans `comparisons` et du champ `role` de `method_sources` (liste fermée). |
| règle | Réglage lu sur une figure | Accepté s'il est lisible sur l'image, avec `source: figure` ; jamais « non cité » s'il est sur la figure. |
| règle | Unité absente de l'article | Interdit d'en ajouter une ; valeur rangée sans unité + doute. |

## D. Ordre de mise en œuvre après validation (tout sans agent sauf l'étape 5)

1. Noter les décisions dans `grilles/A_TRANCHER.md` et les appliquer aux JSON des grilles (script, puis `grilles/rendre.py`).
2. Remplacer les cases de `vocabulaire/initial.py` par les grilles validées ; renommages et fusions (T5, T6, 21, 22, 35, 42) avec table de synonymes pour les anciennes extractions.
3. Format v2.1 dans `load.py` (C2, C3, C4, C5, C6) + tests sur les 50 extractions v2 existantes (doivent encore charger, aux renommages près).
4. Mettre à jour `RUNBOOK_V2.md` → `RUNBOOK_V2_1.md`.
5. Test sur 10 des 50 publications (≈ 2,5 M jetons, 3 agents), comme prévu par le rapport.

Chaque étape : commit sur une branche, PR, à valider par l'utilisateur.

## E. Ajout après le contrôle automatique des grilles (voir `controle_grilles.md`)

| # | Constat | Décision proposée |
|---|---|---|
| T7 | 75 noms portent des unités différentes selon la grille. La plupart sont des écritures d'une même grandeur (`tr/min`/`rpm`, `mg/cm2`/`mg/cm²`), mais certains noms couvrent plusieurs grandeurs : `concentration` (12 unités : molaire, massique, %), `centrifuge_speed` (g et tr/min), `deposition_rate` (Å/cycle et nm/s), `yield` (% et g/h), `atmosphere` (% HR), `precursor_identity` (sccm), `solvent` et `substrate` avec unité. | Une unité canonique par nom (+ variantes admises, converties par `load.py`) ; scinder les noms qui mélangent des grandeurs : `molar_concentration` / `mass_concentration`, `centrifuge_rcf` (g) / `centrifuge_speed` (tr/min), `growth_per_cycle` (ALD) / `deposition_rate`, `relative_humidity` sorti de `atmosphere` ; retirer l'unité des paramètres qualitatifs. |
| T8 | 22 paramètres sans référence (dont 4 essentiels : encre d'électrode ×3, protocole d'exposition des capteurs), 6 références jamais citées, 37 références sans DOI ni URL (livres surtout). | Marquer `source: aucune` les 22 (cf. points 13/19/25) ; supprimer ou rattacher les 6 orphelines ; compléter ISBN pour les livres. |

## F. Validation (14/12/2026)

Validées par l'utilisateur dans l'artefact de décision : 27 au premier tour, les 9 autres au deuxième tour, après des explications plus détaillées (enjeux et exemples). Ce qui a changé au deuxième tour :

- **28** : pas de propriété `pdf_fit` (la PDF n'est utilisée que dans 2 articles sur 500). `rietveld_fit` devient `structure_fit`, et la technique liée distingue PDF et Rietveld.
- **R2** : on peut ajouter une unité seulement si elle est sans ambiguïté (par exemple « 2θ = 25.3 » ou « calcined at 550 »). Elle est alors marquée `unit_inferred: true` et accompagnée d'un doute. Une valeur ambiguë (« concentration of 5 ») reste sans unité, avec un doute.
- **16** : la fraction du dopant est calculée à partir des quantités de réactifs. On ne crée pas de grille pour SILAR (1 article) ni pour le dépôt électrophorétique (3 articles) : les deux vont dans `solution_film_deposition`.
- **18** : sur 97 références classées « norme », 37 n'en sont pas. Elles deviennent des recommandations, des notes techniques ou des ouvrages de référence.

Notes ajoutées par l'utilisateur :

- **T7** : l'extracteur garde l'unité de l'article, et `load.py` la convertit.
- **R1** : pour une valeur lue sur une figure, on cite la figure de l'article (par exemple « Fig. 3b »).
