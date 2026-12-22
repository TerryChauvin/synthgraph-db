<!-- langues --><p align="center"><a href="../../../en/grids/measurements/TEM.md">English</a> · <a href="../../../../grilles/mesures/TEM.md">Français</a> · <b>Español</b></p>

# Microscopía electrónica de transmisión (TEM convencional, alta resolución, STEM) y medida de tamaños por recuento

`TEM` · [Volver a las plantillas de medida](README.md)

> Muestra el interior de las partículas, sus planos atómicos y su tamaño mediante recuento.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 8 recomendados |
| **Fuentes** | 8, de las cuales 0 contrastadas con Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| T1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | libro de referencia | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | todavía no |
| T2 | ISO 21363:2020, Nanotechnologies — Measurements of particle size and shape distributions by transmission electron microscopy, 1re éd. | norma | [enlace](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+21363-2020.pdf) | todavía no |
| T3 | Rice S. B., Chan C., Brown S. C., Eschbach P., Han L., Ensor D. S., Stefaniak A. B., Bonevich J., Vladár A. E., Hight Walker A. R., Zheng J., Starnes C., Stromberg A., Ye J., Grulke E. A., Particle size distributions by transmission electron microscopy: an interlaboratory comparison case study, Metrologia 50 (2013) 663–678. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1088/0026-1394/50/6/663) | todavía no |
| T4 | Pyrz W. D., Buttrey D. J., Particle size determination using TEM: a discussion of image acquisition and analysis for the novice microscopist, Langmuir 24 (2008) 11350–11360. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/la801367j) | todavía no |
| T5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revisión | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | todavía no |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/nmeth.2089) | todavía no |
| T7 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norma | [enlace](https://www.iso.org/standard/51257.html) | todavía no |
| T8 | De Temmerman P.-J., Mast J., Evaluation of a TEM based approach for size measurement of particulate (nano)materials, Materials 12 (2019) 2274. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3390/ma12142274) | todavía no |

## Explicación

Un haz de electrones de 80 a 300 kV atraviesa una muestra delgada (menos de unos 100 nm); la imagen se forma por contraste de amplitud (espesor, masa, difracción) en campo claro u oscuro, por contraste de fase en alta resolución (HRTEM, franjas de red), o, en modo de barrido (STEM), recogiendo los electrones dispersados a grandes ángulos (HAADF, contraste en Z). La TEM da la morfología, el tamaño y la distribución de tamaños de nanopartículas por recuento, las distancias interplanares locales, los defectos y, acoplada a EDS o EELS, la composición local.

