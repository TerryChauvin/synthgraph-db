<!-- langues --><p align="center"><a href="../../../en/grids/methods/spray_pyrolysis.md">English</a> · <a href="../../../../grilles/methodes/spray_pyrolysis.md">Français</a> · <b>Español</b></p>

# Pirólisis de aerosol (horno, sustrato caliente, llama)

`spray_pyrolysis` · [Volver a las plantillas de método](README.md)

> Unas gotículas de disolución atraviesan un horno o una llama, o caen sobre un sustrato caliente, y se convierten en un sólido.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 5 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Messing G. L., Zhang S.-C., Jayanthi G. V., Ceramic powder synthesis by spray pyrolysis, Journal of the American Ceramic Society 76 (1993) 2707–2726. | revisión | [DOI](https://doi.org/10.1111/j.1151-2916.1993.tb04007.x) | todavía no |
| R2 | Teoh W. Y., Amal R., Mädler L., Flame spray pyrolysis: an enabling technology for nanoparticles design and fabrication, Nanoscale 2 (2010) 1324–1347. | revisión | [DOI](https://doi.org/10.1039/c0nr00017e) | todavía no |
| R3 | Perednis D., Gauckler L. J., Thin film deposition using spray pyrolysis, Journal of Electroceramics 14 (2005) 103–111. | revisión | [enlace](https://www.ovid.com/journals/jelec/abstract/00124137-200514020-00002~thin-film-deposition-using-spray-pyrolysis) | todavía no |
| R4 | Jossen R., Pratsinis S. E., Stark W. J., Mädler L., Criteria for flame-spray synthesis of hollow, shell-like, or inhomogeneous oxides, Journal of the American Ceramic Society 88 (2005) 1388–1393. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1111/j.1551-2916.2005.00249.x) | todavía no |
| R5 | Mueller R., Mädler L., Pratsinis S. E., Nanoparticle synthesis at high production rates by flame spray pyrolysis, Chemical Engineering Science 58 (2003) 1969–1976. | artículo sobre el efecto de un parámetro | sin enlace | todavía no |

## Explicación

Una disolución de precursores se atomiza en gotas (nebulizador ultrasónico, boquilla de dos fluidos, electrospray) que un gas transporta a un horno tubular, que se proyectan sobre un sustrato calentado o que se queman en una llama. Cada gota se evapora, el soluto precipita, se descompone y se densifica en una partícula (una gota da una partícula en la pirólisis clásica) o se vaporiza y renuclea en nanopartículas (pirólisis en llama). Se obtienen polvos esféricos de 10 nm a unos pocos micrómetros, macizos, huecos o porosos, o películas delgadas y recubrimientos, en continuo y con unos segundos de residencia.

**Qué abarca la plantilla.** Incluido: pirólisis de aerosol en horno (polvos), depósito por pulverización sobre sustrato caliente (películas), pirólisis en llama (FSP) y pirólisis asistida por llama, pirólisis asistida por sal. Excluido o a combinar: un secado por atomización a baja temperatura sin descomposición (spray drying) no entra aquí; la pulverización de una tinta en frío corresponde a solution_film_deposition; el recocido de los polvos o las películas tras el depósito se describe con thermal_treatment; una combustión en volumen de una disolución nitrato-combustible corresponde a solution_combustion.

**Etapas habituales**: `dissolve`, después `mix`, después `spray`, después `collect`, después `anneal`, después `calcine`.

## Parámetros

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursores (nitratos, cloruros, acetatos, alcóxidos, organometálicos) y aditivos**<br/>`precursor_identity` |  | dissolve | La solubilidad y las temperaturas de fusión y de descomposición del precursor deciden si la gota se seca en una partícula maciza o en una corteza hueca: una sal poco soluble precipita pronto en la superficie y da esferas huecas. En llama, Jossen et al. establecen criterios: los precursores y disolventes de baja entalpía o de bajo punto de ebullición favorecen partículas huecas o inhomogéneas. La forma química exacta y los aditivos (urea, ácido cítrico, sales) son indispensables. | R1, R4, R2 |
| **Concentración de la disolución**<br/>`molar_concentration` | mol/L | dissolve | En la pirólisis clásica, cada gota da una partícula: el diámetro final varía como la raíz cúbica de la concentración multiplicada por el diámetro de la gota. Messing et al. muestran que una concentración próxima a la sobresaturación crítica, con un secado lento, da partículas macizas. En llama, la concentración regula el tamaño de las nanopartículas por coalescencia. | R1, R2 |
| **Disolvente (agua, etanol, xileno, ácido 2-etilhexanoico) y proporciones**<br/>`solvent` |  | dissolve | En horno, el disolvente fija la velocidad de evaporación de la gota y, por tanto, la morfología; en llama, es además combustible: su entalpía de combustión y su punto de ebullición, comparados con los del precursor, deciden entre una conversión homogénea en fase gas (nanopartículas uniformes) y una conversión dentro de la gota (partículas grandes huecas). Jossen et al. dan los criterios. | R4, R2 |
| **Atomizador (ultrasónico y su frecuencia, boquilla de dos fluidos, electrospray) y diámetro de las gotas**<br/>`atomizer_type` |  | spray | El atomizador fija el tamaño y la dispersión de las gotas, y por tanto los de las partículas: un nebulizador ultrasónico a 1,7 MHz da gotas de unos pocos micrómetros; una boquilla de dos fluidos, gotas más grandes y más dispersas. Messing et al. identifican la atomización como el principal factor de la distribución de tamaños. El tipo y la frecuencia suelen indicarse; el diámetro de las gotas, rara vez. | R1, R3 |
| **Caudal de disolución**<br/>`addition_rate` | mL/min | spray | En llama, el caudal de líquido y el del gas de dispersión fijan la altura y la temperatura de la llama y el tiempo de residencia a alta temperatura, y por tanto el tamaño de las partículas (de unos pocos nanómetros a unas decenas). Para las películas, el caudal regula el enfriamiento del sustrato por las gotas y la velocidad de depósito. | R2, R3, R5 |
| **Gas portador (aire, N2, Ar, O2, mezcla reductora)**<br/>`atmosphere` |  | spray | El gas portador fija la atmósfera de descomposición: aire u O2 para los óxidos, N2/H2 para metales o fases reducidas. Cambia el estado de oxidación y el carbono residual de los precursores orgánicos. | R1 |
| **Caudal del gas portador**<br/>`gas_flow` | L/min | spray | Junto con el volumen del reactor, el caudal fija el tiempo de residencia de las gotas en la zona caliente (unos segundos en horno) y, por tanto, el avance de la descomposición y la cristalinidad; actúa además sobre la concentración de gotas y su coalescencia. | R1, R3 |
| **Pirólisis en llama: caudal de O2 de dispersión y pérdida de carga en la boquilla**<br/>`dispersion_gas_flow` | L/min | spray | En FSP, el gas de dispersión atomiza el líquido y alimenta la combustión; su caudal y la pérdida de carga en la boquilla fijan el tamaño de las gotas, la altura de la llama y el tiempo de residencia. Teoh et al. y Mueller et al. muestran que la relación de los caudales de líquido y gas es una palanca principal del tamaño y la superficie de las partículas. | R2, R5 |
| **Temperatura del horno (zonas) o del reactor**<br/>`temperature` | °C | spray | La temperatura de la pared del horno determina el secado, la descomposición y la densificación de las partículas durante su breve residencia; varias zonas a distintas temperaturas separan el secado lento de la descomposición. Messing et al. muestran que un secado demasiado rápido da partículas huecas o reventadas. Se necesita la consigna de cada zona. | R1, R3 |
| **Depósito de película: temperatura superficial del sustrato**<br/>`temperature` | °C | spray | Perednis y Gauckler la señalan como el parámetro más crítico del depósito por pulverización: decide si las gotas se extienden y se descomponen sobre el sustrato (película densa) o se secan antes del impacto (película pulverulenta), y regula la rugosidad, el agrietamiento y la cristalinidad. La temperatura que muestra la placa calefactora suele superar la de la superficie; hay que precisar cuál es. | R3 |
| **Depósito de película: distancia boquilla-sustrato**<br/>`distance` | cm | spray | La distancia fija el tiempo de vuelo y, por tanto, el estado de la gota al impactar (líquida, seca, ya descompuesta) y la superficie cubierta; interactúa con la temperatura del sustrato y el caudal. A menudo se indica, pero no siempre. | R3 |
| **Depósito de película: sustrato y su preparación**<br/>`substrate` |  | spray | La conductividad térmica y la naturaleza del sustrato (vidrio, FTO, silicio, acero) regulan la temperatura superficial y la adherencia; un sustrato mal limpiado da una película discontinua. El sustrato fija además la posible orientación cristalina. | R3 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Pirólisis en llama: llama piloto (caudales de CH4 y O2), gas envolvente**<br/>`pilot_flame` | L/min | spray | La llama piloto enciende y estabiliza el chorro; el gas envolvente regula el arrastre de aire y el enfriamiento. Estos caudales modifican el perfil térmico de la llama y deben indicarse para reproducir el tamaño de las partículas. | R2 |
| **Tiempo de residencia en la zona caliente (calculado o medido)**<br/>`residence_time` | s | spray | El tiempo de residencia, calculable a partir del caudal, la temperatura y la geometría del reactor, condiciona la cristalinidad y la pureza de fase a la salida; indicarlo hace comparables montajes distintos. Rara vez se indica. | R1 |
| **Dimensiones del reactor (diámetro y longitud del tubo, longitud calentada)**<br/>`dimension` | mm | spray | La geometría del tubo y la longitud calentada, junto con el caudal, fijan el tiempo de residencia y los gradientes térmicos; sin ellas, una temperatura y un caudal no pueden trasladarse de un montaje a otro. | R1 |
| **Depósito de película: número de pasadas o ciclos de pulverización y pausa entre ciclos**<br/>`repetitions` |  | spray | La pulverización intermitente deja que el sustrato recupere la temperatura entre dos pasadas; el número de pasadas fija el espesor. Una pulverización continua enfría el sustrato y cambia la microestructura. La duración total y las pausas se omiten a menudo. | R3 |
| **Recogida de los polvos (filtro, precipitador electrostático, ciclón) y fracción recuperada**<br/>`collection_method` |  | collect | El colector selecciona una parte de la distribución: un ciclón pierde las más finas, un filtro las retiene todas; el polvo analizado no es, por tanto, necesariamente representativo de todo el aerosol. Deben indicarse el modo de recogida y el rendimiento de recogida. | R1, R2 |

## Resultados que registrar en el producto

- Rendimiento de recogida o velocidad de producción `yield` (g/h)

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Revisión de referencia de la pirólisis de aerosol para polvos: parámetros de proceso (atomización, concentración, temperatura, tiempo de residencia), formación de partículas macizas o huecas según la sobresaturación y el secado. Sirve de base para la plantilla.
- **R2**: Revisión de referencia de la pirólisis en llama: diseño del reactor, química de precursores y disolventes, caudales, productos (óxidos mixtos, metales, núcleo-corteza).
- **R3**: Revisión de los efectos de los parámetros de pulverización sobre la calidad de las películas: la temperatura superficial del sustrato es el parámetro más crítico (rugosidad, agrietamiento, cristalinidad). DOI no registrado en la página consultada.
- **R4**: Criterios (entalpía de combustión, puntos de ebullición y de descomposición del precursor y del disolvente) que deciden entre nanopartículas homogéneas y partículas huecas o inhomogéneas en llama. DOI tomado de la bibliografía de un artículo en acceso abierto (Teoh, Materials 2013).
- **R5**: Efecto de los caudales de líquido y de gas de dispersión y de la concentración sobre el tamaño y la superficie de las partículas a alta producción. Referencia tomada de la bibliografía de un artículo en acceso abierto (PMC3568747); DOI no registrado.

</details>
