<!-- langues --><p align="center"><a href="../../../en/grids/methods/pyrolysis_carbonization.md">English</a> · <a href="../../../../grilles/methodes/pyrolysis_carbonization.md">Français</a> · <b>Español</b></p>

# Pirólisis y carbonización (biomasa, polímeros, MOF)

`pyrolysis_carbonization` · [Volver a las plantillas de método](README.md)

> Una materia orgánica (biomasa, polímero, MOF) se calienta sin oxígeno y se convierte en un carbono.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 9 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Antal M. J., Grønli M., The art, science, and technology of charcoal production, Industrial & Engineering Chemistry Research 42 (2003) 1619–1640. | revisión | [DOI](https://doi.org/10.1021/ie0207919) | todavía no |
| R2 | Weber K., Quicker P., Properties of biochar, Fuel (2018). | revisión | [DOI](https://doi.org/10.1016/j.fuel.2017.12.054) | todavía no |
| R3 | Franklin R. E., Crystallite growth in graphitizing and non-graphitizing carbons, Proceedings of the Royal Society A 209 (1951) 196–218. | artículo fundacional | [DOI](https://doi.org/10.1098/rspa.1951.0197) | todavía no |
| R4 | Nair R. R. et al., The influence of sample mass (scaling effect) on the synthesis and structure of non-graphitizing carbon (biochar) during the analytical pyrolysis of biomass, RSC Advances (2023). | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/D3RA01911J) | todavía no |

## Explicación

Un precursor orgánico (biomasa lignocelulósica, polímero, resina, azúcar, MOF o ZIF, líquido iónico) se calienta en atmósfera inerte o pobre en oxígeno, normalmente entre 400 y 1100 °C: pierde sus heteroátomos en forma de gases y alquitranes, y el residuo se aromatiza y después se organiza en carbono desordenado (no grafitizable en la mayoría de las biomasas y resinas, grafitizable en las breas). Con un MOF se obtiene un carbono dopado con N que contiene nanopartículas o átomos aislados de metal, o un carbono poroso tras la evaporación del zinc o un lavado ácido. El rendimiento en carbono, la superficie, la conductividad y la composición dependen del precursor y del programa térmico.

**Qué abarca la plantilla.** Incluido: carbonización lenta de biomasa (biocarbón), pirólisis de polímeros y resinas, carbonización de MOF y ZIF, carbonización de un precursor en una plantilla (a combinar con templating), dopado por copirólisis (urea, melamina). Excluido o a combinar: la carbonización hidrotermal corresponde a hydrothermal; la activación con KOH, ZnCl2, H3PO4, CO2 o vapor corresponde a chemical_activation (a menudo combinada); la descomposición de un precursor metálico en óxido al aire corresponde a thermal_treatment o thermal_decomposition; un recocido de grafitización por encima de 2000 °C se queda aquí (temperatura máxima). Los ajustes comunes del horno están en thermal_treatment.

**Etapas habituales**: `wash`, después `dry`, después `grind`, después `sieve`, después `impregnate`, después `pyrolyze`, después `cool`, después `etch`.

## Parámetros

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursor: especie y parte de la biomasa, polímero y masa molar, MOF (identidad, lote)**<br/>`precursor_identity` |  | pyrolyze | El contenido en lignina, celulosa y hemicelulosa de una biomasa determina el rendimiento en carbón vegetal y su estructura; Weber y Quicker muestran que las propiedades del biocarbón dependen ante todo de la materia prima y después de la temperatura. En un MOF, el metal y el ligando determinan el contenido en nitrógeno y el destino del metal (el Zn se evapora, el Co o el Fe quedan como partículas). Los artículos nombran la planta sin la parte utilizada, o el MOF sin remitir a su ruta de síntesis. | R2, R1 |
| **Temperatura máxima de carbonización**<br/>`temperature` | °C | pyrolyze | Es el parámetro de primer orden: al subir de 400 a 900 °C, el rendimiento disminuye; el contenido en carbono fijo, la aromaticidad y la conductividad aumentan; los grupos oxigenados y nitrogenados desaparecen progresivamente (N piridínico y grafítico según la temperatura). Franklin distingue carbonos grafitizables y no grafitizables según su evolución por encima de 1000 °C. En los ZIF de zinc, el metal se evapora por encima de unos 900 °C, lo que abre la porosidad. La temperatura debe ser la consigna en la meseta y, si es posible, la temperatura medida. | R2, R3, R1 |
| **Velocidad de calentamiento**<br/>`heating_rate` | °C/min | pyrolyze | Una rampa lenta da a los vapores tiempo de reaccionar con el sólido (reacciones secundarias) y aumenta el rendimiento en carbón; una rampa rápida favorece alquitranes y gases. Antal y Grønli la consideran una de las principales palancas de la producción de carbón vegetal. En los MOF, influye en el hundimiento o la conservación de la morfología. Faltaba en las cinco etapas `pyrolyze` de la auditoría v2. | R1, R2 |
| **Duración de la meseta a la temperatura máxima**<br/>`duration` | h | pyrolyze | A una temperatura dada, la carbonización continúa durante la meseta (salida de H y O, condensación aromática); las duraciones van de unos minutos a varias horas. En los MOF, la duración regula la cantidad de metal evaporada o agregada en partículas. | R2, R1 |
| **Atmósfera (N2, Ar, NH3, CO2, vacío, aire limitado) y pureza del gas**<br/>`atmosphere` |  | pyrolyze | El nitrógeno y el argón se consideran inertes, pero las trazas de oxígeno o de agua queman parcialmente el carbono a alta temperatura y abren una porosidad no deseada; el NH3 dopa con nitrógeno y ataca el carbono; el CO2 activa. La auditoría v2 encontró la atmósfera omitida en las cinco etapas `pyrolyze` descritas, aunque cambia la naturaleza del producto. | R1, R2 |
| **Postratamiento ácido (HCl, H2SO4, HF): ácido, concentración, duración, temperatura**<br/>`molar_concentration` | mol/L | etch | El lavado ácido elimina las cenizas de una biomasa o las nanopartículas metálicas no protegidas de un carbono procedente de un MOF; libera porosidad, cambia el contenido en metal (y por tanto los sitios activos) y oxida parcialmente la superficie. El HF es necesario para eliminar la sílice de las cenizas. El ácido, su concentración y la duración condicionan la composición final y suelen resumirse como «acid washed». | R2 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Composición del precursor (humedad, cenizas, análisis elemental o inmediato)**<br/>`precursor_composition` | % en masa | dry | Los minerales de la biomasa (K, Ca, Si) catalizan la pirólisis, modifican el rendimiento y permanecen en el carbono en forma de cenizas que falsean la superficie por unidad de masa; la humedad consume calor y cambia el rendimiento aparente. Tanto Antal y Grønli como Weber y Quicker consideran el contenido en cenizas un dato básico, rara vez facilitado en los artículos de materiales. | R1, R2 |
| **Pretratamiento mecánico: tamaño de partícula o malla de tamizado del precursor**<br/>`dimension` | µm | sieve | El tamaño de las partículas regula la transferencia de calor y el tiempo de residencia de los vapores en el grano: las partículas grandes favorecen las reacciones secundarias de los alquitranes y aumentan el rendimiento en carbón. La molienda y la malla se citan a menudo; la distribución real, rara vez. | R1 |
| **Caudal del gas de arrastre**<br/>`gas_flow` | mL/min | pyrolyze | El caudal determina el tiempo de residencia de los vapores en contacto con el sólido: un arrastre fuerte reduce las reacciones secundarias y el rendimiento en carbón; un caudal demasiado bajo deja entrar aire por retrodifusión. Antal y Grønli relacionan la presión y el tiempo de residencia de los vapores con el rendimiento. El caudal debe indicarse con el diámetro del tubo para ser transferible. | R1 |
| **Presión en el reactor (atmosférica, a presión, vacío)**<br/>`pressure` | kPa | pyrolyze | Una presión elevada retiene los vapores en el sólido y aumenta el rendimiento en carbón; el vacío los evacua y lo disminuye; Antal y Grønli describen este efecto para la producción de carbón vegetal. Implícitamente atmosférica en casi todos los artículos. | R1 |
| **Masa de precursor, recipiente (navecilla, crisol tapado) y altura del lecho**<br/>`mass` | g | pyrolyze | Nair et al. muestran, en pirólisis analítica de biomasa, que la masa de muestra cambia el mecanismo y la estructura del carbono obtenido (en especial la microporosidad) hasta una masa umbral a partir de la cual el efecto se debilita. Un crisol tapado crea una atmósfera autogenerada distinta de la de una navecilla barrida por gas. Parámetro a menudo omitido, importante para transferir una receta. | R4, R1 |
| **Reactor u horno (tubular con barrido, mufla con crisol tapado, horno rotatorio, termobalanza)**<br/>`reactor_type` |  | pyrolyze | Un horno de mufla sin barrido, un tubo con barrido y una termobalanza no imponen ni la misma transferencia de calor ni la misma evacuación de los vapores, de ahí rendimientos y estructuras diferentes para una misma consigna. El tipo de horno es el contexto necesario para interpretar la temperatura y el caudal. | R1, R4 |
| **Enfriamiento (bajo gas inerte hasta qué temperatura)**<br/>`cooling` |  | cool | Un carbono caliente expuesto al aire se oxida o se inflama; los carbonos que contienen metales reducidos pueden ser pirofóricos. Enfriar en inerte hasta temperatura ambiente preserva la química superficial medida después. Rara vez se precisa más allá de «naturally cooled». | R1 |
| **Agente dopante copirolizado (urea, melamina, tiourea, ácido bórico) y relación con el precursor**<br/>`dopant_ratio` | g/g | impregnate | La cantidad de agente nitrogenado o azufrado determina el contenido en heteroátomos y su forma (piridínica, pirrólica, grafítica) a una temperatura dada; modifica también el rendimiento y la porosidad. Deben indicarse la relación en masa y el modo de mezcla (molienda, impregnación). | R2 |
| **Lavado final hasta neutralidad (disolvente, criterio de fin)**<br/>`wash_solvent` |  | wash | Un ácido residual o sales atrapadas añaden masa inerte y especies electroquímicamente activas; el criterio (pH neutro del filtrado, ausencia de cloruro) garantiza un estado reproducible. A menudo se reduce a «washed with water until neutral». | R2 |

## Resultados que registrar en el producto

- Rendimiento en carbono (masa de carbón / masa de precursor seco) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Revisión de referencia sobre la carbonización de la biomasa: efecto de la temperatura, la velocidad de calentamiento, la presión, el tiempo de residencia de los vapores, los minerales y el tamaño de las partículas sobre el rendimiento y las propiedades del carbón; definición del rendimiento en carbono fijo.
- **R2**: Revisión de las propiedades de los biocarbones en función de la materia prima y las condiciones de pirólisis (temperatura, duración, procedimiento): composición, cenizas, estructura, porosidad. Volumen y páginas no registrados.
- **R3**: Artículo fundacional que distingue carbonos grafitizables y no grafitizables según su evolución estructural entre 1000 y 3000 °C; justifica la dependencia de la estructura respecto del precursor y de la temperatura.
- **R4**: Muestra que la masa de muestra pirolizada cambia el mecanismo de pirólisis, el calor de reacción y la estructura del carbono (microporosidad), con una masa umbral a partir de la cual el efecto se debilita. Lista completa de autores no registrada.

</details>
