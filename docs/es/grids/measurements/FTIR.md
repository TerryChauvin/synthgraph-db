<!-- langues --><p align="center"><a href="../../../en/grids/measurements/FTIR.md">English</a> · <a href="../../../../grilles/mesures/FTIR.md">Français</a> · <b>Español</b></p>

# Espectroscopía infrarroja por transformada de Fourier (transmisión, ATR, reflexión difusa)

`FTIR` · [Volver a las plantillas de medida](README.md)

> Detecta los grupos químicos por su absorción en el infrarrojo.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 4 esenciales, 9 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | ASTM E1252-98(2021), Standard Practice for General Techniques for Obtaining Infrared Spectra for Qualitative Analysis, ASTM International, 2021. | norma | [enlace](https://store.astm.org/e1252-98r21.html) | todavía no |
| R2 | Shimadzu Corporation, Measurement Methods for Powder Samples (KBr Pellet, Nujol, Diffuse Reflection, ATR), page technique « FTIR Talk » consultée en 2026. | revisión | [enlace](https://www.ssi.shimadzu.com/service-support/technical-support/analysis-basics/ftirtalk/talk8.html) | todavía no |
| R3 | Shimadzu Corporation, Q: How deep does the infrared light penetrate at the position of contact between the prism and sample during ATR measurements?, FAQ FTIR consultée en 2026. | revisión | [enlace](https://www.shimadzu.com/an/service-support/faq/ftir/2/index.html) | todavía no |
| R4 | Chalmers J. M., Mid-Infrared Spectroscopy: Anomalies, Artifacts and Common Errors, dans Chalmers J. M., Griffiths P. R. (dir.), Handbook of Vibrational Spectroscopy, John Wiley & Sons, 2006. | libro de referencia | [DOI](https://doi.org/10.1002/9780470027325.s3101) | todavía no |
| R5 | Harrick N. J., Internal Reflection Spectroscopy, Interscience Publishers, New York, 1967. | artículo fundacional | sin enlace | todavía no |
| R6 | Emeis C. A., Determination of integrated molar extinction coefficients for infrared absorption bands of pyridine adsorbed on solid acid catalysts, Journal of Catalysis 141 (1993) 347–354. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1006/jcat.1993.1145) | todavía no |

## Explicación

Un interferómetro de Michelson modula una radiación infrarroja de banda ancha; la transformada de Fourier del interferograma da el espectro de absorción de la muestra, en general en el infrarrojo medio (4000–400 cm−1). Las bandas corresponden a modos de vibración que hacen variar el momento dipolar: grupos funcionales orgánicos, agua e hidroxilos, carbonatos y nitratos, enlaces metal–oxígeno por debajo de 1000 cm−1. Según el método de muestreo (pastilla de haluro alcalino, reflexión total atenuada, reflexión difusa), la intensidad y a veces la posición de las bandas cambian.

**Qué abarca la plantilla.** Incluye: transmisión (pastilla de KBr o CsI, película, celda líquida), ATR, DRIFTS, infrarrojo in situ con molécula sonda (piridina, CO), microespectroscopía infrarroja. Excluye: Raman (plantilla Raman), infrarrojo cercano e infrarrojo lejano más allá del intervalo del equipo (se tratará como variante), análisis termogravimétrico acoplado (plantilla TGA para la pérdida de masa). La acidez por desorción de NH3 corresponde a TPD_TPR; la acidez por piridina adsorbida seguida por infrarrojo corresponde aquí.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Banda infrarroja (posición, asignación, intensidad)** `ftir_band` | cm−1 | Posición del máximo de absorbancia (o del mínimo de transmitancia) leída en el espectro y después asignada por comparación con tablas o referencias. Hipótesis: sin saturación (absorbancia preferiblemente inferior a 0,7 para seguir siendo lineal), sin desplazamiento ligado al ATR o a la dispersión del índice, sin contribución del KBr ni de la atmósfera. La intensidad solo es comparable con la misma preparación y el mismo modo. | R4, R1, R3 |
| **Cantidad y naturaleza de los centros ácidos (Brønsted, Lewis) por adsorción de piridina** `acidity` | µmol/g | Área integrada de las bandas a 1545 y 1450 cm−1 tras la desorción a una temperatura dada, convertida en cantidad mediante la ley de Beer-Lambert con coeficientes de extinción molar integrados (Emeis 1993): q = A·S/(ε·m), donde S es la superficie de la pastilla y m su masa. Hipótesis: coeficientes transferibles de un sólido a otro (discutido), pastilla autoportante homogénea. | R6 |

## Ajustes

### Esenciales (4)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Modo de muestreo (transmisión en pastilla, ATR, DRIFTS, película, suspensión en aceite de parafina)**<br/>`ir_sampling_mode` |  | muestra | La transmisión en pastilla da un espectro de absorbancia proporcional a la cantidad atravesada; el ATR refuerza las bandas de bajo número de onda, porque la profundidad de penetración crece con la longitud de onda (de 0,5 a 5 µm aproximadamente entre 4000 y 400 cm−1 para un cristal de ZnSe); la reflexión difusa realza las bandas débiles y requiere una transformación de Kubelka-Munk. Las posiciones también pueden desplazarse en ATR para una muestra de índice alto. El modo se indica en alrededor del 40 % de las medidas v2, a través de la preparación. | R1, R3, R4 |
| **Preparación (proporción muestra/KBr, masa, molienda, presión y diámetro de la pastilla, secado; depósito sobre el cristal ATR)**<br/>`sample_preparation` |  | muestra | En pastilla, la proporción habitual es de 0,1 a 1 % de muestra en 200 a 250 mg de KBr; demasiado concentrada, las bandas fuertes se saturan; mal molida, la dispersión falsea la línea base (efecto Christiansen). El KBr higroscópico añade bandas de agua a 3400 y 1630 cm−1 que se confunden con los hidroxilos del material, y un KBr de calidad corriente contiene nitrato (banda hacia 1384 cm−1) a menudo atribuida erróneamente a la muestra. La preparación se indica en 16 medidas v2 de 42. | R2, R4, R1 |
| **Cristal ATR (diamante, ZnSe, Ge), ángulo de incidencia, número de reflexiones**<br/>`atr_crystal`<br/>*solo si: modo ATR* |  | instrumento | El índice del cristal y el ángulo fijan la profundidad de penetración: un cristal de Ge (n ≈ 4) sondea unas tres veces menos profundo que un cristal de ZnSe (n ≈ 2,4) a 45°, lo que cambia las intensidades y hace el espectro más sensible a la superficie. El diamante corta una parte del espectro hacia 2000–2300 cm−1 y por debajo de unos 200 cm−1. Esencial cuando se usa el modo ATR; indicado en 1 medida v2 de 42. | R3, R5 |
| **Intervalo de números de onda registrado**<br/>`wavenumber_range` | cm⁻¹ | adquisición | Las vibraciones metal–oxígeno de óxidos, ferritas y espinelas caen entre 400 y 700 cm−1; un espectro cortado en 500 o 600 cm−1 (límite de algunos accesorios ATR o ventanas) no permite concluir que esas bandas están ausentes. Las pastillas de CsI permiten bajar hasta unos 250 cm−1. ASTM E1252 cubre de 4000 a 50 cm−1. El intervalo se indica en 12 medidas v2 de 42. | R1, R2 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Espectrómetro (fabricante, modelo) y accesorio de muestreo**<br/>`instrument_model` |  | instrumento | El divisor de haz y el detector fijan el intervalo útil y la sensibilidad; el accesorio (ATR de una o varias reflexiones, celda DRIFTS calefactada) fija el camino óptico efectivo. Dos espectros de un mismo sólido tomados con dos accesorios distintos no tienen las mismas intensidades relativas. El modelo del equipo se indica a menudo, el accesorio mucho menos. | R1, R2 |
| **Resolución espectral**<br/>`spectral_resolution` | cm⁻¹ | adquisición | La resolución corriente de 4 cm−1 basta para las bandas anchas de los sólidos; no separa dos bandas de carbonilo o de hidroxilo distantes unos pocos cm−1, y cambia la altura aparente de las bandas finas. Es indispensable para comparar posiciones con una precisión de unos pocos cm−1. Indicada en 3 medidas v2 (fuera de plantilla). | R1 |
| **Número de interferogramas acumulados**<br/>`number_of_scans` |  | adquisición | La relación señal/ruido crece como la raíz del número de acumulaciones (típicamente de 16 a 256); para bandas débiles (grupos injertados en baja proporción, piridina adsorbida), un número insuficiente hace que la banda no se distinga del ruido. Rara vez se indica, aunque condiciona la detección de las bandas débiles. | R1 |
| **Detector (DTGS, MCT refrigerado)**<br/>`detector` |  | instrumento | Un detector MCT es más sensible y más rápido que un DTGS, pero su intervalo suele detenerse hacia 650 cm−1; la elección fija a la vez el extremo inferior accesible y el ruido. Indicado en 2 medidas v2 (fuera de plantilla). | R1 |
| **Espectro de fondo (pastilla de KBr solo, cristal ATR limpio, celda vacía bajo gas)**<br/>`blank_reference` |  | calibración | El fondo registrado sobre una pastilla de KBr puro corrige la dispersión y el agua adsorbida por la sal; un fondo tomado sobre el portamuestras vacío deja esas contribuciones en el espectro de la muestra. En ATR, un cristal mal limpiado añade las bandas de la muestra anterior. Rara vez se precisa. | R2, R4 |
| **Purga del espectrómetro (aire seco, N2) o atmósfera de la celda**<br/>`atmosphere` |  | adquisición | El vapor de agua (líneas finas hacia 3600–3900 y 1400–1900 cm−1) y el CO2 atmosférico (doblete hacia 2350 cm−1) varían entre el fondo y la muestra y dejan bandas parásitas a veces atribuidas al material (CO2 adsorbido, agua). Una purga estable o una corrección atmosférica documentada evita estos artefactos. | R4, R1 |
| **Pretratamiento in situ de la muestra (desgasificación a vacío, temperatura, duración) antes de la medida o de la adsorción de la sonda**<br/>`pretreatment` |  | muestra | Los hidroxilos superficiales, el agua y los carbonatos dependen del tratamiento térmico a vacío que precede a la medida; un catalizador no activado muestra sobre todo agua. Para la acidez, la cantidad de piridina retenida depende de la temperatura de activación y de la de desorción. Esencial cuando se cuantifican la acidez o los hidroxilos. | R6, R1 |
| **Molécula sonda adsorbida (piridina, CO, NH3): presión, temperatura de adsorción y de desorción**<br/>`probe_gas` |  | adquisición | La piridina distingue los centros de Brønsted (ion piridinio, banda hacia 1545 cm−1) y de Lewis (hacia 1450 cm−1); la cantidad de centros calculada depende de la temperatura de desorción elegida (fuerza de los centros) y de los coeficientes de extinción integrados empleados. Esencial cuando se indica la acidez. | R6 |
| **Tratamientos del espectro (corrección ATR, Kubelka-Munk, línea base, sustracción, normalización, suavizado)**<br/>`spectral_processing` |  | tratamiento de datos | La corrección ATR compensa el refuerzo de las bandas de bajo número de onda, la transformación de Kubelka-Munk hace que un espectro DRIFTS sea comparable a uno de transmisión, y una línea base mal situada crea o borra hombros. Estos tratamientos cambian las intensidades relativas que se comparan entre muestras; casi nunca se describen. | R3, R4 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Práctica de referencia para obtener espectros infrarrojos (4000–50 cm−1) de líquidos, sólidos y vapores: pastillas de haluros alcalinos, ATR, reflexión difusa, celdas de gases, películas, suspensiones.
- **R2**: Nota de fabricante (no revisada por pares): proporciones habituales de una pastilla (0,1 a 1 % en 200–250 mg de KBr), fondo sobre pastilla de KBr solo, agua adsorbida, CsI para los números de onda bajos, transformación de Kubelka-Munk en reflexión difusa.
- **R3**: Nota de fabricante: tabla de las profundidades de penetración calculadas (ZnSe y Ge, 45°, n = 1,5) de 4000 a 400 cm−1, dependencia del número de onda, del ángulo y del índice del prisma.
- **R4**: Capítulo del manual de referencia sobre los artefactos: agua de las pastillas de KBr, nitrato contaminando el KBr, efectos de ángulo en ATR, reflexión difusa, linealidad (absorbancia como máximo 0,7 en cuantitativo).
- **R5**: Obra fundacional de la reflexión interna: onda evanescente, profundidad de penetración y profundidad efectiva, papel del índice y del ángulo.
- **R6**: Coeficientes de extinción integrados de las bandas de piridina en centros de Brønsted y de Lewis, base de la cuantificación de la acidez por infrarrojo.

</details>
