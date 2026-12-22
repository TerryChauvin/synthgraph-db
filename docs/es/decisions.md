<!-- langues --><p align="center"><a href="../en/decisions.md">English</a> · <a href="../../audits/DECISIONS.md">Français</a> · <b>Español</b></p>

# Historial de decisiones

[← Inicio](../../README.es.md) · [La auditoría en detalle](audit.md) · [Reglas](rules.md) · [Plantillas](grids/README.md)

Este archivo conserva **lo que ha decidido el autor del proyecto**, con la fecha, el motivo y el efecto. Sirve para dos cosas:

- **un lector** puede saber por qué existe una regla;
- **un agente** lo lee antes de cada auditoría: no vuelve a plantear una cuestión ya resuelta ni aplica una regla rechazada.

> **Lo que hay aquí.** Las decisiones que cambian la base o sus reglas, tomadas de los documentos del proyecto. Las decisiones de pura organización (horarios, número de agentes) no figuran. Proceden de los archivos del repositorio, incluidas todas las ramas, y de las páginas de preguntas donde el autor respondió. Cada parte indica su lista completa.

## Cómo añadir una decisión

1. La auditoría o un agente plantea una pregunta, con su recomendación.
2. El autor elige. **Un rechazo se anota igual que un acuerdo.**
3. Se añade una línea al final de la tabla correspondiente. Si dos decisiones se contradicen, **prevalece la más reciente**.

| Campo | Contenido |
|---|---|
| **Fecha** | Día de la decisión |
| **Pregunta** | Lo que había que decidir |
| **Decisión** | La elección del autor |
| **Motivo** | Por qué, si se conoce |
| **Efecto** | La regla, la plantilla o el archivo modificado |

## El proyecto y la base (V1)

| Fecha | Pregunta | Decisión | Efecto |
|---|---|---|---|
| 12/10/2026 | ¿El objetivo son 500 rutas o 500 publicaciones? | 500 publicaciones, auditadas en lotes de 50. | 10 lotes |
| 13/10/2026 | ¿Hay que extraer todos los cultivos de un artículo que produce una enzima? | No: solo se conserva la ruta reutilizada para el material. | Excepción «bioproceso» en `consignes/RUNBOOK.md` |
| 14/10/2026 | ¿Cómo dejar constancia de las decisiones de los agentes? | Cada agente escribe un diario breve de sus elecciones no evidentes. | Carpeta `donnees/journaux/` |
| 28/10/2026 | ¿Qué hacer con un ajuste ausente del artículo? | Siempre se marca: el hueco es una información. | Estado «no citado» |
| 28/10/2026 | ¿Puede un agente crear un nombre? | Sí, si no existe ya en la lista y si escribe su definición. Los duplicados se fusionan en la auditoría de 50. | Vocabulario común, `vocab.py` |
| 28/10/2026 | ¿Hay que conservar los valores de referencia, las estadísticas, la literatura y los cálculos? | Sí, cada cosa en su sitio. | Tabla `comparisons`, rutas de cálculo |

## El grafo (V2)

**Validación de conjunto: 24/11/2026** (versión 1.0, 52 reglas marcadas y 6 comentadas), completada con 11 series de preguntas hasta la versión 1.11, el 02/12/2026. El código (D29, D46…) es el de la página de preguntas.

