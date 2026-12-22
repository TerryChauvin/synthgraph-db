<!-- langues --><p align="center"><a href="../../../en/grids/methods/hot_injection.md">English</a> · <a href="../../../../grilles/methodes/hot_injection.md">Français</a> · <b>Español</b></p>

# Inyección en caliente (síntesis coloidal)

`hot_injection` · [Volver a las plantillas de método](README.md)

> Un precursor se inyecta de golpe en un disolvente muy caliente: todos los cristales nacen casi al mismo tiempo.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 14 esenciales, 5 recomendados |
| **Fuentes** | 11, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | LaMer V. K., Dinegar R. H., Theory, Production and Mechanism of Formation of Monodispersed Hydrosols, Journal of the American Chemical Society 72, 4847–4854, 1950. | artículo fundacional | [DOI](https://doi.org/10.1021/ja01167a001) | todavía no |
| R2 | Murray C. B., Norris D. J., Bawendi M. G., Synthesis and characterization of nearly monodisperse CdE (E = S, Se, Te) semiconductor nanocrystallites, Journal of the American Chemical Society 115, 8706–8715, 1993. | artículo fundacional | [DOI](https://doi.org/10.1021/ja00072a025) | todavía no |
| R3 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | revisión | [DOI](https://doi.org/10.1002/anie.200603148) | todavía no |
| R4 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | revisión | [DOI](https://doi.org/10.1002/smll.201002022) | todavía no |
| R5 | Mourdikoudis S., Liz-Marzán L. M., Oleylamine in Nanoparticle Synthesis, Chemistry of Materials 25, 1465–1476, 2013. | revisión | [DOI](https://doi.org/10.1021/cm4000476) | todavía no |
| R6 | Yu W. W., Peng X., Formation of high-quality CdS and other II–VI semiconductor nanocrystals in noncoordinating solvents: tunable reactivity of monomers, Angewandte Chemie International Edition 41, 2368–2371, 2002. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/1521-3773(20020703)41:13<2368::AID-ANIE2368>3.0.CO;2-G) | todavía no |
| R7 | Wang F., Tang R., Buhro W. E., The trouble with TOPO; identification of adventitious impurities beneficial to the growth of cadmium selenide quantum dots, rods, and wires, Nano Letters 8, 3521–3524, 2008. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/nl801692g) | todavía no |
| R8 | Purification of Oleylamine for Materials Synthesis and Spectroscopic Diagnostics for trans Isomers, Chemistry of Materials 31, 1223–1230, 2019 (auteurs non relevés sur la page consultée). | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.chemmater.8b04198) | todavía no |
| R9 | Zhang J., Crisp R. W., Gao J., Kroupa D. M., Beard M. C., Luther J. M., Synthetic Conditions for High-Accuracy Size Control of PbS Quantum Dots, Journal of Physical Chemistry Letters 6, 1830–1833, 2015. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.jpclett.5b00689) | todavía no |
| R10 | Protesescu L., Yakunin S., Bodnarchuk M. I., Krieg F., Caputo R., Hendon C. H., Yang R. X., Walsh A., Kovalenko M. V., Nanocrystals of Cesium Lead Halide Perovskites (CsPbX3, X = Cl, Br, and I): Novel Optoelectronic Materials Showing Bright Emission with Wide Color Gamut, Nano Letters 15, 3692–3696, 2015. | artículo fundacional | [DOI](https://doi.org/10.1021/nl5048779) | todavía no |
| R11 | Vighnesh K., Wang S., Liu H., Rogach A. L., Hot-Injection Synthesis Protocol for Green-Emitting Cesium Lead Bromide Perovskite Nanocrystals, ACS Nano, 2022. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsnano.2c11689) | todavía no |

## Explicación

Síntesis de nanocristales coloidales por inyección rápida de un precursor (a menudo el anión: calcógeno complejado por una fosfina, sililamida, oleato de cesio) en un disolvente caliente (120–350 °C) que contiene el otro precursor y ligandos (ácidos grasos, aminas, fosfinas, óxidos de fosfina). La inyección crea una sobresaturación brusca seguida de una ráfaga de nucleación; la caída de temperatura y el consumo de monómeros detienen la nucleación, y luego los núcleos crecen (separación nucleación-crecimiento de LaMer). El tamaño se regula con la temperatura, la concentración de ligando, la relación de precursores y la duración del crecimiento. Productos: puntos cuánticos II-VI, IV-VI y III-V, perovskitas halogenadas, óxidos y metales.

**Qué cubre la plantilla.** Incluidos: cualquier ruta coloidal en la que un reactivo se inyecta de golpe en un medio ya caliente, incluida la inyección de un precursor de corteza (crecimiento de corteza por inyección única) y las síntesis en pocos segundos de las perovskitas CsPbX3. Excluidos: calentamiento progresivo de todos los reactivos desde la temperatura ambiente (heat_up); adición lenta y continua con bomba de jeringa durante el crecimiento (addition_rate en una ruta heat_up o hot_injection según el artículo; señalarlo); inyección a temperatura ambiente o reprecipitación con antidisolvente (room_temperature_solution); reactor continuo (flow_synthesis). Una ruta puede llevar también thermal_decomposition si el precursor inyectado es un precursor molecular único que se descompone.

**Pasos habituales**: `dissolve`, luego `mix`, luego `degas`, luego `heat`, luego `inject`, luego `react`, luego `quench`, luego `cool`, luego `add`, luego `centrifuge`, luego `wash`, luego `disperse`, luego `store`, luego `collect`.

## Parámetros

### Esenciales (14)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza exacta de los dos precursores (fuente de catión y de anión, forma química, preparación del precursor complejado)**<br/>`precursor_identity` |  | dissolve | La reactividad de los precursores fija la velocidad de formación de monómeros y, por tanto, el número de núcleos: sustituir el dimetilcadmio por CdO o un carboxilato, o el TOPSe por una selenourea, cambia el tamaño obtenido a igual temperatura. La preparación del precursor complejado (oleato de cesio o de plomo formado in situ, complejo fosfina-calcógeno) forma parte de la definición del reactivo y debe darse. | R2, R6, R10 |
| **Pureza, grado, proveedor y lote de disolventes y ligandos (TOPO, oleilamina, ácido oleico, octadeceno)**<br/>`reagent_purity` | % | dissolve | Las impurezas fosforadas del TOPO comercial (óxido de di-n-octilfosfina, ácidos fosfínicos y fosfónicos) varían de un lote a otro y deciden la forma: puntos, bastones o hilos de CdSe; de ahí síntesis irreproducibles de un lote de TOPO a otro. La oleilamina suele ser de grado técnico (70 % o 80–90 %), con isómeros y carbamatos. El grado y el proveedor son el mínimo; es preferible una purificación declarada. | R7, R8, R5 |
| **Disolvente de reacción (coordinante o no) y volumen**<br/>`solvent` |  | mix | Un disolvente no coordinante como el octadeceno permite regular la reactividad de los monómeros solo mediante la concentración de ligando, mientras que un disolvente coordinante (TOPO, oleilamina) se une a los precursores y a las superficies. El punto de ebullición limita la temperatura de inyección y de crecimiento. | R6, R3 |
| **Naturaleza y cantidad de ligandos (ácido graso, amina, fosfina) y relación ligando/metal**<br/>`ligand_concentration` | mol/mol | mix | Aumentar el ácido libre aumenta la solubilidad del soluto, disminuye el número de núcleos y da nanocristales más grandes y más dispersos; para PbS, la posición del primer pico excitónico varía linealmente con la cantidad de ácido oleico a una temperatura de inyección dada, lo que la convierte en la palanca de tamaño más fina. Para CsPbX3, la relación ácido oleico/oleilamina fija la forma. Una cantidad de ligando dada en volumen sin grado es ambigua. | R9, R10, R6 |
| **Concentración de los precursores en el matraz y en la disolución inyectada**<br/>`molar_concentration` | mol/L | mix | La concentración fija la sobresaturación inicial y, por tanto, el número de núcleos y el tamaño final a conversión completa; una concentración más alta da en general cristales más pequeños pero más numerosos, con riesgo de nucleación prolongada. Condiciona también el escalado. | R4, R3 |
| **Relación molar catión/anión de los precursores**<br/>`molar_ratio` |  | mix | El precursor en defecto limita el tamaño final y el exceso del otro permanece en disolución o en la superficie; para perovskitas y calcogenuros, la relación cambia también la composición superficial y la luminiscencia. A menudo puede calcularse, pero rara vez se escribe. | R9, R10 |
| **Desgasificación: temperatura, duración y vacío (o purga) antes de la inyección**<br/>`temperature` | °C | degas | El calentamiento a vacío (típicamente 100–120 °C durante 30 min a 1 h) retira el agua, el oxígeno y el ácido acético o el agua formados por la complejación de óxidos y acetatos; una desgasificación insuficiente deja agua que hidroliza los precursores u oxida las superficies, y cambia la reactividad. El protocolo detallado de CsPbBr3 la considera un factor externo de reproducibilidad. | R11, R10 |
| **Atmósfera durante la reacción (nitrógeno, argón, línea de Schlenk, caja de guantes para los precursores)**<br/>`atmosphere` |  | inject | Los precursores fosfina-calcógeno, sililados u organometálicos se oxidan o hidrolizan al aire; una entrada de aire durante el crecimiento degrada el rendimiento cuántico y puede cambiar la fase. Saber si los precursores se preparan o no en caja de guantes es una información útil. | R2, R11 |
| **Temperatura de inyección (temperatura del matraz en el momento de la inyección)**<br/>`temperature` | °C | inject | La temperatura de inyección fija la reactividad en el momento de la nucleación: para CsPbX3, el tamaño (4–15 nm) se regula con la temperatura (140–200 °C) más que con la duración, ya que el crecimiento ocurre en 1–3 s; para PbS, cada temperatura de inyección (95 a 185 °C) da su propia recta tamaño/ácido oleico. Solo se cita en uno de los tres pasos de inyección de las extracciones v2. | R10, R9, R2 |
| **Modo de inyección (rápida, de golpe con jeringa; duración de la inyección; aguja y diámetro)**<br/>`addition_mode` |  | inject | La separación nucleación-crecimiento supone una inyección en menos de un segundo en un medio bien agitado; una inyección lenta prolonga la nucleación y ensancha la distribución de tamaños. Es el punto más difícil de reproducir y de escalar, de ahí el interés de las jeringas automatizadas. | R4, R1, R3 |
| **Temperatura de crecimiento tras la inyección (si difiere de la temperatura de inyección)**<br/>`temperature_growth`<br/>*solo si: difiere de la temperatura de inyección* | °C | react | El crecimiento suele realizarse por debajo de la temperatura de inyección (CdTe inyectado hacia 240 °C y crecido a 190–220 °C); un crecimiento demasiado caliente desencadena una maduración de Ostwald que ensancha la distribución, y uno demasiado frío deja monómeros sin consumir. Los autores ajustan a veces esta temperatura durante la síntesis siguiendo la anchura de la banda de absorción. | R2, R4 |
| **Duración del crecimiento entre la inyección y la detención**<br/>`duration` | s | react | Para los calcogenuros, el tamaño crece durante minutos u horas y las alícuotas dan una serie de tamaños; para CsPbX3, lo esencial ocurre en unos segundos y la detención debe producirse en menos de 5 s. La duración debe darse con su punto de partida (fin de la inyección). | R10, R11, R2 |
| **Detención de la reacción (baño de hielo, retirada del calentamiento, adición de disolvente frío) y demora**<br/>`cooling` |  | quench | En las síntesis rápidas, el temple inmediato en agua helada detiene el crecimiento y evita fases parásitas; un enfriamiento al aire deja que el crecimiento continúe durante minutos. El modo y la demora son necesarios para reproducir el tamaño. | R11, R10 |
| **Purificación: antidisolvente (naturaleza, relación de volumen) y disolvente de redispersión**<br/>`antisolvent` | v/v | add | El antidisolvente polar (acetona, metanol, acetato de metilo) precipita los nanocristales pero retira además parte de los ligandos superficiales; en las perovskitas halogenadas, un antidisolvente demasiado polar las degrada. El contenido de ligando tras la purificación cambia el rendimiento cuántico y la estabilidad coloidal. | R11, R2 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Volumen y temperatura de la disolución inyectada**<br/>`volume` | mL | inject | Una disolución fría de unos mililitros inyectada en unas decenas de mililitros hace caer la temperatura varias decenas de grados, lo que forma parte del mecanismo de detención de la nucleación; la relación de volúmenes fija la magnitud de esta caída. Rara vez se precisa; a menudo se deduce de las cantidades. | R2, R4 |
| **Agitación (velocidad, tipo de agitador, tamaño del matraz)**<br/>`stirring_speed` | rpm | react | La mezcla de la disolución inyectada condiciona la homogeneidad de la sobresaturación y, por tanto, la anchura de la distribución de tamaños; depende de la velocidad y de la geometría de la barra y del matraz, lo que explica parte de las dificultades de escalado. | R4 |
| **Centrifugación (velocidad o aceleración, duración) y posible selección de tamaño**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugación y la precipitación selectiva por tamaño retiran las partículas más pequeñas o más grandes; la distribución publicada puede depender tanto de esta etapa como de la síntesis. La precipitación selectiva se usa explícitamente en la ruta de referencia del CdSe. | R2, R11 |
| **Número de ciclos de precipitación y redispersión**<br/>`repetitions` |  | wash | Cada ciclo retira ligandos libres y unidos; son habituales dos o tres ciclos, y por encima bajan la estabilidad coloidal y el rendimiento cuántico. Se indica en aproximadamente la mitad de los lavados de las extracciones v2. | R11 |
| **Conservación (disolvente, concentración, atmósfera, luz, temperatura, tiempo antes de la medida)**<br/>`storage_conditions` |  | store | Los nanocristales evolucionan tras la síntesis (oxidación, pérdida de ligandos, transformación de fase de las perovskitas); el plazo y las condiciones entre la síntesis y la medida explican diferencias de rendimiento cuántico. El protocolo de CsPbBr3 sitúa estas condiciones entre los factores de reproducibilidad. | R11 |

## Resultados que registrar en el producto

- Rendimiento químico (fracción del precursor limitante convertida) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (11)</summary>

- **R1**: Modelo de nucleación en ráfaga seguida de un crecimiento controlado, base de todas las síntesis de nanocristales monodispersos.
- **R2**: Artículo fundacional de la inyección en caliente: inyección rápida de organometálicos en un disolvente coordinante caliente, nucleación discreta, crecimiento controlado, ajuste de la temperatura de crecimiento, precipitación selectiva por tamaño; temperaturas de inyección y de crecimiento según la composición.
- **R3**: Revisión de referencia sobre la síntesis de nanocristales monodispersos (inyección en caliente, calentamiento progresivo, descomposición térmica, poliol) y sobre los mecanismos de nucleación y enfoque de tamaños. Hace las veces de manual.
- **R4**: Revisión de los mecanismos de los dos métodos (nucleación en ráfaga, crecimiento limitado por difusión, enfoque) y explicación teórica del papel de la sobresaturación, la concentración y la mezcla.
- **R5**: Funciones de la oleilamina (disolvente, ligando, reductor, complejante que forma precursores secundarios); calidad comercial e impurezas. Citada para reagent_purity.
- **R6**: Introduce el octadeceno no coordinante: la reactividad de los monómeros y, por tanto, el tamaño se regulan con la concentración de ácido oleico (más ácido, cristales más grandes).
- **R7**: Las impurezas fosforadas del TOPO comercial varían de un lote a otro y deciden el crecimiento de puntos, bastones o hilos de CdSe; identificación por RMN de 31P y readición controlada en TOPO purificado para hacer reproducibles las síntesis.
- **R8**: Compara la oleilamina técnica al 70 % con calidades más puras, identifica isómeros trans y carbamatos formados con el CO2 del aire y propone una purificación; justifica declarar el grado y el lote. Autores por recuperar desde el PC.
- **R9**: Relación lineal reproducible entre la cantidad de ácido oleico y la posición del pico excitónico de PbS para temperaturas de inyección de 95 a 185 °C; el tamaño queda fijado por el ácido oleico a una temperatura de inyección dada.
- **R10**: Ruta de referencia de los CsPbX3: oleato de cesio inyectado en PbX2 solubilizado con oleilamina/ácido oleico en octadeceno a 140–200 °C; crecimiento en 1–3 s, tamaño regulado por la temperatura más que por la duración.
- **R11**: Protocolo detallado y factores de reproducibilidad intrínsecos y extrínsecos: preparación de los precursores, temple en baño de hielo en menos de 5 s, purificación y conservación.

</details>
