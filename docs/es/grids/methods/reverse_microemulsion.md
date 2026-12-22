<!-- langues --><p align="center"><a href="../../../en/grids/methods/reverse_microemulsion.md">English</a> · <a href="../../../../grilles/methodes/reverse_microemulsion.md">Français</a> · <b>Español</b></p>

# Síntesis en microemulsión inversa (micelas inversas)

`reverse_microemulsion` · [Volver a las plantillas de método](README.md)

> La reacción tiene lugar en gotículas de agua nanométricas dispersas en un aceite.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 7 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Pileni M.-P., The role of soft colloidal templates in controlling the size and shape of inorganic nanocrystals, Nature Materials 2, 145–150, 2003. | revisión | [DOI](https://doi.org/10.1038/nmat817) | todavía no |
| R2 | Eastoe J., Hollamby M. J., Hudson L., Recent advances in nanoparticle synthesis with reversed micelles, Advances in Colloid and Interface Science 128–130, 5–15, 2006. | revisión | [DOI](https://doi.org/10.1016/j.cis.2006.11.009) | todavía no |
| R3 | Ganguli A. K., Ganguly A., Vaidya S., Microemulsion-based synthesis of nanocrystalline materials, Chemical Society Reviews 39, 474–485, 2010. | revisión | [DOI](https://doi.org/10.1039/b814613f) | todavía no |
| R4 | Malik M. A., Wani M. Y., Hashim M. A., Microemulsion method: A novel route to synthesize organic and inorganic nanomaterials, Arabian Journal of Chemistry, 2010 (en ligne). | revisión | [DOI](https://doi.org/10.1016/j.arabjc.2010.09.027) | todavía no |
| R5 | Arriagada F. J., Osseo-Asare K., Synthesis of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: Effects of the Water/Surfactant Molar Ratio and Ammonia Concentration, Journal of Colloid and Interface Science 211, 210–220, 1999. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1006/jcis.1998.5985) | todavía no |
| R6 | Osseo-Asare K., Arriagada F. J., Growth Kinetics of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: A Reverse Micellar Pseudophase Reaction Model, Journal of Colloid and Interface Science 218, 68–76, 1999. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1006/jcis.1999.6232) | todavía no |
| R7 | Lin C.-H., Chang J.-H., Yeh Y.-Q., Wu S.-H., Liu Y.-H., Mou C.-Y., Formation of hollow silica nanospheres by reverse microemulsion, Nanoscale 7, 9614–9626, 2015. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/c5nr01395j) | todavía no |
| R8 | Kembuan C., Saleh M., Rühle B., Resch-Genger U., Graf C., Coating of upconversion nanoparticles with silica nanoshells of 5–250 nm thickness, Beilstein Journal of Nanotechnology 10, 2410–2421, 2019. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3762/bjnano.10.231) | todavía no |
| R9 | Finnie K. S., Bartlett J. R., Barbé C. J. A., Kong L., Formation of silica nanoparticles in microemulsions, Langmuir 23, 3017–3024, 2007. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/la0624283) | todavía no |

## Explicación

Síntesis de nanopartículas en las gotas de agua nanométricas de una microemulsión agua en aceite, termodinámicamente estable, formada por una fase oleosa (ciclohexano, n-heptano, isooctano), un tensioactivo (AOT, CTAB, Triton X-100, Igepal CO-520) y a menudo un cotensioactivo (alcohol de cadena media). Los reactivos acuosos se aportan mediante dos microemulsiones mezcladas o por adición directa; los intercambios entre gotas por colisión hacen reaccionar los reactivos, y el tamaño de las gotas, fijado sobre todo por la relación molar agua/tensioactivo (w0 o R), controla en parte el tamaño de las partículas. El mismo medio sirve para depositar una corteza de sílice por hidrólisis de TEOS catalizada por amoniaco. Condiciones: de temperatura ambiente a 80 °C, presión atmosférica.

