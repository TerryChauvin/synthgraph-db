<!-- langues --><p align="center"><a href="../../en/grids/README.md">English</a> · <a href="../../../grilles/README.md">Français</a> · <b>Español</b></p>

# Las plantillas

Una plantilla indica al agente **qué buscar** en un artículo, y al químico **qué debe saber** para rehacer el trabajo. Hay dos familias.

Véase también: [los parámetros comunes a varias plantillas](common_parameters.md) · [las decisiones del autor](decisions.md) · [las reglas del grafo y de la extracción](../rules.md) · [volver al inicio del proyecto](../../../README.es.md)

| | [Plantillas de método](methods/README.md) | [Plantillas de medida](measurements/README.md) |
|---|---|---|
| Pregunta | ¿Cómo se fabricó el material? | ¿Cómo se midieron sus propiedades? |
| Número | 43 métodos de síntesis | 45 técnicas de medida |
| Casillas esenciales | 502 parámetros | 366 ajustes |
| Fuentes distintas | 279 | 227 |
| Validadas | 0 de 43 | 0 de 45 |

## Cómo leer una plantilla

1. **La ficha**, al principio: estado, quién la validó, quién la redactó.
2. **Las fuentes**, justo después, con su enlace.
3. **La explicación**: el principio, y lo que la plantilla cubre o no.
4. **Los parámetros o ajustes**: primero los esenciales y después los recomendados, con la razón y las fuentes de cada uno.

## Cómo se valida una plantilla

| Estado | Qué significa |
|---|---|
| ⚪ Por redactar | Lista inicial, sin explicación completa ni fuentes |
| 🟡 Por validar | Redactada y documentada por un agente, aún no releída por una persona |
| 🟠 Por revisar | Releída, con correcciones solicitadas |
| 🟢 Validada | Releída y aceptada; el nombre del revisor figura en la ficha |

## Cómo se construye una plantilla

| Regla | Por qué |
|---|---|
| Una plantilla por cada método presente en el corpus; nunca una plantilla sin uso. | Una plantilla vacía no ayuda a ningún extractor y recarga el vocabulario. |
| Cada parámetro tiene una etiqueta, una unidad canónica, un nivel (esencial o recomendado), un paso, una justificación de 2 a 6 frases y fuentes. | El químico debe saber por qué se pide un parámetro, no solo que se pide. |
| Esencial = sin él no se puede repetir la síntesis o se obtiene otro producto. | Esta definición de la reproducibilidad es la que sirve de prueba. |
| Ninguna afirmación sin fuente; un parámetro sin fuente lo declara (`source: aucune`). | Una fuente aproximada haría creer en una prueba que no existe. |
| Tipos de fuente distintos: artículo, revisión, libro, norma, recomendación, nota técnica. | Una nota de fabricante no tiene el peso de una norma ISO. |
| Los DOI deben comprobarse en Crossref (aún no se ha hecho); una fuente inventada obliga a rehacer la plantilla. | Los agentes pueden producir referencias verosímiles pero falsas. |
| Los puntos que un agente no puede resolver por sí solo se enumeran y los decide el autor. | Las fronteras entre métodos son elecciones, no hechos. |

### Los nombres

| Regla | Por qué |
|---|---|
| **Un nombre = un sentido físico**: misma magnitud, misma unidad. `concentration` pasa a ser `molar_concentration` y `mass_concentration`. | Dos valores con el mismo nombre deben poder compararse sin conversiones dudosas. |
| El extractor copia la unidad del artículo; el código convierte a SI en un campo aparte. | Una conversión hecha por el agente (rpm a × g) requeriría un dato ausente: se lo inventaría. |
| Se rechazan los nombres genéricos (`other`, `method`, `measurement_conditions`). | Un cajón de sastre oculta varias magnitudes en una sola casilla. |
| Un nombre nuevo se acepta con su definición, y después se revisa y se fusiona en la auditoría. | El vocabulario crece sin crear sinónimos. |
