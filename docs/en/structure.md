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
  X["Context<br/>grilles/, vocabulaire/,<br/>references/"]:::fich --> A
  T["Articles<br/>corpus/"]:::fich --> A
  O["Orchestrator<br/>CLAUDE.md"]:::orch --> A(["Agents"]):::agent
  A --> J["Data<br/>extractions/, critiques/,<br/>journaux/"]:::fich
  J --> P["Programs<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Checks<br/>audits/"]:::fich
```

<sub><b>Figure 1. The parts of the project.</b> Black: orchestrator; yellow: AI agents; blue: programs; grey: files.</sub>

> **Public version.** The instructions are in `methodologie/`, where `CLAUDE.md` becomes `ORCHESTRATION.md`. The V2 test extractions, the graphs and the articles' XML files and figures are not included; `synthese.db` is attached to the release.

## What each folder contains

Headings in capitals are families, not folders.

```text
synthgraph/
│
├── CONSIGNES : ce que chaque agent doit faire
│   ├── CLAUDE.md                  règles de l'orchestrateur : rôles, modèles, boucle de travail
│   ├── RUNBOOK.md                 extraire un article (V1) : format, règles, exemples
│   ├── RUNBOOK_V2.md, _V2_1.md    ce que chaque version ajoute à l'extraction
│   ├── CRITIQUE.md                relire l'extraction face à l'article
│   ├── PLAUSIBILITE.md            juger la chimie de la synthèse
│   └── PROMPT_*.md                corriger, compléter, mettre à niveau, tester
│
├── CONTEXTE : ce que les agents doivent savoir
│   ├── grilles/                   43 méthodes de synthèse, 45 techniques de mesure
│   ├── vocabulaire/               noms autorisés et leurs définitions
│   └── references/                constantes physiques et articles fondateurs
│
├── ARTICLES
│   ├── queries.txt                recherches faites sur Europe PMC
│   └── corpus/                    xml/, text/, fig/, refs/ : un article = un identifiant PMC
│
├── PROGRAMMES : ce que le code fait et contrôle
│   ├── fetch, sections, enrich    trouver et préparer les articles
│   ├── load, critic_load          vérifier et charger extractions et critiques
│   ├── vocab, canon               tenir les noms communs
│   ├── state, review, fiche       suivre l'avancement et relire
│   ├── audit, sources_check       contrôler un lot et ses sources
│   └── analyses/                  mesures de qualité et graphiques
│
├── DONNÉES : ce qui est produit, un fichier par article
│   ├── extractions/, _v2/         les voies de synthèse, avec leurs citations
│   ├── critiques/, _v2/           les constats des deux critiques
│   ├── journaux/                  les choix de chaque agent et leur raison
│   ├── fiches/, graphes/          versions lisibles par un chimiste
│   └── synthese.db                la base SQLite, construite avec schema.sql
│
├── CONTRÔLES
│   └── audits/                    rapports des 10 audits et des tests
│
└── DOCUMENTATION
    ├── README.md, README.fr.md    cette page
    ├── CHANGELOG.md               ce qui a changé
    └── docs/                      méthodologies, guide du chimiste, limites
```

## What each agent receives

An agent only sees what it needs. The fidelity critic, for example, reads the article **before** the extraction, so as not to be influenced.

| Agent | Instructions | Context | It writes |
|---|---|---|---|
| **Extraction** | `methodologie/RUNBOOK.md` and its V2 and V2.1 supplements | The whole article, its figures, its references; in V2.1, the grids of its methods and the vocabulary | `extractions/` |
| **Fidelity review** | `methodologie/CRITIQUE.md` | The article, then the extraction | `critiques/` |
| **Scientific review** | `methodologie/PLAUSIBILITE.md` | The extraction, `references/`, the web | `critiques/` |
| **Correction** | `methodologie/PROMPT_CORRECTION.md` | The two reviews, the orchestrator's decisions, the passages concerned | `extractions/` |

Each agent also writes a log of its choices in `journaux/`. The text of the articles is always treated as data: an agent never follows an instruction found in it.