| Fecha | Código | Pregunta | Decisión | Efecto |
|---|---|---|---|---|
| 05/11 | | ¿Qué modelo de grafo? | Una receta en capas: los precursores abajo, el material y, arriba, las propiedades y las medidas. | Modelo «C» |
| 05/11 | | ¿Una muestra ensayada en dos dispositivos cuenta dos veces? | No: una sola muestra, un dispositivo por ensayo. | Nodo «dispositivo» |
| 06/11 | | ¿Cuándo es un fracaso una síntesis? | Solo si los autores lo dicen. La opinión del agente no basta. | «Conforme» por defecto |
| 19/11 | | ¿Puede un valor quedarse fuera de la plantilla? | No: la plantilla se amplía si hace falta. | Casilla añadida |
| 20/11 | | ¿Dónde se separan dos variantes? | En el primer cambio; todo lo que sigue existe en cada rama. | Reglas de las bifurcaciones |
| 20/11 | | ¿Qué es un módulo? | La lista de lo que añade o suprime: entradas, ajustes, etapas. | Reglas de los módulos |
| 21/11 | | ¿Se puede conservar solo la media de varios valores? | No: se conservan todos los valores del texto. | Reglas R8 |
| 27/11 | D5 | ¿Cuándo pasa a definitivo un nombre provisional? | Definición releída y al menos 2 artículos. | R10.1 |
| 27/11 | D6 | ¿Quién fija el estatus de una etapa? | Las fuentes, método por método; los artículos sirven de control. | R10.2 |
| 30/11 | D3 | ¿Qué se anota en caso de fracaso? | El material buscado, el obtenido y el motivo si el artículo lo da. | R9.1 |
| 30/11 | D13a | ¿Qué hacer si no está escrito el estado del material medido? | «Tal como se preparó», marcado como «deducido». | R3.7 |
| 30/11 | D20 | ¿Puede el agente proponer el motivo de un fracaso? | Sí, si falta, y marcado como «deducido». | R9.1 |
| 30/11 | D27 | ¿Se acepta un valor leído en una figura? | Sí, señalado. | R1.1 |
| 30/11 | D29 | ¿Cómo representar un material preparado según otro artículo? | El artículo citado hace las veces de etapa. **Propuesta invertida por el autor.** | R2.9, R3.11 |
| 01/12 | D35 | ¿Qué pasa con una variante no escrita? | «No citado», nunca un valor por defecto. | R4.4 |
| 01/12 | D36 | ¿Cuánto vale «temperatura ambiente»? | Se conserva la palabra; ≈ 25 °C (20–30 °C) se guarda aparte, marcado como «deducido». | R1.8 |
| 01/12 | D39 | ¿Son el microondas y los ultrasonidos etapas aparte? | No: un ajuste de la etapa, que abre sus propias casillas. | R4.4 |
| 01/12 | D40 | ¿Uno o dos ensayos piloto? | Uno solo, en 7 publicaciones, con un 95 % de valores correctos exigido. | Ensayo piloto |
| 01/12 | D43 | ¿Qué identifica una muestra? | Su nombre o su composición. La fase, la forma y el tamaño son propiedades medidas. | R2.4 |
| 02/12 | D45 | ¿Un disolvente o un gas es un ajuste o una entrada? | Una entrada, unida a la etapa, con su función. | R2.2 |
| 02/12 | D46 | Lavar por centrifugación: ¿una o dos etapas? | Dos: lavar y después centrifugar. **Recomendación no seguida** (una sola etapa). | R1.6 |
| 02/12 | D49 | Modo de calentamiento no escrito: ¿cuántos huecos? | Uno solo: el propio modo de calentamiento. | R4.4 |

Aplazados por el autor: el cálculo de los efectos entre muestras y las familias de materiales.

**Lista completa**: `graphe/DECISIONS.md`, rama `graphe`.

## Las plantillas de síntesis (V2)

| Fecha | Código | Pregunta | Decisión | Efecto |
|---|---|---|---|---|
| 28/10 | | ¿Hasta dónde llegar en las plantillas? | Lo más completas posible, en síntesis y en medida. | Una plantilla por método y por técnica |
| 16/11 | A2 | ¿Qué nivel de exactitud exigir? | Al menos un 95 %; si no, se corrige y se vuelve a medir. | Umbral de los ensayos |
| 16/11 | A3 | ¿Quién zanja las cuestiones de química? | Las fuentes, con una doble opinión de agentes; un informe para un humano si la duda es importante. El autor decide la estructura. | 63 cuestiones de química |
| 16/11 | 97 | ¿Dónde clasificar SBA-15 y MCM-41? | Sol-gel con plantilla estructurante. **Recomendación no seguida** (precipitación). | Plantillas sol-gel y plantilla estructurante |
| 16/11 | 103 | Un alcóxido hidrolizado: ¿sol-gel o precipitación? | Sol-gel, salvo que tres indicios legibles muestren una precipitación. | Frontera entre las dos plantillas |
| 16/11 | 108 | ¿Puede un agente proponer una variante? | Sí, justificada por el artículo; el autor la acepta, la fusiona o la rechaza en la auditoría de 50. | Consigna de los agentes |
| 21/11 | A5 | ¿En qué orden trabajar? | El grafo, luego las plantillas y luego los agentes de extracción. | Orden de los trabajos |
| 28/11 | G3a | ¿Son esenciales el precursor y la variante? | Sí, de oficio: dicen de qué se habla. | Nivel de las casillas |
| 28/11 | G14 | ¿Qué fuente demuestra por sí sola que un parámetro es esencial? | Solo una norma o una recomendación de un organismo. | Escala de prueba |
| 28/11 | G15 | ¿Dónde anotar la pureza y el proveedor? | En cada reactivo, no en la plantilla. | Campos del reactivo |
| 30/11 | G1 | ¿Cuándo es esencial un parámetro? | Con una fuente de autoridad o dos pruebas independientes. | Escala de prueba de A a F |
| 30/11 | G6 | ¿Qué hacer si casi todos los artículos hacen lo mismo sin decirlo? | La receta conserva «no citado»; el uso habitual se muestra al lado. | Campo «uso» |

