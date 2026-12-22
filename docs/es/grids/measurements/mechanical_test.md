<!-- langues --><p align="center"><a href="../../../en/grids/measurements/mechanical_test.md">English</a> · <a href="../../../../grilles/mesures/mechanical_test.md">Français</a> · <b>Español</b></p>

# Ensayos mecánicos: tracción, compresión, flexión, dureza, nanoindentación

`mechanical_test` · [Volver a las plantillas de medida](README.md)

> Mide la rigidez, la resistencia y la dureza (tracción, compresión, indentación).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 2 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | ISO 527-1:2019, Plastics — Determination of tensile properties — Part 1: General principles, 3e édition, 2019. | norma | [enlace](https://www.iso.org/standard/527-1) | todavía no |
| R2 | ASTM C1161-18(2023), Standard Test Method for Flexural Strength of Advanced Ceramics at Ambient Temperature, ASTM International, 2023. | norma | [enlace](https://store.astm.org/c1161-18r23.html) | todavía no |
| R3 | Oliver W. C., Pharr G. M., An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments, Journal of Materials Research 7 (1992) 1564–1583. | artículo fundacional | [DOI](https://doi.org/10.1557/JMR.1992.1564) | todavía no |
| R4 | ISO 6507-1:2023, Metallic materials — Vickers hardness test — Part 1: Test method, 2023. | norma | [enlace](https://scc-ccn.ca/standardsdb/standards/8184850) | todavía no |

## Explicación

Se aplica a una probeta una solicitación controlada (desplazamiento o fuerza) y se registran la fuerza y la deformación: la tracción, la compresión o la flexión hasta rotura dan el módulo, el límite elástico, la resistencia y el alargamiento; la indentación (Vickers, Berkovich) da la dureza y, en nanoindentación instrumentada, el módulo reducido por el método de Oliver y Pharr. Los resultados dependen de la geometría de la probeta, de la velocidad, del estado de la superficie, de los defectos y de la humedad, de ahí el interés de las normas y de las repeticiones.

**Qué cubre la plantilla.** Incluye: ensayos cuasiestáticos de tracción, compresión, flexión en tres y cuatro puntos, cizalladura, dureza Vickers, Knoop, Brinell, Shore, nanoindentación, tenacidad por indentación o entalla, ensayos en películas (abombamiento, tracción de membranas autosoportadas), compresión de aerogeles y espumas. Excluye: la reología de fluidos y geles blandos (rheometry), el análisis mecánico dinámico en temperatura si sirve para una transición térmica (a relacionar con TGA/DSC), la tribología.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Módulo de elasticidad (Young, en flexión, reducido en indentación)** `elastic_modulus` | GPa | Pendiente de la parte lineal tensión-deformación en el intervalo declarado; en nanoindentación, Er = (√π/2β)·S/√A a partir de la rigidez de descarga S (Oliver-Pharr), y luego E con el coeficiente de Poisson supuesto. | R1, R3 |
| **Resistencia (tracción, compresión, flexión) o límite elástico** `strength` | MPa | Fuerza máxima referida a la sección; flexión en cuatro puntos: σ = 3F(L − Li)/(2bd²) para la configuración 1/4; precisar el modo y la norma. | R2, R1 |
| **Dureza (Vickers, nanoindentación)** `hardness` | GPa ; HV | Vickers: HV = 0,1891·F/d² (F en N, d en mm); nanoindentación: H = Pmax/Ac con el área de contacto de la función de área. | R4, R3 |
| **Otra propiedad mecánica (alargamiento a la rotura, tenacidad, energía de fractura, módulo de Weibull)** `mechanical` |  | Alargamiento a la rotura en el extensómetro; tenacidad por indentación o entalla según el modelo declarado; módulo de Weibull por ajuste de las probabilidades de rotura. | R2, R1 |

## Ajustes

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo de ensayo (tracción, compresión, flexión en 3 o 4 puntos, dureza Vickers, nanoindentación, tenacidad)**<br/>`mechanical_test_mode` |  | adquisición | La resistencia de una cerámica en flexión de tres puntos es claramente mayor que en cuatro puntos (ASTM C1161), porque el volumen sometido a la tensión máxima es menor; una «resistencia mecánica» sin modo de ensayo no es, por tanto, comparable. Visto fuera de plantilla (method) en 1 medida v2. | R2, R1 |
| **Norma seguida (ISO 527, ASTM D638, ASTM C1161, ISO 6507, ISO 14577…)**<br/>`standard` |  | adquisición | Una norma fija a la vez la geometría, la velocidad, el acondicionamiento y el cálculo; citarla hace reproducible el ensayo en una línea. Citada en 1 medida v2 de 2. | R1, R2, R4 |
| **Geometría y dimensiones de la probeta (haltera, barra, cilindro, película), longitud útil, luces entre apoyos**<br/>`specimen_geometry` | mm | muestra | La sección interviene en el cálculo de la tensión y la longitud útil en el de la deformación; en flexión, las luces intervienen en la fórmula de la tensión. Los efectos de escala (volumen sometido a tensión) cambian la resistencia de los materiales frágiles. Citada en las 2 medidas v2. | R1, R2 |
| **Velocidad de ensayo (desplazamiento del travesaño, velocidad de deformación, velocidad de carga)**<br/>`loading_rate`<br/>*solo si: ensayo de tracción, compresión o flexión* | mm/min | adquisición | Los polímeros y los geles son viscoelásticos: el módulo y la resistencia aumentan con la velocidad; los vidrios y los óxidos sufren una propagación lenta de grietas a baja velocidad en presencia de humedad. Citada en las 2 medidas v2. | R1, R2 |
| **Preparación de las probetas (moldeo, corte, mecanizado, pulido, biselado de aristas) y acondicionamiento (temperatura, humedad, duración)**<br/>`sample_preparation` |  | muestra | Los defectos de superficie y de arista inician la rotura de los materiales frágiles; el pulido es indispensable en indentación; los polímeros y los materiales hidrófilos deben acondicionarse en humedad, que los plastifica. Vista fuera de plantilla en 1 medida v2. | R2, R1 |
| **Medida de la deformación (extensómetro, correlación de imágenes, desplazamiento del travesaño corregido por la complianza)**<br/>`strain_measurement`<br/>*solo si: ensayo de tracción, compresión o flexión* |  | instrumento | El desplazamiento del travesaño incluye la complianza de la máquina y de las mordazas: un módulo calculado con él resulta subestimado, a veces por un factor importante en materiales rígidos. La norma ISO 527 exige un extensómetro para el módulo. | R1 |
| **Indentación: carga máxima, tiempo de mantenimiento, profundidad, velocidad de carga-descarga**<br/>`indentation_load`<br/>*solo si: indentación o dureza* | mN | adquisición | La dureza depende de la carga (efecto de tamaño de indentación) y el mantenimiento deja que se produzca la fluencia antes de la descarga; en una película, una indentación demasiado profunda respecto al espesor hace intervenir el sustrato. ISO 6507 fija los intervalos de fuerza Vickers. | R3, R4 |
| **Indentador (Vickers, Berkovich, Knoop, esfera) y calibración de su función de área y de la complianza del bastidor**<br/>`indenter_geometry`<br/>*solo si: indentación o dureza* |  | calibración | El método de Oliver y Pharr obtiene el área de contacto a partir de la profundidad mediante la función de área calibrada sobre sílice fundida; una punta desgastada no recalibrada falsea la dureza y el módulo a poca profundidad. | R3 |
| **Espesor o sección utilizados en el cálculo (película, membrana, fibra) y su medida**<br/>`thickness_used`<br/>*solo si: película o recubrimiento* | µm | tratamiento de datos | En una película o una membrana, un error de espesor se traslada directamente a la tensión y al módulo; hay que indicar la medida (micrómetro, MEB, perfilómetro). Visto fuera de plantilla en 1 medida v2. | R1 |
| **Número de probetas o de indentaciones y estadística (media, desviación estándar, Weibull)**<br/>`replicates` |  | adquisición | La resistencia de los materiales frágiles es dispersa y se describe con una estadística de Weibull sobre un número suficiente de probetas; un valor sobre una o dos probetas no permite comparar dos materiales. Visto fuera de plantilla en las 2 medidas v2. | R2, R1 |

### Recomendados (2)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Intervalo de deformación o de tensión retenido para el módulo, definición del límite elástico (0,2 %) y del criterio de rotura**<br/>`modulus_fit_range` |  | tratamiento de datos | El módulo en tracción de los plásticos se calcula según la norma entre el 0,05 y el 0,25 % de deformación; otro intervalo da otro valor. La resistencia a compresión de una espuma o de un aerogel no presenta pico de rotura: hay que definir la tensión al x % de deformación. | R1 |
| **Temperatura y humedad de ensayo**<br/>`measurement_temperature` | °C ; %HR | adquisición | El módulo de los polímeros cae cerca de la transición vítrea y el agua plastifica las poliamidas, los hidrogeles y los composites de origen biológico; la humedad reduce la resistencia de los vidrios y óxidos (ASTM C1161). | R2, R1 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Principios del ensayo de tracción de plásticos y composites: probetas normalizadas, velocidad de ensayo, cálculo de la resistencia, del módulo y del alargamiento.
- **R2**: Flexión en tres y cuatro puntos de cerámicas sobre barras de 3 × 4 × 45–50 mm: la resistencia a flexión en tres puntos es claramente mayor que en cuatro; la humedad reduce la resistencia de los óxidos y vidrios.
- **R3**: Método de Oliver y Pharr: dureza y módulo reducido obtenidos de la curva de descarga (rigidez de contacto, profundidad de contacto, función de área del indentador Berkovich).
- **R4**: Ensayo de dureza Vickers (diagonales de 0,020 a 1,400 mm), intervalos de fuerza; remite a ISO 14577 para las indentaciones más pequeñas (instrumentadas).

</details>