**Qué abarca la plantilla.** Incluido: microemulsiones agua en aceite y micelas inversas (también agua en CO2 supercrítico), precipitación, reducción o hidrólisis en las gotas, recubrimiento de núcleos con sílice o polímero en el mismo medio. Excluido: microemulsión directa aceite en agua y emulsiones cinéticamente estables (macroemulsiones, miniemulsiones de polimerización: polymerization), plantilla de tensioactivo en fase acuosa para sílices mesoporosas (templating), recubrimiento de Stöber en medio alcohólico homogéneo (sol_gel). Una calcinación posterior para eliminar el tensioactivo o cristalizar corresponde a thermal_treatment.

**Etapas habituales**: `dissolve`, después `mix`, después `disperse`, después `add`, después `stir`, después `react`, después `age`, después `centrifuge`, después `wash`, después `dry`, después `collect`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tensioactivo (naturaleza, masa molar o grado de etoxilación, proveedor)**<br/>`surfactant` |  | mix | La naturaleza del tensioactivo determina la rigidez de la película interfacial y, con ello, la velocidad de intercambio entre gotas que gobierna el crecimiento; es uno de los cinco parámetros dominantes del tamaño señalados en las revisiones (con el disolvente, las concentraciones, los aditivos iónicos y w0). En los etoxilados (Igepal, Triton), el grado de etoxilación y el proveedor cambian la región de existencia de la microemulsión. | R2, R3, R1 |
| **Cotensioactivo (n-hexanol, n-butanol, pentanol): naturaleza y relación con el tensioactivo**<br/>`cosurfactant`<br/>*solo si: microemulsión de cuatro componentes* | mol/mol | mix | Con los tensioactivos iónicos como el CTAB, el cotensioactivo es necesario para formar la microemulsión; flexibiliza la película, acelera el intercambio entre gotas y cambia el tamaño y la forma de las partículas. A veces se omite su cantidad, aunque desplaza los límites de fase. | R3, R4 |
| **Fase oleosa continua (ciclohexano, n-heptano, isooctano, decano)**<br/>`solvent` |  | mix | La longitud de cadena del aceite cambia su penetración en la película de tensioactivo y el tamaño de las gotas; en las esferas huecas de sílice, cambiar el alcano, su volumen molar o añadir un codisolvente basta para ajustar el tamaño. El disolvente suele indicarse. | R7, R2 |
| **Relación molar agua/tensioactivo w0 (o R), contando el agua de las disoluciones acuosas añadidas**<br/>`water_to_surfactant_ratio` | mol/mol | mix | w0 determina el radio de las gotas y el estado del agua (ligada o libre, transición hacia w0 ≈ 1 para el NP-5); el tamaño de las partículas depende de él, pero no siempre de forma monótona: para la sílice, disminuye con R a bajo contenido de amoniaco y pasa por un mínimo a alta concentración de amoniaco. Cada adición de disolución acuosa aumenta w0 y puede crear micelas vacías que nuclean partículas sin núcleo durante un recubrimiento. Muchos artículos dan volúmenes sin la relación. | R5, R1, R8 |
| **Concentración del tensioactivo en el aceite**<br/>`surfactant_concentration` | % en masa | mix | A w0 constante, determina el número de gotas, y por tanto el número de gérmenes y, en un recubrimiento, la relación micelas/núcleos que hay que mantener constante para evitar partículas sin núcleo. Existe una concentración mínima (alrededor del 1,1 % en masa para NP-5/ciclohexano) por debajo de la cual la fase acuosa no se solubiliza. | R5, R8 |
| **Concentración de los reactivos en la fase acuosa dispersa**<br/>`molar_concentration` | mol/L | dissolve | La concentración de sal en las gotas determina el número de iones por gota y, por tanto, según el mecanismo, el tamaño final; varios estudios muestran que el tamaño de las partículas de plata varía tanto con la concentración de los reactivos como con w0. Las sales añadidas cambian además la estabilidad de la microemulsión. | R4, R2 |
| **Agente precipitante, reductor o catalizador (NH3, NaOH, NaBH4, hidracina): naturaleza y concentración en la fase acuosa**<br/>`precipitant_concentration` | % en masa | add | Para la sílice, la concentración de amoniaco en la pseudofase acuosa reduce el dominio de existencia de la microemulsión y cambia la dependencia del tamaño con R; un agua amoniacal demasiado concentrada acelera la hidrólisis del TEOS y produce partículas de sílice sin núcleo. En medio ácido (pH 1) o básico (pH 11), la cinética y la porosidad de la sílice difieren por completo. | R5, R8, R9 |
| **Relaciones molares (agua/TEOS h, reactivos entre sí, precursor de corteza/núcleos)**<br/>`molar_ratio` |  | add | La relación agua/TEOS regula las velocidades relativas de hidrólisis y condensación, y por tanto el tamaño de las partículas y el espesor de una corteza; la cantidad de TEOS por núcleo determina el espesor buscado (de 5 a varias decenas de nanómetros mediante adiciones sucesivas). | R6, R8, R4 |
| **Modo de poner en contacto los reactivos (mezcla de dos microemulsiones, adición de una disolución acuosa o de un reactivo puro a una microemulsión, adiciones sucesivas)**<br/>`addition_mode` |  | add | Mezclar dos microemulsiones de igual w0 o añadir directamente un reactivo no da los mismos tamaños ni polidispersidades, porque difieren el reparto de los reactivos entre las gotas y el w0 efectivo. Para cortezas gruesas, las adiciones por etapas ajustando los volúmenes de tensioactivo y aceite mantienen la relación micelas/partículas. | R1, R8, R4 |
| **Temperatura de reacción**<br/>`temperature` | °C | react | El dominio de existencia de una microemulsión con tensioactivo no iónico depende mucho de la temperatura; unos pocos grados pueden hacerla pasar a una emulsión turbia o provocar una separación de fases. La temperatura cambia también la velocidad de intercambio entre gotas y la hidrólisis. A menudo se describe como «ambiente» sin ningún valor. | R3, R2 |
| **Duración de la reacción o del envejecimiento**<br/>`duration` | h | age | El crecimiento de la sílice en microemulsión es lento: en condiciones típicas, el tamaño final solo se alcanza al cabo de varios días, y la velocidad de crecimiento disminuye al aumentar R. Una duración de 24 h frente a 72 h da tamaños distintos. | R6, R5 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Orden de adición (núcleos, tensioactivo, agua amoniacal, TEOS; o microemulsión A en B)**<br/>`addition_order` |  | add | Para recubrir nanopartículas hidrófobas, el tensioactivo debe intercambiar primero los ligandos superficiales antes de añadir el agua amoniacal y el TEOS; invertir el orden deja núcleos sin recubrir o agregados. | R8 |
| **Recubrimiento: concentración y tamaño de los núcleos dispersos en el aceite**<br/>`core_particle_concentration` | g/L | disperse | La relación entre el número de núcleos y el de micelas decide si la sílice crece sobre los núcleos o nuclea en micelas vacías; para núcleos de 24 nm a 3 g/L con una relación en masa agua amoniacal/Igepal de 1:9,5, se forman menos del 1 % de partículas sin núcleo. | R8 |
| **Agitación durante la reacción**<br/>`stirring_speed` | rpm | stir | La agitación homogeneiza la microemulsión después de cada adición; una agitación demasiado fuerte puede incorporar aire o desestabilizar sistemas próximos a un límite de fase. Rara vez se cuantifica (2 etapas de 6 en las extracciones v2). | ninguna |
| **Rotura de la microemulsión para recuperar las partículas (acetona, etanol, metanol: naturaleza y volumen)**<br/>`destabilizing_agent` | mL | add | La adición de un disolvente polar rompe la microemulsión y precipita las partículas; condiciona la agregación de las partículas y la cantidad de tensioactivo arrastrada, que queda en la superficie si los lavados son insuficientes. | R8, R4 |
| **Separación (centrifugación: velocidad, duración)**<br/>`centrifuge_speed` | rpm | centrifuge | Las partículas de unas decenas de nanómetros requieren aceleraciones elevadas; una centrifugación insuficiente pierde la fracción fina y cambia la distribución de tamaños. | ninguna |
| **Lavados (disolventes, número de ciclos) para eliminar el tensioactivo y el aceite**<br/>`wash_solvent` |  | wash | El tensioactivo residual modifica la carga superficial, la dispersabilidad y la toxicidad, y al quemarse deja carbono si el producto se calcina; los lavados sucesivos con etanol y agua son el principal control. Los disolventes de lavado se citan en la mitad de las rutas v2, y el número de ciclos también. | R4 |
| **Secado (modo y temperatura) o conservación en suspensión**<br/>`drying_mode` |  | dry | Las nanopartículas de sílice o de óxido, una vez secas, se agregan irreversiblemente; muchos protocolos las conservan en suspensión en etanol o agua, lo que debe indicarse para interpretar las medidas de tamaño. | ninguna |

