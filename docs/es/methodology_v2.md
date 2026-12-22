<!-- langues --><p align="center"><a href="../en/methodology_v2.md">English</a> · <a href="../methodologie_v2.md">Français</a> · <b>Español</b></p>

# Metodología V2: plantillas, reglas y un vocabulario

La V2 responde a tres carencias de la V1: parámetros esenciales no definidos, reglas no escritas y nombres libres.

| Cuándo | Lo que se ha hecho |
|---|---|
| Octubre de 2026 | Vocabulario común, probado en 50 publicaciones (partes 1 a 5) |
| Noviembre – diciembre de 2026 | Plantillas de parámetros esenciales por método de síntesis (parte 6) |
| Noviembre – diciembre de 2026 | Reglas del proyecto y reglas del grafo (parte 7) |

No se publicó como base: prepara la V2.1, que añade las plantillas de medida de las propiedades.

## 1. El problema de los nombres libres

En la V1, el agente nombraba libremente los métodos, los parámetros y las propiedades. Solo el 2 % de los métodos y el 15 % de las propiedades llevaban un nombre común. Comparar dos rutas obligaba a adivinar qué nombres querían decir lo mismo.

## 2. Lo que cambia el vocabulario

| Cambio | Cómo |
|---|---|
| **Vocabulario controlado** | El agente elige cada nombre en una lista definida. |
| **Vocabulario ampliable** | Si falta un nombre, primero busca un equivalente y después lo añade con una definición. |
| **Sin nombres cajón de sastre** | El código rechaza `other`, `misc` o `unknown`. |
| **Resultado vinculado a su medida** | Cada propiedad apunta a la técnica y a los ajustes que la proporcionaron. |
| **Literatura aparte** | Los valores que el artículo cita de otros trabajos se separan de sus propios resultados. |

## 3. El vocabulario en cifras

| | |
|---|---|
| Entradas iniciales | 324 |
| Adiciones de los agentes | 153 |
| Entradas tras la revisión y la fusión | 476 |
| Nombres del vocabulario entre acciones, parámetros, propiedades y técnicas | 100 % |

## 4. Resultados sobre las mismas 50 publicaciones

| | V1 (4 pasadas) | Primer ensayo V2 (solo extracción) |
|---|---|---|
| Celdas de tablas recogidas | 71,6 % | 95,6 % |
| Números con unidad recogidos, parte experimental | 95,0 % | 98,5 % |
| Resultados | 3 278 | 5 568 |
| Ajustes de medida extraídos | no previstos | 2 088 |
| Observaciones de la crítica, perímetro común (10 publicaciones) | 84 | 42 |
| Tokens por publicación (mediana) | 640 k | 233 k |

El coste no es comparable pasada por pasada: el de la V1 incluye las dos críticas y la corrección.

## 5. Los seis defectos hallados en el primer ensayo y su solución

| Defecto de la V2 | Medida adoptada |
|---|---|
| Plantillas demasiado pobres para las operaciones corrientes (disolver, añadir, agitar) | Plantillas de referencia por método y por operación |
| Sin sitio para los controles ni las muestras comerciales | Una ruta de tipo «referencia», sin etapas |
| Medidas comunes copiadas en cada ruta | Medidas descritas una sola vez, a nivel del artículo |
| Sin estado «no aplicable» | Un tercer estado para cada casilla |
| Ajustes cajón de sastre en el vocabulario inicial | Ajustes precisos en su lugar |
| Controles del código incompletos | Controles de números y nombres completados |

## 6. Las plantillas de parámetros esenciales

Para cada uno de los 43 métodos de síntesis, una plantilla enumera lo que un químico debe conocer para repetir la operación: 863 parámetros, de ellos 502 esenciales. Cada parámetro lleva:

- un nombre único y una unidad;
- un nivel, esencial o recomendado;
- la etapa en la que se aplica;
- la razón física o química de su presencia, con sus fuentes.

Ejemplo: el grado de llenado del autoclave es esencial en la síntesis hidrotermal, porque de él depende la presión.

## 7. Las reglas

**Reglas del proyecto.** Una cita exacta para cada valor, ningún valor inventado, un nombre = una magnitud, un resultado no es un parámetro.

**Reglas del grafo.** 66 reglas en 10 capítulos: principios, nodos, aristas, esqueleto y plantillas, módulos, ramas, rutas sucesivas, valores múltiples, comparación, gobernanza. Fijan, por ejemplo, que una etapa *consume* entradas y *produce* una muestra. El grafo en sí todavía está por construir sobre la base completa.

El detalle: [reglas de la base](rules.md).

Informe completo: [evaluación de la V2](../../audits/v2/rapport.md). La continuación: [metodología V2.1](methodology_v2_1.md).
