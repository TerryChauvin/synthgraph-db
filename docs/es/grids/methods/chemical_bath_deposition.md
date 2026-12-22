<!-- langues --><p align="center"><a href="../../../en/grids/methods/chemical_bath_deposition.md">English</a> · <a href="../../../../grilles/methodes/chemical_bath_deposition.md">Français</a> · <b>Español</b></p>

# Depósito en baño químico

`chemical_bath_deposition` · [Volver a las plantillas de método](README.md)

> Una película crece sobre un sustrato sumergido en una disolución tibia, sin corriente eléctrica.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 10 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | G. Hodes, Chemical Solution Deposition of Semiconductor Films, Marcel Dekker, New York, 2002 (ISBN 978-0-8247-0851-1). | libro de referencia | [enlace](https://www.routledge.com/Chemical-Solution-Deposition-Of-Semiconductor-Films/Hodes/p/book/9780429221583) | todavía no |
| R2 | G. Hodes, Semiconductor and ceramic nanoparticle films deposited by chemical bath deposition, Physical Chemistry Chemical Physics 9, 2181–2196, 2007. | revisión | [DOI](https://doi.org/10.1039/B616684A) | todavía no |
| R3 | R. S. Mane, C. D. Lokhande, Chemical deposition method for metal chalcogenide thin films, Materials Chemistry and Physics 65(1), 1–31, 2000. | revisión | [DOI](https://doi.org/10.1016/S0254-0584(00)00217-0) | todavía no |
| R4 | L. Vayssieres, Growth of arrayed nanorods and nanowires of ZnO from aqueous solutions, Advanced Materials 15(5), 464–466, 2003. | artículo fundacional | [DOI](https://doi.org/10.1002/adma.200390108) | todavía no |
| R5 | L. E. Greene, M. Law, J. Goldberger, F. Kim, J. C. Johnson, Y. Zhang, R. J. Saykally, P. Yang, Low-temperature wafer-scale production of ZnO nanowire arrays, Angewandte Chemie International Edition 42, 3031–3034, 2003. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/anie.200351461) | todavía no |

## Explicación

Crecimiento de una película o de una red de nanoestructuras sobre un sustrato sumergido en una disolución de precursores, a baja temperatura (de la ambiente a unos 95 °C), a presión ambiente y sin corriente impuesta. La sobresaturación se mantiene baja mediante la liberación lenta de uno de los iones (tiourea o tioacetamida para S²⁻, selenosulfato para Se²⁻, hexametilentetramina o urea para OH⁻) y la complejación del catión (amoniaco, citrato, trietanolamina), de modo que el crecimiento se produce ion a ion sobre el sustrato o por adsorción de agregados coloidales formados en el baño. Productos típicos: películas de CdS, ZnS, PbS, CdSe, redes de nanovarillas de ZnO sobre una capa de semillas, óxidos e hidróxidos.

**Lo que cubre la plantilla.** Incluido: depósito en baño abierto o en frasco cerrado colocado en estufa por debajo de 100 °C, crecimiento de nanovarillas de ZnO sobre una capa de semillas (a menudo llamado «hidrotermal» por los autores), SILAR si se describe como baños sucesivos (hay que señalarlo, véase el diario). La preparación de la capa de semillas (spin coating, pulverización, recocido) forma parte de la ruta y se describe con el parámetro seed_layer; sus propios pasos conservan las plantillas de sus acciones. Excluido: autoclave sellado calentado por encima de 100 °C (hydrothermal), depósito con corriente (electrochemical_synthesis), depósito de una tinta o disolución por centrifugación o inmersión-extracción (solution_film_deposition), precipitación en polvo sin sustrato (precipitation), recocido posterior (acción anneal, método thermal_treatment).

**Pasos habituales**: `wash`, luego `spin_coat`, luego `anneal`, luego `dissolve`, luego `mix`, luego `adjust_ph`, luego `transfer`, luego `heat`, luego `react`, luego `dry`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Sustrato (naturaleza, orientación cristalina, conductor o no)**<br/>`substrate` |  | transfer | El crecimiento comienza por nucleación heterogénea sobre el sustrato: vidrio, ITO, FTO, silicio o polímero no ofrecen los mismos sitios, y la orientación de un sustrato cristalino puede imponer la epitaxia. El sustrato casi siempre se nombra, pero su calidad (proveedor, resistencia de lámina de un óxido conductor) rara vez. | R1, R3 |
| **Limpieza y activación del sustrato (detergente, ultrasonidos, disolventes, ácido, plasma, UV-ozono)**<br/>`substrate_cleaning` |  | wash | Una contaminación orgánica o una superficie hidrófoba impide la nucleación uniforme y da películas con huecos o no adherentes; los protocolos encadenan detergente, acetona, etanol y agua con ultrasonidos, a veces un tratamiento ácido o de plasma. La secuencia se indica a menudo; las duraciones, rara vez. | R1, R3 |
| **Capa de semillas (método, precursor, número de capas, espesor, recocido)**<br/>`seed_layer` |  | spin_coat | En las nanovarillas de ZnO, la capa de nanocristales semilla (5–10 nm, depositada por centrifugación o inmersión y luego recocida, o por pulverización) fija la densidad, la alineación y el diámetro de las varillas; el recocido de la capa mejora la adherencia y la textura. Sin capa de semillas, el crecimiento es disperso o desorientado. Los artículos describen a veces la capa en una ruta aparte o remitiendo a un trabajo anterior. | R5, R4 |
| **Sal metálica (naturaleza, contraión, hidratación)**<br/>`precursor_identity` |  | dissolve | La sal aporta el catión y un contraión que puede complejar o incorporarse (acetato, cloruro, nitrato, sulfato); en el ZnO, el nitrato y el acetato de zinc no dan la misma morfología, y en los sulfuros el contraión cambia la velocidad de depósito. La hidratación fija la cantidad real. | R2, R3 |
| **Concentración del catión en el baño**<br/>`molar_concentration` | mol/L | dissolve | La concentración de catión, junto con la velocidad de liberación del anión, fija la sobresaturación: demasiado alta, domina la precipitación homogénea en el baño, consume los reactivos y deposita agregados pulverulentos; demasiado baja, el depósito es lento y delgado. En el ZnO, modula además el diámetro de las varillas. En general se indica. | R1, R4 |
| **Fuente de anión o de base de liberación lenta (tiourea, tioacetamida, selenosulfato, HMTA, urea)**<br/>`anion_source` |  | dissolve | El principio del método es la generación lenta del anión en todo el baño: la tiourea y la tioacetamida se hidrolizan a S²⁻ a velocidades distintas, la hexametilentetramina libera OH⁻ y sirve de tampón y de agente de forma para el ZnO. La naturaleza y la concentración de esta fuente gobiernan la velocidad y el mecanismo de crecimiento (ion a ion o por agregados). | R1, R2, R3 |
| **Agente complejante (amoniaco, citrato, trietanolamina, EDTA) y concentración**<br/>`complexing_agent` | mol/L | dissolve | El complejante mantiene el catión libre a muy baja concentración para evitar la precipitación en el baño y favorecer el crecimiento sobre el sustrato; cambiar el complejante o su concentración cambia la velocidad de depósito, el espesor final y el tamaño de los cristalitos. En los sulfuros, suele ser el primer parámetro que se ajusta. | R1, R3 |
| **Relaciones molares de los reactivos (catión / fuente de anión / complejante)**<br/>`molar_ratio` | mol/mol | mix | La relación catión/fuente de anión (por ejemplo, Zn/HMTA a menudo equimolar) y la relación complejante/catión fijan conjuntamente la sobresaturación y la estequiometría de la película; un exceso de azufre o de catión se encuentra en la película. Se puede calcular si se indican todas las concentraciones. | R3, R4 |
| **pH del baño**<br/>`ph` |  | adjust_ph | El pH gobierna la hidrólisis de la tiourea o la tioacetamida (mucho más rápida en medio básico), el equilibrio de complejación por el amoniaco y la formación de hidróxidos parásitos; en el ZnO, cambia la velocidad de crecimiento según el eje c. Lo fijan el amoniaco o la HMTA y rara vez se mide. | R1, R3 |
| **Temperatura del baño durante el depósito**<br/>`temperature` | °C | react | La temperatura acelera la descomposición de la fuente de anión y el crecimiento; los depósitos de sulfuros se realizan desde temperatura ambiente hasta 80 °C, el crecimiento de ZnO hacia 85–95 °C. Por encima de 100 °C en recinto sellado, se trata de una vía hidrotermal. Debe registrarse siempre, junto con la forma de calentar (estufa, baño termostatado). | R1, R5 |
| **Duración del depósito**<br/>`duration` | h | react | El espesor o la longitud de las varillas crece con la duración hasta el agotamiento del baño y después se estanca o retrocede (redisolución, desprendimiento); dos duraciones dadas a una misma temperatura no son por tanto intercambiables. Casi siempre se indica. | R2, R4 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Puesta en temperatura (baño precalentado o calentado con el sustrato, rampa)**<br/>`heating_rate` | °C/min | heat | Si el sustrato se sumerge en un baño ya caliente, el crecimiento comienza enseguida; si el baño se calienta con el sustrato, parte de la nucleación tiene lugar durante la rampa, con otra proporción entre precipitación homogénea y crecimiento sobre el sustrato. Esta información falta casi siempre. | R1 |
| **Posición del sustrato (cara abajo, vertical, inclinado, flotante)**<br/>`substrate_orientation` |  | transfer | Los agregados formados en el baño sedimentan sobre una cara orientada hacia arriba y dejan en ella un depósito pulverulento; colocar el sustrato cara abajo o en vertical limita este depósito parásito, como en el crecimiento de ZnO sobre oblea entera. La posición se indica a menudo («face down») y debe registrarse. | R5, R1 |
| **Recipiente (abierto, frasco cerrado, vaso de precipitados, frasco de vidrio o de PTFE) y modo de calentamiento**<br/>`reactor_type` |  | react | Un recipiente abierto pierde amoniaco y agua, lo que hace derivar el pH y las concentraciones durante el depósito; un frasco cerrado en la estufa conserva la composición. El material del recipiente ofrece además sitios de nucleación competidores. El recipiente permite también distinguir esta vía de una vía hidrotermal en autoclave. | R5, R1 |
| **Volumen del baño (y superficie de sustrato sumergida)**<br/>`volume` | mL | mix | La relación entre el volumen del baño y la superficie que hay que cubrir fija la cantidad de materia disponible por unidad de superficie, y por tanto el espesor máximo alcanzable antes del agotamiento; trasladar un protocolo a un sustrato mayor sin cambiar el volumen da una película más delgada. El volumen se indica a menudo; la superficie, rara vez. | R1 |
| **Agitación del baño**<br/>`stirring_speed` | rpm | react | La agitación renueva la disolución en contacto con el sustrato y puede mejorar la uniformidad, pero también favorece la precipitación homogénea y el depósito de agregados; muchos crecimientos de ZnO se hacen sin agitación. Hay que saber si el baño estaba agitado o en reposo. | R1 |
| **Aditivo de forma (polietilenimina, citrato, tensioactivo) y concentración**<br/>`growth_modifier` |  | dissolve | Un aditivo que se adsorbe en las caras laterales (polietilenimina para el ZnO) aumenta la relación longitud/diámetro de las varillas; un citrato favorece en cambio las plaquetas. Esencial cuando está presente. | R4, R2 |
| **Número de depósitos sucesivos (renovación del baño)**<br/>`repetitions` |  | react | Como un baño se agota, las películas gruesas o las varillas largas se obtienen mediante varios depósitos en baños nuevos; el número de ciclos fija entonces el espesor y puede crear interfaces entre capas. Debe registrarse junto con la duración de cada ciclo. | R1 |
| **Aclarado tras el depósito (disolvente, ultrasonidos)**<br/>`wash_solvent` |  | wash | El aclarado, a veces con ultrasonidos, retira los agregados débilmente unidos depositados desde el baño; cambia por tanto el espesor y la rugosidad medidos. A menudo se indica sin duración. | R1, R2 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | El secado retira el agua y las especies adsorbidas; un secado en caliente puede ya deshidratar un hidróxido a óxido. El recocido a mayor temperatura que suele seguir corresponde a la acción anneal. | R1 |
| **Espesor de la película o longitud de las nanoestructuras obtenidas**<br/>`thickness` | nm | react | El espesor alcanzado (perfilometría, MEB en sección transversal) es el control más directo de que el protocolo se ha reproducido y sirve para normalizar las propiedades ópticas y eléctricas. A menudo se indica en los resultados más que en la síntesis. | R2 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Obra de referencia sobre el depósito en baño químico: principios, mecanismos ion a ion y por agregados, complejantes, pH, temperatura, sustrato, semiconductores depositados. Fondo de la plantilla; los catálogos indican 2002 o 2003. Contenido no consultado más allá del índice.
- **R2**: Revisión de las películas de sulfuros, seleniuros y óxidos depositados en baño químico: tamaño de los cristalitos, morfología, efecto de las condiciones.
- **R3**: Revisión muy citada del depósito en baño químico de calcogenuros: parámetros de preparación (concentraciones, complejante, pH, temperatura, sustrato) y mecanismos de crecimiento.
- **R4**: Crecimiento en disolución acuosa, sin molde ni tensioactivo, de redes orientadas de nanovarillas de ZnO; referencia de los parámetros de concentración, duración y relaciones Zn/HMTA.
- **R5**: Capa de semillas de nanocristales de ZnO (5–10 nm, recocida a 150 °C) y después crecimiento a 90 °C, oblea suspendida cara abajo en recipiente abierto; fuente para la capa de semillas, la posición del sustrato y el recipiente. Copia del autor en línea.

</details>