**Qué abarca la plantilla.** Incluye: imagen en campo claro y oscuro, HRTEM y transformada de Fourier de la imagen, STEM (HAADF, ABF, BF), tomografía electrónica, crio-TEM de materiales, medida de distribuciones de tamaños y formas por análisis de imagen. Excluido y tratado aparte: la difracción de área seleccionada (SAED), el microanálisis de rayos X (EDS), la microscopía de barrido (SEM, incluido el modo STEM-in-SEM cuando solo sirve para imagen de superficie). EELS no tiene plantilla propia; se añadirá si el corpus la contiene.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Tamaño de partícula** `particle_size` | nm | Estadístico (media o mediana) de un descriptor (diámetro equivalente en área, Feret) medido en N partículas; ponderado en número. Proyección 2D de un objeto 3D; las partículas agregadas o en contacto deben separarse o excluirse. Debe distinguirse del tamaño de cristalito (XRD) y del tamaño hidrodinámico (DLS). | T2, T3, T7 |
| **Dispersión de tamaños** `size_dispersity` | nm; % | Desviación típica o coeficiente de variación de la distribución medida, o parámetro de forma de la ley lognormal ajustada; su precisión depende mucho del número de partículas contadas. | T3, T7 |
| **Morfología (forma, facetas, huecos, núcleo-corteza, agregación)** `morphology` |  | Descripción cualitativa o descriptores de forma (relación de aspecto, circularidad); una imagen 2D no distingue un disco de una esfera sin inclinación o tomografía. | T2, T1 |
| **Relación de aspecto** `aspect_ratio` |  | Longitud / anchura (Feret máximo / mínimo) medidas partícula a partícula y después promediadas. | T2 |
| **Distancia interplanar local (franjas HRTEM, FFT)** `d_spacing` | nm | Distancia media entre franjas medida en un perfil de varios periodos, o inversa de la posición de una mancha de la FFT; exige una calibración de la escala. | T1 |
| **Espesor o número de capas (láminas vistas de canto, cortezas)** `thickness_layers` | nm | Recuento de franjas en los bordes plegados de las láminas o medida del espesor de una corteza en un perfil de intensidad; sujeto al sesgo de selección de los bordes visibles. | T1 |
| **Cristalinidad local (franjas visibles, dominios, fronteras)** `crystallinity` |  | Observación de franjas de red continuas (monocristal), de dominios (policristal) o de ausencia de franjas (amorfo); cualitativo y sensible al daño por irradiación. | T1, T5 |
| **Distancia entre partículas en un ensamblaje** `interparticle_spacing` | nm | Distancia centro a centro o borde a borde medida en pares vecinos; precisar cuál. | T2 |
| **Diámetro de poros observado** `pore_diameter` | nm | Medida directa en imágenes de canales o de poros; muestreo local, debe compararse con la fisisorción. | T1 |
| **Parámetro de red local** `lattice_parameter` | Å | Deducido de distancias de franjas indexadas; precisión limitada por la calibración de la escala. | T1 |
| **Indicios de vacantes (contraste HAADF, distancias ampliadas)** `oxygen_vacancy_evidence` |  | Interpretación de contrastes locales en STEM o de distancias de franjas; debe contrastarse con XPS, EPR o XAS. | T1 |
| **Número de objetos por unidad de superficie** `areal_number_density` | µm⁻² | Recuento de objetos sobre una superficie conocida de imagen calibrada; depende de la preparación en el caso de un polvo disperso. | T2 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tensión de aceleración**<br/>`accelerating_voltage` | kV | instrumento | Fija la longitud de onda, y por tanto la resolución límite y la penetración, así como el tipo de daño: por encima de un umbral propio de cada elemento los átomos se desplazan (caso de átomos ligeros como el carbono de las láminas), por debajo domina la radiólisis de los materiales aislantes y orgánicos (Egerton et al.). Citado solo en 26 medidas v2 de 52. | T1, T5 |
| **Modo de imagen: campo claro, campo oscuro, HRTEM, STEM-HAADF, STEM-ABF, tomografía**<br/>`imaging_mode` |  | adquisición | El contraste, y por tanto el borde aparente de una partícula, depende del modo: en campo claro una partícula cristalina puede parecer más pequeña o más grande según su orientación en condición de difracción, mientras que en HAADF el contraste crece con el número atómico y el espesor. Pyrz & Buttrey muestran que la elección entre campo claro y campo oscuro cambia el contraste partícula/fondo y la distribución de tamaños medida. | T4, T1 |
| **Preparación: disolvente de dispersión, concentración, sonicación (duración, potencia), depósito (gota, inmersión), secado; o corte ultramicrotómico, adelgazamiento iónico, FIB**<br/>`sample_preparation` |  | muestra | La dispersión decide si se observan partículas aisladas o agregados formados al secar (efecto «mancha de café»), lo que cambia la morfología aparente y la posibilidad de contar; la sonicación puede romper láminas o fibras. ISO 21363 y Rice et al. (2013) imponen una preparación que separe las partículas sin selección por tamaño. Citada en 14 medidas v2 de 53. | T2, T3, T8 |
| **Aumento de las imágenes utilizadas para la medida (o tamaño de píxel)**<br/>`magnification` |  | adquisición | El aumento fija el tamaño del píxel y por tanto la resolución de la medida de tamaño: ISO 21363 y Pyrz & Buttrey piden un número mínimo de píxeles por partícula, sin lo cual la umbralización redondea el borde y sesga los tamaños pequeños; a la inversa, un aumento alto reduce el número de partículas por imagen y la estadística. | T2, T4 |
| **Número de partículas medidas para la distribución**<br/>`particles_counted`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | La incertidumbre sobre la media decrece como 1/√N y la de los percentiles mucho más lentamente: la ficha de la norma ISO 13322 (edición 2004) indica que para una distribución lognormal de desviación típica geométrica 1,6 hacen falta más de 6 000 partículas para un diámetro medio en volumen repetible y más de 60 000 para un D90 fiable. Los artículos cuentan la mayoría de las veces unos pocos centenares de partículas como mucho, lo que basta para una media en número pero no para una anchura precisa. Indicado en 3 medidas v2 de 52. | T7, T2, T3 |
| **Método de medida: manual (diámetro trazado a mano) o automático (umbralización, segmentación, separación de partículas en contacto), programa (ImageJ/Fiji, ParticleSizer, DigitalMicrograph)**<br/>`size_analysis_method`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | La elección del umbral fija la posición del borde de una partícula de bajo contraste; la medida manual depende del operador, la automática del tratamiento de las partículas que se tocan. Rice et al. y De Temmerman & Mast muestran que los procedimientos automatizados y documentados reducen la dispersión entre laboratorios. Visto fuera de plantilla en 3 medidas v2. | T3, T8, T6, T4 |
| **Magnitud de tamaño medida: diámetro equivalente en área, diámetro de Feret máximo o mínimo, longitud y anchura, espesor**<br/>`size_descriptor`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | Para partículas no esféricas, los descriptores difieren mucho (un bastón tiene un Feret máximo igual a su longitud y un diámetro equivalente mucho menor); ISO 21363 distingue descriptores de tamaño y de forma. Un «tamaño de partícula» sin descriptor no es comparable con un tamaño DLS, SAXS o BET. | T2, T7 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Microscopio (fabricante y modelo), cañón (LaB6, emisión de campo), corrector de aberración, cámara o detectores**<br/>`instrument_model` |  | instrumento | El modelo y el cañón fijan la resolución puntual y la coherencia: una afirmación de resolución de columnas atómicas o de distancias de 0,1 nm solo es creíble con un instrumento corregido o adecuado. El nombre del microscopio se suele indicar, lo que lo convierte en una referencia para juzgar los demás ajustes omitidos. | T1 |
| **Rejilla soporte: metal (Cu, Ni, Au, Mo), película (carbono continuo, carbono perforado o de encaje, carbono ultrafino, grafeno, Si3N4), tratamiento (plasma, funcionalización)**<br/>`support_grid` |  | muestra | La película soporte añade un ruido de fondo amorfo que dificulta la medida de las partículas más pequeñas y la HRTEM; una rejilla de cobre impide determinar el cobre por EDS. El tratamiento superficial de la rejilla cambia la extensión de la gota y la agregación al secar: Rice et al. utilizan rejillas de silicio funcionalizadas para separar las partículas. | T3, T1 |
| **Calibración del aumento y del tamaño de píxel: réplica de red cruzada, franjas de un cristal conocido, patrón de nanopartículas (RM 8012 oro 30 nm), fecha de la calibración**<br/>`calibration` |  | calibración | El aumento nominal de un TEM puede desviarse varios por ciento del valor real según la excitación de las lentes y la altura de la muestra; ISO 21363 hace de la calibración un paso previo, y Rice et al. emplean el material de referencia NIST RM 8012. Sin calibración, un tamaño medio con precisión de nanómetro no es trazable. | T2, T3 |
| **Dosis o densidad de corriente, modo de baja dosis, tiempo de exposición, enfriamiento del portaobjetos**<br/>`electron_dose` | e⁻/Å² | adquisición | El haz puede hacer crecer, coalescer, reducir o amorfizar las partículas durante la observación (óxidos reducibles, haluros, MOF, nanopartículas de metales nobles): el tamaño medido puede ser el de un producto modificado por la medida. Egerton et al. describen estos mecanismos y Pyrz & Buttrey recuerdan que la elección del aumento fija también la dosis. Casi nunca se indica. | T5, T4 |
| **Número de imágenes y de zonas de la rejilla analizadas, elección de los campos (aleatoria o sistemática)**<br/>`fields_of_view` |  | adquisición | Una distribución de tamaños solo es representativa si las imágenes cubren varias zonas de la rejilla elegidas sin sesgo: las partículas pequeñas se concentran a menudo en el borde de las gotas, las grandes en el centro. Rice et al. verifican la homogeneidad de una imagen a otra mediante análisis de varianza; un artículo que cuenta 100 partículas en una sola imagen solo describe un campo. | T3, T2 |
| **Estadística indicada: media ± desviación típica, mediana, moda, parámetros de una ley ajustada (lognormal, gaussiana), ponderación (número)**<br/>`size_statistic_reported` |  | tratamiento de datos | Las distribuciones de nanopartículas son generalmente asimétricas; Rice et al. encuentran que la ley lognormal es la más adecuada, con incertidumbres de los parámetros menores que la ley normal. «5 ± 1 nm» puede designar una desviación típica, una semianchura o una incertidumbre sobre la media: la definición cambia la interpretación de la dispersión. | T3, T2 |
| **HRTEM: medida de las distancias de franjas (perfil sobre n franjas, transformada de Fourier de la imagen), calibración de la escala con una distancia conocida**<br/>`lattice_fringe_measurement` |  | tratamiento de datos | Una distancia de franjas medida en un solo periodo es imprecisa del orden del tamaño del píxel; el promedio de diez franjas o la posición de las manchas de la FFT es más fiable. Como en SAED, la escala debe calibrarse para atribuir una distancia de 0,35 nm a la anatasa (101) y no a otra fase. Los artículos dan a menudo un valor de tres cifras sin método. | T1 |
| **Temperatura del portaobjetos (ambiente, criogénica) y entorno (TEM ambiental, celda líquida)**<br/>`measurement_temperature` | °C | adquisición | El enfriamiento reduce el daño por radiólisis de los materiales sensibles; una celda líquida o de gas cambia la resolución y puede provocar reacciones inducidas por el haz. Visto fuera de plantilla en una medida v2. | T5 |

