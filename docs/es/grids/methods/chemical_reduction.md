<!-- langues --><p align="center"><a href="../../../en/grids/methods/chemical_reduction.md">English</a> · <a href="../../../../grilles/methodes/chemical_reduction.md">Français</a> · <b>Español</b></p>

# Reducción química en disolución (nanopartículas metálicas)

`chemical_reduction` · [Volver a las plantillas de método](README.md)

> Un reductor transforma una sal metálica en nanopartículas de metal, con un estabilizante que limita su tamaño.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 13 recomendados |
| **Fuentes** | 10, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | J. Turkevich, P. C. Stevenson, J. Hillier, A study of the nucleation and growth processes in the synthesis of colloidal gold, Discussions of the Faraday Society 11, 55–75, 1951. | artículo fundacional | [DOI](https://doi.org/10.1039/DF9511100055) | todavía no |
| R2 | G. Frens, Controlled nucleation for the regulation of the particle size in monodisperse gold suspensions, Nature Physical Science 241, 20–22, 1973. | artículo fundacional | [DOI](https://doi.org/10.1038/physci241020a0) | todavía no |
| R3 | M. Brust, M. Walker, D. Bethell, D. J. Schiffrin, R. Whyman, Synthesis of thiol-derivatised gold nanoparticles in a two-phase liquid–liquid system, Journal of the Chemical Society, Chemical Communications, 801–802, 1994. | artículo fundacional | [DOI](https://doi.org/10.1039/C39940000801) | todavía no |
| R4 | J. Kimling, M. Maier, B. Okenve, V. Kotaidis, H. Ballot, A. Plech, Turkevich method for gold nanoparticle synthesis revisited, The Journal of Physical Chemistry B 110(32), 15700–15707, 2006. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/jp061667w) | todavía no |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | revisión | [DOI](https://doi.org/10.1002/anie.200802248) | todavía no |
| R6 | F. Fiévet, S. Ammar-Merah, R. Brayner, F. Chau, M. Giraud, F. Mammeri, J. Peron, J.-Y. Piquemal, L. Sicard, G. Viau, The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | revisión | [DOI](https://doi.org/10.1039/C7CS00777A) | todavía no |
| R7 | J. Polte, Fundamental growth principles of colloidal metal nanoparticles – a new perspective, CrystEngComm 17, 6809–6830, 2015. | revisión | [DOI](https://doi.org/10.1039/C5CE01014D) | todavía no |
| R8 | N. G. Bastús, J. Comenge, V. Puntes, Kinetically controlled seeded growth synthesis of citrate-stabilized gold nanoparticles of up to 200 nm: size focusing versus Ostwald ripening, Langmuir 27(17), 11098–11105, 2011. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/la201938u) | todavía no |
| R9 | Y. Sun, Y. Xia, Shape-controlled synthesis of gold and silver nanoparticles, Science 298(5601), 2176, 2002. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1126/science.1077229) | todavía no |
| R10 | J. S. Correa et al., Are we facing a reproducibility crises in materials synthesis? A systematic review of Turkevich AuNP synthesis and CVD MoS2 growth, prépublication arXiv:2607.14849, 2026. | revisión | [enlace](https://arxiv.org/abs/2607.14849) | todavía no |

## Explicación

Reducción de una sal o un complejo metálico (Au, Ag, Pt, Pd, Cu, Ni, aleaciones) en disolución por un reductor químico (citrato, borohidruro, ascorbato, hidracina, poliol, amina) en presencia de un estabilizante que limita el crecimiento y la agregación. El tamaño y la forma resultan de la relación entre la velocidad de reducción y la de crecimiento, de la adsorción selectiva del estabilizante sobre ciertas caras y de la estabilidad coloidal de los núcleos. Métodos tipo: Turkevich-Frens (citrato, agua en ebullición), Brust-Schiffrin (NaBH4, bifásico agua-tolueno, tiol), poliol (etilenglicol caliente, PVP), crecimiento sobre semillas; de 0 °C a unos 200 °C, presión atmosférica.

**Lo que cubre la plantilla.** Incluido: reducción en fase acuosa, orgánica o bifásica, proceso poliol en recipiente abierto, crecimiento sobre semillas (seeded growth) y depósito de nanopartículas metálicas sobre un soporte por reducción in situ. Excluido: reductor de origen biológico, extracto de planta o de microorganismo (green_synthesis), reducción en autoclave cerrado (solvothermal), descomposición térmica de carbonilos o de organometálicos (thermal_decomposition), inyección en caliente de nanocristales (hot_injection), reducción del óxido de grafeno sola (graphite_oxidation o post_synthetic_modification), reducción bajo gas a alta temperatura (thermal_treatment). La reducción con ultrasonidos se asocia a sonochemical.

**Pasos habituales**: `dissolve`, luego `heat`, luego `add`, luego `react`, luego `cool`, luego `centrifuge`, luego `wash`, luego `disperse`, luego `store`.

## Parámetros

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursor metálico (HAuCl4·3H2O, AgNO3, H2PtCl6, K2PdCl4…)**<br/>`precursor_identity` |  | dissolve | El potencial de reducción y la cinética dependen del complejo de partida: AuCl4⁻ se hidroliza a AuCl3(OH)⁻ y a especies menos reactivas al subir el pH, los cloruros de paladio y de platino se reducen mucho más lentamente que AgNO3. El contraión (Cl⁻, NO3⁻) se adsorbe en ciertas caras e interviene en el control de la forma (ataque oxidativo por Cl⁻/O2 en poliol). La hidratación del HAuCl4 (higroscópico) falsea la masa pesada si no se indica. | R5, R6 |
| **Concentración del precursor metálico**<br/>`molar_concentration` | mmol/L | dissolve | La concentración de metal fija el número de núcleos y la cantidad disponible para el crecimiento: en el método del citrato, los protocolos clásicos trabajan en torno a 0,25 mmol/L de HAuCl4, y aumentarla sin cambiar lo demás da partículas más grandes o polidispersas. En el crecimiento sobre semillas, es la relación precursor/semillas la que fija el tamaño final. A menudo se indica como masa y volumen por separado. | R2, R4, R8 |
| **Disolvente o sistema de fases (agua, poliol, agua-tolueno)**<br/>`solvent` |  | dissolve | El disolvente puede ser él mismo el reductor (etilenglicol, que se oxida a glicolaldehído en caliente) y fija la temperatura máxima; en Brust-Schiffrin, la reducción tiene lugar en la interfase de un sistema bifásico y las partículas acaban en la fase orgánica. La calidad del agua (ultrapura, resistividad) importa para el oro y la plata. El tipo de agua se omite a menudo. | R3, R6 |
| **Reductor (naturaleza)**<br/>`reducing_agent` |  | add | Un reductor fuerte (NaBH4) da una nucleación rápida y partículas pequeñas de 1–5 nm; un reductor débil (citrato, ascorbato a pH ácido, poliol), un crecimiento más lento y tamaños de 10 a 100 nm o formas controladas. El citrato es a la vez reductor, estabilizante y tampón de pH en el método de Turkevich. La naturaleza del reductor se indica casi siempre. | R1, R5, R7 |
| **Relación molar reductor / metal**<br/>`molar_ratio_reducer_metal` | mol/mol | add | En el método del citrato, variar la relación citrato/oro es la palanca histórica del control de tamaño (de unos 15 a 150 nm), con partículas más polidispersas a relaciones bajas; un estudio sistemático cartografió este intervalo de 9 a 120 nm. Con NaBH4 se necesita un exceso porque el borohidruro se hidroliza en agua. Esta relación se puede calcular si se indican las dos cantidades. | R2, R4 |
| **Estabilizante o agente de forma (citrato, PVP, tiol, CTAB, oleilamina)**<br/>`capping_agent` |  | add | El estabilizante impide la agregación y, por adsorción selectiva en ciertas caras, orienta la forma (PVP en las caras {100} de la plata, CTAB para las varillas de oro). Permanece en la superficie del producto y condiciona la dispersabilidad, la actividad catalítica y la toxicidad. En un polímero, la masa molar forma parte de su identidad. | R3, R5, R9 |
| **Relación molar estabilizante / metal**<br/>`molar_ratio_capping_metal` | mol/mol | add | En el proceso poliol, la relación PVP/AgNO3 decide entre cubos, hilos y partículas multimacladas; en Brust-Schiffrin, la relación tiol/oro fija el tamaño (más tiol, partículas más pequeñas). En un polímero, la relación se expresa en unidades repetitivas, lo que hay que precisar. | R3, R9, R6 |
| **Orden de adición (reductor sobre la sal caliente, o al revés)**<br/>`addition_order` |  | add | Añadir el oro al citrato en ebullición (método llamado inverso) en lugar del citrato al oro cambia el pH que encuentra el oro en el momento de la nucleación y, según los trabajos que lo emplean, el tamaño y la polidispersidad; del mismo modo, en poliol, el orden de adición del PVP y de la sal metálica cambia la nucleación. El orden queda a menudo implícito. | R4, R7 |
| **Modo de adición (de una vez, rápida, gota a gota, bomba de jeringa)**<br/>`addition_mode` |  | add | Una adición rápida de una sola vez separa la nucleación del crecimiento y da una distribución estrecha; una adición lenta del precursor (bomba de jeringa en poliol) mantiene una concentración baja y favorece el crecimiento anisótropo (hilos, cubos). El modo suele ser cualitativo («rapidly»); el caudal en cifras es raro. | R5, R6 |
| **pH del medio de reducción**<br/>`ph` |  | react | El pH cambia la especiación del oro (AuCl4⁻ reactivo a pH ácido, complejos hidroxilados menos reactivos por encima de pH 6–7), el poder reductor del ascorbato y del citrato, y la carga de las partículas. En el método del citrato, lo fija la cantidad de citrato y explica parte del efecto de la relación citrato/oro; en el crecimiento sobre semillas, se ajusta para evitar la nucleación secundaria. Rara vez se mide. | R8, R4, R7 |
| **Temperatura de reducción**<br/>`temperature` | °C | react | La temperatura fija la velocidad de reducción: el método del citrato exige la ebullición (unos 100 °C), el proceso poliol 140–200 °C, la reducción con NaBH4 se hace a menudo a 0 °C o a temperatura ambiente. Unos grados menos cambian el número de núcleos y el tamaño. Rara vez se precisa cómo se mide (en el líquido o consigna de la placa). | R1, R4, R6 |
| **Duración de la reacción tras la adición**<br/>`duration` | min | react | La reducción y el crecimiento continúan tras el cambio de color; parar demasiado pronto deja precursor, un calentamiento prolongado hace madurar o agregar las partículas y, en poliol, transforma los núcleos multimaclados. Los artículos a veces dan solo el criterio visual («hasta color rojo vino»), que se anota tal cual. | R1, R6 |

### Recomendados (13)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Limpieza del material de vidrio (agua regia, piraña, aclarado)**<br/>`glassware_cleaning` |  | dissolve | Las trazas metálicas u orgánicas en el vidrio actúan como semillas heterogéneas y cambian el tamaño y la polidispersidad de los coloides de oro y plata; los protocolos de referencia lavan con agua regia y después con agua ultrapura. La variabilidad entre lotes del método de Turkevich se atribuye en parte a estos factores no controlados. Rara vez se describe en los artículos. | R4, R10 |
| **Pureza, proveedor y lote de los reactivos**<br/>`reagent_purity` | % | dissolve | Las impurezas en trazas cambian la forma: iones yoduro o plata en el tensioactivo o trazas de hierro en el etilenglicol modifican el crecimiento anisótropo; la calidad del PVP (masa molar) y la antigüedad del etilenglicol cambian la cinética del proceso poliol. El proveedor se indica a menudo sin el grado ni la masa molar del polímero. | R5, R6 |
| **Preparación de la disolución de reductor (reciente, helada, concentración, antigüedad)**<br/>`reducer_solution_preparation` |  | add | El NaBH4 se descompone en agua en pocos minutos a temperatura ambiente; los protocolos imponen una disolución reciente y helada, sin lo cual se desconoce la cantidad de reductor activo. El ascorbato se oxida al aire, el citrato en disolución puede estar contaminado. Esta información aparece a menudo en forma de adjetivo («freshly prepared, ice-cold») y debe anotarse. | R3, R5 |
| **Agente de transferencia de fase (TOAB) y cantidad**<br/>`phase_transfer_agent` |  | add | En el método de Brust-Schiffrin, el bromuro de tetraoctilamonio transfiere AuCl4⁻ al tolueno antes de la reducción; su cantidad y su purificación posterior cambian el tamaño y la pureza (queda parcialmente adsorbido). No aplicable a las vías monofásicas; esencial en las vías bifásicas. | R3 |
| **Crecimiento sobre semillas: naturaleza, cantidad y antigüedad de las semillas**<br/>`seed_to_precursor_ratio` | mol/mol | add | En el crecimiento sobre semillas, la relación precursor/semillas fija el tamaño final y la antigüedad de la disolución de semillas (de minutos a horas) cambia su reactividad; la temperatura, la relación y el pH se ajustan para evitar una nucleación secundaria. No aplicable en síntesis en una etapa; esencial en el crecimiento sobre semillas. | R8, R5 |
| **Velocidad de adición**<br/>`addition_rate` | mL/min | add | En el proceso poliol, el caudal de inyección de la sal y del estabilizante fija la concentración instantánea de átomos y por tanto el modo de crecimiento; en el crecimiento sobre semillas, evita la nucleación secundaria. Solo se indica cuando se usa una bomba de jeringa. | R5, R8 |
| **Calentamiento y precalentamiento del medio (rampa, duración del precalentamiento del poliol)**<br/>`heating_rate` | °C/min | heat | En el proceso poliol, la duración del precalentamiento del etilenglicol antes de la adición fija la cantidad de glicolaldehído formado, y por tanto el poder reductor; el gradiente local de temperatura y el modo de calentamiento (baño de aceite, placa, manta) explican parte de la variabilidad del método del citrato. Casi nunca se indica. | R6, R4 |
| **Velocidad de agitación**<br/>`stirring_speed` | rpm | react | La eficacia de la mezcla en el momento de añadir el reductor crea o no gradientes locales de concentración; se cita entre las causas de variabilidad del método de Turkevich. En un sistema bifásico, la agitación fija la superficie de intercambio entre fases. Valor a menudo ausente. | R4, R3 |
| **Atmósfera (aire, N2, Ar) y exposición a la luz**<br/>`atmosphere` |  | react | El oxígeno disuelto, con los cloruros, ataca los núcleos maclados en el proceso poliol y cambia la forma; el cobre y el níquel metálicos se oxidan al aire durante la síntesis y el lavado. Las sales y los coloides de plata son fotosensibles: a veces se requiere trabajar protegido de la luz. Rara vez se precisa cuando la reacción se hace al aire. | R5, R6 |
| **Parada de la reacción (enfriamiento al aire, baño de hielo)**<br/>`cooling` |  | cool | Un enfriamiento rápido fija el tamaño y la forma, un enfriamiento lento prolonga el crecimiento y la maduración; en poliol, el temple en un baño frío sirve para detener el crecimiento anisótropo en una fase dada. Se cita a menudo («dejado enfriar»), sin velocidad. | R6 |
| **Purificación: velocidad (o aceleración) y duración de la centrifugación**<br/>`centrifuge_speed` | rpm | centrifuge | La centrifugación clasifica por tamaño y por forma (de hecho sirve para separar hilos y partículas en poliol) y retira el exceso de estabilizante; demasiado fuerte, agrega de forma irreversible las partículas mal estabilizadas. La aceleración en g es más transferible que la velocidad en rpm, que depende del rotor. | R6, R9 |
| **Disolvente y número de lavados**<br/>`wash_solvent` |  | wash | El lavado retira el reductor y el estabilizante en exceso (PVP, CTAB, TOAB), que cambian la actividad superficial, la toxicidad y los espectros; un lavado excesivo desestabiliza el coloide. En el proceso poliol, la acetona o el etanol precipitan las partículas recubiertas de PVP. El número de lavados falta a menudo. | R3, R6 |
| **Conservación del coloide (temperatura, luz, tiempo antes del uso)**<br/>`storage_conditions` |  | store | Los coloides de plata y cobre se oxidan y se agregan durante el almacenamiento, los de oro estabilizados con citrato evolucionan lentamente; la conservación a 4 °C y en la oscuridad y la antigüedad en el momento de las medidas condicionan las propiedades comunicadas. Rara vez se indica. | R7 |

## Resultados que registrar en el producto

- Rendimiento o conversión del precursor, concentración final del coloide `yield` (%)

<details>
<summary>Lo que aporta cada fuente (10)</summary>

- **R1**: Artículo fundacional sobre la reducción de HAuCl4 con citrato en agua en ebullición; estudio de la nucleación y el crecimiento por microscopía electrónica.
- **R2**: Muestra que la relación citrato/oro regula el número de núcleos y por tanto el tamaño de los coloides de oro; base del parámetro relación reductor/metal.
- **R3**: Método bifásico agua-tolueno (transferencia de fase, NaBH4, tiol) que da partículas de oro de 1–3 nm; fuente para el agente de transferencia de fase, la relación tiol/oro y el disolvente.
- **R4**: Cartografía el espacio de condiciones de la reducción con citrato y ascorbato (tamaños de 9 a 120 nm); citado por la variabilidad ligada a los gradientes de temperatura y a la eficacia de la mezcla.
- **R5**: Revisión de referencia sobre la nucleación, el crecimiento y el control de forma de los nanocristales metálicos: precursor, reductor, estabilizante, cinética, ataque oxidativo, impurezas. Fondo de la plantilla.
- **R6**: Revisión completa del proceso poliol por el equipo que lo creó: papel del poliol reductor, de la temperatura, del estabilizante, de la adición, del oxígeno y de los iones; fuente para los parámetros propios del poliol.
- **R7**: Revisión en acceso abierto (CC BY) que explica el tamaño final por la estabilidad coloidal de los núcleos más que por la nucleación: justifica la atención al pH, al reductor y al estabilizante.
- **R8**: Crecimiento sobre semillas hasta 200 nm: la temperatura, la relación precursor/semillas y el pH se ajustan para impedir la nucleación secundaria. Fuente para el crecimiento sobre semillas y el pH.
- **R9**: Nanocubos de plata por el proceso poliol (etilenglicol, PVP); la relación molar PVP/AgNO3 controla la forma y el tamaño.
- **R10**: Revisión sistemática de la reproducibilidad del método de Turkevich: pocos artículos evalúan la reproducibilidad de la propia síntesis. Preprint sin revisión por pares; lista completa de autores no vista.

</details>
