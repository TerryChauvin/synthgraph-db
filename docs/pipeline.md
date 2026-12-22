<!-- langues --><p align="center"><a href="en/pipeline.md">English</a> · <b>Français</b> · <a href="es/pipeline.md">Español</a></p>

# Le pipeline, étape par étape

[← Accueil](../README.fr.md)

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

<sub><b>Figure 1. Vue d'ensemble du pipeline.</b></sub>

## Préparer, extraire, charger

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph A["1 · Préparation du contexte"]
    A1["state.py status"]:::prog
    An1["Fait le point : articles en attente,<br/>en cours, terminés, relectures à faire"]:::note
    A2["fetch.py"]:::prog
    An2["Cherche des articles sur Europe PMC<br/>et télécharge leur XML"]:::note
    A3["sections.py"]:::prog
    An3["Transforme le XML en texte simple<br/>et met l’article dans la file"]:::note
    A4["state.py next 3"]:::prog
    An4["Choisit les 3 prochains articles"]:::note
    A5["enrich.py"]:::prog
    An5["Ajoute légendes, annexes et références,<br/>télécharge les figures"]:::note
    A1 --> A2
    An1 ~~~ An2
    A2 --> A3
    An2 ~~~ An3
    A3 --> A4
    An3 ~~~ An4
    A4 --> A5
    An4 ~~~ An5
  end
  subgraph B["2 · Extraction, un agent par article"]
    B1[/"consignes/RUNBOOK.md, texte, figures,<br/>extraction modèle"/]:::fich
    Bn1["Le contexte donné à l’agent"]:::note
    B2(["Agent extracteur<br/>Sonnet"]):::agent
    Bn2["Note chaque voie, variante et résultat,<br/>avec la phrase exacte de l’article"]:::note
    B3["load.py check<br/>lancé par l’agent"]:::prog
    Bn3["Refuse toute citation absente de l’article ;<br/>l’agent corrige jusqu’à 0 erreur"]:::note
    B1 --> B2
    Bn1 ~~~ Bn2
    B2 --> B3
    Bn2 ~~~ Bn3
  end
  subgraph C["3 · Chargement"]
    C1["load.py check + load"]:::prog
    Cn1["Refait le contrôle, puis écrit dans la base<br/>et convertit les unités à part"]:::note
    C2["canon.py"]:::prog
    Cn2["Donne un seul nom à tous les synonymes"]:::note
    C3["fiche.py, puis git push"]:::prog
    Cn3["Fabrique la fiche du chimiste<br/>et sauvegarde le travail"]:::note
    C1 --> C2
    Cn1 ~~~ Cn2
    C2 --> C3
    Cn2 ~~~ Cn3
  end
  A5 -->|l’orchestrateur lance l’agent| B1
  An5 ~~~ Bn1
  B3 -->|l’orchestrateur reprend| C1
  Bn3 ~~~ Cn1
  class A,B,C grp
```

<sub><b>Figure 2. De l'article à la base.</b></sub>

## Critiquer : deux agents en même temps

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph S["4b · Critique scientifique"]
    direction TB
    S1[/"consignes/PLAUSIBILITE.md, l’article,<br/>références"/]:::fich
    Sn1["Est-ce que la chimie tient ?"]:::note
    S2(["Agent science<br/>Opus, avec web"]):::agent
    Sn2["Stœchiométrie, oxydoréduction,<br/>pression, littérature"]:::note
    S3[/"donnees/critiques/PMCID_science.json"/]:::fich
    Sn3["Son jugement sur chaque voie,<br/>calculs et sources"]:::note
    S1 --> S2
    Sn1 ~~~ Sn2
    S2 --> S3
    Sn2 ~~~ Sn3
  end
  subgraph F["4a · Critique de fidélité"]
    direction TB
    F1[/"consignes/CRITIQUE.md, l’article,<br/>puis l’extraction"/]:::fich
    Fn1["Est-ce bien ce que dit l’article ?"]:::note
    F2(["Agent fidélité<br/>Sonnet, sans web"]):::agent
    Fn2["Cherche les valeurs fausses,<br/>mal attribuées ou oubliées"]:::note
    F3[/"donnees/critiques/PMCID.json"/]:::fich
    Fn3["Ses constats, chacun avec<br/>le passage de l’article"]:::note
    F1 --> F2
    Fn1 ~~~ Fn2
    F2 --> F3
    Fn2 ~~~ Fn3
  end
  class F,S grp
```

<sub><b>Figure 3. Les deux critiques indépendantes.</b></sub>

## Décider, corriger, clore, auditer

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph G["5 · Décision"]
    G1["critic_load.py"]:::prog
    Gn1["Vérifie que chaque passage cité<br/>par les critiques existe dans l’article"]:::note
    G2["Orchestrateur<br/>Opus"]:::orch
    Gn2["Tranche chaque constat :<br/>à corriger ou à rejeter"]:::note
    G1 --> G2
    Gn1 ~~~ Gn2
  end
  subgraph H["6 · Correction, un agent par article"]
    H1(["Agent correcteur<br/>Sonnet"]):::agent
    Hn1["Traite les constats un par un :<br/>corrigé, ou rejeté avec la raison"]:::note
    H2["fix_PMCID.py<br/>lancé par l’agent"]:::prog
    Hn2["Modifie seulement les valeurs visées"]:::note
    H3["load.py check<br/>lancé par l’agent"]:::prog
    Hn3["Revérifie toutes les citations,<br/>jusqu’à 0 erreur"]:::note
    H1 --> H2
    Hn1 ~~~ Hn2
    H2 --> H3
    Hn2 ~~~ Hn3
  end
  subgraph K["7 · Clôture"]
    K1["diff_valeurs.py"]:::prog
    Kn1["Liste toute valeur disparue<br/>pendant la correction"]:::note
    K2["load.py, critic_load.py"]:::prog
    Kn2["Recharge la version corrigée<br/>et ses constats"]:::note
    K3["fiche.py, graphe.py"]:::prog
    Kn3["Refait la fiche et les schémas des voies"]:::note
    K1 --> K2
    Kn1 ~~~ Kn2
    K2 --> K3
    Kn2 ~~~ Kn3
  end
  subgraph M["8 · Audit, toutes les 50 publications"]
    M1["audit.py"]:::prog
    Mn1["Cherche les anomalies : valeur impossible,<br/>élément sans réactif qui l’apporte"]:::note
    M2["sources_check.py, compare.py"]:::prog
    Mn2["Vérifie les DOI et compare un même<br/>matériau entre publications"]:::note
    M3(["Agents relecteurs<br/>Sonnet"]):::agent
    Mn3["Relisent des publications en entier"]:::note
    M1 --> M2
    Mn1 ~~~ Mn2
    M2 --> M3
    Mn2 ~~~ Mn3
  end
  G2 -->|lance l’agent| H1
  Gn2 ~~~ Hn1
  H3 -->|l’orchestrateur reprend| K1
  Hn3 ~~~ Kn1
  K3 -->|après 50 publications| M1
  Kn3 ~~~ Mn1
  class G,H,K,M grp
```

<sub><b>Figure 4. Du constat à la publication validée.</b></sub>

Version complète, avec tout le contexte donné à chaque agent : [schéma en PDF](schema_orchestration/schema_fr.pdf).
