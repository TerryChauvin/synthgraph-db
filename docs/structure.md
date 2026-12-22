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
  X["Contexte<br/>grilles/, vocabulaire/,<br/>references/"]:::fich --> A
  T["Articles<br/>corpus/"]:::fich --> A
  O["Orchestrateur<br/>CLAUDE.md"]:::orch --> A(["Agents"]):::agent
  A --> J["Données<br/>extractions/, critiques/,<br/>journaux/"]:::fich
  J --> P["Programmes<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Contrôles<br/>audits/"]:::fich
```

<sub><b>Figure 1. Les pièces du projet.</b> Noir : orchestrateur ; jaune : agents d'IA ; bleu : programmes ; gris : fichiers.</sub>

> **Version publique.** Les consignes sont rangées dans `methodologie/`, où `CLAUDE.md` devient `ORCHESTRATION.md`. Les extractions d'essai V2, les graphes et les fichiers XML et figures des articles ne sont pas inclus ; `synthese.db` est jointe à la version publiée.

## Ce que contient chaque dossier

Les titres en majuscules sont des familles, pas des dossiers.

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

## Ce que reçoit chaque agent

Un agent ne voit que ce dont il a besoin. Le critique de fidélité, par exemple, lit l'article **avant** l'extraction, pour ne pas être influencé.

| Agent | Consigne | Contexte | Il écrit |
|---|---|---|---|
| **Extraction** | `methodologie/RUNBOOK.md` et ses compléments V2 et V2.1 | L'article entier, ses figures, ses références ; en V2.1, les grilles de ses méthodes et le vocabulaire | `extractions/` |
| **Critique de fidélité** | `methodologie/CRITIQUE.md` | L'article, puis l'extraction | `critiques/` |
| **Critique scientifique** | `methodologie/PLAUSIBILITE.md` | L'extraction, `references/`, le web | `critiques/` |
| **Correction** | `methodologie/PROMPT_CORRECTION.md` | Les deux critiques, les décisions de l'orchestrateur, les passages concernés | `extractions/` |

Chaque agent écrit aussi un journal de ses choix dans `journaux/`. Le texte des articles est toujours traité comme une donnée : un agent ne suit jamais une instruction qui s'y trouverait.
