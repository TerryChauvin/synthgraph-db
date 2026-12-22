<!-- langues --><p align="center"><a href="../../../en/grids/methods/solution_reflux.md">English</a> · <a href="../../../../grilles/methodes/solution_reflux.md">Français</a> · <b>Español</b></p>

# Síntesis en disolución a reflujo

`solution_reflux` · [Volver a las plantillas de método](README.md)

> La disolución hierve en un matraz y el disolvente condensado vuelve a caer: la temperatura la fija el disolvente.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 10 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Setianingsih T., Ewies E. F., Hydrothermal Methods in Synthesis of Inorganic Materials, ChemEngineering 10(8), 103, 2026. | revisión | [DOI](https://doi.org/10.3390/chemengineering10080103) | todavía no |
| R2 | Ammar S., Fiévet F., Polyol Synthesis: A Versatile Wet-Chemistry Route for the Design and Production of Functional Inorganic Nanoparticles, Nanomaterials 10(6), 1217, 2020. | revisión | [DOI](https://doi.org/10.3390/nano10061217) | todavía no |
| R3 | Fiévet F., Ammar-Merah S., Brayner R., Chau F., Giraud M., Mammeri F., Peron J., Piquemal J.-Y., Sicard L., Viau G., The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | revisión | sin enlace | todavía no |
| R4 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | todavía no |
| R5 | Bibani M., Breitwieser R., Aubert A., Loyau V., Mercone S., Ammar S., Mammeri F., Tailoring the magnetic properties of cobalt ferrite nanoparticles using the polyol process, Beilstein Journal of Nanotechnology 10, 2019. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3762/bjnano.10.116) | todavía no |
| R6 | Baričić M., Nuñez J. M., Aguirre M. H., Hrabovsky D., Seydou M., Meneghini C., Peddis D., Ammar S., Advancements in polyol synthesis: expanding chemical horizons and Néel temperature tuning of CoO nanoparticles, Scientific Reports 14, 12529, 2024. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/s41598-024-54892-2) | todavía no |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | todavía no |

## Explicación

Reacción en disolución mantenida a ebullición en un matraz con un refrigerante que condensa y devuelve el disolvente, a presión atmosférica. La temperatura está limitada por el punto de ebullición de la mezcla (agua 100 °C, etanol 78 °C, etilenglicol en torno a 197 °C, polioles pesados 250–320 °C) y se mantiene estable sin pérdida de disolvente. Se utiliza para precipitaciones e hidrólisis forzadas (vía poliol, óxidos e hidróxidos), reducciones de sales metálicas, complejos de coordinación y algunos MOF; es una alternativa sencilla y escalable al autoclave cuando la fase buscada cristaliza por debajo del punto de ebullición.

**Qué cubre la plantilla.** Incluido: calentamiento a ebullición con refrigerante, en disolvente acuoso, alcohólico o poliol, en aire o gas inerte, con o sin adición de reactivo durante el reflujo; la vía poliol a reflujo forma parte de él. Excluido: calentamiento por debajo del punto de ebullición sin reflujo (react o heat de otro método: precipitation, chemical_reduction, sol_gel, room_temperature_solution si es a temperatura ambiente); recipiente sellado (hydrothermal, solvothermal); programa de nucleación coloidal en disolvente apolar con ligandos (heat_up, hot_injection, aunque la meseta final sea un reflujo); microondas abierto (microwave_assisted). Una ruta puede llevar además chemical_reduction o precipitation cuando el reflujo sirve para una reducción o una precipitación.

**Etapas habituales**: `dissolve`, después `mix`, después `add`, después `adjust_ph`, después `degas`, después `heat`, después `reflux`, después `cool`, después `centrifuge`, después `filter`, después `wash`, después `dry`, después `collect`.

