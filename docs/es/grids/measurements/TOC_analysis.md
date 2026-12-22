<!-- langues --><p align="center"><a href="../../../en/grids/measurements/TOC_analysis.md">English</a> · <a href="../../../../grilles/mesures/TOC_analysis.md">Français</a> · <b>Español</b></p>

# Análisis del carbono orgánico total o disuelto (COT, COD)

`TOC_analysis` · [Volver a las plantillas de medida](README.md)

> Mide el carbono orgánico total de un agua, por ejemplo para seguir una descontaminación.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 4 esenciales, 4 recomendados |
| **Fuentes** | 3, de las cuales 0 verificadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | ISO 8245:1987, Water quality — Guidelines for the determination of total organic carbon (TOC), 1re édition, ISO, 1987. | norma | [enlace](https://cdn.standards.iteh.ai/samples/15348/f4f2174a39fe4bff8521446f3c7ed881/ISO-8245-1987.pdf) | todavía no |
| R2 | US EPA, Method 415.3, Determination of Total Organic Carbon and Specific UV Absorbance at 254 nm in Source Water and Drinking Water, revisión 1.1. | norma | [enlace](https://webarchive.library.unt.edu/web/20090508195131/http:/www.epa.gov/nerlcwww/m_415_3Rev1_1.pdf) | todavía no |
| R3 | ASTM D7573-18, Standard Test Method for Total Carbon and Organic Carbon in Water by High Temperature Catalytic Combustion and Infrared Detection, ASTM International, 2018. | norma | [enlace](https://cdn.standards.iteh.ai/samples/100710/8899043e943e4c098c82cc33f3c6596a/ASTM-D7573-18.pdf) | todavía no |

## Explicación

El carbono de una muestra acuosa se oxida a CO2, por combustión catalítica a alta temperatura o por vía húmeda (persulfato, UV), y el CO2 se determina, casi siempre por infrarrojo no dispersivo. El carbono orgánico total se obtiene por diferencia entre carbono total y carbono inorgánico, o directamente tras acidificación y purga del carbono inorgánico (carbono orgánico no purgable, NPOC); el carbono orgánico disuelto se mide en una muestra filtrada a 0,45 µm. En ciencia de materiales sirve sobre todo para medir la mineralización de un contaminante en fotocatálisis o en oxidación avanzada, y la liberación de materia orgánica por un material.

**Qué abarca la plantilla.** Incluye: COT, COD, NPOC, carbono total e inorgánico de muestras líquidas, seguimiento de la mineralización. Excluye: el carbono de un sólido por combustión (plantilla elemental_analysis, análisis CHNS), la demanda química de oxígeno, la determinación de un compuesto concreto (plantillas chromatography_ms, UV_vis).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Carbono orgánico total o disuelto** `solution_concentration` | mg/L (de C) | Lectura en la calibración, en modo NPOC o TC − IC, con el blanco restado. Hipótesis: oxidación completa de toda la materia orgánica (depende del principio de oxidación), ninguna pérdida de volátiles (modo NPOC), muestra sin partículas del material. | R1, R2, R3 |
| **Grado de mineralización (o de eliminación del COT)** `removal_rate` | % | (1 − COT_t/COT_0) × 100 entre el inicio y el final del ensayo. Hipótesis: mismo modo de medida en ambos instantes, catalizador retirado, el carbono eventualmente adsorbido en el material contado aparte (un COT que baja por adsorción no es una mineralización). El vocabulario vincula hoy esta propiedad con membrane_filtration y adsorption_test: hay que extenderla a TOC_analysis. | R2, R1 |

## Ajustes

### Esenciales (4)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Principio de oxidación (combustión catalítica a alta temperatura, persulfato, UV-persulfato) y detección del CO2 (infrarrojo no dispersivo, conductimetría)**<br/>`toc_oxidation_method` |  | instrumento | La combustión a alta temperatura oxida también las partículas y los compuestos refractarios; la oxidación húmeda puede subestimarlos, de modo que dos analizadores dan COT distintos para un agua cargada de partículas o de subproductos aromáticos. ISO 8245 y EPA 415.3 describen estos principios y sus límites. | R1, R2 |
| **Modo de cálculo (diferencia TC − IC o NPOC tras acidificación y purga)**<br/>`toc_measurement_mode` |  | adquisición | La diferencia TC − IC se vuelve imprecisa cuando domina el carbono inorgánico (aguas carbonatadas, tampones de bicarbonato); el NPOC evita esta resta pero pierde los compuestos orgánicos volátiles purgados con el CO2, lo que subestima el COT de disoluciones que contienen disolventes o intermedios volátiles. Hay que indicar el modo para interpretar un grado de mineralización. | R2, R3 |
| **Calibración (hidrogenoftalato de potasio para el carbono orgánico, carbonatos para el carbono inorgánico; intervalo, número de niveles)**<br/>`calibration` |  | calibración | La calibración se hace habitualmente con hidrogenoftalato de potasio seco (disolución madre a 1000 mg/L de carbono, ISO 8245); el intervalo debe abarcar las muestras, porque los analizadores no son lineales en varias décadas. Es el único ajuste que espera el vocabulario actual, y faltaba en la única medida v2. | R1, R2 |
| **Preparación (filtración a 0,45 µm para el COD, retirada del catalizador, acidificación, dilución, conservación)**<br/>`sample_preparation` |  | muestra | En un ensayo fotocatalítico, hay que retirar el catalizador en suspensión (filtración o centrifugación): las partículas de carbono, de MOF o de polímero contadas como COT falsean la mineralización. El COD se define sobre un filtrado a 0,45 µm (ASTM D7573), y el propio filtro puede liberar carbono. La conservación (acidificación, frío, plazo) evita la biodegradación antes de la medida. | R3, R1 |

### Recomendados (4)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Analizador (fabricante, modelo)**<br/>`instrument_model` |  | instrumento | El modelo fija el principio de oxidación, el intervalo y el volumen inyectado; a menudo basta para averiguar el modo de medida cuando el artículo no lo describe. Los valores bajos (< 1 mg/L) son especialmente sensibles al blanco propio del equipo. | R1, R2 |
| **Blanco (agua ultrapura, filtro, reactivos) y su valor**<br/>`blank_reference` |  | calibración | A baja concentración, el blanco del agua de dilución, de los filtros y del persulfato es del mismo orden que la señal; hay que medirlo y restarlo. Un grado de mineralización del 90 % sobre una disolución inicial de 5 mg/L de COT solo tiene sentido con un blanco claramente inferior a 0,5 mg/L. | R1, R2 |
| **Volumen inyectado**<br/>`injection_volume` | µL | adquisición | El volumen inyectado fija la sensibilidad y el intervalo; también cambia la representatividad en muestras que contienen partículas. Rara vez se precisa. | R2 |
| **Número de inyecciones por muestra y dispersión aceptada**<br/>`replicates` |  | adquisición | Los analizadores promedian varias inyecciones y rechazan los valores atípicos según un criterio de dispersión; el número de inyecciones y la desviación tolerada condicionan la incertidumbre de un grado de mineralización, calculado como diferencia de dos medidas. | R2 |

<details>
<summary>Lo que aporta cada fuente (3)</summary>

- **R1**: Guía de determinación del COT: principios de oxidación, carbono inorgánico, calibración con hidrogenoftalato de potasio (disolución madre de 2,125 g/L, es decir, 1000 mg/L de C). Edición de 1987 consultada (extracto); probablemente existan una edición más reciente y la norma europea EN 1484: por verificar.
- **R2**: Método de determinación del COT y el COD en aguas: modos de oxidación, TC − IC y NPOC, calibración con KHP, blancos y control de calidad. Título completo dado según la referencia habitual; en la página consultada solo se anotó la revisión 1.1: por verificar.
- **R3**: Combustión catalítica a alta temperatura y detección infrarroja; define el COD sobre filtrado a 0,45 µm y discute la pérdida de los orgánicos purgables en modo NPOC. Título completo reconstruido: por verificar.

</details>
