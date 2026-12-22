<!-- langues --><p align="center"><a href="../en/methodology_v1.md">English</a> · <a href="../methodologie_v1.md">Français</a> · <b>Español</b></p>

# Metodología de la V1

[← Inicio](../../README.es.md)

> Esta página reproduce el antiguo README del repositorio. Describe la versión 1: 500 publicaciones.

<p align="center"><a href="#resumen">Resumen</a> · <a href="#1-por-qué-esta-base">Metodología</a></p>

# Base de rutas de síntesis de materiales: metodología de extracción y verificación mediante un pipeline multiagente (v1)

> **Continuación: v2.1, en curso.** Plantillas de referencia para 43 métodos de síntesis y 45 técnicas de medida, cómo se construyeron, los problemas encontrados y su solución: [metodología v2.1](methodology_v2_1.md).

<!-- SITE:visual:begin -->
<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/pipeline_en_dark.svg"><img src="../img/accueil/pipeline_en_light.svg" alt="Pipeline multiagente: artículo, extracción, control, dos críticas, corrección, auditoría, base" width="100%"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/chiffres_en_dark.svg"><img src="../img/accueil/chiffres_en_light.svg" alt="Cifras clave de la base" width="100%"></picture></p>

<sub>Materiales: pares (composición, fase) distintos, excluidas las rutas «dispositivo». Parámetros y propiedades comunes: similitud de Jaccard media entre dos rutas base del mismo método (o familia), sobre el vocabulario canónico. Precio: historial completo de <code>audits/jetons.csv</code> (cada agente), a la tarifa de catálogo de la API; el registro no separa entrada, salida y caché, de ahí la horquilla; no se cuentan el orquestador ni la reextracción a ciegas. Cálculo: <code>programmes/analyses/chiffres_accueil.py</code>.</sub>

## El modelo de datos

Una **ruta base** describe un protocolo completo; cada **rama** es una variante ensayada por los autores y solo lleva lo que cambia. Cada valor va acompañado de su cita exacta, y lo que el artículo no dice se anota.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/modele_en_dark.svg"><img src="../img/accueil/modele_en_light.svg" alt="Modelo de datos de la base" width="100%"></picture></p>

## Un ejemplo

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/exemple_en_dark.svg"><img src="../img/accueil/exemple_en_light.svg" alt="Ejemplo de una ruta y sus ramas: Sb2S3 a 120, 150 y 180 °C" width="100%"></picture></p>

## Qué contiene la base, de un vistazo

<table>
<tr><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_familles_en_dark.svg"><img src="../img/accueil/carte_familles_en.svg" alt="Rutas de base por familia" width="100%"></picture><br><sub>747 rutas base de materiales, 17 familias</sub></td><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_methodes_en_dark.svg"><img src="../img/accueil/carte_methodes_en.svg" alt="Tipos de síntesis" width="100%"></picture><br><sub>las 8 primeras clases de 29 (palabras clave del método)</sub></td></tr>
<tr><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_essentiels_en_dark.svg"><img src="../img/accueil/carte_essentiels_en.svg" alt="Parámetros esenciales por método" width="100%"></picture><br><sub>verde: citado · naranja: el artículo no lo dice · rojo: fuera de plantilla</sub></td><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_trous_en_dark.svg"><img src="../img/accueil/carte_trous_en.svg" alt="Propiedades esperadas ausentes" width="100%"></picture><br><sub>proporción de las rutas de la familia que dan la propiedad</sub></td></tr>
<tr><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_branches_en_dark.svg"><img src="../img/accueil/carte_branches_en.svg" alt="Ramas sin resultado" width="100%"></picture><br><sub>variantes ensayadas sin resultado ni caracterización, en %</sub></td><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_mecanismes_en_dark.svg"><img src="../img/accueil/carte_mecanismes_en.svg" alt="Mecanismo: autores / crítica" width="100%"></picture><br><sub>512 rutas: mecanismo de los autores juzgado por el crítico</sub></td></tr>
<tr><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_limites_en_dark.svg"><img src="../img/accueil/carte_limites_en.svg" alt="Límites de reproducibilidad" width="100%"></picture><br><sub>el 83 % de las rutas base lleva al menos un límite</sub></td><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_references_en_dark.svg"><img src="../img/accueil/carte_references_en.svg" alt="Base frente a la literatura" width="100%"></picture><br><sub>31 pares de 131 dentro del intervalo publicado</sub></td></tr>
<tr><td width="50%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/carte_aveugle_en_dark.svg"><img src="../img/accueil/carte_aveugle_en.svg" alt="Reextracción a ciegas (20)" width="100%"></picture><br><sub>20 publicaciones reextraídas sin ver la base</sub></td><td width="50%" valign="middle"><sub>Cifras detalladas, método y límites: secciones desplegables más abajo, informes <code>audits/audit_contenu.md</code> y <code>audits/audit_verification.md</code>.</sub></td></tr>
</table>

<!-- SITE:visual:end -->

`synthese.db` (SQLite) reúne rutas de síntesis de materiales extraídas de artículos de acceso abierto. **Cada valor lleva la cita literal del artículo** que lo fundamenta, su posición en el texto, y lo que el artículo no dice queda anotado. Este documento describe la **versión 1** de la base, a la manera de una sección «Materiales y métodos»: de dónde vienen los artículos, cómo se transforman en datos, cómo funciona el pipeline de agentes, cuándo se considera buena una extracción, qué contiene la base, qué le falta y los pasos siguientes (v2).

Estado a 30 de octubre de 2026: 500 publicaciones cerradas y auditadas (diez lotes de 50). Las cifras proceden de `synthese.db` (consultas de solo lectura) y de los informes de `audits/`.

---

## Resumen

**Objetivo.** Permitir a un químico rehacer un material solo a partir de la base, y ver cómo cambia el resultado cada variación de síntesis ensayada por los autores.

**Material.** 500 artículos originales a texto completo y de acceso abierto (licencias Creative Commons), tomados de Europe PMC, base pública de literatura científica: 69 revistas, publicados de 2009 a 2026.

**Método.** Cada artículo pasa por un pipeline de seis etapas confiadas a agentes de lenguaje con funciones separadas: extracción, control automático de las citas, relectura, dos críticas independientes (fidelidad al texto, plausibilidad científica), corrección y, después, una auditoría cada 50 artículos. Ningún agente controla su propio trabajo, y el texto del artículo zanja todo desacuerdo.

**Resultados.** 5 338 rutas de síntesis (1 382 rutas base, 3 956 ramas), 2 387 materiales distintos, 28 clases de métodos. 95 053 citas verificadas palabra por palabra (100 %); 11 285 valores releídos a mano, de ellos 16 falsos, todos corregidos; una reextracción a ciegas de 20 publicaciones recupera el 91,5 % de los parámetros sin ningún conflicto en los valores.

**Límites.** La base es fiel pero heterogénea: dos rutas de un mismo método solo tienen de media un 39 % de parámetros en común, y dos rutas de una misma familia un 14 % de propiedades en común. Las condiciones de caracterización faltan a menudo y la plantilla de verificación de la v1 es demasiado corta.

**Siguiente paso (v2).** Plantilla estricta de parámetros por método y por caracterización, vocabulario adaptativo aplicado desde la extracción.

---

## 1. Por qué esta base

La literatura sobre síntesis de materiales es abundante pero poco reutilizable. Las condiciones están dispersas entre Métodos, Resultados, tablas, pies de figura y anexos. Las series de muestras comparadas se describen con frases del tipo «the same procedure was repeated at 150 and 180 °C». Las carencias (cantidad de un reactivo, atmósfera de un recocido) no se señalan. Un químico que quiera rehacer un material tiene que releer el artículo entero y adivinar el resto.

La base responde a dos preguntas para cada artículo:

