<!-- langues --><p align="center"><a href="../../../en/grids/methods/impregnation.md">English</a> · <a href="../../../../grilles/methodes/impregnation.md">Français</a> · <b>Español</b></p>

# Impregnación y deposición-precipitación sobre soporte (catalizadores soportados)

`impregnation` · [Volver a las plantillas de método](README.md)

> Un soporte poroso absorbe una disolución de metal y después se seca y se trata para fijar la fase activa.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 17 esenciales, 8 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115(14), 6687-6718, 2015. | revisión | [DOI](https://doi.org/10.1021/cr500486u) | todavía no |
| R2 | de Jong K. P. (éd.), Synthesis of Solid Catalysts, Wiley-VCH, 2009. | libro de referencia | [DOI](https://doi.org/10.1002/9783527626854) | todavía no |
| R3 | Jiao L., Regalbuto J. R., The synthesis of highly dispersed noble and base metals on silica via strong electrostatic adsorption: I. Amorphous silica, Journal of Catalysis 260(2), 329-341, 2008. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.jcat.2008.09.022) | todavía no |
| R4 | Zhu X., Cho H.-R., Pasupong M., Regalbuto J. R., Charge-enhanced dry impregnation: a simple way to improve the preparation of supported metal catalysts, ACS Catalysis 3, 625-630, 2013. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/cs3008347) | todavía no |
| R5 | van Dillen A. J., Terörde R. J. A. M., Lensveld D. J., Geus J. W., de Jong K. P., Synthesis of supported catalysts by impregnation and drying using aqueous chelated metal complexes, Journal of Catalysis 216, 2003. | revisión | [enlace](https://www.sciencedirect.com/science/article/abs/pii/S0021951702001306) | todavía no |
| R6 | Regalbuto J. R., The many applications of electrostatic adsorption for the preparation of supported metal nanoparticles, Chemical Reviews, 2026. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.5c01067) | todavía no |

## Explicación

Una disolución de precursor metálico se pone en contacto con un soporte poroso (alúmina, sílice, titania, carbono, zeolita, óxidos): bien en un volumen igual al volumen de poros (impregnación a humedad incipiente o impregnación seca), bien con exceso de disolución (impregnación húmeda; adsorción electrostática fuerte cuando el pH se ajusta respecto al punto de carga cero), o bien con una precipitación controlada en la superficie del soporte mediante la elevación progresiva del pH (deposición-precipitación, por ejemplo por hidrólisis de la urea a 80 °C). El sólido se seca después, se calcina y a menudo se reduce en hidrógeno. La dispersión, el tamaño de las partículas y su distribución en el grano dependen de la interacción precursor-soporte y de la redistribución durante el secado.

**Qué cubre la plantilla.** Incluidos: impregnación a humedad incipiente, impregnación húmeda, coimpregnación e impregnación sucesiva, adsorción electrostática fuerte (SEA) e impregnación seca con carga reforzada (CEDI), deposición-precipitación con sosa o urea, impregnación con complejos quelados, así como el secado, la calcinación y la reducción que forman la fase activa. Excluidos: el intercambio iónico en una zeolita o arcilla, donde el precursor sustituye a cationes compensadores y el exceso se lava (ion_exchange); la coprecipitación conjunta del soporte y la fase activa (coprecipitation); el depósito de partículas preformadas (coloides) sobre un soporte, a describir en la ruta de síntesis de los coloides con un paso mix; la ALD sobre polvo (atomic_layer_deposition); la impregnación de una plantilla con un precursor para formar un material replicado (templating).

**Pasos habituales**: `dry`, luego `dissolve`, luego `adjust_ph`, luego `impregnate`, luego `age`, luego `filter`, luego `wash`, luego `calcine`, luego `reduce`, luego `collect`.

## Parámetros

