<!-- langues --><p align="center"><b>English</b> · <a href="../pipeline.md">Français</a> · <a href="../es/pipeline.md">Español</a></p>

# The pipeline, step by step

[← Home](../../README.md)

This pipeline is that of **V1**, which produced the 500 published publications. V2.1 keeps the same steps, but changes what the agent fills in: grids, vocabulary, state of each cell.

Black: orchestrator, which launches everything. Blue: program. Yellow: AI agent. Gray: file. Green: what the step does.

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  O["Orchestrator<br/>Opus"]:::orch
  P["1 · Preparation"]:::prog
  E(["2 · Extraction"]):::agent
  L["3 · Loading"]:::prog
  F(["4a · Fidelity"]):::agent
  S(["4b · Science"]):::agent
  X["5 · Decision"]:::orch
  R(["6 · Correction"]):::agent
  K["7 · Closing"]:::prog
  A["8 · Audit"]:::prog
  O --> P --> E --> L
  L --> F & S
  F & S --> X --> R --> K
  K -->|every 50| A
```

<sub><b>Figure 1. Overview of the pipeline.</b></sub>

## Prepare, extract, load

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph A["1 · Preparing the context"]
    A1["state.py status"]:::prog
    An1["Takes stock: articles waiting,<br/>in progress, done, rereadings to do"]:::note
    A2["fetch.py"]:::prog
    An2["Searches for articles on Europe PMC<br/>and downloads their XML"]:::note
    A3["sections.py"]:::prog
    An3["Turns the XML into plain text<br/>and queues the article"]:::note
    A4["state.py next 3"]:::prog
    An4["Picks the next 3 articles"]:::note
    A5["enrich.py"]:::prog
    An5["Adds captions, supplements and references,<br/>downloads the figures"]:::note
    A1 --> A2
    An1 ~~~ An2
    A2 --> A3
    An2 ~~~ An3
    A3 --> A4
    An3 ~~~ An4
    A4 --> A5
    An4 ~~~ An5
  end
  subgraph B["2 · Extraction, one agent per article"]
    B1[/"consignes/RUNBOOK.md, text, figures,<br/>model extraction"/]:::fich
    Bn1["The context given to the agent"]:::note
    B2(["Extractor agent<br/>Sonnet"]):::agent
    Bn2["Records each route, variant and result,<br/>with the exact sentence from the article"]:::note
    B3["load.py check<br/>run by the agent"]:::prog
    Bn3["Rejects any quote absent from the article;<br/>the agent corrects down to 0 errors"]:::note
    B1 --> B2
    Bn1 ~~~ Bn2
    B2 --> B3
    Bn2 ~~~ Bn3
  end
  subgraph C["3 · Loading"]
    C1["load.py check + load"]:::prog
    Cn1["Redoes the check, then writes to the database<br/>and converts units separately"]:::note
    C2["canon.py"]:::prog
    Cn2["Gives a single name to all synonyms"]:::note
    C3["fiche.py, then git push"]:::prog
    Cn3["Builds the chemist's sheet<br/>and saves the work"]:::note
    C1 --> C2
    Cn1 ~~~ Cn2
    C2 --> C3
    Cn2 ~~~ Cn3
  end
  A5 -->|the orchestrator launches the agent| B1
  An5 ~~~ Bn1
  B3 -->|the orchestrator takes over| C1
  Bn3 ~~~ Cn1
  class A,B,C grp
```

<sub><b>Figure 2. From the article to the database.</b></sub>

## Review: two agents at the same time

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph S["4b · Scientific review"]
    direction TB
    S1[/"consignes/PLAUSIBILITE.md, the article,<br/>references"/]:::fich
    Sn1["Does the chemistry hold up?"]:::note
    S2(["Science agent<br/>Opus, with web"]):::agent
    Sn2["Stoichiometry, redox,<br/>pressure, literature"]:::note
    S3[/"donnees/critiques/PMCID_science.json"/]:::fich
    Sn3["Its judgement on each route,<br/>calculations and sources"]:::note
    S1 --> S2
    Sn1 ~~~ Sn2
    S2 --> S3
    Sn2 ~~~ Sn3
  end
  subgraph F["4a · Fidelity review"]
    direction TB
    F1[/"consignes/CRITIQUE.md, the article,<br/>then the extraction"/]:::fich
    Fn1["Is this really what the article says?"]:::note
    F2(["Fidelity agent<br/>Sonnet, no web"]):::agent
    Fn2["Looks for values that are wrong,<br/>misattributed or forgotten"]:::note
    F3[/"donnees/critiques/PMCID.json"/]:::fich
    Fn3["Its findings, each with<br/>the passage of the article"]:::note
    F1 --> F2
    Fn1 ~~~ Fn2
    F2 --> F3
    Fn2 ~~~ Fn3
  end
  class F,S grp
```

<sub><b>Figure 3. The two independent reviews.</b></sub>

## Decide, correct, close, audit

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph G["5 · Decision"]
    G1["critic_load.py"]:::prog
    Gn1["Checks that each passage quoted<br/>by the reviews exists in the article"]:::note
    G2["Orchestrator<br/>Opus"]:::orch
    Gn2["Settles each finding:<br/>to correct or to reject"]:::note
    G1 --> G2
    Gn1 ~~~ Gn2
  end
  subgraph H["6 · Correction, one agent per article"]
    H1(["Corrector agent<br/>Sonnet"]):::agent
    Hn1["Handles the findings one by one:<br/>corrected, or rejected with the reason"]:::note
    H2["fix_PMCID.py<br/>run by the agent"]:::prog
    Hn2["Changes only the targeted values"]:::note
    H3["load.py check<br/>run by the agent"]:::prog
    Hn3["Rechecks all the quotes,<br/>down to 0 errors"]:::note
    H1 --> H2
    Hn1 ~~~ Hn2
    H2 --> H3
    Hn2 ~~~ Hn3
  end
  subgraph K["7 · Closing"]
    K1["diff_valeurs.py"]:::prog
    Kn1["Lists any value that disappeared<br/>during the correction"]:::note
    K2["load.py, critic_load.py"]:::prog
    Kn2["Reloads the corrected version<br/>and its findings"]:::note
    K3["fiche.py, graphe.py"]:::prog
    Kn3["Rebuilds the sheet and the route diagrams"]:::note
    K1 --> K2
    Kn1 ~~~ Kn2
    K2 --> K3
    Kn2 ~~~ Kn3
  end
  subgraph M["8 · Audit, every 50 publications"]
    M1["audit.py"]:::prog
    Mn1["Looks for anomalies: impossible value,<br/>element with no reagent supplying it"]:::note
    M2["sources_check.py, compare.py"]:::prog
    Mn2["Checks the DOIs and compares a given<br/>material across publications"]:::note
    M3(["Rereader agents<br/>Sonnet"]):::agent
    Mn3["Reread publications in full"]:::note
    M1 --> M2
    Mn1 ~~~ Mn2
    M2 --> M3
    Mn2 ~~~ Mn3
  end
  G2 -->|launches the agent| H1
  Gn2 ~~~ Hn1
  H3 -->|the orchestrator takes over| K1
  Hn3 ~~~ Kn1
  K3 -->|after 50 publications| M1
  Kn3 ~~~ Mn1
  class G,H,K,M grp
```

<sub><b>Figure 4. From finding to validated publication.</b></sub>

Full version, with all the context given to each agent: [diagram in PDF](../schema_orchestration/schema_en.pdf).
