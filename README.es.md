<!-- langues --><p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <b>Español</b></p>

# SynthGraph

### Hacia un atlas de las rutas de síntesis de materiales

> **Datos.** La base `synthese.db` (SQLite) está adjunta a la versión publicada [V1.0](https://github.com/TerryChauvin/synthgraph-db/releases/tag/V1.0). Este repositorio contiene las extracciones JSON, las críticas, los diarios de decisión, los informes de auditoría, el texto de los artículos (`corpus/`, bajo la licencia de cada artículo) y el código. Desde esa versión, la notación de los exponentes (`10^n`) se ha corregido en `donnees/extractions/` y `corpus/`. Cada programa se explica en [ARCHITECTURE.md](ARCHITECTURE.md) (en francés).

## Objetivo

Conectar, para cada material publicado, **los precursores, el método de síntesis, sus parámetros y las propiedades obtenidas**, en un solo grafo extraído de la literatura científica. Cada valor remite, palabra por palabra, a la frase del artículo que lo da.

> **Regla fundamental**
>
> Siguiendo una ruta del grafo, un químico debe poder **rehacer por completo la síntesis** y **obtener las mismas propiedades** que en el artículo.

Las plantillas, las reglas y las auditorías sirven todas a este objetivo. Cuando el artículo no da información suficiente para alcanzarlo, el grafo muestra exactamente lo que falta.

```mermaid
flowchart LR
  classDef lit fill:#fbfaf6,stroke:#9a9a94,stroke-dasharray:5 4,color:#555
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  subgraph LIT["LITERATURA CIENTÍFICA: todo viene de aquí"]
    direction LR
  P1["nitrato de zinc"]:::pre
  P2["isopropóxido de titanio"]:::pre
  P3["2-metilimidazol"]:::pre
  P4["SbCl3 + L-cisteína"]:::pre
  M1["hidrotermal<br/>T, duración, llenado"]:::proc
  M2["sol-gel<br/>pH, relación molar"]:::proc
  M3["cristalización a temperatura ambiente<br/>relación metal/ligando"]:::proc
  M4["calcinación<br/>T, rampa, atmósfera"]:::proc
  ZnO(["ZnO"]):::mat
  TiO2(["TiO2"]):::mat
  ZIF(["ZIF-8"]):::mat
  Sb(["Sb2S3"]):::mat
  G{{"banda prohibida"}}:::prop
  B{{"superficie BET"}}:::prop
  PH{{"fase"}}:::prop
  C{{"capacidad"}}:::prop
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

<sub><b>Figura 1. La red del atlas.</b> Gris: precursores; naranja: métodos y parámetros; azul: materiales; violeta: propiedades. Esquema ilustrativo.</sub>

## Por qué

Falta una base abierta que relacione la receta completa, las variantes probadas y las propiedades obtenidas. Una parte de las recetas sigue siendo secreto industrial; las demás están dispersas en miles de artículos, en prosa, con parámetros que faltan. Reunirlas, con la prueba de cada valor, abre varios usos:

- **Diseño inverso**: partir de las propiedades buscadas (banda prohibida, superficie, capacidad) y remontar a las rutas y condiciones que las dieron.
- **Planificar una síntesis**: proponer condiciones de partida para un material nuevo a partir de materiales parecidos. Es lo que hacen los modelos entrenados con recetas extraídas de la literatura ([Kononova et al., 2019](https://doi.org/10.1038/s41597-019-0224-1); [Kim et al., 2020](https://doi.org/10.1021/acs.jcim.9b00995)), hasta los laboratorios autónomos que obtienen de ellos sus primeras recetas ([Szymanski et al., 2023](https://doi.org/10.1038/s41586-023-06734-w)).
- **Rutas que consumen menos energía**: para un mismo material, comparar temperatura, duración, disolventes y atmósfera, y localizar la ruta más sobria que todavía da el resultado buscado.
- **Saber qué parámetros cuentan**: relacionar cada variación probada por los autores con su efecto en las propiedades.
- **Ver lo que los artículos no dicen**: cada parámetro ausente queda marcado, lo que mide la reproducibilidad de la literatura e indica qué preguntar, imputar o probar.

## Las reglas del proyecto

Para respetar la regla fundamental, todo dato se apoya en una cita. En el formato actual (V2.1), siempre tiene uno de estos estados:

| Estado | Qué significa | Cómo se controla |
|---|---|---|
| **Citado** | El valor figura en el artículo, con la frase exacta que lo da. | El código encuentra la frase palabra por palabra en el texto, y el número en la frase. |
| **Leído en una figura** | El valor se lee en un gráfico; se nombra la figura («Fig. 3b»). | Nombre de la figura obligatorio; la crítica de fidelidad lo relee. |
| **No citado** | La plantilla espera este parámetro y el artículo no lo da. El hueco se marca, no se rellena. | Cada casilla de la plantilla debe estar extraída, no citada o no aplicable. |
| **No aplicable** | La pregunta no se plantea en este paso: por ejemplo, la concentración del tolueno añadido puro. No falta nada en el artículo. | Razón indicada, o condición prevista en la plantilla. |
| **Fuera de plantilla** | El valor está en el artículo, pero la plantilla no lo prevé. Se conserva, con su frase. Ejemplo: el grafito agitado a 300 rpm, en un paso de dispersión donde no se pide la velocidad. | Cita controlada como las demás. Un nombre nuevo debe definirse. |
| **Deducido, señalado** | Solo una unidad evidente ausente del texto («calcinado a 550 durante 2 h»). | Marcada `unit_inferred`, con una duda abierta. |

Ningún valor se inventa ni se calcula en lugar del autor. Las conversiones a unidades SI se guardan en una columna aparte, y las interpretaciones (mecanismo, límites) son anotaciones separadas de los datos extraídos.

## Avance

```mermaid
flowchart LR
  V1["<b>V1</b> · oct. 2026<br/>extracción controlada<br/>de 500 publicaciones"] --> V2["<b>V2</b> · oct.–dic. 2026<br/>plantillas de parámetros esenciales,<br/>reglas del proyecto y del grafo"]
  V2 --> V3["<b>V2.1</b> · dic. 2026<br/>se añaden las plantillas<br/>de medida de las propiedades"]
  V3 --> N["<b>después</b><br/>base completa en V2.1,<br/>grafo"]
```

<sub><b>Figura 2. Las versiones.</b></sub>

| Versión | Qué hace | Problema resuelto | Estado |
|---|---|---|---|
| **V1** | Agentes de IA extraen cada ruta de síntesis; dos críticas independientes releen; el código comprueba cada cita palabra por palabra. | Las recetas solo existían en prosa, sin valores verificables: ahora cada valor lleva su cita. | Publicada (500 publicaciones, versión V1.0) |
| **V2** | Una plantilla de parámetros esenciales para cada método de síntesis (43), un vocabulario común, reglas escritas para el proyecto y para el grafo. | Los métodos seguían siendo genéricos, los parámetros esenciales sin definir y los nombres libres (16 577 nombres de propiedades): dos rutas no se podían comparar. | Vocabulario probado en 50 publicaciones; plantillas y reglas escritas después |
| **V2.1** | Una plantilla de ajustes para cada técnica de medida (45), además de las plantillas de síntesis; cada casilla está extraída, no citada o no aplicable. | Una propiedad se daba sin sus condiciones de medida: dos valores del mismo nombre no eran comparables. | Plantillas de síntesis y de medida probadas juntas en 50 publicaciones |
| **Después** | Aplicar la V2.1 a las 500 publicaciones y luego construir el grafo a partir de las reglas validadas. | — | Por hacer |

Cada versión con sus ejemplos anotados: [las versiones en detalle](docs/es/versions.md).

## Contenido de la última versión

<!-- Bloc à régénérer à chaque version publiée (programmes/analyses/chiffres_accueil.py). -->

**La versión publicada es la V1.0.** Se descarga aquí: [`synthgraph-db`](https://github.com/TerryChauvin/synthgraph-db).

| Base V1.0 | |
|---|---|
| Publicaciones | 500 |
| Rutas de síntesis, variantes incluidas | 5 338 |
| Materiales diferentes | 2 387 |
| Citas comprobadas palabra por palabra | 95 053 |

La V2.1 está en prueba con 50 publicaciones y todavía no se ha publicado. Sus cifras se comparan con las de la V1 en [la medida de la calidad](docs/es/quality.md).

## Usar la base

1. Descargar `synthese.db` en la [versión publicada](https://github.com/TerryChauvin/synthgraph-db/releases).
2. Abrirla con un lector de SQLite, por ejemplo DB Browser for SQLite, o con Python.
3. Seguir la [guía del químico](docs/es/chemist_guide.md): leer la ficha de una síntesis, comparar dos variantes, encontrar lo que el artículo no dice.

## La base de un vistazo

Lo que se ha estudiado en las publicaciones de la versión publicada (V1, 500 publicaciones).

<table>
<tr><td width="50%"><img src="docs/img/readme/carte_familles_es.svg" width="100%"></td><td width="50%"><img src="docs/img/readme/carte_methodes_es.svg" width="100%"></td></tr>
<tr><td><img src="docs/img/readme/carte_proprietes_es.svg" width="100%"></td><td><img src="docs/img/readme/carte_limites_es.svg" width="100%"></td></tr>
</table>

<sub><b>Figura 3. Lo que se ha estudiado.</b> 500 publicaciones, V1.</sub>

## Calidad de la extracción

- **Ninguna cita ilocalizable**: el código rechaza toda frase ausente del artículo (95 053 citas comprobadas).
- **0,14 % de valores falsos** en la relectura integral de la V1 (16 de 11 285), todos corregidos. Esta relectura la hicieron agentes de IA.
- **Reextracción a ciegas** (V1, 20 publicaciones): un segundo agente, sin ver la base, confirma el 91,5 % de los parámetros y el 83,6 % de los resultados.
- **Por medir**: la reextracción a ciegas en V2.1 y la concordancia con un químico.

<p align="center"><img src="docs/img/readme/carte_versions_es.svg" width="100%"></p>

<sub><b>Figura 4. Las tres versiones comparadas.</b> «Números recogidos»: parte de los números del artículo que se encuentran en la extracción. Algunos no vienen al caso (una muestra comercial, por ejemplo): no se espera el 100 %.</sub>

Todas las medidas y sus límites: [medida de la calidad](docs/es/quality.md).

## Ejemplo: un MOF de zinc por sonicación

Una ruta real de la V2.1 ([Heliyon, 2020](https://doi.org/10.1016/j.heliyon.2020.e03231)): cada paso lleva sus parámetros, citados o marcados «no citado» cuando el artículo no los da, y cada propiedad remite a la medida que la da.

```mermaid
flowchart TB
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  R1["nitrato de zinc<br/>0,12 mmol"]:::pre
  R2["ácido 2,6-piridin-<br/>dicarboxílico 0,12 mmol"]:::pre
  R3["SDS 0,077 mmol<br/>+ hexano 8 mL"]:::pre
  S1["<b>disolver</b><br/>disolvente: agua, 21 mL<br/>agitación: ?"]:::proc
  S2["<b>añadir</b>"]:::proc
  S3["<b>agitar</b><br/>temperatura: 85 °C<br/>tiempo: 1 h<br/>velocidad: ?"]:::proc
  S4["<b>sonicar</b><br/>potencia: 175 W<br/>temperatura: 40 °C<br/>tiempo: 21 min<br/>frecuencia: ?"]:::proc
  S5["<b>envejecer</b><br/>tiempo: 30 min<br/>temperatura: ?"]:::proc
  S6["<b>centrifugar</b><br/>velocidad: ?<br/>tiempo: ?"]:::proc
  S7["<b>lavar</b><br/>con: DMF<br/>volumen: ?<br/>número de lavados: ?"]:::proc
  M(["Zn-MOF"]):::mat
  P1{{"BET 800 m²/g<br/>poros 3,4 nm"}}:::prop
  P2{{"cristalitos 41 nm (DRX)<br/>partículas 97 nm (SEM)"}}:::prop
  P3{{"descomposición 218 °C (TGA)"}}:::prop
  P4{{"halo S. aureus 17 mm<br/>E. coli 8,6 mm"}}:::prop
  R1 & R2 --> S1 --> S2
  R3 --> S2
  S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> M
  M --- P1 & P2 & P3 & P4
```

<sub><b>Figura 5. Una ruta real, el Zn-MOF.</b> Un recuadro naranja = una sola acción, con sus parámetros. «?» = no citado en el artículo (solo las casillas principales). Valores extraídos en V2.1 (PMC6994313).</sub>

## Metodología de la última versión (V2.1)

```mermaid
flowchart TD
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef etat fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  A["Artículo de acceso abierto<br/>texto, tablas, figuras, anexos"]:::fich --> B(["El agente lee todo el artículo,<br/>elige métodos y técnicas,<br/>escribe un primer borrador"]):::agent
  B --> C["Un programa saca las plantillas<br/>de esos métodos y técnicas"]:::prog
  C --> D(["El agente rellena las plantillas"]):::agent
  D --> P1["Parámetros esenciales<br/>cada casilla debe rellenarse"]:::agent
  D --> P2["Parámetros recomendados<br/>anotados si el artículo los da"]:::agent
  D --> P3["Fuera de plantilla<br/>se conserva si el artículo lo da"]:::agent
  P1 --> S1["extraído<br/>valor + cita"]:::etat
  P1 --> S2["no citado<br/>el artículo no lo dice"]:::etat
  P1 --> S3["no aplicable<br/>la pregunta no se plantea<br/>para esta síntesis"]:::etat
  P2 --> S1
  P3 --> S1
  S1 & S2 & S3 --> E["Control por el código<br/>cita ausente o casilla vacía: rechazo"]:::prog
  E --> F(["Crítica de fidelidad,<br/>luego corrección"]):::agent
  F --> G[("Base")]:::fich
  G -- "cada 50 publicaciones" --> H1["Auditoría: el código controla todo el lote"]:::prog
  H1 --> H2(["Auditoría: unos agentes releen valores al azar,<br/>escriben el informe y las propuestas"]):::agent
  H2 -- "anomalía: vuelta al artículo" --> F
  H2 --> H3{{"El humano decide"}}:::hum
  H3 --> I["50 publicaciones siguientes"]:::fich
```

<sub><b>Figura 6. El recorrido de un artículo en V2.1.</b> Amarillo: agente de IA; azul: programa; gris: artículo y base; verde: estado de una casilla; violeta: decisión humana. La auditoría se detalla [más abajo](#la-auditoría-cada-50-publicaciones).</sub>

La V2.1 reúne las plantillas y las reglas de la V2 y las plantillas de medida. Lo que resuelve cada pieza:

| | Qué es | Qué resuelve |
|---|---|---|
| **Plantillas**<br/>[de método](docs/es/grids/methods/README.md)<br/>[de medida](docs/es/grids/measurements/README.md) | Para cada uno de los [43 métodos de síntesis](docs/es/grids/methods/README.md) y cada una de las [45 técnicas de medida](docs/es/grids/measurements/README.md), la lista de los parámetros que hay que conocer para repetir la operación. Cada parámetro tiene una unidad, un nivel (esencial o recomendado), una justificación y fuentes. | «Hidrotermal» no decía qué buscar: ahora se sabe lo que un químico debe encontrar en el artículo. |
| **Una ficha por artículo** | El agente nombra los métodos y las técnicas del artículo; un script le da solo las plantillas útiles. | El agente no lee las [88 plantillas](docs/es/grids/README.md), y el código señala toda casilla que quede vacía. |
| **[Reglas escritas](docs/es/rules.md)** | Un nombre = una magnitud física; ningún valor por defecto; lo que se mide en el producto es un resultado; cada resultado se relaciona con su medida. | Dos rutas de dos artículos se comparan casilla por casilla. |
| **Un estado para cada casilla** | Extraída (con su cita), no citada o no aplicable. | Se distingue «el artículo no lo dice» de «el agente no lo ha buscado». |
| **Una verificación medida** | El código rechaza toda cita ilocalizable; una crítica independiente relee; el corrector trata cada observación; una auditoría controla cada lote de 50 publicaciones. | Se sabe cuánto cambia la corrección: el 14,8 % de los elementos, de ellos el 3,8 % sin contar los añadidos. |

Las plantillas fueron redactadas por agentes, controladas por script y luego arbitradas por el autor en 36 decisiones.

Metodología completa: [metodología V2.1](docs/es/methodology_v2_1.md) · reglas detalladas: [reglas de la base](docs/es/rules.md).

## De dónde vienen los artículos

Las 500 publicaciones vienen de **Europe PMC**: artículos originales, en texto completo y de acceso abierto (licencias Creative Commons), buscados por familia de materiales.

La base Europe PMC, la elección de los artículos y sus licencias: [fuentes y selección](docs/es/sources.md).

## La auditoría cada 50 publicaciones

**Definición.** Las críticas releen un artículo cada vez. La auditoría controla **un lote de 50 publicaciones que ya están en la base** y luego plantea la pregunta de la regla fundamental: *con lo que contiene el grafo, ¿puede un químico rehacer estas síntesis y obtener las mismas propiedades?*

Produce tres cosas:

1. **Un informe**: las anomalías encontradas, los valores releídos, lo que se ha corregido.
2. **Propuestas**: reglas que añadir o modificar, excepciones, cambios en las plantillas o en el vocabulario. El humano las acepta o las rechaza.
3. **[El historial de las decisiones](docs/es/decisions.md)**: lo que el humano ha decidido, cuándo y por qué.

El esquema completo, los porcentajes releídos y el papel del humano: [la auditoría en detalle](docs/es/audit.md).

## El pipeline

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

<sub><b>Figura 7. Vista general del pipeline.</b></sub>

Cada paso explicado, programa por programa: [el pipeline en detalle](docs/es/pipeline.md).

## Estructura del proyecto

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

<sub><b>Figura 8. Las piezas del proyecto.</b> Negro: orquestador; amarillo: agentes de IA; azul: programas; gris: archivos.</sub>

El contenido de cada carpeta y lo que recibe cada agente: [la estructura en detalle](docs/es/structure.md).

## Límites

- **Solo artículos de acceso abierto**: la base no representa toda la literatura.
- **Anexos a menudo ausentes**: un parámetro «no citado» puede estar en un anexo que no hemos podido leer.
- **Valores leídos en figuras**: aproximados, y marcados como tales.
- **Errores de los artículos conservados**: se anotan, no se corrigen.
- **Todavía no se ha rehecho nada en el laboratorio** a partir del grafo.

Lista completa: [límites y advertencias](docs/es/limits.md).

## Para ir más lejos

| Quiero… | Página |
|---|---|
| Rehacer una síntesis con la base | [Guía del químico](docs/es/chemist_guide.md) |
| Saber a qué prestar atención | [Límites y advertencias](docs/es/limits.md) |
| Saber si los valores son fiables | [Medida de la calidad](docs/es/quality.md) |
| Saber qué hay que anotar para rehacer una síntesis | [Plantillas de método](docs/es/grids/methods/README.md) |
| Saber qué hay que anotar para rehacer una medida | [Plantillas de medida](docs/es/grids/measurements/README.md) |
| Ver los parámetros compartidos por varias plantillas | [Parámetros comunes](docs/es/grids/common_parameters.md) |
| Saber cómo se construye y se valida una plantilla | [Inicio de las plantillas](docs/es/grids/README.md) · [decisiones sobre las plantillas](docs/es/grids/decisions.md) |
| Saber qué ha decidido el autor, y por qué | [Historial de las decisiones](docs/es/decisions.md) |
| Imprimir o compartir esta página | [PDF del README](docs/pdf/synthgraph_es.pdf) |
| Entender el grafo y las reglas de extracción | [Reglas del grafo y de la extracción](docs/es/rules.md) |
| Entender cada versión | [Las versiones en detalle](docs/es/versions.md) |
| Leer la metodología completa | [V1](docs/es/methodology_v1.md) · [V2](docs/es/methodology_v2.md) · [V2.1](docs/es/methodology_v2_1.md) |
| Saber cómo se controla un lote | [La auditoría en detalle](docs/es/audit.md) |
| Saber qué programa hace qué | [El pipeline en detalle](docs/es/pipeline.md) |
| Saber de dónde vienen los artículos | [Fuentes y selección](docs/es/sources.md) |
| Encontrar un archivo | [La estructura en detalle](docs/es/structure.md) |

<details>
<summary><b>Las 43 plantillas de método</b></summary>

| Familia | Plantillas |
|---|---|
| En disolución, a presión ambiente | [Precipitación](docs/es/grids/methods/precipitation.md) · [Coprecipitación](docs/es/grids/methods/coprecipitation.md) · [Reducción química en disolución](docs/es/grids/methods/chemical_reduction.md) · [Síntesis llamada verde con extracto biológico](docs/es/grids/methods/green_synthesis.md) · [Síntesis en disolución a reflujo](docs/es/grids/methods/solution_reflux.md) · [Síntesis sonoquímica](docs/es/grids/methods/sonochemical.md) · [Proceso sol-gel](docs/es/grids/methods/sol_gel.md) · [Síntesis con molde](docs/es/grids/methods/templating.md) · [Autoensamblaje](docs/es/grids/methods/self_assembly.md) · [Polimerización en disolución](docs/es/grids/methods/polymerization.md) · [Biomineralización y mineralización biomimética](docs/es/grids/methods/biomineralization.md) · [Oxidación del grafito a óxido de grafeno](docs/es/grids/methods/graphite_oxidation.md) · [Cristalización en disolución a temperatura ambiente](docs/es/grids/methods/room_temperature_crystallization.md) |
| En reactor cerrado, asistido o continuo | [Síntesis hidrotermal](docs/es/grids/methods/hydrothermal.md) · [Síntesis solvotermal](docs/es/grids/methods/solvothermal.md) · [Síntesis en disolución asistida por microondas](docs/es/grids/methods/microwave_assisted.md) · [Síntesis en disolvente eutéctico profundo](docs/es/grids/methods/deep_eutectic_solvent_synthesis.md) · [Síntesis en flujo continuo](docs/es/grids/methods/flow_synthesis.md) |
| Nanocristales coloidales | [Inyección en caliente](docs/es/grids/methods/hot_injection.md) · [Calentamiento progresivo](docs/es/grids/methods/heat_up.md) · [Descomposición térmica de precursores](docs/es/grids/methods/thermal_decomposition.md) · [Síntesis en microemulsión inversa](docs/es/grids/methods/reverse_microemulsion.md) |
| Rutas sólidas y térmicas | [Reacción en estado sólido](docs/es/grids/methods/solid_state_reaction.md) · [Mecanoquímica](docs/es/grids/methods/mechanochemical.md) · [Síntesis por combustión en disolución](docs/es/grids/methods/solution_combustion.md) · [Pirólisis y carbonización](docs/es/grids/methods/pyrolysis_carbonization.md) · [Activación química](docs/es/grids/methods/chemical_activation.md) · [Activación física](docs/es/grids/methods/physical_activation.md) · [Tratamiento térmico](docs/es/grids/methods/thermal_treatment.md) |
| Películas, depósitos y fibras | [Depósito de película por vía líquida](docs/es/grids/methods/solution_film_deposition.md) · [Depósito en baño químico](docs/es/grids/methods/chemical_bath_deposition.md) · [Síntesis electroquímica](docs/es/grids/methods/electrochemical_synthesis.md) · [Electrohilado](docs/es/grids/methods/electrospinning.md) · [Depósito de capas atómicas](docs/es/grids/methods/atomic_layer_deposition.md) · [Depósito químico en fase vapor](docs/es/grids/methods/chemical_vapor_deposition.md) · [Depósito físico en fase vapor](docs/es/grids/methods/physical_vapor_deposition.md) · [Pirólisis de aerosol](docs/es/grids/methods/spray_pyrolysis.md) |
| Rutas físicas | [Ablación láser en líquido](docs/es/grids/methods/laser_ablation.md) · [Síntesis y tratamiento por plasma](docs/es/grids/methods/plasma_synthesis.md) · [Exfoliación de materiales laminares](docs/es/grids/methods/exfoliation.md) |
| Modificar un sólido ya formado | [Impregnación y depósito-precipitación sobre soporte](docs/es/grids/methods/impregnation.md) · [Intercambio iónico](docs/es/grids/methods/ion_exchange.md) · [Modificación postsíntesis](docs/es/grids/methods/post_synthetic_modification.md) |

</details>

<details>
<summary><b>Las 45 plantillas de medida</b></summary>

| Familia | Plantillas |
|---|---|
| Estructura y difracción | [Difracción de rayos X en polvo y en película](docs/es/grids/measurements/XRD.md) · [Difracción de neutrones en polvo](docs/es/grids/measurements/neutron_diffraction.md) · [Dispersión total y función de distribución de pares](docs/es/grids/measurements/total_scattering_pdf.md) · [Dispersión de rayos X a bajo ángulo](docs/es/grids/measurements/SAXS.md) · [Difracción de electrones de área seleccionada](docs/es/grids/measurements/SAED.md) |
| Microscopía y superficie | [Microscopía electrónica de barrido](docs/es/grids/measurements/SEM.md) · [Microscopía electrónica de transmisión](docs/es/grids/measurements/TEM.md) · [Microscopía de fuerza atómica](docs/es/grids/measurements/AFM.md) · [Microscopía óptica](docs/es/grids/measurements/optical_microscopy.md) · [Perfilometría de superficie](docs/es/grids/measurements/profilometry.md) |
| Composición | [Espectroscopía de rayos X de energía dispersiva](docs/es/grids/measurements/EDS.md) · [Espectroscopía de fotoelectrones de rayos X](docs/es/grids/measurements/XPS.md) · [Análisis elemental en volumen](docs/es/grids/measurements/elemental_analysis.md) · [Análisis del carbono orgánico total o disuelto](docs/es/grids/measurements/TOC_analysis.md) · [Cromatografía y espectrometría de masas](docs/es/grids/measurements/chromatography_ms.md) |
| Enlaces y entorno químico | [Espectroscopía infrarroja por transformada de Fourier](docs/es/grids/measurements/FTIR.md) · [Espectroscopía Raman](docs/es/grids/measurements/Raman.md) · [Resonancia magnética nuclear en disolución y en estado sólido](docs/es/grids/measurements/NMR.md) · [Resonancia paramagnética electrónica](docs/es/grids/measurements/EPR.md) · [Espectroscopía de absorción de rayos X](docs/es/grids/measurements/XAS.md) |
| Textura, coloides y reactividad de superficie | [Fisisorción de gases](docs/es/grids/measurements/BET.md) · [Densidad y porosidad](docs/es/grids/measurements/density_porosimetry.md) · [Dispersión dinámica de luz](docs/es/grids/measurements/DLS_zeta.md) · [Ángulo de contacto](docs/es/grids/measurements/contact_angle.md) · [Desorción, reducción y oxidación a temperatura programada](docs/es/grids/measurements/TPD_TPR.md) |
| Térmica y mecánica | [Análisis térmico](docs/es/grids/measurements/thermal_analysis.md) · [Ensayos mecánicos](docs/es/grids/measurements/mechanical_test.md) · [Reometría rotacional y oscilatoria](docs/es/grids/measurements/rheometry.md) |
| Óptica | [Espectroscopía UV-visible](docs/es/grids/measurements/UV_vis.md) · [Fotoluminiscencia](docs/es/grids/measurements/PL.md) · [Espectroscopía de fotoluminiscencia de partículas individuales](docs/es/grids/measurements/single_particle_spectroscopy.md) |
| Eléctrica, electroquímica y magnética | [Medidas eléctricas en corriente continua](docs/es/grids/measurements/electrical_measurement.md) · [Espectroscopía de impedancia de un sólido entre dos contactos](docs/es/grids/measurements/impedance_spectroscopy.md) · [Medidas electroquímicas de electrodos](docs/es/grids/measurements/electrochemistry.md) · [Magnetometría](docs/es/grids/measurements/magnetometry.md) · [Medida de microondas con analizador vectorial de redes](docs/es/grids/measurements/microwave_vna.md) |
| Ensayos de uso | [Ensayo de adsorción en disolución](docs/es/grids/measurements/adsorption_test.md) · [Ensayo de adsorción de un gas o de un vapor](docs/es/grids/measurements/vapor_adsorption_test.md) · [Ensayo catalítico o fotocatalítico](docs/es/grids/measurements/catalytic_test.md) · [Ensayo de filtración o de permeación de una membrana](docs/es/grids/measurements/membrane_filtration.md) · [Ensayo de liberación in vitro de una molécula cargada](docs/es/grids/measurements/release_test.md) · [Ensayo de bioactividad por inmersión en fluido corporal simulado](docs/es/grids/measurements/SBF_immersion.md) · [Ensayos biológicos in vitro](docs/es/grids/measurements/biological_test.md) · [Prueba de un dispositivo completo](docs/es/grids/measurements/device_test.md) |
| Cálculo | [Cálculo y simulación](docs/es/grids/measurements/calculation.md) |

</details>

## Citar y licencias

Cita: [`CITATION.cff`](CITATION.cff). Código con licencia MIT, datos con licencia CC BY 4.0. Los artículos fuente son de acceso abierto con licencias Creative Commons.
