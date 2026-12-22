<!-- langues --><p align="center"><a href="../../../en/grids/measurements/chromatography_ms.md">English</a> · <a href="../../../../grilles/mesures/chromatography_ms.md">Français</a> · <b>Español</b></p>

# Cromatografía y espectrometría de masas (GC, HPLC, LC-MS/MS, GC-MS, cromatografía de exclusión por tamaño)

`chromatography_ms` · [Volver a las plantillas de medida](README.md)

> Separa y después identifica y cuantifica las moléculas de una mezcla (GC, HPLC, masas).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 8 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Commission européenne, SANTE/11312/2021 v2, Analytical quality control and method validation procedures for pesticide residues analysis in food and feed, en vigueur au 1er enero 2024. | norma | [enlace](https://food.ec.europa.eu/document/download/d4786faf-c574-4222-a5c6-45086b3920b8_en) | todavía no |
| R2 | Matuszewski B. K., Constanzer M. L., Chavez-Eng C. M., Strategies for the assessment of matrix effect in quantitative bioanalytical methods based on HPLC−MS/MS, Analytical Chemistry 75 (2003) 3019–3030. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ac020361s) | todavía no |
| R3 | ISO 16014-1:2019, Plastics — Determination of average molecular weight and molecular weight distribution of polymers using size-exclusion chromatography — Part 1: General principles, ISO, 2019. | norma | [enlace](https://committee.iso.org/standard/74995.html) | todavía no |
| R4 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 junio 2024). | norma | [enlace](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | todavía no |
| R5 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recomendación | [DOI](https://doi.org/10.1351/pac199567101699) | todavía no |

## Explicación

Los componentes de una mezcla se separan por su reparto entre una fase estacionaria (columna) y una fase móvil (gas portador en GC, disolvente en HPLC) y después se detectan (ionización de llama, conductividad térmica, UV, índice de refracción, espectrometría de masas). El tiempo de retención y, en espectrometría de masas, los iones observados identifican los compuestos; el área del pico, referida a una calibración, da su cantidad. En la cromatografía de exclusión por tamaño, la separación se produce por tamaño hidrodinámico y da la distribución de masas molares de un polímero.

**Qué cubre la plantilla.** Incluye: cuantificación de los productos de un ensayo catalítico o fotocatalítico, de residuos de plaguicidas y de fármacos liberados por un soporte, de ligandos o monómeros; GC, GC-MS, HPLC-UV, LC-MS/MS en MRM, cromatografía iónica, SEC/GPC. Excluye: la realización del propio ensayo catalítico o de liberación (plantillas catalytic_test, release_test), que remite aquí para el análisis; la espectrometría de masas sin separación para análisis elemental (ICP-MS, plantilla elemental_analysis); TOC (plantilla TOC_analysis).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Concentración residual de un analito en una matriz** `residue_concentration` | mg/kg | Área del pico convertida mediante calibración en matriz o con patrón interno, referida a la masa de matriz extraída y, en su caso, corregida por la recuperación. Hipótesis: recuperación y efecto matriz evaluados (SANTE), identificación confirmada. | R1, R2 |
| **Semivida de disipación de un residuo** `dissipation_half_life` | días | Ajuste de una cinética de primer orden C = C0·exp(−kt) a las concentraciones medidas a lo largo del tiempo, t1/2 = ln 2/k. Hipótesis de orden uno; puede ser necesario un ajuste bifásico. No se ha identificado en este lote ninguna fuente de método específica (por completar). |  |
| **Recuperación** `analytical_recovery` | % | Cantidad hallada respecto a la añadida a una matriz blanco fortificada, a varios niveles; la guía SANTE la define como recuperación aparente (sesgo relativo = recuperación − 100 %). | R1, R2 |
| **Límite de cuantificación** `limit_of_quantification` | mg/kg o µg/L | Nivel más bajo validado con recuperación y precisión aceptables (enfoque SANTE), o 10σ/S (ICH Q2(R2)); precisar el enfoque. | R1, R4 |
| **Límite de detección** `limit_of_detection` | mg/kg o µg/L | Relación señal/ruido de 3 o 3,3σ/S; debe distinguirse del límite de cuantificación. | R4, R5 |
| **Intervalo lineal** `linear_range` | µg/L | Intervalo de calibración en el que la respuesta es lineal (residuos aleatorios), en disolvente o en matriz según la calibración. | R4 |
| **Sensibilidad (pendiente de la calibración)** `analytical_sensitivity` |  | Pendiente de la recta área–concentración; comparar las pendientes en disolvente y en matriz mide el efecto matriz. | R2, R4 |
| **Tolerancia a los interferentes** `interference_tolerance` |  | Ausencia de señal interferente en el tiempo de retención y las transiciones del analito en los blancos de matriz (especificidad). | R1, R4 |
| **Masas molares medias (Mn, Mw) y dispersidad de un polímero** `molecular_weight` | g/mol | Calculadas a partir de la distribución de elución y de una curva de calibración establecida con patrones estrechos (masas relativas, en equivalentes de poliestireno, por ejemplo) o por dispersión de luz (masas absolutas), según ISO 16014. Hipótesis, en calibración convencional, de un mismo volumen hidrodinámico a igual masa que el patrón. | R3 |
| **Pureza o selectividad (porcentaje de área)** `purity` | % | Porcentaje de área de un pico; solo equivale a una pureza másica si los factores de respuesta son iguales o se corrigen. | R1 |
| **Concentración de un compuesto en disolución (producto, reactivo residual, molécula liberada)** `solution_concentration` | mmol/L | Leída en la calibración (externa o interna); sirve para calcular conversiones, rendimientos y selectividades en los ensayos catalíticos. | R1, R4 |
| **Cantidad de molécula cargada en un soporte** `bioactive_loading` | mg/g | Cuantificación de la molécula extraída del soporte o que queda en el sobrenadante, referida a la masa de soporte; supone una extracción completa o un balance de materia cerrado. | R1 |

## Ajustes

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo de separación y equipo (GC, HPLC/UHPLC, cromatografía iónica, SEC) y acoplamiento**<br/>`chromatography_type` |  | instrumento | El tipo de separación fija lo que puede cuantificarse (volátiles en GC, compuestos polares o termolábiles en HPLC, iones en cromatografía iónica, masas molares en SEC) y los intervalos de concentración. El vocabulario agrupa todas estas variantes en una sola técnica: hay que nombrar la variante. | R1, R3 |
| **Columna (fase estacionaria, longitud, diámetro interno, tamaño de partícula o espesor de película, precolumna)**<br/>`column` |  | instrumento | La fase estacionaria y las dimensiones fijan la selectividad y la eficacia: dos compuestos que coeluyen en una columna C18 se separan en otra fase. Los tiempos de retención solo son transferibles a una columna idéntica. Indicada en 5 medidas v2 de 6. | R1, R2 |
| **Fase móvil (disolventes, proporciones, aditivos, pH) o gas portador**<br/>`mobile_phase`<br/>*solo si: cromatografía líquida* |  | adquisición | En HPLC, la composición y el pH de la fase móvil modifican la retención de los compuestos ionizables y la eficacia de la ionización por electrospray; los aditivos (ácido fórmico, acetato de amonio) condicionan la sensibilidad en LC-MS. En GC, el gas portador (He, H2, N2) fija la eficacia óptima. Indicada en 3 medidas v2 (fuera de plantilla). | R1, R2 |
| **Gas portador (He, H2, N2) y su pureza**<br/>`carrier_gas`<br/>*solo si: cromatografía de gases* |  | adquisición | En HPLC, la composición y el pH de la fase móvil modifican la retención de los compuestos ionizables y la eficacia de la ionización por electrospray; los aditivos (ácido fórmico, acetato de amonio) condicionan la sensibilidad en LC-MS. En GC, el gas portador (He, H2, N2) fija la eficacia óptima. Indicada en 3 medidas v2 (fuera de plantilla). | R1, R2 |
| **Programa de elución (gradiente de disolvente o programa de temperatura del horno)**<br/>`elution_program` |  | adquisición | El gradiente de fase móvil en HPLC y la rampa de temperatura del horno en GC determinan los tiempos de retención y la resolución; sin ellos no se reproducen la identificación por tiempo de retención ni la separación de isómeros. Rara vez se detalla en los artículos de materiales. | R1 |
| **Detector (FID, TCD, UV a λ, índice de refracción, dispersión de luz, espectrómetro de masas y analizador)**<br/>`detector` |  | instrumento | La respuesta depende del detector y del compuesto: un FID responde aproximadamente al número de carbonos, un UV solo a los cromóforos, y se necesita un TCD para H2, CO, O2. Cuantificar por áreas supone factores de respuesta propios del detector. Indicado en 5 medidas v2 de 6. | R1, R3 |
| **Fuente de ionización y polaridad (ESI+, ESI−, APCI, impacto electrónico 70 eV)**<br/>`ionization_mode`<br/>*solo si: detección por espectrometría de masas* |  | adquisición | En espectrometría de masas, la fuente y la polaridad fijan qué compuestos se ven y en qué forma (ion molecular, aductos, fragmentos); la ionización por electrospray es muy sensible a los efectos matriz estudiados por Matuszewski et al. Esencial siempre que haya acoplamiento a masas. Indicada en 1 medida v2 (fuera de plantilla). | R2, R1 |
| **Transiciones seguidas en MRM (ion precursor, ion producto, energía de colisión; cuantificación y confirmación)**<br/>`mrm_transitions`<br/>*solo si: MS/MS en modo MRM* | m/z | adquisición | En LC-MS/MS, la selectividad se basa en las transiciones elegidas y en la relación entre los iones de cuantificación y de confirmación; la guía SANTE lo convierte en un criterio de identificación de residuos. Esencial para cualquier cuantificación en MRM. | R1 |
| **Preparación (toma de muestra, filtración, extracción de tipo QuEChERS, purificación, dilución, conservación)**<br/>`sample_preparation` |  | muestra | En un ensayo catalítico, al tomar la muestra hay que retirar el catalizador y detener la reacción; en un análisis de residuos, la extracción y la purificación fijan la recuperación y el efecto matriz. Una mala preparación da concentraciones sesgadas pese a una calibración perfecta. Indicada en 4 medidas v2 (fuera de plantilla). | R1, R2 |
| **Calibración (patrones externos en disolvente o en matriz, intervalo, número de niveles, factores de respuesta; patrones de masa molar en SEC)**<br/>`calibration` |  | calibración | La concentración se lee en la calibración: una calibración en disolvente puro aplicada a un extracto de matriz ignora el efecto matriz, que la guía SANTE exige evaluar y compensar (calibración en matriz). En SEC, las masas molares son relativas a los patrones (normalmente poliestireno), salvo detección por dispersión de luz (ISO 16014). Indicada en 7 líneas v2 de 10. | R1, R3, R4 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Caudal de fase móvil o de gas portador**<br/>`flow_rate` | mL/min | adquisición | El caudal fija los tiempos de retención y, en LC-MS, la eficacia de desolvatación de la fuente. Indicado en 2 medidas v2 (fuera de plantilla). | R1 |
| **Temperatura de la columna (HPLC, SEC) o del inyector y del detector (GC)**<br/>`measurement_temperature` | °C | adquisición | La retención varía con la temperatura de la columna en HPLC, y la SEC se realiza a temperatura controlada (a veces alta para las poliolefinas); en GC, una temperatura de inyector demasiado baja condensa los compuestos pesados. Indicada en 2 medidas v2 (fuera de plantilla). | R3, R1 |
| **Volumen inyectado y modo de inyección (con división, sin división en GC)**<br/>`injection_volume` | µL | adquisición | El volumen inyectado y la relación de división en GC fijan la cantidad que llega al detector y, por tanto, la sensibilidad y la linealidad; un volumen excesivo deforma los picos. Indicado en 1 medida v2 (fuera de plantilla). | R1 |
| **Condiciones de la fuente (gas y temperaturas de secado, voltaje del capilar, gas de colisión)**<br/>`ms_source_conditions` |  | adquisición | La respuesta en electrospray depende de estos ajustes, que varían de un equipo a otro; sirven sobre todo para reproducir un método en el mismo modelo. Indicadas en 2 medidas v2 (fuera de plantilla). | R2 |
| **Patrón interno (naturaleza, cantidad, patrón marcado isotópicamente)**<br/>`internal_standard` |  | calibración | Un patrón interno corrige las variaciones de inyección y de preparación; en LC-MS, un análogo marcado isotópicamente compensa además el efecto matriz. En GC de productos catalíticos, permite convertir las áreas en cantidades sin depender del volumen inyectado. | R2, R1 |
| **Evaluación del efecto matriz (adición tras la extracción, comparación de pendientes)**<br/>`matrix_effect_assessment` | % | calibración | En electrospray, los coextraídos suprimen o potencian la ionización del analito; Matuszewski et al. proponen comparar disoluciones fortificadas antes y después de la extracción con patrones puros para separar la recuperación de la extracción y el efecto matriz. Sin esta evaluación, una concentración de residuo puede estar sesgada en varias decenas por ciento. | R2, R1 |
| **Criterios de identificación (ventana de tiempo de retención, relación de iones, espectro de biblioteca)**<br/>`identification_criteria` |  | tratamiento de datos | La asignación de un pico a un compuesto se basa en la concordancia del tiempo de retención con un patrón y, en masas, en los iones y sus relaciones; la guía SANTE fija estos criterios para los residuos. Para productos de degradación desconocidos, una simple coincidencia con una biblioteca GC-MS no es más que una hipótesis. | R1 |
| **Repeticiones (inyecciones, preparaciones independientes)**<br/>`replicates` |  | adquisición | La precisión (desviación estándar relativa) y los límites de detección se calculan sobre repeticiones declaradas; la guía SANTE e ICH Q2(R2) las consideran elementos de validación. Rara vez se indican en los artículos de materiales. | R1, R4 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Guía europea de validación y control de calidad de los análisis de residuos por cromatografía: calibración, efecto matriz, recuperación aparente, criterios de identificación (tiempo de retención, iones), límites de cuantificación. No se ha consultado ningún manual de cromatografía en este lote.
- **R2**: Método de referencia para separar la recuperación de la extracción y el efecto matriz (fortificación antes y después de la extracción, patrones puros); nociones de efecto matriz absoluto y relativo.
- **R3**: Principios de la SEC: instrumentación, calibración con patrones poliméricos o detección por dispersión de luz (parte 5), cálculo de las masas molares medias y de las distribuciones, informe de ensayo. Título completo reconstruido a partir de las fichas de los organismos de normalización: por verificar.
- **R4**: Validación: especificidad, linealidad, exactitud, precisión, límites de detección y de cuantificación.
- **R5**: Definiciones IUPAC de los límites de detección y de cuantificación.

</details>
