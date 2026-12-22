<!-- langues --><p align="center"><a href="../../../en/grids/methods/solution_combustion.md">English</a> · <a href="../../../../grilles/methodes/solution_combustion.md">Français</a> · <b>Español</b></p>

# Síntesis por combustión en disolución (autocombustión)

`solution_combustion` · [Volver a las plantillas de método](README.md)

> Una mezcla de nitratos y combustible se inflama y da un óxido en pocos segundos.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 10 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Varma A., Mukasyan A. S., Rogachev A. S., Manukyan K. V., Solution combustion synthesis of nanoscale materials, Chemical Reviews 116 (2016) 14493–14586. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.6b00279) | todavía no |
| R2 | Chick L. A., Pederson L. R., Maupin G. D., Bates J. L., Thomas L. E., Exarhos G. J., Glycine-nitrate combustion synthesis of oxide ceramic powders, Materials Letters 10 (1990) 6–12. | artículo fundacional | [DOI](https://doi.org/10.1016/0167-577X(90)90003-5) | todavía no |
| R3 | Mukasyan A. S., Epstein P., Dinka P., Solution combustion synthesis of nanomaterials, Proceedings of the Combustion Institute 31 (2007) 1789–1795. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.proci.2006.07.052) | todavía no |
| R4 | Kang W., Ozgur D. O., Varma A., Solution combustion synthesis of high surface area CeO2 nanopowders for catalytic applications: reaction mechanism and properties, ACS Applied Nano Materials 1 (2018) 675–685. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsanm.7b00154) | todavía no |
| R5 | Carlos E., Martins R., Fortunato E., Branquinho R., Solution combustion synthesis: towards a sustainable approach for metal oxides, Chemistry – A European Journal 26 (2020) 9099–9125. | revisión | [DOI](https://doi.org/10.1002/chem.202000678) | todavía no |
| R6 | Mimani T., Patil K. C., Solution combustion synthesis of nanoscale oxides and their composites, Materials Physics and Mechanics 4 (2001) 134–137. | artículo sobre el efecto de un parámetro | [enlace](https://www.ipme.ru/e-journals/MPM/no_2401/mimani/mimani.pdf) | todavía no |

## Explicación

Se calienta una disolución acuosa (o un gel) que contiene sales oxidantes, casi siempre nitratos metálicos, y un combustible orgánico (urea, glicina, ácido cítrico, hidrazidas): el agua se evapora, se forma un gel y después una reacción redox exotérmica se inicia hacia 150–300 °C y se automantiene en unos segundos. Las temperaturas de llama alcanzan 1000–1500 °C, pero brevemente, y el abundante desprendimiento gaseoso (N2, CO2, H2O) produce polvos de óxidos voluminosos, nanocristalinos y porosos; según la relación combustible/oxidante se obtienen también metales o fases reducidas.

**Qué abarca la plantilla.** Incluido: combustión en volumen en un horno precalentado o sobre placa calefactora, modo autopropagado, combustión asistida por microondas, vías glicina-nitrato, urea-nitrato, citrato-nitrato («sol-gel auto-combustion»), combustibles mezclados, adición de nitrato de amonio. Excluido: una resina de citrato o Pechini descompuesta progresivamente sin inflamación corresponde a sol_gel; la combustión en estado sólido de polvos (SHS) no está cubierta; la pirólisis de gotas en llama corresponde a spray_pyrolysis. La posible calcinación tras la combustión se describe con la plantilla thermal_treatment.

**Etapas habituales**: `dissolve`, después `mix`, después `adjust_ph`, después `stir`, después `evaporate`, después `combust`, después `cool`, después `grind`, después `calcine`.

## Parámetros

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Sales oxidantes (nitratos hidratados, nitrato de amonio y cerio…) y su hidratación**<br/>`precursor_identity` |  | dissolve | El nitrato es el oxidante de la reacción; su naturaleza (nitrato simple, nitrato de amonio y cerio) y su número de aguas de hidratación fijan la valencia oxidante aportada, la temperatura de ignición y el agua que hay que evaporar. Kang et al. obtienen CeO2 distintos con el nitrato de cerio y con el nitrato de amonio y cerio. Una sal anotada sin hidratación falsea el cálculo de la relación combustible/oxidante. | R4, R1 |
| **Combustible (urea, glicina, ácido cítrico, hidracina, combustibles mezclados)**<br/>`fuel_identity` |  | dissolve | El combustible desempeña tres papeles: reductor, complejante de los cationes (la glicina y el ácido cítrico mantienen los cationes en disolución y evitan su segregación) y fuente de gas. Determina la temperatura de ignición, la temperatura adiabática y el volumen de gas: a igual φ, la glicina arde a mayor temperatura que el ácido cítrico y da superficies específicas menores. Chick et al. obtienen con glicina polvos más homogéneos y con menos carbono que con el citrato amorfo. | R1, R2, R5 |
| **Relación combustible / oxidante φ (y método de cálculo: valencias de Jain)**<br/>`fuel_to_oxidizer_ratio` | mol/mol | mix | φ = 1 corresponde a la estequiometría en la que no se necesita el oxígeno del aire; φ < 1 (pobre) o φ > 1 (rica) cambia la temperatura de combustión, el volumen de gas y la atmósfera local. Varma et al. muestran para el sistema nitrato de hierro-glicina que la temperatura adiabática varía de 600 a 1200 K con φ y que las fases de equilibrio cambian; en medio rico pueden obtenerse metales (Ni en lugar de NiO). Hacen falta el valor, la convención (valencias totales oxidantes y reductoras) y las cantidades que lo sustentan, porque los artículos usan definiciones distintas. | R1, R4, R3 |
| **Cantidad de agua de la disolución (concentración de cationes)**<br/>`molar_concentration` | mol/L | dissolve | El agua absorbe parte del calor de reacción: Varma et al. muestran que su cantidad influye a la vez en la temperatura de combustión y en la fase (Fe3O4 o Fe2O3 en el mismo sistema). Una disolución más diluida tarda además más en formar el gel. El volumen de agua se omite a menudo («dissolved in a minimum amount of water»). | R1 |
| **Modo de ignición (horno precalentado, placa calefactora, microondas, ignición local)**<br/>`heating_mode` |  | combust | La ignición en un horno precalentado (combustión en volumen, todo el gel a la vez) y sobre placa calefactora (frente autopropagado desde el fondo) no dan las mismas temperaturas máximas ni las mismas duraciones; el microondas calienta en toda la masa. Varma et al. describen estos modos; estudios comparativos indican superficies específicas claramente menores con microondas. El modo debe ser explícito. | R1, R3 |
| **Temperatura del horno o de la placa en la ignición**<br/>`temperature` | °C | combust | Normalmente de 300 a 600 °C: una temperatura más alta acelera la deshidratación y la ignición, y el producto permanece caliente más tiempo tras la combustión, lo que hace crecer los cristalitos y reduce la superficie. Hacen falta la consigna y, si es posible, el momento de introducción (horno ya caliente o calentamiento desde la temperatura ambiente). | R1, R6 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Oxidante adicional (nitrato de amonio): relación con el nitrato metálico**<br/>`molar_ratio_ammonium_nitrate_metal` | mol/mol | mix | El nitrato de amonio actúa como agente generador de gas y oxidante complementario: aumenta el volumen de gas y puede reducir el tamaño de los cristalitos o, al contrario, elevar la temperatura. Kang et al. obtienen un CeO2 de 7,9 nm con una relación nitrato de amonio/nitrato metálico de 4; Mimani y Patil lo añaden para que la glicina arda con el aluminio. Debe indicarse su cantidad. | R4, R6 |
| **pH de la disolución (ajustado con amoniaco en el caso de los citratos)**<br/>`ph` |  | adjust_ph | El pH condiciona la complejación de los cationes por el combustible (ácido cítrico desprotonado) y, con ello, la homogeneidad del gel; el amoniaco añadido cambia además el balance redox. Carlos et al. subrayan que la elección de un combustible ácido o básico sirve para regular el pH y la interacción con los cationes. | R5, R1 |
| **Formación del gel: temperatura y duración de la evaporación antes de la combustión**<br/>`temperature` | °C | evaporate | Una evaporación lenta a 80–100 °C forma un gel viscoso homogéneo; una evaporación rápida puede dejar cristalizar sales separadas o desencadenar una combustión parcial. El contenido de agua residual en el momento de la ignición modula la temperatura alcanzada. Estas condiciones suelen resumirse como «heated until a gel formed». | R1, R2 |
| **Régimen observado (con llama o sin llama, explosivo, duración de la combustión)**<br/>`combustion_mode` |  | combust | El régimen observado informa sobre la temperatura alcanzada: Mimani y Patil describen una combustión lenta sin llama con glicina y nitrato de amonio, y Chick et al. una combustión rápida con llama a 1100–1450 °C. Indicar el régimen y la duración permite al lector comprobar que ha reproducido la reacción y no una simple descomposición. | R6, R2 |
| **Temperatura máxima medida durante la combustión (termopar, pirómetro)**<br/>`combustion_temperature` | °C | combust | La temperatura real de la reacción, medida y no calculada, explica la cristalinidad, el tamaño de los cristalitos y el carbono residual; Mukasyan et al. y Varma et al. la miden con un termopar en el gel. Rara vez se indica, aunque la temperatura adiabática calculada suele sobrestimar la real a causa de las pérdidas. | R3, R1 |
| **Tamaño del lote (masa de precursores, volumen de disolución)**<br/>`mass` | g | combust | Las pérdidas relativas de calor disminuyen al crecer el lote: la temperatura alcanzada y, con ella, el tamaño de los cristalitos cambian con la escala. Chick et al. queman unos 40 mL de disolución cada vez y advierten contra cantidades mayores o confinadas. El tamaño del lote es además un dato de seguridad. | R2, R1 |
| **Recipiente (material, volumen, forma, tapado o no)**<br/>`reactor_type` |  | combust | El recipiente (vaso de acero inoxidable, crisol de porcelana o de alúmina, plato de Pyrex) fija las pérdidas térmicas, la proyección de la espuma y una posible contaminación; un recipiente demasiado pequeño rebosa y pierde producto. El desprendimiento de NOx y las proyecciones obligan a usar una campana extractora: es también un dato de seguridad. | R2, R6 |
| **Atmósfera de combustión (aire, inerte)**<br/>`atmosphere` |  | combust | En combustión pobre o estequiométrica al aire, el oxígeno exterior participa; en inerte o en medio rico pueden estabilizarse metales u óxidos reducidos. Varma et al. discuten el efecto del oxígeno del aire sobre el equilibrio; la atmósfera está implícita (aire) en casi todos los artículos. | R1 |
| **Carbono residual del producto bruto (análisis CHN, ATG)**<br/>`residual_carbon` | % en masa | collect | Una combustión rica en combustible deja carbono que colorea el polvo, falsea la composición y puede reducir el producto en la calcinación siguiente; Chick et al. comparan el carbono residual de las vías glicina-nitrato y citrato. Su medida permite decidir si hace falta una calcinación. | R2, R1 |
| **Molienda de la espuma tras la combustión (medio, duración)**<br/>`duration` | min | grind | La espuma friable casi siempre se muele en mortero; esta molienda cambia el tamaño de aglomerado medido y la superficie accesible, sin afectar a los cristalitos. Rara vez se describe más allá de «ground». | R6 |

## Resultados que registrar en el producto

- Masa de producto recuperada y rendimiento `yield` (g)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Revisión de referencia del método: termodinámica y cinética de las disoluciones reactivas, papel de φ y de la cantidad de agua en la temperatura y las fases (Fe2O3 o Fe3O4), modos de calentamiento (placa, horno precalentado), mecanismos. Sirve de base para la plantilla; no se ha encontrado ningún manual en acceso abierto.
- **R2**: Artículo fundacional del procedimiento glicina-nitrato: autoignición hacia 180 °C, llama a 1100–1450 °C, comparación con el citrato amorfo (homogeneidad, carbono residual, tamaño). Acceso gratuito indicado por la editorial («complimentary access»).
- **R3**: Modos de combustión (en volumen, autopropagada) y medida de los perfiles de temperatura en las disoluciones reactivas. DOI tomado de la bibliografía de un artículo en acceso abierto (PMC10446917).
- **R4**: Estudio sistemático del oxidante (nitrato de cerio, nitrato de amonio y cerio), del combustible (glicina, hidracina), de φ (0,5–3) y del nitrato de amonio sobre la temperatura, los gases, el tamaño de los cristalitos y la superficie.
- **R5**: Revisión de los parámetros críticos (tipo de combustible, relación φ según Jain et al. 1981, pH, combustión de películas delgadas); útil para la convención de cálculo de φ.
- **R6**: Protocolos nitrato-nitrato de amonio-glicina en un horno precalentado a 400 °C, combustión sin llama, papel del oxidante adicional para la alúmina, comparación glicina-urea en la superficie.

</details>
