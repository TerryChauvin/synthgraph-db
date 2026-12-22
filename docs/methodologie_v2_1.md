<!-- langues --><p align="center"><a href="en/methodology_v2_1.md">English</a> · <b>Français</b> · <a href="es/methodology_v2_1.md">Español</a></p>

# Méthodologie v2.1 : des grilles de référence pour la synthèse et la mesure

<p><a href="../README.fr.md">← Retour à la v1</a> · Version de travail du 16/12/2026, à valider</p>

Cette page fait suite à la [méthodologie de la v1](../README.fr.md). Elle explique **pourquoi** la base a besoin de grilles, **comment** les grilles de synthèse et de mesure ont été construites et structurées, **quels problèmes** leur construction a fait apparaître, et **comment** chacun a été résolu. Seules les décisions structurantes, celles qui fixent une règle, sont présentées ; chacune a un encadré « Plus de détails » qui donne le raisonnement.

> **Statut.** Les grilles sont « proposées » : relues et arbitrées par l'auteur du projet, pas encore par des experts extérieurs. Le format v2.1 a été testé sur 50 publications (§ 7). Les fichiers cités sont ceux de la [PR 29](https://github.com/TerryChauvin/synthgraph-db/pull/29) (grilles, vocabulaire v3, `load.py` format 4) et de sa suite (`methodologie/RUNBOOK_V2_1.md`).

## Sommaire