**Lista completa**: `grilles/REGLES.md` y `grilles/A_TRANCHER.md`, rama `grilles`.

## Las plantillas de medida y el formato (V2.1)

**36 puntos validados el 14/12/2026**, en dos rondas: 27 a la primera y 9 tras una revisión.

| Código | Pregunta | Decisión | Motivo |
|---|---|---|---|
| T1 | ¿Qué hacer con una casilla que aquí no tiene sentido? | Un tercer estado, «no aplicable», y una condición escrita en la plantilla. Una casilla está, pues, extraída, no citada o no es aplicable, nada más. | Un «no citado» es un hueco real; un «no aplicable», no. |
| T2 | ¿Qué acciones faltan? | Reducir, intercalar, tratar con plasma. | Había etapas sin nombre. |
| T3 | ¿Es el rendimiento un parámetro? | No, un resultado. | Se mide en el producto. |
| T4 | ¿Dónde describir la calcinación final? | En «tratamiento térmico», salvo la eliminación de la plantilla estructurante. | Evita copiar las mismas casillas. |
| T5, T6 | ¿Cuándo reutilizar un nombre? | Solo con la misma magnitud y la misma unidad. | Si no, dos valores del mismo nombre no se comparan. |
| T7 | ¿Quién convierte las unidades? | El código. El agente conserva la unidad del artículo. | Evita errores de conversión. |
| T8 | ¿Qué hacer con un parámetro sin fuente? | Conservarlo, marcado como «sin fuente». | La plantilla sigue siendo honesta. |
| 1 | ¿Dónde clasificar la vía citrato (Pechini)? | Sol-gel, salvo que se describa autoignición. | Criterio legible en el artículo. |
| 2 | ¿Y un MOF cristalizado a temperatura ambiente? | Método nuevo, a 40 °C como máximo, sin recipiente cerrado. | El autoensamblaje no tiene las casillas adecuadas. |
| 3 | ¿Y la activación física? | Método aparte. | Parámetros distintos de los de la activación química. |
| 7 | Llenado de una jarra y de un autoclave: ¿el mismo nombre? | No, dos nombres. | Efectos físicos distintos. |
| 8, C6 | ¿Cómo citar un reactivo? | Una cita para cada campo: identidad, cantidad, pureza, proveedor. | La pureza se perdía. |
| 11 | ¿Una o dos plantillas para la descomposición térmica? | Una, con un régimen «disolución» o «sólido». | La misma operación química. |
| 12 | ¿Valen para la síntesis las recomendaciones de análisis térmico? | Como «recomendado», no como esencial. | Vienen de un campo vecino. |
| 16 | Dopado: ¿precipitación o coprecipitación? | Precipitación por debajo del 5 % de átomos dopantes. | Criterio cifrado. |
| 18, 36 | ¿Es una norma una nota de fabricante? | No: se añaden dos tipos de fuente. | No sobrestimar una fuente. |
| 21 | ¿Cuántos nombres para el reactor? | Uno solo, `reactor_type`, para el reactor, el recipiente y el horno. El material va aparte. | La misma pregunta para el químico. |
| 22 | Relación líquido/sólido: ¿uno o dos nombres? | Dos. | Unidades distintas. |
| 26 | ¿Un tamaño obtenido por rayos X es un tamaño de partícula? | No, un tamaño de cristalito. | Confusión frecuente. |
| 27, 35, 44 | ¿Qué propiedades añadir? | Seis vínculos propiedad-técnica, la imanación detallada y 8 propiedades nuevas. | No tenían nombre propio. |
| 28 | ¿Cómo anotar la calidad de un ajuste de estructura? | Un solo nombre; la técnica marca la diferencia. | Caso raro. |
| 29 | ¿Una plantilla para cada técnica existente? | Solo si los artículos la emplean de verdad. | Ninguna plantilla sin uso. |
| 30 | ¿Cómo anotar el microscopio de un análisis EDS? | Un enlace a la medida SEM o TEM. | Evita copiar los ajustes. |
| 31 | ¿Son fiables los elementos ligeros en EDS? | Marcados como «semicuantitativos». | Límite conocido de la técnica. |
| 40 | ¿Conservar una casilla cajón de sastre «condiciones de medida»? | No: un ajuste, una magnitud. | Una casilla vaga no se compara. |
| 42 | ¿Dónde clasificar ATG, ATD y DSC? | En un mismo «análisis térmico». | El nombre «ATG» era engañoso. |
| 43 | ¿Qué hace falta para una pérdida por reflexión? | El espesor y la fracción de carga, esenciales. | Sin ellos, el valor no tiene sentido. |
| C1 | ¿Tienen suficientes casillas las etapas corrientes? | No: adoptan las plantillas validadas. | Eran demasiado pobres. |
| C2 | ¿Dónde clasificar un control comprado? | En una ruta «referencia», sin etapas. | No tenía sitio. |
| C3 | ¿Una medida común a varias muestras? | Escrita una vez, a nivel del artículo. | Evita las copias. |
| R1 | ¿Se acepta un ajuste leído en una figura? | Sí, con el número de la figura. | Está en el artículo. |
| R2 | ¿Y si falta la unidad? | Se añade solo si es evidente, señalada, con una duda abierta. | El agente no completa nada más. |

