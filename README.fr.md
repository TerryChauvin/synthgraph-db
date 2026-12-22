<!-- langues --><p align="center"><a href="README.md">English</a> · <b>Français</b> · <a href="README.es.md">Español</a></p>

# SynthGraph

### Vers un atlas des voies de synthèse des matériaux

> **Données.** La base `synthese.db` (SQLite) est jointe à la version publiée [V1.0](https://github.com/TerryChauvin/synthgraph-db/releases/tag/V1.0). Ce dépôt contient les extractions JSON, les critiques, les journaux de décision, les rapports d'audit, le texte des articles (`corpus/`, sous la licence de chaque article) et le code. Depuis cette version, l'écriture des exposants (`10^n`) a été corrigée dans `donnees/extractions/` et `corpus/`. Chaque programme est expliqué dans [ARCHITECTURE.md](ARCHITECTURE.md).

## But

Relier, pour chaque matériau publié, **les précurseurs, la méthode de synthèse, ses paramètres et les propriétés obtenues**, dans un seul graphe tiré de la littérature scientifique. Chaque valeur renvoie mot pour mot à la phrase de l'article qui la donne.

> **Règle fondamentale**
>
> En suivant une voie du graphe, un chimiste doit pouvoir **refaire complètement la synthèse** et **obtenir les mêmes propriétés** que dans l'article.

Les grilles, les règles et les audits servent tous ce but. Quand l'article ne donne pas assez d'informations pour l'atteindre, le graphe montre exactement ce qui manque.

```mermaid
flowchart LR
  classDef lit fill:#fbfaf6,stroke:#9a9a94,stroke-dasharray:5 4,color:#555
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  subgraph LIT["LITTÉRATURE SCIENTIFIQUE : tout vient de là"]
    direction LR
  P1["nitrate de zinc"]:::pre
  P2["isopropoxyde de titane"]:::pre
  P3["2-méthylimidazole"]:::pre
  P4["SbCl3 + L-cystéine"]:::pre
  M1["hydrothermal<br/>T, durée, remplissage"]:::proc
  M2["sol-gel<br/>pH, rapport molaire"]:::proc
  M3["cristallisation à l'ambiante<br/>rapport métal/ligand"]:::proc
  M4["calcination<br/>T, rampe, atmosphère"]:::proc
  ZnO(["ZnO"]):::mat
  TiO2(["TiO2"]):::mat
  ZIF(["ZIF-8"]):::mat
  Sb(["Sb2S3"]):::mat
  G{{"band gap"}}:::prop
  B{{"surface BET"}}:::prop
  PH{{"phase"}}:::prop
  C{{"capacité"}}:::prop
  P1 --> M1 & M3
  P2 --> M2
  P3 --> M3
  P4 --> M1
  M1 --> ZnO & Sb
  M2 --> M4 --> TiO2
  M3 --> ZIF
  ZnO --- G & PH
  TiO2 --- G & B & PH
  ZIF --- B
  Sb --- PH & C
  end
  class LIT lit
```

<sub><b>Figure 1. La toile de l'atlas.</b> Gris : précurseurs ; orange : méthodes et paramètres ; bleu : matériaux ; violet : propriétés. Schéma illustratif.</sub>

## Pourquoi

Il manque une base ouverte qui relie recette complète, variantes testées et propriétés obtenues. Une partie des recettes reste un secret industriel ; les autres sont dispersées dans des milliers d'articles, en prose, avec des paramètres manquants. Les rassembler, avec la preuve de chaque valeur, ouvre plusieurs usages :

- **Design inverse** : partir des propriétés visées (band gap, surface, capacité) et remonter aux voies et aux conditions qui les ont données.
- **Planifier une synthèse** : proposer des conditions de départ pour un matériau nouveau à partir de matériaux proches. C'est ce que font les modèles entraînés sur des recettes extraites de la littérature ([Kononova et al., 2019](https://doi.org/10.1038/s41597-019-0224-1) ; [Kim et al., 2020](https://doi.org/10.1021/acs.jcim.9b00995)), jusqu'aux laboratoires autonomes qui en tirent leurs premières recettes ([Szymanski et al., 2023](https://doi.org/10.1038/s41586-023-06734-w)).
- **Des voies moins énergivores** : pour un même matériau, comparer température, durée, solvants et atmosphère, et repérer la voie la plus sobre qui donne encore le résultat voulu.
- **Savoir quels paramètres comptent** : relier chaque variation testée par les auteurs à son effet sur les propriétés.
- **Voir ce que les articles ne disent pas** : chaque paramètre absent est marqué, ce qui mesure la reproductibilité de la littérature et indique quoi demander, imputer ou tester.

## Les règles du projet

Pour respecter la règle fondamentale, toute donnée s'appuie sur une citation. Dans le format actuel (V2.1), elle a toujours l'un de ces états :

| État | Ce que cela veut dire | Comment c'est contrôlé |
|---|---|---|
| **Cité** | La valeur figure dans l'article, avec la phrase exacte qui la donne. | Le code retrouve la phrase mot pour mot dans le texte, et le nombre dans la phrase. |
| **Lu sur figure** | La valeur est lue sur un graphique ; la figure est nommée (« Fig. 3b »). | Nom de figure obligatoire ; la critique de fidélité relit. |
| **Non cité** | La grille attend ce paramètre et l'article ne le donne pas. Le trou est marqué, pas comblé. | Chaque case de grille doit être extraite, non citée ou sans objet. |
| **Sans objet** | La question ne se pose pas à cette étape : par exemple, la concentration du toluène ajouté pur. Rien ne manque dans l'article. | Raison donnée, ou condition prévue dans la grille. |
| **Hors grille** | La valeur est dans l'article, mais la grille ne la prévoit pas. Elle est gardée, avec sa phrase. Exemple : le graphite agité à 300 tr/min, à une étape de dispersion où la vitesse n'est pas demandée. | Citation contrôlée comme les autres. Un nom nouveau doit être défini. |
| **Déduit, signalé** | Seulement une unité évidente absente du texte (« calciné à 550 pendant 2 h »). | Marquée `unit_inferred`, avec un doute ouvert. |

Aucune valeur n'est inventée ni calculée à la place de l'auteur. Les conversions en unités SI sont rangées dans une colonne à part, et les interprétations (mécanisme, limites) sont des annotations séparées des données extraites.

## Avancement

```mermaid
flowchart LR
  V1["<b>V1</b> · oct. 2026<br/>extraction contrôlée<br/>de 500 publications"] --> V2["<b>V2</b> · oct.–déc. 2026<br/>grilles de paramètres essentiels,<br/>règles du projet et du graphe"]
  V2 --> V3["<b>V2.1</b> · déc. 2026<br/>ajout des grilles<br/>de mesure des propriétés"]
  V3 --> N["<b>suite</b><br/>base complète en V2.1,<br/>graphe"]
```

<sub><b>Figure 2. Les versions.</b></sub>

| Version | Ce qu'elle fait | Problème résolu | État |
|---|---|---|---|
| **V1** | Des agents d'IA extraient chaque voie de synthèse ; deux critiques indépendantes relisent ; le code vérifie chaque citation mot pour mot. | Les recettes n'existaient qu'en prose, sans valeur vérifiable : chaque valeur porte maintenant sa citation. | Publiée (500 publications, version V1.0) |
| **V2** | Une grille de paramètres essentiels pour chaque méthode de synthèse (43), un vocabulaire commun, des règles écrites pour le projet et pour le graphe. | Les méthodes restaient génériques, les paramètres essentiels non définis et les noms libres (16 577 noms de propriétés) : deux voies ne se comparaient pas. | Vocabulaire testé sur 50 publications ; grilles et règles écrites ensuite |
| **V2.1** | Une grille de réglages pour chaque technique de mesure (45), en plus des grilles de synthèse ; chaque case est extraite, non citée ou sans objet. | Une propriété était donnée sans ses conditions de mesure : deux valeurs du même nom n'étaient pas comparables. | Grilles de synthèse et de mesure testées ensemble sur 50 publications |
| **Suite** | Appliquer la V2.1 aux 500 publications, puis construire le graphe à partir des règles validées. | — | À venir |

Chaque version avec ses exemples annotés : [les versions en détail](docs/versions.md).

## Contenu de la dernière version

<!-- Bloc à régénérer à chaque version publiée (programmes/analyses/chiffres_accueil.py). -->

**La version publiée est la V1.0.** Elle se télécharge ici : [`synthgraph-db`](https://github.com/TerryChauvin/synthgraph-db).

| Base V1.0 | |
|---|---|
| Publications | 500 |
| Voies de synthèse, variantes comprises | 5 338 |
| Matériaux différents | 2 387 |
| Citations vérifiées mot pour mot | 95 053 |

La V2.1 est en test sur 50 publications et n'est pas encore publiée. Ses chiffres sont comparés à ceux de la V1 dans [la mesure de la qualité](docs/qualite.md).

## Utiliser la base

1. Télécharger `synthese.db` dans la [version publiée](https://github.com/TerryChauvin/synthgraph-db/releases).
2. L'ouvrir avec un lecteur SQLite, par exemple DB Browser for SQLite, ou avec Python.
3. Suivre le [guide du chimiste](docs/guide_chimiste.md) : lire la fiche d'une synthèse, comparer deux variantes, trouver ce que l'article ne dit pas.

## La base en un clin d'œil

Ce qui a été étudié dans les publications de la version publiée (V1, 500 publications).

<table>
<tr><td width="50%"><img src="docs/img/readme/carte_familles_fr.svg" width="100%"></td><td width="50%"><img src="docs/img/readme/carte_methodes_fr.svg" width="100%"></td></tr>
<tr><td><img src="docs/img/readme/carte_proprietes_fr.svg" width="100%"></td><td><img src="docs/img/readme/carte_limites_fr.svg" width="100%"></td></tr>
</table>

<sub><b>Figure 3. Ce qui a été étudié.</b> 500 publications, V1.</sub>

## Qualité de l'extraction

- **Aucune citation introuvable** : le code refuse toute phrase absente de l'article (95 053 citations vérifiées).
- **0,14 % de valeurs fausses** à la relecture intégrale en V1 (16 sur 11 285), toutes corrigées. Cette relecture a été faite par des agents d'IA.
- **Ré-extraction à l'aveugle** (V1, 20 publications) : un second agent, sans voir la base, confirme 91,5 % des paramètres et 83,6 % des résultats.
- **Encore à mesurer** : la ré-extraction à l'aveugle en V2.1, et l'accord avec un chimiste.

<p align="center"><img src="docs/img/readme/carte_versions_fr.svg" width="100%"></p>

<sub><b>Figure 4. Les trois versions comparées.</b> « Nombres repris » : part des nombres de l'article que l'on retrouve dans l'extraction. Certains sont hors sujet (échantillon commercial, par exemple) : 100 % n'est pas attendu.</sub>

Toutes les mesures et leurs limites : [mesure de la qualité](docs/qualite.md).

## Exemple : un MOF de zinc par sonication

Une voie réelle de la V2.1 ([Heliyon, 2020](https://doi.org/10.1016/j.heliyon.2020.e03231)) : chaque étape porte ses paramètres, cités ou marqués « non cité » quand l'article ne les donne pas, et chaque propriété renvoie à la mesure qui la donne.

```mermaid
flowchart TB
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  R1["nitrate de zinc<br/>0,12 mmol"]:::pre
  R2["acide 2,6-pyridine-<br/>dicarboxylique 0,12 mmol"]:::pre
  R3["SDS 0,077 mmol<br/>+ hexane 8 mL"]:::pre
  S1["<b>dissoudre</b><br/>solvant : eau, 21 mL<br/>agitation : ?"]:::proc
  S2["<b>ajouter</b>"]:::proc
  S3["<b>agiter</b><br/>température : 85 °C<br/>temps : 1 h<br/>vitesse : ?"]:::proc
  S4["<b>soniquer</b><br/>puissance : 175 W<br/>température : 40 °C<br/>temps : 21 min<br/>fréquence : ?"]:::proc
  S5["<b>mûrir</b><br/>temps : 30 min<br/>température : ?"]:::proc
  S6["<b>centrifuger</b><br/>vitesse : ?<br/>temps : ?"]:::proc
  S7["<b>laver</b><br/>avec : DMF<br/>volume : ?<br/>nombre de lavages : ?"]:::proc
  M(["Zn-MOF"]):::mat
  P1{{"BET 800 m²/g<br/>pores 3,4 nm"}}:::prop
  P2{{"cristallites 41 nm (DRX)<br/>particules 97 nm (MEB)"}}:::prop
  P3{{"décomposition 218 °C (ATG)"}}:::prop
  P4{{"halo S. aureus 17 mm<br/>E. coli 8,6 mm"}}:::prop
  R1 & R2 --> S1 --> S2
  R3 --> S2
  S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> M
  M --- P1 & P2 & P3 & P4
```

<sub><b>Figure 5. Une voie réelle, le Zn-MOF.</b> Une boîte orange = une seule action, avec ses paramètres. « ? » = non cité dans l'article (principales cases seulement). Valeurs extraites en V2.1 (PMC6994313).</sub>

## Méthodologie de la dernière version (V2.1)

```mermaid
flowchart TD
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef etat fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  A["Article en accès libre<br/>texte, tableaux, figures, annexes"]:::fich --> B(["L'agent lit tout l'article,<br/>choisit méthodes et techniques,<br/>écrit un premier brouillon"]):::agent
  B --> C["Un programme sort les grilles<br/>de ces méthodes et techniques"]:::prog
  C --> D(["L'agent remplit les grilles"]):::agent
  D --> P1["Paramètres essentiels<br/>chaque case doit être renseignée"]:::agent
  D --> P2["Paramètres recommandés<br/>notés si l'article les donne"]:::agent
  D --> P3["Hors grille<br/>gardé si l'article le donne"]:::agent
  P1 --> S1["extrait<br/>valeur + citation"]:::etat
  P1 --> S2["non cité<br/>l'article ne le dit pas"]:::etat
  P1 --> S3["sans objet<br/>la question ne se pose pas<br/>pour cette synthèse"]:::etat
  P2 --> S1
  P3 --> S1
  S1 & S2 & S3 --> E["Contrôle par le code<br/>citation absente ou case vide : refus"]:::prog
  E --> F(["Critique de fidélité,<br/>puis correction"]):::agent
  F --> G[("Base")]:::fich
  G -- "toutes les 50 publications" --> H1["Audit : le code contrôle tout le lot"]:::prog
  H1 --> H2(["Audit : des agents relisent des valeurs au hasard,<br/>écrivent le rapport et les propositions"]):::agent
  H2 -- "anomalie : retour à l'article" --> F
  H2 --> H3{{"L'humain décide"}}:::hum
  H3 --> I["50 publications suivantes"]:::fich
```

<sub><b>Figure 6. Le parcours d'un article en V2.1.</b> Jaune : agent d'IA ; bleu : programme ; gris : article et base ; vert : état d'une case ; violet : décision humaine. L'audit est détaillé [plus bas](#laudit-toutes-les-50-publications).</sub>

La V2.1 réunit les grilles et les règles de la V2 et les grilles de mesure. Ce que chaque pièce règle :

| | Ce que c'est | Ce que cela règle |
|---|---|---|
| **Des grilles**<br/>[de méthode](grilles/methodes/README.md)<br/>[de mesure](grilles/mesures/README.md) | Pour chacune des [43 méthodes de synthèse](grilles/methodes/README.md) et des [45 techniques de mesure](grilles/mesures/README.md), la liste des paramètres à connaître pour refaire le geste. Chaque paramètre a une unité, un niveau (essentiel ou recommandé), une justification et des sources. | « Hydrothermal » ne disait pas quoi chercher : on sait maintenant ce qu'un chimiste doit trouver dans l'article. |
| **Une fiche par article** | L'agent nomme les méthodes et les techniques de l'article ; un script lui donne seulement les grilles utiles. | L'agent ne lit pas les [88 grilles](grilles/README.md), et le code signale toute case laissée vide. |
| **[Des règles écrites](docs/regles.md)** | Un nom = une grandeur physique ; aucune valeur par défaut ; ce qui se mesure sur le produit est un résultat ; chaque résultat est relié à sa mesure. | Deux voies de deux articles se comparent case par case. |
| **Un état pour chaque case** | Extraite (avec sa citation), non citée ou sans objet. | On distingue « l'article ne le dit pas » de « l'agent ne l'a pas cherché ». |
| **Une vérification mesurée** | Le code refuse toute citation introuvable ; une critique indépendante relit ; le correcteur traite chaque constat ; un audit contrôle chaque lot de 50 publications. | On sait combien la correction change : 14,8 % des éléments, dont 3,8 % hors ajouts. |

Les grilles ont été rédigées par des agents, contrôlées par script, puis arbitrées par l'auteur en 36 décisions.

Méthodologie complète : [méthodologie V2.1](docs/methodologie_v2_1.md) · règles détaillées : [règles de la base](docs/regles.md).

## D'où viennent les articles

Les 500 publications viennent d'**Europe PMC** : des articles originaux, en texte intégral et en accès libre (licences Creative Commons), cherchés par famille de matériaux.

La base Europe PMC, le choix des articles et leurs licences : [sources et sélection](docs/sources.md).

## L'audit toutes les 50 publications

**Définition.** Les critiques relisent un article à la fois. L'audit contrôle **un lot de 50 publications déjà en base**, puis pose la question de la règle fondamentale : *avec ce que contient le graphe, un chimiste peut-il refaire ces synthèses et obtenir les mêmes propriétés ?*

Il produit trois choses :

1. **Un rapport** : les anomalies trouvées, les valeurs relues, ce qui a été corrigé.
2. **Des propositions** : règles à ajouter ou à modifier, exceptions, changements dans les grilles ou le vocabulaire. L'humain les accepte ou les refuse.
3. **[L'historique des décisions](audits/DECISIONS.md)** : ce que l'humain a décidé, quand et pourquoi.

Le schéma complet, les pourcentages relus et le rôle de l'humain : [l'audit en détail](docs/audit.md).

## Le pipeline

Ce pipeline est celui de la **V1**, qui a produit les 500 publications publiées. La V2.1 garde les mêmes étapes, mais change ce que l'agent remplit : grilles, vocabulaire, état de chaque case.

Noir : orchestrateur, qui lance tout. Bleu : programme. Jaune : agent d'IA. Gris : fichier. Vert : ce que fait l'étape.

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  O["Orchestrateur<br/>Opus"]:::orch
  P["1 · Préparation"]:::prog
  E(["2 · Extraction"]):::agent
  L["3 · Chargement"]:::prog
  F(["4a · Fidélité"]):::agent
  S(["4b · Science"]):::agent
  X["5 · Décision"]:::orch
  R(["6 · Correction"]):::agent
  K["7 · Clôture"]:::prog
  A["8 · Audit"]:::prog
  O --> P --> E --> L
  L --> F & S
  F & S --> X --> R --> K
  K -->|toutes les 50| A
```

<sub><b>Figure 7. Vue d'ensemble du pipeline.</b></sub>

Chaque étape expliquée, programme par programme : [le pipeline en détail](docs/pipeline.md).

## Structure du projet

À partir des **articles**, le projet sépare cinq choses : les **consignes** (ce que l'agent doit faire), le **contexte** (ce qu'il doit savoir), les **programmes** (ce que le code contrôle), les **données** (ce qui est produit) et les **contrôles** (ce qui est vérifié).

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  C["Consignes<br/>RUNBOOK, CRITIQUE,<br/>PLAUSIBILITE, PROMPT_*"]:::fich --> A
  X["Contexte<br/>grilles/, vocabulaire/,<br/>consignes/references/"]:::fich --> A
  T["Articles<br/>corpus/"]:::fich --> A
  O["Orchestrateur<br/>CLAUDE.md"]:::orch --> A(["Agents"]):::agent
  A --> J["Données<br/>donnees/ : extractions,<br/>critiques, journaux"]:::fich
  J --> P["Programmes<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Contrôles<br/>audits/"]:::fich
```

<sub><b>Figure 8. Les pièces du projet.</b> Noir : orchestrateur ; jaune : agents d'IA ; bleu : programmes ; gris : fichiers.</sub>

Le contenu de chaque dossier et ce que reçoit chaque agent : [la structure en détail](docs/structure.md).

## Limites

- **Articles en accès libre seulement** : la base ne représente pas toute la littérature.
- **Annexes souvent absentes** : un paramètre « non cité » peut se trouver dans une annexe que nous n'avons pas pu lire.
- **Valeurs lues sur figure** : approximatives, et marquées comme telles.
- **Erreurs des articles conservées** : elles sont annotées, pas corrigées.
- **Rien n'a encore été refait au laboratoire** à partir du graphe.

Liste complète : [limites et avertissements](docs/limites_et_avertissements.md).

## Pour aller plus loin

| Je veux… | Page |
|---|---|
| Refaire une synthèse avec la base | [Guide du chimiste](docs/guide_chimiste.md) |
| Savoir à quoi faire attention | [Limites et avertissements](docs/limites_et_avertissements.md) |
| Savoir si les valeurs sont fiables | [Mesure de la qualité](docs/qualite.md) |
| Savoir ce qu'il faut noter pour refaire une synthèse | [Grilles de méthode](grilles/methodes/README.md) |
| Savoir ce qu'il faut noter pour refaire une mesure | [Grilles de mesure](grilles/mesures/README.md) |
| Voir les paramètres partagés par plusieurs grilles | [Paramètres communs](grilles/parametres_communs.md) |
| Savoir comment une grille est construite et validée | [Accueil des grilles](grilles/README.md) · [décisions sur les grilles](grilles/A_TRANCHER.md) |
| Savoir ce que l'auteur a décidé, et pourquoi | [Historique des décisions](audits/DECISIONS.md) |
| Imprimer ou partager cette page | [PDF du README](docs/pdf/synthgraph_fr.pdf) |
| Comprendre le graphe et les règles d'extraction | [Règles du graphe et de l'extraction](docs/regles.md) |
| Comprendre chaque version | [Les versions en détail](docs/versions.md) |
| Lire la méthodologie complète | [V1](docs/methodologie_v1.md) · [V2](docs/methodologie_v2.md) · [V2.1](docs/methodologie_v2_1.md) |
| Savoir comment un lot est contrôlé | [L'audit en détail](docs/audit.md) |
| Savoir quel programme fait quoi | [Le pipeline en détail](docs/pipeline.md) |
| Savoir d'où viennent les articles | [Sources et sélection](docs/sources.md) |
| Trouver un fichier | [La structure en détail](docs/structure.md) |

<details>
<summary><b>Les 43 grilles de méthode</b></summary>

| Famille | Grilles |
|---|---|
| En solution, à pression ambiante | [Précipitation](grilles/methodes/precipitation.md) · [Coprécipitation](grilles/methodes/coprecipitation.md) · [Réduction chimique en solution](grilles/methodes/chemical_reduction.md) · [Synthèse dite verte par extrait biologique](grilles/methodes/green_synthesis.md) · [Synthèse en solution à reflux](grilles/methodes/solution_reflux.md) · [Synthèse sonochimique](grilles/methodes/sonochemical.md) · [Procédé sol-gel](grilles/methodes/sol_gel.md) · [Synthèse par gabarit](grilles/methodes/templating.md) · [Auto-assemblage](grilles/methodes/self_assembly.md) · [Polymérisation en solution](grilles/methodes/polymerization.md) · [Biominéralisation et minéralisation biomimétique](grilles/methodes/biomineralization.md) · [Oxydation du graphite en oxyde de graphène](grilles/methodes/graphite_oxidation.md) · [Cristallisation en solution à l'ambiante](grilles/methodes/room_temperature_crystallization.md) |
| En réacteur fermé, assisté ou continu | [Synthèse hydrothermale](grilles/methodes/hydrothermal.md) · [Synthèse solvothermale](grilles/methodes/solvothermal.md) · [Synthèse en solution assistée par micro-ondes](grilles/methodes/microwave_assisted.md) · [Synthèse en solvant eutectique profond](grilles/methodes/deep_eutectic_solvent_synthesis.md) · [Synthèse en continu](grilles/methodes/flow_synthesis.md) |
| Nanocristaux colloïdaux | [Injection à chaud](grilles/methodes/hot_injection.md) · [Chauffage progressif](grilles/methodes/heat_up.md) · [Décomposition thermique de précurseurs](grilles/methodes/thermal_decomposition.md) · [Synthèse en microémulsion inverse](grilles/methodes/reverse_microemulsion.md) |
| Voies solides et thermiques | [Réaction à l'état solide](grilles/methodes/solid_state_reaction.md) · [Mécanochimie](grilles/methodes/mechanochemical.md) · [Synthèse par combustion en solution](grilles/methodes/solution_combustion.md) · [Pyrolyse et carbonisation](grilles/methodes/pyrolysis_carbonization.md) · [Activation chimique](grilles/methodes/chemical_activation.md) · [Activation physique](grilles/methodes/physical_activation.md) · [Traitement thermique](grilles/methodes/thermal_treatment.md) |
| Films, dépôts et fibres | [Dépôt de film par voie liquide](grilles/methodes/solution_film_deposition.md) · [Dépôt en bain chimique](grilles/methodes/chemical_bath_deposition.md) · [Synthèse électrochimique](grilles/methodes/electrochemical_synthesis.md) · [Électrofilage](grilles/methodes/electrospinning.md) · [Dépôt de couches atomiques](grilles/methodes/atomic_layer_deposition.md) · [Dépôt chimique en phase vapeur](grilles/methodes/chemical_vapor_deposition.md) · [Dépôt physique en phase vapeur](grilles/methodes/physical_vapor_deposition.md) · [Pyrolyse d'aérosol](grilles/methodes/spray_pyrolysis.md) |
| Voies physiques | [Ablation laser en liquide](grilles/methodes/laser_ablation.md) · [Synthèse et traitement par plasma](grilles/methodes/plasma_synthesis.md) · [Exfoliation de matériaux lamellaires](grilles/methodes/exfoliation.md) |
| Modifier un solide déjà formé | [Imprégnation et dépôt-précipitation sur support](grilles/methodes/impregnation.md) · [Échange d'ions](grilles/methodes/ion_exchange.md) · [Modification postsynthèse](grilles/methodes/post_synthetic_modification.md) |

</details>

<details>
<summary><b>Les 45 grilles de mesure</b></summary>

| Famille | Grilles |
|---|---|
| Structure et diffraction | [Diffraction des rayons X sur poudre et sur film](grilles/mesures/XRD.md) · [Diffraction des neutrons sur poudre](grilles/mesures/neutron_diffraction.md) · [Diffusion totale et fonction de distribution de paires](grilles/mesures/total_scattering_pdf.md) · [Diffusion des rayons X aux petits angles](grilles/mesures/SAXS.md) · [Diffraction électronique en aire sélectionnée](grilles/mesures/SAED.md) |
| Microscopie et surface | [Microscopie électronique à balayage](grilles/mesures/SEM.md) · [Microscopie électronique en transmission](grilles/mesures/TEM.md) · [Microscopie à force atomique](grilles/mesures/AFM.md) · [Microscopie optique](grilles/mesures/optical_microscopy.md) · [Profilométrie de surface](grilles/mesures/profilometry.md) |
| Composition | [Spectroscopie de rayons X à dispersion d'énergie](grilles/mesures/EDS.md) · [Spectroscopie de photoélectrons X](grilles/mesures/XPS.md) · [Analyse élémentaire de volume](grilles/mesures/elemental_analysis.md) · [Analyse du carbone organique total ou dissous](grilles/mesures/TOC_analysis.md) · [Chromatographie et spectrométrie de masse](grilles/mesures/chromatography_ms.md) |
| Liaisons et environnement chimique | [Spectroscopie infrarouge à transformée de Fourier](grilles/mesures/FTIR.md) · [Spectroscopie Raman](grilles/mesures/Raman.md) · [Résonance magnétique nucléaire en solution et à l'état solide](grilles/mesures/NMR.md) · [Résonance paramagnétique électronique](grilles/mesures/EPR.md) · [Spectroscopie d'absorption des rayons X](grilles/mesures/XAS.md) |
| Texture, colloïdes et réactivité de surface | [Physisorption de gaz](grilles/mesures/BET.md) · [Masse volumique et porosité](grilles/mesures/density_porosimetry.md) · [Diffusion dynamique de la lumière](grilles/mesures/DLS_zeta.md) · [Angle de contact](grilles/mesures/contact_angle.md) · [Désorption, réduction et oxydation programmées en température](grilles/mesures/TPD_TPR.md) |
| Thermique et mécanique | [Analyse thermique](grilles/mesures/thermal_analysis.md) · [Essais mécaniques](grilles/mesures/mechanical_test.md) · [Rhéométrie rotative et oscillatoire](grilles/mesures/rheometry.md) |
| Optique | [Spectroscopie UV-visible](grilles/mesures/UV_vis.md) · [Photoluminescence](grilles/mesures/PL.md) · [Spectroscopie de photoluminescence de particules uniques](grilles/mesures/single_particle_spectroscopy.md) |
| Électrique, électrochimique et magnétique | [Mesures électriques en courant continu](grilles/mesures/electrical_measurement.md) · [Spectroscopie d'impédance d'un solide entre deux contacts](grilles/mesures/impedance_spectroscopy.md) · [Mesures électrochimiques d'électrodes](grilles/mesures/electrochemistry.md) · [Magnétométrie](grilles/mesures/magnetometry.md) · [Mesure hyperfréquence à l'analyseur de réseau vectoriel](grilles/mesures/microwave_vna.md) |
| Essais d'usage | [Essai d'adsorption en solution](grilles/mesures/adsorption_test.md) · [Essai d'adsorption d'un gaz ou d'une vapeur](grilles/mesures/vapor_adsorption_test.md) · [Essai catalytique ou photocatalytique](grilles/mesures/catalytic_test.md) · [Essai de filtration ou de perméation d'une membrane](grilles/mesures/membrane_filtration.md) · [Essai de libération in vitro d'une molécule chargée](grilles/mesures/release_test.md) · [Essai de bioactivité par immersion dans un fluide corporel simulé](grilles/mesures/SBF_immersion.md) · [Essais biologiques in vitro](grilles/mesures/biological_test.md) · [Test d'un dispositif complet](grilles/mesures/device_test.md) |
| Calcul | [Calcul et simulation](grilles/mesures/calculation.md) |

</details>

## Citer et licences

Citation : [`CITATION.cff`](CITATION.cff). Code sous licence MIT, données sous CC BY 4.0. Les articles sources sont en accès libre sous licences Creative Commons.
