<!-- langues --><p align="center"><a href="../../../en/grids/methods/flow_synthesis.md">English</a> · <a href="../../../../grilles/methodes/flow_synthesis.md">Français</a> · <b>Español</b></p>

# Síntesis en continuo (reactor de flujo, mili o microfluídico)

`flow_synthesis` · [Volver a las plantillas de método](README.md)

> Los reactivos se bombean de forma continua por un tubo o un microcanal, y el producto sale permanentemente.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 13 esenciales, 7 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Darr J. A., Zhang J., Makwana N. M., Weng X., Continuous Hydrothermal Synthesis of Inorganic Nanoparticles: Applications and Future Directions, Chemical Reviews 117, 11125–11238, 2017. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.6b00417) | todavía no |
| R2 | Marre S., Jensen K. F., Synthesis of micro and nanostructures in microfluidic systems, Chemical Society Reviews 39, 1183–1202, 2010. | revisión | [DOI](https://doi.org/10.1039/b821324k) | todavía no |
| R3 | Nightingale A. M., deMello J. C., Segmented Flow Reactors for Nanocrystal Synthesis, Advanced Materials 25, 1813–1821, 2013. | revisión | [DOI](https://doi.org/10.1002/adma.201203252) | todavía no |
| R4 | Phillips T. W., Lignos I. G., Maceiczyk R. M., deMello A. J., deMello J. C., Nanocrystal synthesis in microfluidic reactors: where next?, Lab on a Chip 14, 3172–3180, 2014. | revisión | [DOI](https://doi.org/10.1039/C4LC00429A) | todavía no |
| R5 | Sebastian Cabeza V., Kuhn S., Kulkarni A. A., Jensen K. F., Size-Controlled Flow Synthesis of Gold Nanoparticles Using a Segmented Flow Microfluidic Platform, Langmuir 28, 7007–7013, 2012. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/la205131e) | todavía no |
| R6 | Clark I., Dunne P. W., Gomes R. L., Lester E., Continuous hydrothermal synthesis of Ca2Al-NO3 layered double hydroxides: The impact of reactor temperature, pressure and NaOH concentration on crystal characteristics, Journal of Colloid and Interface Science 504, 492–499, 2017. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.jcis.2017.05.105) | todavía no |
| R7 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3762/bjoc.9.244) | todavía no |

## Explicación

Síntesis en la que las disoluciones de reactivos se bombean en continuo a través de un mezclador y luego un canal o tubo calentado (de unas decenas de micrómetros a unos milímetros de diámetro), y el producto sale de forma permanente. El tiempo de residencia sustituye a la duración de reacción, la temperatura se fija por zonas y la mezcla por la geometría y el flujo. Variantes: flujo monofásico laminar; flujo segmentado gas-líquido o líquido-líquido (gotas o tapones), que suprime la dispersión de tiempos de residencia y el ensuciamiento; síntesis hidrotermal continua, en la que una disolución de sales se encuentra con agua subcrítica o supercrítica (hasta 400 °C y 25 MPa) en un mezclador a contracorriente. Productos: nanocristales coloidales, nanopartículas metálicas, óxidos, hidróxidos dobles laminares, MOF.

**Qué cubre la plantilla.** Incluidos: cualquier reactor en el que los reactivos circulan y el producto sale en continuo (chip, capilar, tubo enrollado, mezclador estático, reactor hidrotermal continuo, reactor de Taylor-Couette), calentado por baño, horno, microondas o inducción. La ruta lleva como segundo método el método químico trasladado (hot_injection, hydrothermal, chemical_reduction, coprecipitation). Excluidos: la adición continua de un reactivo en un reactor cerrado (addition_rate de una ruta discontinua); spray y aerosoles (spray_pyrolysis); depósito en fase gaseosa (chemical_vapor_deposition); ensayos de catálisis en flujo (medida catalytic_test, no síntesis).

**Pasos habituales**: `dissolve`, luego `mix`, luego `degas`, luego `react`, luego `heat`, luego `cool`, luego `collect`, luego `centrifuge`, luego `wash`, luego `dry`.

## Parámetros

