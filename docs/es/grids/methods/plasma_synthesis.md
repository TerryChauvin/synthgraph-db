<!-- langues --><p align="center"><a href="../../../en/grids/methods/plasma_synthesis.md">English</a> · <a href="../../../../grilles/methodes/plasma_synthesis.md">Français</a> · <b>Español</b></p>

# Síntesis y tratamiento por plasma (plasma frío, descarga, arco, plasma-líquido)

`plasma_synthesis` · [Volver a las plantillas de método](README.md)

> Un gas ionizado aporta la energía que descompone los precursores o modifica la superficie.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 7 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Kortshagen U. R., Sankaran R. M., Pereira R. N., et al., Nonthermal plasma synthesis of nanocrystals: fundamental principles, materials, and applications, Chemical Reviews 116(18), 11061-11127, 2016. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.6b00039) | todavía no |
| R2 | Mariotti D., Sankaran R. M., Microplasmas for nanomaterials synthesis, Journal of Physics D: Applied Physics 43(32), 323001, 2010. | revisión | [DOI](https://doi.org/10.1088/0022-3727/43/32/323001) | todavía no |
| R3 | Mariotti D., Sankaran R. M., Perspectives on atmospheric-pressure plasmas for nanofabrication, Journal of Physics D: Applied Physics 44(17), 174023, 2011. | revisión | [DOI](https://doi.org/10.1088/0022-3727/44/17/174023) | todavía no |
| R4 | Bruggeman P. J., Kushner M. J., Locke B. R., Gardeniers J. G. E., Graham W. G., Graves D. B., et al., Plasma-liquid interactions: a review and roadmap, Plasma Sources Science and Technology 25, 053002, 2016. | revisión | [DOI](https://doi.org/10.1088/0963-0252/25/5/053002) | todavía no |
| R5 | Yu F., Liu M., Ma C., Di L., Dai B., Zhang L., A review on the promising plasma-assisted preparation of electrocatalysts, Nanomaterials 9(10), 1436, 2019. | revisión | [DOI](https://doi.org/10.3390/nano9101436) | todavía no |
| R6 | Xiao D., Ruan Q., Bao D.-L., Luo Y., Huang C., Tang S., Shen J., Cheng C., Chu P. K., Effects of ion energy and density on the plasma etching-induced surface area, edge electrical field, and multivacancies in MoSe2 nanosheets for enhancement of the hydrogen evolution reaction, Small 16(25), e2001470, 2020. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/smll.202001470) | todavía no |
| R7 | Corbella C., Portal S., Kundrapu M. N., Keidar M., Nanosynthesis by atmospheric arc discharges excited with pulsed-DC power: a review, Nanotechnology 33(34), 2022. | revisión | [DOI](https://doi.org/10.1088/1361-6528/ac6bad) | todavía no |

## Explicación

Un gas parcialmente ionizado, mantenido por un campo eléctrico continuo, de radiofrecuencia, de microondas o pulsado, proporciona electrones energéticos, iones, radicales y fotones que disocian precursores, nuclean partículas en fase gaseosa, reducen iones metálicos en un líquido en contacto con el plasma o modifican la superficie de un sólido (grabado, vacantes, dopado, injerto). En los plasmas fríos, los electrones están a unos pocos eV mientras el gas permanece cerca de la temperatura ambiente, y las partículas en crecimiento pueden calentarse muy por encima de la temperatura del gas; en los arcos y los plasmas térmicos, todo el medio está a varios miles de kelvin. Los productos típicos son nanocristales sin ligandos (Si, metales, nitruros), carbonos (nanotubos y grafeno de arco), coloides metálicos y catalizadores con vacantes o dopados en superficie.

**Qué abarca la plantilla.** Incluido: síntesis de nanopartículas en fase gaseosa en un plasma frío o térmico, descarga de arco entre electrodos (nanotubos, fullerenos, núcleo-corteza), microplasmas y plasmas en contacto con un líquido o sumergidos (plasma en disolución) para reducir sales, tratamientos superficiales por plasma de un sólido ya formado (grabado con Ar, creación de vacantes de oxígeno, dopado con N o P, oxidación, reducción con H2, exfoliación asistida por plasma) en DBD, RF, microondas o chorro. Excluido: la PECVD que hace crecer una película a partir de precursores gaseosos sobre un sustrato (chemical_vapor_deposition); la pulverización con magnetrón y el arco catódico usados para depositar una película (physical_vapor_deposition); la ALD asistida por plasma (atomic_layer_deposition); la ablación láser en líquido (laser_ablation). Un tratamiento por plasma de unos minutos aplicado a un catalizador sintetizado de otra forma es una ruta plasma_synthesis vinculada como rama o etapa de postratamiento de la ruta de origen.

**Etapas habituales**: `dissolve`, después `transfer`, después `degas`, después `plasma_treat`, después `wash`, después `centrifuge`, después `dry`, después `collect`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo de fuente de plasma y modo de acoplamiento (DBD, RF capacitiva o inductiva, microondas, descarga DC, arco, microplasma, chorro, plasma en disolución)**<br/>`plasma_source_type` |  | plasma_treat | Las fuentes difieren en la densidad electrónica, la temperatura electrónica, la temperatura del gas y la energía de los iones que alcanzan la muestra: un plasma RF a baja presión, una descarga de barrera dieléctrica a presión atmosférica y un arco no producen ni las mismas especies ni los mismos efectos térmicos. La palabra «plasma» por sí sola no permite reproducir un tratamiento; hacen falta el tipo de descarga, el acoplamiento y la geometría de los electrodos. | R1, R2, R4 |
| **Gas plasmógeno y composición (Ar, N2, H2, O2, NH3, mezclas)**<br/>`atmosphere` |  | plasma_treat | El gas determina la química del tratamiento: el argón actúa sobre todo por bombardeo y grabado físico (vacantes de oxígeno en Co3O4 por arranque de oxígeno de la red), el nitrógeno o el amoniaco dopan con nitrógeno, el hidrógeno reduce, el oxígeno oxida e injerta grupos oxigenados. Un mismo catalizador tratado en Ar o en N2 da dos materiales distintos. Las mezclas deben indicarse con sus proporciones. | R5, R6, R1 |
| **Presión de trabajo**<br/>`pressure` | Pa o mbar | plasma_treat | La presión determina el recorrido libre medio, la energía de los iones que golpean la superficie y el régimen de la descarga: a baja presión (de unos pocos Pa a unos cientos de Pa), plasma difuso e iones energéticos; a presión atmosférica, riesgos de inestabilidad y calentamiento que los microplasmas evitan. Una receta de tratamiento no puede trasladarse de un régimen a otro. | R2, R3, R1 |
| **Potencia de la descarga (consigna y, si es posible, potencia absorbida)**<br/>`power` | W | plasma_treat | La potencia determina la densidad de especies reactivas y la energía aportada a la superficie: para MoSe2, un tratamiento a 20 W crea huecos y vacantes favorables a la reacción de evolución de hidrógeno, mientras que potencias mayores dañan el material. Potencia y duración están ligadas: un estado superficial dado se obtiene con una potencia mayor y una duración menor, o a la inversa. La potencia de consigna del generador suele diferir de la absorbida por el plasma. | R6, R5, R1 |
| **Tensión y corriente de descarga (arco, descarga DC, plasma en disolución)**<br/>`potential_current` | V y A | plasma_treat | Para los arcos y las descargas en contacto con un líquido, la tensión y la corriente determinan la erosión de los electrodos, la temperatura del plasma y el flujo de electrones que reduce los iones metálicos en la interfaz plasma-líquido; sustituyen a la potencia como consigna. En arco pulsado, la amplitud, la frecuencia y el ciclo de trabajo regulan la temperatura y la densidad del plasma. | R7, R4, R2 |
| **Duración del tratamiento o de la síntesis**<br/>`duration` | s o min | plasma_treat | La duración del tratamiento determina la concentración de vacantes, el grado de dopado o la profundidad de grabado; más allá de un óptimo, la superficie queda demasiado dañada, se amorfiza o pierde su actividad. En síntesis plasma-líquido, la cantidad de partículas crece con el tiempo. Los tratamientos cortos (de segundos a minutos) hacen que este dato sea crítico. | R5, R6 |
| **Tiempo de residencia de las partículas en la zona de plasma (síntesis en fase gaseosa)**<br/>`residence_time` | ms | plasma_treat | En los reactores de flujo, el tiempo que las partículas pasan en la descarga, fijado por el caudal, la presión y la longitud de la zona activa, determina su tamaño y su cristalinidad; la carga negativa de las partículas limita su aglomeración durante ese tiempo. Es la variable de control del tamaño más directa en la síntesis de nanocristales por plasma frío, raramente indicada de forma explícita. | R1, R3 |
| **Precursor gaseoso o vaporizado (SiH4, metalocenos, hidrocarburos) y su dilución**<br/>`precursor_identity` |  | plasma_treat | En síntesis en fase gaseosa, la naturaleza y la presión parcial del precursor determinan la velocidad de nucleación y de crecimiento, la composición y el dopado (el plasma facilita la incorporación de dopantes gracias a la diferencia de potencial químico entre la fase gaseosa y la superficie). El precursor no es aplicable a un simple tratamiento superficial. | R1 |
| **Electrodos: material, forma, separación, electrodo consumible**<br/>`electrode_material` |  | plasma_treat | En los arcos y los plasmas en disolución, los electrodos se erosionan y aportan materia: un electrodo de grafito dopado con metal produce nanotubos, un electrodo metálico libera partículas o iones que contaminan o constituyen el producto. El material, el diámetro y la separación de los electrodos determinan también la estabilidad de la descarga. | R7, R4 |
| **Líquido en contacto con el plasma (agua, etanol, líquido iónico)**<br/>`solvent` |  | plasma_treat | En la interfaz plasma-líquido, electrones solvatados, radicales (OH, H) y especies nitrogenadas reaccionan con los solutos; la naturaleza del líquido determina las reacciones secundarias (formación de H2O2, acidificación por NOx, descomposición del disolvente orgánico) que modifican la reducción de las sales y la estabilidad de los coloides. No aplicable a los tratamientos en fase gaseosa. | R4, R2 |
| **Concentración del precursor metálico y de los estabilizantes en el líquido**<br/>`molar_concentration` | mmol/L | dissolve | En electroquímica plasma-líquido, la concentración de sal metálica (HAuCl4, AgNO3) y de estabilizante (fructosa, citrato) determina la velocidad de reducción y el tamaño de las partículas, como en una reducción química cuyo reductor fuera el flujo de electrones del plasma. El pH y la conductividad de la disolución modifican la propia descarga. | R2, R4 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Caudal de los gases**<br/>`gas_flow` | sccm o L/min | plasma_treat | El caudal determina la renovación de las especies y, en síntesis en fase gaseosa, el tiempo de residencia de las partículas en la descarga; a presión atmosférica, los caudales elevados estabilizan la descarga pero reducen el tiempo disponible para la nucleación. A menudo se omite en los tratamientos superficiales. | R1, R3 |
| **Frecuencia de excitación (RF 13,56 MHz, microondas 2,45 GHz, kHz para las DBD)**<br/>`frequency` | Hz | plasma_treat | La frecuencia determina el modo de calentamiento de los electrones, la densidad del plasma y la formación de la vaina delante de la muestra, y por tanto la energía de los iones; distingue además las descargas DBD (kHz) de las fuentes de RF y de microondas. A menudo está implícita. | R1, R7 |
| **Régimen pulsado: frecuencia de pulso, ciclo de trabajo, duración del pulso**<br/>`pulse_parameters` | kHz, % | plasma_treat | La modulación de la descarga hace variar periódicamente la temperatura y la densidad del plasma; permite controlar el crecimiento de las partículas y usar la potencia con mayor eficacia, y cambia la naturaleza de las nanoestructuras producidas por arco. A igual potencia media, un plasma pulsado y un plasma continuo no dan el mismo producto. | R7 |
| **Posición de la muestra: distancia al electrodo o a la boquilla, dentro de la descarga o aguas abajo**<br/>`distance` | mm | plasma_treat | Una muestra situada en el resplandor recibe iones y electrones; situada aguas abajo (plasma remoto), recibe sobre todo radicales de vida suficientemente larga. Para un chorro o una DBD, la distancia a la boquilla o al electrodo determina el flujo de especies y el calentamiento. A menudo se omite. | R4, R3 |
| **Polarización de la muestra o energía de los iones**<br/>`substrate_bias` | V o eV | plasma_treat | La energía y la densidad de los iones que golpean la superficie determinan el grabado y la creación de orificios pasantes y vacantes: un estudio sobre MoSe2 relaciona estas dos magnitudes, simuladas, con la actividad catalítica obtenida. Polarizar la muestra ofrece un ajuste de la energía independiente de la potencia. | R6 |
| **Temperatura de la muestra o del gas durante el tratamiento**<br/>`temperature` | °C | plasma_treat | Incluso en plasma frío, la muestra se calienta por recombinación y bombardeo; las partículas en crecimiento pueden superar con mucho la temperatura del gas, lo que permite cristalizar a una temperatura aparente baja. Distinguir una modificación debida al plasma de un simple recocido exige conocer esta temperatura, que casi nunca se mide. | R1 |
| **Cantidad tratada y disposición (masa de polvo, espesor del lecho, electrodo sobre soporte)**<br/>`mass` | mg | plasma_treat | El plasma solo trata la superficie expuesta: un polvo extendido en capa fina y un polvo amontonado no reciben la misma dosis, de ahí que las muestras sean heterogéneas. Los tratamientos sobre electrodos autosoportados (espuma, tejido de carbono) son más uniformes. La cantidad tratada se indica raramente. | R5 |

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Revisión de fondo de la síntesis de nanocristales en plasma frío: calentamiento selectivo de las partículas por encima de la temperatura del gas, carga de las partículas que limita la aglomeración, dopado facilitado, reactores, materiales producidos; lista completa de autores pendiente de tomar del artículo.
- **R2**: Revisión de los microplasmas para la síntesis de nanomateriales, en fase gaseosa y en contacto con líquidos (reducción directa de sales metálicas acuosas a coloides); características de las descargas y perspectivas de escalado.
- **R3**: Trata las inestabilidades y el calentamiento de los plasmas a alta presión, la estabilización mediante microplasmas, la nucleación en fase gaseosa y el acoplamiento con agua o etanol; útil para la presión, los caudales y el tiempo de residencia.
- **R4**: Revisión y hoja de ruta de las interacciones plasma-líquido: tipos de descargas en contacto con el líquido o en su seno, transporte y reacciones de las especies en la interfaz, aplicaciones como la síntesis de nanopartículas.
- **R5**: Revisión en acceso abierto de las preparaciones y modificaciones de electrocatalizadores por plasma: grabado, vacantes de oxígeno (Co3O4 tratado en Ar), dopado con N mediante plasma de N2 o N2/H2, depósito de metales por plasma en disolución.
- **R6**: Relaciona la energía y la densidad de los iones del plasma (potencia, 20 W óptimo) con el grabado, las vacantes múltiples y la actividad HER de MoSe2, con simulación del plasma.
- **R7**: Revisión de la síntesis por arco a presión atmosférica en régimen pulsado (núcleo-corteza, dicalcogenuros, nanotubos, grafeno): papel de la frecuencia, el ciclo de trabajo y la amplitud, de la composición del plasma y de la potencia consumida.

</details>
