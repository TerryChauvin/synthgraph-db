<!-- langues --><p align="center"><a href="../../../en/grids/measurements/optical_microscopy.md">English</a> · <a href="../../../../grilles/mesures/optical_microscopy.md">Français</a> · <b>Español</b></p>

# Microscopía óptica (campo claro, campo oscuro, luz polarizada, contraste interferencial, reflexión o transmisión)

`optical_microscopy` · [Volver a las plantillas de medida](README.md)

> Muestra la forma y el tamaño de objetos del orden del micrómetro o mayores, con luz.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 6 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| O1 | Murphy D. B., Davidson M. W., Fundamentals of Light Microscopy and Electronic Imaging, 2e éd., Wiley-Blackwell, 2012. | libro de referencia | [DOI](https://doi.org/10.1002/9781118382905) | todavía no |
| O2 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | norma | [enlace](https://www.iso.org/standard/51257.html) | todavía no |
| O3 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | norma | [DOI](https://doi.org/10.1520/E0112-24) | todavía no |
| O4 | Blake P., Hill E. W., Castro Neto A. H., Novoselov K. S., Jiang D., Yang R., Booth T. J., Geim A. K., Making graphene visible, Applied Physics Letters 91 (2007) 063124. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1063/1.2768624) | todavía no |
| O5 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/nmeth.2089) | todavía no |
| O6 | Geim A. K., Novoselov K. S., The rise of graphene, Nature Materials 6 (2007) 183. | revisión | [enlace](https://arxiv.org/pdf/cond-mat/0702595) | todavía no |

## Explicación

Un objetivo forma una imagen ampliada de la muestra iluminada en transmisión o en reflexión; el contraste procede de la absorción, la reflexión, la birrefringencia (luz polarizada), la dispersión (campo oscuro) o diferencias de camino óptico (contraste de fases, contraste interferencial). La resolución lateral está limitada por difracción a unos 0,61 λ/AN, es decir, 0,2 a 0,3 µm en el mejor caso con luz visible. La técnica sirve para observar y medir objetos de unos micrómetros o más (cristales, granos, fibras, láminas 2D sobre sustrato), identificar fases birrefringentes o cristalinas líquidas y estimar el número de capas de láminas 2D por su contraste óptico.

**Qué cubre la plantilla.** Incluye: microscopía óptica directa o invertida, estereomicroscopio, observación en reflexión de láminas sobre sustrato, observación entre polarizadores cruzados, medida de tamaños por análisis de imagen, metalografía óptica. Excluye: la microscopía de fluorescencia y confocal usada en ensayos biológicos (biological_test), la microscopía Raman o de fotoluminiscencia (Raman, PL), la perfilometría óptica (profilometry).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Morfología (forma de cristales, granos, láminas; texturas en luz polarizada)** `morphology` |  | Observación cualitativa; limitada a objetos de tamaño superior a la resolución (≈ 0,61 λ/AN); las texturas birrefringentes entre polarizadores cruzados indican un orden orientacional. | O1 |
| **Tamaño de objetos micrométricos o de granos** `particle_size` | µm | Estadística de un descriptor medido sobre N objetos tras calibración con un micrómetro objetivo (ISO 13322-1); tamaño medio de grano por interceptos o planimetría (ASTM E112). | O2, O3 |
| **Número de capas de láminas 2D estimado por contraste óptico (extensión propuesta)** `thickness_layers` |  | Contraste óptico lámina/sustrato comparado con un modelo de Fresnel o con láminas calibradas, para un espesor de SiO2 y una longitud de onda dados (Blake et al.); el vocabulario aún no asigna thickness_layers a la microscopía óptica. | O4 |
| **Relación de aspecto de cristales, fibras o láminas (extensión propuesta)** `aspect_ratio` |  | Longitud / anchura medidas objeto por objeto; no asignada a esta técnica en el vocabulario actual. | O2 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Modo de observación: campo claro u oscuro, transmisión o reflexión, polarizadores cruzados (con o sin lámina), contraste de fases, contraste interferencial (DIC)**<br/>`illumination_mode` |  | adquisición | El modo cambia lo que se ve: una fase birrefringente o una textura de cristal líquido solo aparece entre polarizadores cruzados, un objeto transparente es casi invisible en campo claro y visible en contraste de fases, una lámina sobre sustrato solo es visible en reflexión por interferencia. Una conclusión sobre fase o morfología está ligada al modo empleado. | O1, O4 |
| **Objetivo: aumento, apertura numérica, inmersión (aire, aceite)**<br/>`objective` |  | instrumento | La apertura numérica fija la resolución (≈ 0,61 λ/AN) y la profundidad de campo: un tamaño de unos cientos de nanómetros medido con el objetivo × 10 no está resuelto. Para el contraste óptico de láminas 2D, la apertura numérica cambia además el ángulo medio de incidencia y, por tanto, el contraste calculado. El aumento del objetivo suele indicarse; su apertura, rara vez. | O1, O4 |
| **Calibración de la escala con un micrómetro objetivo (retícula certificada) para cada objetivo**<br/>`calibration` |  | calibración | Las barras de escala que inserta el software suponen una calibración hecha con el mismo objetivo, el mismo adaptador y la misma cámara; un cambio de adaptador falsea todos los tamaños. ASTM E112 e ISO 13322-1 hacen de la calibración con un micrómetro objetivo una etapa obligatoria. | O3, O2 |
| **Preparación: dispersión en portaobjetos (medio, cubreobjetos), depósito de láminas sobre sustrato, corte, pulido y ataque metalográfico**<br/>`sample_preparation` |  | muestra | En granos, el pulido y el ataque químico revelan los bordes y condicionan la medida del tamaño (ASTM E112); en partículas, la dispersión decide si están aisladas o agregadas; en láminas, el sustrato y su limpieza condicionan su visibilidad. Citada en una de las 2 medidas v2. | O3, O2 |
| **Láminas 2D: sustrato de observación y espesor de la capa dieléctrica (SiO2 de 90 o 300 nm sobre Si, otro)**<br/>`substrate` |  | muestra | El contraste de una lámina de grafeno sobre SiO2/Si procede de una interferencia en la capa de óxido: Blake et al. muestran que depende mucho del espesor de SiO2 y de la longitud de onda, con óptimos hacia 90 y 280–300 nm; Geim & Novoselov señalan que una monocapa puede volverse invisible con 315 nm en lugar de 300 nm. El número de capas estimado por contraste óptico no tiene sentido sin este espesor. | O4, O6 |
| **Número de objetos medidos y de campos analizados**<br/>`particles_counted`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | Como en toda granulometría por imagen, la precisión depende del número de objetos: la nota de ISO 13322 (edición de 2004) indica miles de objetos para una media en volumen repetible; ASTM E112 fija un número mínimo de interceptos o de granos por campo y un número de campos. | O2, O3 |
| **Método de medida: manual, umbralizado automático, interceptos o planimetría (granos), software (ImageJ)**<br/>`size_analysis_method`<br/>*solo si: tamaño de partícula medido en las imágenes* |  | tratamiento de datos | El método de los interceptos y el método planimétrico de Jeffries no dan la misma magnitud; ASTM E112 da las conversiones. En partículas, el umbral fija el borde. El software y el procedimiento permiten rehacer la medida. | O3, O5, O2 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Aumento total o anchura de campo y tamaño de píxel de la cámara**<br/>`magnification` |  | adquisición | El aumento total (objetivo × tubo × cámara) solo es útil convertido en tamaño de píxel sobre la muestra; este es el que acota la precisión de una medida de tamaño en la imagen. ISO 13322-1 pide una resolución suficiente para separar las partículas en contacto. | O2, O1 |
| **Luz blanca o filtro monocromático (longitud de onda, anchura de banda), fuente**<br/>`illumination_wavelength` | nm | adquisición | El contraste óptico de una lámina delgada varía con la longitud de onda: un filtro verde o azul hace visibles láminas invisibles con luz blanca sobre algunos óxidos (Blake et al.). La longitud de onda fija además el límite de resolución. | O4, O1 |
| **Cámara: tipo, número de píxeles, ajustes de exposición y de balance de blancos**<br/>`detector` |  | instrumento | Una medida de contraste óptico (relación de intensidades lámina/sustrato) exige una respuesta lineal de la cámara y una exposición fija; la compresión y el balance de blancos automático falsean estas relaciones. Para una simple observación morfológica, la cámara importa poco. | O1, O4 |
| **Magnitud medida: diámetro equivalente, Feret, longitud y anchura, tamaño lateral de lámina, número de tamaño de grano ASTM**<br/>`size_descriptor` |  | tratamiento de datos | Las láminas y los cristales rara vez son isótropos; ISO 13322-1 define los descriptores, ASTM E112 el número de tamaño de grano. Un tamaño sin descriptor no se compara con un tamaño de MEB o de difracción láser. | O2, O3 |
| **Láminas 2D: cálculo del contraste óptico (C = (I_substrat − I_feuillet)/I_substrat), canal de color, referencia de calibración del número de capas**<br/>`optical_contrast_method` |  | tratamiento de datos | Blake et al. muestran que el contraste medido puede servir de herramienta cuantitativa del número de capas, siempre que se compare con un modelo de Fresnel o con láminas calibradas (AFM, Raman) sobre el mismo sustrato y en el mismo canal. Un número de capas «estimado por contraste» sin esta referencia no es más que una indicación. | O4 |
| **Software de adquisición y análisis de imágenes**<br/>`software` |  | tratamiento de datos | El análisis de imágenes (umbralizado, separación, medida) depende de los algoritmos del software; ImageJ es el más citado y permite publicar la macro empleada. | O5 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **O1**: Obra de referencia de la microscopía óptica: formación de imágenes, objetivos y apertura numérica, resolución, modos de contraste (campo oscuro, fases, DIC, polarización), cámaras e imagen digital.
- **O2**: Norma de granulometría por análisis de imágenes estáticas (ópticas o electrónicas): calibración, resolución, partículas en contacto, recuento completo de píxeles; la nota de la edición de 2004 da los números de partículas necesarios (más de 6 000 para una media en volumen, más de 61 000 para un D90, σg = 1,6).
- **O3**: Métodos de comparación, planimétrico y de interceptos para el tamaño de grano, calibración, preparación de micrografías, estadística y conversiones; aplicable a materiales no metálicos de aspecto semejante.
- **O4**: Muestra que la visibilidad óptica del grafeno depende mucho del espesor de SiO2 y de la longitud de onda (óptimos hacia 90 y 300 nm), modela el contraste con las leyes de Fresnel y lo utiliza para contar capas; versión arXiv libre.
- **O5**: Referencia del software ImageJ.
- **O6**: Indica que el descubrimiento del grafeno se basó en su visibilidad en microscopía óptica sobre un espesor de SiO2 bien elegido, y que una diferencia del 5 % (315 nm en lugar de 300 nm) vuelve invisible una monocapa. Paginación final vista en bibliografías (Nat. Mater. 6, 183); DOI no recogido.

</details>