### Esenciales (13)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo de reactor y régimen de flujo (monofásico, segmentado gas-líquido o líquido-líquido, hidrotermal continuo a contracorriente)**<br/>`reactor_type` |  | react | En flujo monofásico laminar, el perfil parabólico de velocidad da una amplia distribución de tiempos de residencia, causa importante de polidispersidad; el flujo segmentado suprime esta dispersión y limita el ensuciamiento de las paredes. Para el oro, la distribución de tamaños en flujo segmentado depende sobre todo de la velocidad de deslizamiento entre fases y de la mezcla interna de los tapones. El régimen de flujo forma, pues, parte de la receta. | R3, R5, R4 |
| **Geometría del canal (diámetro interior, longitud de la zona calentada) y material (PTFE, PFA, acero, vidrio, silicio)**<br/>`dimension` | mm | react | El diámetro fija la velocidad de transferencia de calor y materia (un canal fino alcanza la temperatura en pocos segundos) y, con la longitud, el volumen de reacción y, por tanto, el tiempo de residencia. El material condiciona la resistencia a temperatura y presión, la mojabilidad (indispensable en el régimen segmentado) y el ensuciamiento por depósito de partículas en las paredes. | R2, R3 |
| **Caudal de cada corriente (reactivos, agua caliente, fase de segmentación)**<br/>`flow_rate` | mL/min | react | Los caudales fijan a la vez el tiempo de residencia, la relación de mezcla y la calidad de la mezcla (número de Reynolds, recirculación en los tapones); a igual volumen, caudales más altos suelen estrechar la distribución de tamaños. Es el dato básico de toda síntesis en continuo, a menudo dado sin el volumen del reactor. | R2, R5, R1 |
| **Relación de caudales entre corrientes (precursor/agua sobrecalentada, fase acuosa/fase de segmentación)**<br/>`volume_ratio` | v/v | mix | En la síntesis hidrotermal continua, la relación entre el flujo de sales frías y el de agua supercrítica fija la temperatura de mezcla y, por tanto, la velocidad de hidrólisis; en flujo segmentado, la relación de fases fija la longitud de los tapones y la mezcla interna. Debe darse además de los caudales absolutos. | R1, R5 |
| **Mezclador (T, Y, contracorriente, mezclador estático, inyección coaxial) y sus dimensiones**<br/>`mixer_type` |  | mix | La nucleación se produce en el punto de mezcla: una mezcla lenta respecto a la reacción ensancha la distribución y provoca depósitos. Las cuestiones de mezcla son centrales en la síntesis hidrotermal continua, donde la geometría del mezclador (contracorriente) se desarrolló para evitar zonas muertas y obstrucciones. | R1, R4 |
| **Fase de segmentación (gas inerte, aceite fluorado, silicona) y relación de fases**<br/>`segmentation_fluid`<br/>*solo si: flujo segmentado (gotas o tapones)* |  | react | La naturaleza del fluido de segmentación cambia la distribución de tamaños obtenida a igual tiempo de residencia, porque modifica la mezcla interna y la velocidad de deslizamiento; un gas reactivo o un fluido que disuelva los ligandos cambia también la química. Esencial en régimen segmentado; no aplicable en otro caso. | R5, R3 |
| **Tiempo de residencia medio en la zona calentada (y su forma de cálculo)**<br/>`residence_time` | s | react | El tiempo de residencia hace el papel de la duración de reacción: se regula con el caudal a volumen constante, de unos segundos a unos minutos, y fija el tamaño. Calculado a partir del caudal a temperatura ambiente, se sobrestima cuando el fluido se dilata al calentarse (caso del agua cerca del punto crítico); debe indicarse el método de cálculo. | R2, R1, R4 |
| **Temperatura de la zona de reacción (y de precalentamiento, y del punto de mezcla si es distinta)**<br/>`temperature` | °C | react | Como en discontinuo, la temperatura fija la cinética y la fase; para los hidróxidos dobles Ca2Al-NO3 en continuo, el tamaño de los dominios cristalinos varía con la temperatura (75 a 200 °C). En hidrotermal continuo, la temperatura de mezcla, más baja que la del agua precalentada, es la que cuenta. Hay que decir dónde y cómo se mide. | R6, R1 |
| **Presión del sistema (regulador de contrapresión)**<br/>`pressure` | MPa | react | El regulador de contrapresión mantiene líquido el disolvente por encima de su punto de ebullición y fija la densidad del agua en hidrotermal continuo (a menudo hacia 24 MPa); para Ca2Al-NO3, el tamaño de los dominios cristalinos aumenta y luego disminuye entre 50 y 200 bar a 200 °C. Sin la presión, la temperatura indicada puede corresponder a un flujo bifásico no deseado. | R6, R1 |
| **Naturaleza de los precursores y de las disoluciones bombeadas (sales, complejos, ligandos, disolvente)**<br/>`precursor_identity` |  | dissolve | La química de los precursores se traslada de la ruta discontinua, pero debe tolerar el bombeo: una disolución que precipita o se oxida en la jeringa, o un precursor que reacciona en la línea antes del mezclador, obstruye el reactor y cambia la composición. La química de los precursores y los productos accesibles en continuo se discuten en detalle para el hidrotermal continuo. | R1, R2 |
| **Concentración de los precursores en cada corriente y tras la mezcla**<br/>`molar_concentration` | mol/L | mix | La concentración tras la mezcla fija la sobresaturación en el punto de nucleación; una concentración elevada aumenta la producción pero también el ensuciamiento. Los artículos dan a menudo la concentración de las disoluciones de alimentación sin la posterior a la mezcla, que se deduce de la relación de caudales. | R1, R2 |
| **Concentración de base o ácido en la corriente de alimentación (NaOH, KOH, NH3)**<br/>`precipitant_concentration` | mol/L | mix | En hidrotermal continuo, la concentración de NaOH cambia la velocidad de nucleación y crecimiento; para Ca2Al-NO3, 0,5 a 1 M de NaOH precipita Ca(OH)2 como impureza. Debe darse por corriente y tras la mezcla. | R6 |
| **Enfriamiento a la salida (intercambiador, baño, dilución fría) y tiempo hasta el temple**<br/>`cooling` |  | cool | El crecimiento continúa mientras el fluido sigue caliente: el temple a la salida de la zona calentada define el final del tiempo de residencia. En hidrotermal continuo, un intercambiador enfría el flujo antes del regulador de presión; su posición y eficacia forman parte del tiempo de residencia real. | R1, R2 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Distribución de tiempos de residencia (medida o estimada) o dispersión axial**<br/>`residence_time_distribution` |  | react | En monofásico, la diferencia de velocidad entre el centro y la pared da a las partículas historias térmicas distintas y, por tanto, una dispersión de propiedades; medirla, o al menos indicar el régimen (laminar, segmentado), permite interpretar la anchura de la distribución de tamaños. | R4, R3 |
| **Modo de calentamiento de la zona de reacción (baño de aceite, horno, bloque, microondas, inducción) y medida de la temperatura**<br/>`heating_device` |  | heat | En un canal fino, la temperatura del fluido sigue rápidamente la de la pared, pero un calentamiento por microondas o un sensor externo puede dar un valor distinto de la temperatura real del fluido, como muestra la comparación entre sensores infrarrojos y una sonda interna en flujo continuo. | R7, R2 |
| **Bombas (de jeringa, HPLC, peristáltica) y estabilidad del caudal**<br/>`pump_type` |  | react | Las pulsaciones de una bomba peristáltica o de pistón sin amortiguar hacen variar la relación de mezcla y la longitud de los tapones; las bombas de jeringa son estables pero limitan la duración de la producción. El tipo de bomba explica diferencias en la distribución de tamaños. | R4 |
| **Desgasificación de las disoluciones y atmósfera de los depósitos**<br/>`degassing` |  | degas | Los gases disueltos se desprenden al calentarse y crean burbujas que perturban el flujo monofásico; para precursores sensibles al aire (nanocristales de semiconductores), los depósitos se mantienen en gas inerte. | R3 |
| **Tiempo de estabilización antes de la recogida (volumen o duración descartados)**<br/>`equilibration_time` | min | collect | Las primeras fracciones salen antes de que la temperatura, la presión y los caudales se estabilicen; descartarlas (a menudo varios volúmenes de reactor) es necesario para obtener un producto representativo. Rara vez se precisa. | R3 |
| **Duración de funcionamiento y producción (masa por hora)**<br/>`production_rate` | g/h | collect | El interés del modo continuo es la producción estable y el escalado; la duración de funcionamiento sin obstrucciones y la producción horaria son los indicadores que hay que comunicar, junto con el rendimiento. | R1 |
| **Purificación del producto recogido (centrifugación, diálisis, lavados)**<br/>`wash_solvent` |  | wash | El producto sale diluido en las aguas madres; la purificación (centrifugación, diálisis, lavados) condiciona el contenido de sales y ligandos, como en discontinuo. | ninguna |