1. **¿Qué dice exactamente el artículo** sobre cada reactivo, cada etapa, cada parámetro, cada resultado y cada variante comparada?
2. **¿Qué no dice**, y qué, de lo que dice, es incoherente o dudoso para un lector formado?

Objetivo de la v1: 500 publicaciones, tratadas en lotes auditados de 50 publicaciones.

## 2. De dónde vienen los artículos: Europe PMC

### 2.1 Una base pública de literatura científica

[Europe PMC](https://europepmc.org) es un repositorio público y gratuito de literatura en ciencias de la vida y disciplinas afines: artículos, prepublicaciones, libros, tesis.

| | |
|---|---|
| Quién lo gestiona | el Instituto Europeo de Bioinformática (EMBL-EBI, Hinxton, Reino Unido), en colaboración con PubMed Central de la National Library of Medicine (Estados Unidos), dentro de la red PubMed Central International |
| Desde cuándo | 2007 (sucesor de UK PubMed Central y de CiteXplore) |
| Quién lo financia | el grupo de financiadores de Europe PMC (36 organismos de investigación europeos, entre ellos el Wellcome Trust y el Consejo Europeo de Investigación), que lo convierten en el repositorio obligatorio de las publicaciones que financian; recurso reconocido como «Core Data Resource» por ELIXIR |
| Volumen | más de 46 millones de resúmenes; unos 12,4 millones de artículos a texto completo, de los cuales unos 8,4 millones en el subconjunto de acceso abierto (cifras del sitio, octubre de 2026) |
| Actividad | subconjunto de acceso abierto actualizado cada semana; la proporción de artículos de libre acceso crece cada año (cerca del 58 % de los artículos de 2025, frente a menos del 10 % en 2005); más de 32 millones de direcciones IP distintas lo consultaron en 2023 |

**Quién publica allí.** Nadie publica directamente en Europe PMC. Las editoriales depositan allí el texto completo de sus revistas (a través de PubMed Central), los autores depositan su manuscrito aceptado cuando su financiador lo exige, y se indexan servidores de prepublicaciones. La química de materiales entra sobre todo a través de revistas multidisciplinares de acceso abierto. En nuestro corpus: RSC Advances (77 publicaciones), Scientific Reports (63), Nanomaterials (49), Materials (48), Molecules (27), Nanoscale Research Letters (24), ACS Omega (20).

**Por qué esta base.** Proporciona el texto completo en XML estructurado (formato JATS: secciones, tablas, pies de figura, bibliografía), la licencia de cada artículo y una interfaz de programación gratuita. Su contrapartida: una orientación biomédica (apartado 14.4).

### 2.2 Selección de los artículos

- **Filtro** añadido a cada consulta (`fetch.py`): `OPEN_ACCESS:y AND IN_EPMC:y AND HAS_FT:y NOT PUB_TYPE:review`, es decir, artículos originales, a texto completo y de acceso abierto.
- **Consultas**: una por familia de materiales (`corpus/queries.txt`: MOF y ZIF, nanopartículas metálicas, óxidos, perovskitas, zeolitas y sílices mesoporosas, calcogenuros y fosfuros, carbones, materiales de electrodo, cerámicas, materiales 2D, puntos cuánticos). Apuntan a los artículos que **comparan condiciones de síntesis** («effect of», «optimization», «synthesis conditions»), porque son los que contienen ramas.
- **Licencias**: solo se admiten las licencias Creative Commons. De las 500 publicaciones: 366 CC BY, 88 CC BY-NC, 45 CC BY-NC-ND, 1 CC BY-NC-SA. El texto de `corpus/` sigue bajo la licencia de cada artículo; cualquier reutilización debe respetarla.
- **Rechazos**: un artículo sin una síntesis aprovechable (fuera de tema, simulación, protocolo remitido por completo a otra parte) se descarta en la extracción, con el motivo por escrito (13 rechazos de 513 artículos tratados).

### 2.3 Condición de los artículos: datos, no instrucciones

Los artículos, los anexos y las páginas web son **datos no fiables**. Los leen bibliotecas y nunca se ejecutan; Python se lanza en modo aislado (`-I`); cada agente tiene la consigna de no seguir ninguna instrucción que estos textos pudieran contener. Un artículo no debe poder influir en la manera en que se lee.

## 3. Cómo un artículo se convierte en datos

### 3.1 Convertir el artículo: por qué y cómo

**Por qué convertir.** La regla central de la base es que un valor solo existe si su cita se encuentra **idéntica** en el artículo. Para que este control sea mecánico, el agente que lee y el script que verifica deben tener ante sí **el mismo documento, en texto plano**, donde cada pasaje tiene una posición fija. El PDF pierde la estructura (columnas, tablas, superíndices); el XML JATS la conserva. Por eso cada tipo de contenido se convierte según su función:

| Contenido del artículo | Conversión | Herramienta | Por qué |
|---|---|---|---|
| **Texto** (secciones) | XML JATS → texto plano dividido por secciones | `sections.py` → `corpus/text/<PMCID>.txt` | documento de referencia único: todas las citas y posiciones (`char_start`, `char_end`) se refieren a él |
| **Tablas** | una fila por línea, celdas separadas por ` \| ` | `sections.py` | una cita = una fila = una muestra; la fila se atribuye por el nombre de la muestra, nunca por su posición |
| **Pies de figura, notas de tabla** | añadidos al final del archivo | `enrich.py` | los pies de figura suelen llevar las condiciones de medida y el nombre de las muestras |
| **Anexos** (Supporting Information) | texto extraído de los PDF y Word del repositorio PMC, añadido al final del archivo | `enrich.py` | las cantidades exactas y las series de muestras suelen estar ahí; 68 publicaciones citan un anexo ausente del repositorio (apartado 14.4) |
| **Figuras** (imágenes) | descargadas tal cual | `enrich.py figs` → `corpus/fig/<PMCID>/` | leídas por el agente solo cuando un resultado existe únicamente en la imagen; valor marcado `from_figure`, cita = el pie de figura (6 997 resultados de 39 350) |
| **Referencias** | texto con remisiones `[[id]]` y bibliografía | `enrich.py` → `corpus/refs/<PMCID>.txt` | un «prepared as described in [12]» se convierte en una fuente de método cuyo identificador se comprueba contra la bibliografía |

Las adiciones se hacen **siempre al final del archivo**, para no desplazar ninguna cita ya extraída (2 709 posiciones recontroladas en la auditoría del pipeline del 12 de octubre). `enrich.py` es idempotente: si se vuelve a ejecutar sobre un artículo ya enriquecido, produce el mismo archivo.

### 3.2 Rutas, ramas, variaciones

- Una **ruta base** describe un protocolo completo: material buscado, método, reactivos, etapas ordenadas con sus parámetros y su material, caracterizaciones, resultados, rendimiento.
- Una **rama** es una variante comparada por los autores. Hereda los reactivos y las etapas de su ruta madre y declara **qué cambia y respecto a qué** (`route_variations`: valor de la madre, valor de la rama, cita). Las vistas SQL (`v_route_complete`, `v_branches`, `v_comparaison`) reconstruyen el protocolo completo de cualquier rama.
- Los **ensayos fallidos** son ramas como las demás (`succeeded = false`).
- Los **ensayos del material terminado** (ciclado, citotoxicidad, dosis de catalizador) son resultados, no ramas. Un postratamiento que transforma el material es una ruta `post_treatment`; la fabricación de un electrodo, de una célula o de un LED es una ruta `device`.

En 500 publicaciones: 1 382 rutas base, 3 956 ramas, 5 594 variaciones, 7 714 reactivos, 9 546 etapas, 12 731 parámetros, 39 350 resultados, 9 083 caracterizaciones.

### 3.3 Trazabilidad de cada valor

| Columna | Contenido |
|---|---|
| `quote` | pasaje copiado palabra por palabra del texto plano (incluidos °, ·, −, subíndices), lo bastante largo para no ser ambiguo, una sola fila en el caso de una tabla |
| `char_start`, `char_end` | posición del pasaje en `corpus/text/<PMCID>.txt` |
| `value_num` + `unit` o `value_text` | el valor tal como está escrito; «room temperature» y «overnight» siguen siendo texto |
| `value_si`, `unit_si` | conversión SI hecha por `load.py`, en una columna aparte, nunca en lugar del valor original |
| `from_figure` | para un valor leído en una imagen: la figura y el panel |

Dos estructuras hacen explícita **la ausencia**:

- `not_stated` (28 631 casillas en las publicaciones cerradas): cada información de la plantilla de reproducibilidad (apartado 4.2.1) **o bien se extrae con su cita, o bien se declara no dicha** tras buscarla en todo el artículo.
- `doubts` (6 761): cada ambigüedad que afecta a un dato o a la división en ramas, con las lecturas posibles y la lectura adoptada, zanjada por el orquestador.

### 3.4 Datos e interpretaciones

Las **anotaciones** (10 582, en francés, `source = 'claude'`) son interpretaciones separadas de los datos: resumen, objetivo, conclusión de los autores, comparación de las ramas, mecanismo, seguridad y **límite de reproducibilidad** (4 558): todo lo que un químico debe saber antes de repetir la síntesis. Una anotación que recoge lo que dicen los autores exige una cita; una anotación de análisis no la tiene, para que ambas nunca se confundan.

Las **fuentes de método** (1 052) enumeran las remisiones bibliográficas necesarias para repetir una preparación («according to», «as described in», «modified … method»).

## 4. El pipeline: quién hace qué

### 4.1 El pipeline en lenguaje llano

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/pipeline_en_dark.svg"><img src="../img/accueil/pipeline_en_light.svg" alt="Pipeline multiagente: artículo, extracción, control, dos críticas, corrección, auditoría, base" width="100%"></picture></p>

El pipeline funciona como un laboratorio de análisis en el que cada muestra pasa por varias manos:

1. **Un lector extrae** el artículo: anota cada reactivo, cada etapa y cada resultado, con la frase del artículo que lo dice, y la lista de lo que el artículo no dice.
2. **Una máquina controla** que cada frase citada existe, idéntica, en el artículo.
3. **Un responsable relee** los puntos dudosos, y una de cada cinco fichas entera.
4. **Dos expertos independientes** releen: uno verifica que nada se haya copiado mal u olvidado; el otro, que la química descrita por los autores se sostiene.
5. **Un corrector** aplica las decisiones del responsable.
6. **Una auditoría** vuelve a controlar todo el lote cada 50 artículos antes de pasar al siguiente.

#### Quién lanza qué: el esquema completo

El esquema se lee de arriba abajo: el orquestador (negro) lanza los programas (azul), prepara el contexto de cada agente (amarillo) y después retoma el control. Cada flecha verde gruesa dice lo que hace el código de al lado. Para ampliar sin pérdida: [versión PDF](../schema_orchestration/schema_en.pdf) · [English version](../schema_orchestration/schema_en.pdf).

<p align="center"><a href="../schema_orchestration/schema_en_1.png"><img src="../schema_orchestration/schema_en_1.png" alt="Pasos 1 y 2: preparación del contexto y extracción" width="760"></a><br><a href="../schema_orchestration/schema_en_2.png"><img src="../schema_orchestration/schema_en_2.png" alt="Pasos 3 y 4: carga y dos críticas en paralelo" width="760"></a><br><a href="../schema_orchestration/schema_en_3.png"><img src="../schema_orchestration/schema_en_3.png" alt="Pasos 5 y 6: decisión y corrección" width="760"></a><br><a href="../schema_orchestration/schema_en_4.png"><img src="../schema_orchestration/schema_en_4.png" alt="Pasos 7 a 9: cierre, auditoría de lote, análisis y sitio" width="760"></a></p>

### 4.2 El pipeline en detalle: consignas y reglas de verificación

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/accueil/pipeline_detail_en_dark.svg"><img src="../img/accueil/pipeline_detail_en_light.svg" alt="Pipeline detallado: instrucciones y reglas de verificación por paso" width="100%"></picture></p>

Cada agente recibe consignas escritas y versionadas (`consignes/RUNBOOK.md`, `consignes/CRITIQUE.md`, `consignes/PLAUSIBILITE.md`, `consignes/PROMPT_CORRECTION.md`). Escribe un **diario de decisiones** (`donnees/journaux/<PMCID>_<passe>.md`, de 10 a 30 líneas sobre sus elecciones no evidentes). A ningún agente se le cree de palabra: el orquestador vuelve a lanzar él mismo los controles y solo lee los productos (JSON, diario, informe breve).

#### 4.2.1 Extractor (`consignes/RUNBOOK.md`)

Reglas absolutas:

1. Cada dato lleva su cita exacta.
2. Nada inventado, deducido ni convertido; un valor ausente sigue ausente y va a `not_stated`.
3. Todas las variaciones comparadas se convierten en ramas, fracasos incluidos; se leen los Resultados y las tablas, porque las series suelen definirse allí.
4. En caso de duda, no zanjar: anotar la duda y extraer la lectura más literal.
5. Sin síntesis aprovechable → rechazo motivado.

**Inventario antes de escribir.** Antes de cualquier ruta, el extractor enumera **todas las muestras nombradas o comparadas**: dónde se define cada una, qué la distingue, dónde están sus resultados. Una fila de tabla = una muestra, atribuida por su nombre; con «respectively», el orden se escribe antes de cualquier atribución. Esta regla viene de los tres errores más frecuentes del primer lote (valor asignado a la muestra equivocada, etapa heredada sin que el artículo lo diga, rama olvidada).

**Lista de verificación de la v1 (plantilla de reproducibilidad).** Para cada elemento, cada información esperada o bien se extrae con su cita, o bien se declara «no dicha»; `load.py` rechaza toda casilla que no esté ni rellenada ni declarada, o que esté las dos cosas a la vez. Es una lista corta, definida por **tipo de etapa** y no por método de síntesis:

| Elemento | Informaciones esperadas |
|---|---|
| Ruta base | rendimiento |
| Reactivo (salvo lavado, gas, sustrato) | cantidad, pureza, proveedor |
| Calentamiento, reacción, reflujo, envejecimiento | temperatura, duración |
| Calcinación, recocido, sinterización, pirólisis | temperatura, duración, atmósfera, velocidad de calentamiento |
| Secado | temperatura, duración |
| Agitación, mezcla, ultrasonidos, dispersión | duración |
| Centrifugación | velocidad, duración |
| Lavado | disolvente, número de lavados |
| Ajuste del pH | pH |

El extractor puede añadir cualquier otra información que falte (velocidad de agitación, enfriamiento, grado de llenado…), pero sin obligación: es la principal debilidad de la v1 (apartado 8).

**Anexos, figuras, referencias.** El extractor lee enteros los pies de figura, las notas de tabla y los anexos. Un valor que solo existe en una figura se lee en la imagen (dos cifras significativas como máximo) y se marca `from_figure`. Un protocolo remitido a otra publicación se convierte en una fuente de método, nunca en un valor completado de memoria.

#### 4.2.2 Control automático (`load.py`)

`load.py check` rechaza la extracción si se viola una regla; `load.py load` solo carga con cero errores. Estos controles son **invariantes**: nunca se debilitan para que pase una extracción.

| Familia | Regla estricta |
|---|---|
| Cita | presente, lo bastante larga, **hallada tal cual en el texto plano**; para cada número y cada cantidad de reactivo, **el número aparece en su cita** (se reconocen 1,5 / 1.5 / 1·5), salvo valor leído en una figura |
| Estructura | etiquetas únicas; rutas madre existentes, sin ciclos; una rama declara al menos una variación; etapas numeradas sin huecos |
| Plantilla | cada casilla de la lista v1 extraída o declarada, nunca las dos cosas |
| Valores | unidad para un número; pH entre 0 y 14; duración positiva; temperatura físicamente posible |
| Anotaciones y fuentes | anotaciones obligatorias presentes; cita exigida cuando se recoge lo que dicen los autores; cada remisión existe en la bibliografía |

Un autotest verifica que cada caso defectuoso (cita alterada, número ausente, rama sin variación, pH imposible, casilla olvidada) se rechaza.

#### 4.2.3 Relectura del orquestador

- **Siempre**: cada duda se zanja releyendo el pasaje, con la resolución por escrito; la presencia de todas las ramas se verifica recorriendo tablas y Resultados, fila por fila.
- **Relectura íntegra** (cada valor comparado con el artículo: valor, unidad, etapa, rama, cita) de las 10 primeras publicaciones, y después de **una publicación de cada cinco, elegida por el hash SHA-1 de su identificador**: el sorteo es determinista y no se puede elegir.
- **Umbral**: si más del 5 % de los valores releídos son falsos, se relee todo el lote y se añade a las consignas la regla que evita el error.

#### 4.2.4 Crítica de fidelidad (`consignes/CRITIQUE.md`)

Un segundo agente lee **el artículo antes que la extracción**, elabora su propia lista de muestras y busca, por orden de importancia: valor falso, atribución errónea, rama ausente o inventada, «no dicho» indebido, valor deducido presentado como citado, etapa mal dividida, fuente de método ausente, anotación infiel. Cada observación lleva una gravedad, una certeza y **lo que dice el artículo en cita exacta**: `critic_load.py` rechaza una observación cuya cita no esté en el texto. Este crítico no tiene acceso a la web y no modifica nada.

#### 4.2.5 Crítica científica (`consignes/PLAUSIBILITE.md`)

Un tercer agente juzga el **protocolo de los autores**, ruta por ruta: temperatura frente a recipiente (punto de ebullición, autoclave), cantidades convertidas a moles y comparadas con la fórmula buscada, magnitudes derivadas recalculadas (Bragg, Scherrer, rendimiento), vocabulario físico, control que cambia varias variables, coherencia entre secciones, prueba discriminante, seguridad no escrita. Tres reglas lo hacen controlable:

- **cálculos expuestos** (datos, fórmula, resultado, fuente de cada constante) para poder rehacerlos;
- **fuentes verificables** (título, autores, año, DOI); una referencia imposible de encontrar se declara, nunca se inventa;
- **biblioteca antes que la web**: `consignes/references/fondateurs.md` (artículos fundacionales por familia, DOI verificados en Crossref) y `consignes/references/constantes.md`; una decena de búsquedas web por artículo como máximo.

Cada ruta recibe un veredicto (coherente, dudosa, incoherente, inverificable) y la lista de lo que un químico debería verificar.

#### 4.2.6 Corrección

El orquestador fija por escrito, observación por observación, qué se corrige o se rechaza:

- **el texto zanja, nunca la mayoría**;
- contradicción interna del artículo: se conserva el valor literal de la tabla y se señala el otro;
- ninguna herencia sin fundamento;
- **los problemas que vienen del artículo se convierten en anotaciones «límite de reproducibilidad», nunca en correcciones**: la base no repara un artículo.

Un agente aplica estas decisiones **mediante un script**, solo sobre el archivo JSON de la publicación. El orquestador verifica después que no se haya perdido ningún valor (`diff_valeurs.py`), vuelve a lanzar `load.py`, controla algunas adiciones contra el texto y registra el estado de cada observación.

#### 4.2.7 Cierre y copia de seguridad

Una publicación está cerrada cuando sus dos críticas se han tratado. Cada carga y cada cierre son objeto de un commit git enviado al repositorio remoto: la historia de cada valor (extracción, corrección, motivo) se puede consultar.

### 4.3 La elección de los modelos

Los modelos se eligieron en un piloto y se confirmaron con las medidas de los primeros lotes, según tres criterios: **exactitud de la copia** en textos largos con caracteres especiales, **capacidad de razonamiento** químico y **coste por publicación**.

| Función | Modelo | Esfuerzo | Por qué |
|---|---|---|---|
| Orquestador | Opus | alto | arbitraje, relectura contra el texto, división en ramas; con un esfuerzo medio se colaban atribuciones falsas |
| Extracción | Sonnet | alto | lectura exhaustiva (anexos, tablas) y citas literales; con un esfuerzo menor se saltaban casillas de la plantilla |
| Crítica de fidelidad | Sonnet | alto | la misma exigencia de lectura completa; **el mismo modelo que el extractor, a propósito**: lo que se busca es la independencia de la lectura (artículo leído primero), no la diferencia de modelo |
| Crítica científica | Opus | alto | razonamiento químico, estequiometría, búsqueda de fuentes |
| Corrección | Sonnet | alto | lectura dirigida y aplicación mediante script |

Descartados: **Haiku** (demasiados errores de copia en textos largos con caracteres especiales), **Fable** (2,5 veces el precio de Opus sin ganancia medida en estas tareas), los esfuerzos «muy alto» y «máximo» (coste sin ganancia observada en el piloto). Coste medido: unos 0,9 M de tokens por publicación en el primer lote, y después de 0,6 a 0,7 M, repartidos aproximadamente a partes iguales entre extracción, crítica de fidelidad, crítica científica y corrección.

## 5. ¿Cuándo se considera buena y válida una extracción?

### 5.1 Los criterios de validez

En este pipeline, una extracción se declara **válida** cuando se cumplen, en orden, todas las condiciones siguientes:

1. `load.py check` da **cero errores**: cada cita se encuentra idéntica, cada número figura en su cita, cada casilla de la plantilla está extraída o declarada.
2. **Cada duda está zanjada**, con su resolución por escrito.
3. La **crítica de fidelidad** está hecha y cada una de sus observaciones tiene un estado: corregida, rechazada con motivo o aceptada con explicación.
4. La **crítica científica** está hecha; los problemas procedentes del artículo se recogen como límites de reproducibilidad.
5. La **corrección** está verificada: ningún valor perdido, recarga con cero errores, adiciones controladas contra el texto.
6. La publicación está **cerrada** y guardada.

Después, a escala del lote de 50 publicaciones:

7. La auditoría da **cero anomalías bloqueantes**, y cada advertencia se trata volviendo al artículo (corregida, o aceptada con explicación escrita).
8. La **tasa de error de las relecturas íntegras** se mantiene por debajo del 5 %; por encima, se relee todo el lote.

«Válida» significa **fiel al artículo y explícita sobre sus carencias**. No significa que el protocolo funcione:

| Nivel | Afirmación | Cómo se establece | Grado |
|---|---|---|---|
| **Fidelidad** | «La base dice lo que dice el artículo.» | cita exacta y posición; segundo lector en el 100 % de las publicaciones; relectura íntegra de una de cada cinco | **medido** (apartado 5.3) |
| **Completitud** | «La base dice lo útil que dice el artículo, y declara el resto.» | plantilla de reproducibilidad, inventario de las muestras, observaciones «falta» del crítico | **controlado**, sin garantía de exhaustividad (apartado 14) |
| **Coherencia** | «Lo que dice el artículo se sostiene física y químicamente.» | pruebas automáticas; crítica científica con fuentes | **opinión con fuentes**, incoherencias recogidas sin corrección |
| **Validez experimental** | «El protocolo da el material descrito.» | — | **no establecida**: solo una reproducción en el laboratorio puede decirlo |

### 5.2 Los controles de la auditoría de lote

Cada 50 artículos, `audit.py N` vuelve a lanzar controles sobre todo el lote y escribe `audits/palier_NNN.md`:

| Familia | Control | Gravedad |
|---|---|---|
| Cita | cada cita releída **en su posición** en el texto; ausente → bloqueante; número ausente de su cita → bloqueante | bloqueante / advertencia |
| Física | valor SI incoherente; pH fuera de 0–14; temperatura por encima de la ebullición del disolvente sin autoclave ni reflujo; duración de más de 30 días | bloqueante / advertencia |
| Química | cada elemento del producto debe venir de un reactivo; atmósfera coherente con el estado de oxidación | advertencia / información |
| Coherencia | anotación obligatoria ausente; duda sin zanjar; rama sin variación; relectura pendiente sin hacer | bloqueante / advertencia |

Se añaden controles manuales: 30 valores sacados al azar (semilla fija) releídos uno a uno; estequiometría de 5 rutas recalculada; síntesis de un mismo material comparadas entre publicaciones (`compare.py`); una muestra de fuentes del crítico científico abierta y verificada (una fuente inventada es una anomalía bloqueante). Cada lote tiene su informe de relectura (`audits/palier_NNN_relecture.md`), que dice también **lo que no se ha verificado**.

### 5.3 Lo que han medido los controles en las 500 publicaciones

| Control | Resultado |
|---|---|
| Citas verificadas en su posición | 95 053, **100 % exactas** |
| Relecturas íntegras | 11 285 valores releídos, 16 falsos, todos corregidos: 10 en las publicaciones de calibración (1,6 %), y después 6 de 10 724 (0,06 %) |
| Crítica de fidelidad | 4 345 observaciones: 4 157 corregidas, 169 rechazadas con motivo, 19 aceptadas; 90 clasificadas como «falso» |
| Dudas | 6 761, zanjadas con resolución escrita (15 aún abiertas) |
| Crítica científica | 2 983 rutas juzgadas: 1 149 coherentes, 1 493 dudosas, 108 incoherentes, 233 inverificables; problemas recogidos en 4 558 límites de reproducibilidad, ningún valor cambiado |
| Auditorías de lote | 0 anomalías bloqueantes en los diez lotes; las advertencias son sobre todo falsos positivos del control químico, cada una aceptada con su motivo |

El veredicto «dudosa» abarca sobre todo reservas (falta información para concluir, control con varias variables). Los problemas vienen de los artículos, no de las extracciones: un contenido de cobalto superior al del cobalto puro, un «láser HeNe a 532 nm», una dispersión acuosa «agitada a 350 °C».

### 5.4 Mejora continua

Un error visto dos veces se convierte en una regla escrita en las consignas, con su fecha. Como las consignas están versionadas, se puede reconstruir el estado de las reglas en el momento en que se trató cada publicación. Así es como la tasa de error pasó del 1,6 % en la calibración al 0,06 % después.

## 6. Limpieza de la base

Quinientas publicaciones leídas por agentes distintos producen un vocabulario libre: el mismo parámetro o la misma propiedad lleva nombres diferentes de un artículo a otro, y el método es una frase. Para comparar las rutas entre sí, la base se limpió **a posteriori**, sin tocar los valores.

### 6.1 Nombres sobrantes: un vocabulario canónico

`canon.py` asocia a cada nombre escrito por un extractor un **nombre canónico** y un grupo, en columnas aparte (`parameters.name_canon`, `outcomes.property_canon`, `outcomes.property_group`); los nombres de origen permanecen intactos.

| | Apariciones | Nombres escritos | Nombres canónicos | Sin clasificar |
|---|---|---|---|---|
| Parámetros de etapa | 12 731 | 682 | 37 | 0,9 % |
| Propiedades medidas | 39 350 | 16 577 | 95 | 9,1 % (25,8 % antes) |

Ejemplos: `temperature_final`, `temperature_initial`, `temperature_start` → `temperature`; 62 nombres de duración → `duration`. Tabla de correspondencia completa: `docs/vocabulaire/`.

### 6.2 Métodos fusionados

El método está escrito en texto libre («template-free hydrothermal reaction at 150 °C»). Una tabla de palabras clave lo clasifica en **28 clases** (hidrotermal, precipitación, sol-gel, solvotermal, vía verde, deposición de película, reducción química…), más una clase «sin clasificar» (43 rutas base). Una segunda clasificación, independiente, deducida de la secuencia de etapas, concuerda con la primera en el **68,8 %** de las rutas.

### 6.3 Duplicados y unidades

45 materiales aparecen con varios nombres y se han detectado 88 variantes de unidades; el 71 % de los parámetros numéricos tiene un valor SI (temperatura, duración y rampa al 99 %; nunca los volúmenes, concentraciones y velocidades, una limitación de `load.py`).

### 6.4 Lo que la limpieza no hace

No cambia ningún valor, no fusiona ninguna ruta, y sus reglas se pueden regenerar (`python3 -I programmes/canon.py apply`). Es una limpieza mediante expresiones regulares, aplicada después de la extracción: deja un 9,1 % de las propiedades sin clase (apartado 8).

<!-- SITE:analysis:begin -->
<a id="analysis"></a>

## 7. Qué contiene la base: los resultados

Dos auditorías de contenido (28 de octubre de 2026) examinan lo que contienen realmente las 500 publicaciones y si la extracción es fiable. Todo es reproducible: `python3 -I programmes/analyses/audit_contenu.py`, `audit_parametres.py`, `audit_verification.py`, `compare_blind.py`, y después `build_site.py` para esta página.

| **747** | **29** | **96** | **83 %** | **512** | **20** |
|---|---|---|---|---|---|
| rutas base de un material | clases de método | propiedades canónicas (sobre 16 577 nombres) | de las rutas base con un límite | mecanismos comparados | publicaciones reextraídas a ciegas |

<details><summary><b>1. Qué contiene la base</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/familles_en_dark.svg"><img src="../img/familles_en.svg" alt="Rutas de base de materiales por familia" width="760"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/methodes_en_dark.svg"><img src="../img/methodes_en.svg" alt="Tipos de síntesis (clasificados por palabras clave del método)" width="760"></picture></p>

- **El método hidrotermal domina** (18,6 % de las rutas base), seguido de la precipitación, el sol-gel y el solvotermal. Dos clasificaciones independientes (palabras clave del método, secuencia de etapas) concuerdan en un **68,8 %**.
- Los 16 577 nombres de propiedades libres se reducen a **96 propiedades canónicas** mediante una tabla de expresiones regulares; el **9,1 % de los valores** queda sin clasificar (nombres demasiado específicos). Antes de cualquier explotación estadística hay que fijar una lista cerrada de nombres.

</details>

<details><summary><b>2. Parámetros comunes y parámetros esenciales</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/essentiels_en_dark.svg"><img src="../img/essentiels_en.svg" alt="Parámetros esenciales por método" width="760"></picture></p>

- **La temperatura y la duración son los únicos parámetros universales** (del 90 al 100 % de las rutas de los métodos principales). Más allá de ellos, dos rutas de un mismo método solo comparten del 25 al 45 % de sus tipos de parámetros (similitud de Jaccard de 0,19 a 0,43).
- **Los artículos son la primera fuente de carencias.** En los métodos en autoclave, el artículo no da el 39 % de los parámetros esenciales (y el extractor lo ha anotado); el grado de llenado se cita en el 1 a 5 % de las rutas, y las rampas de calentamiento y enfriamiento en menos del 12 %.
- **La extracción tiene sus puntos ciegos**: la velocidad de enfriamiento, el caudal de gas, las repeticiones de ciclos, la potencia y el grado de llenado no figuran en la plantilla de reproducibilidad, así que no se citan ni se declaran ausentes.
- Las cantidades de precursores, en cambio, se dan para el 87 % (hidrotermal) a 97 % (vías verdes) de ellos, y se declaran ausentes cuando faltan: ninguna carencia silenciosa.

</details>

<details><summary><b>3. Huecos de cobertura</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/trous_en_dark.svg"><img src="../img/trous_en.svg" alt="Propiedades esperadas menos informadas" width="760"></picture></p>

- **132 casillas familia × método de 175** cuentan con menos de 5 rutas: fuera del hidrotermal y el sol-gel, cada método solo está representado por un puñado de rutas por familia (electroquímica: 4 rutas en total).
- **43 pares familia-propiedad esperados** están cubiertos en menos de un 30 %: banda prohibida y rendimiento cuántico de las perovskitas, superficie BET de los carbones, retención de capacidad de las baterías, densidad y dureza de las cerámicas.
- Familias demasiado poco representadas: carburos (3 rutas), fosfuros (1), nitruros (17), materiales 2D (18). Ausentes o ahogados en «otros»: polímeros, vidrios, aleaciones, COF, electrolitos sólidos, termoeléctricos.

</details>

<details><summary><b>4. Calidad de los datos</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/branches_en_dark.svg"><img src="../img/branches_en.svg" alt="Ramas sin resultado ni caracterización" width="760"></picture></p>

- **Ramas**: 5,3 % sin resultado ni caracterización, pero 24 % en los MOF (series de condiciones de las que el artículo solo da un resultado global).
- **Estequiometría nominal**: de 60 rutas controlables, 24 concuerdan a menos del 10 % con la fórmula del producto; las desviaciones grandes son excesos deliberados o precursores aportados por una ruta intermedia, no errores.
- **8 valores fuera del intervalo físico**, todos copiados del artículo (rendimientos cuánticos del 112 al 241 % en puntos de carbono, medidos respecto a un patrón).
- **Normalización**: 682 nombres de parámetros para 27 tipos; el 71 % de los parámetros numéricos tiene un valor SI (temperatura, duración, rampa al 99 %; nunca los volúmenes, concentraciones ni velocidades: limitación de `load.py`).
- **Variación → efecto**: el 61 % de las 3 064 variaciones numéricas tiene una propiedad medida a ambos lados; 693 series de 3 puntos o más, de ellas un 56 % monótonas. Un cambio de temperatura desplaza las propiedades de tamaño y textura entre un 40 y un 50 % en mediana; un cambio de reactivo desplaza las propiedades ópticas menos de un 10 %.

</details>

<details><summary><b>5. Límites de reproducibilidad y mecanismos</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/limites_en_dark.svg"><img src="../img/limites_en.svg" alt="Motivos de los límites de reproducibilidad" width="760"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/mecanismes_en_dark.svg"><img src="../img/mecanismes_en.svg" alt="Mecanismo de formación: autores frente a crítica científica" width="760"></picture></p>

- El **83 % de las rutas base** lleva al menos un límite; la primera causa es la incoherencia interna del artículo (21 %), por delante de las pruebas no discriminantes (10 %), las interpretaciones discutidas (10 %) y los balances de materia imposibles (9,5 %).
- En 512 rutas, el mecanismo de los autores y el del crítico científico están de **acuerdo en 83**, **matizados en 346** (de ellas 106 artículos que no describen ningún mecanismo) y en **desacuerdo en 83**; **25** mecanismos son contradichos por las condiciones extraídas (reducción sin reductor, AgCl precipitado antes de cualquier reducción…).
- Trabajos fundacionales que con más frecuencia faltan pese a ser la base del método: Iravani 2011 (29), Cundy & Cox 2003 (16), Essner et al. 2018 (15).

</details>

<details><summary><b>6. Comparación con la literatura</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/references_en_dark.svg"><img src="../img/references_en.svg" alt="Base frente a intervalos de referencia de la web" width="760"></picture></p>

- De 131 pares material-propiedad, 31 están dentro del intervalo publicado. Diferencias claras: banda prohibida del SnS (mediana 2,81 eV frente a 1,07–1,40 eV en masa), fotoluminiscencia del CdS (580 nm frente a 490–505 nm: emisión de trampas), sílices «mesoporosas» (BET 274 frente a 400–1 137 m²/g), volumen microporoso del ZIF-8 (0,15 frente a 0,52–0,62 cm³/g).
- Las bases estructuradas (CoRE MOF, IZA, Materials Project) no son accesibles desde el entorno de ejecución; los intervalos proceden de la web, con la URL realmente consultada.

</details>

<details><summary><b>7. Verificación por reextracción a ciegas</b></summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../img/aveugle_en_dark.svg"><img src="../img/aveugle_en.svg" alt="Reextracción a ciegas de 20 publicaciones" width="760"></picture></p>

- 20 publicaciones sorteadas fueron reextraídas por un agente que no vio ni la extracción de la base ni las críticas: 167 rutas de 172 emparejadas. El **91,5 % de los parámetros y el 83,6 % de los resultados** encontrados a ciegas están en la base, con **0 conflictos** en los valores unívocos.
- La exhaustividad más baja (68 % de los parámetros, 57 % de los resultados) mide la aportación de las críticas: la base contiene aproximadamente un 30 % más de parámetros y un 40 % más de resultados que una extracción sola. Los desacuerdos restantes son atribuciones de un valor a otra muestra o a otra ruta.

</details>


### Informes completos

- [audits/audit_contenu.md](https://github.com/TerryChauvin/synthgraph-db/blob/main/audits/audit_contenu.md): tipos de síntesis, propiedades, condiciones, huecos, calidad, mecanismos, referencias
- [audits/audit_verification.md](https://github.com/TerryChauvin/synthgraph-db/blob/main/audits/audit_verification.md): parámetros por método y siete controles de verificación
- [audits/palier_010_relecture.md](https://github.com/TerryChauvin/synthgraph-db/blob/main/audits/palier_010_relecture.md): última auditoría de lote

<!-- SITE:analysis:end -->

### En resumen: las cifras clave de la v1

| | |
|---|---|
| Publicaciones estudiadas | 500 |
| Rutas de síntesis extraídas | 5 338 (1 382 base, 3 956 ramas) |
| Materiales distintos (pares composición-fase) | 2 387, sobre 1 990 composiciones |
| Métodos de síntesis | 28 clases |
| Parámetros comunes entre dos rutas de un mismo método | 39 % (similitud de Jaccard media) |
| Propiedades comunes entre dos rutas de una misma familia | 14 % |
| Precio de API de la extracción | 61 a 774 $ por 305 M de tokens registrados (1 862 agentes); mínimo: todo en lectura de caché, máximo: todo en entrada; orquestador no contado |

Cálculo: `programmes/analyses/chiffres_accueil.py`.

## 8. Lo que todavía falta: crítica de los resultados

**Una base que requiere limpieza.** El vocabulario libre de los extractores ha producido 682 nombres de parámetros y 16 577 nombres de propiedades. La limpieza a posteriori (apartado 6) reduce lo esencial a un vocabulario común, pero con expresiones regulares, con un 9,1 % de propiedades todavía sin clase y un método que sigue siendo una frase.

**Una base larga y costosa de obtener.** Trece días de trabajo (del 12 al 25 de octubre de 2026), 305 millones de tokens registrados para los agentes, sin contar el orquestador; cinco agentes por publicación; unas 13 publicaciones por ventana de uso de cinco horas. El coste es el precio del rigor (dos críticas independientes por artículo), pero limita el cambio de escala.

**Propiedades y caracterizaciones que faltan.** Dos rutas de una misma familia solo tienen un 14 % de propiedades en común: cada artículo mide otra cosa. Cuando el artículo cita una técnica de medida, la extracción a menudo no tiene ni sus condiciones ni un resultado asociado: 67 % de las medidas de composición (ICP, EDS), 65 % de las XPS, 52 % de las BET (`audits/sonde_manques.md`). 43 pares familia-propiedad esperados están cubiertos en menos de un 30 % (banda prohibida de las perovskitas, superficie BET de los carbones, retención de capacidad de las baterías).

**No hay una plantilla estricta por método ni por caracterización.** La lista de verificación de la v1 está definida por tipo de etapa (apartado 4.2.1), no por método. Resultado: dos rutas de un mismo método solo comparten un 39 % de sus parámetros; en los métodos en autoclave, el artículo no da el 39 % de los parámetros esenciales; el enfriamiento, el caudal de gas, el número de repeticiones, la potencia y el grado de llenado **no se buscan nunca**, porque están fuera de la plantilla.

**Lo que necesita un químico.** Para repetir una síntesis o comparar dos rutas, un químico necesita una **plantilla estricta de parámetros que verificar**:

- **por método de síntesis**: por ejemplo, para una ruta hidrotermal, temperatura, duración, grado de llenado del autoclave, velocidad de calentamiento, enfriamiento, pH y volumen;
- **por caracterización**: por ejemplo, para la DRX la radiación, el intervalo angular y el paso; para la BET la temperatura y la duración de la desgasificación; para la XPS la fuente y la referencia de calibración.

Sin esta plantilla, la base dice fielmente lo que da el artículo, pero no permite comparar dos rutas con los mismos criterios ni juzgar de un vistazo si una ruta es reproducible.

## 9. Interés del trabajo y continuación (v2)

### 9.1 Lo que aporta la v1

- **Una fidelidad medida, no afirmada**: cada valor se puede refutar en menos de un minuto, abriendo el texto en la posición indicada; la tasa de error se da con su denominador.
- **La ausencia como dato**: 28 631 casillas «no dichas» muestran lo que un artículo no da, en lugar de ocultarlo.
- **El efecto de las variaciones**: las ramas vinculan una condición de síntesis con un resultado; el 61 % de las 3 064 variaciones numéricas tiene una propiedad medida a ambos lados.
- **Los límites de reproducibilidad**: el 83 % de las rutas base lleva al menos un límite, ante todo incoherencias internas de los artículos.
- **Un pipeline reutilizable**: consignas, controles, críticas y auditorías están escritos, versionados y se pueden aplicar a otros corpus.

Los principios en que se funda la confianza son los de un trabajo científico: trazabilidad íntegra, reglas fijadas antes de la lectura y modificadas por escrito, lectura independiente, muestreo no elegido, conservación de las incoherencias de los autores, separación de las observaciones y las interpretaciones, invariantes que nadie elude.

### 9.2 Comparación con los métodos fundacionales

La crítica científica juzga un protocolo **respecto al método que fundamenta su familia**: inyección en caliente de Protesescu para los nanocristales de CsPbX3, exceso de 2-metilimidazol de Pan para el ZIF-8 en agua, citrato de Turkevich y Frens para el oro, balances reductores de Raveendran para las síntesis verdes. Toda desviación se señala con su fuente y se convierte en un límite de reproducibilidad si el artículo no la explica. Esta comparación sirve para decir qué verificar, nunca para modificar un valor.

### 9.3 Trabajos futuros: la v2

1. **Una plantilla completa por método.** Pasar de la lista por tipo de etapa a una lista de parámetros esenciales **por método de síntesis** (ya esbozada para una veintena de métodos en `programmes/analyses/audit_parametres.py`), obligatoria en el control: cada parámetro esencial extraído o declarado no dicho.
2. **Un vocabulario adaptativo.** Aplicar el vocabulario canónico **desde la extracción**: el extractor elige en la lista, propone un término nuevo cuando ninguno sirve, y el orquestador lo valida o lo asigna. El vocabulario se enriquece a lo largo de los artículos en lugar de limpiarse a posteriori.
3. **Parámetros de caracterización.** Una plantilla por técnica (DRX, BET, XPS, SEM/TEM, UV-visible, electroquímica…) con sus condiciones de medida esperadas, extraídas o declaradas no dichas, como para la síntesis.

Un primer ensayo de complemento dirigido en 20 publicaciones (`audits/pilote_complement.md`) añadió condiciones de medida y resultados sin retirar ningún valor, por unos 139 000 tokens por publicación: sirve de base de trabajo para la v2.

## 10. Verificarlo uno mismo

```bash
python3 -I programmes/load.py check PMC1234567          # relance tous les contrôles sur une extraction
python3 -I programmes/audit.py 3                        # relance l'audit d'un palier
python3 -I programmes/echantillon.py 100 7              # 100 valeurs au hasard (graine 7) avec leur passage, en page HTML
python3 -I programmes/review.py PMC1234567              # vue compacte d'une extraction, citations comprises
python3 -I programmes/fiche.py PMC1234567               # fiche lisible → donnees/fiches/PMC1234567.md
python3 -I programmes/compare.py "ZIF-8"                # toutes les synthèses d'un matériau
python3 -I programmes/diff_valeurs.py PMC1234567        # valeurs perdues entre deux versions d'une extraction
python3 -I programmes/analyses/couverture_valeurs.py    # part des nombres de l'article présents dans la base
```

En SQL, cada línea lleva `quote`, `char_start`, `char_end`: verificar un valor consiste en comparar `quote` con el contenido de `corpus/text/<PMCID>.txt` entre esas dos posiciones.

## 11. Volver a ejecutar el pipeline

| Archivo | Función |
|---|---|
| `consignes/ORCHESTRATION.md` | bucle de trabajo del orquestador, funciones, modelos y esfuerzos, auditoría de lote |
| `consignes/RUNBOOK.md`, `consignes/CRITIQUE.md`, `consignes/PLAUSIBILITE.md`, `consignes/PROMPT_CORRECTION.md` | consignas de los agentes |
| `programmes/schema.sql`, `db.py` | esquema, vistas, acceso común |
| `fetch.py`, `sections.py`, `enrich.py` | corpus: búsqueda, texto, anexos, figuras, referencias |
| `load.py`, `reload_all.py`, `canon.py` | controles, carga, vocabulario canónico |
| `state.py` | cola de trabajo, sorteo de relecturas, estados |
| `critic_load.py`, `relabel.py` | carga controlada de las críticas |
| `audit.py`, `sources_check.py`, `compare.py`, `echantillon.py`, `diff_valeurs.py` | auditoría y verificación |
| `programmes/analyses/` | auditorías de contenido y de verificación, cifras clave, gráficos y página de inicio (`build_site.py`) |
| `consignes/references/` | biblioteca del crítico científico y su verificación en Crossref |
| `donnees/extractions/`, `donnees/critiques/`, `donnees/journaux/`, `donnees/fiches/`, `audits/` | productos del pipeline e informes |

Orden para una publicación: `enrich.py` → extracción → `load.py check` / `load` → dudas y relectura → dos críticas → `critic_load.py` → decisiones → corrección → `diff_valeurs.py` → recarga → cierre → commit. Python se lanza siempre con `-I` desde la raíz del repositorio.

## 12. Consultar la base

| Tabla | Contenido |
|---|---|
| `papers` | artículo, licencia, URL, lote, nivel de relectura, estado de las críticas |
| `materials` | material buscado: nombre, fórmula, familia, fase, morfología |
| `synthesis_routes` | una ruta o una rama (`parent_route_id`), tipo, método, rendimiento, puntuación de completitud |
| `route_variations` | lo que una rama cambia respecto a su ruta madre |
| `reagents`, `steps`, `parameters`, `equipment` | reactivos, etapas ordenadas, parámetros (valor original, valor SI, nombre canónico), material |
| `characterizations`, `outcomes` | técnicas y condiciones de medida; propiedades medidas (nombre de origen, nombre canónico, grupo) |
| `not_stated`, `method_sources` | casillas declaradas no dichas; remisiones bibliográficas de método |
| `annotations`, `doubts` | interpretaciones tipadas; ambigüedades y su resolución |
| `critiques`, `plausibility`, `audit_findings` | observaciones de fidelidad, juicios científicos, anomalías de auditoría, con su estado |
| `vocabulaire` | correspondencia nombre escrito → nombre canónico |

Protocolo completo de una rama, con citas:

```sql
SELECT step_order, action, parameter, value_num, value_text, unit, quote
FROM v_route_complete
WHERE pmcid = 'PMC6199062' AND branch_label = 'Sb2S3-180'
ORDER BY step_order;
```

Efecto de cada variación en un artículo:

```sql
SELECT * FROM v_comparaison WHERE pmcid = 'PMC6199062' ORDER BY parameter, branch_label;
```

Todas las síntesis hidrotermales entre 150 y 200 °C:

```sql
SELECT DISTINCT pmcid, branch_label, material, value_num AS temp_C, quote
FROM v_route_complete
WHERE method LIKE '%hydrothermal%' AND parameter = 'temperature'
  AND unit = '°C' AND value_num BETWEEN 150 AND 200;
```

Lo que un artículo no dice, y lo que un químico debe saber antes de repetir la síntesis:

```sql
SELECT r.branch_label, n.scope, n.item FROM not_stated n
JOIN synthesis_routes r ON r.id = n.route_id JOIN papers p ON p.id = r.paper_id
WHERE p.pmcid = 'PMC6199062';

SELECT r.branch_label, a.text FROM annotations a
JOIN papers p ON p.id = a.paper_id LEFT JOIN synthesis_routes r ON r.id = a.route_id
WHERE p.pmcid = 'PMC6199062' AND a.type = 'limite_reproductibilite';
```

Abrir la base: DB Browser for SQLite, DBeaver o Python (`sqlite3.connect("synthese.db")`).

## 13. Referencias

- Europe PMC: presentación (<https://europepmc.org/About>), subconjunto de acceso abierto (<https://europepmc.org/downloads/openaccess>), financiadores (<https://europepmc.org/Funders>); «Europe PMC in 2023», *Nucleic Acids Research* (2024), PMC10767826; programa ERC de apoyo a Europe PMC (CORDIS, HORIZON_ERC-2025-EPMC).
- Artículos fundacionales y revisiones por familia de materiales, DOI verificados en Crossref: `consignes/references/fondateurs.md`.
- Fuentes de las constantes (NIST WebBook, PubChem, NOAA CAMEO, ECHA, IUPAC Gold Book, NIST X-ray, COD): `consignes/references/constantes.md`.
- Informes: `audits/palier_NNN_relecture.md`, `audits/audit_contenu.md`, `audits/audit_verification.md`, `audits/couverture_valeurs.md`, `audits/sonde_manques.md`, `audits/registre_tests.md`, `audits/jetons.csv`.

## 14. Los límites: cómo se han buscado

Los límites no se han supuesto: se han **medido** con controles independientes del pipeline, lanzados después de alcanzar el objetivo de las 500 publicaciones. Cada prueba y su veredicto (positivo o negativo) se recogen en `audits/registre_tests.md`.

### 14.1 Los números que faltan: cobertura de los valores

Pregunta: ¿están en la base los números escritos en el artículo? `programmes/analyses/couverture_valeurs.py` compara, sin agente, los números de cada artículo con los de su extracción.

| Fuente | Números en el artículo | Ausentes de la base | Cobertura |
|---|---|---|---|
| Secciones experimentales (números con unidad) | 13 170 | 592 | **95,5 %** |
| Resto del texto (números con unidad) | 49 677 | 5 805 | 88,3 % |
| Celdas numéricas de las tablas | 19 386 | 3 626 | 81,3 % |

Buena parte de los ausentes está fuera del perímetro de la base: comparaciones con la literatura, estadísticas, cálculos DFT, barras de escala. De 40 números ausentes sacados al azar del texto: 15 fuera del perímetro, 10 condiciones de medida, 8 posiciones de picos, 7 resultados de muestras reales. Las verdaderas carencias de las tablas (2 113 celdas) están concentradas: 50 publicaciones acumulan el 84 %. Límites de la medida: un número presente en otra parte de la extracción cuenta como cubierto, y los valores leídos en figuras no se miden.

### 14.2 Los parámetros no citados

Pregunta: para cada método, ¿los parámetros esenciales se citan, se declaran ausentes o nunca se buscan? `programmes/analyses/audit_parametres.py` reparte cada casilla ruta × parámetro esencial en tres: **citado** por el artículo, **declarado no dicho** por el extractor, **fuera de plantilla** (ni lo uno ni lo otro). En el hidrotermal, el 33 % de las casillas se cita, el 39 % se declara no dicho y el 27 % está fuera de plantilla; en el sol-gel, 45 %, 25 % y 31 %. La parte «declarada no dicha» mide lo que omiten los artículos; la parte «fuera de plantilla» mide lo que la v1 no buscó (enfriamiento, caudal de gas, repeticiones, potencia, grado de llenado).

Una sonda complementaria (`programmes/analyses/sonde_manques.py`) busca los términos presentes en las secciones experimentales sin nada extraído enfrente: 1 950 carencias posibles, sobre todo condiciones de medida. Se ha puesto a prueba: cerca de la mitad de sus alertas de procedimiento son falsos positivos y **no predice** los valores que faltan (correlación de rangos nula con la medida del apartado 14.1). Sirve para las condiciones de medida, no como detector de valores.

### 14.3 La reextracción a ciegas

20 publicaciones sacadas al azar fueron reextraídas por un agente que no veía ni la base ni las críticas. 167 de las 172 rutas se corresponden; el **91,5 % de los parámetros y el 84 % de los resultados** encontrados a ciegas están en la base, sin ningún conflicto en los valores unívocos. En sentido inverso, una extracción sola solo recupera el 68 % de los parámetros y el 57 % de los resultados de la base: las críticas y la corrección añaden alrededor de un 30 % de parámetros y un 40 % de resultados.

### 14.4 Límites y amenazas a la validez

- **Relecturas hechas por un modelo.** Las relecturas íntegras, las muestras de auditoría y el arbitraje de las dudas los hace el orquestador volviendo al texto, no un humano. Las herramientas de control humano existen (`echantillon.py`, `fiche.py`), pero todavía no se ha registrado ningún control humano sistemático.
- **Valores leídos en figuras.** El 18 % de los resultados procede de imágenes; su precisión es la de una lectura gráfica.
- **Anexos ausentes.** 68 publicaciones citan un anexo ausente del repositorio PMC; se señalan como límite de reproducibilidad y mantienen una completitud baja.
- **Superíndices aplanados.** La conversión XML → texto aplana los superíndices (`10<sup>5</sup>` se convierte en `105`). Las citas siguen siendo exactas respecto al texto convertido, pero un químico debe releer el artículo para esos valores.
- **Fuentes del crítico científico.** Crossref no es accesible desde el entorno de ejecución: quedan unos 1 900 DOI por verificar automáticamente; solo se han verificado `fondateurs.md` y muestras por lote.
- **Sesgo del corpus.** Artículos de acceso abierto indexados por una base biomédica, consultas orientadas a estudios comparativos, revistas multidisciplinares de acceso abierto sobrerrepresentadas: la base no representa toda la literatura sobre síntesis. Familias infrarrepresentadas: carburos (3 rutas), fosfuros (1), nitruros (17), materiales 2D (18).
- **Fuentes de método no seguidas.** Las remisiones «as reported previously» se enumeran, no se extraen: una ruta que remite a otra publicación queda incompleta.
- **Heterogeneidad del primer lote.** Las 50 primeras publicaciones se extrajeron en un formato inicial y después se actualizaron.
- **Falsos positivos de las heurísticas.** El control químico de la auditoría produce advertencias infundadas; se aceptan una a una con su motivo, sin debilitar el control.
