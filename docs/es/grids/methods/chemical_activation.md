<!-- langues --><p align="center"><a href="../../../en/grids/methods/chemical_activation.md">English</a> · <a href="../../../../grilles/methodes/chemical_activation.md">Français</a> · <b>Español</b></p>

# Activación química (KOH, NaOH, K2CO3, ZnCl2, H3PO4) y física (CO2, vapor) de los carbones

`chemical_activation` · [Volver a las plantillas de método](README.md)

> Un agente como KOH o ZnCl2 abre poros en un carbono durante el calentamiento.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 5 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Marsh H., Rodríguez-Reinoso F., Activated Carbon, Elsevier, 2006. | libro de referencia | [DOI](https://doi.org/10.1016/B978-0-08-044463-5.X5013-4) | todavía no |
| R2 | Wang J., Kaskel S., KOH activation of carbon-based materials for energy storage, Journal of Materials Chemistry 22 (2012) 23710–23725. | revisión | [DOI](https://doi.org/10.1039/c2jm34066f) | todavía no |
| R3 | Lillo-Ródenas M. A., Cazorla-Amorós D., Linares-Solano A., Understanding chemical reactions between carbons and NaOH and KOH: an insight into the chemical activation mechanism, Carbon 41 (2003) 267–275. | artículo fundacional | [DOI](https://doi.org/10.1016/S0008-6223(02)00279-8) | todavía no |
| R4 | Lillo-Ródenas M. A., Juan-Juan J., Cazorla-Amorós D., Linares-Solano A., About reactions occurring during chemical activation with hydroxides, Carbon 42 (2004) 1371–1375. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.carbon.2004.01.008) | todavía no |
| R5 | Molina-Sabio M., Rodríguez-Reinoso F., Role of chemical activation in the development of carbon porosity, Colloids and Surfaces A 241 (2004) 15–25. | revisión | sin enlace | todavía no |
| R6 | Prauchner M. J., Rodríguez-Reinoso F., Chemical versus physical activation of coconut shell: a comparative study, Microporous and Mesoporous Materials 152 (2012). | artículo sobre el efecto de un parámetro | sin enlace | todavía no |

## Explicación

Un precursor carbonoso (biomasa bruta, carbón ya carbonizado, polímero, nanotubos, grafeno) se mezcla o impregna con un agente activante y después se calienta bajo gas inerte: los hidróxidos y carbonatos alcalinos (KOH, NaOH, K2CO3, 600–900 °C) gasifican el carbono formando carbonatos y metal alcalino que se intercala, ZnCl2 y H3PO4 (400–600 °C) deshidratan la biomasa y fijan un esqueleto poroso. Tras el lavado se obtienen carbones activados de 1000 a más de 3000 m²/g, sobre todo microporosos. La activación física gasifica parcialmente un carbón con CO2 o vapor de agua (800–950 °C); se incluye aquí porque responde a la misma cuestión (crear porosidad mediante un consumo controlado del carbono).

**Lo que cubre la plantilla.** Incluido: activación en una etapa (precursor bruto + agente) o en dos etapas (carbonización y después activación), mezcla sólida o impregnación en disolución, activación física con CO2 o vapor, activación combinada. Excluido o que acumular: la carbonización previa corresponde a pyrolysis_carbonization (que se acumula); la activación de MOF en el sentido de «eliminar el disolvente de los poros» no es una activación química (paso `activate` de una ruta MOF); la oxidación superficial con HNO3 corresponde a post_synthetic_modification. Propuesta por resolver: el vocabulario no conoce `physical_activation`; se clasifica aquí en vez de crear un método aparte.

**Pasos habituales**: `pyrolyze`, luego `impregnate`, luego `mix`, luego `grind`, luego `dry`, luego `activate`, luego `cool`, luego `wash`, luego `etch`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursor carbonoso y su estado (bruto, carbón carbonizado a qué temperatura, nanocarbono)**<br/>`precursor_identity` |  | impregnate | Un mismo agente no produce la misma porosidad sobre una biomasa bruta, sobre un carbón ya carbonizado o sobre un carbono muy ordenado: Lillo-Ródenas et al. y los estudios sobre nanotubos muestran que la organización estructural del precursor regula su reactividad frente a KOH y NaOH. En una activación en dos etapas, la temperatura de carbonización previa es indispensable (es otra ruta del artículo, que hay que citar). | R3, R2, R4 |
| **Agente activante (KOH, NaOH, K2CO3, ZnCl2, H3PO4, CO2, vapor de agua) y su forma (sólido, disolución, gas)**<br/>`activating_agent` |  | impregnate | Los mecanismos difieren: KOH y NaOH gasifican el carbono e intercalan el metal alcalino (porosidad sobre todo microporosa, superficies de hasta ≈ 3000 m²/g); ZnCl2 y H3PO4 actúan por deshidratación y reticulación a menor temperatura y dan más mesoporos; el CO2 y el vapor gasifican lentamente. Molina-Sabio y Rodríguez-Reinoso comparan estos agentes sobre un mismo precursor. | R5, R1, R2 |
| **Relación de impregnación (masa de agente / masa de precursor)**<br/>`mass_ratio_agent_precursor` | g/g | impregnate | Es la palanca principal de la porosidad: con KOH, relaciones de 1 a 6 aumentan la superficie y el volumen microporoso, luego ensanchan los poros y hacen caer el rendimiento; con H3PO4 y ZnCl2, la relación regula la proporción de mesoporos. Lillo-Ródenas et al. sitúan esta relación a la cabeza de las variables. Debe darse sobre una base clara (agente anhidro, precursor seco o carbonizado). | R4, R5, R2 |
| **Modo de puesta en contacto (mezcla física de los sólidos, impregnación en disolución: concentración, duración, temperatura)**<br/>`mixing_method` |  | impregnate | Una mezcla física de lentejas de KOH y carbón, una impregnación en disolución seguida de evaporación o una impregnación de biomasa con H3PO4 durante horas a 85 °C no ponen el agente en el mismo contacto con el carbono; Lillo-Ródenas et al. identifican el modo de mezcla como una variable principal de la porosidad. La concentración y la duración de la impregnación se omiten a menudo. | R4, R5 |
| **Temperatura de activación**<br/>`temperature` | °C | activate | Con KOH, las reacciones que producen K2CO3 y después potasio metálico se encadenan entre ≈ 400 y 800 °C; por encima de 700 °C, el potasio se intercala y ensancha los poros. Cada agente tiene su ventana (H3PO4 hacia 400–500 °C, ZnCl2 500–700 °C, CO2 y vapor 800–950 °C). Unas decenas de grados cambian la distribución de poros y el rendimiento. | R3, R2, R1 |
| **Duración de la meseta de activación**<br/>`duration` | h | activate | La duración fija el avance de la gasificación: en la activación física, la porosidad sigue el grado de consumo del carbono (burn-off), que crece con el tiempo; con KOH, son habituales duraciones de 1 a 3 h y duraciones más largas ensanchan los poros. La auditoría v2 no vio ningún paso `activate` descrito, señal de que los extractores infrautilizan esta acción. | R1, R2 |
| **Atmósfera (N2, Ar; CO2 o vapor y su presión parcial para la activación física)**<br/>`atmosphere` |  | activate | En la activación química, el gas inerte evacua el H2, CO y H2O producidos y protege de la oxidación; en la activación física, la naturaleza y la presión parcial del oxidante (CO2 puro, vapor en N2) fijan la velocidad de gasificación. La atmósfera determina por tanto a la vez el mecanismo y la seguridad. | R1, R6 |
| **Navecilla o crisol (níquel, plata, acero inoxidable, alúmina, cuarzo) y tubo del horno**<br/>`crucible_material` |  | activate | KOH y NaOH fundidos atacan la alúmina, la sílice y el cuarzo: la navecilla se corroe, contamina el carbono con Al o Si y el tubo del horno se daña; se usa níquel, plata o acero. El potasio metálico formado reacciona violentamente con el agua y el aire al descargar: el material del crisol y las precauciones son datos de reproducibilidad y de seguridad, rara vez proporcionados. | R2 |
| **Activación física: grado de consumo del carbono (burn-off)**<br/>`burn_off` | % | activate | En la activación con CO2 o vapor, la porosidad es función del burn-off: a grados bajos, los microporos se abren; más allá del 50 % aproximadamente, se ensanchan y las paredes se consumen. Marsh y Rodríguez-Reinoso lo usan como variable de referencia; es el parámetro que hace comparables activaciones realizadas a temperaturas y duraciones distintas. | R1, R6 |
| **Lavado ácido tras la activación (HCl u otro: concentración, volumen, duración, temperatura)**<br/>`molar_concentration` | mol/L | etch | Los residuos (K2CO3, K2O, ZnO, polifosfatos) obstruyen los poros, añaden masa inerte y falsean la superficie específica; el lavado ácido (a menudo HCl 1–2 mol/L) los disuelve. Un lavado insuficiente deja varios puntos porcentuales de cenizas. Las condiciones de este lavado suelen resumirse como «washed with HCl and water». | R2, R1 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Secado de la mezcla impregnada antes de la activación**<br/>`temperature` | °C | dry | El agua residual hace que la mezcla KOH-carbono espume al inicio del calentamiento y proyecte la carga; un secado incompleto cambia además la reacción inicial. La temperatura y la duración del secado rara vez se indican. | R2 |
| **Velocidad de rampa hasta la activación**<br/>`heating_rate` | °C/min | activate | La rampa regula la fusión del agente (KOH funde hacia 360 °C) y su distribución antes de las reacciones de gasificación, así como la descomposición de la biomasa bruta en la activación en una etapa. A menudo se omite o se reduce a «5 °C/min» sin meseta intermedia. | R2, R4 |
| **Caudal de gas (inerte u oxidante)**<br/>`gas_flow` | mL/min | activate | En la activación física, el caudal de oxidante regula la velocidad de gasificación y la homogeneidad en el lecho; en la activación química, evacua los vapores de potasio y el hidrógeno. En la activación física, este caudal es en la práctica esencial. | R1, R6 |
| **Enfriamiento bajo gas inerte y descarga**<br/>`cooling` |  | cool | Los carbones activados con KOH contienen potasio metálico o intercalado y pueden ser pirofóricos; una descarga en caliente al aire quema parte del carbono y oxida la superficie. Enfriar bajo gas inerte y pasivar antes de abrir es una precaución que hay que describir. | R2 |
| **Criterio de fin de lavado (pH del filtrado, conductividad, ausencia de cloruro)**<br/>`ph` |  | wash | El lavado con agua hasta pH neutro retira el ácido y las sales; un criterio explícito hace reproducible el estado final, en particular para los usos electroquímicos sensibles a las impurezas. A menudo se indica de forma cualitativa. | R2 |

## Resultados que registrar en el producto

- Rendimiento de la activación (masa de carbón activado / masa de precursor o de carbón) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Obra de referencia: capítulos sobre la activación térmica o física (CO2, vapor, cinética de gasificación) y química, caracterización de la porosidad. DOI tomado de la bibliografía de un artículo (d-nb.info); designa un capítulo de la obra, por verificar.
- **R2**: Revisión de la activación con KOH: mecanismos, efectos de la relación, la temperatura y el precursor sobre la porosidad y la química de superficie, procedimientos de puesta en práctica.
- **R3**: Artículo de referencia sobre el mecanismo de la activación con hidróxidos (reacciones con el carbono, papel de la temperatura). DOI tomado de la bibliografía de artículos en acceso abierto.
- **R4**: Recuerda la influencia de la relación agente/carbón, del modo de mezcla y de la naturaleza del precursor sobre la porosidad de los carbones activados con hidróxidos.
- **R5**: Compara los agentes de activación química (ZnCl2, H3PO4, KOH) y el efecto de la relación de impregnación sobre la distribución de poros. Referencia tomada de la bibliografía de un artículo; DOI no anotado.
- **R6**: Compara en cáscara de coco la activación física con CO2 y la química con H3PO4 o ZnCl2: menores pérdidas de masa y mayor proporción de mesoporos en la activación química. Páginas y DOI no anotados.

</details>
