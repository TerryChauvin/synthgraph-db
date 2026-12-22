<!-- langues --><p align="center"><a href="../../../en/grids/methods/self_assembly.md">English</a> · <a href="../../../../grilles/methodes/self_assembly.md">Français</a> · <b>Español</b></p>

# Autoensamblaje (inducido por evaporación, coloidal, capa por capa)

`self_assembly` · [Volver a las plantillas de método](README.md)

> Moléculas o partículas se organizan solas en una estructura ordenada, por ejemplo cuando se evapora el disolvente.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 7 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Brinker C. J., Lu Y., Sellinger A., Fan H., Evaporation-induced self-assembly: nanostructures made easy, Advanced Materials 11 (1999) 579–585. | artículo fundacional | [DOI](https://doi.org/10.1002/(SICI)1521-4095(199905)11:7<579::AID-ADMA579>3.0.CO;2-R) | todavía no |
| R2 | Grosso D., Cagnol F., Soler-Illia G. J. de A. A., Crepaldi E. L., Amenitsch H., Brunet-Bruneau A., Bourgeois A., Sanchez C., Fundamentals of mesostructuring through evaporation-induced self-assembly, Advanced Functional Materials 14 (2004) 309–322. | revisión | [DOI](https://doi.org/10.1002/adfm.200305036) | todavía no |
| R3 | Jiang P., Bertone J. F., Hwang K. S., Colvin V. L., Single-crystal colloidal multilayers of controlled thickness, Chemistry of Materials 11 (1999) 2132–2140. | artículo fundacional | [DOI](https://doi.org/10.1021/cm990080+) | todavía no |
| R4 | Decher G., Fuzzy nanoassemblies: toward layered polymeric multicomposites, Science 277 (1997) 1232–1237. | artículo fundacional | [DOI](https://doi.org/10.1126/science.277.5330.1232) | todavía no |
| R5 | Kimura T., Evaporation-induced self-assembly process controlled for obtaining highly ordered mesoporous materials with demanded morphologies, Chemical Record 16 (2016) 445–457. | revisión | [DOI](https://doi.org/10.1002/tcr.201500262) | todavía no |

## Explicación

Unos bloques constituyentes (anfífilos y oligómeros inorgánicos, partículas coloidales, polielectrolitos) se organizan en estructuras ordenadas mediante interacciones no covalentes, bajo una fuerza motriz impuesta: evaporación del disolvente, adsorción alterna, sedimentación. En el autoensamblaje inducido por evaporación (EISA), una disolución inicialmente diluida (por debajo de la concentración micelar crítica) se concentra al secarse y forma una mesofase tensioactivo-óxido que la condensación inorgánica fija. En el ensamblaje coloidal (ópalos, cristales coloidales), esferas monodispersas se apilan por depósito convectivo o vertical; en el ensamblaje capa por capa, especies de cargas opuestas se adsorben alternadamente. Los productos son sobre todo películas, monolitos y polvos mesoestructurados o cristales fotónicos, a temperatura ambiente o moderada.

**Qué abarca la plantilla.** Incluido: EISA (películas por inmersión o centrifugación, polvos y monolitos secados en placa de Petri, aerosoles), cristales coloidales y ópalos, ensamblaje capa por capa, ensamblaje de micelas o de nanopartículas por evaporación. Excluido o a combinar: las sílices mesoporosas precipitadas en disolución diluida corresponden a templating (combinar templating cuando la plantilla se retira tras el EISA); la química del precursor corresponde a sol_gel; los ajustes propios del depósito (velocidad de rotación del spin coating) corresponden a solution_film_deposition; solo se recoge aquí la velocidad de retirada, determinante para el EISA por inmersión. El vocabulario actual también clasifica en self_assembly «la cristalización de MOF/COF a temperatura ambiente»: esta plantilla no está concebida para ella, y se propone vincularla a room_temperature_solution (punto por decidir).

**Etapas habituales**: `dissolve`, después `mix`, después `age`, después `dip_coat`, después `spin_coat`, después `evaporate`, después `dry`, después `calcine`, después `solvent_extraction`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Bloques de ensamblaje: plantilla anfífila y precursor inorgánico, o naturaleza de los coloides, o polielectrolitos**<br/>`precursor_identity` |  | dissolve | El tamaño y la geometría de los bloques fijan la periodicidad de la estructura: la longitud del tensioactivo o del copolímero para una mesofase, el diámetro de las esferas para un ópalo, la naturaleza y la masa molar de los polielectrolitos para una multicapa. En el EISA, la reactividad del precursor debe mantenerse baja durante la evaporación para que la organización preceda a la condensación. Los artículos nombran los bloques pero suelen omitir la masa molar de los polímeros o la procedencia de los coloides. | R1, R2, R4 |
| **Concentración inicial (plantilla por debajo de la CMC en EISA; fracción volumétrica de los coloides)**<br/>`molar_concentration` | mol/L | mix | En el EISA, la disolución de partida debe estar por debajo de la concentración micelar crítica para que el autoensamblaje se produzca durante la evaporación, de forma progresiva y homogénea en el espesor; la concentración inicial fija además el espesor de la película. En el depósito vertical de coloides, Jiang et al. muestran que el número de capas es proporcional a la fracción volumétrica e inversamente proporcional al diámetro de las esferas. Hacen falta concentraciones, no solo masas sin volumen. | R1, R3 |
| **Relación molar plantilla / precursor inorgánico**<br/>`molar_ratio_template_precursor` | mol/mol | mix | Como en disolución, esta relación determina la fracción volumétrica orgánica y, por tanto, la mesofase obtenida al secar (hexagonal 2D, cúbica, laminar); Grosso et al. trazan sus diagramas de texturas para las películas de sílice y de óxidos de transición. Una pequeña variación puede hacer pasar de una fase a otra o a una película desordenada. | R2, R1 |
| **Relación agua / precursor y acidez del sol (prehidrólisis)**<br/>`molar_ratio_h2o_precursor` | mol/mol | age | Para el EISA, el sol se prehidroliza en medio ácido (pH ≈ 2 para la sílice) a fin de producir pequeños oligómeros poco condensados, todavía capaces de organizarse alrededor de las micelas; un sol demasiado condensado o demasiado básico se fija antes de organizarse y da una película desordenada. El agua y el ácido aportados, y su relación con el precursor, son por tanto parámetros maestros, a menudo indicados como volúmenes de disoluciones sin concentración. | R1, R2 |
| **Disolvente volátil (etanol, THF…) y su proporción**<br/>`solvent` |  | mix | La volatilidad del disolvente determina la velocidad a la que la disolución recorre el diagrama de fases; un disolvente demasiado volátil fija el sistema antes de que se organice, uno poco volátil deja la película fluida demasiado tiempo y sensible a la humedad. La proporción agua/alcohol cambia además la composición que queda cuando el alcohol se ha ido. | R1, R2 |
| **Humedad relativa durante el depósito y el envejecimiento de la película**<br/>`humidity` | % | dip_coat | Grosso et al. muestran que la humedad ambiente regula la cantidad de agua retenida por la película tras la salida del alcohol, y por tanto la movilidad del sistema híbrido: con humedad alta la película sigue siendo modulable («estado estacionario ajustable») y la mesofase puede ordenarse o cambiar; con humedad baja se fija desordenada. Es el parámetro que más a menudo se omite y el que más a menudo causa fracasos de reproducción. | R2, R5 |
| **Temperatura de depósito o de evaporación**<br/>`temperature` | °C | evaporate | La temperatura regula a la vez la velocidad de evaporación y la de condensación inorgánica, cuya relación determina si la organización tiene tiempo de producirse. Para los polvos y monolitos secados en placa de Petri suele ser ambiente sin precisar; para los copolímeros EO-PO, influye además en su solubilidad. | R2, R5 |
| **Velocidad de retirada del sustrato (inmersión) o de desplazamiento del menisco**<br/>`deposition_rate` | mm/s | dip_coat | En la inmersión, el espesor de la película crece con la velocidad de retirada (régimen de Landau-Levich) y, a velocidades bajas, el régimen capilar invierte la tendencia; la velocidad fija además el tiempo de paso por la zona de secado y, por tanto, el orden. Para los ópalos por depósito vertical, la velocidad del menisco (evaporación o retirada) gobierna el número de capas y la calidad cristalina. | R1, R3 |
| **Sustrato y su preparación (naturaleza, limpieza, hidrofilia)**<br/>`substrate` |  | dip_coat | La mojabilidad del sustrato condiciona la extensión uniforme de la disolución y la orientación de los mesoporos en la interfaz; un vidrio limpiado con piraña o plasma y un vidrio simplemente enjuagado no dan la misma cobertura. En el ensamblaje capa por capa, la carga superficial inicial determina la adsorción de la primera capa. | R3, R4, R2 |
| **Coloides: diámetro medio y dispersión de tamaños (desviación estándar relativa)**<br/>`particle_size_dispersity` | % | mix | Un cristal coloidal solo aparece con esferas muy monodispersas (dispersión de unos pocos por ciento); más allá, el ensamblaje se vuelve vítreo. El diámetro determina la posición de la banda prohibida fotónica y el espesor obtenido por capa. Los artículos suelen dar el diámetro nominal del proveedor sin la dispersión medida. | R3 |
| **Número de capas o de ciclos de depósito**<br/>`repetitions` |  | dip_coat | En el capa por capa, el espesor y la composición crecen con el número de bicapas, de forma lineal o exponencial según las parejas; en las películas EISA depositadas en varias pasadas, cada capa debe consolidarse antes de la siguiente. El número suele indicarse; el tiempo de adsorción y el enjuague entre capas, menos. | R4 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Preenvejecimiento del sol antes del depósito o del colado (duración y temperatura)**<br/>`duration` | h | age | El estado de condensación de los oligómeros en el momento del depósito depende del tiempo transcurrido desde la mezcla; un mismo sol usado al cabo de 1 h o de 3 días no da el mismo orden ni el mismo espesor. Kimura subraya la diferencia entre un EISA «simple» y un EISA controlado en el que cada etapa está dominada. | R5, R2 |
| **pH y fuerza iónica de las disoluciones (ensamblaje electrostático, capa por capa)**<br/>`ph` |  | mix | En el ensamblaje capa por capa, el pH determina el grado de ionización de los polielectrolitos débiles y la fuerza iónica apantalla las cargas: el espesor por bicapa varía mucho con la concentración de sal. Para los coloides, el pH y la sal regulan la estabilidad de la suspensión durante el ensamblaje. Decher describe estas palancas. | R4, R3 |
| **Tiempo de adsorción por capa y enjuague intermedio**<br/>`duration` | min | dip_coat | Un tiempo de adsorción demasiado corto da capas incompletas; un enjuague insuficiente deja polielectrolitos no unidos que forman complejos en disolución en la etapa siguiente. Decher emplea unos minutos por capa con enjuagues; estas duraciones se omiten a menudo. | R4 |
| **Geometría de evaporación (recipiente, superficie, espesor de líquido, tapa)**<br/>`reactor_type` |  | evaporate | En los polvos y monolitos EISA, la superficie libre y el espesor de líquido en la placa de Petri fijan el tiempo de evaporación y el gradiente de concentración en el espesor; una tapa o un recinto lo cambian todo. En los ópalos, el recipiente y la inclinación del sustrato influyen en el flujo convectivo. | R5, R3 |
| **Consolidación tras el depósito (temperatura, duración, humedad)**<br/>`temperature` | °C | age | Un tratamiento suave tras el depósito (por ejemplo, 24 h a humedad controlada y después 60–130 °C) condensa la red inorgánica y fija la mesofase antes de retirar la plantilla; sin él, la calcinación hunde una estructura todavía blanda. Grosso et al. detallan este envejecimiento posterior al depósito. | R2, R5 |
| **Eliminación de la plantilla (calcinación, extracción, UV-ozono) y sus condiciones**<br/>`template_removal_method` |  | calcine | En las películas, la eliminación por calcinación provoca una contracción sobre todo perpendicular al sustrato, que deforma la celda y puede cerrar los poros; la extracción o el UV-ozono limitan esta contracción. Las condiciones detalladas corresponden a la plantilla templating, que se aplica cuando se retira la plantilla estructural. | R1, R2 |
| **Espesor de la película o número de capas de coloides obtenido (medido)**<br/>`thickness` | nm | dry | El espesor, medido por elipsometría o perfilometría, es el control más sencillo que un lector puede repetir para comprobar que ha reproducido la concentración y la velocidad de retirada; en las películas EISA, el orden depende además del espesor. | R3, R2 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Artículo fundacional del EISA: disolución diluida por debajo de la CMC, concentración progresiva por evaporación, sol ácido poco condensado, películas por inmersión, partículas por aerosol. DOI tomado de la bibliografía de un artículo en acceso abierto (PMC13387280).
- **R2**: Artículo de referencia sobre los parámetros del EISA: composición inicial, humedad relativa, condiciones de depósito y envejecimiento, diagramas de texturas; sirve de base para la plantilla.
- **R3**: Depósito convectivo vertical de cristales coloidales: control del espesor mediante la fracción volumétrica y el diámetro de las esferas, exigencia de monodispersidad.
- **R4**: Artículo fundacional del ensamblaje capa por capa por adsorción alterna de polianiones y policationes, extendido a coloides y proteínas.
- **R5**: Revisión que distingue el EISA simple del EISA controlado y detalla las etapas físicas y químicas que hay que dominar para películas, monolitos y polvos.

</details>
