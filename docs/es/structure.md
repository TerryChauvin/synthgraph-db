<!-- langues --><p align="center"><a href="../en/structure.md">English</a> · <a href="../structure.md">Français</a> · <b>Español</b></p>

# Estructura del proyecto

[← Inicio](../../README.es.md)

A partir de los **artículos**, el proyecto separa cinco cosas: las **instrucciones** (lo que el agente debe hacer), el **contexto** (lo que debe saber), los **programas** (lo que controla el código), los **datos** (lo que se produce) y los **controles** (lo que se verifica).

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  C["Instrucciones<br/>RUNBOOK, CRITIQUE,<br/>PLAUSIBILITE, PROMPT_*"]:::fich --> A
  X["Contexto<br/>grilles/, vocabulaire/,<br/>consignes/references/"]:::fich --> A
  T["Artículos<br/>corpus/"]:::fich --> A
  O["Orquestador<br/>CLAUDE.md"]:::orch --> A(["Agentes"]):::agent
  A --> J["Datos<br/>donnees/: extracciones,<br/>críticas, diarios"]:::fich
  J --> P["Programas<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Controles<br/>audits/"]:::fich
```

<sub><b>Figura 1. Las piezas del proyecto.</b> Negro: orquestador; amarillo: agentes de IA; azul: programas; gris: archivos.</sub>

> **Versión pública.** Las instrucciones están en `consignes/`, donde `CLAUDE.md` pasa a ser `ORCHESTRATION.md`. No se incluyen las extracciones de prueba V2, los grafos ni los archivos XML y las figuras de los artículos; `synthese.db` está adjunta a la versión publicada.

## Lo que contiene cada carpeta

Cada familia de archivos tiene su carpeta; en la raíz solo quedan la página de inicio, las reglas del orquestador, las licencias y la cita. El repositorio de trabajo privado contiene además `archives/`, `donnees/graphes/` y las extracciones de prueba de la V2.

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

Los programas se ejecutan desde la raíz: `python3 -I programmes/load.py check PMC6199062`.

### Dónde están ahora los archivos

El repositorio se reorganizó el 22/12/2026. Los informes y diarios más antiguos siguen citando las rutas antiguas.

| Antes | Ahora |
|---|---|
| `load.py`, `audit.py` y los demás programas de la raíz | `programmes/` |
| `analyses/`, `schema.sql` | `programmes/analyses/`, `programmes/schema.sql` |
| `RUNBOOK.md`, `CRITIQUE.md`, `PLAUSIBILITE.md`, `PROMPT_*.md` | `consignes/` |
| `references/` | `consignes/references/` |
| `extractions/`, `critiques/`, `journaux/`, `fiches/`, `synthese.db` | `donnees/` |
| `queries.txt` | `corpus/queries.txt` |

## Lo que recibe cada agente

Un agente solo ve lo que necesita. El crítico de fidelidad, por ejemplo, lee el artículo **antes** que la extracción, para no dejarse influir.

| Agente | Consigna | Contexto | Escribe |
|---|---|---|---|
| **Extracción** | `consignes/RUNBOOK.md` y sus complementos V2 y V2.1 | El artículo entero, sus figuras, sus referencias; en V2.1, las plantillas de sus métodos y el vocabulario | `donnees/extractions/` |
| **Crítica de fidelidad** | `consignes/CRITIQUE.md` | El artículo y luego la extracción | `donnees/critiques/` |
| **Crítica científica** | `consignes/PLAUSIBILITE.md` | La extracción, `consignes/references/`, la web | `donnees/critiques/` |
| **Corrección** | `consignes/PROMPT_CORRECTION.md` | Las dos críticas, las decisiones del orquestador, los pasajes afectados | `donnees/extractions/` |

Cada agente escribe además un diario de sus decisiones en `donnees/journaux/`. El texto de los artículos se trata siempre como un dato: un agente nunca sigue una instrucción que se encuentre en él.
