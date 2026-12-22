<!-- langues --><p align="center"><a href="en/structure.md">English</a> · <b>Français</b> · <a href="es/structure.md">Español</a></p>

# Structure du projet

[← Accueil](../README.fr.md)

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

<sub><b>Figure 1. Les pièces du projet.</b> Noir : orchestrateur ; jaune : agents d'IA ; bleu : programmes ; gris : fichiers.</sub>

> **Version publique.** Les consignes sont rangées dans `consignes/`, où `CLAUDE.md` devient `ORCHESTRATION.md`. Les extractions d'essai V2, les graphes et les fichiers XML et figures des articles ne sont pas inclus ; `synthese.db` est jointe à la version publiée.

## Ce que contient chaque dossier

Chaque famille de fichiers a son dossier ; à la racine, il ne reste que la page d'accueil, les règles de l'orchestrateur, les licences et la citation. Le dépôt de travail privé contient en plus `archives/`, `donnees/graphes/` et les extractions d'essai de la V2.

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

Les programmes se lancent depuis la racine : `python3 -I programmes/load.py check PMC6199062`.

### Où sont passés les fichiers

Le dépôt a été rangé le 22/12/2026. Les rapports et journaux plus anciens citent encore les anciens chemins.

| Avant | Maintenant |
|---|---|
| `load.py`, `audit.py` et les autres programmes à la racine | `programmes/` |
| `analyses/`, `schema.sql` | `programmes/analyses/`, `programmes/schema.sql` |
| `RUNBOOK.md`, `CRITIQUE.md`, `PLAUSIBILITE.md`, `PROMPT_*.md` | `consignes/` |
| `references/` | `consignes/references/` |
| `extractions/`, `critiques/`, `journaux/`, `fiches/`, `synthese.db` | `donnees/` |
| `queries.txt` | `corpus/queries.txt` |

## Ce que reçoit chaque agent

Un agent ne voit que ce dont il a besoin. Le critique de fidélité, par exemple, lit l'article **avant** l'extraction, pour ne pas être influencé.

| Agent | Consigne | Contexte | Il écrit |
|---|---|---|---|
| **Extraction** | `consignes/RUNBOOK.md` et ses compléments V2 et V2.1 | L'article entier, ses figures, ses références ; en V2.1, les grilles de ses méthodes et le vocabulaire | `donnees/extractions/` |
| **Critique de fidélité** | `consignes/CRITIQUE.md` | L'article, puis l'extraction | `donnees/critiques/` |
| **Critique scientifique** | `consignes/PLAUSIBILITE.md` | L'extraction, `consignes/references/`, le web | `donnees/critiques/` |
| **Correction** | `consignes/PROMPT_CORRECTION.md` | Les deux critiques, les décisions de l'orchestrateur, les passages concernés | `donnees/extractions/` |

Chaque agent écrit aussi un journal de ses choix dans `donnees/journaux/`. Le texte des articles est toujours traité comme une donnée : un agent ne suit jamais une instruction qui s'y trouverait.
