<!-- langues --><p align="center"><a href="../../../en/grids/methods/polymerization.md">English</a> · <a href="../../../../grilles/methodes/polymerization.md">Français</a> · <b>Español</b></p>

# Polimerización en disolución (oxidativa in situ, radicalaria, por condensación)

`polymerization` · [Volver a las plantillas de método](README.md)

> Unos monómeros en disolución reaccionan para formar un polímero (polianilina, polipirrol, redes orgánicas).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 10 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | J. Stejskal, R. G. Gilbert, Polyaniline. Preparation of a conducting polymer (IUPAC Technical Report), Pure and Applied Chemistry 74(5), 857–867, 2002. | recomendación | [DOI](https://doi.org/10.1351/pac200274050857) | todavía no |
| R2 | I. Sapurina, J. Stejskal, The mechanism of the oxidative polymerization of aniline and the formation of supramolecular polyaniline structures, Polymer International 57, 1295–1325, 2008. | revisión | [DOI](https://doi.org/10.1002/pi.2476) | todavía no |
| R3 | G. Odian, Principles of Polymerization, 4e édition, John Wiley & Sons, Hoboken (NJ), 2004. | libro de referencia | [DOI](https://doi.org/10.1002/047147875X) | todavía no |
| R4 | J. Stejskal, M. Trchová, Conducting polypyrrole nanotubes: a review, Chemical Papers, 2018. | revisión | [DOI](https://doi.org/10.1007/s11696-018-0394-x) | todavía no |

## Explicación

Formación de un polímero o de una red orgánica a partir de monómeros en disolución o en dispersión, a presión ambiente: polimerización oxidativa de los polímeros conductores (anilina, pirrol, EDOT) mediante un oxidante (persulfato de amonio, FeCl3) en medio ácido, polimerización radicalaria iniciada (acrilamida, acrilatos, estireno) o polimerización por condensación. En los polímeros conductores, la acidez, la relación oxidante/monómero y la temperatura determinan la estructura de la cadena, el dopado y la conductividad; la polimerización in situ en presencia de un soporte (óxido, carbono, óxido de grafeno) da composites en los que el polímero recubre el soporte. Intervalo habitual: de 0 a 80 °C.

**Qué abarca la plantilla.** Incluido: polimerización oxidativa química en disolución o in situ sobre un soporte (polianilina, polipirrol, PEDOT), polimerización radicalaria en disolución o en emulsión de redes e hidrogeles, policondensación en disolución. Excluido: electropolimerización sobre electrodo (electrochemical_synthesis), polímeros de coordinación y MOF (redes metal-ligando, clasificadas como solvothermal, room_temperature_solution o self_assembly según el calentamiento; pendiente de que decida el usuario), redes orgánicas covalentes cristalinas en autoclave (solvothermal), carbonización de un polímero (pyrolysis_carbonization), conformado de un polímero ya obtenido (solution_film_deposition, electrospinning), injerto de cadenas sobre una superficie (post_synthetic_modification).

**Etapas habituales**: `dissolve`, después `disperse`, después `degas`, después `add`, después `polymerize`, después `stir`, después `filter`, después `wash`, después `dry`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Monómero (naturaleza, forma: base o sal, por ejemplo anilina o clorhidrato de anilina)**<br/>`monomer` |  | dissolve | La naturaleza del monómero determina el polímero, pero su forma también cuenta: el protocolo de referencia de la IUPAC parte del clorhidrato de anilina, no de la anilina, lo que fija la acidez inicial. Los sustituyentes (anilina metilada, pirrol sustituido) cambian el potencial de oxidación y la conductividad. El monómero se indica siempre; su forma, no siempre. | R1, R3 |
| **Concentración del monómero**<br/>`molar_concentration` | mol/L | dissolve | La concentración del monómero determina la velocidad de polimerización, la masa molar y la morfología: en la polimerización oxidativa, una disolución diluida favorece nanofibras o nanotubos, y una concentrada, agregados globulares; el protocolo IUPAC utiliza 0,2 mol/L de clorhidrato de anilina. En la polimerización radicalaria, gobierna también la exotermia. | R1, R2, R3 |
| **Disolvente o medio (agua, disolución ácida, mezcla, emulsión)**<br/>`solvent` |  | dissolve | El medio determina la solubilidad del monómero y del polímero (precipitación del polímero durante el crecimiento), la velocidad de transferencia de cadena en la polimerización radicalaria y, para los polímeros conductores, la acidez. Un sistema bifásico (interfacial) o una emulsión dan morfologías distintas de las de una disolución homogénea. | R3, R2 |
| **Ácido dopante o medio ácido (HCl, H2SO4, ácido canforsulfónico; concentración)**<br/>`dopant_acid` | mol/L | dissolve | Para la polianilina, la acidez del medio decide el mecanismo: en medio fuertemente ácido se forma la polianilina conductora con acoplamiento en para; en medio poco ácido o neutro, oligómeros ramificados y no conductores; el ácido aporta además el contraión dopante que determina la conductividad y la procesabilidad. El informe de la IUPAC estudió el efecto de una acidez mayor sobre la conductividad. | R1, R2 |
| **Oxidante o iniciador (persulfato de amonio, FeCl3, AIBN, persulfato de potasio) y su forma**<br/>`initiator_or_oxidant` |  | add | El oxidante determina el potencial del medio y, por tanto, el grado de oxidación del polímero: el persulfato de amonio es la referencia para la polianilina y el FeCl3 para el polipirrol, con conductividades y morfologías distintas; en la polimerización radicalaria, el iniciador y su temperatura de descomposición determinan la velocidad de iniciación. Los subproductos (sulfato, Fe²⁺) permanecen en el producto si se lava mal. | R1, R3, R4 |
| **Relación molar oxidante (o iniciador) / monómero**<br/>`molar_ratio_oxidant_monomer` | mol/mol | add | La estequiometría de la oxidación requiere aproximadamente 1,25 de persulfato por anilina (relación del protocolo IUPAC) y aproximadamente 2,3 de FeCl3 por pirrol; un defecto deja monómero y oligómeros, un exceso sobreoxida el polímero (pernigranilina) y hace caer la conductividad. En la polimerización radicalaria, la relación iniciador/monómero determina la masa molar. Puede calcularse si se indican ambas cantidades. | R1, R2, R4 |
| **Polimerización in situ: soporte (naturaleza) y relación en masa soporte / monómero**<br/>`mass_ratio_support_monomer` | g/g | disperse | En un composite preparado por polimerización in situ, la relación soporte/monómero determina el contenido de polímero, el espesor del recubrimiento y la fracción de polímero libre formada fuera del soporte; la superficie del soporte actúa como sitio de nucleación del polímero. No aplicable a un polímero solo. | R2, R4 |
| **Temperatura de polimerización**<br/>`temperature` | °C | polymerize | Una polimerización oxidativa a 0–5 °C da cadenas más largas, menos defectos y a menudo una conductividad mayor que a temperatura ambiente; el informe de la IUPAC estudió este efecto. La reacción es exotérmica: la temperatura del medio sube si no se regula. En la polimerización radicalaria, la temperatura determina la descomposición del iniciador. | R1, R3 |
| **Duración de la polimerización**<br/>`duration` | h | polymerize | La polimerización oxidativa de la anilina es casi completa en una o unas pocas horas a temperatura ambiente, más lenta a 0 °C; los protocolos a menudo la dejan toda la noche, lo que puede sobreoxidar o degradar el polímero en contacto con un exceso de oxidante. La duración suele indicarse. | R1, R2 |
| **Lavados (ácido diluido, agua, acetona, etanol; número)**<br/>`wash_solvent` |  | wash | El lavado con ácido diluido elimina el oxidante y sus subproductos manteniendo dopada la polianilina; un lavado solo con agua o con una base la desdopa parcialmente y hace caer la conductividad; la acetona o el etanol eliminan los oligómeros. La elección del disolvente cambia, pues, el producto, y no solo su pureza. | R1, R2 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Purificación y conservación del monómero (destilación, almacenamiento en frío y al abrigo de la luz)**<br/>`monomer_purification` |  | dissolve | La anilina y el pirrol se oxidan al aire y a la luz formando oligómeros coloreados que actúan como gérmenes y modifican la cinética y la morfología; los inhibidores añadidos a los monómeros vinílicos retrasan la iniciación radicalaria. A menudo se menciona una destilación reciente o un paso por columna; a veces se omite. | R2, R3 |
| **Dispersión del soporte antes de la polimerización (duración, ultrasonidos)**<br/>`duration` | min | disperse | Un soporte mal disperso (agregados de nanotubos o de láminas) solo queda recubierto en la superficie de los agregados; la duración y el modo de dispersión (ultrasonidos, agitación) condicionan la homogeneidad del composite. A menudo se indica sin la potencia de sonicación. | R2 |
| **Plantilla blanda o aditivo (tensioactivo, colorante como el naranja de metilo, polímero estabilizante)**<br/>`growth_modifier` |  | dissolve | Un tensioactivo, un polímero estabilizante o un colorante organizan el crecimiento: el naranja de metilo guía la formación de nanotubos de polipirrol de alta conductividad, los estabilizantes dan dispersiones coloidales. Esencial cuando está presente, con su concentración. | R4, R2 |
| **Agente de reticulación (naturaleza, proporción)**<br/>`crosslinker` | mol % | add | Para una red o un hidrogel radicalarios, la proporción de reticulante (por ejemplo, N,N'-metilenbisacrilamida) determina la densidad de reticulación, el hinchamiento y las propiedades mecánicas. No aplicable a los polímeros conductores lineales; esencial para las redes. | R3 |
| **Orden de adición (oxidante en el monómero, o a la inversa) y preadsorción del monómero sobre el soporte**<br/>`addition_order` |  | add | En la polimerización in situ, dejar que el monómero se adsorba sobre el soporte antes de añadir el oxidante favorece el recubrimiento frente a la formación de partículas libres; añadir el monómero al oxidante cambia el potencial inicial y la nucleación. A menudo implícito. | R2 |
| **Modo de adición del oxidante (de una vez, gota a gota, caudal)**<br/>`addition_mode` |  | add | Una adición de una sola vez produce una nucleación homogénea simultánea; una adición gota a gota, un crecimiento prolongado sobre los primeros gérmenes, con morfologías (fibras, gránulos) y masas molares distintas. El modo suele indicarse sin caudal. | R2 |
| **Agitación (agitado o estático)**<br/>`stirring_speed` | rpm | polymerize | Una polimerización estática y una polimerización con agitación no dan la misma morfología: la agitación favorece agregados granulares; su ausencia, nanoestructuras unidimensionales y películas en las paredes. Hay que saber al menos si el medio estaba agitado. | R2 |
| **Atmósfera (aire, N2, Ar; desgasificación del medio)**<br/>`atmosphere` |  | degas | El oxígeno inhibe la polimerización radicalaria (captura de radicales): la desgasificación es entonces esencial; en la polimerización oxidativa, el aire tiene poco efecto pero puede contribuir a la sobreoxidación. A menudo se omite cuando el autor trabaja al aire. | R3 |
| **Desdopado o redopado (amoniaco, otro ácido; concentración, duración)**<br/>`post_doping_treatment` |  | wash | El tratamiento con amoniaco convierte la sal de emeraldina conductora en base de emeraldina aislante; un redopado con otro ácido cambia el contraión, la conductividad y la solubilidad. Cuando se realiza, es una etapa de la ruta con sus propias condiciones. | R1 |
| **Temperatura de secado (y modo: vacío, aire, liofilización)**<br/>`temperature` | °C | dry | Los polímeros conductores pierden parte de su dopante y de su conductividad cuando se secan en caliente, y la conductividad deriva después durante el almacenamiento, algo que el informe de la IUPAC siguió; un secado al vacío a temperatura moderada limita estos efectos. El modo y la temperatura deben registrarse juntos. | R1 |

## Resultados que registrar en el producto

- Rendimiento (masa de polímero por masa de monómero) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Informe técnico de la IUPAC: protocolo estándar (clorhidrato de anilina y persulfato de amonio en agua a temperatura ambiente, rendimiento superior al 90 %) reproducido por varios laboratorios; efectos de la temperatura, la acidez y el almacenamiento sobre la conductividad. Referencia de fondo para los polímeros conductores.
- **R2**: Revisión del mecanismo de polimerización oxidativa de la anilina según la acidez y de la formación de las morfologías (precipitados, coloides, películas, nanotubos); fuente para la acidez, la concentración, la agitación y la polimerización in situ.
- **R3**: Manual de referencia de la síntesis de polímeros (radicalaria, condensación, iniciación, inhibición por el oxígeno, reticulación); fuente para las rutas no conductoras. DOI tomado de los registros de biblioteca.
- **R4**: Revisión de la polimerización oxidativa del pirrol en nanotubos guiada por un colorante (naranja de metilo); fuente para el oxidante, las plantillas blandas y la morfología del polipirrol.

</details>