## Parámetros

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza de los precursores (sal y contraión, hidratación, óxido o hidróxido de partida)**<br/>`precursor_identity` |  | dissolve | En la vía poliol, el acetato hidratado de cobalto o de hierro es el punto de partida de una hidrólisis forzada; un cloruro o un nitrato da otra cinética y otros intermedios (hidróxidos laminares). El agua de hidratación cuenta en el balance de agua, que es un parámetro clave de la ruta. | R2, R5 |
| **Disolvente o mezcla (naturaleza, volumen, calidad)**<br/>`solvent` |  | mix | El disolvente fija la temperatura de reflujo, la viscosidad y, en los polioles, el poder reductor: en la vía poliol, pasar de trietilenglicol a tetraetilenglicol cambia la temperatura de reflujo (270 frente a 290 °C en un estudio) y el tamaño de las ferritas; un poliol de cadena más larga elimina las limitaciones de la síntesis de CoO al permitir ajustar el tamaño sin reducir el cobalto. El volumen cuenta porque fija la concentración y el tiempo de rampa. | R5, R6, R2 |
| **Cantidad de agua añadida (o relación agua/metal) y momento de la adición**<br/>`water_content` | mol/mol | add | En la hidrólisis forzada, el agua es un reactivo: su cantidad y la temperatura a la que se inyecta en el reflujo cambian el tamaño (de 4 a 37 nm) y la organización de las nanopartículas de óxido de hierro (mononúcleo o multinúcleo en forma de flor), con todos los demás parámetros constantes. La relación agua/cationes es también un parámetro ajustado en la síntesis de CoO. | R4, R6, R2 |
| **Concentración de los precursores**<br/>`molar_concentration` | mol/L | mix | Como en toda precipitación, la concentración fija la sobresaturación y el número de núcleos y, por tanto, el tamaño y la agregación; las suspensiones en poliol pueden alcanzar un 20 % en masa de sólido estable, pero el tamaño depende entonces de la carga. | R2 |
| **Relaciones molares (entre cationes, base o ácido/metal, reductor/metal)**<br/>`molar_ratio` |  | mix | En las ferritas, la relación de cationes en la disolución fija la estequiometría x de CoxFe3−xO4, que gobierna las propiedades magnetoestrictivas; un exceso de base o de acetato cambia la velocidad de hidrólisis. | R5 |
| **Temperatura de reflujo realmente medida en el líquido**<br/>`temperature` | °C | reflux | La temperatura de reflujo de una mezcla no es el punto de ebullición del disolvente puro: los solutos y el agua añadida la bajan o la suben, y desciende si se forma agua; se ha encontrado más baja de lo previsto para el trietilenglicol. La temperatura debe medirse en el líquido; «a reflujo» sin valor no basta para una mezcla. | R5, R7, R6 |
| **Duración del reflujo**<br/>`duration` | h | reflux | La duración controla el crecimiento y la cristalinidad: las ferritas de cobalto mantenidas 3, 6 o 15 h a reflujo no tienen el mismo tamaño. Es el dato que más a menudo se indica. | R5 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **pH o agente ácido-base añadido (en medio acuoso o hidroalcohólico)**<br/>`ph` |  | adjust_ph | En medio acuoso a reflujo, el pH controla la hidrólisis y la fase (óxidos, hidróxidos, fosfatos) como en una vía hidrotermal, pero con un límite de 100 °C; un pH no especificado hace que la fase sea imprevisible. No aplicable en poliol anhidro. | R1 |
| **Aditivo de superficie o de forma (PVP, citrato, amina, poliamina): naturaleza y cantidad**<br/>`capping_agent` |  | add | En la vía poliol, un polímero o una poliamina añadidos controlan el tamaño y la forma de las partículas metálicas o de óxidos; una poli(hidroxi)amina mezclada con el poliol cambia la morfología obtenida con la misma cantidad de agua. | R3, R4 |
| **Atmósfera (aire, nitrógeno, argón; burbujeo o cobertura)**<br/>`atmosphere` |  | degas | A reflujo de un poliol, las especies reducidas (Co2+, Fe2+, metales) se oxidan al aire; a la inversa, el aire limita una reducción no deseada. El gas de cobertura debe indicarse cuando la fase depende del estado de oxidación. | R6, R3 |
| **Montaje y calentamiento (matraz, refrigerante, baño de aceite, manta calefactora, consigna)**<br/>`heating_device` |  | heat | La consigna de un baño o de una manta calefactora no indica la temperatura del líquido; un refrigerante ineficaz o un montaje abierto dejan escapar el agua y los compuestos volátiles (NH3, acetato), lo que cambia la composición y la temperatura de reflujo con el tiempo. El montaje es sencillo, pero los detalles condicionan la reproducibilidad. | R1 |
| **Rampa hasta el reflujo (velocidad o duración)**<br/>`heating_rate` | °C/min | heat | El perfil de calentamiento figura entre los parámetros conocidos de la vía poliol (junto con la temperatura, la duración, el disolvente y el precursor): en poliol, la nucleación se produce cerca de la ebullición, de modo que el tiempo empleado en la rampa condiciona el número de núcleos. | R4, R5 |
| **Adición de reactivos durante el reflujo (en caliente o en frío, gota a gota o de una vez, velocidad)**<br/>`addition_mode` |  | add | Inyectar agua o un reactivo en el medio ya a reflujo en lugar de al principio cambia la nucleación y la morfología; la velocidad de adición de una disolución durante el reflujo fija la sobresaturación. Este modo se cita en varias rutas a reflujo de las extracciones v2. | R4 |
| **Agitación (velocidad, tipo)**<br/>`stirring_speed` | rpm | reflux | La agitación homogeneiza la temperatura en un matraz calentado por el fondo y mantiene el sólido en suspensión; sin ella, los depósitos en la pared caliente modifican la fase. Solo se cuantifica 5 veces en las rutas a reflujo de las extracciones v2. | ninguna |
| **Enfriamiento tras el reflujo**<br/>`cooling` |  | cool | Un enfriamiento lento en el matraz prolonga el crecimiento y puede hacer reprecipitar especies solubles en caliente; un enfriamiento rápido congela el estado. Se cita 3 veces en las rutas a reflujo de las extracciones v2. | ninguna |
| **Separación y lavados (centrifugación o filtración, disolventes, número de ciclos)**<br/>`wash_solvent` |  | wash | En la vía poliol, varios ciclos de centrifugación y lavado con acetona o etanol eliminan el poliol adsorbido; un poliol residual modifica la superficie y se quema al calentar. Los lavados forman parte de la definición del producto. | R5 |
| **Secado (modo, temperatura, duración)**<br/>`drying_mode` |  | dry | El secado al aire a 50 °C es habitual para los óxidos obtenidos en poliol; una temperatura más alta puede oxidar una fase reducida o deshidratar un hidróxido. El modo de secado solo se cita 4 veces en las rutas a reflujo de las extracciones v2. | R5 |

