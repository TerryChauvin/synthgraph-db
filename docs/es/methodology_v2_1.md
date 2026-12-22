<!-- langues --><p align="center"><a href="../en/methodology_v2_1.md">English</a> · <a href="../methodologie_v2_1.md">Français</a> · <b>Español</b></p>

# Metodología v2.1: plantillas de referencia para la síntesis y la medida

<p><a href="../../README.es.md">← Volver a la v1</a> · Versión de trabajo del 16/12/2026, por validar</p>

Esta página es la continuación de la [metodología de la v1](../../README.es.md). Explica **por qué** la base necesita plantillas, **cómo** se han construido y estructurado las plantillas de síntesis y de medida, **qué problemas** ha sacado a la luz su construcción y **cómo** se ha resuelto cada uno. Solo se presentan las decisiones estructurantes, las que fijan una regla; cada una tiene un recuadro «Más detalles» que expone el razonamiento.

> **Estado.** Las plantillas están «propuestas»: releídas y arbitradas por el autor del proyecto, todavía no por expertos externos. El formato v2.1 se ha probado en 50 publicaciones (apartado 7). Los archivos citados son los de la [PR 29](https://github.com/TerryChauvin/synthgraph-db/pull/29) (plantillas, vocabulario v3, `load.py` formato 4) y su continuación (`methodologie/RUNBOOK_V2_1.md`).

## Índice

1. [De dónde partimos: lo que mostró la v1](#1-de-dónde-partimos-lo-que-mostró-la-v1)
2. [Un primer ensayo: la v2 y el vocabulario controlado](#2-un-primer-ensayo-la-v2-y-el-vocabulario-controlado)
3. [Qué es una plantilla](#3-qué-es-una-plantilla)
4. [Cómo se construyeron las plantillas](#4-cómo-se-construyeron-las-plantillas)
5. [Los problemas encontrados y su solución](#5-los-problemas-encontrados-y-su-solución)
6. [La extracción v2.1: cómo se rellena una plantilla](#6-la-extracción-v21-cómo-se-rellena-una-plantilla)
7. [Cómo se verifica que funciona](#7-cómo-se-verifica-que-funciona)
8. [Lo que queda abierto](#8-lo-que-queda-abierto)
9. [Dónde encontrar cada pieza](#9-dónde-encontrar-cada-pieza)

---

## 1. De dónde partimos: lo que mostró la v1

La v1 extrajo 500 publicaciones de acceso abierto, con una cita literal detrás de cada valor y dos críticas independientes por artículo. Es **fiel**: lo que contiene, el artículo lo dice. Pero la auditoría de la v1 (apartado 8 de la [metodología v1](methodology_v1.md)) mostró que no es **completa de forma controlable**:

| Constatación sobre la v1 | Consecuencia para un químico |
|---|---|
| La lista de verificación está definida por tipo de etapa, no por método. Dos rutas de un mismo método solo comparten el 39 % de sus parámetros. | Imposible comparar dos síntesis hidrotermales con los mismos criterios. |
| El enfriamiento, el caudal de gas, las repeticiones, la potencia y el grado de llenado del autoclave **no se buscan nunca**. | Un parámetro ausente de la base no dice si el artículo lo omite o si nadie lo ha buscado. |
| El 67 % de las medidas de composición, el 65 % de las XPS y el 52 % de las BET no tienen ni condiciones de medida ni un resultado asociado. | Un valor de superficie específica sin desgasificación ni intervalo de presión no se puede comparar. |
| Vocabulario libre: 682 nombres de parámetros y 16 577 nombres de propiedades, limpiados a posteriori. | La búsqueda de «todas las bandas prohibidas» depende de expresiones regulares. |

De ahí la idea directriz de lo que sigue: **para cada método de síntesis y cada técnica de medida, una plantilla estricta de lo que hay que saber para repetir la operación.** Después, cada casilla de la plantilla se rellena con su cita, se declara ausente del artículo o se declara no aplicable. Un hueco pasa a ser un dato.

## 2. Un primer ensayo: la v2 y el vocabulario controlado

Antes de construir las plantillas, una v2 probó la segunda mitad de la idea: un **vocabulario controlado** aplicado desde la extracción (el agente elige un nombre en la lista o propone uno con su definición). Prueba en 50 publicaciones ya extraídas en v1, en octubre de 2026 ([informe](../../audits/v2/rapport.md)):

| | v1 (4 pasadas) | v2 (1 pasada) |
|---|---|---|
| Celdas de tablas recogidas | 71,6 % | 95,6 % |
| Nombres en el vocabulario (propiedades) | 15 % | 100 % |
| Observaciones de la crítica de fidelidad (10 publicaciones) | 84 | 42 |
| Tokens por publicación (mediana) | 640 k | 233 k |

La v2 era más completa, igual de exacta y tres veces más barata. Pero reveló **seis defectos de diseño** que formaron el pliego de condiciones de la v2.1: plantillas de las acciones corrientes demasiado pobres, sin sitio para los controles comerciales, medidas copiadas en cada muestra, sin estado «no aplicable», ajustes cajón de sastre (`measurement_conditions`), controles numéricos demasiado estrictos o demasiado laxos. El primer defecto, el más grave, pedía verdaderas plantillas.

## 3. Qué es una plantilla

Hay dos familias de plantillas, unidas por las propiedades.

```mermaid
flowchart LR
  subgraph S["Plantilla de método de síntesis (43)"]
    M["Método<br/>p. ej. hidrotermal"] --> ET["Etapas tipo<br/>disolver, mezclar, tratar en autoclave, enfriar, lavar, secar"]
    ET --> P["Parámetros<br/>esenciales / recomendados"]
  end
  subgraph Me["Plantilla de técnica de medida (45)"]
    T["Técnica<br/>p. ej. XRD"] --> R["Ajustes<br/>esenciales / recomendados"]
    T --> PR["Propiedades que produce la técnica<br/>fase, tamaño de cristalito, parámetro de red"]
  end
  P -- "fabrica" --> E(("Muestra"))
  E -- "se mide con" --> T
  PR -- "valor aportado por" --> E
```

Cada parámetro o ajuste de una plantilla lleva:

| Campo | Función | Ejemplo (hydrothermal, `fill_fraction`) |
|---|---|---|
| `nom` | nombre del vocabulario controlado, un solo sentido físico | `fill_fraction` |
| `libelle`, `unite` | lo que se lee, en qué unidad canónica | Grado de llenado del autoclave, % |
| `niveau` | `essentiel` (sin él no se puede repetir la síntesis o cambia el producto) o `recommande` | esencial |
| `etape` | etapa tipo a la que se adscribe | `hydrothermal_treatment` |
| `justification` | de 2 a 6 frases: por qué importa, en qué sentido actúa, órdenes de magnitud, lo que omiten los artículos | presión autógena, estado del fluido, seguridad |
| `sources` | referencias de la plantilla (manual, revisión, artículo fundacional, norma) | Byrappa y Yoshimura, *Handbook of Hydrothermal Technology* |
| `applicable_if` | condición que hace que la casilla no sea aplicable si no se cumple (apartado 5.2) | — |

Las plantillas completas se pueden leer una a una en [`grilles/`](grids/README.md) (páginas Markdown y fuentes JSON).

| | Métodos de síntesis | Técnicas de medida |
|---|---|---|
| Plantillas | 43 (de ellas 2 creadas por las decisiones, por redactar) | 45 |
| Parámetros o ajustes | 863, de ellos 502 esenciales | 662, de ellos 366 esenciales |
| Propiedades vinculadas | — | 275 |
| Referencias de fondo | 298 | 256 |
| Casillas condicionales (`applicable_if`) | 9 | 104 |

Ejemplo, XRD: 23 ajustes, de ellos 14 esenciales (radiación, geometría, preparación de la muestra, intervalo angular, paso, tiempo de conteo, patrón instrumental, ficha de referencia, ajuste de perfil, método de cuantificación de fases, método de cálculo del tamaño…).

## 4. Cómo se construyeron las plantillas

```mermaid
flowchart TD
  A["Lista de métodos y técnicas<br/>del corpus v1 (500 publicaciones)"] --> B["Redacción por agentes Opus<br/>consigna común, una plantilla por archivo"]
  B --> C["Control automático<br/>fuentes citadas, unidades por nombre, duplicados"]
  C --> D["Verificación de las fuentes<br/>DOI frente a Crossref"]
  D --> E["45 puntos por decidir<br/>+ 6 defectos de la v2"]
  E --> F["Decisiones del autor<br/>2 rondas, 36 puntos, todos validados"]
  F --> G["Aplicación mediante script<br/>plantillas, vocabulario v3, load.py formato 4"]
  G --> H["Prueba de extracción en 50 publicaciones"]
```

1. **Partir del corpus.** Los métodos y técnicas que hay que cubrir son los que la v1 encontró en las 500 publicaciones: ninguna plantilla sin uso.
2. **Redactar con una consigna única** ([`grilles/CONSIGNE.md`](../../grilles/CONSIGNE.md)). Siete agentes Opus (≈ 3,1 M de tokens) redactaron una plantilla por método o técnica: definición, perímetro y frontera con los métodos vecinos, etapas tipo, parámetros justificados, referencias. Regla de la consigna: **ninguna afirmación sin fuente**, y una fuente marcada «por verificar» mientras su DOI no esté controlado.
3. **Controlar mediante script** ([`v2_1/controle_grilles.md`](../v2_1/controle_grilles.md)): 1 538 casillas y 556 referencias leídas. El control encontró 75 nombres con unidades distintas de una plantilla a otra, 22 parámetros sin fuente y 6 referencias nunca citadas.
4. **Verificar las fuentes.** Los DOI citados por los agentes se controlan en Crossref (en las críticas de la v1: 2 DOI corregidos, 1 fuente inventada detectada y su crítica rehecha). Para las plantillas, la verificación se hace desde el equipo del autor (`grilles/verifier_dois.py`), porque Crossref no es accesible desde la nube.
5. **Reunir los desacuerdos.** Los agentes anotaron 45 puntos que no podían zanjar solos (nombres duplicados, fronteras entre métodos, acciones ausentes) en [`grilles/A_TRANCHER.md`](grids/decisions.md), a los que se suman los 6 defectos de la v2.
6. **Decidir.** Cada punto se presentó con un esquema y sus argumentos a favor y en contra, y el autor lo validó o lo devolvió «para revisar». Bastaron dos rondas (14/12/2026): 27 puntos validados en la primera y los 9 restantes revisados y validados en la segunda.
7. **Aplicar sin agente.** Las decisiones se aplican mediante script a las plantillas (`grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py`), al vocabulario (versión 3, 968 entradas) y a los controles (`load.py`, formato 4). Las 50 extracciones v2 existentes deben seguir cargándose después, salvo por los cambios de nombre: es la prueba de no regresión.

<details>
<summary><b>Más detalles: por qué redactan los agentes y por qué no basta</b></summary>

Redactar a mano 88 plantillas justificadas y con fuentes llevaría meses. Un agente que ha leído los manuales y los artículos fundacionales produce en unos minutos una primera versión argumentada. El riesgo es conocido: una fuente verosímil pero inventada, una justificación que dice más que la fuente. De ahí tres salvaguardas: la consigna impone una fuente por parámetro y una marca «por verificar»; un script controla la coherencia entre plantillas (algo que un agente aislado no ve); y ninguna plantilla pasa a «validada» sin relectura humana. La relectura por especialistas externos, a partir de fichas PDF por familia, es el paso siguiente (apartado 8).

</details>

## 5. Los problemas encontrados y su solución

Tres principios resumen las decisiones; los apartados siguientes los detallan.

> 1. **Un nombre = un sentido físico**: misma magnitud, misma unidad.
> 2. **Una plantilla por método cuando la operación es la misma**; las diferencias se tratan con casillas condicionales, no con subplantillas.
> 3. **Lo que se mide en el producto va a los resultados**, nunca a los parámetros de síntesis.

### 5.1 Un mismo nombre para magnitudes distintas

**Problema.** El control automático encontró 75 nombres con unidades divergentes. La mayoría son grafías de una misma magnitud (`rpm` y `tr/min`), pero algunos nombres abarcaban varias magnitudes: `concentration` (molar, másica, %), `centrifuge_speed` (× g y rpm), `deposition_rate` (Å/ciclo y nm/s), `atmosphere` (gas y humedad relativa). A la inversa, `magnification` designaba tanto un objetivo de microscopio (× 50) como un SEM (× 50 000).

**Solución.** Un nombre solo se reutiliza si la magnitud y la unidad son las mismas; si no, tiene su propio nombre. `concentration` pasa a ser `molar_concentration` y `mass_concentration`; `centrifuge_speed` (rpm) y `centrifuge_rcf` (× g); `growth_per_cycle` (ALD) y `deposition_rate`; `relative_humidity` sale de `atmosphere`; `objective_magnification` se distingue de los aumentos del SEM. A la inversa, los ajustes idénticos entre técnicas se fusionan (`flow_rate`, `internal_standard`, `calibration_reference`, `active_area`). Cada nombre tiene una unidad canónica; el extractor copia la unidad del artículo y `load.py` convierte.

<details>
<summary><b>Más detalles: por qué el extractor no convierte él mismo</b></summary>

Se mantiene la regla de la v1 «la cita es la que manda»: el valor almacenado es el de la cita. Si el agente convirtiera 1 400 rpm a × g, necesitaría el radio del rotor, que el artículo casi nunca da: inventaría. Por eso la conversión la hace el código, solo cuando es unívoca, en una columna aparte. Si el artículo no escribe la unidad pero no cabe duda sobre ella («calcined at 550 for 2 h»), el agente la añade con `unit_inferred: true` y una duda; si es ambigua, el valor se queda sin unidad, con una duda.

</details>

### 5.2 «No citado» y «no aplicable» se confundían

**Problema.** Una plantilla de método debe cubrir variantes: una síntesis en flujo segmentado tiene casillas que el flujo continuo no tiene; una XRD sin cálculo de tamaño no tiene constante de Scherrer. Había dos respuestas posibles: multiplicar las subplantillas (PVD, exfoliación, deposición en disolución…), lo que duplicaba cerca del 70 % de las casillas; o conservar una plantilla y marcar algunas casillas como condicionales. Sin un estado «no aplicable», una casilla inútil aparecía como un hueco del artículo.

**Solución.** Una sola plantilla por método o técnica, con un atributo `applicable_if` en las casillas condicionales (p. ej. `scherrer_constant` solo si se da un tamaño de cristalito), y **tres estados** para cada casilla esencial:

```mermaid
flowchart TD
  Q0{"¿Tiene sentido la casilla<br/>para esta ruta o esta medida?"}
  Q0 -- "no (condición no cumplida,<br/>o motivo escrito)" --> SO["no aplicable<br/>not_applicable"]
  Q0 -- oui --> Q1{"¿Da el artículo el valor<br/>(texto, tabla, figura, anexo)?"}
  Q1 -- oui --> V["extraída<br/>valor + cita literal"]
  Q1 -- non --> NC["no citada<br/>not_stated: un hueco real"]
```

Las casillas condicionales de las plantillas de medida se escribieron una a una (104 condiciones). En las extracciones v2 releídas en formato 4, el 54 % de los ajustes de medida ausentes pasan a ser simples «no aplicable»: no eran huecos.

<details>
<summary><b>Más detalles: por qué es indispensable distinguirlos</b></summary>

Los huecos («no citado») serán objeto de estudios posteriores: qué informaciones omiten más los artículos y si se pueden reconstruir a partir de artículos vecinos o de las referencias. Un «no aplicable» contado como hueco falsearía estas estadísticas e incitaría a imputar un valor que no tiene sentido. La pregunta que se plantea al agente es única y decidible: «¿podría el artículo haber dado esta información para esta ruta?». Una condición `applicable_if` no cumplida se declara solo con el nombre de la casilla; cualquier otro «no aplicable» exige un motivo de al menos 15 caracteres, controlado por `load.py`.

</details>

### 5.3 Resultados clasificados como parámetros

**Problema.** Varias plantillas incluían como parámetros de etapa el rendimiento, la carga real de metal, la tasa de intercambio o el crecimiento por ciclo ALD.

**Solución.** Son medidas en el producto, no ajustes elegidos por el químico: pasan a ser **resultados**. La plantilla puede citarlos como «resultado esperado» para guiar al extractor.

<details>
<summary><b>Más detalles: el efecto sobre el vínculo variación → resultado</b></summary>

La base sirve para vincular una variación de síntesis (temperatura, duración, relación molar) con un efecto en el producto. Si el rendimiento fuera un parámetro, una rama que solo difiriera en el rendimiento aparecería como una «variación»: la base confundiría causa y efecto.

</details>

### 5.4 Las mismas etapas copiadas en treinta plantillas

**Problema.** La calcinación, el recocido, el lavado y el secado aparecían en casi todas las plantillas de método, con casillas que divergían de una plantilla a otra.

**Solución.** La calcinación y el recocido finales se describen **únicamente** en la plantilla `thermal_treatment`, añadida a la ruta como segundo método (única excepción: la eliminación de una plantilla estructurante, que sigue en `templating`). Las casillas de las etapas corrientes (lavar, secar, centrifugar, agitar, añadir) las lleva la **acción**, una sola vez, y enriquecidas (velocidad de agitación, velocidad de adición, número de lavados, disolvente de lavado); a la v2 le faltaban estas casillas.

### 5.5 Fronteras difusas entre métodos y entre técnicas

**Problema.** Dos extractores ante el mismo artículo debían elegir la misma plantilla. Sin embargo, varios casos eran indecidibles: Pechini (¿sol-gel o combustión?), MOF cristalizados a temperatura ambiente (¿ensamblaje?), dopado ligero (¿precipitación o coprecipitación?), extractos vegetales, impedancia de electrolito, isoterma de CO2 a 273 K, ATD/DSC clasificadas como «TGA».

**Solución.** Cada frontera se fija con un **criterio observable en el texto**:

| Caso | Plantilla | Criterio |
|---|---|---|
| Un solo catión constituyente, dopante < 5 % at. | `precipitation` | fracción calculada a partir de las cantidades extraídas |
| Dos cationes o más con ≥ 5 % at. | `coprecipitation` | ídem |
| Pechini, vía citrato | `sol_gel`, o `solution_combustion` si el artículo describe una autoignición | palabra «combustion», «flame», «auto-ignition» |
| MOF o COF en disolución, ≤ 40 °C, sin recipiente cerrado | `room_temperature_crystallization` (creada) | temperatura y recipiente |
| Activación con CO2, vapor o aire | `physical_activation` (creada) | agente oxidante gaseoso |
| Extracto biológico como único reductor o estabilizante | `green_synthesis` | si no, el método del verdadero reactivo |
| Isoterma de CO2 a 273 K | `BET` si el objetivo es la porosidad, `vapor_adsorption_test` si es la capacidad | objetivo declarado por el artículo |
| ATG, ATD, DSC | `thermal_analysis` (antes `TGA`, renombrada) | — |

<details>
<summary><b>Más detalles: por qué criterios cifrados en vez de un juicio</b></summary>

Un criterio de juicio («el método principal») da resultados distintos de un agente a otro y de una relectura a otra, lo que hace poco fiables las comparaciones entre rutas. Un umbral (5 % at., 40 °C) o una palabra del texto se pueden verificar. Las plantillas nuevas solo se crean si el corpus las necesita: ninguna plantilla vacía.

</details>

### 5.6 Controles, medidas comunes y ajustes cajón de sastre

**Problemas (defectos 2, 3 y 5 de la v2).** Un control comercial (TiO2 P25, Pt/C) no tenía sitio y sus resultados acababan en el material sintetizado. Una medida descrita una sola vez en la sección «Characterization» se copiaba en cada muestra. Los ajustes cajón de sastre (`measurement_conditions`) guardaban «40 kV, 40 mA, 0,02°, 10–80°» en una sola casilla.

**Soluciones.**
- Ruta `kind: reference` para los controles: proveedor, referencia, pureza, sin etapas, con sus propias medidas y resultados.
- Medidas a nivel del artículo (`article_measurements`) descritas una sola vez; una ruta medida de otro modo recibe una medida que solo indica lo que cambia (`overrides`).
- **Un ajuste = una magnitud**; `load.py` rechaza los nombres genéricos, así como un valor que enumere magnitudes de unidades distintas.
- Cada resultado apunta a la medida que lo produjo (`measured_by`): el vínculo resultado → medida faltaba en la v1.

### 5.7 Los reactivos

**Problema.** En la v2, un reactivo llevaba una sola cita: la pureza y el proveedor, a menudo indicados en otra parte («all chemicals were purchased from Sigma-Aldrich»), se perdían.

**Solución.** La identidad, la cantidad, la pureza y el proveedor son **campos del reactivo**, cada uno con su cita, y no casillas de plantilla. Una frase general vale para todos los reactivos que abarca.

### 5.8 La honestidad de las fuentes

**Problema.** 22 parámetros sin ninguna referencia (4 de ellos esenciales), 37 referencias de libros sin DOI ni URL y «normas» que eran recomendaciones de fabricantes o de sociedades científicas.

**Solución.** Un parámetro sin fuente lo dice (`source: aucune`, visible en la página de la plantilla) en lugar de recibir una aproximada. Se precisan los tipos de referencia: artículo, revisión, libro, norma, recomendación (p. ej. IUPAC), nota técnica (fabricante). Una recomendación trasladada de otro campo (ICTAC para el análisis térmico) se queda en el nivel «recomendado», no «esencial».

<details>
<summary><b>Otras decisiones, más puntuales</b></summary>

- Tamaño obtenido por DRX (Scherrer, Williamson-Hall) = `crystallite_size`, aunque el autor escriba «particle size»: error físico frecuente; distinguirlo añade información.
- Propiedades magnéticas y de EPR nombradas individualmente (`saturation_magnetization`, `coercivity`, `g_factor`…) en lugar de sufijos, que rompían la búsqueda.
- EDS: elementos ligeros (C, N, O, B, F) marcados automáticamente como semicuantitativos (ISO 22309); una EDS se vincula a su medida SEM o TEM en lugar de copiar sus ajustes.
- Nuevas acciones `reduce`, `intercalate`, `plasma_treat`, pedidas de forma independiente por varias plantillas; no hay acción `laser_ablate`, que duplicaría el método `laser_ablation`.
- Un ajuste legible en una figura se extrae (con el número de la figura); nunca es «no citado».
- Un único `reactor_type` (valores controlados) y un `vessel_material` aparte.
- El grado de llenado de una jarra de molienda (`jar_fill_fraction`) se distingue del de un autoclave (`fill_fraction`): efectos físicos opuestos.

El texto completo de las decisiones propuestas y después validadas, con sus justificaciones, está en [`v2_1/decisions_proposees.md`](../v2_1/decisions_proposees.md).

</details>

## 6. La extracción v2.1: cómo se rellena una plantilla

Las plantillas son demasiado largas para entregarlas enteras a cada agente (88 plantillas). El procedimiento validado (consigna [`methodologie/RUNBOOK_V2_1.md`](../../methodologie/RUNBOOK_V2_1.md)) hace que el agente elija las plantillas tras la lectura y después le entrega solo las casillas útiles:

```mermaid
sequenceDiagram
  participant A as Agent d'extraction
  participant F as grille_fiche.py
  participant L as load.py check
  A->>A: lit l'article en entier, inventaire des échantillons
  A->>F: index court des 43 méthodes et 45 techniques
  A->>A: choisit méthodes et techniques, écrit un brouillon<br/>(ce que dit l'article, sans chercher à remplir)
  A->>F: fiche de grille pour SES méthodes et techniques
  F-->>A: cases essentielles, définitions, conditions
  A->>L: contrôle
  L-->>A: cases manquantes, une par une
  A->>A: chaque case : extraite, non citée ou sans objet
  A->>L: jusqu'à 0 erreur
```

<details>
<summary><b>Más detalles: por qué un borrador antes de la plantilla</b></summary>

Dar la plantilla antes de la lectura empuja a «rellenar casillas»: el agente busca un valor para cada línea y corre el riesgo de forzarlo. Escribir primero lo que dice el artículo y confrontar después el borrador con la plantilla mantiene la fidelidad al texto y convierte la plantilla en una herramienta para verificar la completitud. Además, `load.py` avisa si una palabra significativa de las secciones experimentales (autoclave, calcined, XPS, BET…) no tiene plantilla elegida.

</details>

## 7. Cómo se verifica que funciona

La prueba retoma **las 50 publicaciones de la v2** (sorteadas por familia de materiales) para comparar v1, v2 y v2.1 sobre los mismos artículos:

1. Extracción v2.1 de las 50 publicaciones (Sonnet, esfuerzo `high`, 3 agentes en paralelo).
2. Crítica de fidelidad independiente en 15 de ellas y luego corrección.
3. **Tasa de corrección**: diferencia entre la versión extraída y la versión corregida, desglosada por tipo (valor, cita, asignación, estado de casilla). Es la medida de calidad de la primera pasada.

**Resultados (15–16/12/2026, [informe completo](../v2_1/rapport_test_v2_1.md)).**

| | v1 (4 pasadas) | v2 | v2.1 |
|---|---|---|---|
| Extracciones sin errores en el control | 500/500 | 50/50 | 50/50 |
| Valores falsos por publicación (crítica de fidelidad) | 0,07 (1 en las mismas 15 publicaciones) | 0,2 (10 publicaciones) | 0,27 (4 en 15) |
| Parámetros de síntesis extraídos (50 publicaciones) | — | 1 350 | 1 736 |
| Casillas «no aplicable» declaradas | — | 0 | 1 288 |
| Tokens por publicación, extracción (mediana) | 640 k | 233 k | 206 k |

- **El formato aguanta.** Los 4 valores falsos encontrados en 15 publicaciones no son números mal copiados: dos fuentes de método mal clasificadas, una longitud de onda de excitación tomada por un pico de absorción y una frase del artículo contradicha por su propia figura.
- **Las plantillas se rellenan.** Cada casilla tiene un estado. Las casillas «no citadas» siguen siendo mayoría porque los artículos no dan esos ajustes: es exactamente el hueco que las plantillas deben mostrar. Las críticas solo encontraron 11 casillas marcadas indebidamente como «no citadas» entre varios cientos releídas.
- **Tasa de corrección: 14,8 %** de los elementos cambiados por el corrector (4 562 controlados), sobre todo adiciones (501). Las verdaderas correcciones, modificaciones y supresiones, son del 3,8 %, sobre todo reasignaciones de resultados a la ruta o a la medida correcta.
- **Coste**: 0,54 M de tokens por publicación con crítica y corrección, frente a 0,64 M de la v1 sin crítica científica.

<details>
<summary><b>Más detalles: lo que sacó a la luz la prueba</b></summary>

1. **Demasiados «no aplicable» con motivo libre** (28 %, objetivo < 10 %): tres plantillas de medida demasiado amplias (`biological_test`, `electrochemistry`, `calculation`) y casillas de método puestas en etapas donde no tienen sentido. Corrección: condiciones «aplicable si» adicionales y casillas de método asignadas a una sola etapa.
2. **Menos series leídas en figuras** en 4 publicaciones (506 de los 1 018 resultados de menos respecto a la v2). Corrección: regla explícita de lectura punto por punto de una figura cuya serie no está escrita en ninguna otra parte.
3. **Carencias del formato**: no hay un campo de condiciones en un resultado (dosis, pH, régimen); los ajustes compuestos habituales (temperatura + duración de desgasificación) se ven entorpecidos por «un ajuste = una magnitud»; no hay sitio para los resultados de validación de método; `overrides` no es transitivo.
4. **Control por añadir** en `load.py`: una casilla «no citado» cuando la misma magnitud está extraída en otra parte de la ruta.

Lo que funciona: la ficha de plantillas por artículo (el agente lee ≈ 14 KB en lugar de 106 KB de vocabulario), las medidas comunes a nivel del artículo, la advertencia «palabra clave sin plantilla» y unas dudas que ya señalaban la mayoría de las observaciones de las críticas.

</details>

## 8. Lo que queda abierto

- **Validación externa.** Las plantillas están «propuestas». Hay fichas PDF por familia listas para que las relean especialistas de cada método y técnica.
- **Fuentes de las plantillas.** Los DOI de las 554 referencias todavía deben verificarse en Crossref desde el equipo del autor.
- **Correcciones surgidas de la prueba** (apartado 7) antes de generalizar a las 500 publicaciones: condiciones adicionales en las plantillas demasiado amplias, lectura de las figuras, control de «no citado» frente a valor extraído; después, una decisión sobre las carencias del formato (primero un campo `conditions` en los resultados).
- **El grafo.** La estructura objetivo de la base es un grafo por publicación (entradas, etapas, muestras, medidas y propiedades, unidas por aristas tipadas), preparado en una rama aparte; se conectará al formato v2.1 cuando este quede fijado.

## 9. Dónde encontrar cada pieza

| Pieza | Ruta del archivo |
|---|---|
| Plantillas (páginas legibles y JSON) | [`grilles/README.md`](grids/README.md), `grilles/methodes/`, `grilles/mesures/` |
| Consigna de redacción de las plantillas | [`grilles/CONSIGNE.md`](../../grilles/CONSIGNE.md) |
| Puntos por decidir y decisiones | [`grilles/A_TRANCHER.md`](grids/decisions.md), [`v2_1/decisions_proposees.md`](../v2_1/decisions_proposees.md) |
| Control automático de las plantillas | [`v2_1/controle_grilles.md`](../v2_1/controle_grilles.md) |
| Aplicación de las decisiones | `grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py` |
| Vocabulario controlado (versión 3) | `vocabulaire/vocabulaire.json`, `vocab.py` |
| Consigna de extracción v2.1 | [`methodologie/RUNBOOK_V2_1.md`](../../methodologie/RUNBOOK_V2_1.md) |
| Controles del formato 4 | `load.py` |
| Prueba de la v2.1 | [`v2_1/rapport_test_v2_1.md`](../v2_1/rapport_test_v2_1.md) |
| Evaluación de la v2 | [`audits/v2/rapport.md`](../../audits/v2/rapport.md) |
| Metodología de la v1 | [`README.fr.md`](../../README.es.md) |