## Resultados que registrar en el producto

- Rendimiento y concentración de producto por volumen de microemulsión `yield` (%)

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **R1**: Revisión de referencia sobre las micelas inversas como nanorreactores: parámetros de control del tamaño (w0, adsorción de sales y moléculas, modo de preparación) y límites del control de la forma.
- **R2**: Revisión: el crecimiento depende de los intercambios entre micelas; cinco parámetros dominantes del tamaño (tipo de disolvente, tensioactivo y cotensioactivo, concentración de los reactivos, aditivos iónicos, w0). Cubre también las microemulsiones agua en CO2 supercrítico.
- **R3**: Revisión tutorial sobre la estructura y la dinámica de las microemulsiones y los factores (componentes, w0, temperatura) que controlan el tamaño y la forma; hace las veces de manual.
- **R4**: Revisión en acceso abierto: mecanismos de formación (nucleación, intercambio, crecimiento), papel de w0 y de la concentración de los reactivos (ejemplo de la plata), cotensioactivos, relación agua/TEOS para Pd/SiO2.
- **R5**: Sistema NP-5/ciclohexano/agua amoniacal: dominio de existencia reducido por el amoniaco, concentración mínima de tensioactivo (alrededor del 1,1 % en masa), transición agua ligada/libre hacia R ≈ 1, tamaño de la sílice (30–70 nm) dependiente de R y del amoniaco, con un mínimo a alta concentración.
- **R6**: Cinética de crecimiento: tamaño final alcanzado tras varios días ([TEOS] 0,024 M, h = 7,8), velocidad de crecimiento de primer orden decreciente con R; modelo de pseudofase.
- **R7**: Igepal CA-520: crecimiento en cuatro etapas seguido por SAXS in situ; el tamaño se ajusta mediante el alcano (longitud de cadena, volumen molar), el codisolvente y la relación de tensioactivos.
- **R8**: Recubrimiento en microemulsión inversa (Igepal CO-520, ciclohexano, agua amoniacal): relación agua amoniacal/tensioactivo, concentración de los núcleos (3 g/L) y adiciones por etapas para evitar partículas sin núcleo; un agua amoniacal demasiado concentrada acelera la hidrólisis del TEOS. Tablas de composición por etapa.
- **R9**: TMOS en microemulsión a pH 1,05 y 10,85: esferas microporosas de unos 5 nm (510 m2/g) en medio ácido frente a esferas densas de unos 11 nm en medio básico; efecto del pH de la fase acuosa sobre la hidrólisis y la porosidad.

</details>
