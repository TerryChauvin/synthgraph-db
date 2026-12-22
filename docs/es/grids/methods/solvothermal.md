<!-- langues --><p align="center"><a href="../../../en/grids/methods/solvothermal.md">English</a> · <a href="../../../../grilles/methodes/solvothermal.md">Français</a> · <b>Español</b></p>

# Síntesis solvotermal

`solvothermal` · [Volver a las plantillas de método](README.md)

> El mismo principio que la hidrotermal, con un disolvente distinto del agua (alcohol, DMF) o una mezcla.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 14 esenciales, 9 recomendados |
| **Fuentes** | 10, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Byrappa K., Yoshimura M., Handbook of Hydrothermal Technology, 2.ª edición, William Andrew (Elsevier), 2013. | libro de referencia | [DOI](https://doi.org/10.1016/C2009-0-20354-0) | todavía no |
| R2 | Demazeau G., Solvothermal reactions: an original route for the synthesis of novel materials, Journal of Materials Science 43, 2104–2114, 2008. | revisión | [enlace](https://www.mdpi.com/2304-6740/9/6/40) | todavía no |
| R3 | Walton R. I., Subcritical solvothermal synthesis of condensed inorganic materials, Chemical Society Reviews 31, 230–238, 2002. | revisión | [DOI](https://doi.org/10.1039/b105762f) | todavía no |
| R4 | Modeshia D. R., Walton R. I., Solvothermal synthesis of perovskites and pyrochlores: crystallisation of functional oxides under mild conditions, Chemical Society Reviews 39, 4303–4325, 2010. | revisión | [DOI](https://doi.org/10.1039/b904702f) | todavía no |
| R5 | Stock N., Biswas S., Synthesis of Metal-Organic Frameworks (MOFs): Routes to Various MOF Topologies, Morphologies, and Composites, Chemical Reviews 112, 933–969, 2012. | revisión | [DOI](https://doi.org/10.1021/cr200304e) | todavía no |
| R6 | Annis J. W., Fisher J. M., Thompsett D., Walton R. I., Solvothermal Synthesis Routes to Substituted Cerium Dioxide Materials, Inorganics 9(6), 40, 2021. | revisión | [DOI](https://doi.org/10.3390/inorganics9060040) | todavía no |
| R7 | Muller D. A., Musser A. J., Milner P. J. et al., Kinetic Trapping of Photoluminescent Frameworks During High-Concentration Synthesis of Non-Emissive Metal-Organic Frameworks, Chemistry of Materials 35, 10086–10098, 2023 (lista completa de autores no recogida). | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.chemmater.3c02121) | todavía no |
| R8 | Łuczak J., Kroczewska M., Baluk M., Sowik J., Mazierski P., Zaleska-Medynska A., Morphology control through the synthesis of metal-organic frameworks, Advances in Colloid and Interface Science 314, 102864, 2023. | revisión | [DOI](https://doi.org/10.1016/j.cis.2023.102864) | todavía no |
| R9 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | todavía no |
| R10 | Trunschke A., Synthesis of Inorganic Materials by Solvothermal Methods, apuntes de curso Modern Methods in Heterogeneous Catalysis Research, Fritz-Haber-Institut, 2008. | revisión | [enlace](https://www.fhi.mpg.de/1073012/Annette_Trunschke_Solvothermal_synthesis_12_08.pdf) | todavía no |

## Explicación

Reacción o cristalización en un disolvente no acuoso o mixto (alcoholes, polioles, DMF, DEF, aminas, tolueno, mezclas agua-alcohol) en un recipiente cerrado calentado por encima del punto de ebullición del disolvente, bajo presión autógena. El disolvente no es inerte: su polaridad, su viscosidad y su poder coordinante, reductor (alcoholes, polioles) o básico (DMF, que se descompone en dimetilamina) participan en la reacción. Intervalo habitual: 80–250 °C, en autoclave con revestimiento de PTFE o en vial de vidrio sellado. Productos típicos: MOF y polímeros de coordinación, óxidos y calcogenuros nanométricos, perovskitas, nanopartículas metálicas.

**Qué cubre la plantilla.** Incluido: recipiente cerrado con disolvente mayoritariamente no acuoso o mezcla agua-disolvente orgánico (incluido el caso agua-etanol), calentado en estufa, bloque u horno; viales de vidrio sellados (síntesis de MOF a 80–120 °C) incluidos. Excluido: agua sola o con codisolvente minoritario (hydrothermal); calentamiento por microondas (microwave_assisted); reflujo o matraz abierto a presión atmosférica (solution_reflux, heat_up, hot_injection); líquido iónico o disolvente eutéctico como medio (deep_eutectic_solvent_synthesis, que cubre la síntesis ionotermal); reactor continuo (flow_synthesis). Cuando un artículo dice «solvotermal» para un matraz a reflujo, la ruta corresponde a solution_reflux.

**Etapas habituales**: `dissolve`, después `sonicate`, después `mix`, después `add`, después `stir`, después `transfer`, después `solvothermal_treatment`, después `cool`, después `centrifuge`, después `filter`, después `wash`, después `dry`, después `activate`, después `collect`.

## Parámetros

### Esenciales (14)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza exacta de los precursores (sal metálica y contraión, hidratación, ligando orgánico y su forma ácida o de sal)**<br/>`precursor_identity` |  | dissolve | En medio orgánico, el contraión y el agua de hidratación aportan la mayor parte del agua y de la acidez del sistema: un nitrato hexahidratado y un cloruro anhidro no dan la misma especiación, ni para un MOF ni para un óxido formado por solvólisis. En un MOF, la forma del ligando (ácido libre o sal de sodio) cambia la desprotonación necesaria. El estado de hidratación falta a menudo. | R5, R6 |
| **Disolvente (naturaleza y, en una mezcla, composición)**<br/>`solvent` |  | mix | El disolvente fija la solubilidad, la constante dieléctrica, la viscosidad y la presión autógena a una temperatura dada, y además reacciona: los alcoholes y polioles reducen los cationes nobles, el DMF se hidroliza en dimetilamina, que desprotona el ligando de los MOF, y las aminas coordinan las superficies. Cambiar de disolvente suele cambiar la fase o la morfología, como muestran las síntesis de óxidos de cerio sustituidos y los MOF. El disolvente suele indicarse, pero no siempre su calidad. | R2, R3, R7, R8 |
| **Relación de disolventes de una mezcla (por ejemplo agua/etanol, DMF/etanol/agua)**<br/>`volume_ratio` | v/v | mix | La proporción de agua en un alcohol o una amida regula la velocidad de hidrólisis y de condensación y, por tanto, la cristalinidad y el tamaño; en los óxidos complejos, un codisolvente modifica las facetas de los cristales. Los artículos escriben a veces «agua/etanol» sin proporción, lo que no permite reproducirlo. | R6, R4 |
| **Concentración de los precursores en el recipiente**<br/>`molar_concentration` | mol/L | mix | Los MOF se sintetizan clásicamente en condiciones diluidas (del orden de 0,01 M) para permanecer bajo control termodinámico; al concentrar aparecen fases cinéticas diferentes, en parte porque disminuye la cantidad de base procedente de la descomposición del DMF con respecto al ligando. En los óxidos, la concentración fija el número de núcleos y el tamaño. | R7, R5 |
| **Relaciones molares (metal/ligando, metal/metal, base o ácido añadido/metal)**<br/>`molar_ratio` |  | mix | La relación metal/ligando de un MOF o de un polímero de coordinación determina la topología obtenida y la presencia de fases parásitas; en un óxido mixto, a menudo se necesita un exceso de un catión. Esta relación es el dato más directamente reutilizable y debe indicarse explícitamente, no solo en masas. | R5, R4 |
| **Modulador o aditivo ácido-base (ácido monocarboxílico, HCl, amina, base): naturaleza y equivalentes**<br/>`modulator` | equiv. | add | Los moduladores compiten con el ligando y desplazan los equilibrios de desprotonación: fijan el número de núcleos y, por tanto, el tamaño y la forma de los cristales de MOF, así como la densidad de defectos. El tipo (ácido o básico) y la cantidad (a menudo de 10 a 100 equivalentes) cambian la morfología. Una cantidad expresada sin base de cálculo (por metal o por ligando) es inutilizable. | R8, R5 |
| **Agente de superficie o ligando estabilizante (PVP, oleilamina, ácido oleico, CTAB): naturaleza y cantidad**<br/>`capping_agent` |  | add | En las nanopartículas de óxidos o metales, el ligando adsorbido limita el crecimiento de ciertas caras e impide la agregación; su naturaleza y su relación con el metal fijan el tamaño y la forma, y permanece en la superficie del producto (lo que afecta a la catálisis o a la conducción). La masa molar de un polímero se omite a menudo. | R4, R8 |
| **Volumen interior del recipiente**<br/>`autoclave_volume` | mL | solvothermal_treatment | Imprescindible para calcular el grado de llenado y, por tanto, la presión; cambia además la masa térmica y el perfil real de calentamiento. Se indica en menos de la mitad de las etapas solvotermales de las extracciones v2. | R1 |
| **Grado de llenado del recipiente**<br/>`fill_fraction` | % | solvothermal_treatment | Los disolventes orgánicos tienen presiones de vapor más altas y puntos críticos más bajos que el agua (metanol y etanol en torno a 240 °C, frente a 374 °C para el agua): a 200–250 °C, un recipiente demasiado lleno de alcohol se acerca al dominio crítico y la presión aumenta rápidamente. El llenado condiciona, pues, la presión, el estado del fluido y la seguridad; ninguna etapa solvotermal de las extracciones v2 lo cita explícitamente. | R2, R10, R1 |
| **Temperatura del tratamiento (consigna y aparato de calentamiento)**<br/>`temperature` | °C | solvothermal_treatment | La temperatura actúa sobre la solubilidad y la cinética, pero también sobre la química del disolvente: descomposición del DMF en dimetilamina, poder reductor de los polioles, conversión de fases cinéticas en la fase estable (CORN-MOF-1 transformado en M2(dobdc) por calentamiento prolongado en DMF a 150 °C). En los óxidos complejos, las perovskitas cristalizan ya hacia 200 °C. Se necesitan la consigna y el aparato. | R7, R4, R3 |
| **Duración de la meseta**<br/>`duration` | h | solvothermal_treatment | La duración separa a menudo un producto cinético de un producto termodinámico: una fase atrapada cinéticamente se convierte en la fase estable tras varios días en DMF caliente. En las nanopartículas, controla la maduración y el tamaño. Debe indicarse si incluye la rampa. | R7, R3 |
| **Modo y velocidad de enfriamiento**<br/>`cooling` |  | cool | Un enfriamiento lento y programado sirve para hacer crecer monocristales de MOF; un enfriamiento rápido detiene el crecimiento de las nanopartículas y puede evitar la reprecipitación de especies solubles en caliente. Se cita en 2 etapas solvotermales de cada 7 en las extracciones v2. | R5, R1 |
| **Disolventes de lavado y de intercambio (DMF y después metanol, etanol, acetona)**<br/>`wash_solvent` |  | wash | En un MOF, el intercambio del disolvente de síntesis por un disolvente volátil antes de la activación condiciona la porosidad accesible: el DMF residual bloquea los poros o provoca el colapso durante el secado. En las nanopartículas, el disolvente de lavado elimina más o menos ligando de superficie. | R5 |
| **Activación o secado final: temperatura, duración, vacío o gas**<br/>`temperature` | °C | activate | En un sólido poroso, la activación (por ejemplo, 120–200 °C a vacío dinámico) libera los poros; demasiado caliente, colapsa la estructura o reduce los sitios metálicos. En un sólido denso, basta con la temperatura de secado. La superficie específica publicada solo es reproducible con estas condiciones. | R5 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Pureza, grado y proveedor de los reactivos y del disolvente (incluidos el contenido de agua y la fecha de apertura del DMF)**<br/>`reagent_purity` | % | dissolve | Los disolventes amídicos envejecidos ya contienen dimetilamina y ácido fórmico; los disolventes «secos» o de calidad técnica no aportan la misma agua. Estas impurezas actúan como base, modulador o reactivo de hidrólisis y explican diferencias entre lotes. El grado es lo mínimo que hay que exigir. | R7 |
| **Agua total del medio (agua añadida, agua de hidratación de las sales, agua del disolvente)**<br/>`water_content` | mol/mol | mix | En la solvólisis no acuosa, el agua es un reactivo: su cantidad y la temperatura a la que se añade cambian el tamaño, la forma y el ensamblaje de las partículas de óxido (estudio del agua en la vía poliol). Rara vez se cuantifica en síntesis solvotermal, aunque puede recalcularse a partir de la hidratación de las sales y de los volúmenes. | R9 |
| **Orden de adición y modo de disolución (sonicación, agitación, calentamiento suave) antes del sellado**<br/>`addition_order` |  | mix | Disolver la sal y el ligando por separado y mezclarlos después, o a la inversa, cambia el complejo intermedio; una sonicación puede formar ya núcleos. El criterio de «disolución transparente» antes del sellado es una información útil y a menudo presente; el orden no siempre lo está. | R4 |
| **Tipo y material del recipiente cerrado (autoclave con revestimiento de PTFE, vial de vidrio con tapón de rosca, tubo sellado)**<br/>`reactor_type` |  | solvothermal_treatment | Los MOF se preparan a menudo en viales de vidrio de 20 mL a 80–120 °C y los óxidos en autoclaves con revestimiento de PTFE a 150–250 °C: el recipiente limita la presión admisible y la temperatura (PTFE por encima de unos 220–250 °C), y el vidrio puede liberar sílice en medio básico. Los autoclaves de laboratorio deben elegirse teniendo en cuenta sus límites técnicos y con un disco de ruptura. | R1, R10 |
| **Atmósfera del espacio de cabeza (aire, gas inerte) y desgasificación del disolvente**<br/>`atmosphere` |  | solvothermal_treatment | En metales, calcogenuros y óxidos de baja valencia, el oxígeno disuelto y el del espacio de cabeza cambian la fase (oxidación parcial); en un disolvente reductor, el aire puede, por el contrario, limitar la reducción. La mayoría de los artículos no lo precisan. | R3 |
| **Velocidad de calentamiento o introducción en una estufa precalentada**<br/>`heating_rate` | °C/min | solvothermal_treatment | El tiempo de calentamiento de un autoclave o de un vial fija la temperatura real de nucleación; en los MOF cristalizados en pocas horas, una rampa lenta favorece los monocristales grandes. No citado en las extracciones v2: al menos habría que precisar si la estufa estaba precalentada. | R1 |
| **Agitación durante el tratamiento (estático o agitado)**<br/>`stirring_speed` | rpm | solvothermal_treatment | El crecimiento de monocristales de MOF se realiza en condiciones estáticas; la agitación da polvos microcristalinos y cambia el tamaño. El carácter estático rara vez se declara. | R5 |
| **Presión autógena estimada o medida**<br/>`pressure` | MPa | solvothermal_treatment | La presión depende del disolvente, la temperatura, el llenado y los gases formados (CO2, NH3, aminas); casi nunca se mide, pero debe medirse cuando se utiliza un reactor instrumentado, ya que explica diferencias entre autoclaves y condiciona la seguridad. | R2, R10 |
| **Número de lavados o de intercambios de disolvente y su duración**<br/>`repetitions` |  | wash | El intercambio de disolvente de un MOF requiere varias renovaciones a lo largo de uno o varios días; un número insuficiente deja disolvente pesado en los poros, lo que hace variar la superficie BET entre laboratorios. | R5 |

## Resultados que registrar en el producto

- Rendimiento (respecto al metal o ligando limitante) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (10)</summary>

- **R1**: Referencia de fondo para el equipo (autoclaves, revestimientos, seguridad) y la fisicoquímica de la cristalización en recinto cerrado, válida también para disolventes no acuosos. No se ha encontrado en acceso abierto ningún manual dedicado a la síntesis solvotermal.
- **R2**: Revisión que define la vía solvotermal (papel del disolvente, la temperatura y la presión), vista en la bibliografía de R6; DOI no mostrado en la página consultada.
- **R3**: Revisión crítica sobre la cristalización solvotermal de sólidos densos (óxidos funcionales) y sobre los mecanismos de formación a partir de mezclas heterogéneas; sirve para el papel del disolvente, la temperatura y la duración.
- **R4**: Revisión crítica (232 referencias) sobre la cristalización de óxidos mixtos a partir de 200 °C, el control de la forma mediante disolventes y aditivos, y las composiciones accesibles; sirve para disolventes mixtos, relaciones de cationes y aditivos.
- **R5**: Revisión de referencia sobre la síntesis de MOF (solvotermal, microondas, electroquímica, mecanoquímica) y sobre los parámetros de composición y de proceso; DOI y título vistos en varias bibliografías (PMC6358622, PMC7469125).
- **R6**: Revisión en acceso abierto: tendencias hacia el control de las facetas mediante disolventes no acuosos y aditivos en óxidos de cerio sustituidos; ilustra el efecto del disolvente y de los precursores.
- **R7**: Síntesis solvotermal concentrada de M2(dobdc): aparece una fase cinética (CORN-MOF-1), atribuida en parte a la menor cantidad relativa de dimetilamina procedente de la descomposición del DMF; calentamiento prolongado en DMF a 150 °C para volver a la fase estable. Efectos de la concentración, el disolvente y la duración.
- **R8**: Revisión en acceso abierto sobre el efecto del pH, los moduladores ácidos o básicos, la temperatura, el disolvente, los tensioactivos y los líquidos iónicos en la morfología de los MOF, por mecanismo (nucleación, crecimiento, modulación de la coordinación).
- **R9**: Muestra en medio poliol (reflujo) que la cantidad de agua y su temperatura de inyección fijan el tamaño y la morfología de los óxidos de hierro; se traslada aquí al papel del agua en la solvólisis no acuosa.
- **R10**: Material docente (no revisado por pares): definiciones (presión autógena, mineralizador), diagrama presión–llenado del agua según Rabenau, disolventes distintos del agua, normas de seguridad (límites técnicos del autoclave, discos de ruptura).

</details>
