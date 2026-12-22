<!-- langues --><p align="center"><a href="../../../en/grids/measurements/EDS.md">English</a> · <a href="../../../../grilles/mesures/EDS.md">Français</a> · <b>Español</b></p>

# Espectroscopía de rayos X por dispersión de energía (EDS/EDX) en SEM y TEM

`EDS` · [Volver a las plantillas de medida](README.md)

> Identifica y cuantifica los elementos de una zona vista en el microscopio electrónico.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 10 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| D1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | libro de referencia | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | todavía no |
| D2 | ISO 22309:2011, Microbeam analysis — Quantitative analysis using energy-dispersive spectrometry (EDS) for elements with an atomic number of 11 (Na) or above, 2e éd. | norma | [enlace](https://www.iso.org/standard/57850.html) | todavía no |
| D3 | Newbury D. E., Ritchie N. W. M., Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35 (2013). | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/sca.21041) | todavía no |
| D4 | Cliff G., Lorimer G. W., The quantitative analysis of thin specimens, Journal of Microscopy 103 (1975) 203–207. | artículo fundacional | sin enlace | todavía no |
| D6 | ISO 15632:2021, Microbeam analysis — Selected instrumental performance parameters for the specification and checking of energy-dispersive X-ray spectrometers. | norma | [enlace](https://webstore.ansi.org/standards/iso/iso167002016) | todavía no |
| D7 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revisión | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | todavía no |

## Explicación

El haz de electrones de un SEM, un TEM o un STEM ioniza las capas internas de los átomos; los rayos X característicos emitidos (líneas K, L, M) se recogen con un detector semiconductor (hoy sobre todo de deriva de silicio, SDD) que mide su energía. Las líneas identifican los elementos, y sus intensidades dan tras la corrección la composición (en porcentaje en masa o atómico) en un punto, en una zona, a lo largo de una línea o en mapa. En una muestra masiva en SEM, la cuantificación pasa por correcciones de matriz (ZAF, φ(ρz)); en una lámina delgada en TEM, por la relación de Cliff-Lorimer o el método ζ.

**Qué abarca la plantilla.** Incluye: análisis puntuales, de zona, en línea y mapas EDS en SEM y TEM/STEM, cualitativos o cuantitativos, con o sin patrones. Excluye: la espectrometría por dispersión de longitud de onda (WDS, microsonda), EELS, la fluorescencia de rayos X (XRF, incluida en elemental_analysis) y XPS. Los ajustes de la imagen asociada corresponden a las plantillas SEM y TEM.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Composición elemental local o media (porcentaje en masa o atómico, relaciones atómicas, mapas)** `elemental_composition` | % en masa; % atómico | Intensidades netas de las líneas (tras restar el fondo de frenado y deconvolucionar los solapamientos) convertidas en concentraciones mediante correcciones de matriz ZAF o φ(ρz) en SEM, o mediante factores k (C_A/C_B = k_AB·I_A/I_B, Cliff-Lorimer) en TEM; cuantitativo para Z ≥ 11 en una superficie plana y homogénea, semicuantitativo para elementos ligeros y muestras rugosas. Un mapa informa sobre la distribución, no sobre un contenido preciso por píxel. | D2, D3, D4, D1 |
| **Ausencia de elementos extraños detectables** `purity` |  | Ausencia de líneas de otros elementos por encima del límite de detección (del orden de 0,1 a 1 % en masa según el elemento y el tiempo de conteo); las líneas del soporte (Cu de la rejilla, Si del sustrato, Au de la metalización) deben excluirse explícitamente. | D2, D1 |

## Ajustes

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tensión de aceleración**<br/>`accelerating_voltage` | kV | adquisición | Una línea solo se excita eficazmente si la energía de los electrones supera claramente su energía crítica: a 5 kV las líneas K de los metales de transición no se excitan y hay que recurrir a las líneas L, a menudo superpuestas; a 20 kV el volumen analizado supera el micrómetro e incluye el sustrato bajo una película delgada o una partícula pequeña. Citada en 9 medidas v2 de 31. | D1, D3 |
| **Estado de la muestra analizada: superficie plana pulida, polvo compactado, partículas aisladas, película sobre sustrato, lámina delgada y su espesor**<br/>`specimen_geometry` |  | muestra | Las correcciones de matriz suponen una superficie plana, pulida y homogénea en todo el volumen de interacción; en un polvo rugoso, una partícula más pequeña que ese volumen o una película delgada, la cuantificación estándar es errónea y a menudo da totales y relaciones aberrantes. La ISO 22309 y Newbury & Ritchie insisten en esta condición, que la mayoría de los artículos de química de materiales ignoran. | D2, D3 |
| **Metalización: naturaleza y espesor (carbono, oro, platino)**<br/>`conductive_coating`<br/>*solo si: muestra no conductora* | nm | muestra | La capa conductora absorbe parte de los rayos X de baja energía, añade sus propias líneas (Au M, Pt M superpuestas a P K y Zr L) e impide determinar el elemento depositado (carbono). El depósito debe ser idéntico en patrones y muestra para un análisis con patrones. | D1, D2 |
| **Tipo y tamaño de la zona analizada: punto, zona (dimensiones), línea, mapa (píxeles, tiempo por píxel), número de zonas**<br/>`analysis_area` | µm | adquisición | Un análisis puntual en una partícula elegida no describe la composición media de un polvo heterogéneo; un mapa muestra la distribución pero cuantifica mal cada píxel. La composición publicada debe decir a qué se refiere y cuántas zonas se promediaron. | D2, D1 |
| **Método de cuantificación: sin patrones (standardless) o con patrones, corrección ZAF o φ(ρz), Cliff-Lorimer (factores k calculados o medidos), método ζ; normalización al 100 %**<br/>`quantification_method`<br/>*solo si: se indican contenidos cuantitativos* |  | tratamiento de datos | Newbury & Ritchie muestran que el análisis con patrones y SDD es claramente más exacto que los procedimientos sin patrones, cuyas desviaciones quedan ocultas por la normalización al 100 %. En TEM, los factores k calculados (Cliff-Lorimer) son menos exactos que los medidos. La ISO 22309 describe ambos enfoques y apunta a fracciones másicas de hasta el 1 %. El método se omite casi siempre. | D3, D2, D4 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Detector: tipo (SDD, Si(Li)), superficie activa, ventana (sin ventana, polímero ultrafino), número de detectores, resolución en energía (Mn Kα)**<br/>`detector` |  | instrumento | La ventana fija la detección de los elementos ligeros (B, C, N, O); la resolución en energía fija la separación de líneas vecinas (S Kα y Mo Lα, Ti Kβ y V Kα); la superficie activa fija la tasa de conteo y el tiempo de mapeo. La ISO 15632 define los parámetros de rendimiento que deben declararse. Newbury & Ritchie muestran que el SDD ha hecho posibles análisis cuantitativos de calidad si se sigue el procedimiento. | D6, D3 |
| **Ángulo de salida (take-off) y geometría detector–muestra, inclinación de la muestra**<br/>`takeoff_angle` | ° | instrumento | La absorción de los rayos X en la muestra depende del trayecto de salida, fijado por el ángulo de salida; es una entrada obligatoria de las correcciones de matriz, y una superficie rugosa o inclinada lo deja indeterminado, de ahí errores importantes en las líneas de baja energía (O K, Al K). Visto fuera de plantilla en una medida v2. | D1, D2 |
| **Distancia de trabajo (SEM) al valor analítico de la columna**<br/>`working_distance` | mm | instrumento | El ángulo de salida y el ángulo sólido de recogida solo tienen su valor nominal a la distancia de trabajo analítica prevista por el fabricante; fuera de ella, las intensidades y por tanto la cuantificación cambian. Visto fuera de plantilla en una medida v2. | D1 |
| **Corriente de sonda y su estabilidad**<br/>`beam_current` | nA | adquisición | La corriente fija la tasa de conteo y el tiempo muerto; un análisis con patrones supone una corriente idéntica y medida (caja de Faraday) entre patrón y muestra. Una corriente alta calienta y hace migrar iones móviles (Na, K, halógenos) en vidrios y materiales híbridos, lo que falsea su contenido (Egerton et al.). Visto fuera de plantilla en una medida v2. | D1, D7 |
| **Tiempo vivo de conteo (live time) por espectro o tiempo de adquisición de un mapa**<br/>`exposure_time` | s | adquisición | El límite de detección y la incertidumbre estadística dependen del número de cuentas en cada línea: un espectro de unos segundos no permite determinar un elemento minoritario, y un mapa rápido solo muestra los elementos mayoritarios. La ISO 22309 relaciona el tiempo de conteo con la precisión buscada. | D2, D3 |
| **Tiempo muerto o tasa de conteo de entrada**<br/>`dead_time` | % | adquisición | Un tiempo muerto demasiado alto multiplica los picos de apilamiento (suma de dos fotones) y degrada la resolución, lo que crea elementos falsos y falsea las intensidades; las buenas prácticas recomiendan permanecer en el intervalo de funcionamiento lineal del procesado de impulsos descrito por la ISO 15632. | D6, D1 |
| **Número de análisis promediados y dispersión**<br/>`replicates` |  | adquisición | La dispersión entre zonas informa sobre la homogeneidad real del material; un solo análisis no distingue la heterogeneidad de la incertidumbre de medida. | D2 |
| **Calibración en energía (ganancia y cero con Cu, Co) y verificación de la resolución**<br/>`calibration` |  | calibración | Una escala de energía desplazada unos pocos eV hace que la identificación automática atribuya una línea a un elemento equivocado; la ISO 15632 describe la verificación del rendimiento del espectrómetro. Los errores de identificación automática son frecuentes en líneas L y M vecinas. | D6, D3 |
| **Líneas utilizadas para cada elemento (K, L, M), tratamiento de los solapamientos y elementos excluidos o fijados (O por estequiometría, C)**<br/>`analyzed_lines` |  | tratamiento de datos | La elección de la línea cambia la absorción y la precisión; el oxígeno se calcula a menudo por estequiometría en lugar de medirse, lo que debe decirse porque impone una valencia. La ISO 22309 solo cubre los elementos de número atómico igual o superior a 11: los contenidos publicados de C, N, O, F son como mucho semicuantitativos. | D2, D3 |
| **Programa de adquisición y cuantificación (AZtec, Esprit, TEAM, DTSA-II) y versión**<br/>`software` |  | tratamiento de datos | Los programas de los fabricantes implementan bases de datos y correcciones distintas para la cuantificación sin patrones; DTSA-II (NIST) permite simular un espectro y verificar un análisis. Visto fuera de plantilla en una medida v2. | D3, D1 |

> Contenidos de elementos ligeros (C, N, O, B, F) marcados como semicuantitativos (31, ISO 22309).

> Medida SEM o TEM anfitriona: campo linked_measurement de la medida EDS (30).

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **D1**: Obra de referencia sobre microanálisis de rayos X en SEM: generación de rayos X, detectores, identificación de líneas, artefactos (picos de apilamiento, de escape), correcciones de matriz, análisis de partículas y superficies rugosas, mapeo.
- **D2**: Norma del análisis cuantitativo EDS en SEM o microsonda, con o sin patrones, hasta el 1 % en masa, limitada a los elementos a partir del sodio.
- **D3**: Evaluación de la exactitud de la EDS en SEM con detector SDD: buena exactitud del análisis con patrones, desviaciones mayores en los procedimientos sin patrones, condiciones necesarias (superficie plana, voltaje, líneas). Paginación no anotada en la página consultada.
- **D4**: Método de las relaciones de intensidades y de los factores k para la cuantificación EDS en láminas delgadas en TEM. Visto citado en artículos de Microscopy and Microanalysis y de Microscopy (Oxford).
- **D6**: Parámetros de rendimiento de un espectrómetro EDS que deben especificarse y verificarse (resolución en energía, intervalo, tasa de conteo). Título visto en una ficha de ANSI; documento no consultado.
- **D7**: Calentamiento, carga, radiólisis y contaminación bajo el haz, que modifican la composición analizada (migración de iones, depósito de carbono).

</details>