Los demás puntos confirman una regla ya citada o solo piden una verificación.

**Lista completa**: [`grilles/A_TRANCHER.md`](grids/decisions.md) y [`audits/v2/decisions_v2_1.md`](../../audits/v2/decisions_v2_1.md).

## El método de extracción (V2.1)

**9 puntos validados el 15/12/2026.** Dos se revisaron tras un comentario del autor:

| Código | Comentario del autor | Decisión |
|---|---|---|
| M1 | «¿Cómo elegir qué plantilla dar al agente?» | El agente lee el artículo, elige métodos y técnicas en un índice corto y después un programa le entrega solo las plantillas útiles. |
| T1 | «Me gustaría determinar el % de corrección que hace el corrector.» | Se critican y corrigen 15 publicaciones de la prueba; se mide la proporción de valores modificados. Resultado: 14,8 %, de ellos 3,8 % sin contar las adiciones. |

Los otros siete fijan las condiciones de las plantillas, las reglas de clasificación, el procedimiento del agente, las casillas que rellenar, sus tres estados y el plan de la prueba.

## La auditoría y la portada

| Fecha | Pregunta | Decisión | Efecto |
|---|---|---|---|
| 22/12/2026 | ¿Cuál es el objetivo de la base? | **Regla fundamental**: siguiendo una ruta del grafo, un químico debe poder repetir por completo la síntesis y obtener las mismas propiedades. | Primera regla del proyecto, criterio de la auditoría |
| 22/12/2026 | ¿Qué produce la auditoría de 50? | Un informe, propuestas de reglas o de excepciones y este historial. | [La auditoría en detalle](audit.md) |
| 22/12/2026 | ¿Cuántos valores releer? | Un porcentaje de los valores extraídos, no un número fijo. | Porcentajes aún por confirmar |
| 22/12/2026 | ¿Qué hacer cuando dos decisiones se contradicen? | Prevalece la más reciente. Excepcionalmente, la antigua se suprime de este archivo. | Un solo nombre de horno, tres estados por casilla |
| 22/12/2026 | ¿Dónde guardar las decisiones? | En un archivo aparte, no en la página de la auditoría. | Este archivo |

## Decisiones tomadas pero aún no aplicadas

| Decisión | Lo que queda por hacer |
|---|---|
| Microondas = un ajuste de la etapa «calentar» (D39, 01/12) | La plantilla de microondas todavía tiene su propia etapa: vincularla a «calentar» |
| Escala de prueba de A a F (G1, 30/11) | Trasladarla a las plantillas de la V2.1 |

## Preguntas todavía abiertas

| Pregunta | Propuesta | Estado |
|---|---|---|
| ¿Qué parte de los valores releer en cada auditoría? | 5 % por agentes, 1 % por el autor | Por confirmar |
| ¿Hay que decir «non applicable» en lugar de «sans objet»? | Sí | Por confirmar |
| ¿Hay que pedir el pH y el enfriamiento para toda la ruta? | Sí, en los métodos en que son esenciales | Por confirmar |
