<!-- langues --><p align="center"><a href="../../../en/grids/methods/thermal_treatment.md">English</a> · <a href="../../../../grilles/methodes/thermal_treatment.md">Français</a> · <b>Español</b></p>

# Tratamiento térmico (calcinación, recocido, sinterización, reducción bajo gas)

`thermal_treatment` · [Volver a las plantillas de método](README.md)

> Un sólido ya formado se calienta para cambiar su composición o sus cristales: calcinación, recocido, sinterización, reducción.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 9 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2.ª edición, Wiley, 2014. | libro de referencia | sin enlace | todavía no |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2.ª edición, CRC Press, 2003. | libro de referencia | [DOI](https://doi.org/10.1201/9781315274126) | todavía no |
| R3 | Hanaor D. A. H., Sorrell C. C., Review of the anatase to rutile phase transformation, Journal of Materials Science 46 (2011) 855–874. | revisión | [DOI](https://doi.org/10.1007/s10853-010-5113-0) | todavía no |
| R4 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115 (2015) 6687–6718. | revisión | [DOI](https://doi.org/10.1021/cr500486u) | todavía no |
| R5 | Argyle M. D., Bartholomew C. H., Heterogeneous catalyst deactivation and regeneration: a review, Catalysts 5 (2015) 145–269. | revisión | [DOI](https://doi.org/10.3390/catal5010145) | todavía no |
| R6 | Rahaman M. N., Ceramic Processing, 2.ª edición, CRC Press, 2017. | libro de referencia | [enlace](https://www.routledge.com/Ceramic-Processing/Rahaman/p/book/9781498716413) | todavía no |

## Explicación

Calentamiento de un sólido ya formado (gel, precipitado, polvo, película, pastilla) a una temperatura y una atmósfera controladas para cambiar su composición (salida de agua, nitratos, plantilla u orgánicos; oxidación; reducción), su fase y cristalinidad (cristalización de un amorfo, transición polimórfica como anatasa-rutilo), su microestructura (crecimiento de grano, densificación por sinterización) o la dispersión de una fase activa (catalizadores). Es un método transversal que se aplica después de otra ruta; el resultado depende tanto del programa térmico y del gas como de la temperatura máxima.

**Qué abarca la plantilla.** Incluido: calcinación al aire o bajo gas, recocido de polvos y películas, sinterización de una pastilla (incluido el prensado en caliente y la sinterización por plasma de chispa o SPS), reducción en H2 o H2/Ar, nitruración en NH3, oxidación controlada, pasivación tras la reducción. Excluido: secado por debajo de ≈ 200 °C (etapa `dry` de la ruta), carbonización de un precursor orgánico (pyrolysis_carbonization), activación de carbonos (chemical_activation), reacción entre polvos que forma el compuesto (solid_state_reaction, de la que esta plantilla recoge los ajustes comunes de horno). El vocabulario no tiene acción para la reducción bajo gas: se propone la acción `reduce` (por decidir); en su defecto se usa `anneal` con la atmósfera reductora.

**Etapas habituales**: `press`, después `calcine`, después `anneal`, después `sinter`, después `reduce`, después `cool`, después `grind`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Temperatura de consigna de la meseta (calcinación, recocido, sinterización o reducción)**<br/>`temperature` | °C | calcine | La temperatura fija la fase y el tamaño de los cristalitos: según Hanaor y Sorrell, la transformación anatasa-rutilo del TiO2 se produce en un amplio intervalo de temperaturas que depende de los dopantes, del tamaño de grano y de la atmósfera, de modo que una misma consigna da fracciones de fases distintas según el material. En la sinterización, regula la densificación y el crecimiento de grano. Se aplica del mismo modo a las acciones anneal, sinter y reduce; debe indicarse cada meseta de un programa. | R3, R1, R2 |
| **Duración de la meseta**<br/>`duration` | h | calcine | El crecimiento de los cristalitos, la densificación y la conversión de un precursor progresan con el tiempo a una temperatura dada; Hanaor y Sorrell recuerdan que la transformación anatasa-rutilo es cinética y, por tanto, depende de la duración. Se necesita la duración de cada meseta, y la duración total del ciclo no la sustituye. | R3, R1 |
| **Velocidad de calentamiento**<br/>`heating_rate` | °C/min | calcine | Durante la calcinación de un precursor (nitratos, orgánicos, plantilla), la velocidad de calentamiento fija la concentración de los gases desprendidos (NOx, H2O, CO2) alrededor de los granos y, por tanto, la dispersión de una fase soportada, la porosidad y el agrietamiento; Munnik et al. describen estos efectos para los catalizadores soportados. En la sinterización, regula la competencia entre densificación y crecimiento de grano. La auditoría v2 la encuentra ausente en casi la mitad de las calcinaciones. | R4, R1 |
| **Atmósfera (aire estático o en flujo, O2, N2, Ar, H2/Ar, NH3, vacío)**<br/>`atmosphere` |  | calcine | La atmósfera fija el estado de oxidación, la estequiometría de oxígeno, las vacantes y a veces la fase (Hanaor y Sorrell muestran que la atmósfera desplaza la transformación anatasa-rutilo); condiciona además la sinterización de los metales soportados, más rápida en O2 que en H2 y acelerada por el vapor de agua según Argyle y Bartholomew. La auditoría v2 la encuentra ausente en 22 calcinaciones de 31. | R3, R5, R4 |
| **Reducción: composición del gas reductor (% de H2 en Ar o N2, CO, NH3) y humedad**<br/>`gas_composition` | % en volumen | reduce | La fracción de hidrógeno y el contenido de agua determinan el poder reductor y la velocidad de reducción: 5 % H2/Ar y H2 puro no alcanzan el mismo grado de reducción ni el mismo tamaño de partículas metálicas, y el agua formada en la reducción acelera la sinterización del metal. Argyle y Bartholomew describen el efecto de la atmósfera y del vapor de agua sobre la sinterización de los metales soportados. | R5, R4 |
| **Reducción: caudal del gas reductor referido a la masa de muestra**<br/>`gas_flow` | mL/min | reduce | El caudal evacúa el agua producida por la reducción; un caudal bajo para una masa grande deja una presión parcial de agua que ralentiza la reducción y hace engrosar las partículas metálicas. La relación caudal/masa (o velocidad espacial) es necesaria para transferir una reducción. | R5, R4 |
| **Reducción: temperatura y duración de la meseta de reducción**<br/>`temperature` | °C | reduce | La temperatura de reducción, elegida en general a partir de un perfil de reducción a temperatura programada (TPR), fija el grado de reducción y el tamaño de las partículas metálicas; por encima, el metal sinteriza y puede interaccionar fuertemente con el soporte. Debe indicarse junto con la duración de la meseta. | R5, R4 |
| **Pasivación tras la reducción (gas, % de O2, duración) o transferencia sin exposición al aire**<br/>`passivation` |  | cool | Las nanopartículas de Ni, Co, Fe o Cu recién reducidas se oxidan violentamente al aire, a veces hasta inflamarse; una pasivación con 1 % de O2 en N2 forma una capa de óxido protectora, pero cambia la superficie medida después. Si la muestra se transfiere sin exposición al aire, hay que decirlo. Este punto casi siempre se omite. | R5 |
| **Enfriamiento (en el horno, velocidad controlada, temple) y atmósfera durante el enfriamiento**<br/>`cooling` | °C/min | cool | El enfriamiento determina la fase y la estequiometría retenidas: un temple conserva una fase o un desorden de alta temperatura, un enfriamiento lento en O2 reoxida, un enfriamiento rápido agrieta las cerámicas densas por choque térmico. La auditoría v2 encuentra el enfriamiento ausente en 17 calcinaciones de 31 y en todos los recocidos. | R1, R2 |
| **Sinterización: presión de compactación de la pieza en verde y densidad en verde**<br/>`pressure` | MPa | press | La densidad en verde y la homogeneidad del compacto condicionan la densidad final y los defectos tras la sinterización; Rahaman muestra que las heterogeneidades del compacto limitan la densificación. La presión suele darse en toneladas sin el diámetro de la matriz, o no se distingue el prensado isostático del uniaxial. | R2, R6 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Temperatura real de la muestra (posición del termopar, calibración, desviación respecto a la consigna)**<br/>`temperature_measurement` | °C | calcine | En un horno tubular o una mufla, la muestra puede estar a varias decenas de grados de la consigna según su posición en la zona homogénea; una reacción exotérmica (combustión de orgánicos, oxidación) supera además la consigna. Los artículos casi siempre dan solo la consigna; precisar la medida hace comparables las transiciones de fase entre laboratorios. | R1, R2 |
| **Programa de varias mesetas (mesetas intermedias de secado, descomposición, eliminación del ligante)**<br/>`temperature_program` |  | calcine | Una meseta intermedia (por ejemplo, 300 °C para descomponer los nitratos o quemar un ligante antes de la subida final) evita desprendimientos bruscos y reacciones exotérmicas incontroladas, y cambia la microestructura final. El programa completo a menudo se reduce a la meseta final. | R1, R4 |
| **Caudal de gas (calcinación, recocido)**<br/>`gas_flow` | mL/min | calcine | El caudal evacúa los gases de descomposición (H2O, NOx), cuya presión parcial local favorece la agregación de las partículas soportadas; además renueva el oxidante. Un «aire» estático en una mufla y un barrido de aire a 100 mL/min no dan la misma dispersión. Rara vez se cuantifica. | R4, R5 |
| **Crisol, navecilla o soporte (alúmina, cuarzo, platino, porcelana) y forma de la muestra (lecho de polvo, pastilla, película)**<br/>`crucible_material` |  | calcine | El crisol puede reaccionar (alcalinos y litio con la alúmina o la sílice) y su forma regula el intercambio gaseoso; un polvo en lecho grueso, una pastilla y una película delgada no ven la misma atmósfera ni la misma temperatura. Indispensable para los compuestos reactivos, rara vez se indica. | R1, R6 |
| **Masa tratada y altura del lecho**<br/>`mass` | g | calcine | Junto con el caudal, la masa y la altura del lecho determinan la presión parcial local de los gases desprendidos y la difusión del oxidante o del reductor en el lecho: un mismo programa con 50 mg o con 10 g no siempre da el mismo producto. Parámetro útil para el cambio de escala. | R4 |
| **Tipo de horno (mufla, tubular, rotatorio, recocido rápido RTA, microondas, sinterización por plasma de chispa SPS)**<br/>`reactor_type` |  | calcine | El modo de calentamiento cambia la velocidad de calentamiento realmente experimentada, la homogeneidad y la atmósfera: un recocido rápido de película, una sinterización SPS (corriente pulsada y presión) o un horno de microondas no se comparan con una mufla a igual consigna. Rahaman describe estas técnicas de sinterización. | R6, R2 |
| **Sinterización bajo carga o al vacío: presión aplicada o nivel de vacío durante la meseta**<br/>`pressure` | MPa | sinter | El prensado en caliente y el SPS densifican a temperaturas más bajas y en menos tiempo, lo que limita el crecimiento de grano; un recocido al vacío cambia la estequiometría de oxígeno. La presión y el nivel de vacío deben indicarse cuando proceda. | R6, R2 |
| **Aditivo de sinterización (naturaleza, contenido) y ligante orgánico**<br/>`sintering_aid` | % en masa | press | Un aditivo (por ejemplo, unas décimas por ciento de un óxido que forma una fase líquida) reduce la temperatura de sinterización y cambia los límites de grano y, con ello, las propiedades; el ligante orgánico debe quemarse en una meseta de eliminación. Rahaman trata la sinterización en fase líquida y sus aditivos. | R2 |
| **Número de tratamientos sucesivos y moliendas intermedias**<br/>`repetitions` |  | grind | Varios tratamientos con molienda intermedia homogeneizan y completan la conversión; un recocido repetido cambia además el tamaño de grano. Se necesitan el número y las condiciones de cada tratamiento. | R1 |

## Resultados que registrar en el producto

- Pérdida de masa medida durante el tratamiento `mass_loss` (%)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Manual de referencia: tratamientos térmicos, atmósferas, recipientes, transiciones de fase, temple. Referencia tomada de la bibliografía de Miura et al. (Adv. Mater. 2021); página de la editorial no consultada.
- **R2**: Obra de referencia sobre la sinterización (en estado sólido, en fase líquida, bajo carga), el crecimiento de grano, las heterogeneidades del compacto y los aditivos; sirve de base para la parte de sinterización.
- **R3**: Revisión en acceso abierto, un caso de manual del efecto de la temperatura, la duración, la atmósfera, los dopantes y el tamaño de grano sobre una transición de fase durante un tratamiento térmico.
- **R4**: Revisión de la preparación de catalizadores soportados, incluidas las etapas de secado, calcinación y reducción y el efecto de sus condiciones (gas, velocidad de calentamiento, caudal) sobre la dispersión de la fase activa.
- **R5**: Revisión en acceso abierto; parte sobre la degradación térmica y la sinterización: efecto de la temperatura, la atmósfera (O2, H2), el vapor de agua y el soporte sobre el crecimiento de las partículas metálicas, útil para calcinaciones y reducciones.
- **R6**: Edición reciente que abarca el prensado, los aditivos, la sinterización bajo carga, la sinterización flash y el SPS; completa R2 en cuanto a hornos y técnicas modernos.

</details>
