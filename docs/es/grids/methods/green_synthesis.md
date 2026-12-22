<!-- langues --><p align="center"><a href="../../../en/grids/methods/green_synthesis.md">English</a> · <a href="../../../../grilles/methodes/green_synthesis.md">Français</a> · <b>Español</b></p>

# Síntesis llamada verde con extracto biológico

`green_synthesis` · [Volver a las plantillas de método](README.md)

> Un extracto de planta, alga o microorganismo actúa como reductor y estabilizante.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 13 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | S. Iravani, Green synthesis of metal nanoparticles using plants, Green Chemistry 13, 2638–2650, 2011. | revisión | [DOI](https://doi.org/10.1039/C1GC15386B) | todavía no |
| R2 | A. K. Mittal, Y. Chisti, U. C. Banerjee, Synthesis of metallic nanoparticles using plant extracts, Biotechnology Advances 31(2), 346–356, 2013. | revisión | [DOI](https://doi.org/10.1016/j.biotechadv.2013.01.003) | todavía no |
| R3 | S. Ahmed, M. Ahmad, B. L. Swami, S. Ikram, A review on plants extract mediated synthesis of silver nanoparticles for antimicrobial applications: a green expertise, Journal of Advanced Research 7(1), 17–28, 2016. | revisión | [DOI](https://doi.org/10.1016/j.jare.2015.02.007) | todavía no |
| R4 | S. Drummer, T. Madzimbamuto, M. Chowdhury, Green synthesis of transition-metal nanoparticles and their oxides: a review, Materials 14(11), 2700, 2021. | revisión | [DOI](https://doi.org/10.3390/ma14112700) | todavía no |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | revisión | [DOI](https://doi.org/10.1002/anie.200802248) | todavía no |

## Explicación

Síntesis de nanopartículas metálicas (Ag, Au, Pd, Cu) o de óxidos (ZnO, CuO, Fe3O4, NiO) en la que un extracto biológico, casi siempre un extracto acuoso o alcohólico de planta, más raramente un microorganismo, un alga o una biomolécula, actúa como reductor, complejante o estabilizante. Los polifenoles, flavonoides, terpenoides, proteínas y azúcares del extracto reducen el catión o lo complejan antes de la precipitación y permanecen adsorbidos en las partículas. La preparación del extracto forma parte de la síntesis: su composición, mal definida y variable según la especie, el órgano, la estación y la extracción, es la primera fuente de irreproducibilidad. Intervalo habitual: de temperatura ambiente a 90 °C, presión atmosférica.

**Qué cubre la plantilla.** Incluidos: preparación del extracto (recolección, pretratamiento, extracción, filtración, conservación, valoración) cuando se describe en el artículo, y luego reacción del extracto con la sal metálica, separación y secado; síntesis con microorganismos o biomoléculas aisladas usados como reductor. La preparación del extracto también puede situarse en una ruta precursor_preparation separada: la plantilla se aplica entonces a la pareja. Excluidos: reductor químico de síntesis (chemical_reduction), precipitación solo con una base incluso en presencia de una pequeña cantidad de extracto (precipitation o coprecipitation, a decidir por el usuario), carbonización de una biomasa (pyrolysis_carbonization), mineralización por organismos vivos (biomineralization), calcinación posterior (action calcine, método thermal_treatment).

**Pasos habituales**: `collect`, luego `wash`, luego `dry`, luego `grind`, luego `solvent_extraction`, luego `filter`, luego `store`, luego `dissolve`, luego `mix`, luego `adjust_ph`, luego `heat`, luego `react`, luego `centrifuge`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Fuente biológica: especie (nombre botánico completo) o cepa, órgano utilizado**<br/>`biological_source` |  | collect | La naturaleza y el contenido de reductores (polifenoles, flavonoides, terpenoides, proteínas) varían de una especie, variedad y órgano (hoja, corteza, fruto, semilla, piel) a otro: dos extractos «de hojas de neem» de cultivares distintos no reducen la misma sal a la misma velocidad. El nombre vernáculo no basta; se necesitan el nombre latino, el órgano y, para un microorganismo, la cepa con su número de colección. | R1, R2, R4 |
| **Disolvente de extracción (agua, etanol, metanol, mezcla)**<br/>`solvent` |  | solvent_extraction | El disolvente selecciona las familias extraídas: el agua extrae azúcares, proteínas y polifenoles hidrosolubles; el etanol o el metanol, más flavonoides y terpenoides. Cambia el poder reductor del extracto y la corona orgánica de las partículas. Casi siempre se indica. | R2, R4 |
| **Relación materia/disolvente de extracción**<br/>`solid_to_liquid_ratio` | g/mL | solvent_extraction | La relación entre la masa de materia y el volumen de disolvente fija la concentración del extracto y, por tanto, la cantidad de reductor aportada por mililitro; sin ella, los volúmenes de extracto del protocolo carecen de sentido químico. Los valores habituales van de 1 a 20 g por 100 mL. A menudo se indica, pero a veces para materia fresca sin precisarlo. | R3, R4 |
| **Temperatura de extracción**<br/>`temperature` | °C | solvent_extraction | La ebullición extrae más pero degrada parte de los polifenoles; una maceración a temperatura ambiente da un extracto distinto. La temperatura de extracción hace, pues, variar el poder reductor de un extracto del mismo origen. A menudo se indica («hervido 10 min»), a veces solo con la palabra «decocción». | R4 |
| **Duración de la extracción**<br/>`duration` | min | solvent_extraction | Junto con la temperatura, la duración fija el grado de extracción y la degradación de las moléculas reductoras; una extracción de 10 min a ebullición y una maceración de 24 h no son intercambiables. Está presente en la mayoría de los artículos que describen la extracción. | R4 |
| **Sal metálica (naturaleza, hidratación)**<br/>`precursor_identity` |  | dissolve | La sal fija el catión y su contraión; para los óxidos (ZnO a partir de acetato o nitrato de zinc), el contraión cambia la velocidad de hidrólisis y la morfología. La forma hidratada determina la cantidad real pesada. Siempre se indica, a menudo sin la hidratación. | R4, R3 |
| **Concentración de la sal metálica**<br/>`molar_concentration` | mmol/L | dissolve | La concentración de la sal (a menudo 1 mmol/L para AgNO3) actúa sobre el tamaño, la forma y la estabilidad de las partículas junto con el pH, la temperatura y la cantidad de extracto. Una concentración demasiado alta frente a la cantidad de reductor deja sal sin reducir o da agregados. | R3, R4 |
| **Relación en volumen extracto/disolución metálica**<br/>`volume_ratio` | mL/mL | mix | Es la magnitud que los autores varían con más frecuencia: más extracto aporta más reductor y estabilizante, lo que acelera la reducción y en general disminuye el tamaño, hasta un exceso que favorece la agregación. Sin la concentración del extracto (relación materia/disolvente), esta relación sigue siendo relativa. | R3, R4 |
| **pH de la mezcla de reacción**<br/>`ph` |  | adjust_ph | El pH cambia el estado de protonación de los polifenoles (los fenolatos reducen mucho más rápido), la especiación del catión y la carga superficial: un pH básico acelera la reducción y da partículas de plata más pequeñas, y para los óxidos suele ser la adición de base la que hace precipitar. Las revisiones lo sitúan entre los factores principales; a menudo se ajusta sin un valor preciso o no se mide. | R4, R3 |
| **Temperatura de reacción**<br/>`temperature` | °C | react | La temperatura acelera la reducción y la nucleación; a temperatura ambiente, la formación de partículas de plata puede tardar horas, y a 60–90 °C unos minutos, con tamaños distintos. Se cita junto con el pH y la concentración como factor principal del tamaño y la forma. | R4, R1 |
| **Duración de la reacción**<br/>`duration` | min | react | La reducción con extracto es lenta y progresiva; la duración fija la conversión y la maduración. Muchos artículos siguen la banda plasmónica por UV-visible y detienen la reacción cuando deja de crecer: este criterio debe anotarse junto con la duración. | R3 |

### Recomendados (13)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Origen, fecha de recolección, identificación y espécimen de referencia**<br/>`source_collection` |  | collect | La composición de las plantas varía con la región y la estación, lo que limita la reproducibilidad de las síntesis verdes; un lugar, una fecha de recolección y un espécimen de herbario o una identificación por un botánico permiten volver a encontrar materia comparable. Los artículos indican a menudo un mercado local o un campus sin fecha. | R2, R4 |
| **Pretratamiento de la materia (lavado; secado: modo, temperatura, duración; molienda, granulometría)**<br/>`source_pretreatment` |  | dry | El secado al sol, a la sombra o en estufa degrada en mayor o menor medida los polifenoles termosensibles; la molienda y la granulometría fijan la superficie de extracción. La materia fresca y la seca no dan el mismo extracto a igual masa (contenido de agua). El pretratamiento se resume a menudo como «secada y molida». | R4, R2 |
| **Técnica de extracción (decocción, maceración, Soxhlet, ultrasonidos, microondas)**<br/>`extraction_technique` |  | solvent_extraction | El modo de extracción (agitación, reflujo, Soxhlet, ultrasonidos) cambia el rendimiento de extracción y la composición a igual temperatura y duración; las extracciones asistidas por ultrasonidos o microondas son más rápidas y menos degradantes. A menudo está implícito en el texto. | R4 |
| **Clarificación del extracto (papel de filtro, membrana, centrifugación)**<br/>`extract_filtration` |  | filter | Los restos vegetales o coloides orgánicos que quedan en el extracto actúan como gérmenes, se incorporan al producto y falsean los análisis (FTIR, ATG). El tipo de filtro (Whatman n.º 1, membrana de 0,45 µm) o la centrifugación suele indicarse y debe anotarse. | R3 |
| **Conservación del extracto (temperatura, tiempo antes del uso)**<br/>`extract_storage` |  | store | Los polifenoles se oxidan y el extracto fermenta a temperatura ambiente: un extracto guardado una semana a 4 °C ya no tiene el mismo poder reductor que uno fresco. Los artículos suelen decir «conservado en el frigorífico» sin duración. | R4 |
| **Caracterización del extracto (contenido de polifenoles totales, materia seca, cribado fitoquímico)**<br/>`extract_standardization` | mg/mL | store | Sin valoración, la cantidad de reductor aportada sigue siendo desconocida y las síntesis no pueden compararse; un contenido de polifenoles totales (Folin-Ciocalteu), una materia seca por mililitro o un perfil cromatográfico hacen estandarizable el extracto. Las revisiones insisten en esta falta de caracterización, que los artículos rara vez cubren más allá de un cribado cualitativo. | R4, R1 |
| **Orden y modo de adición (extracto en la sal, o a la inversa; gota a gota)**<br/>`addition_order` |  | mix | Añadir el extracto gota a gota a la sal mantiene al principio un exceso de catión, y a la inversa un exceso de reductor; como en toda reducción, esto cambia el número de núcleos. A menudo implícito. | R5 |
| **Criterio de fin de reacción (cambio de color, meseta de la banda plasmónica)**<br/>`reaction_endpoint` |  | react | El viraje de color (pardo amarillento para la plata, rojo para el oro) y la meseta de la banda plasmónica sirven de criterio de parada; indican el momento en que la conversión se considera completa. Sin criterio ni duración, el protocolo no puede detenerse en el mismo punto. | R3, R1 |
| **Agitación durante la reacción**<br/>`stirring_speed` | rpm | react | La agitación homogeneiza la mezcla de un extracto a menudo viscoso y coloreado; algunos protocolos dejan reposar en la oscuridad, otros agitan, con cinéticas distintas. El valor falta a menudo. | R4 |
| **Exposición a la luz (oscuridad, luz solar, lámpara)**<br/>`irradiation` |  | react | La reducción de la plata por extractos es fotoasistida: la exposición al sol acelera la reacción, la oscuridad la ralentiza y evita una fotorreducción incontrolada. Deben anotarse las expresiones «en la oscuridad» o «al sol». | R3 |
| **Separación: velocidad (o aceleración) y duración de la centrifugación**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugación recupera las partículas y parte de la materia orgánica del extracto; si es demasiado débil, pierde los finos, y los restos orgánicos sedimentan con las partículas. La aceleración en g es más transferible que la velocidad. | R3 |
| **Disolvente y número de lavados**<br/>`wash_solvent` |  | wash | El lavado decide la cantidad de materia orgánica del extracto que queda en la superficie; ahora bien, esta corona es responsable de parte de la actividad antibacteriana o antioxidante comunicada. Un lavado insuficiente falsea además el análisis elemental y la masa de nanopartículas ensayada. | R4 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | El secado en estufa carboniza o degrada parcialmente la corona orgánica por encima de 100 °C y puede agregar las partículas; la liofilización la conserva. Para los óxidos, una calcinación posterior corresponde a la action calcine. | R4 |

## Resultados que registrar en el producto

- Rendimiento (masa de producto, conversión de la sal) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Revisión crítica muy citada de las plantas utilizadas y de los mecanismos de formación de nanopartículas por extractos vegetales; fondo de la plantilla. No se ha encontrado ningún manual dedicado a la síntesis verde.
- **R2**: Revisión de los metabolitos reductores (alcaloides, fenoles, terpenoides) y de las condiciones de síntesis; fuente para la fuente biológica y el disolvente de extracción.
- **R3**: Revisión en acceso abierto de las síntesis de plata con extractos de plantas: preparación de los extractos, relaciones extracto/sal, seguimiento por UV-visible, separación. Los fragmentos consultados no detallaban el efecto del pH y la temperatura.
- **R4**: Revisión en acceso abierto de la síntesis verde de metales de transición y sus óxidos: efecto de la concentración, la temperatura, el pH y la calcinación, variabilidad de los extractos.
- **R5**: Marco general de la reducción en disolución (nucleación, crecimiento, papel del orden y la velocidad de adición) aplicable a los reductores biológicos.

</details>
