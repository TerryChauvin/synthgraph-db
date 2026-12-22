<!-- langues --><p align="center"><b>English</b> · <a href="../structure.md">Français</a> · <a href="../es/structure.md">Español</a></p>

# Structure of the project

[← Home](../../README.md)

Starting from the **articles**, the project separates five things: the **instructions** (what the agent must do), the **context** (what it must know), the **programs** (what the code checks), the **data** (what is produced) and the **checks** (what is verified).

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  C["Instructions<br/>RUNBOOK, CRITIQUE,<br/>PLAUSIBILITE, PROMPT_*"]:::fich --> A
  X["Context<br/>grilles/, vocabulaire/,<br/>consignes/references/"]:::fich --> A
  T["Articles<br/>corpus/"]:::fich --> A
  O["Orchestrator<br/>CLAUDE.md"]:::orch --> A(["Agents"]):::agent
  A --> J["Data<br/>donnees/: extractions,<br/>reviews, logs"]:::fich
  J --> P["Programs<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Checks<br/>audits/"]:::fich
```

<sub><b>Figure 1. The parts of the project.</b> Black: orchestrator; yellow: AI agents; blue: programs; grey: files.</sub>

> **Public version.** The instructions are in `consignes/`, where `CLAUDE.md` becomes `ORCHESTRATION.md`. The V2 test extractions, the graphs and the articles' XML files and figures are not included; `synthese.db` is attached to the release.

## What each folder contains

Each family of files has its own folder; the root only holds the home page, the orchestrator's rules, the licenses and the citation. The private working repository also contains `archives/`, `donnees/graphes/` and the V2 test extractions.

```text
synthgraph/
│
├── consignes/                     ce que chaque agent doit faire
│   ├── RUNBOOK.md                 extraire un article (V1) : format, règles, exemples
│   ├── RUNBOOK_V2.md, _V2_1.md    ce que chaque version ajoute à l'extraction
│   ├── CRITIQUE.md                relire l'extraction face à l'article
│   ├── PLAUSIBILITE.md            juger la chimie de la synthèse
│   ├── PROMPT_*.md                corriger, compléter, mettre à niveau, tester
│   └── references/                constantes physiques et articles fondateurs
│
├── grilles/                       43 méthodes de synthèse, 45 techniques de mesure
├── vocabulaire/                   noms autorisés et leurs définitions
│
├── corpus/                        les articles : text/, refs/ ; un article = un identifiant PMC
│   └── queries.txt                recherches faites sur Europe PMC
│
├── programmes/                    ce que le code fait et contrôle
│   ├── fetch, sections, enrich    trouver et préparer les articles
│   ├── load, critic_load          vérifier et charger extractions et critiques
│   ├── vocab, canon               tenir les noms communs
│   ├── state, review, fiche       suivre l'avancement et relire
│   ├── audit, sources_check       contrôler un lot et ses sources
│   ├── schema.sql                 le schéma de la base
│   └── analyses/                  mesures de qualité et graphiques
│
├── donnees/                       ce qui est produit, un fichier par article
│   ├── extractions/               les voies de synthèse, avec leurs citations
│   ├── critiques/                 les constats des deux critiques
│   ├── journaux/                  les choix de chaque agent et leur raison
│   ├── fiches/                    versions lisibles par un chimiste
│   └── synthese.db                la base SQLite, construite avec schema.sql
│
├── audits/                        rapports des 10 audits et des tests
├── docs/                          méthodologies, guide du chimiste, limites
│
├── CLAUDE.md                      règles de l'orchestrateur : rôles, modèles, boucle de travail
├── README.md, README.fr.md        cette page
└── CHANGELOG.md                   ce qui a changé
```

The programs are run from the root: `python3 -I programmes/load.py check PMC6199062`.

### Where the files went

The repository was reorganized on 2026-12-22. Older reports and logs still cite the old paths.

| Before | Now |
|---|---|
| `load.py`, `audit.py` and the other programs at the root | `programmes/` |
| `analyses/`, `schema.sql` | `programmes/analyses/`, `programmes/schema.sql` |
| `RUNBOOK.md`, `CRITIQUE.md`, `PLAUSIBILITE.md`, `PROMPT_*.md` | `consignes/` |
| `references/` | `consignes/references/` |
| `extractions/`, `critiques/`, `journaux/`, `fiches/`, `synthese.db` | `donnees/` |
| `queries.txt` | `corpus/queries.txt` |

## What each agent receives

An agent only sees what it needs. The fidelity critic, for example, reads the article **before** the extraction, so as not to be influenced.

| Agent | Instructions | Context | It writes |
|---|---|---|---|
| **Extraction** | `consignes/RUNBOOK.md` and its V2 and V2.1 supplements | The whole article, its figures, its references; in V2.1, the grids of its methods and the vocabulary | `donnees/extractions/` |
| **Fidelity review** | `consignes/CRITIQUE.md` | The article, then the extraction | `donnees/critiques/` |
| **Scientific review** | `consignes/PLAUSIBILITE.md` | The extraction, `consignes/references/`, the web | `donnees/critiques/` |
| **Correction** | `consignes/PROMPT_CORRECTION.md` | The two reviews, the orchestrator's decisions, the passages concerned | `donnees/extractions/` |

Each agent also writes a log of its choices in `donnees/journaux/`. The text of the articles is always treated as data: an agent never follows an instruction found in it.
