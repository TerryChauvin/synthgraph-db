<!-- langues --><p align="center"><a href="../../../en/grids/methods/coprecipitation.md">English</a> · <a href="../../../../grilles/methodes/coprecipitation.md">Français</a> · <b>Español</b></p>

# Coprecipitación (varios cationes)

`coprecipitation` · [Volver a las plantillas de método](README.md)

> Varios metales disueltos precipitan a la vez, lo que da una mezcla homogénea (ferritas, hidróxidos laminares).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 16 esenciales, 6 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | F. Cavani, F. Trifirò, A. Vaccari, Hydrotalcite-type anionic clays: preparation, properties and applications, Catalysis Today 11(2), 173–301, 1991. | revisión | [DOI](https://doi.org/10.1016/0920-5861(91)80068-k) | todavía no |
| R2 | F. L. Theiss, G. A. Ayoko, R. L. Frost, Synthesis of layered double hydroxides containing Mg2+, Zn2+, Ca2+ and Al3+ layer cations by co-precipitation methods — A review, Applied Surface Science 383, 200–213, 2016. | revisión | [DOI](https://doi.org/10.1016/j.apsusc.2016.04.150) | todavía no |
| R3 | M. V. Bukhtiyarova, A review on effect of synthesis conditions on the formation of layered double hydroxides, Journal of Solid State Chemistry, 2019 (en ligne 2018). | revisión | [DOI](https://doi.org/10.1016/j.jssc.2018.10.018) | todavía no |
| R4 | R. Massart, Preparation of aqueous magnetic liquids in alkaline and acidic media, IEEE Transactions on Magnetics MAG-17(2), 1247–1248, 1981. | artículo fundacional | sin enlace | todavía no |
| R5 | S. Laurent, D. Forge, M. Port, A. Roch, C. Robic, L. Vander Elst, R. N. Muller, Magnetic iron oxide nanoparticles: synthesis, stabilization, vectorization, physicochemical characterizations, and biological applications, Chemical Reviews 108(6), 2064–2110, 2008. | revisión | [DOI](https://doi.org/10.1021/cr068445e) | todavía no |
| R6 | H.-C. Roth, S. P. Schwaminger, M. Schindler, F. E. Wagner, S. Berensmeier, Influencing factors in the CO-precipitation process of superparamagnetic iron oxide nano particles: a model based study, Journal of Magnetism and Magnetic Materials 377, 81–89, 2015. | artículo sobre el efecto de un parámetro | sin enlace | todavía no |
| R7 | S. P. Schwaminger, C. Syhr, S. Berensmeier, Controlled synthesis of magnetic iron oxide nanoparticles: magnetite or maghemite?, Crystals 10(3), 214, 2020. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3390/cryst10030214) | todavía no |

## Explicación

Precipitación simultánea de varios cationes, disueltos juntos, mediante una base, un carbonato o un oxalato, para obtener una fase mixta homogénea a escala atómica: hidróxidos dobles laminares (HDL, hidrotalcitas), ferritas espinela (Fe3O4, MFe2O4), precursores de óxidos mixtos o de catalizadores. La homogeneidad de composición exige que todos los cationes precipiten en el mismo intervalo de pH, de ahí el papel central del modo de adición (pH constante o creciente), de la relación de cationes y de la atmósfera. Intervalo habitual: de temperatura ambiente a 90 °C, presión atmosférica, seguida o no de envejecimiento y calcinación.

**Lo que cubre la plantilla.** Incluido: coprecipitación a pH constante (adición simultánea, baja sobresaturación) o a pH creciente (alta sobresaturación); método de Massart para la magnetita y los ferrofluidos; coprecipitación de oxalatos o carbonatos precursores de óxidos mixtos; precipitación homogénea (urea) de HDL. Excluido: un solo catión en la fase (precipitation), envejecimiento o cristalización en autoclave por encima de 100 °C (añadir hydrothermal como segundo método), depósito sobre un soporte preformado (impregnation, o deposition-precipitation que hay que señalar), calcinación posterior (acción calcine, método thermal_treatment), síntesis en microemulsión (reverse_microemulsion).

**Pasos habituales**: `dissolve`, luego `degas`, luego `add`, luego `adjust_ph`, luego `stir`, luego `age`, luego `centrifuge`, luego `filter`, luego `wash`, luego `dry`.

## Parámetros

### Esenciales (16)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Sales metálicas (naturaleza, contraión, hidratación de cada una)**<br/>`precursor_identity` |  | dissolve | Cada sal aporta un contraión que puede intercalarse (nitrato, cloruro en un HDL) o quedar adsorbido, y un grado de hidratación que fija la cantidad real de catión pesada; en las ferritas, el estado de oxidación de la sal de hierro (FeCl2·4H2O, FeSO4·7H2O, FeCl3·6H2O) condiciona directamente la estequiometría Fe²⁺/Fe³⁺. Una sal de Fe²⁺ parcialmente oxidada durante el almacenamiento falsea esta relación. Los artículos omiten a menudo la hidratación o mezclan los proveedores en una misma frase. | R1, R5 |
| **Relación molar de los cationes en disolución (por ejemplo Mg/Al, Fe³⁺/Fe²⁺, Ni/Fe)**<br/>`molar_ratio_cations` | mol/mol | dissolve | La relación de cationes fija la composición buscada y la densidad de carga de las láminas de un HDL (M²⁺/M³⁺ entre 2 y 4 para una fase pura; fuera de ese intervalo aparecen hidróxidos separados); en la magnetita, una relación Fe³⁺/Fe²⁺ de 2 es la estequiometría, y apartarse de ella cambia el tamaño, la imanación y la proporción de maghemita. La relación en el sólido puede diferir de la de la disolución si un catión precipita mal: hay que distinguirla de la relación medida (resultado, por ICP o EDS). | R1, R2, R6 |
| **Concentración total de cationes**<br/>`molar_concentration` | mol/L | dissolve | La concentración total de sales fija la sobresaturación y, en los óxidos de hierro, el tamaño y la imanación: un diseño de experimentos mostró que concentraciones más altas de sales de hierro dan partículas más grandes y una imanación de saturación mayor. En los HDL, gobierna la velocidad de nucleación y el tamaño de las plaquetas. A menudo se indica por sal y no como total. | R6, R3 |
| **Agente precipitante (NaOH, NH3, Na2CO3, mezcla NaOH/Na2CO3, urea, oxalato)**<br/>`precipitant_agent` |  | add | La base decide el anión disponible y el pH alcanzable: una mezcla NaOH/Na2CO3 da un HDL carbonatado, el amoniaco compleja Ni, Co, Cu o Zn y puede dejar parte de estos cationes en disolución, lo que desplaza la composición del sólido; la urea libera la base lentamente y da HDL mejor cristalizados. En las ferritas, NaOH y NH4OH no dan el mismo tamaño ni la misma superficie. | R1, R2, R5 |
| **Concentración de la disolución de precipitante**<br/>`molar_concentration` | mol/L | add | Regula la sobresaturación en el punto de adición y, a pH constante, el volumen de base consumido; una base muy concentrada crea zonas locales de pH alto donde un catión precipita antes que el otro, de ahí las fases segregadas. En la magnetita, la concentración de base contribuye al exceso de hidróxido que orienta hacia la magnetita en lugar de la maghemita. | R2, R7 |
| **Relación molar base / cationes (por ejemplo OH⁻/Fe)**<br/>`molar_ratio_base_metal` | mol/mol | add | La cantidad de base respecto a los cationes fija el pH final cuando este no está regulado, y por tanto lo completa que es la precipitación; en los óxidos de hierro, una relación hidróxido/hierro hiperestequiométrica (anotada 1,4:1 en el estudio citado) da partículas más grandes, y condiciones muy alcalinas favorecen la magnetita incluso sin atmósfera inerte. Es la magnitud que hay que comparar de un artículo a otro. | R6, R7 |
| **Anión interlaminar buscado y su fuente (HDL)**<br/>`interlayer_anion` |  | add | En un HDL, el anión compensador (CO3²⁻, NO3⁻, Cl⁻, anión orgánico) es parte de la fórmula: fija el espaciado basal, la capacidad de intercambio y la descomposición térmica. Procede del precipitante (carbonato), de las sales metálicas o de una sal añadida en exceso; si no se dice, no se sabe qué HDL se ha preparado. No aplicable a las ferritas ni a los óxidos mixtos. | R1, R2, R3 |
| **Modo de coprecipitación (pH constante por adición simultánea, pH creciente, adición inversa)**<br/>`addition_order` |  | add | A pH constante (adición simultánea de los cationes y la base sobre un pie de agua regulado), la sobresaturación se mantiene baja y los cationes precipitan juntos: es la vía habitual de los HDL bien cristalizados. A pH creciente (base sobre las sales), los cationes precipitan sucesivamente según su pH de hidróxido y la fase puede ser heterogénea; la adición inversa (sales sobre la base) da una sobresaturación alta y partículas pequeñas. El texto a menudo dice solo «añadido gota a gota» sin precisar cuál de los dos recibe al otro. | R2, R3, R1 |
| **Velocidad de adición (sales y base)**<br/>`addition_rate` | mL/min | add | A pH constante, el caudal de las sales fija la velocidad de nucleación y el tamaño de los cristalitos; demasiado rápido, la regulación de pH ya no sigue y las desviaciones locales separan los cationes. En la magnetita, una adición rápida de base separa mejor la nucleación del crecimiento. El caudal en cifras falta a menudo; «gota a gota» se anota como modo de adición. | R2, R3 |
| **pH de coprecipitación (consigna regulada o final)**<br/>`ph` |  | adjust_ph | El pH debe estar por encima del pH de precipitación del catión más soluble sin redisolver un hidróxido anfótero: unos 9–10 para Mg-Al, 7–8 para Zn-Al, por encima de 10 para la magnetita. Fuera de esta ventana, la composición del sólido se aparta de la de la disolución o aparecen fases secundarias. Hay que saber si está regulado (pH-stat), es final o inicial. | R2, R3, R5 |
| **Temperatura de coprecipitación**<br/>`temperature` | °C | add | En las ferritas, la temperatura de reacción (de ambiente a 90 °C) influye en el tamaño y la imanación; en los HDL, una precipitación en caliente mejora la cristalinidad pero puede favorecer fases secundarias. Figura entre los factores significativos de los modelos de diseño de experimentos sobre la magnetita. | R6, R3 |
| **Atmósfera (N2, Ar, aire) durante la coprecipitación**<br/>`atmosphere` |  | degas | En las ferritas que contienen Fe²⁺, el oxígeno oxida la magnetita a maghemita o desplaza la estequiometría: la atmósfera inerte es clásica en el método de Massart, aunque unas condiciones muy alcalinas limiten la oxidación. En los HDL, la atmósfera inerte impide la entrada del CO2 del aire y por tanto la contaminación por carbonato. Los artículos escriben a menudo «bajo nitrógeno» sin decir si las disoluciones se desgasificaron. | R4, R5, R7, R2 |
| **Duración del envejecimiento (maduración) en las aguas madres**<br/>`duration` | h | age | En los HDL, la cristalinidad aumenta con la duración del envejecimiento, y sin envejecimiento la distribución de tamaños de cristalito es más ancha; los óxidos amorfos formados al principio se transforman en HDL por disolución-reprecipitación. En la magnetita, un envejecimiento en caliente hace crecer las partículas. La duración se indica a menudo; la temperatura, con menor frecuencia. | R3, R2 |
| **Temperatura de envejecimiento**<br/>`temperature` | °C | age | El envejecimiento de los HDL se hace a menudo entre 60 y 100 °C en recipiente abierto: la temperatura gobierna entonces la velocidad de maduración y el tamaño final de las plaquetas. Por encima de 100 °C en recinto cerrado, se trata de un tratamiento hidrotermal que debe asociarse al método hydrothermal y a su plantilla. | R2, R3 |
| **Lavado: disolvente, número de lavados y criterio de fin (pH, conductividad)**<br/>`wash_endpoint` |  | wash | Los iones sodio y el exceso de anión quedan adsorbidos en las láminas de un HDL o en la superficie de las ferritas; si no se retiran bien, falsean el análisis elemental, la capacidad de intercambio y la fase obtenida tras la calcinación (espinelas con sodio, sinterización). Un criterio medido (pH neutro, conductividad) vale más que un número de lavados. En un HDL que se va a intercambiar después, el lavado debe además evitar el CO2. | R1, R2 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | Un HDL pierde su agua interlaminar hacia 100–200 °C y puede ver contraerse su espaciado basal; una magnetita secada al aire caliente se oxida en superficie a maghemita. El secado forma parte por tanto de la definición del producto. El modo (estufa, vacío, liofilización) se anota junto con la temperatura. | R1, R7 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Pureza y proveedor de los reactivos**<br/>`reagent_purity` | % | dissolve | Una impureza catiónica de unas décimas por ciento coprecipita con la fase y se convierte en un dopante involuntario; una sal de hierro(II) envejecida ya contiene hierro(III). En los HDL destinados al intercambio aniónico, las trazas de carbonato de la sosa comercial bastan para saturar el espacio interlaminar. La pureza y el proveedor suelen agruparse en la sección de Materiales. | R1, R2 |
| **Disolvente y tratamiento del agua (desionizada, descarbonatada, desoxigenada)**<br/>`solvent` |  | dissolve | En un HDL destinado a intercalar un anión distinto del carbonato, el agua debe descarbonatarse (hervida, purgada con nitrógeno) porque el carbonato tiene una afinidad mucho mayor que el nitrato o el cloruro por el espacio interlaminar; en la magnetita, el agua desoxigenada limita la oxidación del Fe²⁺. Este pretratamiento del agua rara vez se explicita. | R1, R2, R7 |
| **Velocidad y modo de agitación**<br/>`stirring_speed` | rpm | stir | La coprecipitación exige una micromezcla rápida de los dos flujos para que todos los cationes vean el mismo pH; una agitación débil deja gradientes y dominios enriquecidos en un catión. Las síntesis de magnetita tienen fama de sensibles a la agitación (variabilidad entre lotes). Valor a menudo ausente. | R5, R6 |
| **Agente de superficie o estabilizante añadido in situ (ácido oleico, citrato, dextrano, PEG)**<br/>`growth_modifier` |  | add | Un ligando presente durante la coprecipitación (citrato, ácido oleico, polímero) limita el crecimiento y la agregación de las ferritas y estabiliza el ferrofluido; añadido después, solo cambia la dispersión. Hay que anotar el momento de adición y la cantidad, porque cambian el tamaño y la dispersabilidad. | R5, R4 |
| **Modo de separación (centrifugación, filtración, decantación magnética)**<br/>`separation_mode` |  | centrifuge | La decantación magnética de las ferritas solo retiene las partículas lo bastante grandes o agregadas para responder al imán, y la centrifugación a baja aceleración pierde los finos: la población recuperada no es toda la población formada. Precisar la velocidad o la aceleración, la duración o la intensidad del imán. | R5 |
| **Modo de secado**<br/>`drying_mode` |  | dry | La liofilización o el secado al vacío a baja temperatura conservan la superficie de los HDL y limitan la oxidación de las ferritas; un secado en estufa al aire favorece la agregación dura y la oxidación superficial. A menudo ausente de los artículos. | R1, R7 |

## Resultados que registrar en el producto

- Rendimiento `yield` (%)

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Revisión de referencia de los hidróxidos dobles laminares (más de 5 000 citas): fórmula general, preparación por coprecipitación, papel de la relación de cationes y del anión interlaminar. Fondo de la plantilla para los HDL; no se ha encontrado ningún manual en acceso abierto sobre la coprecipitación en general.
- **R2**: Revisión didáctica sobre la coprecipitación de HDL Mg-Al, Zn-Al y Ca-Al: pH constante o variable, urea, tratamiento hidrotermal; utilizada para el modo de adición, el pH, el envejecimiento y el lavado.
- **R3**: Revisión dedicada al efecto de las condiciones de síntesis (sobresaturación, pH, temperatura, envejecimiento, anión) sobre la formación de HDL; fuente de los efectos de la concentración, la temperatura y el envejecimiento. Volumen y páginas no consultados.
- **R4**: Artículo fundacional de la coprecipitación de magnetita en medio alcalino y de la preparación de ferrofluidos iónicos sin estabilizante orgánico. Las fuentes secundarias discrepan sobre la primera página (1247 o 131); DOI no consultado.
- **R5**: Revisión de referencia sobre óxidos de hierro magnéticos: coprecipitación, efecto de la relación Fe³⁺/Fe²⁺, de la base, del pH, de la temperatura y de los estabilizantes añadidos in situ.
- **R6**: Diseño de experimentos sobre la coprecipitación de magnetita: concentración de sales, temperatura, relación OH/Fe y relación Fe³⁺/Fe²⁺; tamaños de 3 a 17 nm, efecto de la concentración y de una relación hidróxido/hierro hiperestequiométrica (1,4:1) sobre el tamaño y la imanación. DOI no consultado.
- **R7**: Relaciona la proporción de magnetita y maghemita con las condiciones de coprecipitación; muestra que en medio muy alcalino la magnetita se forma incluso sin atmósfera inerte. Fuente para la atmósfera, la base y el secado.

</details>