### Esenciales (17)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Soporte: naturaleza, proveedor, superficie específica, forma (polvo, extrudido, esferas), granulometría**<br/>`substrate` |  | impregnate | La superficie específica, la química superficial (densidad de hidroxilos, punto de carga cero: aproximadamente 8 para la alúmina, 6 para la titania, 2 a 4 para la sílice), la porosidad y la forma del soporte fijan la interacción con el precursor y la dispersión del metal; en un grano de soporte milimétrico, la difusión en los poros crea perfiles en cáscara de huevo o uniformes. El nombre genérico («γ-Al2O3») sin proveedor ni superficie no basta para reproducir. | R1, R2 |
| **Volumen de poros del soporte (medido, o volumen de agua absorbido a humedad incipiente)**<br/>`support_pore_volume` | mL/g | impregnate | En la impregnación a humedad incipiente, el volumen de disolución es igual al volumen de poros del soporte, y la concentración de la disolución se calcula para alcanzar la carga deseada: sin el volumen de poros no pueden recalcularse ni la concentración ni la carga. A menudo se mide por absorción de agua hasta que aparece humedad superficial, y rara vez se comunica. | R1, R2 |
| **Precursor metálico: sal o complejo (nitrato, cloruro, amina, acetilacetonato, quelato), pureza**<br/>`precursor_identity` |  | dissolve | La carga del complejo (aniónico como [PtCl6]2- o catiónico como [Pt(NH3)4]2+) decide si se adsorbe en una superficie protonada o desprotonada; los ligandos fijan la descomposición en la calcinación y a veces dejan residuos (cloruros que envenenan o sinterizan el oro). Los complejos quelados (citrato, EDTA) aumentan la viscosidad durante el secado y limitan la redistribución, lo que mejora la uniformidad y la dispersión. | R3, R5, R1 |
| **Carga nominal de metal (masa de metal / masa de catalizador o de soporte)**<br/>`mass_ratio` | % en masa | impregnate | La carga fija, con la superficie del soporte, la densidad de partículas y su tamaño tras el tratamiento térmico; por encima de la capacidad de adsorción del soporte, el exceso de precursor precipita en el secado en forma de partículas grandes. Precisar si el porcentaje se refiere al soporte o al catalizador final, algo que los artículos dejan a menudo ambiguo. | R1, R3 |
| **Concentración de la disolución de impregnación**<br/>`molar_concentration` | mol/L | impregnate | A humedad incipiente, la concentración viene impuesta por la carga deseada y el volumen de poros; en la impregnación húmeda y la adsorción electrostática, fija la cantidad adsorbida según la isoterma de adsorción y la fuerza iónica, que a su vez apantalla la interacción electrostática. Una concentración demasiado alta reduce la adsorción y favorece la precipitación en el secado. | R1, R3 |
| **Relación volumen de disolución / volumen de poros (impregnación seca o húmeda), o relación líquido/sólido**<br/>`pore_volume_ratio` | sin unidad | impregnate | Esta relación distingue la impregnación a humedad incipiente (relación 1) de la impregnación húmeda en exceso; en el segundo caso, la superficie de soporte por volumen de disolución (a menudo expresada en m2/L) fija el pH final y la cantidad adsorbida. Los artículos escriben a menudo «impregnado» sin decir cuál de los dos métodos se emplea. | R1, R3, R4 |
| **pH inicial y final de la suspensión, respecto al punto de carga cero del soporte**<br/>`ph` | sin unidad | adjust_ph | Por debajo del punto de carga cero, la superficie está protonada y es positiva; por encima, está desprotonada y es negativa: un precursor aniónico se adsorbe fuertemente a pH bajo y un precursor catiónico a pH alto, lo que tras la reducción da partículas de menos de 2 nm con una distribución estrecha. Sin ajuste, el pH de una impregnación húmeda deriva hacia el punto de carga cero, donde ninguna interacción retiene el precursor. El pH cambia además la hidrólisis de los metales de transición, que pueden precipitar como hidróxidos. | R3, R6, R1 |
| **Orden de impregnación de los metales (coimpregnación o impregnaciones sucesivas con tratamientos intermedios)**<br/>`addition_order` |  | impregnate | Para un catalizador bimetálico o promovido, la impregnación simultánea y la sucesiva (con secado o calcinación entre ambas) dan grados de aleación y de contacto distintos; la selectividad de depósito sobre un soporte compuesto depende también del orden. Precisar los tratamientos entre dos impregnaciones. | R6, R1 |
| **Agente precipitante de la deposición-precipitación (urea, NaOH, NH3) y su concentración**<br/>`precipitant_agent` |  | impregnate | En la deposición-precipitación, la urea se hidroliza lentamente a 80 °C y eleva el pH de forma homogénea en toda la suspensión, lo que deposita todo el metal presente en disolución (hasta un 8 % en masa de oro sobre TiO2 en partículas de 2 a 3 nm); la sosa, a pH fijado hacia 8, solo deposita una parte del oro (como máximo un 3 % aproximadamente). La elección del agente cambia, pues, la carga y el mecanismo de depósito. | R1 |
| **Temperatura de la impregnación o de la deposición-precipitación**<br/>`temperature` | °C | impregnate | En la deposición-precipitación con urea, la temperatura (a menudo de 80 a 90 °C) fija la velocidad de hidrólisis y, por tanto, la subida del pH; en la impregnación, actúa sobre la solubilidad y la adsorción. A temperatura ambiente, la urea no reacciona: la temperatura es entonces un parámetro de método, no un detalle. | R1 |
| **Duración de la deposición-precipitación**<br/>`duration` | h | impregnate | En la deposición-precipitación con urea, la duración fija el pH final alcanzado y la fracción de metal depositada, e influye en el tamaño de las partículas de oro tras la calcinación (fragmentación del precipitado durante la subida del pH). Debe darse con la temperatura. | R1 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | Durante el secado, la disolución migra por capilaridad hacia el exterior de los granos y el precursor precipita donde se evapora el disolvente: un secado rápido a alta temperatura da distribuciones en cáscara de huevo y agregados, mientras que un secado lento o una disolución viscosa (quelatos) limita esta redistribución. El secado es la etapa más subestimada de los catalizadores impregnados. | R1, R5 |
| **Modo de secado (estufa estática, vacío, flujo de gas, liofilización, rotavapor)**<br/>`drying_mode` |  | dry | El modo de secado fija la velocidad de evaporación y la existencia de un flujo capilar hacia el exterior; la liofilización suprime la migración por capilaridad y el secado bajo flujo de gas acelera la evaporación de forma homogénea. Dos catalizadores idénticos secados de forma distinta pueden tener tamaños de partícula y distribuciones muy diferentes. | R1 |
| **Temperatura de calcinación**<br/>`temperature` | °C | calcine | La calcinación descompone el precursor en óxido y fija su interacción con el soporte: demasiado baja, la descomposición es incompleta; demasiado alta, sinterización y formación de fases mixtas poco reducibles (aluminatos de cobalto o de níquel). Los nitratos se descomponen con desprendimiento de NOx y agua, que puede favorecer la aglomeración. | R1, R2 |
| **Atmósfera de calcinación (aire estático, flujo de aire, N2, NO/N2) y caudal**<br/>`atmosphere` |  | calcine | La descomposición de los nitratos en aire estático concentra localmente el agua y los NOx y favorece cristalitos grandes, mientras que un flujo de gas los evacua; se han usado atmósferas como NO diluido para obtener óxidos más dispersos. Se cita en menos de un tercio de las calcinaciones de las extracciones v2. | R1 |
| **Temperatura de reducción con gas**<br/>`temperature` | °C | reduce | La reducción en hidrógeno transforma el óxido o el precursor en metal; su temperatura fija el grado de reducción (las fases con fuerte interacción con el soporte se reducen más arriba) y el tamaño de las partículas por sinterización. A menudo se precisa, pero no siempre se distingue de una reducción in situ justo antes del ensayo catalítico. | R1, R3 |
| **Gas reductor: composición (H2 puro, H2/Ar al x %), caudal**<br/>`atmosphere` |  | reduce | La presión parcial de hidrógeno y la evacuación del agua formada fijan la cinética de reducción y la sinterización hidrotermal: una reducción en H2 puro a alto caudal y una reducción en H2 diluido en lecho estático no dan las mismas partículas. El caudal referido a la masa de catalizador es el dato transferible. | R1, R2 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Pretratamiento del soporte (secado, calcinación, lavado ácido) antes de la impregnación**<br/>`support_pretreatment` |  | dry | El secado o la calcinación previos del soporte fijan la cantidad de agua adsorbida (que falsea el volumen de impregnación) y la densidad de hidroxilos superficiales (que fija los sitios de adsorción); un lavado ácido de los carbones cambia su punto de carga cero. Este pretratamiento rara vez se describe. | R1, R6 |
| **Modo de puesta en contacto (gota a gota sobre polvo agitado, inmersión, nebulización)**<br/>`addition_mode` |  | impregnate | A humedad incipiente, la adición gota a gota amasando el polvo reparte uniformemente la disolución; una adición rápida satura una parte de los granos y deja secos los demás. En los extrudidos, la inmersión y la nebulización no dan los mismos perfiles radiales. | R2 |
| **Duración del contacto o de la maduración antes del secado**<br/>`duration` | h | age | La duración del contacto da tiempo al precursor para difundir en los poros y alcanzar el equilibrio de adsorción; un secado inmediato congela un perfil no uniforme. En la adsorción electrostática, una hora suele bastar para alcanzar el equilibrio. | R1, R3 |
| **Lavado tras el depósito (disolvente, número de ciclos, control de cloruros)**<br/>`wash_solvent` |  | wash | En la impregnación húmeda y la deposición-precipitación, el lavado retira el precursor no adsorbido y los contraiones; para el oro, los cloruros residuales favorecen la sinterización y disminuyen la actividad. Un lavado excesivo puede además desorber parte del metal. En la impregnación a humedad incipiente normalmente no hay lavado, y conviene decirlo. | R1, R4 |
| **Duración del secado**<br/>`duration` | h | dry | La duración garantiza la eliminación del agua libre antes de la calcinación; un sólido todavía húmedo calcinado rápidamente sufre hidrólisis y sinterización por vapor. Acompaña a la temperatura de secado. | R1 |
| **Velocidad de rampa de la calcinación**<br/>`heating_rate` | °C/min | calcine | Una rampa lenta permite que el precursor se descomponga progresivamente y evacue los gases, con menos redistribución y sinterización; una rampa rápida puede fundir los nitratos hidratados en los poros. Se cita en aproximadamente la mitad de las calcinaciones de las extracciones v2. | R1 |
| **Duración de la reducción**<br/>`duration` | h | reduce | La duración de la meseta completa la reducción de las fases difíciles y hace crecer las partículas por sinterización; acompaña a la temperatura y la rampa. | R1 |
| **Velocidad de rampa de la reducción**<br/>`heating_rate` | °C/min | reduce | Una rampa lenta limita la presión parcial de agua formada localmente, que acelera la sinterización; rara vez se indica aunque cambia el tamaño de las partículas finales. | R1 |