<details>
<summary>Qué aporta cada fuente (8)</summary>

- **T1**: Manual de referencia: formación de imágenes (amplitud, fase, contraste Z), HRTEM, STEM, preparación de muestras, calibración, interpretación de franjas.
- **T2**: Norma de medida de las distribuciones de tamaño y forma por TEM: preparación, condiciones de calibración, captura de imágenes, número de partículas a contar, fondo uniforme, descriptores de tamaño y forma, informe; siete estudios de caso.
- **T3**: Comparación de ocho laboratorios con el oro NIST RM 8012 (30 nm) con captura y análisis automatizados: ley lognormal preferida, incertidumbre de la distribución, control de la homogeneidad entre imágenes; base de la norma ISO 21363.
- **T4**: Efecto del modo de imagen (campo claro u oscuro), del aumento y del método de análisis (manual o automático) sobre la resolución, el contraste, el número de partículas, el borde partícula/fondo, el daño y la distribución de tamaños obtenida.
- **T5**: Mecanismos de daño (calentamiento, carga, radiólisis, desplazamiento, pulverización, contaminación) y estrategias de reducción de la dosis.
- **T6**: Referencia del programa ImageJ, el más citado para la medida de tamaños en imágenes.
- **T7**: Norma general de análisis de imagen (óptica o electrónica) para granulometría: calibración, resolución, partículas en contacto; la ficha de la edición de 2004 indica más de 6 000 partículas para un diámetro medio en volumen repetible (σg = 1,6) y más de 61 000 para un D90.
- **T8**: Validación de un procedimiento normalizado (preparación, imagen, análisis con ParticleSizer) con materiales de referencia certificados; muestra que la preparación y la adquisición dominan la incertidumbre frente al análisis de imagen.

</details>