## Resultados que registrar en el producto

- Rendimiento (conversión del precursor en producto recogido) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Revisión de referencia (hace las veces de manual) sobre la síntesis hidrotermal continua: exigencias de un proceso continuo, propiedades del agua supercrítica, cuestiones de mezcla, química de los precursores, equipos (calentamiento rápido, alto caudal, escalado).
- **R2**: Revisión crítica de la síntesis en microfluídica (polimerización, precipitación, sol-gel, termólisis, procesos multietapa): control del tamaño y la forma, acceso a temperaturas y presiones difíciles en discontinuo.
- **R3**: Funcionamiento de los reactores segmentados: supresión de la dispersión de velocidades (causa principal de polidispersidad) y del ensuciamiento, aplicación a los nanocristales y retos pendientes.
- **R4**: Artículo de perspectiva en acceso abierto: distribución de tiempos de residencia y dispersión de propiedades en monofásico, reactores segmentados gas-líquido a alta temperatura, adición de reactivos por fusión de gotas o inyección directa.
- **R5**: En flujo segmentado, la distribución de tamaños de las partículas de oro está gobernada por la velocidad de deslizamiento entre fluidos y la mezcla interna de los tapones más que por la sola reducción de la dispersión axial.
- **R6**: Efectos separados de la temperatura (75–200 °C), la presión (50–200 bar) y la concentración de NaOH sobre el tamaño de los dominios cristalinos y la superficie de hidróxidos dobles laminares en continuo; Ca(OH)2 parásito a 0,5–1 M de NaOH.
- **R7**: En flujo continuo calentado por microondas, la temperatura leída por un sensor infrarrojo difiere de la de una sonda interna y debe calibrarse; ilustra la importancia del modo de medir la temperatura en un reactor continuo.

</details>