1. [D'où l'on part : ce que la v1 a montré](#1-doù-lon-part--ce-que-la-v1-a-montré)
2. [Un premier essai : la v2 et le vocabulaire contrôlé](#2-un-premier-essai--la-v2-et-le-vocabulaire-contrôlé)
3. [Ce qu'est une grille](#3-ce-quest-une-grille)
4. [Comment les grilles ont été construites](#4-comment-les-grilles-ont-été-construites)
5. [Les problèmes trouvés et leur solution](#5-les-problèmes-trouvés-et-leur-solution)
6. [L'extraction v2.1 : comment une grille est remplie](#6-lextraction-v21--comment-une-grille-est-remplie)
7. [Comment on vérifie que cela marche](#7-comment-on-vérifie-que-cela-marche)
8. [Ce qui reste ouvert](#8-ce-qui-reste-ouvert)
9. [Où trouver chaque pièce](#9-où-trouver-chaque-pièce)

---

## 1. D'où l'on part : ce que la v1 a montré

La v1 a extrait 500 publications en libre accès, avec une citation mot pour mot derrière chaque valeur et deux critiques indépendantes par article. Elle est **fidèle** : ce qu'elle contient, l'article le dit. Mais l'audit de la v1 (§ 8 de la [méthodologie v1](methodologie_v1.md)) a montré qu'elle n'est pas **complète de façon contrôlable** :

| Constat sur la v1 | Conséquence pour un chimiste |
|---|---|
| La liste de vérification est définie par type d'étape, pas par méthode. Deux voies d'une même méthode ne partagent que 39 % de leurs paramètres. | Impossible de comparer deux synthèses hydrothermales sur les mêmes critères. |
| Refroidissement, débit de gaz, répétitions, puissance, taux de remplissage d'autoclave ne sont **jamais cherchés**. | Un paramètre absent de la base ne dit pas si l'article l'omet ou si personne ne l'a cherché. |
| 67 % des mesures de composition, 65 % des XPS, 52 % des BET n'ont ni conditions de mesure ni résultat rattaché. | Une valeur de surface spécifique sans dégazage ni domaine de pression ne se compare pas. |
| Vocabulaire libre : 682 noms de paramètres, 16 577 noms de propriétés, nettoyés après coup. | La recherche « tous les band gaps » dépend d'expressions régulières. |

D'où l'idée directrice de la suite : **pour chaque méthode de synthèse et chaque technique de mesure, une grille stricte de ce qu'il faut savoir pour refaire le geste.** Chaque case de la grille est ensuite soit remplie avec sa citation, soit déclarée absente de l'article, soit déclarée sans objet. Un trou devient une donnée.

## 2. Un premier essai : la v2 et le vocabulaire contrôlé

Avant de construire les grilles, une v2 a testé la seconde moitié de l'idée : un **vocabulaire contrôlé** appliqué dès l'extraction (l'agent choisit un nom dans la liste, ou en propose un avec sa définition). Test sur 50 publications déjà extraites en v1, en octobre 2026 ([rapport](../audits/v2/rapport.md)) :

| | v1 (4 passes) | v2 (1 passe) |
|---|---|---|
| Cellules de tableaux reprises | 71,6 % | 95,6 % |
| Noms dans le vocabulaire (propriétés) | 15 % | 100 % |
| Constats de la critique de fidélité (10 publications) | 84 | 42 |
| Jetons par publication (médiane) | 640 k | 233 k |

La v2 était plus complète, aussi juste et trois fois moins chère. Mais elle a révélé **six défauts de conception** qui ont donné le cahier des charges de la v2.1 : grilles des actions courantes trop pauvres, pas de place pour les témoins commerciaux, mesures recopiées sur chaque échantillon, pas d'état « sans objet », réglages fourre-tout (`measurement_conditions`), contrôles numériques trop stricts ou trop laxistes. Le premier défaut, le plus lourd, demandait de vraies grilles.

## 3. Ce qu'est une grille

Il y a deux familles de grilles, reliées par les propriétés.

```mermaid
flowchart LR
  subgraph S["Grille de méthode de synthèse (43)"]
    M["Méthode<br/>ex. hydrothermal"] --> ET["Étapes types<br/>dissoudre, mélanger, traiter en autoclave, refroidir, laver, sécher"]
    ET --> P["Paramètres<br/>essentiels / recommandés"]
  end
  subgraph Me["Grille de technique de mesure (45)"]
    T["Technique<br/>ex. XRD"] --> R["Réglages<br/>essentiels / recommandés"]
    T --> PR["Propriétés que la technique produit<br/>phase, taille de cristallite, paramètre de maille"]
  end
  P -- "fabrique" --> E(("Échantillon"))
  E -- "est mesuré par" --> T
  PR -- "valeur portée par" --> E
```

Chaque paramètre ou réglage d'une grille porte :

| Champ | Rôle | Exemple (hydrothermal, `fill_fraction`) |
|---|---|---|
| `nom` | nom du vocabulaire contrôlé, un seul sens physique | `fill_fraction` |
| `libelle`, `unite` | ce qu'on lit, dans quelle unité canonique | Taux de remplissage de l'autoclave, % |
| `niveau` | `essentiel` (sans lui, on ne refait pas la synthèse ou on change de produit) ou `recommande` | essentiel |
| `etape` | étape type à laquelle il se rattache | `hydrothermal_treatment` |
| `justification` | 2 à 6 phrases : pourquoi il compte, dans quel sens il agit, ordres de grandeur, ce que les articles omettent | pression autogène, état du fluide, sécurité |
| `sources` | références de la grille (handbook, revue, article fondateur, norme) | Byrappa et Yoshimura, *Handbook of Hydrothermal Technology* |
| `applicable_if` | condition qui rend la case sans objet si elle n'est pas remplie (§ 5.2) | — |

Les grilles complètes sont lisibles une par une dans [`grilles/`](../grilles/README.md) (pages Markdown et sources JSON).

| | Méthodes de synthèse | Techniques de mesure |
|---|---|---|
| Grilles | 43 (dont 2 créées par les décisions, à rédiger) | 45 |
| Paramètres ou réglages | 863, dont 502 essentiels | 662, dont 366 essentiels |
| Propriétés rattachées | — | 275 |
| Références de fond | 298 | 256 |
| Cases conditionnelles (`applicable_if`) | 9 | 104 |

Exemple, XRD : 23 réglages dont 14 essentiels (rayonnement, géométrie, préparation de l'échantillon, domaine angulaire, pas, temps de comptage, étalon instrumental, fiche de référence, ajustement de profil, méthode de quantification des phases, méthode de calcul de la taille…).

## 4. Comment les grilles ont été construites

```mermaid
flowchart TD
  A["Liste des méthodes et techniques<br/>du corpus v1 (500 publications)"] --> B["Rédaction par agents Opus<br/>consigne commune, une grille par fichier"]
  B --> C["Contrôle automatique<br/>sources citées, unités par nom, doublons"]
  C --> D["Vérification des sources<br/>DOI contre Crossref"]
  D --> E["45 points à trancher<br/>+ 6 défauts de la v2"]
  E --> F["Décisions de l'auteur<br/>2 tours, 36 points, tous validés"]
  F --> G["Application par script<br/>grilles, vocabulaire v3, load.py format 4"]
  G --> H["Test d'extraction sur 50 publications"]
```

1. **Partir du corpus.** Les méthodes et techniques à couvrir sont celles que la v1 a rencontrées dans les 500 publications : pas de grille sans usage.
2. **Rédiger avec une consigne unique** ([`grilles/CONSIGNE.md`](../grilles/CONSIGNE.md)). Sept agents Opus (≈ 3,1 M jetons) ont rédigé une grille par méthode ou technique : définition, périmètre et frontière avec les méthodes voisines, étapes types, paramètres justifiés, références. Règle de la consigne : **aucune affirmation sans source**, et une source marquée « à vérifier » tant que son DOI n'est pas contrôlé.
3. **Contrôler par script** ([`v2_1/controle_grilles.md`](v2_1/controle_grilles.md)) : 1 538 cases et 556 références lues. Le contrôle a trouvé 75 noms qui portaient des unités différentes d'une grille à l'autre, 22 paramètres sans source, 6 références jamais citées.
4. **Vérifier les sources.** Les DOI cités par les agents sont contrôlés contre Crossref (sur les critiques de la v1 : 2 DOI corrigés, 1 source inventée détectée et sa critique refaite). Pour les grilles, la vérification se fait depuis le poste de l'auteur (`grilles/verifier_dois.py`), car Crossref n'est pas joignable depuis le cloud.
5. **Rassembler les désaccords.** Les agents ont noté 45 points qu'ils ne pouvaient pas trancher seuls (doublons de noms, frontières entre méthodes, actions manquantes) dans [`grilles/A_TRANCHER.md`](../grilles/A_TRANCHER.md), auxquels s'ajoutent les 6 défauts de la v2.
6. **Décider.** Chaque point a été présenté avec un schéma et ses arguments pour et contre, puis validé ou renvoyé « à revoir » par l'auteur. Deux tours ont suffi (14/12/2026) : 27 points validés au premier tour, les 9 restants révisés puis validés au second.
7. **Appliquer sans agent.** Les décisions sont appliquées par script aux grilles (`grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py`), au vocabulaire (version 3, 968 entrées) et aux contrôles (`load.py`, format 4). Les 50 extractions v2 existantes doivent encore se charger après coup, aux renommages près : c'est le test de non-régression.

<details>
<summary><b>Plus de détails : pourquoi des agents rédigent, et pourquoi ce n'est pas suffisant</b></summary>

Rédiger 88 grilles justifiées et sourcées à la main demanderait des mois. Un agent qui a lu les handbooks et les articles fondateurs produit en quelques minutes une première version argumentée. Le risque est connu : une source plausible mais inventée, une justification qui dit plus que la source. D'où trois garde-fous : la consigne impose une source par paramètre et un marqueur « à vérifier » ; un script contrôle la cohérence entre grilles (ce qu'un agent isolé ne voit pas) ; et aucune grille ne passe « validée » sans relecture humaine. La relecture par des spécialistes extérieurs, à partir de fiches PDF par famille, est l'étape suivante (§ 8).

</details>

## 5. Les problèmes trouvés et leur solution

Trois principes résument les décisions ; les sections qui suivent les détaillent.

> 1. **Un nom = un sens physique** : même grandeur, même unité.
> 2. **Une grille par méthode quand le geste est le même** ; les différences passent par des cases conditionnelles, pas par des sous-grilles.
> 3. **Ce qui se mesure sur le produit va dans les résultats**, jamais dans les paramètres de synthèse.

### 5.1 Un même nom pour des grandeurs différentes

**Problème.** Le contrôle automatique a trouvé 75 noms à unités divergentes. La plupart sont des écritures d'une même grandeur (`rpm` et `tr/min`), mais certains noms couvraient plusieurs grandeurs : `concentration` (molaire, massique, %), `centrifuge_speed` (× g et tr/min), `deposition_rate` (Å/cycle et nm/s), `atmosphere` (gaz et humidité relative). À l'inverse, `magnification` désignait à la fois un objectif de microscope (× 50) et un MEB (× 50 000).

**Solution.** Un nom est réutilisé seulement si la grandeur et l'unité sont les mêmes ; sinon il a son propre nom. `concentration` devient `molar_concentration` et `mass_concentration` ; `centrifuge_speed` (tr/min) et `centrifuge_rcf` (× g) ; `growth_per_cycle` (ALD) et `deposition_rate` ; `relative_humidity` sort de `atmosphere` ; `objective_magnification` se distingue du grandissement MEB. À l'inverse, des réglages identiques entre techniques sont fusionnés (`flow_rate`, `internal_standard`, `calibration_reference`, `active_area`). Chaque nom a une unité canonique ; l'extracteur recopie l'unité de l'article et `load.py` convertit.

<details>
<summary><b>Plus de détails : pourquoi l'extracteur ne convertit pas lui-même</b></summary>

La règle de la v1 « la citation fait foi » est conservée : la valeur stockée est celle de la citation. Si l'agent convertissait 1 400 rpm en × g, il lui faudrait le rayon du rotor, que l'article ne donne presque jamais : il inventerait. La conversion est donc faite par le code, seulement quand elle est univoque, dans une colonne séparée. Si l'article n'écrit pas l'unité mais qu'elle ne fait aucun doute (« calcined at 550 for 2 h »), l'agent l'ajoute avec `unit_inferred: true` et un doute ; si elle est ambiguë, la valeur reste sans unité, avec un doute.

</details>

### 5.2 « Non cité » et « sans objet » étaient confondus

**Problème.** Une grille de méthode doit couvrir des variantes : une synthèse en flux segmenté a des cases que le flux continu n'a pas ; une XRD sans calcul de taille n'a pas de constante de Scherrer. Deux réponses étaient possibles : multiplier les sous-grilles (PVD, exfoliation, dépôt en solution…), qui dupliquaient environ 70 % des cases ; ou garder une grille et marquer certaines cases conditionnelles. Sans état « sans objet », une case inutile apparaissait comme un trou de l'article.

**Solution.** Une seule grille par méthode ou technique, avec un attribut `applicable_if` sur les cases conditionnelles (ex. `scherrer_constant` seulement si une taille de cristallite est rapportée), et **trois états** pour chaque case essentielle :

```mermaid
flowchart TD
  Q0{"La case a-t-elle un sens<br/>pour cette voie ou cette mesure ?"}
  Q0 -- "non (condition non remplie,<br/>ou raison écrite)" --> SO["sans objet<br/>not_applicable"]
  Q0 -- oui --> Q1{"L'article donne-t-il la valeur<br/>(texte, tableau, figure, annexe) ?"}
  Q1 -- oui --> V["extraite<br/>valeur + citation mot pour mot"]
  Q1 -- non --> NC["non citée<br/>not_stated : un vrai trou"]
```

Les cases conditionnelles des grilles de mesure ont été écrites une par une (104 conditions). Sur les extractions v2 relues en format 4, 54 % des manques de réglages de mesure deviennent des « sans objet » simples : ce n'étaient pas des trous.

<details>
<summary><b>Plus de détails : pourquoi distinguer les deux est indispensable</b></summary>

Les trous (« non cité ») sont l'objet d'études ultérieures : quelles informations les articles omettent le plus, et peut-on les reconstituer à partir d'articles voisins ou des références. Un « sans objet » compté comme un trou fausserait ces statistiques et pousserait à imputer une valeur qui n'a pas de sens. La question posée à l'agent est unique et décidable : « l'article aurait-il pu donner cette information pour cette voie ? ». Une condition `applicable_if` non remplie se déclare par le seul nom de la case ; tout autre « sans objet » demande une raison d'au moins 15 caractères, contrôlée par `load.py`.

</details>

### 5.3 Des résultats rangés comme des paramètres

**Problème.** Plusieurs grilles listaient le rendement, la charge réelle en métal, le taux d'échange ou la croissance par cycle ALD comme paramètres d'étape.

**Solution.** Ce sont des mesures sur le produit, pas des réglages choisis par le chimiste : elles deviennent des **résultats**. La grille peut les citer en « résultat attendu » pour guider l'extracteur.

<details>
<summary><b>Plus de détails : l'effet sur le lien variation → résultat</b></summary>

La base sert à relier une variation de synthèse (température, durée, rapport molaire) à un effet sur le produit. Si le rendement est un paramètre, une branche qui ne diffère que par son rendement apparaît comme une « variation » : la base confondrait cause et effet.

</details>

### 5.4 Les mêmes étapes recopiées dans trente grilles

**Problème.** Calcination, recuit, lavage, séchage apparaissaient dans presque toutes les grilles de méthode, avec des cases qui divergeaient d'une grille à l'autre.

**Solution.** La calcination et le recuit finaux sont décrits **uniquement** par la grille `thermal_treatment`, ajoutée à la voie comme seconde méthode (seule exception : le retrait d'un gabarit, qui reste dans `templating`). Les étapes courantes (laver, sécher, centrifuger, agiter, ajouter) ont leurs cases portées par l'**action**, une seule fois, enrichies (vitesse d'agitation, débit d'ajout, nombre de lavages, solvant de lavage) ; la v2 manquait de ces cases.

### 5.5 Des frontières floues entre méthodes et entre techniques

**Problème.** Deux extracteurs devant le même article devaient choisir la même grille. Or plusieurs cas étaient indécidables : Pechini (sol-gel ou combustion ?), MOF cristallisés à l'ambiante (assemblage ?), dopage léger (précipitation ou coprécipitation ?), extraits végétaux, impédance d'électrolyte, isotherme de CO2 à 273 K, ATD/DSC rangées sous « TGA ».

**Solution.** Chaque frontière est fixée par un **critère observable dans le texte** :

| Cas | Grille | Critère |
|---|---|---|
| Un seul cation constitutif, dopant < 5 % at. | `precipitation` | fraction calculée depuis les quantités extraites |
| Deux cations ou plus à ≥ 5 % at. | `coprecipitation` | idem |
| Pechini, voie citrate | `sol_gel`, ou `solution_combustion` si l'article décrit une auto-inflammation | mot « combustion », « flamme », « auto-ignition » |
| MOF ou COF en solution, ≤ 40 °C, sans enceinte fermée | `room_temperature_crystallization` (créée) | température et récipient |
| Activation au CO2, à la vapeur, à l'air | `physical_activation` (créée) | agent oxydant gazeux |
| Extrait biologique seul réducteur ou stabilisant | `green_synthesis` | sinon méthode du vrai réactif |
| Isotherme de CO2 à 273 K | `BET` si le but est la porosité, `vapor_adsorption_test` si c'est la capacité | but déclaré par l'article |
| ATG, ATD, DSC | `thermal_analysis` (ex-`TGA`, renommée) | — |

<details>
<summary><b>Plus de détails : pourquoi des critères chiffrés plutôt qu'un jugement</b></summary>

Un critère de jugement (« la méthode principale ») donne des résultats différents d'un agent à l'autre et d'une relecture à l'autre, ce qui rend les comparaisons entre voies peu fiables. Un seuil (5 % at., 40 °C) ou un mot du texte se vérifie. Les nouvelles grilles ne sont créées que si le corpus en contient : pas de grille vide.

</details>

### 5.6 Témoins, mesures communes et réglages fourre-tout

**Problèmes (défauts 2, 3, 5 de la v2).** Un témoin commercial (TiO2 P25, Pt/C) n'avait pas de place et ses résultats se retrouvaient sur le matériau synthétisé. Une mesure décrite une fois dans la section « Characterization » était recopiée sur chaque échantillon. Des réglages fourre-tout (`measurement_conditions`) rangeaient « 40 kV, 40 mA, 0,02°, 10–80° » dans une seule case.

**Solutions.**
- Voie `kind: reference` pour les témoins : fournisseur, référence, pureté, sans étapes, avec ses propres mesures et résultats.
- Mesures de niveau article (`article_measurements`) décrites une fois ; une voie mesurée autrement reçoit une mesure qui ne donne que ce qui change (`overrides`).
- **Un réglage = une grandeur** ; les noms génériques sont refusés par `load.py`, ainsi qu'une valeur qui énumère des grandeurs d'unités différentes.
- Chaque résultat pointe vers la mesure qui l'a produit (`measured_by`) : le lien résultat → mesure manquait en v1.

### 5.7 Les réactifs

**Problème.** En v2, un réactif portait une seule citation : la pureté et le fournisseur, souvent donnés ailleurs (« all chemicals were purchased from Sigma-Aldrich »), étaient perdus.

**Solution.** Identité, quantité, pureté et fournisseur sont des **champs du réactif**, chacun avec sa citation, et non des cases de grille. Une phrase générale vaut pour tous les réactifs qu'elle couvre.

### 5.8 L'honnêteté des sources

**Problème.** 22 paramètres sans aucune référence (dont 4 essentiels), 37 références de livres sans DOI ni URL, et des « normes » qui étaient des recommandations de fabricants ou de sociétés savantes.

**Solution.** Un paramètre sans source le dit (`source: aucune`, visible sur la page de la grille) au lieu d'en recevoir une approximative. Les types de référence sont précisés : article, revue, livre, norme, recommandation (ex. IUPAC), note technique (fabricant). Une recommandation transposée d'un autre domaine (ICTAC pour l'analyse thermique) reste au niveau « recommandé », pas « essentiel ».

<details>
<summary><b>Autres décisions, plus ponctuelles</b></summary>

- Taille issue de la DRX (Scherrer, Williamson-Hall) = `crystallite_size`, même si l'auteur écrit « particle size » : erreur physique fréquente, la distinguer ajoute de l'information.
- Propriétés magnétiques et RPE nommées individuellement (`saturation_magnetization`, `coercivity`, `g_factor`…) au lieu de suffixes, qui cassaient la recherche.
- EDS : éléments légers (C, N, O, B, F) marqués semi-quantitatifs automatiquement (ISO 22309) ; une EDS est liée à sa mesure MEB ou MET au lieu d'en recopier les réglages.
- Nouvelles actions `reduce`, `intercalate`, `plasma_treat`, demandées indépendamment par plusieurs grilles ; pas d'action `laser_ablate`, qui ferait doublon avec la méthode `laser_ablation`.
- Un réglage lisible sur une figure s'extrait (avec le numéro de la figure) ; il n'est jamais « non cité ».
- Un seul `reactor_type` (valeurs contrôlées) et un `vessel_material` séparé.
- Taux de remplissage d'un bol de broyage (`jar_fill_fraction`) distinct de celui d'un autoclave (`fill_fraction`) : effets physiques opposés.

Le texte complet des décisions proposées puis validées, avec leurs justifications, est dans [`v2_1/decisions_proposees.md`](v2_1/decisions_proposees.md).

</details>

## 6. L'extraction v2.1 : comment une grille est remplie

Les grilles sont trop longues pour être données en entier à chaque agent (88 grilles). Le déroulé validé (consigne [`methodologie/RUNBOOK_V2_1.md`](../methodologie/RUNBOOK_V2_1.md)) fait choisir les grilles par l'agent après lecture, puis lui donne seulement les cases utiles :

```mermaid
sequenceDiagram
  participant A as Agent d'extraction
  participant F as grille_fiche.py
  participant L as load.py check
  A->>A: lit l'article en entier, inventaire des échantillons
  A->>F: index court des 43 méthodes et 45 techniques
  A->>A: choisit méthodes et techniques, écrit un brouillon<br/>(ce que dit l'article, sans chercher à remplir)
  A->>F: fiche de grille pour SES méthodes et techniques
  F-->>A: cases essentielles, définitions, conditions
  A->>L: contrôle
  L-->>A: cases manquantes, une par une
  A->>A: chaque case : extraite, non citée ou sans objet
  A->>L: jusqu'à 0 erreur
```

<details>
<summary><b>Plus de détails : pourquoi un brouillon avant la grille</b></summary>

Donner la grille avant la lecture pousse à « remplir des cases » : l'agent cherche une valeur pour chaque ligne et risque d'en forcer une. Écrire d'abord ce que dit l'article, puis confronter le brouillon à la grille, garde la fidélité au texte et fait de la grille un outil de vérification de la complétude. `load.py` avertit en plus si un mot fort des sections expérimentales (autoclave, calcined, XPS, BET…) n'a pas de grille choisie.

</details>

## 7. Comment on vérifie que cela marche

Le test reprend **les 50 publications de la v2** (tirées par famille de matériaux), pour comparer v1, v2 et v2.1 sur les mêmes articles :

1. Extraction v2.1 des 50 publications (Sonnet, effort `high`, 3 agents en parallèle).
2. Critique de fidélité indépendante sur 15 d'entre elles, puis correction.
3. **Taux de correction** : différence entre la version extraite et la version corrigée, ventilée par type (valeur, citation, rattachement, état de case). C'est la mesure de qualité de la première passe.

**Résultats (15–16/12/2026, [rapport complet](v2_1/rapport_test_v2_1.md)).**

| | v1 (4 passes) | v2 | v2.1 |
|---|---|---|---|
| Extractions sans erreur au contrôle | 500/500 | 50/50 | 50/50 |
| Valeurs fausses par publication (critique de fidélité) | 0,07 (1 sur les 15 mêmes publications) | 0,2 (10 publications) | 0,27 (4 sur 15) |
| Paramètres de synthèse extraits (50 publications) | — | 1 350 | 1 736 |
| Cases « sans objet » déclarées | — | 0 | 1 288 |
| Jetons par publication, extraction (médiane) | 640 k | 233 k | 206 k |

- **Le format tient.** Les 4 valeurs fausses trouvées sur 15 publications ne sont pas des nombres mal recopiés : deux sources de méthode mal classées, une longueur d'onde d'excitation prise pour un pic d'absorption, une phrase de l'article contredite par sa propre figure.
- **Les grilles sont remplies.** Chaque case a un état. Les cases « non cité » restent majoritaires parce que les articles ne donnent pas ces réglages : c'est exactement le trou que les grilles servent à montrer. Les critiques n'ont trouvé que 11 cases « non cité » à tort sur plusieurs centaines relues.
- **Taux de correction : 14,8 %** des éléments changés par le correcteur (4 562 contrôlés), surtout des ajouts (501). Les vraies corrections, modifications et retraits, sont de 3,8 %, surtout des rattachements de résultats à la bonne voie ou à la bonne mesure.
- **Coût** : 0,54 M jetons par publication avec critique et correction, contre 0,64 M pour la v1 sans critique scientifique.

<details>
<summary><b>Plus de détails : ce que le test a fait remonter</b></summary>

1. **Trop de « sans objet » avec raison libre** (28 %, objectif < 10 %) : trois grilles de mesure trop larges (`biological_test`, `electrochemistry`, `calculation`) et des cases de méthode posées sur des étapes où elles n'ont pas de sens. Correctif : conditions « applicable si » supplémentaires, cases de méthode rattachées à une seule étape.
2. **Séries lues sur figure moins reprises** sur 4 publications (506 des 1 018 résultats en moins par rapport à la v2). Correctif : règle explicite de lecture point par point d'une figure dont la série n'est écrite nulle part ailleurs.
3. **Manques du format** : pas de champ de conditions sur un résultat (dose, pH, régime) ; réglages composés courants (dégazage température + durée) gênés par « un réglage = une grandeur » ; pas de place pour les résultats de validation de méthode ; `overrides` non transitif.
4. **Contrôle à ajouter** dans `load.py` : une case « non cité » alors que la même grandeur est extraite ailleurs dans la voie.

Ce qui marche : la fiche de grille par article (l'agent lit ≈ 14 Ko au lieu de 106 Ko de vocabulaire), les mesures communes de niveau article, l'avertissement « mot-clé sans grille », et des doutes qui signalaient déjà la plupart des constats des critiques.

</details>

## 8. Ce qui reste ouvert

- **Validation extérieure.** Les grilles sont « proposées ». Des fiches PDF par famille sont prêtes pour une relecture par des spécialistes de chaque méthode et technique.
- **Sources des grilles.** Les DOI des 554 références doivent encore être vérifiés contre Crossref depuis le poste de l'auteur.
- **Correctifs issus du test** (§ 7) avant de généraliser aux 500 publications : conditions supplémentaires sur les grilles trop larges, lecture des figures, contrôle « non cité » contre valeur extraite ; puis une décision sur les manques du format (un champ `conditions` sur les résultats d'abord).
- **Le graphe.** La structure cible de la base est un graphe par publication (entrées, étapes, échantillons, mesures, propriétés, reliés par des arêtes typées), préparé sur une branche séparée ; il sera branché sur le format v2.1 une fois celui-ci figé.

## 9. Où trouver chaque pièce

| Pièce | Chemin |
|---|---|
| Grilles (pages lisibles et JSON) | [`grilles/README.md`](../grilles/README.md), `grilles/methodes/`, `grilles/mesures/` |
| Consigne de rédaction des grilles | [`grilles/CONSIGNE.md`](../grilles/CONSIGNE.md) |
| Points à trancher et décisions | [`grilles/A_TRANCHER.md`](../grilles/A_TRANCHER.md), [`v2_1/decisions_proposees.md`](v2_1/decisions_proposees.md) |
| Contrôle automatique des grilles | [`v2_1/controle_grilles.md`](v2_1/controle_grilles.md) |
| Application des décisions | `grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py` |
| Vocabulaire contrôlé (version 3) | `vocabulaire/vocabulaire.json`, `vocab.py` |
| Consigne d'extraction v2.1 | [`methodologie/RUNBOOK_V2_1.md`](../methodologie/RUNBOOK_V2_1.md) |
| Contrôles du format 4 | `load.py` |
| Test de la v2.1 | [`v2_1/rapport_test_v2_1.md`](v2_1/rapport_test_v2_1.md) |
| Évaluation de la v2 | [`audits/v2/rapport.md`](../audits/v2/rapport.md) |
| Méthodologie de la v1 | [`README.fr.md`](../README.fr.md) |
