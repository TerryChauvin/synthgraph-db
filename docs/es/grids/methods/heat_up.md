<!-- langues --><p align="center"><a href="../../../en/grids/methods/heat_up.md">English</a> · <a href="../../../../grilles/methodes/heat_up.md">Français</a> · <b>Español</b></p>

# Calentamiento progresivo (síntesis coloidal «heat-up»)

`heat_up` · [Volver a las plantillas de método](README.md)

> Todos los reactivos se mezclan en frío y luego se calientan siguiendo una rampa controlada.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 7 recomendados |
| **Fuentes** | 11, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Park J., An K., Hwang Y., Park J.-G., Noh H.-J., Kim J.-Y., Park J.-H., Hwang N.-M., Hyeon T., Ultra-large-scale syntheses of monodisperse nanocrystals, Nature Materials 3, 891–895, 2004. | artículo fundacional | [DOI](https://doi.org/10.1038/nmat1251) | todavía no |
| R2 | Kwon S. G., Piao Y., Park J., Angappane S., Jo Y., Hwang N.-M., Park J.-G., Hyeon T., Kinetics of monodisperse iron oxide nanocrystal formation by « heating-up » process, Journal of the American Chemical Society 129, 12571–12584, 2007. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ja074633q) | todavía no |
| R3 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | revisión | [DOI](https://doi.org/10.1002/smll.201002022) | todavía no |
| R4 | van Embden J., Chesman A. S. R., Jasieniak J. J., The heat-up synthesis of colloidal nanocrystals, Chemistry of Materials 27, 2246–2285, 2015. | revisión | [DOI](https://doi.org/10.1021/cm5028964) | todavía no |
| R5 | Kwon S. G., Hyeon T., Colloidal chemical synthesis and formation kinetics of uniformly sized nanocrystals of metals, oxides, and chalcogenides, Accounts of Chemical Research 41, 1696–1709, 2008. | revisión | [DOI](https://doi.org/10.1021/ar8000537) | todavía no |
| R6 | Hufschmid R., Arami H., Ferguson R. M., Gonzales M., Teeman E., Brush L. N., Browning N. D., Krishnan K. M., Synthesis of phase-pure and monodisperse iron oxide nanoparticles by thermal decomposition, Nanoscale 7, 11142–11154, 2015. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/c5nr01651g) | todavía no |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | todavía no |
| R8 | Nader K., Castellanos-Rubio I., Orue I., Iglesias-Rojas D., Barón A., Gil de Muro I., Lezama L., Insausti M., Getting insight into how iron(III) oleate precursors affect the features of magnetite nanoparticles, Journal of Solid State Chemistry 316, 123619, 2022. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.jssc.2022.123619) | todavía no |
| R9 | Sun S., Zeng H., Size-Controlled Synthesis of Magnetite Nanoparticles, Journal of the American Chemical Society 124, 8204–8205, 2002. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ja026501x) | todavía no |
| R10 | Ullrich A., Rahman M. M., Azhar A., Kühn M., Albrecht M., Synthesis of iron oxide nanoparticles by decomposition of iron-oleate: influence of the heating rate on the particle size, Journal of Nanoparticle Research 24, 183, 2022. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1007/s11051-022-05554-9) | todavía no |
| R11 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | revisión | [DOI](https://doi.org/10.1002/anie.200603148) | todavía no |

## Explicación

Síntesis de nanocristales coloidales en la que todos los reactivos (precursor metálico, a menudo un complejo metal-carboxilato o un acetilacetonato, ligandos y disolvente de alto punto de ebullición) se mezclan a baja temperatura y luego se calientan según un programa controlado hasta una temperatura de envejecimiento (a menudo el reflujo, 250–330 °C). Los monómeros se acumulan durante la rampa hasta una nucleación en ráfaga, seguida de un enfoque de tamaños: se aplica el mismo marco teórico que a la inyección en caliente. La velocidad de rampa, la posible meseta intermedia, la temperatura final y la duración regulan el tamaño y la forma; el método se presta a producir decenas de gramos.

**Qué cubre la plantilla.** Incluidos: calentamiento de una mezcla completa desde la temperatura ambiente (o tras la desgasificación) con rampa, mesetas y reflujo, incluidas las variantes «sin inyección» de los puntos cuánticos. Excluidos: inyección rápida de un reactivo en un medio caliente (hot_injection); calentamiento en autoclave (solvothermal); reflujo en disolvente polar sin programa de nucleación controlado (solution_reflux, por ejemplo una ruta poliol simple); preparación separada del complejo oleato metálico (precursor_preparation, ruta aparte si los autores la detallan). La ruta lleva además thermal_decomposition cuando el precursor es un complejo que se descompone (oleato de hierro).

**Pasos habituales**: `dissolve`, luego `mix`, luego `degas`, luego `heat`, luego `react`, luego `cool`, luego `add`, luego `centrifuge`, luego `wash`, luego `disperse`, luego `store`, luego `collect`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza del precursor metálico (oleato, acetilacetonato, carbonilo; preparado o comercial)**<br/>`precursor_identity` |  | mix | La temperatura de descomposición del precursor fija el momento de la nucleación: el complejo oleato de hierro se descompone hacia 320 °C y el acetilacetonato de hierro a temperatura mucho más baja, lo que da programas y tamaños distintos. Un precursor «oleato de hierro» no es una especie definida: su modo de preparación cambia el tamaño y la forma de las partículas obtenidas. | R4, R9, R7 |
| **Preparación del complejo metal-carboxilato (reactivos, disolventes, lavado, secado, envejecimiento)**<br/>`metal_complex_preparation` |  | mix | Cinco preparaciones distintas de oleato de hierro(III) dan magnetitas de 10 a 40 nm y de formas cuboctaédrica, octaédrica o esférica; una relación hierro/oleato menor o igual que 3 da octaedros. El secado (agua y disolvente residuales, ácido libre) y el envejecimiento del complejo cambian su composición. Es la principal fuente de irreproducibilidad del método y el paso que más a menudo se resume en una frase. | R9, R7, R8 |
| **Pureza y proveedor de ligandos y disolventes (ácido oleico, oleato de sodio, octadeceno)**<br/>`reagent_purity` | % | mix | Con un oleato de sodio de baja calidad, la selectividad de tamaño y forma de los nanocubos de óxido de hierro se pierde en parte; el ácido oleico técnico (90 %) y el octadeceno contienen isómeros y óxidos que cambian la cinética. | R7 |
| **Disolvente de alto punto de ebullición (1-octadeceno, éter dioctílico, docoseno) y volumen**<br/>`solvent` |  | mix | El punto de ebullición del disolvente fija la temperatura de reflujo y, por tanto, el techo de la síntesis: cambiar de éter dioctílico a octadeceno o a un alcano más pesado hace variar el tamaño en varios nanómetros, como aprovechan las síntesis a gran escala de óxido de hierro. La adición del precursor eleva ligeramente la temperatura de reflujo. | R1, R6, R7 |
| **Concentración del precursor metálico**<br/>`molar_concentration` | mol/L | mix | La concentración de precursor, junto con la cantidad de tensioactivo, la temperatura, la rampa y la duración, forma parte de los parámetros que se ajustan para obtener tamaños de 2 a 30 nm; cambia además la cantidad de calor que hay que aportar y el tiempo real de subida a escala de gramos. | R6, R1 |
| **Ligando en exceso (ácido oleico, oleilamina, oleato de sodio): naturaleza y relación con el metal**<br/>`ligand_concentration` | mol/mol | mix | Un gran exceso de ácido oleico (hasta 25:1) retrasa la nucleación y da partículas más grandes y uniformes, con un compromiso entre tamaño grande y distribución estrecha; la relación ácido oleico/oleato de sodio controla la forma (esferas o cubos). La relación que debe darse es la de moles de ligando libre por mol de metal. | R6, R7 |
| **Desgasificación: temperatura, duración y vacío antes de la rampa**<br/>`temperature` | °C | degas | Una meseta a vacío hacia 100 °C durante aproximadamente una hora retira el agua y los disolventes ligeros (hexano) del complejo; el agua residual cambia la descomposición y puede favorecer hidróxidos o modificar la forma. Ninguna ruta heat-up figura en las extracciones v2; en las rutas por inyección, la desgasificación se describe cuando existe. | R7, R6 |
| **Atmósfera (nitrógeno, argón, con flujo o estática) durante la rampa y el reflujo**<br/>`atmosphere` |  | heat | Para los óxidos de hierro, el oxígeno disponible determina la fase (wüstita Fe1−xO, magnetita, núcleo-corteza Fe1−xO\|Fe3−δO4) y, por tanto, las propiedades magnéticas; la pureza de fase se controla en parte con la atmósfera. Un flujo de gas arrastra además los productos volátiles de descomposición. | R6, R7 |
| **Velocidad de rampa hasta la temperatura de envejecimiento**<br/>`heating_rate` | °C/min | heat | Es el parámetro propio del método: con el acetilacetonato de hierro, pasar de 6,4 a 0,8 °C/min hace pasar el tamaño de unos 6 a 27 nm; con el oleato de hierro, el efecto de la rampa sobre el tamaño se ha medido entre 1 y varios °C/min, y una rampa demasiado lenta (2,2 °C/min) dio partículas polidispersas. La rampa real depende de la potencia de la manta calefactora y del volumen, y es frecuente que no se cumpla la consigna de rampa. | R10, R7, R6 |
| **Temperatura de envejecimiento o de reflujo (medida en la disolución)**<br/>`temperature_final` | °C | react | La nucleación en ráfaga tiene lugar cerca de la temperatura de descomposición del complejo (hacia 320 °C para el oleato de hierro): unos grados más o menos cambian la velocidad de descomposición y el tamaño. La temperatura real de reflujo depende del disolvente, del precursor añadido y de la pérdida de compuestos volátiles; debe medirse en la disolución con un termopar de regulación. | R2, R7, R6 |
| **Duración de la meseta a la temperatura final**<br/>`duration` | min | react | Tras la nucleación, la distribución se estrecha (enfoque) y luego se ensancha si la meseta se prolonga (maduración); la duración en reflujo, con la temperatura y el tensioactivo, regula el tamaño y la forma de los nanocristales de óxido de hierro. Debe contarse desde que se alcanza la temperatura final. | R2, R7, R3 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Meseta intermedia (nucleación o descomposición): temperatura y duración**<br/>`temperature_intermediate` | °C | heat | Muchos protocolos marcan una meseta (por ejemplo hacia 200 °C) para acumular monómeros o descomponer el precursor antes de subir al reflujo; esta meseta separa nucleación y crecimiento, y su duración cambia el tamaño. Su ausencia debe distinguirse de un olvido. | R11, R2, R5 |
| **Medida y regulación de la temperatura (termopar en la disolución, regulador, manta calefactora)**<br/>`temperature_measurement_method` |  | heat | La rampa y la temperatura final solo son reproducibles si se miden en la disolución y se regulan; una consigna de manta calefactora o una temperatura de baño no indican la temperatura de la mezcla. Los protocolos cuidadosos señalan el regulador utilizado. | R7 |
| **Agitación durante la rampa y la meseta**<br/>`stirring_speed` | rpm | react | La mezcla homogeneiza la temperatura en un matraz calentado por el fondo; a gran escala (decenas de gramos), el gradiente térmico y la calidad de la mezcla pasan a limitar la monodispersidad. | R1, R4 |
| **Enfriamiento tras la meseta (retirada del calentamiento, aire, baño)**<br/>`cooling` |  | cool | El enfriamiento lento desde 300 °C dura varios minutos, durante los cuales el crecimiento continúa; puede ser también el momento de una oxidación si no se mantiene la atmósfera. | R6 |
| **Oxidación o tratamiento postsíntesis en disolución (aire, oxidante, recocido suave) para fijar la fase**<br/>`post_oxidation` |  | react | Los óxidos de hierro obtenidos por descomposición contienen a menudo un núcleo de wüstita; una oxidación controlada tras la síntesis da una fase única y cambia mucho las propiedades magnéticas. Cuando existe, debe describirse como un paso. | R6, R7 |
| **Purificación: antidisolvente, relación de volumen, disolvente de redispersión**<br/>`antisolvent` | v/v | add | El etanol, la acetona o el isopropanol precipitan las partículas y retiran el exceso de ligando; la elección y el número de ciclos fijan la cantidad de ligando residual y, por tanto, la dispersabilidad y el intercambio de ligandos posterior. | R6 |
| **Centrifugación (velocidad, duración, número de ciclos) y selección de tamaño**<br/>`centrifuge_speed` | rpm | centrifuge | Como en la inyección en caliente, una centrifugación selectiva clasifica los tamaños; la distribución publicada puede depender de ella. Para las partículas magnéticas, la separación magnética sustituye a veces a la centrifugación y debe entonces describirse. | R1 |

## Resultados que registrar en el producto

- Rendimiento y masa por lote `yield` (%)

<details>
<summary>Lo que aporta cada fuente (11)</summary>

- **R1**: Artículo fundacional de la ruta heat-up por descomposición de complejos metal-oleato: hasta 40 g de nanocristales monodispersos por lote, sin clasificación por tamaño; tamaño regulado por el disolvente (punto de ebullición).
- **R2**: Cinética de la ruta heat-up: descomposición del complejo oleato de hierro hacia 320 °C, intermedios que actúan como monómeros, nucleación en ráfaga y después enfoque; modelo que muestra que el heat-up y la inyección en caliente responden al mismo marco de LaMer.
- **R3**: Revisión de los mecanismos de formación en los dos métodos; referencia de fondo para el enfoque y el papel de la velocidad de aporte de monómeros.
- **R4**: Revisión dedicada al método heat-up (mecanismos, elección de precursores, control mediante la rampa y la reactividad); hace las veces de manual. Título, autores, año y DOI tomados de la bibliografía de un capítulo de Springer; artículo no abierto.
- **R5**: Describe la ruta heat-up en tres etapas (acumulación de monómeros, nucleación en ráfaga en la meseta, crecimiento) y sus variantes (descomposición térmica, sol-gel no hidrolítico, reducción térmica de Pd(acac)2). Referencia de fondo secundaria.
- **R6**: Plantilla de síntesis de nanopartículas de óxido de hierro de 2 a 30 nm: concentración de precursor, tensioactivo en exceso (hasta 25:1, partículas más grandes), temperatura, rampa y duración ajustadas para el tamaño; control de la pureza de fase.
- **R7**: Importancia relativa de la pureza de los reactivos (oleato de sodio de baja calidad), la relación ácido oleico/oleato de sodio, la temperatura de reflujo y la rampa (2,2 frente a 2,6–3,3 °C/min) sobre el tamaño (8–27 nm) y la forma; temperatura regulada por un controlador; la adición del precursor eleva el reflujo.
- **R8**: Cinco oleatos de hierro(III) preparados en condiciones distintas dan magnetitas de 10 a 40 nm y de formas diferentes; una relación Fe/oleato menor o igual que 3 da octaedros bien facetados.
- **R9**: Ruta de referencia por descomposición de Fe(acac)3 en presencia de ácido oleico, oleilamina y un diol, con mesetas intermedias y reflujo; título, año y DOI tomados de las bibliografías de R6 y R10.
- **R10**: Efecto de la velocidad de rampa (a partir de 1 °C/min, hasta 318 °C) sobre el tamaño de los óxidos de hierro obtenidos del oleato; recuerda que para Fe(acac)3 el tamaño pasa de 6,3 a 27 nm cuando la rampa pasa de 6,4 a 0,8 °C/min.
- **R11**: Revisión de referencia que abarca la descomposición de complejos metal-tensioactivo, las mesetas de envejecimiento y la maduración digestiva; fuente para las mesetas intermedias.

</details>
