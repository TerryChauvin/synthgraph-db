<!-- langues --><p align="center"><a href="../../../en/grids/methods/deep_eutectic_solvent_synthesis.md">English</a> · <a href="../../../../grilles/methodes/deep_eutectic_solvent_synthesis.md">Français</a> · <b>Español</b></p>

# Síntesis en disolvente eutéctico profundo (e ionotérmica)

`deep_eutectic_solvent_synthesis` · [Volver a las plantillas de método](README.md)

> El disolvente es una mezcla eutéctica (cloruro de colina y urea, por ejemplo), que también puede dirigir la estructura.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 8 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Abbott A. P., Capper G., Davies D. L., Rasheed R. K., Tambyrajah V., Novel solvent properties of choline chloride/urea mixtures, Chemical Communications, 70–71, 2003. | artículo fundacional | [DOI](https://doi.org/10.1039/b210714g) | todavía no |
| R2 | Smith E. L., Abbott A. P., Ryder K. S., Deep Eutectic Solvents (DESs) and Their Applications, Chemical Reviews 114, 11060–11082, 2014. | revisión | [DOI](https://doi.org/10.1021/cr300162p) | todavía no |
| R3 | Wagle D. V., Zhao H., Baker G. A., Deep Eutectic Solvents: Sustainable Media for Nanoscale and Functional Materials, Accounts of Chemical Research 47, 2299–2308, 2014. | revisión | [DOI](https://doi.org/10.1021/ar5000488) | todavía no |
| R4 | Hammond O. S., Bowron D. T., Edler K. J., The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition from Ionic Mixture to Aqueous Solution, Angewandte Chemie International Edition 56, 9782–9785, 2017. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/anie.201702486) | todavía no |
| R5 | Cooper E. R., Andrews C. D., Wheatley P. S., Webb P. B., Wormald P., Morris R. E., Ionic liquids and eutectic mixtures as solvent and template in synthesis of zeolite analogues, Nature 430, 1012–1016, 2004. | artículo fundacional | [DOI](https://doi.org/10.1038/nature02860) | todavía no |
| R6 | Söldner A., Zach J., Iwanow M., Gärtner T., Schlosser M., Pfitzner A., König B., Preparation of Magnesium, Cobalt and Nickel Ferrite Nanoparticles from Metal Oxides using Deep Eutectic Solvents, Chemistry – A European Journal 22, 13108–13113, 2016. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/chem.201602821) | todavía no |
| R7 | Hong S., Díez A. M., Adeyemi A. N., Sousa J. P. S., Salonen L. M., Lebedev O. I., Kolen'ko Y. V., Zaikina J. V., Deep Eutectic Solvent Synthesis of Perovskite Electrocatalysts for Water Oxidation, ACS Applied Materials & Interfaces, 2022. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsami.1c24223) | todavía no |
| R8 | Natural Deep Eutectic Solvents in the Synthesis of Inorganic Nanoparticles (revisión en acceso abierto en PMC, autores no anotados). | revisión | [enlace](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862785/) | todavía no |
| R9 | Richter J., Ruck M., Synthesis and Dissolution of Metal Oxides in Ionic Liquids and Deep Eutectic Solvents, Molecules 25(1), 78, 2019. | revisión | [DOI](https://doi.org/10.3390/molecules25010078) | todavía no |

## Explicación

Síntesis en un disolvente eutéctico profundo (DES: aceptor de enlace de hidrógeno, a menudo cloruro de colina, mezclado con un donador como urea, etilenglicol, glicerina o un ácido carboxílico, líquido a baja temperatura) o en un líquido iónico (ruta ionotérmica). El medio disuelve sales e incluso óxidos metálicos, sirve de plantilla o agente director de estructura y puede reaccionar (liberación de amoniaco por la urea, reducción por los polioles). Dos usos principales: (a) disolución de precursores en el DES, seguida de un tratamiento térmico en crisol abierto (200–900 °C) que descompone el disolvente y cristaliza un óxido; (b) síntesis ionotérmica en recipiente calentado (100–250 °C) a baja presión, donde el DES o el líquido iónico es a la vez disolvente y plantilla (zeotipos, MOF).

**Qué cubre la plantilla.** Incluidos: DES de tipos I a IV, disolventes eutécticos naturales, líquidos iónicos usados como medio de reacción; disolución de precursores, calentamiento en disolución (abierto o cerrado), calcinación de la disolución o del gel obtenido, precipitación con antidisolvente (agua, etanol). Excluidos: DES usado solo como electrolito de electrodepósito (electrochemical_synthesis), como disolvente de extracción de una biomasa (precursor_preparation) o como simple agente de lavado; líquido iónico añadido en pequeña cantidad como aditivo a una ruta hidrotermal (hydrothermal, con el aditivo como reactivo). La calcinación final forma parte de la ruta cuando descompone el DES que lleva los precursores; la calcinación de un sólido ya aislado corresponde a thermal_treatment.

**Pasos habituales**: `mix`, luego `heat`, luego `dissolve`, luego `stir`, luego `add`, luego `react`, luego `solvothermal_treatment`, luego `calcine`, luego `cool`, luego `centrifuge`, luego `wash`, luego `dry`, luego `grind`, luego `collect`.

## Parámetros

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Componentes del DES o del líquido iónico (aceptor y donador de enlace de hidrógeno, o catión y anión)**<br/>`des_composition` |  | mix | Cada par da un líquido distinto: acidez (ácidos carboxílicos), basicidad y desprendimiento de amoniaco (urea), poder reductor (polioles), complejación de metales (cloruros). La solubilidad de los óxidos metálicos depende mucho del donador, y las mejores ferritas espinela se obtienen, por ejemplo, con cloruro de colina/ácido maleico. El nombre comercial o un acrónimo («reline») sin composición no basta. | R1, R2, R6 |
| **Relación molar aceptor/donador del DES**<br/>`molar_ratio` | mol/mol | mix | El bajo punto de fusión solo existe en torno a la composición eutéctica (1:2 para cloruro de colina/urea, 1:1 para cloruro de colina/ácido malónico, fusión hacia 10 °C); fuera de esta relación, la mezcla puede permanecer sólida o cristalizar, y cambia la solubilidad de los precursores. La relación debe darse en moles, no en masas. | R1, R7 |
| **Contenido de agua del DES (agua añadida, secado de los componentes, agua de hidratación de las sales)**<br/>`water_content` | % en masa | dry | El cloruro de colina es muy higroscópico y las sales hidratadas aportan agua. La estructura del DES cloruro de colina/urea cambia ya con hidrataciones bajas, se mantiene en parte hasta aproximadamente un 42 % en masa de agua y después pasa a ser una simple disolución acuosa hacia el 51 %: los autores recomiendan expresamente declarar siempre el contenido de agua. Este modifica la solubilidad, la viscosidad y la hidrólisis de los precursores. | R4 |
| **Naturaleza de los precursores metálicos (óxido, cloruro, nitrato, acetato; estado de hidratación)**<br/>`precursor_identity` |  | dissolve | Los DES disuelven tanto óxidos simples (Mn2O3, Fe2O3, ZnO) como sales; la especiación resultante (clorocomplejos, carboxilatos) y el anión aportado cambian la descomposición posterior y la pureza de la fase. Disolver un óxido en vez de una sal permite evitar los nitratos, pero puede requerir otro DES. | R6, R7, R9 |
| **Carga de precursores en el DES (mol/kg de DES o masa de precursores por masa de DES)**<br/>`molar_concentration` | mol/kg | dissolve | La cantidad de metal por masa de disolvente fija la cantidad de materia orgánica que hay que quemar por gramo de óxido y, por tanto, la exotermia, la temperatura local y la agregación durante la calcinación; cerca del límite de solubilidad, una precipitación parcial compromete la homogeneidad catiónica de un óxido mixto. Debe expresarse respecto al DES, no solo en masas. | R7, R6 |
| **Relación de los cationes disueltos (óxidos mixtos, dopado)**<br/>`metal_ratio` | mol/mol | dissolve | El interés de la ruta DES para perovskitas y espinelas es mezclar los cationes a nivel molecular; la relación debe ser la de la fase buscada, y su verificación tras la calcinación (cloruros volátiles, segregación) forma parte del control. | R7, R6 |
| **Tratamiento ionotérmico o calentamiento en disolución: temperatura**<br/>`temperature` | °C | react | En caliente, la urea de un DES se descompone liberando amoniaco, que actúa como base o agente director de estructura pero cambia la composición del medio; los líquidos iónicos de imidazolio dan redes diferentes según la temperatura. La temperatura debe ser la del medio, a menudo viscoso y mal agitado. | R3, R5 |
| **Tratamiento ionotérmico o calentamiento en disolución: duración**<br/>`duration` | h | react | La duración controla el avance de la descomposición de los componentes (y, por tanto, la cantidad de amoniaco o amonio liberada) y la cristalización; en un medio viscoso, la difusión lenta alarga los tiempos respecto al agua. | R5, R3 |
| **Calcinación de la disolución en DES: temperatura(s) de meseta (incluida la meseta intermedia de descomposición)**<br/>`temperature` | °C | calcine | La descomposición del DES (a menudo en una etapa principal en ATG) tiene lugar entre 200 y 400 °C, y después la cristalización del óxido exige a veces más; las ferritas espinela y las perovskitas se obtienen así a temperaturas claramente más bajas que por vía sólida. La temperatura de meseta fija el tamaño de cristalito y la presencia de oxicloruros o carbonatos residuales. | R6, R7, R9 |
| **Calcinación: velocidad de rampa**<br/>`heating_rate` | °C/min | calcine | La combustión de varios gramos de materia orgánica por gramo de óxido es exotérmica: una rampa rápida provoca un embalamiento local, desbordamientos y agregación, mientras que una rampa lenta permite que el disolvente se evapore o se descomponga progresivamente. | R6, R7 |
| **Calcinación: duración de cada meseta**<br/>`duration` | h | calcine | La meseta debe ser lo bastante larga para quemar el carbono residual y transformar los intermedios (cloruros, carbonatos); una meseta demasiado larga hace crecer los cristalitos y reduce la superficie específica. | R7 |
| **Atmósfera de calcinación o de reacción (aire estático, flujo de aire, gas inerte)**<br/>`atmosphere` |  | calcine | En aire, la materia orgánica arde y se forma el óxido; en gas inerte queda carbono y puede aparecer una fase reducida (metal, carburo, óxido de baja valencia). La renovación de la atmósfera evacua el NH3, el HCl y los gases de combustión, que de otro modo modifican la fase. | R6, R7 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Preparación del DES: temperatura y tiempo de mezcla hasta obtener un líquido transparente**<br/>`temperature` | °C | heat | El DES se forma calentando (a menudo 60–80 °C) los dos sólidos hasta obtener un líquido homogéneo; un calentamiento demasiado fuerte o prolongado inicia la descomposición de la urea o la esterificación de los ácidos por la colina, que cambian la composición real incluso antes de añadir los precursores. | R1, R2 |
| **Pureza, proveedor y secado previo de los componentes**<br/>`reagent_purity` | % | dry | Los componentes del DES suelen ser de calidad «para síntesis» y contienen agua; un secado a vacío antes de usarlos, o su ausencia, explica diferencias de viscosidad y reactividad entre laboratorios. | R2, R4 |
| **Disolución de los precursores: temperatura, duración y agitación**<br/>`temperature` | °C | dissolve | La disolución de los óxidos es lenta y se realiza típicamente a 60–80 °C (70 °C para Mn2O3 y cloruros en cloruro de colina/ácido malónico); una disolución incompleta deja granos del óxido de partida que reaparecen en el producto. | R7, R6 |
| **Agente director de estructura o aditivo añadido al DES o al líquido iónico (amonio, fluoruro, agua añadida)**<br/>`structure_directing_agent` | mol/mol | add | En la ruta ionotérmica, el catión del líquido iónico o un producto de descomposición del DES (amonio procedente de la urea) actúa como agente director de estructura y queda en los poros del zeotipo; pequeñas cantidades de agua o fluoruro cambian la red obtenida. Estas adiciones son decisivas cuando existen. | R5, R3 |
| **Recipiente (crisol abierto, matraz, autoclave) y relación entre la masa de disolución y el volumen del crisol**<br/>`reactor_type` |  | calcine | Al calcinar la disolución, un crisol abierto poco lleno (7 g de disolución en un crisol de 30 mL) deja escapar el NH3 y los productos orgánicos; un crisol demasiado lleno o tapado atrapa los gases y favorece los cloruros residuales y los desbordamientos. En síntesis ionotérmica, la baja presión de vapor permite trabajar a presión ambiente, pero el agua y los productos de descomposición exigen a veces un recipiente cerrado. | R7, R5 |
| **Enfriamiento tras la calcinación o tras el tratamiento**<br/>`cooling` |  | cool | El enfriamiento en el horno o al aire cambia poco los óxidos estables, pero puede fijar o no una fase metaestable y el estado de oxidación de los cationes de valencia variable; pocas rutas lo citan. | ninguna |
| **Antidisolvente o agua añadidos para precipitar o recuperar el producto (naturaleza, volumen)**<br/>`antisolvent` | mL | add | En la variante sin calcinación, la adición de agua o etanol a un óxido disuelto en el DES reprecipita nanoestructuras cuya forma depende del antidisolvente; es también el paso que separa el producto del DES. | R8 |
| **Lavado del producto (disolventes, número de ciclos) para eliminar el DES o el líquido iónico**<br/>`wash_solvent` |  | wash | El DES y los cloruros residuales quedan adsorbidos y falsean el análisis elemental y la superficie específica; lo más habitual es un lavado con agua y después con etanol. En las síntesis ionotérmicas, el líquido iónico recuperado puede reciclarse. | R9, R5 |

## Resultados que registrar en el producto

- Rendimiento y masa obtenida (escala de la preparación) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **R1**: Artículo fundacional de los disolventes eutécticos profundos: mezcla de urea y sales de amonio cuaternario líquida a temperatura ambiente, diagrama de fusión, propiedades como disolvente.
- **R2**: Revisión de referencia (hace las veces de manual): clasificación de los DES (tipos I a IV), propiedades físicas, solubilidad de sales y óxidos metálicos, aplicaciones al tratamiento de metales y como medio de síntesis. No se ha encontrado un manual específico.
- **R3**: Funciones múltiples de los DES en la síntesis de nanomateriales: plantilla supramolecular, fuente de metal o de carbono, agente de sacrificio (liberación de amoniaco por la urea), agente redox; importancia de ajustar sus propiedades fisicoquímicas.
- **R4**: Dispersión total de neutrones en cloruro de colina/urea/agua: la estructura cambia ya con hidrataciones bajas, persiste hasta aproximadamente un 42 % en masa de agua y desaparece hacia el 51 %; los autores piden que se declare siempre el contenido de agua.
- **R5**: Artículo fundacional de la síntesis ionotérmica: un líquido iónico de imidazolio sirve de disolvente y plantilla para cuatro redes de aluminofosfato según las condiciones, a presión ambiente, y un eutéctico cloruro de colina/urea da una red nueva; reciclado del líquido iónico.
- **R6**: Óxidos simples disueltos en DES naturales dan ferritas espinela MFe2O4 tras calcinación a baja temperatura; la elección del DES (cloruro de colina/ácido maleico, el mejor) decide la pureza de fase; descomposición de las mezclas en aire en una etapa principal en ATG.
- **R7**: Protocolo detallado: DES cloruro de colina/ácido malónico 1:1 (fusión hacia 10 °C), disolución de Mn2O3 y cloruros a 70 °C, calcinación en crisol abierto al aire a 200–400 °C para expulsar el NH3, 7 g de disolución en un crisol de 30 mL; perovskitas de La puras a escala de gramos.
- **R8**: Revisión de los DES naturales para la síntesis de nanopartículas metálicas y de óxidos: clasificación, propiedades útiles, ruta con antidisolvente (ZnO disuelto en cloruro de colina/urea y reprecipitado con agua o etanol). Autores y año por recuperar desde el PC.
- **R9**: Revisión en acceso abierto sobre la disolución y síntesis de óxidos metálicos en líquidos iónicos y DES (ejemplos ionotérmicos a 170–280 °C, calcinaciones posteriores) y sobre la necesidad de separar el producto del medio iónico.

</details>
