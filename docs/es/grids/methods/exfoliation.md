<!-- langues --><p align="center"><a href="../../../en/grids/methods/exfoliation.md">English</a> · <a href="../../../../grilles/methodes/exfoliation.md">Français</a> · <b>Español</b></p>

# Exfoliación de materiales laminares (líquida, mecánica, electroquímica, por intercalación)

`exfoliation` · [Volver a las plantillas de método](README.md)

> Un cristal en capas (grafito, MoS2) se separa en láminas muy delgadas.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 17 esenciales, 5 recomendados |
| **Fuentes** | 10, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Nicolosi V., Chhowalla M., Kanatzidis M. G., Strano M. S., Coleman J. N., Liquid exfoliation of layered materials, Science 340, 1226419, 2013. | revisión | sin enlace | todavía no |
| R2 | Hernandez Y., Nicolosi V., Lotya M., Blighe F. M., Sun Z., De S., et al., Coleman J. N., High-yield production of graphene by liquid-phase exfoliation of graphite, Nature Nanotechnology 3(9), 563-568, 2008. | artículo fundacional | [DOI](https://doi.org/10.1038/nnano.2008.215) | todavía no |
| R3 | Coleman J. N., et al., Two-dimensional nanosheets produced by liquid exfoliation of layered materials, Science 331(6017), 568-571, 2011. | artículo fundacional | [DOI](https://doi.org/10.1126/science.1194975) | todavía no |
| R4 | Backes C., Szydłowska B. M., Harvey A., Yuan S., Vega-Mayoral V., Davies B. R., et al., Coleman J. N., Production of highly monolayer enriched dispersions of liquid-exfoliated nanosheets by liquid cascade centrifugation, ACS Nano 10(1), 1589-1601, 2016. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsnano.5b07228) | todavía no |
| R5 | Paton K. R., Varrla E., Backes C., Smith R. J., Khan U., O'Neill A., et al., Coleman J. N., Scalable production of large quantities of defect-free few-layer graphene by shear exfoliation in liquids, Nature Materials 13(6), 624-630, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/nmat3944) | todavía no |
| R6 | Novoselov K. S., Geim A. K., Morozov S. V., Jiang D., Zhang Y., Dubonos S. V., Grigorieva I. V., Firsov A. A., Electric field effect in atomically thin carbon films, Science 306(5696), 666-669, 2004. | artículo fundacional | [DOI](https://doi.org/10.1126/science.1102896) | todavía no |
| R7 | Eda G., Yamaguchi H., Voiry D., Fujita T., Chen M., Chhowalla M., Photoluminescence from chemically exfoliated MoS2, Nano Letters 11(12), 5111-5116, 2011. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/nl201874w) | todavía no |
| R8 | Parvez K., Wu Z.-S., Li R., Liu X., Graf R., Feng X., Müllen K., Exfoliation of graphite into graphene in aqueous solutions of inorganic salts, Journal of the American Chemical Society 136(16), 6083-6091, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ja5017156) | todavía no |
| R9 | Backes C., Smith R. J., McEvoy N., et al., Coleman J. N., Edge and confinement effects allow in situ measurement of size and thickness of liquid-exfoliated nanosheets, Nature Communications 5, 4576, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/ncomms5576) | todavía no |
| R10 | Paredes J. I., Villar-Rodil S., Biomolecule-assisted exfoliation and dispersion of graphene and other two-dimensional materials: a review of recent progress and applications, Nanoscale 8(34), 15389-15413, 2016. | revisión | [DOI](https://doi.org/10.1039/c6nr02039a) | todavía no |

## Explicación

Un cristal laminar (grafito, MoS2, WS2, h-BN, MXenos, arcillas, óxidos laminares, MOF o COF laminares) se separa en láminas de una a unas pocas capas venciendo las interacciones entre capas: por cizalla o cavitación en un líquido cuya energía superficial es próxima a la del material (exfoliación en fase líquida), por clivaje con cinta adhesiva (exfoliación mecánica) o por inserción de iones o moléculas entre las capas seguida de una dispersión (intercalación química o electroquímica). Las dispersiones obtenidas son polidispersas en espesor y tamaño lateral y casi siempre se clasifican por centrifugación. El método da láminas sin defectos en el plano basal (vía líquida) o láminas funcionalizadas o en fase metaestable (rutas por intercalación, 1T-MoS2).

**Qué cubre la plantilla.** Incluidos: exfoliación en fase líquida con ultrasonidos (baño o sonda) o por cizalla (mezclador de rotor), en un disolvente o en agua con tensioactivo, polímero o biomolécula; clasificación por centrifugación en cascada; exfoliación mecánica con cinta adhesiva; intercalación con n-butillitio u otros iones seguida de dispersión en agua; exfoliación electroquímica anódica o catódica; deslaminación de MXenos tras el ataque químico. Excluidos: la oxidación del grafito a óxido de grafito (graphite_oxidation), incluso si le sigue la exfoliación del óxido, salvo que el artículo describa la exfoliación como etapa distinta; el ataque de la fase MAX para obtener MXeno corresponde a un paso etch de una ruta propia; el crecimiento de láminas por CVD (chemical_vapor_deposition); la exfoliación térmica por choque térmico de un óxido (thermal_treatment); la exfoliación por plasma (plasma_synthesis).

**Pasos habituales**: `disperse`, luego `intercalate`, luego `exfoliate`, luego `sonicate`, luego `centrifuge`, luego `wash`, luego `filter`, luego `dry`, luego `anneal`, luego `collect`.

## Parámetros

### Esenciales (17)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Material laminar de partida: naturaleza, origen (natural, sintético), proveedor, tamaño de los cristalitos, pretratamiento**<br/>`layered_precursor` |  | disperse | El tamaño lateral de los cristalitos de partida limita el de las láminas, y su cristalinidad, pureza y un posible pretratamiento (grafito expandido, recocido) cambian el rendimiento de exfoliación. Dos polvos de MoS2 de proveedores distintos no dan las mismas dispersiones. Los artículos citan a menudo el material sin granulometría ni grado. | R1, R2, R5 |
| **Concentración inicial de material laminar en el líquido**<br/>`mass_concentration` | mg/mL | disperse | La concentración inicial (a menudo de 5 a 100 mg/mL) fija, junto con la energía aportada, la concentración de láminas obtenida y el rendimiento; si es demasiado baja, se exfolia poco material; si es demasiado alta, las partículas se apantallan entre sí. En cizalla, la velocidad de producción crece con la concentración inicial según una ley de escala establecida. No confundir con la concentración final de la dispersión, que es un resultado. | R5, R2 |
| **Líquido de exfoliación (NMP, DMF, IPA, agua, mezclas agua-alcohol)**<br/>`solvent` |  | disperse | La exfoliación líquida funciona cuando la energía superficial del disolvente (o sus parámetros de solubilidad de Hansen) es próxima a la del material, lo que anula el coste energético de separar las capas: NMP para el grafeno, disolventes con parámetro de Hildebrand cercano a 21 MPa^1/2 para el MoO3. Mezclas agua-alcohol (10 a 30 % de IPA o terc-butanol) pueden sustituir a los disolventes tóxicos. El disolvente residual adsorbido es difícil de eliminar y modifica las propiedades medidas. | R2, R3, R1 |
| **Tensioactivo, polímero o biomolécula estabilizante: naturaleza y concentración**<br/>`dispersant` |  | disperse | En medio acuoso, un tensioactivo (colato sódico, SDS), un polímero o una biomolécula (proteínas, ADN, polisacáridos) se adsorbe sobre las láminas y las estabiliza por repulsión electrostática o estérica; su naturaleza y concentración fijan la concentración de láminas alcanzada, y parte permanece en el producto. Las biomoléculas se usan cada vez más en aplicaciones biomédicas. | R10, R1 |
| **Equipo de ultrasonidos: baño o sonda, frecuencia, diámetro de la sonda, modo pulsado**<br/>`sonicator_type` |  | sonicate | Una sonda concentra la energía en un volumen pequeño y exfolia mucho más deprisa que un baño, pero rompe más las láminas y puede liberar titanio; en un baño, la energía depende de la posición del vial y del nivel de agua. El modo pulsado (ciclos de encendido y apagado) limita el calentamiento. La sola palabra «sonicación» no basta. | R1, R2 |
| **Potencia o amplitud de los ultrasonidos**<br/>`power` | W o % | sonicate | La potencia fija la intensidad de la cavitación y, por tanto, la velocidad de exfoliación y la fragmentación lateral de las láminas: más potencia da más material exfoliado, pero láminas más pequeñas. Una amplitud en porcentaje solo tiene sentido con el modelo del equipo; la potencia entregada (calorimétrica) es el dato transferible. Falta en 25 de los 30 pasos de sonicación de las extracciones v2. | R1, R2 |
| **Duración de la sonicación o de la cizalla**<br/>`duration` | h | sonicate | La concentración de láminas exfoliadas crece con la duración, mientras que su tamaño lateral disminuye por fragmentación: la duración regula, pues, el compromiso entre rendimiento y tamaño. Son habituales duraciones de 1 a varias decenas de horas. | R1, R2, R4 |
| **Cizalla: velocidad del rotor, diámetro del rotor, velocidad de cizalla**<br/>`shear_rate` | rpm, mm, s^-1 | exfoliate | En la exfoliación por cizalla, las láminas solo se separan por encima de una velocidad de cizalla local de unos 10^4 s^-1, que depende de la velocidad y del diámetro del rotor; la producción sigue leyes de escala en velocidad, duración, concentración y volumen, lo que permite pasar del laboratorio a cientos de litros. La velocidad sin el diámetro no da la cizalla. | R5 |
| **Aceleración de centrifugación (en g) de cada etapa de clasificación**<br/>`centrifuge_rcf` | g | centrifuge | La centrifugación fija el tamaño y el espesor de las láminas conservadas: en cascada a velocidades crecientes, cada fracción recogida entre dos velocidades tiene un tamaño y un espesor medios distintos, hasta dispersiones enriquecidas al 75 % en monocapas de WS2. Una velocidad en rpm sin el rotor no permite calcular la aceleración en g. El parámetro se cita en aproximadamente la mitad de las centrifugaciones de las extracciones v2. | R4, R9 |
| **Duración de cada centrifugación**<br/>`duration` | min | centrifuge | Junto con la aceleración, la duración fija el tamaño de corte de la sedimentación; dos protocolos a la misma velocidad pero con duraciones distintas no retienen las mismas láminas. La temperatura de la centrífuga también influye a través de la viscosidad del disolvente. | R4 |
| **Fracción conservada (sobrenadante, sedimento entre dos velocidades, proporción recogida)**<br/>`fraction_collected` |  | centrifuge | Según se conserve el sobrenadante de una sola centrifugación, el sedimento redispersado o la fracción comprendida entre dos velocidades, se obtienen láminas de tamaños y espesores distintos. Los artículos escriben a menudo «se recogió el sobrenadante» sin decir qué proporción del volumen. Sin esta información, las propiedades dependientes del tamaño (fotoluminiscencia, actividad de los bordes) no son reproducibles. | R4, R9 |
| **Agente intercalante: naturaleza (n-butillitio, sales de alquilamonio, iones), concentración, relación con el material**<br/>`intercalant` | mol/L o relación molar | intercalate | La intercalación con litio transfiere electrones a la lámina y hace pasar el MoS2 de la fase semiconductora 2H a la fase metálica 1T; la cantidad de litio insertada fija este grado de conversión y el rendimiento de monocapas. El n-butillitio es pirofórico y exige una atmósfera inerte estricta. A menudo se dan la concentración y la relación con el material; la cantidad realmente insertada, raramente. | R7 |
| **Duración de la intercalación**<br/>`duration` | h | intercalate | La inserción de litio en MoS2 es lenta (a menudo de uno a varios días a temperatura ambiente o moderada); una intercalación incompleta deja multicapas, y una intercalación prolongada o en caliente puede descomponer el material en Li2S y metal. | R7 |
| **Atmósfera de la intercalación y la exfoliación (caja de guantes, Ar)**<br/>`atmosphere` |  | intercalate | Los reactivos organolíticos y los compuestos intercalados reaccionan violentamente con el agua y el oxígeno; la atmósfera inerte es una condición tanto de seguridad como de reproducibilidad. Las láminas de MXenos o de fósforo negro también se oxidan al aire y en agua aireada. | R7 |
| **Electrolito de la exfoliación electroquímica: naturaleza y concentración**<br/>`electrolyte_composition` | mol/L | exfoliate | En la exfoliación anódica del grafito, los aniones del electrolito (sulfato de (NH4)2SO4, Na2SO4 o K2SO4 0,1 mol/L) se intercalan y después el desprendimiento de gas despega las capas; la naturaleza del anión fija el rendimiento, el tamaño y el grado de oxidación de las láminas. En la exfoliación catódica, cationes orgánicos o litio cumplen esa función. | R8 |
| **Tensión o corriente aplicada (y secuencia, p. ej., preimpregnación a baja tensión)**<br/>`potential_current` | V o mA | exfoliate | La tensión (a menudo +10 V en modo anódico, tras un paso a baja tensión para mojar el electrodo) fija la velocidad de intercalación y la oxidación de las láminas: demasiado alta, produce láminas oxidadas y defectuosas; la polaridad elige el mecanismo (aniones o cationes). La geometría (distancia entre electrodos, contraelectrodo de platino) completa la consigna. | R8 |
| **Sustrato de la exfoliación mecánica (p. ej., Si con 285 o 90 nm de SiO2) y cinta utilizada**<br/>`substrate` |  | exfoliate | En el clivaje con cinta adhesiva, el sustrato de depósito y el espesor del óxido fijan el contraste óptico que permite localizar las monocapas, y la adherencia al sustrato fija el tamaño de las láminas transferidas; el tipo de cinta deja más o menos residuos de adhesivo. Estas láminas, de muy alta calidad pero en cantidad muy pequeña, sirven para medir propiedades intrínsecas. | R6 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Volumen de líquido tratado**<br/>`volume` | mL | disperse | A igual potencia de sonda, la energía entregada por unidad de volumen disminuye cuando aumenta el volumen; en cizalla, el volumen interviene en la ley de escala de la producción (de unos cientos de mL a cientos de litros). Permite referir la potencia al volumen. | R5 |
| **Temperatura de la dispersión durante la sonicación (baño de refrigeración)**<br/>`temperature` | °C | sonicate | La sonicación calienta mucho la dispersión; la cavitación es menos eficaz en caliente y disolventes como el NMP se degradan, dejando residuos en las láminas. Debe indicarse un baño de hielo o una circulación de refrigeración. | R1 |
| **Temperatura de la intercalación**<br/>`temperature` | °C | intercalate | La temperatura acelera la inserción pero favorece la descomposición; debe darse con la duración para que el grado de intercalación sea reproducible. | R7 |
| **Recocido tras la exfoliación (restauración de fase, eliminación del disolvente o del tensioactivo)**<br/>`temperature` | °C | anneal | Las láminas de MoS2 exfoliadas con litio están mayoritariamente en la fase metálica 1T; un recocido suave restaura progresivamente la fase semiconductora 2H, y por encima de 300 °C reaparece la fotoluminiscencia de banda prohibida. El recocido elimina además el disolvente o tensioactivo adsorbido. La fase de las láminas medidas depende, por tanto, de este recocido. | R7 |
| **Lavado de las láminas (eliminación del litio, del tensioactivo o del electrolito)**<br/>`wash_solvent` |  | wash | Los residuos de litio, sales, tensioactivo o disolvente de alto punto de ebullición permanecen en las láminas y falsean las medidas eléctricas, catalíticas y biológicas; deben indicarse el número de ciclos de lavado o la diálisis. | R7, R8 |

## Resultados que registrar en el producto

- Rendimiento de exfoliación (masa de láminas dispersadas / masa de material de partida) y fracción de monocapas `yield` (% en masa)

<details>
<summary>Lo que aporta cada fuente (10)</summary>

- **R1**: Revisión de fondo sobre la exfoliación en fase líquida (sonicación, cizalla, intercalación, intercambio iónico) para grafeno, dicalcogenuros, nitruro de boro y óxidos. Referencia vista en listas de referencias (Science 340, 1226419); DOI no mostrado en las páginas consultadas.
- **R2**: Artículo fundacional: exfoliación del grafito en monocapas en disolventes con energía superficial próxima a la del grafeno (NMP), dispersiones del orden de 0,01 mg/mL, rendimiento de monocapas de aproximadamente un 1 % en masa.
- **R3**: Extiende la exfoliación en disolvente a MoS2, WS2, MoSe2, MoTe2, TaSe2, NbSe2, NiTe2, BN y Bi2Te3, depositables en películas o en composites.
- **R4**: Establece la centrifugación en cascada para clasificar las láminas por tamaño y espesor y enriquecer las dispersiones de WS2 hasta un 75 % de monocapas; métricas espectroscópicas de tamaño y espesor.
- **R5**: Muestra que la exfoliación con mezclador de alta cizalla comienza por encima de una velocidad de cizalla local de unos 10^4 s^-1 y establece las leyes de escala de producción hasta cientos de litros; aplicable a BN y MoS2.
- **R6**: Artículo fundacional sobre la obtención de películas de grafito de pocas capas por clivaje mecánico y su caracterización eléctrica (acceso gratuito previo registro en la editorial).
- **R7**: Muestra que la exfoliación por intercalación de litio hace aparecer una fase metálica metaestable y que un recocido suave restaura la fase semiconductora, con retorno de la fotoluminiscencia por encima de 300 °C.
- **R8**: Exfoliación electroquímica rápida del grafito en disoluciones acuosas de sales inorgánicas ((NH4)2SO4, Na2SO4, K2SO4); efecto del electrolito y de la tensión sobre el rendimiento y la calidad de las láminas.
- **R9**: Relaciona el espectro de extinción de una dispersión de MoS2 con la concentración, el tamaño lateral y el espesor medios de las láminas: permite verificar el efecto de la clasificación por centrifugación.
- **R10**: Revisión de los aditivos (tensioactivos, biomoléculas) que ayudan a la exfoliación y la estabilización coloidal de materiales 2D en medio acuoso, y de sus efectos en las aplicaciones.

</details>
