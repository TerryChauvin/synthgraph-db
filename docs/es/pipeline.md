<!-- langues --><p align="center"><a href="../en/pipeline.md">English</a> · <a href="../pipeline.md">Français</a> · <b>Español</b></p>

# El pipeline, etapa por etapa

[← Inicio](../../README.es.md)

Este pipeline es el de la **V1**, que produjo las 500 publicaciones publicadas. La V2.1 conserva los mismos pasos, pero cambia lo que rellena el agente: plantillas, vocabulario, estado de cada casilla.

Negro: orquestador, que lo lanza todo. Azul: programa. Amarillo: agente de IA. Gris: archivo. Verde: lo que hace el paso.

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  O["Orquestador<br/>Opus"]:::orch
  P["1 · Preparación"]:::prog
  E(["2 · Extracción"]):::agent
  L["3 · Carga"]:::prog
  F(["4a · Fidelidad"]):::agent
  S(["4b · Ciencia"]):::agent
  X["5 · Decisión"]:::orch
  R(["6 · Corrección"]):::agent
  K["7 · Cierre"]:::prog
  A["8 · Auditoría"]:::prog
  O --> P --> E --> L
  L --> F & S
  F & S --> X --> R --> K
  K -->|cada 50| A
```

<sub><b>Figura 1. Visión de conjunto del pipeline.</b></sub>

## Preparar, extraer, cargar

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph A["1 · Preparación del contexto"]
    A1["state.py status"]:::prog
    An1["Hace balance: artículos en espera,<br/>en curso, terminados, relecturas pendientes"]:::note
    A2["fetch.py"]:::prog
    An2["Busca artículos en Europe PMC<br/>y descarga su XML"]:::note
    A3["sections.py"]:::prog
    An3["Convierte el XML en texto plano<br/>y pone el artículo en la cola"]:::note
    A4["state.py next 3"]:::prog
    An4["Elige los 3 artículos siguientes"]:::note
    A5["enrich.py"]:::prog
    An5["Añade pies de figura, anexos y referencias,<br/>descarga las figuras"]:::note
    A1 --> A2
    An1 ~~~ An2
    A2 --> A3
    An2 ~~~ An3
    A3 --> A4
    An3 ~~~ An4
    A4 --> A5
    An4 ~~~ An5
  end
  subgraph B["2 · Extracción, un agente por artículo"]
    B1[/"consignes/RUNBOOK.md, texto, figuras,<br/>extracción modelo"/]:::fich
    Bn1["El contexto que recibe el agente"]:::note
    B2(["Agente extractor<br/>Sonnet"]):::agent
    Bn2["Anota cada ruta, variante y resultado,<br/>con la frase exacta del artículo"]:::note
    B3["load.py check<br/>ejecutado por el agente"]:::prog
    Bn3["Rechaza toda cita ausente del artículo;<br/>el agente corrige hasta 0 errores"]:::note
    B1 --> B2
    Bn1 ~~~ Bn2
    B2 --> B3
    Bn2 ~~~ Bn3
  end
  subgraph C["3 · Carga"]
    C1["load.py check + load"]:::prog
    Cn1["Repite el control, escribe en la base<br/>y convierte las unidades aparte"]:::note
    C2["canon.py"]:::prog
    Cn2["Da un solo nombre a todos los sinónimos"]:::note
    C3["fiche.py, luego git push"]:::prog
    Cn3["Genera la ficha del químico<br/>y guarda el trabajo"]:::note
    C1 --> C2
    Cn1 ~~~ Cn2
    C2 --> C3
    Cn2 ~~~ Cn3
  end
  A5 -->|el orquestador lanza el agente| B1
  An5 ~~~ Bn1
  B3 -->|el orquestador retoma| C1
  Bn3 ~~~ Cn1
  class A,B,C grp
```

<sub><b>Figura 2. Del artículo a la base.</b></sub>

