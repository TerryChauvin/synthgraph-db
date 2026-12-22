<!-- langues --><p align="center"><a href="../../../en/grids/measurements/elemental_analysis.md">English</a> · <a href="../../../../grilles/mesures/elemental_analysis.md">Français</a> · <b>Español</b></p>

# Análisis elemental del volumen (ICP-OES, ICP-MS, AAS, XRF, CHNS)

`elemental_analysis` · [Volver a las plantillas de medida](README.md)

> Cuantifica los elementos en toda la muestra, y no solo en superficie (ICP, AAS, XRF, CHNS).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 6 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | US EPA, SW-846 Test Method 3052: Microwave Assisted Acid Digestion of Siliceous and Organically Based Matrices, révision 0, diciembre 1996. | norma | [enlace](https://www.epa.gov/sites/production/files/2015-12/documents/3052.pdf) | todavía no |
| R2 | ISO 11885:2007, Water quality — Determination of selected elements by inductively coupled plasma optical emission spectrometry (ICP-OES), ISO, 2007. | norma | [enlace](https://www.boutique.afnor.org/en-gb/standard/nf-en-iso-11885/water-quality-determination-of-selected-elements-by-inductively-coupled-pla/fa133335/34100) | todavía no |
| R3 | ISO 17294-2:2023, Water quality — Application of inductively coupled plasma mass spectrometry (ICP-MS) — Part 2: Determination of selected elements, ISO, 2023. | norma | [enlace](https://shop.standards.ie/en-ie/standards/iso-17294-2-2023-595578_saig_iso_iso_3329747) | todavía no |
| R4 | Kuveke et al., An international study evaluating elemental analysis, ACS Central Science 8 (2022) 855–863. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acscentsci.2c00325) | todavía no |
| R5 | ISO 12677:2011, Chemical analysis of refractory products by X-ray fluorescence (XRF) — Fused cast-bead method, ISO, 2011. | norma | [enlace](https://www.sis.se/en/produkter/glass-and-ceramics-industries/refractories/sseniso126772011/) | todavía no |
| R6 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023. | norma | [enlace](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | todavía no |
| R7 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recomendación | [DOI](https://doi.org/10.1351/pac199567101699) | todavía no |

## Explicación

Determinación del contenido de elementos en el conjunto de una muestra, y no en su superficie: por espectrometría de emisión óptica o de masas con plasma acoplado inductivamente (ICP-OES, ICP-MS) o por absorción atómica (AAS) tras disolución, por fluorescencia de rayos X (XRF) sobre perla fundida o pastilla, o por combustión y detección de los gases (analizador CHNS/O). Las concentraciones medidas en la disolución o en el sólido preparado se refieren a la masa de muestra mediante una cadena de diluciones y una calibración. Sirve para verificar la estequiometría, la carga de un metal en un soporte, el nivel de dopado, la composición orgánica de un híbrido y las concentraciones liberadas en disolución.

**Qué cubre la plantilla.** Incluye: ICP-OES, ICP-MS, AAS de llama y de horno, XRF de laboratorio, análisis CHNS/O por combustión, determinación de un elemento en un sobrenadante (lixiviación, liberación, adsorción) cuando se describe la medida. Excluye: EDS (microanálisis en microscopio, plantilla EDS), XPS (superficie), valoraciones volumétricas y ensayos colorimétricos (UV_vis), análisis térmico (TGA), TOC (plantilla TOC_analysis).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Contenido o composición elemental del volumen** `elemental_composition` | % en masa o relación molar | w = c·V·f/m (concentración leída en la calibración × volumen × diluciones / masa), y luego conversión en relaciones molares para comparar con la fórmula buscada. Hipótesis: digestión completa, muestra seca y homogénea, calibración adaptada a la matriz. En CHNS, los % de C, H, N comparados con los valores calculados; Kuveke et al. muestran que la tolerancia habitual de ±0,4 % se supera a menudo incluso en compuestos puros. | R1, R2, R4 |
| **Concentración en una disolución (lixiviación, liberación, sobrenadante)** `solution_concentration` | mg/L o µg/L | Lectura directa en la calibración tras dilución, con límite de detección declarado; un valor por debajo del límite de cuantificación debe comunicarse como tal y no como cero. | R3, R7 |
| **Pureza o impurezas** `purity` | % en masa o ppm | Contenidos de impurezas metálicas (ICP) o desviación de los % CHN respecto a los valores teóricos; una concordancia de ±0,4 % es un criterio habitual, pero no una prueba de pureza según Kuveke et al. | R4, R2 |
| **Carga de una molécula o de un grupo injertado estimada por análisis elemental** `bioactive_loading` | mmol/g | Diferencia de contenido en N, S o C entre soporte desnudo y soporte cargado, dividida por el número de átomos del elemento por molécula. Hipótesis: ninguna otra fuente del elemento, muestras secadas del mismo modo. | R4 |
| **Estado de oxidación medio por determinación química** `oxidation_state` |  | Obtenido por valoración (yodometría, permanganato) o a partir de la estequiometría de oxígeno deducida de la composición; depende de la hipótesis de una composición catiónica exacta. No se ha identificado en este lote ninguna fuente de método (por completar). |  |

## Ajustes

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Técnica (ICP-OES, ICP-MS, AAS, XRF, CHNS) y equipo**<br/>`elemental_analysis_technique` |  | instrumento | Las técnicas no tienen ni los mismos límites de detección (del orden de ng/L a µg/L en ICP-MS, claramente más altos en ICP-OES y AAS de llama, unas décimas de % en CHNS) ni las mismas interferencias (espectrales en ICP-OES, isobáricas y poliatómicas en ICP-MS, efectos matriz en XRF). El vocabulario agrupa todas estas técnicas en elemental_analysis: hay que nombrar la variante; si no, no puede evaluarse la exactitud anunciada. | R2, R3, R5 |
| **Masa de muestra analizada o digerida**<br/>`sample_mass` | mg | muestra | El contenido se calcula con w = c·V·f/m: sin la masa, una concentración en disolución no puede convertirse en % en masa. Una masa demasiado pequeña (unos mg para un CHNS) hace que la pesada y la heterogeneidad dominen la incertidumbre; EPA 3052 limita la masa a 0,25–0,5 g para evitar la sobrepresión de los recipientes. Rara vez se indica. | R1, R4 |
| **Secado o activación antes de la pesada (temperatura, duración, vacío)**<br/>`pretreatment` |  | muestra | El agua y el disolvente retenidos en un material poroso o higroscópico (MOF, zeolita, hidróxido, carbono) falsean todos los contenidos en masa y las relaciones C/H/N de un híbrido. Kuveke et al. muestran que las desviaciones entre laboratorios en compuestos puros superan a menudo ±0,4 %: una muestra mal secada las agrava. Casi nunca se precisa. | R4 |
| **Disolución (ácidos, H2O2, HF, fusión alcalina; microondas, temperatura, duración; disolución completa verificada)**<br/>`digestion`<br/>*solo si: análisis en disolución (ICP, AAS)* |  | muestra | Una digestión incompleta subestima los elementos de las fases refractarias: la sílice y los silicatos requieren HF (EPA 3052: ácido nítrico y unos 3 mL de HF en microondas), la alúmina o la zirconia calcinadas resisten al agua regia, el carbono de un soporte puede atrapar metales. Algunos elementos se pierden por volatilización (Hg, As, B, Si en medio HF). La digestión solo se indica en 4 medidas v2 de 17. | R1, R2 |
| **Calibración (patrones, intervalo, adaptación de matriz, adiciones estándar, material de referencia certificado)**<br/>`calibration` |  | calibración | La concentración se lee en una recta de calibración: su intervalo debe abarcar las muestras, y unos patrones sin la matriz ácida o salina de la digestión provocan sesgos de nebulización y de ionización. La exactitud se verifica con un material de referencia certificado o por adiciones estándar. La calibración solo se indica en 3 medidas v2 de 17. | R2, R3, R7 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Volumen final y factores de dilución**<br/>`dilution_factor` | mL | muestra | Las disoluciones de digestión se diluyen para entrar en el intervalo de calibración y reducir la carga de sales y ácidos del plasma; cada dilución multiplica la incertidumbre. Las diluciones forman parte del cálculo del contenido y rara vez se indican. | R2, R3 |
| **Línea de emisión (ICP-OES, AAS) o isótopo medido (ICP-MS), modo de celda de colisión o de reacción**<br/>`analytical_line_or_isotope` | nm o m/z | adquisición | Cada elemento tiene varias líneas o isótopos, expuestos de forma desigual a las interferencias: en ICP-OES, una línea de Fe puede solaparse con la de un dopante; en ICP-MS, ArO+ interfiere con 56Fe y ArCl+ con 75As, de ahí el uso de celdas de colisión. ISO 11885 e ISO 17294-2 regulan la elección y la corrección. Rara vez se indica en los artículos de materiales. | R2, R3 |
| **Patrón interno (Y, Sc, In, Rh…) añadido a todas las disoluciones**<br/>`internal_standard` |  | calibración | Un elemento ausente de la muestra, añadido a concentración constante a los patrones, los blancos y las muestras, corrige la deriva del plasma y los efectos matriz; ISO 17294-2 describe su uso en ICP-MS. Debe elegirse próximo al analito en masa o en energía de excitación. | R3 |
| **Repeticiones (digestiones independientes, lecturas) y blancos de método**<br/>`replicates` |  | adquisición | Las digestiones repetidas revelan la heterogeneidad y las pérdidas; los blancos de método (ácidos, recipientes) miden la contaminación, sobre todo de Na, K, Ca, Zn, Fe a nivel de trazas. El límite de detección se calcula sobre estos blancos (Currie). Indicada en 2 medidas v2 (fuera de plantilla). | R7, R6, R4 |
| **Preparación para XRF (perla fundida: fundente y relación; pastilla prensada; pérdida por calcinación)**<br/>`sample_preparation` |  | muestra | En XRF, la perla fundida (ISO 12677) suprime los efectos de grano y de mineralogía, a costa de una dilución; una pastilla prensada es más sensible pero depende del tamaño de grano. Hay que determinar la pérdida por calcinación para cerrar la composición al 100 %. Esencial cuando se usa XRF. | R5 |
| **Análisis CHNS/O: temperatura de combustión, aditivos (V2O5, WO3), patrón orgánico, número de medidas**<br/>`combustion_conditions` | °C | adquisición | Los materiales inorgánicos ricos en metales o en carburos queman mal y retienen carbono o azufre (carbonatos, sulfatos); un aditivo de combustión y un patrón próximo a la matriz limitan estas desviaciones. Kuveke et al. muestran que, entre 18 proveedores, los resultados en compuestos puros se salen a menudo de ±0,4 %, lo que limita la precisión de las fórmulas deducidas. Esencial para una fórmula obtenida de un CHNS. | R4 |

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Digestión total por microondas (HNO3 con HF, HCl o H2O2) de matrices silíceas y orgánicas; límites de masa y precauciones de presión, material de vidrio prohibido con HF.
- **R2**: Método ICP-OES de referencia (aguas, trasladado a digeridos): elección de las líneas, interferencias espectrales, calibración. Título tomado de la ficha AFNOR (NF EN ISO 11885); edición vigente por verificar.
- **R3**: Método ICP-MS validado: ajustes, calibración en masa, patrón interno, interferencias, sensibilidad. Título completo reconstruido a partir de la ficha del distribuidor: por verificar.
- **R4**: Cinco compuestos orgánicos puros analizados en CHN por 18 proveedores: dispersión a menudo fuera de la tolerancia de ±0,4 % exigida por las revistas; varias editoriales han abandonado desde entonces este criterio. Solo se ha recogido el primer autor.
- **R5**: XRF sobre perla fundida de materias primas y productos refractarios y cerámicas técnicas (0,01 a 99 %): fusión con fundente, calibración, correcciones interelementales, pérdida por calcinación; no cubre los no óxidos.
- **R6**: Validación de un método: exactitud, precisión, linealidad, límites de detección y de cuantificación.
- **R7**: Definiciones IUPAC de la calibración, del blanco y de los límites de detección y de cuantificación.

</details>
