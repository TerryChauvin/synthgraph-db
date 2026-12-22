<!-- langues --><p align="center"><a href="../../../en/grids/methods/sonochemical.md">English</a> · <a href="../../../../grilles/methodes/sonochemical.md">Français</a> · <b>Español</b></p>

# Síntesis sonoquímica

`sonochemical` · [Volver a las plantillas de método](README.md)

> Unos ultrasonidos potentes crean burbujas que implosionan y desencadenan la reacción.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 10 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | K. S. Suslick, Sonochemistry, Science 247(4949), 1439–1445, 1990. | artículo fundacional | [DOI](https://doi.org/10.1126/science.247.4949.1439) | todavía no |
| R2 | J. H. Bang, K. S. Suslick, Applications of ultrasound to the synthesis of nanostructured materials, Advanced Materials 22(10), 1039–1059, 2010. | revisión | [DOI](https://doi.org/10.1002/adma.200904093) | todavía no |
| R3 | T. J. Mason, J. P. Lorimer, D. M. Bates, Quantifying sonochemistry: casting some light on a 'black art', Ultrasonics 30(1), 40–42, 1992. | artículo sobre el efecto de un parámetro | sin enlace | todavía no |
| R4 | S. Koda, T. Kimura, T. Kondo, H. Mitome, A standard method to calibrate sonochemical efficiency of an individual reaction system, Ultrasonics Sonochemistry 10(3), 2003. | recomendación | [DOI](https://doi.org/10.1016/S1350-4177(03)00084-1) | todavía no |
| R5 | M. Plattes, C. Köhler, T. Gallé, Disequilibrium calorimetry for determination of ultrasonic power in sonochemistry, MethodsX, 2017. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.mex.2017.08.003) | todavía no |

## Explicación

Síntesis en disolución bajo ultrasonidos de potencia (de unos 20 kHz a 1 MHz): la cavitación acústica, es decir, el crecimiento y posterior implosión de burbujas, crea puntos calientes transitorios de varios miles de kelvin y cientos de bares, radicales (H·, OH· en agua), microchorros y ondas de choque. Estos efectos reducen u oxidan sales, descomponen precursores volátiles, aceleran la hidrólisis y la precipitación y dispersan las partículas. Productos: metales, óxidos, sulfuros, carburos amorfos o nanocristalinos, compuestos (composites); la temperatura global del líquido se mantiene en general entre 0 y 80 °C.

**Qué cubre la plantilla.** Incluido: síntesis en las que la sonicación es el motor de la reacción o de la precipitación (sonotrodo o sonda, baño de alta potencia, reactor de placa), incluidas la reducción sonoquímica de sales y la descomposición de carbonilos. Excluido: sonicación de simple dispersión, mezcla o lavado en otra ruta (acción sonicate de esa ruta, no este método), exfoliación de materiales laminares por ultrasonidos (exfoliation), pulverización ultrasónica seguida de pirólisis (spray_pyrolysis), electroquímica bajo ultrasonidos (electrochemical_synthesis con sonochemical como segundo método). Si los ultrasonidos acompañan a una precipitación o una reducción, asignar ambos métodos y aplicar ambas plantillas.

**Etapas habituales**: `dissolve`, después `degas`, después `add`, después `sonicate`, después `age`, después `centrifuge`, después `wash`, después `dry`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursores (naturaleza, hidratación, pureza)**<br/>`precursor_identity` |  | dissolve | La sonoquímica distingue los precursores volátiles, que entran en la burbuja y se descomponen allí en fase gaseosa (carbonilos metálicos, que dan productos amorfos), de las sales no volátiles, que reaccionan en la interfase o en disolución con los radicales: el precursor determina, por tanto, el lugar de la reacción y el producto. El precursor casi siempre se indica. | R1, R2 |
| **Concentración de los precursores**<br/>`molar_concentration` | mol/L | dissolve | La concentración fija la cantidad de precursor disponible por burbuja y la velocidad de nucleación; un soluto concentrado cambia además la tensión superficial y la viscosidad y, por tanto, la cavitación. Se combina con la potencia por unidad de volumen para comparar dos protocolos. | R2 |
| **Disolvente (naturaleza, presión de vapor, viscosidad)**<br/>`solvent` |  | dissolve | Un disolvente con alta presión de vapor llena la burbuja de vapor, que amortigua la implosión y rebaja la temperatura del punto caliente; los disolventes poco volátiles (decano, aceites) dan condiciones más extremas. El agua produce H· y OH·, los alcoholes radicales reductores secundarios. El disolvente suele indicarse; su estado (desgasificado o no), rara vez. | R1, R2, R3 |
| **Gas disuelto o de barrido (Ar, N2, aire, H2) y pretratamiento**<br/>`atmosphere` |  | degas | El gas disuelto entra en la burbuja: un gas monoatómico de baja conductividad térmica (argón) da un punto caliente más caliente que el aire o el nitrógeno, y el oxígeno oxida los productos o atrapa los radicales. El burbujeo antes y durante la sonicación forma, pues, parte de la receta. A menudo se omite cuando el autor trabaja al aire. | R1, R3 |
| **Dispositivo ultrasónico (sonotrodo o sonda sumergida, baño, reactor), modelo**<br/>`ultrasound_device` |  | sonicate | Un sonotrodo sumergido concentra una intensidad elevada cerca de su extremo, mientras que un baño reparte una potencia baja y desigual según la posición del recipiente: a igual potencia nominal, la potencia realmente transmitida difiere en un orden de magnitud. El modelo y el tipo se indican a menudo; la posición del recipiente en un baño, casi nunca. | R3, R2 |
| **Frecuencia ultrasónica**<br/>`frequency` | kHz | sonicate | La frecuencia fija el tamaño de resonancia de las burbujas y el rendimiento sonoquímico: la eficiencia medida por dosimetría de yoduro depende de la frecuencia, pero poco de la geometría de la celda y del instrumento. Los sonotrodos trabajan en torno a 20 kHz y los reactores de placa de 200 kHz a 1 MHz. La frecuencia falta a menudo en el caso de los baños. | R4, R1 |
| **Potencia acústica transmitida (medida por calorimetría) o intensidad**<br/>`acoustic_power` | W | sonicate | La potencia eléctrica indicada o un porcentaje de amplitud no dicen qué energía llega al líquido; la calorimetría (aumento inicial de temperatura del líquido, P = m·cp·dT/dt) da la potencia acústica, que debe referirse al volumen (W/mL) o a la superficie emisora (W/cm²). Medidas comparadas de tres sonicadores a 20 kHz mostraron diferencias importantes, y la propia calorimetría subestima la potencia si la sonda se enfría. Casi nunca se mide en los artículos. | R3, R5, R4 |
| **Volumen de líquido sonicado**<br/>`volume` | mL | sonicate | La potencia por unidad de volumen, y no la potencia sola, gobierna la densidad de cavitación y el calentamiento: duplicar el volumen a igual potencia divide entre dos la energía recibida por mililitro. El volumen a menudo puede deducirse de las cantidades, pero no siempre se indica. | R3, R5 |
| **Temperatura del líquido durante la sonicación (regulación, baño de refrigeración)**<br/>`temperature` | °C | sonicate | La temperatura global cambia la presión de vapor del disolvente y, por tanto, la intensidad de las implosiones: un líquido más frío da una cavitación más violenta, de ahí el uso de baños de hielo o celdas con circulación. Sin regulación, un líquido sonicado se calienta varias decenas de grados en pocos minutos, lo que cambia también las velocidades de precipitación. A menudo solo se indica como temperatura inicial. | R1, R3 |
| **Duración de la sonicación**<br/>`duration` | min | sonicate | La duración fija la energía total entregada y la cantidad de radicales producidos; más allá de la conversión, la sonicación prolongada fragmenta o agrega las partículas y erosiona la sonda (contaminación por titanio). La duración casi siempre se indica (citada en 28 etapas sonicate de 30 en v2). | R2 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Potencia nominal o amplitud ajustada**<br/>`power` | W | sonicate | A falta de medida calorimétrica, la potencia nominal o la amplitud (en % o en µm), junto con el modelo del aparato, permite reproducir el ajuste en el mismo instrumento. Sin embargo, no es transferible de un aparato a otro. Citada en aproximadamente un caso de cada seis para la acción sonicate en las extracciones v2. | R3 |
| **Diámetro del extremo de la sonda**<br/>`probe_tip_diameter` | mm | sonicate | El diámetro de la sonda fija la superficie emisora y, por tanto, la intensidad (W/cm²) para una potencia dada, así como el volumen de líquido tratado eficazmente; una misma potencia en una sonda de 3 mm o de 13 mm no produce la misma cavitación. A menudo se omite. | R3, R2 |
| **Recipiente: forma, volumen, material, profundidad de inmersión de la sonda**<br/>`vessel_geometry` |  | sonicate | El campo acústico depende de la forma y el volumen del recipiente y de la profundidad de inmersión de la sonda (ondas estacionarias, reflexiones); en un baño, la posición del recipiente cambia la potencia recibida. La dosimetría de yoduro sirve precisamente para calibrar cada montaje. Rara vez se describe. | R4, R3 |
| **Modo pulsado (tiempos de encendido y apagado, ciclo de trabajo)**<br/>`pulse_parameters` | s/s | sonicate | El modo pulsado limita el calentamiento y la erosión de la sonda, pero reduce la energía entregada en proporción al ciclo de trabajo; una sonicación de 30 min en ciclos de 5 s/5 s aporta solo la mitad de la energía de una sonicación continua. A menudo se indica sin la duración total efectiva. | R2 |
| **Aditivos (tensioactivo, polímero, alcohol atrapador de radicales, reductor auxiliar)**<br/>`growth_modifier` |  | add | Los alcoholes y tensioactivos añadidos al agua se acumulan en la interfase de las burbujas y transforman los radicales OH· en radicales reductores, lo que acelera la reducción de los metales; los polímeros estabilizan las partículas formadas. Su naturaleza y concentración son esenciales cuando están presentes. | R2 |
| **pH de la disolución**<br/>`ph` |  | dissolve | Cuando la sonicación acompaña a una hidrólisis o a la precipitación de un óxido, el pH fija la especiación y la solubilidad como en una precipitación clásica; además, cambia durante la sonicación del agua (formación de H2O2, y de HNO3 en presencia de aire). A menudo se omite. | R2 |
| **Calibración del montaje (dosimetría de yoduro, de Fricke, o calorimetría)**<br/>`sonochemical_efficiency` | mol/J | sonicate | Una dosimetría de yoduro de potasio (0,1 mol/L) referida a la energía calorimétrica proporciona una eficiencia sonoquímica que permite comparar montajes diferentes; es el método de calibración propuesto como estándar. Los artículos de síntesis casi nunca la dan. | R4, R5 |
| **Separación: velocidad y duración de la centrifugación**<br/>`centrifuge_speed` | rpm | centrifuge | Los productos sonoquímicos son a menudo partículas muy pequeñas o amorfas difíciles de sedimentar; la velocidad y la duración de la centrifugación deciden la fracción recuperada. A menudo faltan. | R2 |
| **Disolvente y número de lavados**<br/>`wash_solvent` |  | wash | El lavado elimina los subproductos de descomposición del disolvente y de los precursores (orgánicos, H2O2) adsorbidos en partículas de gran superficie. El número de lavados rara vez se indica. | R2 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | Los productos sonoquímicos son a menudo amorfos o poco cristalizados: un secado en caliente puede hacerlos cristalizar u oxidarse, de modo que la fase descrita depende del secado. Debe anotarse junto con el modo de secado. | R1 |

## Resultados que registrar en el producto

- Rendimiento `yield` (%)

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Revisión fundacional de la sonoquímica: cavitación, puntos calientes, papel del disolvente, del gas disuelto y de la temperatura global. Base de la plantilla; no se ha encontrado ningún manual en acceso abierto.
- **R2**: Revisión de la síntesis de nanomateriales por sonoquímica (precursores volátiles o no, aditivos, productos amorfos); copia del autor en línea, la versión de la editorial es de pago.
- **R3**: Compara la potencia realmente transmitida por tres sonicadores a 20 kHz y el efecto de la potencia, el gas disuelto, la temperatura y el disolvente: base de la medida calorimétrica de la potencia. DOI no visto.
- **R4**: Método de calibración propuesto como estándar (dosimetría de KI 0,1 mol/L referida a la energía calorimétrica); la eficiencia depende de la frecuencia, pero poco de la celda y del instrumento. No es una norma ISO: el tipo «norma» señala una recomendación de método, pendiente de confirmación por el usuario.
- **R5**: Muestra que la calorimetría clásica subestima la potencia ultrasónica (5,71 W frente a 4,20 W) y propone un método más reproducible; justifica distinguir entre potencia nominal y potencia medida.

</details>