## Resultados que registrar en el producto

- Carga real de metal medida (ICP, XRF) y rendimiento de depósito `actual_metal_loading` (% en masa)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Revisión de fondo de los métodos de preparación de catalizadores soportados: deposición-precipitación (oro: urea frente a NaOH), impregnación a humedad incipiente y húmeda, punto de carga cero de los soportes, adsorción, efectos del secado y la calcinación sobre la distribución y el tamaño de las partículas (versión de repositorio en acceso abierto en Utrecht).
- **R2**: Obra de referencia sobre la preparación de catalizadores sólidos (soportes, impregnación, secado, tratamientos térmicos); DOI tomado de una lista de referencias consultada, contenido detallado no consultado.
- **R3**: Compara la adsorción electrostática fuerte y la impregnación a humedad incipiente para Pd, Cu, Co, Ru y Ni sobre sílice: interacción fuerte al pH adecuado y alta dispersión tras la reducción; recuerda que el pH de una impregnación húmeda no ajustada deriva hacia el punto de carga cero.
- **R4**: Muestra que ajustando el pH de la disolución de impregnación a humedad incipiente se induce la interacción electrostática y se mejora mucho la dispersión respecto a la impregnación seca clásica.
- **R5**: Revisión de la impregnación con complejos quelados: el fuerte aumento de viscosidad en el secado impide la redistribución de la disolución y da una fase activa dispersa y uniformemente repartida. DOI no mostrado en la página consultada.
- **R6**: Revisión de 50 años de adsorción electrostática: principio (protonación y desprotonación de los hidroxilos en torno al punto de carga cero), partículas de menos de 2 nm, catalizadores de átomos aislados, bimetálicos, depósito selectivo sobre soportes compuestos, extensión a la impregnación a humedad incipiente y a soportes conformados, límites y resolución de problemas. DOI tomado de la dirección de la página.

</details>
