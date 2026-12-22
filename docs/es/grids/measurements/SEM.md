<!-- langues --><p align="center"><a href="../../../en/grids/measurements/SEM.md">English</a> · <a href="../../../../grilles/mesures/SEM.md">Français</a> · <b>Español</b></p>

# Microscopía electrónica de barrido (SEM, FEG-SEM, SEM ambiental)

`SEM` · [Volver a las plantillas de medida](README.md)

> Muestra la forma y el tamaño de los granos en superficie, con un haz de electrones.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 9 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| M1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | libro de referencia | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | todavía no |
| M2 | ISO 16700:2016, Microbeam analysis — Scanning electron microscopy — Guidelines for calibrating image magnification, 2e éd. | norma | [enlace](https://www.iso.org/standard/65375.html) | todavía no |
| M3 | ISO 19749:2021, Nanotechnologies — Measurements of particle size and shape distributions by scanning electron microscopy, 1re éd. | norma | [enlace](https://www.iso.org/standard/66235.html) | todavía no |
| M4 | NIST, SRM NIST Standard Reference Materials Catalog, NIST Special Publication 260-176, édition de enero 2025 (RM 8820, étalon de grossissement pour MEB). | libro de referencia | [enlace](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-176-2025.pdf) | todavía no |
| M5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revisión | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | todavía no |
| M6 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norma | [enlace](https://www.iso.org/standard/51257.html) | todavía no |
| M7 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | norma | [DOI](https://doi.org/10.1520/E0112-24) | todavía no |
| M8 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/nmeth.2089) | todavía no |
| M9 | ASTM E766, Standard Practice for Calibrating the Magnification of a Scanning Electron Microscope (version E766-14(2019)), ASTM International. | norma | [enlace](https://webstore.ansi.org/standards/iso/iso167002016) | todavía no |

## Explicación

Un haz de electrones focalizado (0,5 a 30 kV) barre la superficie de la muestra; la imagen se forma con los electrones secundarios (topografía, muy sensibles a la superficie), los electrones retrodispersados (contraste de número atómico y de orientación) o los electrones transmitidos (modo STEM en el SEM). El SEM da la morfología, el tamaño y la distribución de tamaños de partículas, granos o poros, el espesor de una película en un corte y, acoplado a un espectrómetro de rayos X, la composición local (plantilla EDS). Los cañones de emisión de campo alcanzan una resolución del orden del nanómetro.

**Qué abarca la plantilla.** Incluye: imagen con electrones secundarios y retrodispersados, en alto vacío, vacío parcial o modo ambiental, en polvos, películas, cortes y fracturas; medida de tamaños por análisis de imagen; observación de cortes transversales para el espesor. Excluye: el microanálisis de rayos X (EDS), la difracción de electrones retrodispersados (EBSD, que se añadirá si aparece), la microscopía de haz de iones (FIB) usada solo para preparar láminas (descrita en sample_preparation).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Morfología (forma, textura superficial, agregación, porosidad visible)** `morphology` |  | Observación de imágenes de electrones secundarios; el aspecto depende del voltaje, del detector y de la metalización. | M1 |
| **Tamaño de partícula o de grano** `particle_size` | nm; µm | Estadística de un descriptor medido en N objetos (diámetro equivalente, Feret, intercepto medio para los granos según ASTM E112); limitada por la resolución del cañón y la metalización en objetos de unas decenas de nanómetros. | M3, M7 |
| **Dispersión de tamaños** `size_dispersity` | nm; % | Desviación típica o coeficiente de variación de la distribución medida; depende del número de objetos y del muestreo de los campos. | M3 |
| **Relación de aspecto de hilos, bastones o plaquetas** `aspect_ratio` |  | Longitud / diámetro medidos objeto por objeto; la longitud se subestima si el objeto está inclinado o roto. | M3 |
| **Espesor de una película o capa** `thickness_layers` | nm; µm | Medida en un corte transversal visto de perfil (sin inclinación) o corregida por la inclinación; varios puntos para la uniformidad. | M1 |
| **Número de objetos por unidad de superficie** `areal_number_density` | µm⁻² | Recuento sobre una superficie de imagen calibrada; precisar la superficie total analizada. | M3 |
| **Tamaño de los poros o macroporos visibles** `pore_diameter` | nm; µm | Medida directa en imágenes de superficie o de corte; solo ve los poros abiertos en superficie y por encima de la resolución. | M1 |
| **Formación de una capa de apatita (ensayo SBF)** `apatite_formation` |  | Observación de glóbulos o de una capa de recubrimiento tras la inmersión; cualitativa, debe confirmarse por XRD o EDS (relación Ca/P). | M1 |
| **Respuesta biológica observada (morfología de bacterias o células, adhesión)** `biological` |  | Observación tras la fijación y el secado de las células; la preparación (fijación, deshidratación, secado en punto crítico) condiciona el aspecto. | M1 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Voltaje de aceleración (o energía de aterrizaje con deceleración del haz)**<br/>`accelerating_voltage` | kV | adquisición | El voltaje fija el volumen de interacción: a 20 kV los electrones penetran del orden de un micrómetro y la imagen de partículas pequeñas o películas delgadas se vuelve borrosa y transparente, mientras que a 1–5 kV se ve la superficie más externa con menos carga en los aislantes. El mismo polvo puede así parecer liso o rugoso según el voltaje (Goldstein et al.). Citado solo en 10 medidas v2 de 55. | M1, M5 |
| **Preparación: polvo sobre adhesivo de carbono o dispersión depositada sobre silicio, fractura, pulido, corte transversal (clivaje, FIB, pulido iónico), liofilización o secado en punto crítico de los materiales húmedos**<br/>`sample_preparation` |  | muestra | Un polvo espolvoreado sobre adhesivo muestra agregados, una dispersión diluida depositada sobre un sustrato liso muestra partículas aisladas medibles; un gel secado al aire se colapsa mientras que un gel secado en punto crítico conserva su porosidad. ISO 19749 considera la preparación la primera fuente de diferencias entre medidas. Citada en 20 medidas v2 de 57. | M3, M1 |
| **Metalización: naturaleza (Au, Au-Pd, Pt, C, Ir), método (pulverización catódica, evaporación) y espesor o duración**<br/>`conductive_coating` | nm | muestra | Los aislantes se cargan y dan imágenes deformadas sin un depósito conductor; pero un depósito de oro granuloso de 5 a 20 nm añade su propia textura y engrosa las partículas pequeñas en unas dos veces su espesor, lo que sesga tamaños del orden de 10–50 nm. El carbono estorba menos al EDS de los elementos pesados pero enmascara el carbono de la muestra. A menudo se omite o se cita sin espesor. | M1 |
| **Aumento o anchura de campo y tamaño de píxel de las imágenes medidas**<br/>`magnification` |  | adquisición | El aumento nominal depende del formato de visualización y no se puede comparar entre instrumentos; la anchura del campo y el tamaño del píxel son las magnitudes útiles. ISO 19749 exige suficientes píxeles por partícula para que la segmentación no sesgue los tamaños pequeños. Visto fuera de plantilla en 4 medidas v2. | M3, M2 |
| **Número de partículas, granos o poros medidos**<br/>`particles_counted`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | Como en TEM, la precisión de la media y sobre todo de la anchura depende del número de objetos: la ficha de ISO 13322 (edición 2004) indica miles de partículas para obtener medias en volumen repetibles. Indicado en una sola medida v2 de 55. | M6, M3 |
| **Método de medida: manual o automático (umbralización, segmentación), programa (ImageJ, Nano Measurer), método de interceptos para los granos (ASTM E112)**<br/>`size_analysis_method`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | En una cerámica sinterizada, el tamaño medio de grano por intercepto lineal difiere del diámetro equivalente en área en un factor geométrico (ASTM E112 da las conversiones); en las partículas, el umbral de segmentación fija el borde. Hay que indicar el método para que un tamaño de grano o de partícula sea comparable. | M7, M8, M3 |
| **Magnitud medida: diámetro equivalente en área, Feret máximo o mínimo, longitud y diámetro de hilos, intercepto medio**<br/>`size_descriptor`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | Para objetos no esféricos o agregados, los descriptores dan valores muy diferentes; ISO 19749 los define y exige declarar el que se emplea. Los artículos escriben «average size» sin decirlo. | M3, M6 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Microscopio (fabricante, modelo) y cañón (wolframio, LaB6, emisión de campo)**<br/>`instrument_model` |  | instrumento | Un SEM de filamento de wolframio no resuelve partículas de 10 nm que un SEM de emisión de campo sí resuelve: el menor tamaño medible depende del cañón y de la columna. El modelo suele citarse y sirve para juzgar la credibilidad de un tamaño anunciado. | M1 |
| **Detector: electrones secundarios (Everhart-Thornley, en la lente), electrones retrodispersados, electrones transmitidos (STEM)**<br/>`detector` |  | adquisición | El detector elige el contraste: topográfico en secundarios, químico en retrodispersados (una fase pesada aparece clara), con resoluciones distintas. Un borde de partícula o una distinción entre dos fases solo es interpretable conociendo el detector. A menudo visible en la banda de datos de las imágenes pero rara vez escrito. | M1 |
| **Distancia de trabajo**<br/>`working_distance` | mm | adquisición | Una distancia corta mejora la resolución, una larga la profundidad de campo; condiciona además la eficiencia de los detectores situados en la lente. Figura en la banda de datos de las imágenes y se transcribe fácilmente. | M1 |
| **Corriente de sonda o tamaño de spot, diafragma**<br/>`beam_current` | nA; pA | adquisición | La corriente fija el compromiso entre ruido de la imagen y diámetro de sonda (resolución) y la dosis recibida: una corriente alta carga los aislantes y daña los polímeros y los materiales híbridos (Egerton et al.). | M1, M5 |
| **Modo de vacío: alto vacío, vacío parcial (low vacuum), ambiental (ESEM) con presión y gas**<br/>`chamber_pressure` | Pa | adquisición | El vacío parcial evita metalizar los aislantes y permite observar muestras hidratadas, a costa de una resolución degradada por la dispersión del haz en el gas; una muestra hidratada observada en alto vacío se retrae o se agrieta. Visto fuera de plantilla en una medida v2. | M1 |
| **Calibración del aumento (ISO 16700, ASTM E766) con un material de referencia (NIST RM 8820, redes certificadas)**<br/>`calibration` |  | calibración | La escala de un SEM deriva con la distancia de trabajo, el voltaje y el estado de la columna; ISO 16700 y ASTM E766 describen la calibración con un material de referencia, y el NIST RM 8820 cubre aumentos de menos de 10 a más de 100 000. Sin calibración, una incertidumbre de escala de unos pocos por ciento se suma a todo tamaño publicado. | M2, M4, M9 |
| **Inclinación de la muestra (y corrección de proyección aplicada a alturas o espesores)**<br/>`tilt_angle` | ° | adquisición | Un espesor de película o una altura de nanohilo medidos en una imagen inclinada se acortan en un factor sen o cos del ángulo: sin el ángulo y la corrección, el valor es erróneo en varias decenas de por ciento a las inclinaciones habituales (30–52°). | M1 |
| **Número de imágenes y zonas analizadas, elección de los campos**<br/>`fields_of_view` |  | adquisición | Una imagen «representativa» elegida por el autor no informa sobre la homogeneidad; ISO 19749 exige un muestreo de campos sin sesgo para una distribución de tamaños. Rara vez se indica. | M3 |
| **Estadística indicada: media ± desviación típica, mediana, ley ajustada, histograma**<br/>`size_statistic_reported` |  | tratamiento de datos | La forma de la distribución (a menudo lognormal) y la definición de la incertidumbre cambian la lectura de «120 ± 30 nm»; un histograma con el número de objetos permite juzgar la anchura. | M3 |

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **M1**: Obra de referencia de SEM: interacciones electrón-materia y volumen de interacción, detectores, formación e interpretación de imágenes, preparación, metalización, vacío parcial, microanálisis de rayos X.
- **M2**: Método de calibración del aumento de las imágenes de SEM con un material de referencia (preferiblemente certificado).
- **M3**: Norma de medida de las distribuciones de tamaño y forma de nanopartículas por SEM: preparación, adquisición, análisis de imagen, descriptores, informe.
- **M4**: El RM 8820 sirve para calibrar las escalas X e Y de los SEM, de menos de 10 a más de 100 000 veces, a bajo y alto voltaje, y para medir la no linealidad.
- **M5**: Daños y artefactos bajo el haz en SEM (carga, calentamiento, contaminación hidrocarbonada) y medios para limitarlos.
- **M6**: Análisis de imagen estático para granulometría, válido para imágenes ópticas y electrónicas: calibración, partículas en contacto, número de partículas (órdenes de magnitud citados en la ficha de la edición de 2004).
- **M7**: Métodos de comparación, planimétrico (Jeffries) y de interceptos para el tamaño medio de grano, con conversiones entre medidas; aplicables a cerámicas de estructura semejante.
- **M8**: Referencia del programa ImageJ empleado para medir los tamaños.
- **M9**: Práctica estadounidense de calibración del aumento del SEM, equivalente a ISO 16700; título visto en la ficha de ANSI, documento no consultado.

</details>
