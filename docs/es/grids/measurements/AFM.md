<!-- langues --><p align="center"><a href="../../../en/grids/measurements/AFM.md">English</a> · <a href="../../../../grilles/mesures/AFM.md">Français</a> · <b>Español</b></p>

# Microscopía de fuerza atómica (topografía, espesor de láminas, rugosidad)

`AFM` · [Volver a las plantillas de medida](README.md)

> Una punta sigue la superficie y mide su rugosidad o el espesor de las láminas.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 7 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| A1 | ISO 11952:2019, Surface chemical analysis — Scanning-probe microscopy — Determination of geometric quantities using SPM: Calibration of measuring systems, 2e éd. | norma | [enlace](https://www.iso.org/standard/67552.html) | todavía no |
| A2 | Villarrubia J. S., Algorithms for scanned probe microscope image simulation, surface reconstruction, and tip estimation, Journal of Research of the National Institute of Standards and Technology 102 (1997) 425–454. | artículo fundacional | [DOI](https://doi.org/10.6028/jres.102.030) | todavía no |
| A3 | Nečas D., Klapetek P., Gwyddion: an open-source software for SPM data analysis, Central European Journal of Physics 10 (2012) 181–188. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.2478/s11534-011-0096-2) | todavía no |
| A4 | Nemes-Incze P., Osváth Z., Kamarás K., Biró L. P., Anomalies in thickness measurements of graphene and few layer graphite crystals by tapping mode atomic force microscopy, Carbon 46 (2008) 1435–1442. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.carbon.2008.06.022) | todavía no |
| A5 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | norma | [enlace](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | todavía no |
| A6 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997). | norma | [enlace](https://www.iso.org/standard/72226.html) | todavía no |

## Explicación

Una punta de radio nanométrico, montada en una micropalanca, barre la superficie; la deflexión, o la variación de amplitud y fase de oscilación de la palanca, mantenida constante por un bucle de realimentación que desplaza la punta en z, da un mapa de alturas con una resolución vertical inferior al nanómetro. De él se obtienen el espesor de láminas y películas (escalón), la altura y la forma de nanopartículas y la rugosidad superficial. Los modos de contacto, contacto intermitente (tapping) y no contacto se distinguen por la fuerza aplicada; modos derivados miden propiedades mecánicas, eléctricas o magnéticas.

**Qué abarca la plantilla.** Incluido: imagen topográfica en modo de contacto, contacto intermitente o fuerza pulsada (PeakForce), al aire, en líquido o en atmósfera controlada; medidas de espesor de láminas 2D, altura de partículas y rugosidad. Excluido: las medidas mecánicas cuantitativas (módulo, adhesión, nanoindentación por AFM, a asignar a mechanical_test), los modos eléctricos y magnéticos (KPFM, c-AFM, MFM), que requerirían sus propios ajustes, y la microscopía de efecto túnel.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Rugosidad superficial** `roughness` | nm | Media aritmética (Ra, Sa) o cuadrática (Rq, Sq) de las desviaciones de altura respecto de la superficie de referencia tras nivelado y filtrado (ISO 21920-2 para perfiles, ISO 25178-2 para superficies); depende del tamaño de la zona, del tamaño de píxel y de la punta. | A5, A6, A3 |
| **Espesor de una lámina o película, número de capas** `thickness_layers` | nm | Altura del escalón entre sustrato y lámina (perfil o histograma de alturas), dividida por el espesor de una capa para obtener el número de capas; el espesor aparente de la primera lámina está sesgado por los parámetros de tapping y los adsorbatos (Nemes-Incze et al.). | A4, A1 |
| **Altura de nanopartículas (dimensión fiable) o tamaño lateral (ensanchado por la punta)** `particle_size` | nm | La altura máxima sobre el sustrato es la medida fiable; la anchura lateral es la dilatación del objeto por la punta y debe corregirse o evitarse. | A2 |
| **Morfología superficial** `morphology` |  | Lectura cualitativa del mapa de alturas; formas redondeadas por la convolución de la punta. | A2 |
| **Dispersión de alturas o espesores** `size_dispersity` | nm | Desviación estándar de las alturas medidas en N objetos; precisar N. | A3 |
| **Relación dimensión lateral / espesor de láminas** `aspect_ratio` |  | Relación entre un tamaño lateral (corregido, o de láminas grandes para las que el ensanchamiento es despreciable) y el espesor. | A2 |
| **Número de objetos por unidad de superficie** `areal_number_density` | µm⁻² | Recuento en la zona barrida; precisar la superficie total. | A3 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Modo: contacto, contacto intermitente (tapping), no contacto, fuerza pulsada (PeakForce)**<br/>`afm_mode` |  | adquisición | El modo fija la fuerza ejercida y el mecanismo de contraste: en contacto, una fuerza lateral puede desplazar nanopartículas o desgarrar láminas; en tapping, la altura aparente depende de las fuerzas atractivas y repulsivas, de modo que Nemes-Incze et al. miden en una misma lámina de grafeno espesores aparentes que varían según los parámetros del modo. Citado en 2 medidas v2 de 4. | A4, A1 |
| **Sonda: material (Si, Si3N4, recubierta), radio nominal de la punta, constante elástica y frecuencia de resonancia de la palanca, referencia comercial**<br/>`probe` | nm; N/m; kHz | instrumento | La imagen es la dilatación de la superficie por la forma de la punta: un objeto más estrecho que la punta aparece ensanchado por el radio de esta, de modo que las anchuras laterales de las nanopartículas se sobrestiman mientras que sus alturas siguen siendo correctas (Villarrubia 1997). La rigidez de la palanca fija la fuerza y la elección del modo (palanca blanda para contacto, rígida para tapping). Casi nunca se indica, aunque bastaría la referencia comercial. | A2, A1 |
| **Tamaño de la zona barrida**<br/>`scan_size` | µm | adquisición | La rugosidad depende de la escala de observación: en una superficie autoafín, Rq o Sq crecen con el tamaño de la zona hasta una longitud de correlación; dos valores de rugosidad medidos en 1 × 1 µm² y 10 × 10 µm² no son comparables. Las normas de textura superficial ligan todo parámetro a una escala (filtros y zona de evaluación). A menudo visible en la imagen, rara vez asociado al valor publicado. | A5, A6 |
| **Preparación: sustrato (mica exfoliada, silicio, SiO2/Si, vidrio) y su rugosidad, depósito (gota, spin coating, inmersión), enjuague, secado**<br/>`sample_preparation` |  | muestra | El sustrato debe ser mucho más liso que los objetos medidos: las láminas de 1 nm se miden sobre mica o silicio, no sobre vidrio. Una capa de agua o de residuos de disolvente y tensioactivo atrapada bajo una lámina añade espesor aparente; Nemes-Incze et al. discuten estos efectos para el grafeno sobre SiO2. Visto fuera de plantilla en 2 medidas v2. | A4, A1 |
| **Tratamiento de la imagen: sustracción de plano o de polinomio, alineación de líneas (flatten), filtros, máscaras de exclusión de objetos**<br/>`image_processing` |  | tratamiento de datos | El nivelado de la imagen modifica directamente alturas y rugosidades: un ajuste de plano o polinomio sin máscara en una imagen que contiene una lámina o una partícula crea depresiones artificiales y cambia la altura del escalón; un filtrado paso bajo reduce la rugosidad. Gwyddion y las normas de textura superficial describen estas operaciones, que los artículos resumen como «images were flattened». | A3, A5 |
| **Medida de altura o espesor: perfil de línea (número de perfiles), histograma de alturas (distancia entre los picos de sustrato y objeto), media sobre varios objetos**<br/>`height_measurement_method`<br/>*solo si: se indica altura o espesor* |  | tratamiento de datos | Un solo perfil sobre el borde de una lámina da un valor sensible al ruido y a los pliegues; la distancia entre los picos del histograma de alturas del sustrato y de la lámina es más robusta. El número de capas deducido de un espesor AFM debe tener en cuenta el desfase de la primera lámina, que Nemes-Incze et al. recomiendan contrastar con otro método. | A4, A3 |
| **Parámetro de rugosidad indicado (Ra, Rq de perfil; Sa, Sq de superficie; Rz, Sz) con zona y filtrado**<br/>`roughness_parameter`<br/>*solo si: se indica rugosidad* | nm | tratamiento de datos | Ra y Rq difieren (Rq ≈ 1,25 Ra para una superficie gaussiana) y el valor depende de la zona y de los filtros; ISO 25178-2 define los parámetros de superficie (Sa, Sq) e ISO 21920-2, que sustituye a ISO 4287, los de perfil. «RMS roughness» sin zona ni tratamiento no es reproducible. | A5, A6 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Consigna de realimentación: amplitud libre y relación de amplitudes (tapping), fuerza normal (contacto), ganancias**<br/>`setpoint` | nm; nN | adquisición | Nemes-Incze et al. muestran que una amplitud libre y una consigna de amplitud mal elegidas son la principal causa de espesores aparentes erróneos de láminas de grafeno en tapping, porque hacen bascular la interacción entre el régimen atractivo y el repulsivo de forma distinta sobre la lámina y sobre el sustrato. Una fuerza demasiado alta en contacto aplasta los materiales blandos. | A4 |
| **Número de puntos por línea y de líneas (tamaño de píxel)**<br/>`image_resolution` | píxeles | adquisición | El tamaño de píxel, cociente entre el tamaño de la zona y el número de puntos, limita la menor longitud de onda de rugosidad y la precisión lateral; 256 puntos en 10 µm dan píxeles de 40 nm, mayores que muchas de las partículas medidas. | A5, A3 |
| **Velocidad de barrido (líneas por segundo)**<br/>`line_scan_rate` | Hz | adquisición | Un barrido demasiado rápido impide que la realimentación siga los escalones y redondea o recorta los bordes, lo que subestima las alturas de escalón y las rugosidades; las imágenes de ida y de vuelta difieren entonces. | A2, A4 |
| **Medio de medida: aire (humedad relativa), líquido, atmósfera inerte**<br/>`relative_humidity` | % | adquisición | Al aire, un menisco de agua entre punta y superficie añade una fuerza capilar que depende de la humedad y modifica las alturas aparentes en tapping; los materiales higroscópicos o los hidrogeles cambian de volumen. Medir en líquido suprime el menisco pero cambia el estado de la muestra. | A4 |
| **Calibración de los ejes x, y, z con redes y escalones de altura certificados (ISO 11952), fecha**<br/>`calibration` |  | calibración | Los escáneres piezoeléctricos presentan no linealidad, histéresis y fluencia; ISO 11952 describe la caracterización y calibración de los ejes para que las medidas geométricas sean trazables al metro. Un espesor de lámina de 0,7 nm solo tiene sentido si el eje z está calibrado con una precisión mejor que unos pocos por ciento. | A1 |
| **Corrección del efecto de la punta (reconstrucción ciega, erosión) o no**<br/>`tip_deconvolution` |  | tratamiento de datos | Las dimensiones laterales de objetos de tamaño comparable al radio de la punta se sobrestiman; Villarrubia describe los algoritmos de reconstrucción de la punta y de erosión de la imagen. Sin corrección, un tamaño lateral AFM de nanopartículas no es comparable con un tamaño MET: solo lo es la altura. | A2 |
| **Software de tratamiento (Gwyddion, NanoScope Analysis, SPIP, WSxM)**<br/>`software` |  | tratamiento de datos | Los programas no aplican los mismos tratamientos por defecto (orden del nivelado, definición de los parámetros); Gwyddion, libre, documenta sus algoritmos. | A3 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **A1**: Caracterización y calibración de los ejes de barrido de los microscopios de sonda de barrido para medidas geométricas trazables, modelo de incertidumbre e informe.
- **A2**: Tratamiento geométrico de la interacción punta-superficie: simulación de la imagen por dilatación, reconstrucción de la superficie por erosión, estimación ciega de la punta; recomendaciones prácticas. Referencia de fondo accesible para los artefactos de punta.
- **A3**: Software libre de referencia para el tratamiento de imágenes de sonda de barrido (nivelado, estadísticas de altura, rugosidad, granos); documenta los algoritmos aplicados.
- **A4**: Muestra que el espesor aparente de láminas de grafeno medido en tapping depende de la amplitud libre y de la consigna, y recomienda contrastar el número de capas con otro método; versión de arXiv en acceso abierto.
- **A5**: Definiciones de los parámetros de textura de superficie (Sa, Sq, Sz…) y de las superficies filtradas (S-L, S-F); menciona el AFM como posible método de medida.
- **A6**: Definiciones de los parámetros de rugosidad de perfil (Ra, Rq, Rz…); sustituye a ISO 4287, todavía citada por la mayoría de los artículos.

</details>
