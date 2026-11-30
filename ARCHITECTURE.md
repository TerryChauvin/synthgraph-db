<!-- Fichier généré par analyses/build_architecture.py : ne pas modifier à la main. -->

# Architecture du projet (v1)

Comment la base est construite : qui lance quoi, ce que lit chaque agent et d'où vient ce qu'il lit, puis chaque programme et chaque fonction. Les schémas sont écrits en Mermaid et les blocs se déplient d'un clic.

**Légende des schémas** : noir = orchestrateur (la session Claude Code qui pilote), bleu = script Python, jaune = agent (LLM), gris = document ou donnée.

Ce document décrit la **v1** : le pipeline qui a produit les 500 publications de cette base. Une v2 (vocabulaire contrôlé, grilles par action et par technique) est en évaluation dans le dépôt de travail.

1. [v1 — Le pipeline en un coup d'œil](#1-v1--le-pipeline-en-un-coup-dœil)
2. [v1 — Le déroulé complet : qui lance quoi](#2-v1--le-déroulé-complet--qui-lance-quoi)
3. [v1 — D'où vient le contexte de chaque agent](#3-v1--doù-vient-le-contexte-de-chaque-agent)
4. [Les programmes](#4-les-programmes)
5. [Les dossiers](#5-les-dossiers)
6. [Lancer](#6-lancer)

## 1. v1 — Le pipeline en un coup d'œil

```mermaid
flowchart LR
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  A["Article open access<br>Europe PMC"]:::data --> B["Texte plat<br>corpus/text"]:::data
  B --> C{{"Extraction<br>agent"}}:::agent
  C --> D["Contrôle<br>load.py"]:::script
  D --> E{{"2 critiques<br>agents"}}:::agent
  E --> F{{"Correction<br>agent"}}:::agent
  F --> G["Base<br>synthese.db"]:::data
  G --> H["Audit de palier<br>et analyses"]:::script
```

## 2. v1 — Le déroulé complet : qui lance quoi

- `──▶` l'orchestrateur lance ; `══▶` l'agent lance lui-même ; `┄┄▶` notification de fin d'agent, puis l'orchestrateur reprend.
- Dans les boîtes CONTEXTE, `fichier ← programme` indique le programme qui a produit ou amélioré ce que lit l'agent.
- Rien n'est déclenché par un hook : quand un agent rend son JSON, Claude Code notifie l'orchestrateur, qui lance `charger.sh` après une extraction et `clore.sh` après une correction (scripts shell du dépôt de travail qui enchaînent les commandes Python).
- Consignes des agents : `methodologie/` (`RUNBOOK.md`, `CRITIQUE.md`, `PLAUSIBILITE.md`, `PROMPT_CORRECTION.md`, `ORCHESTRATION.md`). Les prompts modèles `T_*.txt` (PMCID et décisions à insérer) restent dans le dépôt de travail.

```mermaid
flowchart TB
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  O["ORCHESTRATEUR<br>session Claude Code, Opus 5.5<br>consigne : ORCHESTRATION.md<br>lance agents et scripts"]:::orch

  subgraph PREP["① Préparation du contexte"]
    P1["state.py status<br>état de la file"]:::script
    P2["fetch.py → sections.py<br>si moins de 15 articles en file<br>Europe PMC → XML → corpus/text"]:::script
    P3["state.py next 3<br>choisit 3 articles → PMCID"]:::script
    P4["enrich.py PMCID<br>ajoute annexes, légendes, notes à corpus/text<br>écrit corpus/refs"]:::script
    P5["enrich.py figs PMCID<br>→ corpus/fig"]:::script
    P1 --> P2 --> P3 --> P4 --> P5
  end
  O --> P1

  subgraph EXT["② Extracteur · Sonnet"]
    E0["CONTEXTE<br>RUNBOOK.md ← règles ajoutées par les audits<br>prompt T_ext.txt ← PMCID de state.py next<br>corpus/text ← sections.py + enrich.py<br>corpus/refs ← enrich.py<br>corpus/fig ← enrich.py figs<br>modèle PMC6199062.json ← load.py, relu"]:::data
    E2{{"Agent extracteur<br>inventaire, voies, branches,<br>une citation par valeur"}}:::agent
    E3["load.py check<br>lancé par l'agent jusqu'à 0 erreur"]:::script
    E4["extractions/PMCID.json<br>journaux/PMCID_extraction.md"]:::data
    E0 --> E2 ==> E3 --> E4
  end
  P5 -->|"lance l'agent"| E0

  subgraph CH["③ charger.sh"]
    C1["load.py check · load.py load<br>→ synthese.db, noms canoniques par canon.py"]:::script
    C2["state.py doubts · review · fiche.py<br>git commit + push"]:::script
    C1 --> C2
  end
  E4 -.->|"notification de fin"| C1

  subgraph FID["④a Fidélité · Sonnet"]
    F0["CONTEXTE<br>CRITIQUE.md + RUNBOOK.md, prompt T_fid.txt<br>corpus/text, refs ← sections.py + enrich.py, lus en premier<br>extractions/PMCID.json ← agent extracteur<br>vue compacte ← review.py, lit synthese.db<br>fiches/PMCID.md ← fiche.py"]:::data
    F1{{"Agent fidélité<br>cherche faux, mal attribué, manquant"}}:::agent
    F2["review.py · fiche.py<br>lancés par l'agent"]:::script
    F3["critiques/PMCID.json<br>journaux/PMCID_fidelite.md"]:::data
    F0 --> F1 ==> F2 --> F3
  end
  subgraph SCI["④b Science · Opus"]
    S0["CONTEXTE<br>PLAUSIBILITE.md, prompt T_sci.txt<br>vue sans citations ← review.py science, lit synthese.db<br>autres voies du matériau ← compare.py + canon.py<br>references/fondateurs.md, constantes.md<br>recherche web, 10 au plus"]:::data
    S1{{"Agent science<br>stœchiométrie, redox, pression"}}:::agent
    S2["review.py science · compare.py<br>lancés par l'agent"]:::script
    S3["critiques/PMCID_science.json<br>journaux/PMCID_science.md"]:::data
    S0 --> S1 ==> S2 --> S3
  end
  C2 -->|"lance les 2 agents"| F0
  C2 -->|" "| S0

  D1["⑤ Décisions de l'orchestrateur<br>critic_load.py valide et charge les constats<br>chaque constat relu → dec_PMCID.txt"]:::orch
  F3 -.->|"notification"| D1
  S3 -.->|"notification"| D1

  subgraph COR["⑥ Correcteur · Sonnet"]
    K0["CONTEXTE<br>PROMPT_CORRECTION.md, prompt T_cor.txt<br>critiques/PMCID.json ← agent fidélité + critic_load.py<br>critiques/PMCID_science.json ← agent science + critic_load.py<br>dec_PMCID.txt ← décisions de l'orchestrateur<br>vue des voies visées ← review.py<br>passages ciblés de corpus/text ← sections.py + enrich.py"]:::data
    K1{{"Agent correcteur<br>corrigé ou rejeté par constat"}}:::agent
    K2["fix_PMCID.py · load.py check<br>lancés par l'agent"]:::script
    K3["extractions/PMCID.json modifié<br>journaux/PMCID_correction.md"]:::data
    K0 --> K1 ==> K2 --> K3
  end
  D1 -->|"lance l'agent"| K0

  subgraph CL["⑦ clore.sh"]
    L1["diff_valeurs.py<br>aucune valeur perdue"]:::script
    L2["load.py check · load · critic_load.py"]:::script
    L3["state.py critiques · critic done<br>publication close · git push"]:::script
    L1 --> L2 --> L3
  end
  K3 -.->|"notification"| L1
  L3 -->|"article suivant"| P1

  subgraph AUD["⑧ Audit de palier · tous les 50"]
    A1["audit.py N → audits/palier_NNN.md"]:::script
    A2["state.py finding<br>chaque anomalie : corrigée ou acceptée"]:::script
    A3["sources_check.py --palier N 10<br>DOI contre Crossref"]:::script
    A4["compare.py<br>contrôle croisé"]:::script
    A5{{"Relectures intégrales 1 sur 5<br>agents Sonnet, T_rev.txt"}}:::agent
    A6["30 valeurs relues à la main<br>stœchiométrie de 5 voies"]:::orch
    A7["audits/palier_NNN_relecture.md<br>audit.py relancé jusqu'à 0 bloquant<br>erreur vue 2 fois → règle dans RUNBOOK.md"]:::data
    A1 --> A2 --> A3 --> A4 --> A6 --> A7
    A5 --> A6
  end
  L3 -->|"50e publication"| A1

  subgraph ANA["⑨ Analyses et site"]
    N1["canon.py apply · export"]:::script
    N2["analyses/*.py · build_site.py"]:::script
    N1 --> N2
  end
  A7 --> N1
  A7 -->|"palier suivant"| P1
```

## 3. v1 — D'où vient le contexte de chaque agent

Chaque fichier lu par un agent a été produit ou amélioré par un programme (bleu). Les consignes sans programme sont écrites par l'orchestrateur et enrichies après chaque audit. Ordre : l'extracteur, puis les deux critiques en parallèle, puis le correcteur.

### 1 · Extracteur · Sonnet 5.5, effort high

```mermaid
flowchart LR
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  XA{{"Agent extracteur"}}:::agent
  Xp0["fetch.py → sections.py<br>XML → texte plat"]:::script --o Xc0["corpus/text/PMCID.txt<br>corps et tableaux"]:::data --> XA
  Xp1["enrich.py"]:::script --o Xc1["fin de corpus/text<br>annexes, légendes, notes"]:::data --> XA
  Xp2["enrich.py"]:::script --o Xc2["corpus/refs/PMCID.txt"]:::data --> XA
  Xp3["enrich.py figs"]:::script --o Xc3["corpus/fig/PMCID/"]:::data --> XA
  Xp4["state.py next"]:::script --o Xc4["PMCID dans le prompt T_ext.txt"]:::data --> XA
  Xp5["audit.py + relecture<br>de chaque palier"]:::script --o Xc5["RUNBOOK.md<br>règles ajoutées après les erreurs"]:::data --> XA
  Xp6["load.py load<br>relu par l'orchestrateur"]:::script --o Xc6["modèle validé<br>extractions/PMC6199062.json"]:::data --> XA
  XA ==> Xs["load.py check<br>lancé par l'agent"]:::script
  XA --> Xo["extractions/PMCID.json<br>journaux/PMCID_extraction.md"]:::data
```

### 2a · Critique de fidélité · Sonnet 5.5, sans web

```mermaid
flowchart LR
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  FiA{{"Agent fidélité"}}:::agent
  Fip0["sections.py + enrich.py"]:::script --o Fic0["corpus/text et corpus/refs<br>lus en premier"]:::data --> FiA
  Fip1["agent extracteur"]:::script --o Fic1["extractions/PMCID.json"]:::data --> FiA
  Fip2["load.py load → review.py"]:::script --o Fic2["vue compacte, une ligne par valeur"]:::data --> FiA
  Fip3["load.py load → fiche.py"]:::script --o Fic3["fiches/PMCID.md"]:::data --> FiA
  Fic4["CRITIQUE.md + RUNBOOK.md<br>prompt T_fid.txt"]:::data --> FiA
  FiA ==> Fis["review.py · fiche.py<br>lancés par l'agent"]:::script
  FiA --> Fio["critiques/PMCID.json<br>journaux/PMCID_fidelite.md"]:::data
```

### 2b · Critique scientifique · Opus 5.5, avec web

```mermaid
flowchart LR
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  ScA{{"Agent science"}}:::agent
  Scp0["load.py load → review.py science"]:::script --o Scc0["vue sans citations<br>moitié moins de texte"]:::data --> ScA
  Scp1["load.py + canon.py → compare.py"]:::script --o Scc1["autres voies du même matériau"]:::data --> ScA
  Scc2["references/fondateurs.md<br>references/constantes.md"]:::data --> ScA
  Scc3["recherche web, 10 au plus"]:::data --> ScA
  Scc4["PLAUSIBILITE.md<br>prompt T_sci.txt"]:::data --> ScA
  ScA ==> Scs["review.py science · compare.py<br>lancés par l'agent"]:::script
  ScA --> Sco["critiques/PMCID_science.json<br>journaux/PMCID_science.md"]:::data
```

### 3 · Correcteur · Sonnet 5.5, effort high

```mermaid
flowchart LR
  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19
  CoA{{"Agent correcteur"}}:::agent
  Cop0["agent fidélité<br>validé par critic_load.py"]:::script --o Coc0["critiques/PMCID.json"]:::data --> CoA
  Cop1["agent science<br>validé par critic_load.py"]:::script --o Coc1["critiques/PMCID_science.json"]:::data --> CoA
  Cop2["orchestrateur"]:::script --o Coc2["dec_PMCID.txt<br>décisions constat par constat"]:::data --> CoA
  Cop3["load.py load → review.py"]:::script --o Coc3["vue des voies visées"]:::data --> CoA
  Cop4["sections.py + enrich.py"]:::script --o Coc4["passages ciblés de corpus/text"]:::data --> CoA
  Coc5["PROMPT_CORRECTION.md<br>prompt T_cor.txt"]:::data --> CoA
  CoA ==> Cos["fix_PMCID.py · load.py check<br>lancés par l'agent"]:::script
  CoA --> Coo["extractions/PMCID.json modifié<br>journaux/PMCID_correction.md"]:::data
```

## 4. Les programmes

Cliquer sur un programme pour voir sa description, comment le lancer et ses fonctions ; cliquer sur une fonction pour voir sa signature et le lien vers son code. Tout est lancé depuis la racine du dépôt avec `python3 -I` (Python 3.13, bibliothèque standard uniquement).

### Socle commun

<details><summary><b><a href="db.py"><code>db.py</code></a></b> — Chemins du projet, connexion SQLite (crée le schéma), normalisation du texte commune aux articles et aux citations. <i>(93 lignes, 6 fonctions)</i></summary>

```text
Acces commun a la base et au corpus.
```

**Fonctions**

<details><summary><code>strip_tags</code> — Enlève les balises HTML d&#x27;un texte et remet les caractères spéciaux en clair (&amp;amp; devient &amp;).</summary>

```python
def strip_tags(s)
```

<a href="db.py#L29-L31">Voir le code, lignes 29 à 31</a>

</details>

<details><summary><code>connect</code> — Ouvre la base synthese.db (et crée les dossiers et les tables si besoin).</summary>

```python
def connect()
```

Active aussi les clés étrangères et ajoute les colonnes apparues depuis la création de la base.

<a href="db.py#L34-L68">Voir le code, lignes 34 à 68</a>

</details>

<details><summary><code>now</code> — Renvoie l&#x27;heure actuelle (UTC) sous forme de texte, pour dater les enregistrements.</summary>

```python
def now()
```

<a href="db.py#L71-L73">Voir le code, lignes 71 à 73</a>

</details>

<details><summary><code>norm</code> — Normalisation appliquee a l&#x27;identique au texte des articles et aux citations.</summary>

```python
def norm(s)
```

<a href="db.py#L76-L78">Voir le code, lignes 76 à 78</a>

</details>

<details><summary><code>load_text</code> — Texte normalise de l&#x27;article : une ligne par paragraphe, sans double espace, donc remplacer les sauts de ligne par des espaces conserve les positions.</summary>

```python
def load_text(pmcid)
```

<a href="db.py#L81-L85">Voir le code, lignes 81 à 85</a>

</details>

<details><summary><code>section_at</code> — Titre de section (&#x27;## ...&#x27;) precedant la position pos.</summary>

```python
def section_at(raw, pos)
```

<a href="db.py#L88-L93">Voir le code, lignes 88 à 93</a>

</details>

</details>

### 1. Constituer le corpus

<details><summary><b><a href="fetch.py"><code>fetch.py</code></a></b> — Cherche les articles open access sur Europe PMC (requêtes de queries.txt) et télécharge leur XML. <i>(164 lignes, 6 fonctions)</i></summary>

```text
Recherche et telechargement d'articles open access sur Europe PMC.

python -I fetch.py --per-family 12        # ajoute jusqu'a 12 nouveaux articles par famille
python -I fetch.py --family MOF --per-family 30
python -I fetch.py --pdfs                 # PDF des articles retenus (apres sections.py)
```

**Lancer**

```bash
python -I fetch.py --per-family 12        # ajoute jusqu'a 12 nouveaux articles par famille
python -I fetch.py --family MOF --per-family 30
python -I fetch.py --pdfs                 # PDF des articles retenus (apres sections.py)
```

**Fonctions**

<details><summary><code>get</code> — Télécharge une adresse web ; réessaie plusieurs fois en cas de panne réseau.</summary>

```python
def get(url, tries=4)
```

<a href="fetch.py#L32-L46">Voir le code, lignes 32 à 46</a>

</details>

<details><summary><code>fetch_pdf</code> — Telecharge le PDF de l&#x27;article ; un echec n&#x27;est pas bloquant (le XML fait foi).</summary>

```python
def fetch_pdf(con, pmcid)
```

<a href="fetch.py#L49-L78">Voir le code, lignes 49 à 78</a>

</details>

<details><summary><code>backfill_pdfs</code> — Télécharge les PDF qui manquent encore pour les articles gardés (utile pour la relecture humaine).</summary>

```python
def backfill_pdfs(con)
```

<a href="fetch.py#L81-L88">Voir le code, lignes 81 à 88</a>

</details>

<details><summary><code>read_queries</code> — Lit queries.txt : une requête de recherche par famille de matériaux.</summary>

```python
def read_queries(only=None)
```

<a href="fetch.py#L91-L100">Voir le code, lignes 91 à 100</a>

</details>

<details><summary><code>search</code> — Demande à Europe PMC une page de résultats (articles open access, les plus cités d&#x27;abord).</summary>

```python
def search(query, cursor)
```

<a href="fetch.py#L103-L108">Voir le code, lignes 103 à 108</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : cherche de nouveaux articles par famille et enregistre leur XML, ou télécharge les PDF (--pdfs).</summary>

```python
def main()
```

<a href="fetch.py#L111-L160">Voir le code, lignes 111 à 160</a>

</details>

</details>

<details><summary><b><a href="sections.py"><code>sections.py</code></a></b> — Convertit le XML JATS en texte plat (corpus/text), note l&#x27;article et le met en file. <i>(208 lignes, 10 fonctions)</i></summary>

```text
JATS XML -> texte normalise (corpus/text/<PMCID>.txt), puis mise en file.

Format du texte : une ligne par paragraphe ; '## Titre' pour les sections ;
'[TABLE] ...' puis une ligne par rangee de tableau, cellules separees par ' | '.

    python -I sections.py
```

**Lancer**

```bash
python -I sections.py
```

**Fonctions**

<details><summary><code>local</code> — Donne le nom court d&#x27;une balise XML, sans son préfixe technique.</summary>

```python
def local(tag)
```

<a href="sections.py#L32-L34">Voir le code, lignes 32 à 34</a>

</details>

<details><summary><code>group_rids</code> — Identifiants d&#x27;un renvoi : « 27,28 » ou « 5–8 » porte par un seul rid (cit27, cit5) vaut pour tous.</summary>

```python
def group_rids(rid, text)
```

<a href="sections.py#L37-L47">Voir le code, lignes 37 à 47</a>

</details>

<details><summary><code>flat</code> — Texte d&#x27;un element, en ignorant les renvois bibliographiques.</summary>

```python
def flat(el, skip_refs=True)
```

<a href="sections.py#L50-L72">Voir le code, lignes 50 à 72</a>

</details>

<details><summary><code>walk</code> — Parcourt un morceau de XML et récupère son texte, en sautant les renvois bibliographiques.</summary>

```python
def walk(e)
```

<a href="sections.py#L54-L69">Voir le code, lignes 54 à 69</a>

</details>

<details><summary><code>table_lines</code> — Transforme un tableau XML en lignes lisibles : « [TABLE] titre », puis une ligne par rangée (cellules séparées par « | »).</summary>

```python
def table_lines(tw)
```

<a href="sections.py#L75-L87">Voir le code, lignes 75 à 87</a>

</details>

<details><summary><code>walk_body</code> — Parcourt le corps de l&#x27;article : titres de section en « ## », un paragraphe par ligne, tableaux mis à plat.</summary>

```python
def walk_body(el, lines, depth=0)
```

<a href="sections.py#L90-L115">Voir le code, lignes 90 à 115</a>

</details>

<details><summary><code>convert</code> — Retourne (texte, raison_de_rejet).</summary>

```python
def convert(pmcid)
```

<a href="sections.py#L118-L158">Voir le code, lignes 118 à 158</a>

</details>

<details><summary><code>param_score</code> — Indice grossier : densite de tournures d&#x27;etude parametrique, penalisee par le vocabulaire biologique (ces articles decrivent en general une seule synthese).</summary>

```python
def param_score(text)
```

<a href="sections.py#L169-L173">Voir le code, lignes 169 à 173</a>

</details>

<details><summary><code>rescore</code> — Recalcule le score des articles en attente (sert à choisir lesquels traiter en premier).</summary>

```python
def rescore(con)
```

<a href="sections.py#L176-L183">Voir le code, lignes 176 à 183</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : convertit tous les XML téléchargés en texte et les met dans la file d&#x27;attente.</summary>

```python
def main()
```

<a href="sections.py#L186-L204">Voir le code, lignes 186 à 204</a>

</details>

</details>

<details><summary><b><a href="enrich.py"><code>enrich.py</code></a></b> — Ajoute au texte les annexes, légendes et références ; télécharge les figures. <i>(267 lignes, 10 fonctions)</i></summary>

```text
Complete le texte de chaque article avec ce que la conversion de base laisse de cote.

    python -I enrich.py                 # tous les articles ayant un texte (idempotent)
    python -I enrich.py PMC1234567      # un seul article
    python -I enrich.py figs PMC1234567 # telecharge les figures dans corpus/fig/<PMCID>/

Ajoute A LA FIN de corpus/text/<PMCID>.txt (les positions des citations deja enregistrees
ne bougent donc pas) :
  ## Figure captions             legendes des figures
  ## Table footnotes             notes de bas de tableau
  ## Supporting Information — <fichier>    texte des annexes (PDF, DOCX, TXT) du depot PMC Open Access
et ecrit corpus/refs/<PMCID>.txt : le texte avec les renvois bibliographiques marques [[id]]
suivi de la liste des references, pour retrouver les publications sources d'une methode.

Les fichiers telecharges sont des donnees non fiables : ils sont lus, jamais executes.
```

**Lancer**

```bash
python -I enrich.py                 # tous les articles ayant un texte (idempotent)
python -I enrich.py PMC1234567      # un seul article
python -I enrich.py figs PMC1234567 # telecharge les figures dans corpus/fig/<PMCID>/
```

**Fonctions**

<details><summary><code>parse</code> — Lit le XML d&#x27;un article ; refuse les fichiers qui déclarent des entités (protection contre les XML piégés).</summary>

```python
def parse(pmcid)
```

<a href="enrich.py#L40-L48">Voir le code, lignes 40 à 48</a>

</details>

<details><summary><code>flat_all</code> — Texte complet d&#x27;un element (y compris ce que sections.flat ignore).</summary>

```python
def flat_all(el)
```

<a href="enrich.py#L51-L53">Voir le code, lignes 51 à 53</a>

</details>

<details><summary><code>captions_and_footnotes</code> — Récupère les légendes des figures et les notes sous les tableaux.</summary>

```python
def captions_and_footnotes(root)
```

<a href="enrich.py#L56-L73">Voir le code, lignes 56 à 73</a>

</details>

<details><summary><code>s3_keys</code> — Liste les fichiers de l&#x27;article disponibles sur le dépôt public de PMC (annexes, figures).</summary>

```python
def s3_keys(pmcid)
```

<a href="enrich.py#L76-L92">Voir le code, lignes 76 à 92</a>

</details>

<details><summary><code>text_of</code> — Texte d&#x27;une annexe ; None si le format n&#x27;est pas lisible.</summary>

```python
def text_of(name, data)
```

<a href="enrich.py#L95-L113">Voir le code, lignes 95 à 113</a>

</details>

<details><summary><code>supplementary</code> — [(nom, lignes)] pour chaque annexe textuelle du depot.</summary>

```python
def supplementary(pmcid, keys)
```

<a href="enrich.py#L116-L140">Voir le code, lignes 116 à 140</a>

</details>

<details><summary><code>references</code> — Texte avec renvois [[id]] + liste des references -&gt; corpus/refs/&lt;PMCID&gt;.txt et .json.</summary>

```python
def references(pmcid, root)
```

<a href="enrich.py#L143-L173">Voir le code, lignes 143 à 173</a>

</details>

<details><summary><code>enrich</code> — Complète le texte d&#x27;un article avec légendes, notes et annexes, toujours à la FIN du fichier.</summary>

```python
def enrich(con, pmcid, with_si=True)
```

Ajouter à la fin ne déplace pas les citations déjà enregistrées.

<a href="enrich.py#L176-L210">Voir le code, lignes 176 à 210</a>

</details>

<details><summary><code>figures</code> — Télécharge les images des figures dans corpus/fig/&lt;PMCID&gt;/.</summary>

```python
def figures(pmcid)
```

<a href="enrich.py#L213-L224">Voir le code, lignes 213 à 224</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : enrichit tous les articles, un seul, ou télécharge ses figures (figs).</summary>

```python
def main()
```

<a href="enrich.py#L227-L263">Voir le code, lignes 227 à 263</a>

</details>

</details>

### 2. Contrôler et charger

<details><summary><b><a href="load.py"><code>load.py</code></a></b> — Garde-fou : valide une extraction JSON (citations exactes, grille, cohérence) puis la charge en base. <i>(785 lignes, 21 fonctions)</i></summary>

```text
Validation et chargement d'une extraction (extractions/<PMCID>.json) dans la base.

    python -I load.py check PMC1234567     # validation seule, rien n'est ecrit
    python -I load.py load  PMC1234567     # validation puis insertion (remplace l'existant)

Toute citation doit etre une sous-chaine exacte du texte normalise de l'article
(corpus/text/<PMCID>.txt), aux espaces pres. Une seule erreur bloque le chargement.
```

**Lancer**

```bash
python -I load.py check PMC1234567     # validation seule, rien n'est ecrit
python -I load.py load  PMC1234567     # validation puis insertion (remplace l'existant)
```

**Fonctions**

<details><summary><code>expected_slots</code> — Dit quels réglages on attend pour une étape (par exemple température et durée pour un chauffage).</summary>

```python
def expected_slots(action)
```

<a href="load.py#L44-L49">Voir le code, lignes 44 à 49</a>

</details>

<details><summary><code>to_si</code> — Valeur normalisee quand la conversion est sans ambiguite, sinon (None, None).</summary>

```python
def to_si(name, value, unit)
```

<a href="load.py#L62-L79">Voir le code, lignes 62 à 79</a>

</details>

<details><summary><code>number_forms</code> — Liste les façons d&#x27;écrire un nombre (1000, 1,000, 1 000) pour le retrouver dans la citation.</summary>

```python
def number_forms(v)
```

<a href="load.py#L82-L107">Voir le code, lignes 82 à 107</a>

</details>

<details><summary><code>Checker</code> — Carnet de contrôle d&#x27;une extraction : note les erreurs (bloquantes) et les avertissements.</summary>

```python
class Checker
```

<a href="load.py#L110-L164">Voir le code, lignes 110 à 164</a>

</details>

<details><summary><code>__init__</code> — Prépare le contrôle : charge le texte de l&#x27;article qui servira de référence pour les citations.</summary>

```python
def __init__(self, pmcid)
```

<a href="load.py#L112-L117">Voir le code, lignes 112 à 117</a>

</details>

<details><summary><code>err</code> — Note une erreur ; une seule erreur suffit à refuser le chargement.</summary>

```python
def err(self, where, msg)
```

<a href="load.py#L119-L121">Voir le code, lignes 119 à 121</a>

</details>

<details><summary><code>warn</code> — Note un avertissement : signalé, mais n&#x27;empêche pas le chargement.</summary>

```python
def warn(self, where, msg)
```

<a href="load.py#L123-L125">Voir le code, lignes 123 à 125</a>

</details>

<details><summary><code>quote</code> — Verifie obj[&#x27;quote&#x27;] et renvoie (quote, section, debut, fin).</summary>

```python
def quote(self, where, obj, required=True)
```

<a href="load.py#L127-L148">Voir le code, lignes 127 à 148</a>

</details>

<details><summary><code>number</code> — Vérifie qu&#x27;une valeur est bien un nombre et qu&#x27;on le retrouve écrit dans sa citation.</summary>

```python
def number(self, where, obj, key='value_num')
```

<a href="load.py#L150-L164">Voir le code, lignes 150 à 164</a>

</details>

<details><summary><code>validate</code> — Contrôle complet d&#x27;une extraction (formats 1 et 2), environ 70 vérifications.</summary>

```python
def validate(pmcid, data)
```

Structure des voies et des branches, citations exactes, grille de reproductibilité, valeurs physiquement possibles, annotations obligatoires. Renvoie le carnet et l&#x27;ordre des voies.

<a href="load.py#L167-L416">Voir le code, lignes 167 à 416</a>

</details>

<details><summary><code>source</code> — Remonte de branche en parent jusqu&#x27;à la voie qui contient l&#x27;information demandée.</summary>

```python
def source(r, key)
```

<a href="load.py#L204-L208">Voir le code, lignes 204 à 208</a>

</details>

<details><summary><code>vocab_index</code> — Charge une fois pour toutes la liste officielle des noms (vocabulaire contrôlé, format 3).</summary>

```python
def vocab_index()
```

<a href="load.py#L423-L429">Voir le code, lignes 423 à 429</a>

</details>

<details><summary><code>vocab_name</code> — Nom officiel (ou ajout en attente) correspondant à `name`, None sinon ; avec prefix_ok, « nom_precision » est admis.</summary>

```python
def vocab_name(typ, name, prefix_ok=False)
```

<a href="load.py#L432-L445">Voir le code, lignes 432 à 445</a>

</details>

<details><summary><code>action_slots</code> — Réglages attendus pour une action du vocabulaire officiel (format 3).</summary>

```python
def action_slots(action)
```

<a href="load.py#L448-L453">Voir le code, lignes 448 à 453</a>

</details>

<details><summary><code>validate_v3</code> — Contrôles de l&#x27;architecture v2 : noms du vocabulaire, grille par technique, réglages structurés, lien résultat → mesure, « non cité » suspects (avertissements).</summary>

```python
def validate_v3(c, data, order, by_label)
```

<a href="load.py#L474-L570">Voir le code, lignes 474 à 570</a>

</details>

<details><summary><code>completeness</code> — Part des informations necessaires a la reproduction qui sont presentes (0-1).</summary>

```python
def completeness(route, by_label)
```

<a href="load.py#L573-L600">Voir le code, lignes 573 à 600</a>

</details>

<details><summary><code>inherited</code> — Va chercher chez le parent le plus proche une information que la branche ne répète pas.</summary>

```python
def inherited(key)
```

<a href="load.py#L575-L580">Voir le code, lignes 575 à 580</a>

</details>

<details><summary><code>material_id</code> — Retrouve le matériau en base (nom, formule, phase, morphologie) ou le crée s&#x27;il est nouveau.</summary>

```python
def material_id(con, m)
```

<a href="load.py#L603-L614">Voir le code, lignes 603 à 614</a>

</details>

<details><summary><code>insert</code> — Écrit l&#x27;extraction dans la base : efface l&#x27;ancienne version de l&#x27;article puis réinsère tout.</summary>

```python
def insert(con, pmcid, data, order, c)
```

Les doutes déjà tranchés par l&#x27;orchestrateur sont conservés.

<a href="load.py#L617-L755">Voir le code, lignes 617 à 755</a>

</details>

<details><summary><code>q</code> — Raccourci : vérifie une citation pendant l&#x27;écriture en base et renvoie sa position.</summary>

```python
def q(obj, required=True)
```

<a href="load.py#L635-L637">Voir le code, lignes 635 à 637</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : « check » contrôle sans rien écrire, « load » contrôle puis charge.</summary>

```python
def main()
```

<a href="load.py#L758-L781">Voir le code, lignes 758 à 781</a>

</details>

</details>

<details><summary><b><a href="critic_load.py"><code>critic_load.py</code></a></b> — Valide et charge les deux critiques (fidélité et science) d&#x27;un article. <i>(130 lignes, 2 fonctions)</i></summary>

```text
Valide et charge les critiques (fidelite et science) d'un article.

    python -I critic_load.py PMC1234567

Verifie que chaque `article_says` est une sous-chaine du texte, que chaque appui `litterature`
a une source, puis remplit les tables `critiques` et `plausibility`.
```

**Lancer**

```bash
python -I critic_load.py PMC1234567
```

**Fonctions**

<details><summary><code>ensure_tables</code> — Crée les tables des critiques si elles n&#x27;existent pas encore.</summary>

```python
def ensure_tables(con)
```

<a href="critic_load.py#L21-L46">Voir le code, lignes 21 à 46</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : vérifie que chaque passage cité par un critique existe dans l&#x27;article, puis charge les critiques.</summary>

```python
def main()
```

<a href="critic_load.py#L49-L126">Voir le code, lignes 49 à 126</a>

</details>

</details>

<details><summary><b><a href="canon.py"><code>canon.py</code></a></b> — Vocabulaire canonique : rattache chaque nom brut de paramètre ou de propriété à un nom commun. <i>(309 lignes, 10 fonctions)</i></summary>

```text
Vocabulaire canonique des paramètres et des propriétés (point 2 du plan du 28/10/2026).

Les noms bruts écrits par les extracteurs (682 noms de paramètres, 16 577 noms de propriétés) sont
conservés tels quels ; ce module leur associe un nom canonique et un groupe, dans des colonnes séparées
(`parameters.name_canon`, `outcomes.property_canon`, `outcomes.property_group`) et dans la table
`vocabulaire` (nom brut → canonique, groupe, occurrences). Rien n'est déduit sur les valeurs.

    python3 -I canon.py apply     # remplit les colonnes pour toutes les lignes et reconstruit `vocabulaire`
    python3 -I canon.py export    # écrit docs/vocabulaire/{parametres,proprietes}.csv et README.md
    python3 -I canon.py test      # part des occurrences non classées (« autre »)

`load.py` appelle `apply_paper` après chaque chargement. Les règles de propriétés sont celles de l'audit
de contenu (`analyses/audit_contenu.py` les importe d'ici) ; les règles de paramètres remplacent celles de
`analyses/audit_verification.py`. Première règle qui correspond, dans l'ordre : les cas particuliers
précèdent les cas généraux.
```

**Lancer**

```bash
python3 -I canon.py apply     # remplit les colonnes pour toutes les lignes et reconstruit `vocabulaire`
python3 -I canon.py export    # écrit docs/vocabulaire/{parametres,proprietes}.csv et README.md
python3 -I canon.py test      # part des occurrences non classées (« autre »)
```

**Fonctions**

<details><summary><code>norm_name</code> — Met un nom en forme standard : minuscules, espaces et tirets remplacés par « _ ».</summary>

```python
def norm_name(n)
```

<a href="canon.py#L68-L70">Voir le code, lignes 68 à 70</a>

</details>

<details><summary><code>canon_param</code> — Nom canonique d&#x27;un paramètre d&#x27;étape (ou &#x27;autre&#x27;).</summary>

```python
def canon_param(name)
```

<a href="canon.py#L73-L79">Voir le code, lignes 73 à 79</a>

</details>

<details><summary><code>canon_prop</code> — (propriété canonique, groupe) d&#x27;un nom de propriété de résultat ; (&#x27;autre&#x27;, &#x27;autre&#x27;) sinon.</summary>

```python
def canon_prop(p)
```

<a href="canon.py#L190-L196">Voir le code, lignes 190 à 196</a>

</details>

<details><summary><code>ensure_columns</code> — Ajoute à la base les colonnes des noms canoniques si elles manquent.</summary>

```python
def ensure_columns(con)
```

<a href="canon.py#L201-L208">Voir le code, lignes 201 à 208</a>

</details>

<details><summary><code>apply_paper</code> — Remplit les colonnes canoniques des lignes d&#x27;une publication (appelé par load.py).</summary>

```python
def apply_paper(con, paper_id)
```

<a href="canon.py#L211-L220">Voir le code, lignes 211 à 220</a>

</details>

<details><summary><code>rebuild_vocabulaire</code> — Reconstruit la table de correspondance nom brut → nom canonique, avec le nombre d&#x27;occurrences.</summary>

```python
def rebuild_vocabulaire(con)
```

<a href="canon.py#L223-L231">Voir le code, lignes 223 à 231</a>

</details>

<details><summary><code>apply_all</code> — Applique les règles de nommage à toute la base.</summary>

```python
def apply_all(con)
```

<a href="canon.py#L234-L242">Voir le code, lignes 234 à 242</a>

</details>

<details><summary><code>coverage</code> — Mesure la part des noms qui n&#x27;ont pas encore de nom canonique (classés « autre »).</summary>

```python
def coverage(con)
```

<a href="canon.py#L245-L254">Voir le code, lignes 245 à 254</a>

</details>

<details><summary><code>export</code> — Exporte les correspondances en fichiers CSV dans docs/vocabulaire/.</summary>

```python
def export(con)
```

<a href="canon.py#L257-L284">Voir le code, lignes 257 à 284</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : « apply » met à jour la base, « export » écrit les CSV.</summary>

```python
def main()
```

<a href="canon.py#L287-L305">Voir le code, lignes 287 à 305</a>

</details>

</details>

<details><summary><b><a href="reload_all.py"><code>reload_all.py</code></a></b> — Recharge les 500 extractions après une évolution de load.py ou du schéma. <i>(33 lignes, 1 fonctions)</i></summary>

```text
Recharge toutes les extractions deja chargees (apres une evolution de load.py ou du schema).

    python -I reload_all.py

Les rangs, paliers, niveaux de relecture et doutes tranches sont conserves.
```

**Lancer**

```bash
python -I reload_all.py
```

**Fonctions**

<details><summary><code>main</code> — Point d&#x27;entrée : recharge toutes les extractions, par exemple après une modification de load.py.</summary>

```python
def main()
```

<a href="reload_all.py#L16-L29">Voir le code, lignes 16 à 29</a>

</details>

</details>

<details><summary><b><a href="relabel.py"><code>relabel.py</code></a></b> — Renomme des voies dans une critique scientifique après un renommage. <i>(12 lignes, 0 fonctions)</i></summary>

```text
relabel.py PMCID ancien=nouveau ... : renomme des voies dans critiques/<PMCID>_science.json
apres un renommage decide par l'orchestrateur (les libelles d'origine du critique restent dans 'label_critique').
```

**Fonctions**

</details>

<details><summary><b><a href="diff_valeurs.py"><code>diff_valeurs.py</code></a></b> — Vérifie qu&#x27;aucune valeur chiffrée n&#x27;a disparu après une correction. <i>(53 lignes, 2 fonctions)</i></summary>

```text
Valeurs numeriques de l'ancienne version (git HEAD) absentes de la nouvelle extraction.

    python -I diff_valeurs.py PMC1234567

Sert apres une mise a niveau ou une correction qui a reecrit le fichier d'un bloc : toute valeur
(nombre + citation) presente avant doit se retrouver apres, sauf retrait voulu.
```

**Lancer**

```bash
python -I diff_valeurs.py PMC1234567
```

**Fonctions**

<details><summary><code>values</code> — Collecte toutes les valeurs chiffrées accompagnées de leur citation dans une extraction.</summary>

```python
def values(node, out)
```

<a href="diff_valeurs.py#L19-L30">Voir le code, lignes 19 à 30</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : compare l&#x27;ancienne et la nouvelle version et liste les valeurs disparues.</summary>

```python
def main()
```

<a href="diff_valeurs.py#L33-L49">Voir le code, lignes 33 à 49</a>

</details>

</details>

### 3. Piloter et auditer

<details><summary><b><a href="state.py"><code>state.py</code></a></b> — File d&#x27;attente et avancement : réserve les articles, consigne relectures et critiques. <i>(186 lignes, 4 fonctions)</i></summary>

```text
File d'attente, verrou et etat d'avancement.

python -I state.py status                 # resume + ecrit STATE.json
python -I state.py next 4                 # reserve 4 articles (reprend d'abord les 'in_progress')
python -I state.py reject PMC123 "raison" # ecarte un article (hors sujet, protocole absent...)
python -I state.py review PMC123 full 2 85   # relecture integrale : 2 valeurs corrigees sur 85
python -I state.py review PMC123 doubts      # seuls les doutes ont ete relus
python -I state.py doubt 17 "resolution"  # clot un doute
python -I state.py doubts PMC123          # liste les doutes de l'article
python -I state.py doubts PMC123 "resolution"   # clot tous ses doutes ouverts d'un coup
python -I state.py finding 12 corrige "note"   # statut d'une anomalie d'audit (corrige|accepte)
python -I state.py critic PMC123 done "bilan"   # seconde lecture critique traitee (ou: pending)
python -I state.py critiques PMC123             # liste les constats du critique de fidelite
python -I state.py critiques PMC123 12 corrige "note"   # statut d'un constat (corrige|accepte|rejete)
python -I state.py critiques PMC123 all accepte "note"  # tous les constats encore ouverts
python -I state.py lock | touch | unlock   # touch : prolonge le verrou pendant une longue execution
```

**Lancer**

```bash
python -I state.py status                 # resume + ecrit STATE.json
python -I state.py next 4                 # reserve 4 articles (reprend d'abord les 'in_progress')
python -I state.py reject PMC123 "raison" # ecarte un article (hors sujet, protocole absent...)
python -I state.py review PMC123 full 2 85   # relecture integrale : 2 valeurs corrigees sur 85
python -I state.py review PMC123 doubts      # seuls les doutes ont ete relus
python -I state.py doubt 17 "resolution"  # clot un doute
python -I state.py doubts PMC123          # liste les doutes de l'article
python -I state.py doubts PMC123 "resolution"   # clot tous ses doutes ouverts d'un coup
python -I state.py finding 12 corrige "note"   # statut d'une anomalie d'audit (corrige|accepte)
python -I state.py critic PMC123 done "bilan"   # seconde lecture critique traitee (ou: pending)
python -I state.py critiques PMC123             # liste les constats du critique de fidelite
python -I state.py critiques PMC123 12 corrige "note"   # statut d'un constat (corrige|accepte|rejete)
python -I state.py critiques PMC123 all accepte "note"  # tous les constats encore ouverts
python -I state.py lock | touch | unlock   # touch : prolonge le verrou pendant une longue execution
```

**Fonctions**

<details><summary><code>needs_full_review</code> — Tirage stable d&#x27;une execution a l&#x27;autre (depend seulement du PMCID).</summary>

```python
def needs_full_review(pmcid, seq)
```

<a href="state.py#L34-L38">Voir le code, lignes 34 à 38</a>

</details>

<details><summary><code>status</code> — Fait le point : combien d&#x27;articles en attente, en cours, extraits, rejetés ; écrit STATE.json.</summary>

```python
def status(con)
```

<a href="state.py#L41-L90">Voir le code, lignes 41 à 90</a>

</details>

<details><summary><code>next_papers</code> — Choisit les prochains articles : d&#x27;abord ceux interrompus, puis ceux de la famille la moins représentée.</summary>

```python
def next_papers(con, n)
```

<a href="state.py#L93-L109">Voir le code, lignes 93 à 109</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : status, next, reject, review, critic… (voir la docstring du module).</summary>

```python
def main()
```

<a href="state.py#L112-L182">Voir le code, lignes 112 à 182</a>

</details>

</details>

<details><summary><b><a href="audit.py"><code>audit.py</code></a></b> — Audit d&#x27;un palier de 50 publications : contrôles automatiques et échantillon à relire. <i>(378 lignes, 15 fonctions)</i></summary>

```text
Audit de palier (toutes les 50 publications).

    python -I audit.py 1          # audite le palier 1 (publications 1 a 50)

Ecrit audits/palier_NNN.md, remplit audit_findings et exporte synthese_dump.sql.
Les controles automatiques ne remplacent pas la relecture : le rapport liste un
echantillon que l'orchestrateur doit verifier a la main, puis consigner dans
audits/palier_NNN_relecture.md (le palier n'est valide qu'avec ce fichier).
```

**Lancer**

```bash
python -I audit.py 1          # audite le palier 1 (publications 1 a 50)
```

**Fonctions**

<details><summary><code>elements_of</code> — Trouve les éléments chimiques d&#x27;une formule (reconnaît aussi FA et MA des pérovskites).</summary>

```python
def elements_of(formula)
```

<a href="audit.py#L58-L64">Voir le code, lignes 58 à 64</a>

</details>

<details><summary><code>reagent_elements</code> — Trouve les éléments qu&#x27;apporte un réactif, par sa formule ou par son nom.</summary>

```python
def reagent_elements(g)
```

<a href="audit.py#L67-L79">Voir le code, lignes 67 à 79</a>

</details>

<details><summary><code>Audit</code> — Audit d&#x27;un palier de 50 publications : lance les contrôles et garde les anomalies trouvées.</summary>

```python
class Audit
```

<a href="audit.py#L82-L310">Voir le code, lignes 82 à 310</a>

</details>

<details><summary><code>__init__</code> — Prépare l&#x27;audit : sélectionne les publications et les voies du palier.</summary>

```python
def __init__(self, con, palier)
```

<a href="audit.py#L84-L93">Voir le code, lignes 84 à 93</a>

</details>

<details><summary><code>q</code> — Lance une requête SQL limitée aux publications du palier.</summary>

```python
def q(self, sql, *args)
```

<a href="audit.py#L95-L97">Voir le code, lignes 95 à 97</a>

</details>

<details><summary><code>add</code> — Enregistre une anomalie (type de contrôle, gravité, endroit, description).</summary>

```python
def add(self, check, severity, paper_id, target, desc, route_id=None)
```

<a href="audit.py#L99-L101">Voir le code, lignes 99 à 101</a>

</details>

<details><summary><code>inherited</code> — Lignes de `table` de l&#x27;ancetre le plus proche qui en possede.</summary>

```python
def inherited(self, route, table)
```

<a href="audit.py#L103-L111">Voir le code, lignes 103 à 111</a>

</details>

<details><summary><code>all_reagents</code> — Reactifs de la voie et de tous ses ancetres (ceux d&#x27;une branche s&#x27;ajoutent).</summary>

```python
def all_reagents(self, route)
```

<a href="audit.py#L113-L119">Voir le code, lignes 113 à 119</a>

</details>

<details><summary><code>citations</code> — Revérifie en base que chaque citation se trouve bien dans le texte de l&#x27;article.</summary>

```python
def citations(self)
```

<a href="audit.py#L122-L153">Voir le code, lignes 122 à 153</a>

</details>

<details><summary><code>physique</code> — Cherche les valeurs physiquement impossibles ou suspectes (température, pH, durée…).</summary>

```python
def physique(self)
```

<a href="audit.py#L156-L205">Voir le code, lignes 156 à 205</a>

</details>

<details><summary><code>chimie</code> — Vérifie que les éléments du produit sont apportés par les réactifs (un Zn dans le produit exige un réactif au Zn).</summary>

```python
def chimie(self)
```

<a href="audit.py#L208-L237">Voir le code, lignes 208 à 237</a>

</details>

<details><summary><code>coherence</code> — Vérifie la structure : annotations obligatoires, branches qui déclarent ce qu&#x27;elles changent.</summary>

```python
def coherence(self)
```

<a href="audit.py#L240-L284">Voir le code, lignes 240 à 284</a>

</details>

<details><summary><code>save</code> — Écrit les anomalies en base en gardant celles que l&#x27;orchestrateur a déjà acceptées.</summary>

```python
def save(self)
```

<a href="audit.py#L287-L298">Voir le code, lignes 287 à 298</a>

</details>

<details><summary><code>sample</code> — Tire au hasard 30 valeurs que l&#x27;orchestrateur doit relire à la main.</summary>

```python
def sample(self, n=30)
```

<a href="audit.py#L300-L310">Voir le code, lignes 300 à 310</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : audit.py N audite le palier N et écrit audits/palier_NNN.md.</summary>

```python
def main()
```

<a href="audit.py#L313-L374">Voir le code, lignes 313 à 374</a>

</details>

</details>

<details><summary><b><a href="sources_check.py"><code>sources_check.py</code></a></b> — Vérifie contre Crossref les DOI cités par la critique scientifique. <i>(133 lignes, 5 fonctions)</i></summary>

```text
Verifie contre Crossref les DOI cites par le critique scientifique (titre et annee).

    python -I sources_check.py PMC1234567        # toutes les sources de l'article
    python -I sources_check.py PMC1234567 5      # les 5 premieres
    python -I sources_check.py --palier 2 10     # 10 sources tirees au hasard dans le palier

Une source dont le DOI n'existe pas, ou dont le titre Crossref ne correspond pas a celui donne
par le critique, est une anomalie bloquante : la critique scientifique de l'article est a refaire.
```

**Lancer**

```bash
python -I sources_check.py PMC1234567        # toutes les sources de l'article
python -I sources_check.py PMC1234567 5      # les 5 premieres
python -I sources_check.py --palier 2 10     # 10 sources tirees au hasard dans le palier
```

**Fonctions**

<details><summary><code>sources</code> — Rassemble les sources citées par le critique scientifique (sans doublon).</summary>

```python
def sources(con, where, args)
```

<a href="sources_check.py#L26-L39">Voir le code, lignes 26 à 39</a>

</details>

<details><summary><code>simplify</code> — Titre comparable : sans balises, tirets et espaces typographiques, en minuscules.</summary>

```python
def simplify(title)
```

<a href="sources_check.py#L42-L48">Voir le code, lignes 42 à 48</a>

</details>

<details><summary><code>check</code> — Titre et annee Crossref. Un 404 est definitif ; une erreur reseau, un 429 ou un 5xx est relance trois fois (2, 8, 30 s) avant de conclure : sinon le DOI tombait a tort sur le repli doi.org.</summary>

```python
def check(doi)
```

<a href="sources_check.py#L51-L60">Voir le code, lignes 51 à 60</a>

</details>

<details><summary><code>lookup</code> — DOI probable d&#x27;une source donnee sans DOI, par recherche de titre sur Crossref.</summary>

```python
def lookup(title)
```

<a href="sources_check.py#L63-L72">Voir le code, lignes 63 à 72</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : vérifie les DOI d&#x27;un article ou d&#x27;un échantillon tiré dans un palier (base ouverte en lecture seule).</summary>

```python
def main()
```

<a href="sources_check.py#L75-L129">Voir le code, lignes 75 à 129</a>

</details>

</details>

### 4. Lire et comparer

<details><summary><b><a href="review.py"><code>review.py</code></a></b> — Vue compacte d&#x27;une extraction, une ligne par valeur avec sa citation. <i>(77 lignes, 2 fonctions)</i></summary>

```text
Vue compacte d'une extraction pour la relecture : une ligne par valeur, avec sa citation.

python -I review.py PMC1234567            # tout
python -I review.py PMC1234567 doubts     # seulement le decoupage en voies et les doutes
python -I review.py PMC1234567 science    # tout, sans les citations (critique scientifique : moitie moins de texte)
```

**Lancer**

```bash
python -I review.py PMC1234567            # tout
python -I review.py PMC1234567 doubts     # seulement le decoupage en voies et les doutes
python -I review.py PMC1234567 science    # tout, sans les citations (critique scientifique : moitie moins de texte)
```

**Fonctions**

<details><summary><code>val</code> — Écrit une valeur et son unité en texte court.</summary>

```python
def val(o, num='value_num', text='value_text')
```

<a href="review.py#L16-L19">Voir le code, lignes 16 à 19</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : affiche une extraction, une ligne par valeur, avec ou sans citations.</summary>

```python
def main()
```

<a href="review.py#L22-L73">Voir le code, lignes 22 à 73</a>

</details>

</details>

<details><summary><b><a href="fiche.py"><code>fiche.py</code></a></b> — Fiche Markdown lisible par un chimiste (fiches/&lt;PMCID&gt;.md). <i>(110 lignes, 3 fonctions)</i></summary>

```text
Fiche de synthese lisible : chaque etape, ses parametres, et les cases « non cite ».

python -I fiche.py PMC1234567          # -> fiches/PMC1234567.md (toutes les voies de l'article)
python -I fiche.py                     # toutes les publications extraites
```

**Lancer**

```bash
python -I fiche.py PMC1234567          # -> fiches/PMC1234567.md (toutes les voies de l'article)
python -I fiche.py                     # toutes les publications extraites
```

**Fonctions**

<details><summary><code>val</code> — Écrit une valeur et son unité en texte court.</summary>

```python
def val(num, text, unit)
```

<a href="fiche.py#L15-L18">Voir le code, lignes 15 à 18</a>

</details>

<details><summary><code>fiche</code> — Rédige la fiche d&#x27;une publication : chaque voie, chaque étape, ses réglages et ce que l&#x27;article ne dit pas.</summary>

```python
def fiche(con, paper)
```

<a href="fiche.py#L21-L93">Voir le code, lignes 21 à 93</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : fiche d&#x27;une publication, ou de toutes.</summary>

```python
def main()
```

<a href="fiche.py#L96-L106">Voir le code, lignes 96 à 106</a>

</details>

</details>

<details><summary><b><a href="compare.py"><code>compare.py</code></a></b> — Liste les voies déjà extraites pour un même matériau. <i>(49 lignes, 1 fonctions)</i></summary>

```text
Voies deja extraites pour un materiau donne, pour comparer une synthese aux autres.

python -I compare.py "ZnO"
python -I compare.py "hydroxyapatite"
```

**Lancer**

```bash
python -I compare.py "ZnO"
python -I compare.py "hydroxyapatite"
```

**Fonctions**

<details><summary><code>main</code> — Point d&#x27;entrée : liste les voies d&#x27;un matériau donné pour comparer leurs conditions et résultats.</summary>

```python
def main()
```

<a href="compare.py#L14-L42">Voir le code, lignes 14 à 42</a>

</details>

</details>

<details><summary><b><a href="echantillon.py"><code>echantillon.py</code></a></b> — Tire des valeurs au hasard pour une vérification humaine (page HTML). <i>(84 lignes, 1 fonctions)</i></summary>

```text
Fiche de verification humaine : tire des valeurs au hasard et les presente avec leur
citation, le passage de l'article autour, et les liens vers l'article et le PDF local.

    python -I echantillon.py            # 40 valeurs au hasard -> audits/verification/echantillon.html
    python -I echantillon.py 100 7      # 100 valeurs, graine 7 (meme graine = meme tirage)
```

**Lancer**

```bash
python -I echantillon.py            # 40 valeurs au hasard -> audits/verification/echantillon.html
python -I echantillon.py 100 7      # 100 valeurs, graine 7 (meme graine = meme tirage)
```

**Fonctions**

<details><summary><code>main</code> — Point d&#x27;entrée : tire des valeurs au hasard et fabrique une page HTML de vérification humaine.</summary>

```python
def main()
```

<a href="echantillon.py#L46-L80">Voir le code, lignes 46 à 80</a>

</details>

</details>

### `analyses/` : mesures et site (base en lecture seule)

<details><summary><b><a href="analyses/audit_contenu.py"><code>audit_contenu.py</code></a></b> — Types de synthèse, propriétés, conditions, trous, limites : jeux de données JSON. <i>(711 lignes, 16 fonctions)</i></summary>

```text
Audit de contenu de synthese.db : types de synthèse, propriétés, conditions, trous, qualité, limites.

Usage : python3 -I analyses/audit_contenu.py [--out docs/audit_contenu/data]
Produit un fichier JSON par jeu de données (lignes = objets) et summary.json.
Les sorties des agents (mécanismes, références web) sont lues dans docs/audit_contenu/sources/ si présentes.
Ne modifie jamais la base.
```

**Fonctions**

<details><summary><code>canon_from</code> — Range un texte dans une catégorie selon la première règle (motif) qui lui correspond.</summary>

```python
def canon_from(rules, text, default)
```

<a href="analyses/audit_contenu.py#L130-L137">Voir le code, lignes 130 à 137</a>

</details>

<details><summary><code>norm_unit</code> — Écrit une unité de façon uniforme (mg mL−1, mg·mL⁻¹ et mg/mL deviennent la même chose).</summary>

```python
def norm_unit(u)
```

<a href="analyses/audit_contenu.py#L140-L149">Voir le code, lignes 140 à 149</a>

</details>

<details><summary><code>to_hours</code> — Convertit une durée en heures.</summary>

```python
def to_hours(v, u)
```

<a href="analyses/audit_contenu.py#L152-L167">Voir le code, lignes 152 à 167</a>

</details>

<details><summary><code>to_celsius</code> — Convertit une température en degrés Celsius.</summary>

```python
def to_celsius(v, u)
```

<a href="analyses/audit_contenu.py#L170-L176">Voir le code, lignes 170 à 176</a>

</details>

<details><summary><code>pct</code> — Pourcentage a/b arrondi à une décimale.</summary>

```python
def pct(a, b)
```

<a href="analyses/audit_contenu.py#L179-L181">Voir le code, lignes 179 à 181</a>

</details>

<details><summary><code>quantiles</code> — Renvoie le premier quartile, la médiane et le troisième quartile d&#x27;une liste.</summary>

```python
def quantiles(xs)
```

<a href="analyses/audit_contenu.py#L184-L193">Voir le code, lignes 184 à 193</a>

</details>

<details><summary><code>q</code> — Valeur de la liste triée à la position p (entre 0 et 1).</summary>

```python
def q(p)
```

<a href="analyses/audit_contenu.py#L190-L192">Voir le code, lignes 190 à 192</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : calcule tous les jeux de données de l&#x27;audit de contenu (base en lecture seule).</summary>

```python
def main()
```

<a href="analyses/audit_contenu.py#L197-L656">Voir le code, lignes 197 à 656</a>

</details>

<details><summary><code>tree</code> — Une voie et toutes ses branches, petites-branches comprises.</summary>

```python
def tree(rid)
```

<a href="analyses/audit_contenu.py#L221-L226">Voir le code, lignes 221 à 226</a>

</details>

<details><summary><code>ancestors</code> — Une voie et tous ses parents, jusqu&#x27;à la voie de base.</summary>

```python
def ancestors(rid)
```

<a href="analyses/audit_contenu.py#L228-L234">Voir le code, lignes 228 à 234</a>

</details>

<details><summary><code>route_props</code> — Propriétés mesurées sur une voie et ses branches.</summary>

```python
def route_props(rid)
```

<a href="analyses/audit_contenu.py#L295-L301">Voir le code, lignes 295 à 301</a>

</details>

<details><summary><code>route_conditions</code> — Résume les conditions d&#x27;une voie : température maximale, durée, atmosphère, pH, autoclave…</summary>

```python
def route_conditions(rid)
```

<a href="analyses/audit_contenu.py#L303-L349">Voir le code, lignes 303 à 349</a>

</details>

<details><summary><code>signature</code> — Devine le type de synthèse d&#x27;une voie à partir de ses actions, équipements et conditions.</summary>

```python
def signature(rid)
```

<a href="analyses/audit_contenu.py#L351-L385">Voir le code, lignes 351 à 385</a>

</details>

<details><summary><code>bundle</code> — Jeux de données regroupés pour le tableau de bord (moins de fichiers, colonnes homogènes).</summary>

```python
def bundle(D, out)
```

<a href="analyses/audit_contenu.py#L659-L707">Voir le code, lignes 659 à 707</a>

</details>

<details><summary><code>add</code> — Ajoute des lignes au tableau récapitulatif.</summary>

```python
def add(table, rows, cle, n, pct=None, extra=None)
```

<a href="analyses/audit_contenu.py#L665-L668">Voir le code, lignes 665 à 668</a>

</details>

<details><summary><code>cross</code> — Ajoute des lignes au tableau croisé (deux critères à la fois).</summary>

```python
def cross(table, rows, a_, b_, n, c=None, flag=None, ordre=None, total=None)
```

<a href="analyses/audit_contenu.py#L681-L684">Voir le code, lignes 681 à 684</a>

</details>

</details>

<details><summary><b><a href="analyses/audit_grilles.py"><code>audit_grilles.py</code></a></b> — Respect des grilles de réglages de synthèse et de caractérisation. <i>(200 lignes, 2 fonctions)</i></summary>

```text
Respect des grilles de réglages : synthèse (imposée par load.py) et caractérisation (non imposée).

    python3 -I analyses/audit_grilles.py   → audits/audit_grilles.md, docs/audit_contenu/data/audit_grilles.json

A. Grille de synthèse (`load.py`, EXPECTED_STEP / EXPECTED_REAGENT / EXPECTED_ROUTE) :
   - remplissage : chaque case attendue est citée ou déclarée `not_stated` (le contrôle l'impose) ;
   - justesse des `not_stated` : une case déclarée absente alors que la citation de l'étape contient
     la valeur (température, durée, vitesse…) est suspecte ; pureté et fournisseur déclarés absents
     alors qu'une phrase de l'article nomme le réactif avec un fournisseur ou un grade ;
   - couverture : réglages de procédé hors grille (jamais exigés) cités ou non.
B. Grille de caractérisation (aucune n'est imposée) : part des entrées avec appareil et conditions,
   réglages attendus par technique présents dans `conditions`, et présents dans l'article.
```

**Lancer**

```bash
python3 -I analyses/audit_grilles.py   → audits/audit_grilles.md, docs/audit_contenu/data/audit_grilles.json
```

**Fonctions**

<details><summary><code>main</code> — Point d&#x27;entrée : mesure si les grilles de réglages sont remplies et si les « non cité » sont justes.</summary>

```python
def main()
```

<a href="analyses/audit_grilles.py#L62-L196">Voir le code, lignes 62 à 196</a>

</details>

<details><summary><code>text</code> — Texte d&#x27;un article, lu une seule fois puis gardé en mémoire.</summary>

```python
def text(p)
```

<a href="analyses/audit_grilles.py#L69-L74">Voir le code, lignes 69 à 74</a>

</details>

</details>

<details><summary><b><a href="analyses/audit_parametres.py"><code>audit_parametres.py</code></a></b> — Paramètres essentiels par méthode : cités, déclarés absents ou hors grille. <i>(88 lignes, 1 fonctions)</i></summary>

```text
Profil de paramètres par méthode de synthèse et couverture des paramètres essentiels.
Usage : python3 -I analyses/audit_parametres.py  → docs/audit_contenu/data/{profil_parametres,homogeneite_methodes,essentiels_methode,reactifs_quantites}.json
Trois états par (voie, paramètre) : cité ; déclaré « non cité » par l'extracteur (manque de l'article) ; absent de la grille (manque de l'extraction).
```

**Fonctions**

<details><summary><code>main</code> — Point d&#x27;entrée : pour chaque méthode, quels paramètres essentiels sont cités, déclarés absents ou oubliés.</summary>

```python
def main()
```

<a href="analyses/audit_parametres.py#L37-L87">Voir le code, lignes 37 à 87</a>

</details>

</details>

<details><summary><b><a href="analyses/audit_verification.py"><code>audit_verification.py</code></a></b> — Branches sans résultat, stœchiométrie, synonymes, conversions SI. <i>(105 lignes, 5 fonctions)</i></summary>

```text
Contrôles de vérification de la base (points 2 à 7 de l'audit de contenu) :
2. branches sans résultat propre ; 3. stœchiométrie nominale des précurseurs contre la formule du produit ;
4. complétude contre verdict de la critique scientifique ; 5. variation d'une branche → effet mesuré ;
6. synonymes de noms de paramètres ; 7. couverture des conversions SI.
Usage : python3 -I analyses/audit_verification.py → docs/audit_contenu/data/verif_*.json. Ne modifie pas la base.
```

**Fonctions**

<details><summary><code>parse_formula</code> — Composition élémentaire d&#x27;une formule simple (parenthèses, hydrates &#x27;·xH2O&#x27;). None si non lisible.</summary>

```python
def parse_formula(f)
```

<a href="analyses/audit_verification.py#L19-L57">Voir le code, lignes 19 à 57</a>

</details>

<details><summary><code>molar_mass</code> — Masse molaire d&#x27;une composition (g/mol).</summary>

```python
def molar_mass(comp)
```

<a href="analyses/audit_verification.py#L60-L62">Voir le code, lignes 60 à 62</a>

</details>

<details><summary><code>moles</code> — Convertit une quantité de réactif (mol, mmol, g, mg) en moles.</summary>

```python
def moles(amount, unit, comp)
```

<a href="analyses/audit_verification.py#L65-L79">Voir le code, lignes 65 à 79</a>

</details>

<details><summary><code>num</code> — Extrait le premier nombre d&#x27;un texte (accepte la virgule décimale).</summary>

```python
def num(s)
```

<a href="analyses/audit_verification.py#L82-L87">Voir le code, lignes 82 à 87</a>

</details>

<details><summary><code>spearman</code> — Corrélation de rang de Spearman : les deux séries montent-elles ensemble ?</summary>

```python
def spearman(x, y)
```

<a href="analyses/audit_verification.py#L90-L102">Voir le code, lignes 90 à 102</a>

</details>

</details>

<details><summary><b><a href="analyses/build_architecture.py"><code>build_architecture.py</code></a></b> — Génère ARCHITECTURE.md : schémas du pipeline et explication de chaque programme. <i>(470 lignes, 8 fonctions)</i></summary>

```text
Génère ARCHITECTURE.md : schémas du pipeline (Mermaid) et explication de chaque programme et fonction.

    python3 -I analyses/build_architecture.py   → ARCHITECTURE.md

Les descriptions des fonctions viennent de leurs docstrings, lues dans le code : relancer après toute
modification d'un programme pour garder signatures et numéros de ligne à jour. Les textes des schémas et
les descriptions courtes des programmes sont écrits ci-dessous.
```

**Lancer**

```bash
python3 -I analyses/build_architecture.py   → ARCHITECTURE.md
```

**Fonctions**

<details><summary><code>agent</code> — Schéma d&#x27;un agent : programme → fichier de contexte → agent → scripts lancés et fichiers écrits.</summary>

```python
def agent(i, title, pairs, act, scripts, out)
```

<a href="analyses/build_architecture.py#L176-L186">Voir le code, lignes 176 à 186</a>

</details>

<details><summary><code>publies</code> — Fichiers présents dans la vitrine publique : publier_vitrine.LISTE, ou tout ce qui existe dans la vitrine elle-même.</summary>

```python
def publies()
```

<a href="analyses/build_architecture.py#L321-L327">Voir le code, lignes 321 à 327</a>

</details>

<details><summary><code>lire</code> — Lit un programme : docstring du module, nombre de lignes, fonctions avec signature et docstring.</summary>

```python
def lire(path)
```

<a href="analyses/build_architecture.py#L330-L340">Voir le code, lignes 330 à 340</a>

</details>

<details><summary><code>mermaid</code> — Bloc Mermaid, rendu tel quel par GitHub.</summary>

```python
def mermaid(code)
```

<a href="analyses/build_architecture.py#L343-L345">Voir le code, lignes 343 à 345</a>

</details>

<details><summary><code>programme</code> — Bloc dépliable d&#x27;un programme : description, lancement, puis une ligne dépliable par fonction.</summary>

```python
def programme(path, lien=True)
```

<a href="analyses/build_architecture.py#L348-L370">Voir le code, lignes 348 à 370</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : régénère ARCHITECTURE.md à partir du code (docstrings, signatures, numéros de ligne).</summary>

```python
def main()
```

Dans la vitrine publique (ou avec --vitrine), le fichier ne décrit que la v1 et les programmes publiés.

<a href="analyses/build_architecture.py#L373-L466">Voir le code, lignes 373 à 466</a>

</details>

<details><summary><code>ancre</code> — Ancre GitHub d&#x27;un titre de section : minuscules, ponctuation retirée, espaces en tirets.</summary>

```python
def ancre(t)
```

<a href="analyses/build_architecture.py#L386-L390">Voir le code, lignes 386 à 390</a>

</details>

<details><summary><code>h2</code> — Titre de section numéroté.</summary>

```python
def h2(t)
```

<a href="analyses/build_architecture.py#L392-L394">Voir le code, lignes 392 à 394</a>

</details>

</details>

<details><summary><b><a href="analyses/build_site.py"><code>build_site.py</code></a></b> — Graphiques SVG, page docs/index.html et blocs « Analyse » des README. <i>(492 lignes, 18 fonctions)</i></summary>

```text
Vitrine du dépôt : graphiques SVG (docs/img/), page à onglets FR/EN pour GitHub Pages (docs/index.html)
et blocs « Analyse » des README. Tout vient des jeux de données de docs/audit_contenu/data/ (produits par
analyses/audit_contenu.py, audit_parametres.py, audit_verification.py, compare_blind.py) : relancer après toute mise à jour.

Usage : python3 -I analyses/build_site.py
Sorties : docs/img/<graphique>_<fr|en>.svg ; docs/index.html ; blocs entre <!-- SITE:... --> dans README.md et README.fr.md.
Sans dépendance (SVG écrit à la main). Le texte est écrit une fois, rendu en HTML et en Markdown.
```

**Fonctions**

<details><summary><code>n</code> — Écrit un nombre avec séparateur de milliers, à la française ou à l&#x27;anglaise.</summary>

```python
def n(x, lg, dec=0)
```

<a href="analyses/build_site.py#L62-L65">Voir le code, lignes 62 à 65</a>

</details>

<details><summary><code>p</code> — Écrit un pourcentage, à la française (12,5 %) ou à l&#x27;anglaise (12.5%).</summary>

```python
def p(x, lg, dec=1)
```

<a href="analyses/build_site.py#L66-L69">Voir le code, lignes 66 à 69</a>

</details>

<details><summary><code>esc</code> — Protège un texte avant de le mettre dans du HTML ou du SVG.</summary>

```python
def esc(s)
```

<a href="analyses/build_site.py#L80-L82">Voir le code, lignes 80 à 82</a>

</details>

<details><summary><code>frame</code> — Cadre commun d&#x27;un graphique SVG : taille, titre, sous-titre.</summary>

```python
def frame(w, h, title, sub, body, standalone)
```

<a href="analyses/build_site.py#L84-L88">Voir le code, lignes 84 à 88</a>

</details>

<details><summary><code>trunc</code> — Raccourcit un texte trop long et ajoute « … ».</summary>

```python
def trunc(s, k)
```

<a href="analyses/build_site.py#L90-L92">Voir le code, lignes 90 à 92</a>

</details>

<details><summary><code>bars</code> — items : (libellé, valeur, classe)</summary>

```python
def bars(items, title, sub, standalone, w=760, labw=230, fmt=None, vmax=None)
```

<a href="analyses/build_site.py#L94-L103">Voir le code, lignes 94 à 103</a>

</details>

<details><summary><code>stacked</code> — items : (libellé, [valeurs]) ; séries : [(nom, classe)] ; barres normalisées à 100 %</summary>

```python
def stacked(items, series, title, sub, standalone, w=760, labw=230)
```

<a href="analyses/build_site.py#L105-L121">Voir le code, lignes 105 à 121</a>

</details>

<details><summary><code>charts</code> — small : cartes de 440 px pour la grille de la page d&#x27;accueil (8 lignes au plus, sans sous-titre).</summary>

```python
def charts(lg, standalone, small=False)
```

<a href="analyses/build_site.py#L124-L170">Voir le code, lignes 124 à 170</a>

</details>

<details><summary><code>bars</code> — Version réduite du graphique en barres (8 premières barres, titre court).</summary>

```python
def bars(items, title, sub, standalone, w=760, labw=230, fmt=None, vmax=None)
```

<a href="analyses/build_site.py#L129-L131">Voir le code, lignes 129 à 131</a>

</details>

<details><summary><code>stacked</code> — Version réduite du graphique en barres empilées.</summary>

```python
def stacked(items, series, title, sub, standalone, w=760, labw=230)
```

<a href="analyses/build_site.py#L132-L134">Voir le code, lignes 132 à 134</a>

</details>

<details><summary><code>content</code> — Blocs : (type, ...) ; types : h2 h3 p ul ol kpis chart table code note. Markdown léger dans les textes (** ` [](]).</summary>

```python
def content(lg)
```

<a href="analyses/build_site.py#L173-L294">Voir le code, lignes 173 à 294</a>

</details>

<details><summary><code>inline_md</code> — Convertit un peu de Markdown (gras, code, liens) en HTML.</summary>

```python
def inline_md(s)
```

<a href="analyses/build_site.py#L297-L301">Voir le code, lignes 297 à 301</a>

</details>

<details><summary><code>picture</code> — Image qui change selon le thème clair ou sombre du lecteur.</summary>

```python
def picture(light, dark, alt, width=None)
```

<a href="analyses/build_site.py#L303-L307">Voir le code, lignes 303 à 307</a>

</details>

<details><summary><code>render_md</code> — fold : chaque section h2 devient un bloc &lt;details&gt; repliable (README, sous la grille d&#x27;accueil).</summary>

```python
def render_md(blocks, lg, svgs, base='###', prefix='docs/img/', fold=False)
```

<a href="analyses/build_site.py#L309-L331">Voir le code, lignes 309 à 331</a>

</details>

<details><summary><code>render_html</code> — Transforme les blocs de texte de la page en HTML.</summary>

```python
def render_html(blocks, lg, svgs)
```

<a href="analyses/build_site.py#L333-L347">Voir le code, lignes 333 à 347</a>

</details>

<details><summary><code>captions</code> — Légendes courtes des graphiques de la page d&#x27;accueil, en français et en anglais.</summary>

```python
def captions(lg)
```

<a href="analyses/build_site.py#L420-L431">Voir le code, lignes 420 à 431</a>

</details>

<details><summary><code>visual_md</code> — Grille des graphiques de la page d&#x27;accueil, en Markdown pour le README.</summary>

```python
def visual_md(lg, code, small)
```

<a href="analyses/build_site.py#L433-L455">Voir le code, lignes 433 à 455</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : génère graphiques, page docs/index.html et blocs « Analyse » des README.</summary>

```python
def main()
```

<a href="analyses/build_site.py#L457-L489">Voir le code, lignes 457 à 489</a>

</details>

</details>

<details><summary><b><a href="analyses/build_visuels.py"><code>build_visuels.py</code></a></b> — Visuels d&#x27;accueil : pipeline, chiffres, modèle de données, exemple. <i>(351 lignes, 15 fonctions)</i></summary>

```text
Visuels de la page d'accueil GitHub : schéma du pipeline, chiffres clés, modèle de données, exemple dessiné
d'une voie et de ses branches. Chaque visuel existe en français et en anglais, en thème clair et sombre
(README : <picture> avec prefers-color-scheme). Appelé par analyses/build_site.py ; utilisable seul.

Les chiffres viennent de docs/audit_contenu/data/summary.json, des constantes de palier de build_site.py
(rapports audits/palier_NNN_relecture.md) et, pour l'exemple, de extractions/PMC6199062.json (lecture seule).
Sans dépendance. Sorties : docs/img/accueil/<visuel>_<fr|en>_<light|dark>.svg
```

**Fonctions**

<details><summary><code>esc</code> — Protège un texte avant de le mettre dans du SVG.</summary>

```python
def esc(s)
```

<a href="analyses/build_visuels.py#L26-L28">Voir le code, lignes 26 à 28</a>

</details>

<details><summary><code>nb</code> — Écrit un nombre avec séparateur de milliers, à la française ou à l&#x27;anglaise.</summary>

```python
def nb(x, lg, dec=0)
```

<a href="analyses/build_visuels.py#L31-L34">Voir le code, lignes 31 à 34</a>

</details>

<details><summary><code>svg</code> — Enveloppe commune d&#x27;un visuel SVG (taille, couleurs du thème, pointe de flèche).</summary>

```python
def svg(w, h, label, body, th)
```

<a href="analyses/build_visuels.py#L37-L44">Voir le code, lignes 37 à 44</a>

</details>

<details><summary><code>box</code> — Dessine un rectangle coloré selon le type (agent, script, donnée).</summary>

```python
def box(x, y, w, h, kind, c, rx=8)
```

<a href="analyses/build_visuels.py#L47-L49">Voir le code, lignes 47 à 49</a>

</details>

<details><summary><code>txt</code> — Écrit un texte dans le SVG.</summary>

```python
def txt(x, y, s, size=13, weight=400, cls='', anchor='start', fill=None)
```

<a href="analyses/build_visuels.py#L52-L56">Voir le code, lignes 52 à 56</a>

</details>

<details><summary><code>arrow</code> — Dessine une flèche, pleine ou pointillée.</summary>

```python
def arrow(x1, y1, x2, y2, c, dash=False)
```

<a href="analyses/build_visuels.py#L59-L62">Voir le code, lignes 59 à 62</a>

</details>

<details><summary><code>pipeline</code> — Dessine le schéma du pipeline (six étapes) de la page d&#x27;accueil.</summary>

```python
def pipeline(lg, th, S)
```

<a href="analyses/build_visuels.py#L66-L112">Voir le code, lignes 66 à 112</a>

</details>

<details><summary><code>kpis</code> — Dessine les chiffres clés de la page d&#x27;accueil.</summary>

```python
def kpis(lg, th, S, K)
```

<a href="analyses/build_visuels.py#L116-L143">Voir le code, lignes 116 à 143</a>

</details>

<details><summary><code>modele</code> — Dessine le modèle de données : voie de base, branches, valeurs avec citation.</summary>

```python
def modele(lg, th)
```

<a href="analyses/build_visuels.py#L147-L190">Voir le code, lignes 147 à 190</a>

</details>

<details><summary><code>ent</code> — Dessine une boîte du modèle de données avec son titre et ses lignes.</summary>

```python
def ent(x, y, w, h, kind, title, lines, quote=True)
```

<a href="analyses/build_visuels.py#L154-L161">Voir le code, lignes 154 à 161</a>

</details>

<details><summary><code>_example</code> — Lit l&#x27;extraction d&#x27;exemple (Sb₂S₃) : voie de base, branches et résultats.</summary>

```python
def _example()
```

<a href="analyses/build_visuels.py#L194-L202">Voir le code, lignes 194 à 202</a>

</details>

<details><summary><code>_pv</code> — Écrit la valeur d&#x27;un paramètre avec son unité.</summary>

```python
def _pv(p)
```

<a href="analyses/build_visuels.py#L205-L207">Voir le code, lignes 205 à 207</a>

</details>

<details><summary><code>exemple</code> — Dessine l&#x27;exemple Sb₂S₃ : une voie de base et ses deux branches en température.</summary>

```python
def exemple(lg, th)
```

<a href="analyses/build_visuels.py#L210-L271">Voir le code, lignes 210 à 271</a>

</details>

<details><summary><code>pipeline_detail</code> — Dessine le pipeline détaillé : consignes et règles strictes de chaque agent.</summary>

```python
def pipeline_detail(lg, th)
```

<a href="analyses/build_visuels.py#L276-L335">Voir le code, lignes 276 à 335</a>

</details>

<details><summary><code>build</code> — S : summary.json ; K : dict(quotes, relues, fausses, blind). Renvoie la liste des fichiers écrits.</summary>

```python
def build(S, K)
```

<a href="analyses/build_visuels.py#L338-L345">Voir le code, lignes 338 à 345</a>

</details>

</details>

<details><summary><b><a href="analyses/check_blind.py"><code>check_blind.py</code></a></b> — Contrôle d&#x27;une ré-extraction à l&#x27;aveugle (mêmes contrôles que load.py check). <i>(16 lignes, 0 fonctions)</i></summary>

```text
Contrôle d'une ré-extraction à l'aveugle : python3 -I analyses/check_blind.py <PMCID>  (lit audits/verification/aveugle/<PMCID>.json, mêmes contrôles que load.py check, sans chargement).
```

**Fonctions**

</details>

<details><summary><b><a href="analyses/chiffres_accueil.py"><code>chiffres_accueil.py</code></a></b> — Chiffres clés de la page d&#x27;accueil. <i>(88 lignes, 2 fonctions)</i></summary>

```text
Chiffres clés de la page d'accueil (demande de l'utilisateur du 28/10/2026).

Usage : python3 -I analyses/chiffres_accueil.py → docs/audit_contenu/data/chiffres_accueil.json
Base ouverte en lecture seule. Définitions :
- publications : papiers extraits (status 'extracted') ;
- voies : toutes les voies de ces publications (base + branches, tous types) ;
- matériaux différents : couples (composition, phase) distincts sur les voies non « dispositif » ;
  composition = formule sans espaces, sinon nom en minuscules ; phase en minuscules (vide si non dite) ;
- méthodes : classes de méthode (mots-clés de audit_contenu.METHOD_RULES) hors « non classée » ;
- paramètres communs : similarité de Jaccard moyenne des ensembles de paramètres canoniques entre deux
  voies de base de la même méthode, moyenne pondérée par le nombre de voies (méthodes à ≥ 5 voies) ;
- propriétés communes : idem avec les propriétés canoniques entre deux voies de base de la même famille ;
- coût : historique complet de audits/jetons.csv (chaque agent, sans moyenne), au tarif API catalogue.
  Le CSV ne sépare pas entrée / sortie / cache : on donne une fourchette (tout en lecture de cache →
  tout en entrée non cachée). Non comptés : l'orchestrateur et ce qui n'a pas été consigné (voir « manques »).
```

**Fonctions**

<details><summary><code>jaccard</code> — Similarité moyenne (indice de Jaccard) entre les voies d&#x27;un même groupe : part des paramètres en commun.</summary>

```python
def jaccard(groups, min_n=5)
```

<a href="analyses/chiffres_accueil.py#L27-L37">Voir le code, lignes 27 à 37</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : calcule les chiffres clés (publications, voies, matériaux, coût).</summary>

```python
def main()
```

<a href="analyses/chiffres_accueil.py#L40-L84">Voir le code, lignes 40 à 84</a>

</details>

</details>

<details><summary><b><a href="analyses/compare_blind.py"><code>compare_blind.py</code></a></b> — Concordance base contre ré-extraction à l&#x27;aveugle (rappel, précision, conflits). <i>(152 lignes, 9 fonctions)</i></summary>

```text
Concordance entre l'extraction en base (extractions/<PMCID>.json) et une ré-extraction à l'aveugle (audits/verification/aveugle/<PMCID>.json).
Usage : python3 -I analyses/compare_blind.py [PMCID ...]  (sans argument : tous les fichiers de audits/verification/aveugle/) → docs/audit_contenu/data/verif_reextraction.json
Mesures : voies appariées, rappel et précision des valeurs numériques de paramètres, de résultats et de quantités de réactifs (même nom canonique, même unité normalisée, valeur à ±2 %), conflits (même nom et même voie, valeur différente).
```

**Fonctions**

<details><summary><code>toks</code> — Découpe des textes en mots (pour comparer des noms de voies).</summary>

```python
def toks(*s)
```

<a href="analyses/compare_blind.py#L16-L18">Voir le code, lignes 16 à 18</a>

</details>

<details><summary><code>jac</code> — Part de mots en commun entre deux ensembles (indice de Jaccard).</summary>

```python
def jac(a, b)
```

<a href="analyses/compare_blind.py#L21-L23">Voir le code, lignes 21 à 23</a>

</details>

<details><summary><code>close</code> — Dit si deux nombres sont égaux à 2 % près.</summary>

```python
def close(a, b)
```

<a href="analyses/compare_blind.py#L26-L28">Voir le code, lignes 26 à 28</a>

</details>

<details><summary><code>route_items</code> — (paramètres, résultats, réactifs) numériques d&#x27;une voie : listes de (clé, valeur, unité, nom brut).</summary>

```python
def route_items(r)
```

<a href="analyses/compare_blind.py#L31-L44">Voir le code, lignes 31 à 44</a>

</details>

<details><summary><code>match_values</code> — Pour chaque élément de A, existe-t-il dans B un élément de même clé (ou réactif proche), même unité (ou unité absente d&#x27;un côté) et valeur à ±2 % ? Renvoie (trouvés, conflits).</summary>

```python
def match_values(A, B, reagent=False, ctx=None)
```

<a href="analyses/compare_blind.py#L50-L72">Voir le code, lignes 50 à 72</a>

</details>

<details><summary><code>compare</code> — O = extraction de référence, B = extraction comparée (par défaut : base et ré-extraction à l&#x27;aveugle).</summary>

```python
def compare(pmcid, O=None, B=None)
```

<a href="analyses/compare_blind.py#L75-L126">Voir le code, lignes 75 à 126</a>

</details>

<details><summary><code>key</code> — Mots qui identifient une voie (libellé, nom et formule du matériau).</summary>

```python
def key(r)
```

<a href="analyses/compare_blind.py#L79-L81">Voir le code, lignes 79 à 81</a>

</details>

<details><summary><code>rkey</code> — Mots qui identifient les réactifs d&#x27;une voie.</summary>

```python
def rkey(r)
```

<a href="analyses/compare_blind.py#L83-L88">Voir le code, lignes 83 à 88</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : compare chaque ré-extraction à l&#x27;aveugle avec l&#x27;extraction en base.</summary>

```python
def main()
```

<a href="analyses/compare_blind.py#L129-L148">Voir le code, lignes 129 à 148</a>

</details>

</details>

<details><summary><b><a href="analyses/couverture_valeurs.py"><code>couverture_valeurs.py</code></a></b> — Nombres du texte absents de l&#x27;extraction (valeurs possiblement manquées). <i>(161 lignes, 8 fonctions)</i></summary>

```text
Couverture des valeurs chiffrées : mesure indépendante de la sonde, sans agent.

Pour chaque publication close, relève dans corpus/text/<PMCID>.txt
  - les nombres des tableaux (blocs `[TABLE]`, cellules numériques) ;
  - les nombres suivis d'une unité dans le corps (hors Introduction, Conclusions, références) ;
et cherche chacun parmi les nombres de extractions/<PMCID>.json (tous les champs sauf les citations).
Un nombre absent de l'extraction = valeur possiblement manquée (ou hors périmètre : littérature, DFT,
échantillon commercial) ; le taux sert à classer les publications, pas à compter des erreurs.

    python3 -I analyses/couverture_valeurs.py                 # toutes → JSON + rapport
    python3 -I analyses/couverture_valeurs.py PMC1234567      # détail : nombres non couverts avec contexte
    python3 -I analyses/couverture_valeurs.py PMC1234567 --base <commit>   # extraction d'un commit donné

Sorties : docs/audit_contenu/data/couverture_valeurs.json, audits/couverture_valeurs.md
```

**Lancer**

```bash
python3 -I analyses/couverture_valeurs.py                 # toutes → JSON + rapport
python3 -I analyses/couverture_valeurs.py PMC1234567      # détail : nombres non couverts avec contexte
python3 -I analyses/couverture_valeurs.py PMC1234567 --base <commit>   # extraction d'un commit donné
```

**Fonctions**

<details><summary><code>norm</code> — Met un nombre en forme comparable (virgule, signe moins typographique).</summary>

```python
def norm(x)
```

<a href="analyses/couverture_valeurs.py#L39-L45">Voir le code, lignes 39 à 45</a>

</details>

<details><summary><code>json_numbers</code> — Nombres portés par l&#x27;extraction (valeurs, textes de valeur, conditions), citations exclues.</summary>

```python
def json_numbers(d)
```

<a href="analyses/couverture_valeurs.py#L48-L69">Voir le code, lignes 48 à 69</a>

</details>

<details><summary><code>walk</code> — Parcourt l&#x27;extraction et collecte ses nombres, sauf ceux des citations et annotations.</summary>

```python
def walk(o, key='')
```

<a href="analyses/couverture_valeurs.py#L52-L66">Voir le code, lignes 52 à 66</a>

</details>

<details><summary><code>text_numbers</code> — (tableaux, corps_resultats, corps_experimental) : listes de (nombre normalisé, position).</summary>

```python
def text_numbers(txt)
```

<a href="analyses/couverture_valeurs.py#L72-L103">Voir le code, lignes 72 à 103</a>

</details>

<details><summary><code>cover</code> — Pour un article : quels nombres du texte se retrouvent dans l&#x27;extraction.</summary>

```python
def cover(pmcid, d=None)
```

<a href="analyses/couverture_valeurs.py#L106-L120">Voir le code, lignes 106 à 120</a>

</details>

<details><summary><code>part</code> — Compte les nombres trouvés et manquants d&#x27;une catégorie.</summary>

```python
def part(L)
```

<a href="analyses/couverture_valeurs.py#L113-L116">Voir le code, lignes 113 à 116</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : mesure la couverture d&#x27;un article ou de toute la base.</summary>

```python
def main()
```

<a href="analyses/couverture_valeurs.py#L123-L157">Voir le code, lignes 123 à 157</a>

</details>

<details><summary><code>agg</code> — Additionne trouvés et manquants sur toutes les publications.</summary>

```python
def agg(k)
```

<a href="analyses/couverture_valeurs.py#L146-L150">Voir le code, lignes 146 à 150</a>

</details>

</details>

<details><summary><b><a href="analyses/delta_complement.py"><code>delta_complement.py</code></a></b> — Vérifie qu&#x27;une passe de complément n&#x27;a fait qu&#x27;ajouter. <i>(93 lignes, 3 fonctions)</i></summary>

```text
Différence entre l'extraction en dépôt (git HEAD) et l'extraction de travail, pour la passe de complément.

    python3 -I analyses/delta_complement.py PMC1234567           # Markdown : ajouts, par catégorie, avec citation
    python3 -I analyses/delta_complement.py PMC1234567 --json    # comptes seulement

Vérifie aussi qu'aucun élément existant n'a été modifié ni retiré (règle de la passe : ajouter seulement) ;
toute modification est listée sous « MODIFIÉ / RETIRÉ » et compte comme une anomalie.
```

**Lancer**

```bash
python3 -I analyses/delta_complement.py PMC1234567           # Markdown : ajouts, par catégorie, avec citation
python3 -I analyses/delta_complement.py PMC1234567 --json    # comptes seulement
```

**Fonctions**

<details><summary><code>key_param</code> — Identifiant d&#x27;un paramètre (nom, valeur, unité) pour comparer deux versions.</summary>

```python
def key_param(p)
```

<a href="analyses/delta_complement.py#L19-L21">Voir le code, lignes 19 à 21</a>

</details>

<details><summary><code>items</code> — Dictionnaire catégorie → {clé: description} de tous les éléments d&#x27;une extraction.</summary>

```python
def items(d)
```

<a href="analyses/delta_complement.py#L24-L52">Voir le code, lignes 24 à 52</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : liste les ajouts d&#x27;une passe de complément et signale toute suppression.</summary>

```python
def main()
```

<a href="analyses/delta_complement.py#L55-L89">Voir le code, lignes 55 à 89</a>

</details>

</details>

<details><summary><b><a href="analyses/sonde_manques.py"><code>sonde_manques.py</code></a></b> — Termes de procédé présents dans le texte sans rien d&#x27;extrait. <i>(211 lignes, 7 fonctions)</i></summary>

```text
Sonde des manques d'extraction (point 1 du plan du 28/10/2026).

Pour chaque publication close, cherche dans les sections expérimentales de corpus/text/<PMCID>.txt des
termes qui annoncent un paramètre de procédé ou une condition de mesure, et vérifie si l'extraction porte
quelque chose sous ce nom (paramètre, action d'étape, équipement, case `not_stated`, technique avec
`conditions`, propriété). Un terme présent sans rien d'extrait = un manque possible, à relire.

    python3 -I analyses/sonde_manques.py            # toutes les publications closes → JSON + rapport
    python3 -I analyses/sonde_manques.py PMC1234567 # liste à relire pour une publication (Markdown)

Sorties : docs/audit_contenu/data/sonde_manques.json (résumé + détail par publication, positions dans le
texte) et audits/sonde_manques.md (tableau de synthèse, publications les plus touchées).
```

**Lancer**

```bash
python3 -I analyses/sonde_manques.py            # toutes les publications closes → JSON + rapport
python3 -I analyses/sonde_manques.py PMC1234567 # liste à relire pour une publication (Markdown)
```

**Fonctions**

<details><summary><code>sections</code> — [(début, fin)] des sections expérimentales ; tout le texte si aucun titre ne correspond.</summary>

```python
def sections(txt)
```

<a href="analyses/sonde_manques.py#L70-L74">Voir le code, lignes 70 à 74</a>

</details>

<details><summary><code>names_by_paper</code> — Tout ce qui a été extrait pour chaque publication (noms de paramètres, actions, techniques…).</summary>

```python
def names_by_paper(c)
```

<a href="analyses/sonde_manques.py#L77-L95">Voir le code, lignes 77 à 95</a>

</details>

<details><summary><code>snippet</code> — Extrait le passage du texte autour d&#x27;une position.</summary>

```python
def snippet(txt, a, b, w=90)
```

<a href="analyses/sonde_manques.py#L98-L100">Voir le code, lignes 98 à 100</a>

</details>

<details><summary><code>probe_paper</code> — Cherche dans un article les termes de procédé présents dans le texte mais absents de l&#x27;extraction.</summary>

```python
def probe_paper(pmcid, txt, N, T, Tc, O)
```

<a href="analyses/sonde_manques.py#L103-L128">Voir le code, lignes 103 à 128</a>

</details>

<details><summary><code>run_all</code> — Lance la sonde sur toutes les publications et compte les manques par terme.</summary>

```python
def run_all(c)
```

<a href="analyses/sonde_manques.py#L131-L162">Voir le code, lignes 131 à 162</a>

</details>

<details><summary><code>md_paper</code> — Écrit la liste des manques d&#x27;un article en Markdown.</summary>

```python
def md_paper(pmcid, d)
```

<a href="analyses/sonde_manques.py#L165-L171">Voir le code, lignes 165 à 171</a>

</details>

<details><summary><code>main</code> — Point d&#x27;entrée : sonde un article ou toute la base.</summary>

```python
def main()
```

<a href="analyses/sonde_manques.py#L174-L207">Voir le code, lignes 174 à 207</a>

</details>

</details>

## 5. Les dossiers

| Dossier | Contenu |
|---|---|
| `methodologie/` | Consignes des agents : RUNBOOK (extraction), CRITIQUE (fidélité), PLAUSIBILITE (science), PROMPT_CORRECTION, ORCHESTRATION. |
| `corpus/` | text/ (500 articles en texte plat, référence de toutes les citations), refs/ (références), LICENCES.csv. |
| `extractions/` | 500 JSON, un par article : voies, branches, étapes, paramètres, résultats, avec citations. |
| `critiques/` | 1 000 JSON : <PMCID>.json (fidélité) et <PMCID>_science.json (science). |
| `journaux/` | Journal de décisions de chaque agent, par article et par passe. |
| `fiches/` | 500 fiches Markdown générées par fiche.py. |
| `audits/` | Rapports de palier, coût en jetons (jetons.csv), registre des tests. |
| `references/` | Bibliothèque du critique scientifique (constantes, travaux fondateurs). |
| `docs/` | Page publique, guides, graphiques SVG, données du tableau de bord, vocabulaire. |

## 6. Lancer

```bash
python3 -I load.py check PMC6199062   # valide une extraction contre son texte (rien n'est écrit)
python3 -I reload_all.py              # reconstruit synthese.db depuis extractions/
python3 -I review.py PMC6199062       # vue compacte avec citations
python3 -I compare.py "ZnO"           # voies d'un même matériau
python3 -I analyses/build_site.py     # régénère graphiques et pages
python3 -I analyses/build_architecture.py   # régénère ce fichier
```
