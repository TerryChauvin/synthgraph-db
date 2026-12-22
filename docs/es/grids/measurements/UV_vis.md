<!-- langues --><p align="center"><a href="../../../en/grids/measurements/UV_vis.md">English</a> · <a href="../../../../grilles/mesures/UV_vis.md">Français</a> · <b>Español</b></p>

# Espectroscopía UV-visible (absorción en disolución, transmisión de películas, reflectancia difusa de polvos)

`UV_vis` · [Volver a las plantillas de medida](README.md)

> Mide la luz absorbida o reflejada, y permite estimar la banda prohibida.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 8 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Tauc J., Grigorovici R., Vancu A., Optical properties and electronic structure of amorphous germanium, physica status solidi (b) 15 (1966) 627–637. | artículo fundacional | [DOI](https://doi.org/10.1002/pssb.19660150224) | todavía no |
| R2 | Zanatta A. R., Revisiting the optical bandgap of semiconductors and the proposal of a unified methodology to its determination, Scientific Reports 9 (2019) 11225. | revisión | [DOI](https://doi.org/10.1038/s41598-019-47670-y) | todavía no |
| R3 | Makuła P., Pacia M., Macyk W., How to correctly determine the band gap energy of modified semiconductor photocatalysts based on UV–Vis spectra, Journal of Physical Chemistry Letters 9 (2018) 6814–6817. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.jpclett.8b02892) | todavía no |
| R4 | Kubelka P., Munk F., Ein Beitrag zur Optik der Farbanstriche, Zeitschrift für technische Physik 12 (1931) 593–601. | artículo fundacional | sin enlace | todavía no |
| R5 | Escobedo-Morales A. et al., Automated method for the determination of the band gap energy of pure and mixed powder samples using diffuse reflectance spectroscopy, Heliyon 5 (2019) e01505. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.heliyon.2019.e01505) | todavía no |
| R6 | Viezbicke B. D., Patel S., Davis B. E., Birnie D. P., Evaluation of the Tauc method for optical absorption edge determination: ZnO thin films as a model system, physica status solidi (b) 252 (2015) 1700–1710. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/pssb.201552007) | todavía no |
| R7 | ASTM E275-08(2022), Standard Practice for Describing and Measuring Performance of Ultraviolet and Visible Spectrophotometers, ASTM International, 2022. | norma | [enlace](https://store.astm.org/e0275-08r22.html) | todavía no |
| R8 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 junio 2024, Agence européenne des médicaments). | norma | [enlace](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | todavía no |
| R9 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recomendación | [DOI](https://doi.org/10.1351/pac199567101699) | todavía no |

## Explicación

Se mide la fracción de luz transmitida o reflejada por la muestra entre unos 200 y 800 nm (a menudo hasta 2500 nm), de donde se obtienen la absorbancia, el coeficiente de absorción o una función de remisión. Las bandas informan sobre las transiciones electrónicas (borde de banda de un semiconductor, plasmón de una nanopartícula metálica, transiciones d-d, transferencia de carga, cromóforos moleculares); en disolución, la ley de Beer-Lambert relaciona la absorbancia con la concentración. La banda prohibida óptica se obtiene del borde de absorción por el método de Tauc, a partir de datos de transmisión o de reflectancia difusa transformados por Kubelka-Munk.

**Qué abarca la plantilla.** Incluye: absorción de disoluciones y dispersiones coloidales, transmisión y reflexión de películas, reflectancia difusa de polvos con esfera integradora, determinaciones colorimétricas y seguimiento de concentración (degradación, adsorción, liberación) cuando se describe la propia medida. Excluye: la fotoluminiscencia (plantilla PL), la elipsometría (se tratará como variante), la medida de la actividad fotocatalítica en sí (plantilla catalytic_test, que remite aquí para la determinación).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Banda prohibida óptica** `band_gap` | eV | Intersección con el eje de energías de la recta ajustada a la parte lineal de (αhν)^(1/n) o de (F(R)hν)^(1/n) en función de hν (Tauc 1966). Hipótesis: bandas parabólicas, tipo de transición conocido, F(R) proporcional a α (dispersión constante, capa gruesa), una sola fase absorbente o línea base adecuada (Makuła et al., Escobedo-Morales et al.). Zanatta propone un ajuste sigmoide del espectro de absorción, menos sensible a la elección del intervalo. | R1, R3, R5, R2 |
| **Máximo o borde de absorción** `absorption_peak` | nm | Lectura directa del máximo (plasmón, excitón, cromóforo) o del punto de inflexión del borde. Hipótesis: absorbancia en el intervalo lineal del equipo, sin salto instrumental en el cambio de lámpara o de detector, medio precisado. | R7 |
| **Transmitancia o reflectancia** `transmittance_reflectance` | % | Relación entre la señal transmitida (o reflejada) y la señal de referencia (blanco, patrón de reflectancia), a una longitud de onda o promediada en un intervalo (por ejemplo visible). El valor depende de la geometría (total o especular) y del patrón. | R7, R4 |
| **Energía de Urbach** `urbach_energy` | meV | Inversa de la pendiente de ln(α) en función de hν en la cola bajo el gap: α = α0 exp(hν/Eu). Hipótesis de una cola exponencial de densidad de estados; requiere α absoluto (espesor conocido) y un intervalo sin absorción de defectos discretos. Zanatta relaciona además el ensanchamiento del borde con el desorden. | R2, R6 |
| **Índice de refracción de una película** `refractive_index` |  | Obtenido de las franjas de interferencia del espectro de transmisión de una película de espesor uniforme sobre sustrato transparente, o de la combinación transmisión/reflexión. Hipótesis: película homogénea y no dispersante, espesor conocido. No se anotó ninguna fuente de método en este lote (por completar). |  |
| **Conductividad óptica** `optical_conductivity` | s−1 | Calculada a partir del coeficiente de absorción y del índice de refracción (σ = αnc/4π en unidades gaussianas). Depende de dos magnitudes a su vez derivadas; solo tiene sentido con α absoluto. No se anotó ninguna fuente de método en este lote (por completar). |  |
| **Concentración determinada en disolución (colorante, ion, molécula liberada)** `solution_concentration` | mg/L o mol/L | Absorbancia en el máximo convertida mediante una recta de calibración (ley de Beer-Lambert A = εlc) establecida con patrones en la misma matriz. Hipótesis: linealidad en el intervalo, sin interferencia espectral del material (partículas residuales, productos de degradación que absorben a la misma longitud de onda). | R8, R7 |
| **Límite de detección de una determinación espectrofotométrica** `limit_of_detection` | mol/L | Habitualmente 3,3σ/S, donde σ es la desviación típica del blanco o de los residuos de la regresión y S la pendiente de la calibración, o una relación señal/ruido de 3; Currie (IUPAC) define las magnitudes y el papel del blanco. Debe indicarse el número de repeticiones del blanco. | R9, R8 |
| **Límite de cuantificación** `limit_of_quantification` | mol/L | Habitualmente 10σ/S o una relación señal/ruido de 10 (ICH Q2(R2)); mismo cálculo y mismas hipótesis que el límite de detección. | R8, R9 |
| **Intervalo lineal de la calibración** `linear_range` | mol/L | Intervalo de concentraciones en el que la respuesta sigue siendo lineal, juzgado por los residuos y no solo por R²; limitado por arriba por la saturación de la absorbancia. | R8 |
| **Sensibilidad (pendiente de la calibración)** `analytical_sensitivity` | L/mol | Pendiente de la recta absorbancia–concentración, igual a εl si se aplica la ley de Beer-Lambert. | R8, R9 |
| **Recuperación de una determinación** `analytical_recovery` | % | Cantidad encontrada sobre cantidad añadida en una matriz adicionada, en %. Mide la exactitud en la matriz real; debe darse con el nivel de adición y el número de repeticiones. | R8 |
| **Tolerancia a especies interferentes** `interference_tolerance` | razón molar | Concentración máxima de una especie coexistente que cambia la respuesta en menos de un umbral fijado por el autor (a menudo ±5 %); el umbral debe precisarse. | R8 |
| **Cantidad de molécula cargada en un soporte, por análisis del sobrenadante** `bioactive_loading` | mg/g | Diferencia entre la cantidad inicial y la cantidad restante en el sobrenadante, determinadas por absorbancia, referida a la masa de soporte. Hipótesis: sin pérdida por adsorción en el vidrio ni degradación, separación completa del sólido antes de la medida. | R8 |
| **Estabilidad (absorbancia o banda de plasmón a lo largo del tiempo)** `retention_stability` | % | Relación entre la absorbancia o la posición de la banda tras un tiempo o un tratamiento y el valor inicial; misma cubeta, misma dilución, mismo blanco. | R7 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Modo de medida (absorbancia en cubeta, transmisión total, reflexión especular, reflectancia difusa con esfera)**<br/>`uv_vis_measurement_mode` |  | adquisición | Un polvo solo se mide correctamente en reflectancia difusa: un espectro de «absorbancia» de una suspensión mezcla absorción y dispersión, lo que desplaza y ensancha el borde. Una película se mide en transmisión (y reflexión) para obtener el coeficiente de absorción. La conversión a banda prohibida (Tauc sobre α, o sobre la función de Kubelka-Munk) depende de este modo; rara vez se enuncia con claridad. | R3, R4, R6 |
| **Preparación (disolución o dispersión, película sobre sustrato, polvo compactado o diluido en BaSO4)**<br/>`sample_preparation` |  | muestra | En reflectancia difusa, la teoría de Kubelka-Munk supone una capa de espesor infinito y un coeficiente de dispersión constante; una capa demasiado fina o un polvo sin diluir y muy absorbente se salen de ese marco. En una película, el sustrato (vidrio, cuarzo, FTO) absorbe por debajo de 300–350 nm y oculta el borde de los óxidos de banda prohibida ancha. La preparación se indica en 19 medidas v2 de 45. | R5, R4 |
| **Patrón de reflectancia (BaSO4, Spectralon, MgO) para la reflectancia difusa**<br/>`reflectance_standard`<br/>*solo si: reflectancia difusa* |  | calibración | La reflectancia de un polvo se mide respecto a un blanco que se supone refleja el 100 %; un blanco envejecido o absorbente en el UV (BaSO4 húmedo, MgO carbonatado) deforma la reflectancia justo donde está el borde de los óxidos. El mismo patrón sirve a menudo de diluyente, lo que cambia la función de remisión. Se indica en una minoría de artículos. | R4, R5 |
| **Paso óptico (cubeta) o espesor de la película**<br/>`optical_path_length`<br/>*solo si: medida en transmisión de una disolución o dispersión* | cm o nm | muestra | El coeficiente de absorción de una película se calcula mediante α = 2,303·A/d: sin el espesor d, la curva de Tauc no tiene escala absoluta y el coeficiente de absorción publicado no es reproducible. En disolución, el paso (1 cm casi siempre) interviene en la ley de Beer-Lambert y en todo coeficiente de extinción. Indicado en 4 medidas v2 (fuera de plantilla). | R6, R2 |
| **Concentración de la muestra medida (disolución, dispersión) o proporción en el diluyente**<br/>`concentration`<br/>*solo si: medida en transmisión de una disolución o dispersión* | mg/mL o mol/L | muestra | La ley de Beer-Lambert solo es lineal en un intervalo de absorbancia limitado (típicamente 0,1 a 1); más allá, la luz parásita del equipo aplana las bandas y desplaza los máximos. En una dispersión, la concentración fija la parte de dispersión de la luz. En una determinación, fija además el intervalo de calibración. Indicada en 1 medida v2 (fuera de plantilla). | R7, R8 |
| **Método de obtención de la banda prohibida (Tauc sobre α o sobre F(R), exponente y tipo de transición, otro método)**<br/>`band_gap_method`<br/>*solo si: se indica la banda prohibida* |  | tratamiento de datos | El método de Tauc representa (αhν)^(1/n) en función de hν con n = 1/2 para una transición directa permitida y n = 2 para una indirecta: elegir el exponente equivocado cambia la banda prohibida en varias décimas de eV. En los polvos, α se sustituye por la función de Kubelka-Munk F(R) = (1 − R)²/2R, suponiendo un coeficiente de dispersión constante. Makuła et al. muestran que un fotocatalizador modificado (sensibilizado, dopado, composite) exige tratar la absorción de la fase añadida antes de extrapolar. El método se indica en 17 medidas v2 de 45, el tipo de transición más raramente. | R1, R2, R5, R3 |
| **Intervalo de energía de la recta extrapolada y tratamiento de la cola de Urbach**<br/>`tauc_fit_range`<br/>*solo si: se indica la banda prohibida* | eV | tratamiento de datos | El valor extrapolado depende del segmento lineal elegido: Viezbicke et al., al reajustar más de cien curvas de Tauc publicadas para ZnO, encuentran una dispersión que solo se estrecha en las curvas de borde nítido, y proponen un criterio de calidad del ajuste. Una cola de absorción bajo el gap (defectos, desorden) o una segunda fase obligan a usar una línea base, como muestran Escobedo-Morales et al. para mezclas de polvos. Este intervalo casi nunca se indica. | R6, R5, R2 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Espectrofotómetro (fabricante, modelo, haz simple o doble) y accesorio (esfera integradora)**<br/>`instrument_model` |  | instrumento | Los espectrofotómetros cambian de lámpara (deuterio/halógena, hacia 320–350 nm) y de detector (fotomultiplicador/InGaAs o PbS, hacia 800–860 nm) durante el barrido: en esas longitudes de onda aparecen saltos o falsas bandas que a veces se interpretan. La esfera integradora (diámetro, revestimiento) fija la calidad de las medidas de reflectancia difusa. ASTM E275 describe cómo verificar el rendimiento de un espectrofotómetro. | R7, R4 |
| **Blanco o línea base (disolvente, sustrato desnudo, disolución de precursor)**<br/>`blank_reference` |  | calibración | En disolución, el blanco elimina la absorción del disolvente y de la cubeta; en una película, la medida del sustrato desnudo permite aislar la capa. Un blanco mal elegido (agua para una dispersión en un tampón, disolución sin el cromógeno para una determinación) desplaza toda la curva de calibración. Citado en 1 medida v2 (fuera de plantilla). | R7 |
| **Intervalo de longitudes de onda barrido**<br/>`wavelength_range` | nm | adquisición | El intervalo debe abarcar todo el borde de absorción y una región transparente de referencia más allá; un barrido que se detiene en 200 nm para una disolución acuosa o en 300 nm a causa del sustrato no permite situar correctamente la recta de Tauc. Indicado en 17 medidas v2 de 45. | R2, R6 |
| **Paso y velocidad de barrido**<br/>`scan_step` | nm | adquisición | Un paso de 1 nm basta para un borde de absorción; un barrido demasiado rápido con una constante de tiempo larga desplaza las bandas estrechas (plasmón, excitones de nanocristales) en el sentido del barrido. Indicado en 4 medidas v2 (fuera de plantilla). | R7 |
| **Anchura de rendija (paso de banda espectral)**<br/>`spectral_resolution` | nm | instrumento | Una rendija ancha aumenta la señal pero ensancha las bandas finas y redondea el borde de absorción, lo que desplaza la banda prohibida aparente hacia energías más bajas. Cuenta sobre todo para los excitones de nanocristales y las bandas de plasmón estrechas. | R7 |
| **Disolvente o medio de dispersión**<br/>`dispersant` |  | muestra | La posición de una banda de plasmón depende del índice del medio, la de una banda de transferencia de carga o de un colorante, de la polaridad y del pH; el disolvente fija además el límite inferior de transparencia (agua hacia 190 nm, tolueno hacia 285 nm). Una comparación de máximos entre artículos requiere el mismo medio. | R7 |
| **Temperatura de medida**<br/>`measurement_temperature` | °C | adquisición | La banda prohibida de los semiconductores disminuye al aumentar la temperatura, y los equilibrios químicos seguidos por colorimetría dependen de la temperatura. Se indica en 4 medidas v2 (fuera de plantilla), casi siempre en determinaciones. | R6 |
| **Programa o procedimiento de ajuste**<br/>`software` |  | tratamiento de datos | Los procedimientos automáticos (GapExtractor, ajuste sigmoide de Zanatta) reducen la arbitrariedad en la elección de la recta; citarlos permite rehacer el cálculo. Indicado en 1 medida v2 (fuera de plantilla). | R5, R2 |

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **R1**: Artículo fundacional de la representación llamada de Tauc para obtener una banda prohibida óptica a partir del borde de absorción.
- **R2**: Crítica de las extrapolaciones de α² y α^1/2 y propuesta de un ajuste sigmoide (Boltzmann) aplicable a gaps directos, indirectos y amorfos; relaciona la anchura del borde con el desorden.
- **R3**: Muestra el error que se comete al extrapolar la curva de Tauc de un fotocatalizador modificado sin tener en cuenta la absorción añadida; procedimiento con línea base.
- **R4**: Teoría de dos constantes (absorción, dispersión) de la reflexión de una capa dispersante, origen de la función F(R) = (1 − R)²/2R utilizada para los polvos.
- **R5**: Muestra que la extrapolación simple de Tauc es inadecuada para muestras con varias fases absorbentes; propone una línea base y un algoritmo (GapExtractor) probados en ZnO-Al2O3, ZnO-CoO y ZnO-CdO. Solo se anotó el primer autor: lista completa por completar.
- **R6**: Reajuste de numerosas curvas de Tauc publicadas para ZnO: dispersión de los gaps según el intervalo de la recta y la forma del borde, criterio de calidad del ajuste.
- **R7**: Descripción de los requisitos de rendimiento espectrofotométrico y verificación de la adecuación de un equipo a un método dado; se dirige sobre todo a los espectrofotómetros dispersivos en transmisión, no a la reflectancia difusa, y no es un ensayo riguroso de intercomparación.
- **R8**: Directriz de validación de un método de análisis: especificidad, linealidad e intervalo, exactitud, precisión, límites de detección y de cuantificación.
- **R9**: Definiciones IUPAC de las capacidades de detección y cuantificación, de la calibración y del papel del blanco.

</details>