## Criticar: dos agentes a la vez

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph S["4b · Crítica científica"]
    direction TB
    S1[/"consignes/PLAUSIBILITE.md, el artículo,<br/>referencias"/]:::fich
    Sn1["¿Se sostiene la química?"]:::note
    S2(["Agente ciencia<br/>Opus, con web"]):::agent
    Sn2["Estequiometría, oxidorreducción,<br/>presión, literatura"]:::note
    S3[/"donnees/critiques/PMCID_science.json"/]:::fich
    Sn3["Su juicio sobre cada ruta,<br/>cálculos y fuentes"]:::note
    S1 --> S2
    Sn1 ~~~ Sn2
    S2 --> S3
    Sn2 ~~~ Sn3
  end
  subgraph F["4a · Crítica de fidelidad"]
    direction TB
    F1[/"consignes/CRITIQUE.md, el artículo,<br/>luego la extracción"/]:::fich
    Fn1["¿Es realmente lo que dice el artículo?"]:::note
    F2(["Agente fidelidad<br/>Sonnet, sin web"]):::agent
    Fn2["Busca valores falsos,<br/>mal atribuidos u olvidados"]:::note
    F3[/"donnees/critiques/PMCID.json"/]:::fich
    Fn3["Sus observaciones, cada una con<br/>el pasaje del artículo"]:::note
    F1 --> F2
    Fn1 ~~~ Fn2
    F2 --> F3
    Fn2 ~~~ Fn3
  end
  class F,S grp
```

<sub><b>Figura 3. Las dos críticas independientes.</b></sub>

## Decidir, corregir, cerrar, auditar

```mermaid
flowchart TB
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  subgraph G["5 · Decisión"]
    G1["critic_load.py"]:::prog
    Gn1["Verifica que cada pasaje citado<br/>por las críticas existe en el artículo"]:::note
    G2["Orquestador<br/>Opus"]:::orch
    Gn2["Decide sobre cada observación:<br/>corregir o rechazar"]:::note
    G1 --> G2
    Gn1 ~~~ Gn2
  end
  subgraph H["6 · Corrección, un agente por artículo"]
    H1(["Agente corrector<br/>Sonnet"]):::agent
    Hn1["Trata las observaciones una a una:<br/>corregida, o rechazada con el motivo"]:::note
    H2["fix_PMCID.py<br/>ejecutado por el agente"]:::prog
    Hn2["Modifica solo los valores señalados"]:::note
    H3["load.py check<br/>ejecutado por el agente"]:::prog
    Hn3["Vuelve a verificar todas las citas,<br/>hasta 0 errores"]:::note
    H1 --> H2
    Hn1 ~~~ Hn2
    H2 --> H3
    Hn2 ~~~ Hn3
  end
  subgraph K["7 · Cierre"]
    K1["diff_valeurs.py"]:::prog
    Kn1["Enumera todo valor desaparecido<br/>durante la corrección"]:::note
    K2["load.py, critic_load.py"]:::prog
    Kn2["Vuelve a cargar la versión corregida<br/>y sus observaciones"]:::note
    K3["fiche.py, graphe.py"]:::prog
    Kn3["Rehace la ficha y los esquemas de las rutas"]:::note
    K1 --> K2
    Kn1 ~~~ Kn2
    K2 --> K3
    Kn2 ~~~ Kn3
  end
  subgraph M["8 · Auditoría, cada 50 publicaciones"]
    M1["audit.py"]:::prog
    Mn1["Busca anomalías: valor imposible,<br/>elemento sin reactivo que lo aporte"]:::note
    M2["sources_check.py, compare.py"]:::prog
    Mn2["Verifica los DOI y compara un mismo<br/>material entre publicaciones"]:::note
    M3(["Agentes relectores<br/>Sonnet"]):::agent
    Mn3["Releen publicaciones íntegras"]:::note
    M1 --> M2
    Mn1 ~~~ Mn2
    M2 --> M3
    Mn2 ~~~ Mn3
  end
  G2 -->|lanza el agente| H1
  Gn2 ~~~ Hn1
  H3 -->|el orquestador retoma| K1
  Hn3 ~~~ Kn1
  K3 -->|tras 50 publicaciones| M1
  Kn3 ~~~ Mn1
  class G,H,K,M grp
```

<sub><b>Figura 4. De la observación a la publicación validada.</b></sub>

Versión completa, con todo el contexto que recibe cada agente: [esquema en PDF](../schema_orchestration/schema_en.pdf).