## Resultados que registrar en el producto

- Rendimiento `yield` (%)

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Sección sobre el reflujo como alternativa al autoclave: presión atmosférica, temperatura limitada al punto de ebullición, montaje (refrigerante, embudo de adición, agitación, baño de agua o de aceite, manta calefactora), productividad y coste. No se ha encontrado ningún manual dedicado al reflujo en síntesis de materiales; el reflujo es una técnica general de laboratorio.
- **R2**: Editorial-revisión en acceso abierto de los fundadores de la vía poliol: reacción cerca del punto de ebullición para favorecer la hidrólisis forzada, papel del agua (hidratos o agua añadida), óxidos y ferritas cristalizados a reflujo a 150–225 °C, suspensiones de hasta un 20 % en masa.
- **R3**: Revisión de referencia de la vía poliol (metales: control del tamaño, la forma y la composición mediante el poliol, los aditivos y la temperatura). Título, autores, volumen y páginas tomados de la bibliografía de R5; DOI no mostrado en las páginas consultadas.
- **R4**: Cantidad de agua y temperatura a la que se inyecta en el reflujo: partículas de 4 a 37 nm, mononúcleo o multinúcleo, con poliol solo o mezclado con una poli(hidroxi)amina; recuerda la importancia conocida de la temperatura, la duración, el perfil de calentamiento, el poliol y el precursor.
- **R5**: Ferritas CoxFe3−xO4 por hidrólisis forzada en trietilenglicol o tetraetilenglicol a reflujo (270 o 290 °C) durante 3, 6 o 15 h: efecto del poliol, de la temperatura real de reflujo (más baja de lo previsto para el TriEG), de la duración y de la estequiometría; lavados con acetona, secado a 50 °C.
- **R6**: CoO en poliol: hay que controlar la temperatura para nuclear CoO sin reducción por el dietilenglicol; un poliol de cadena más larga y la relación agua/cationes permiten ajustar los agregados (20–150 nm), la forma y el tamaño de cristalito (8–35 nm).
- **R7**: Constata que la adición del precursor eleva ligeramente la temperatura de reflujo del disolvente; ilustra la necesidad de medir la temperatura real del líquido a reflujo.

</details>
