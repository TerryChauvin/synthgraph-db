<!-- langues --><p align="center"><a href="../../../en/grids/methods/electrospinning.md">English</a> · <a href="../../../../grilles/methodes/electrospinning.md">Français</a> · <b>Español</b></p>

# Electrohilado (electrospinning) y tratamientos térmicos de las fibras

`electrospinning` · [Volver a las plantillas de método](README.md)

> Una alta tensión estira una disolución de polímero en fibras muy finas.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 14 esenciales, 9 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Xue J., Wu T., Dai Y., Xia Y., Electrospinning and electrospun nanofibers: methods, materials, and applications, Chemical Reviews, 2019. | revisión | [enlace](https://pmc.ncbi.nlm.nih.gov/articles/PMC6589095/) | todavía no |
| R2 | Szewczyk P. K., Stachewicz U., The impact of relative humidity on electrospun polymer fibers: from structural changes to fiber morphology, Advances in Colloid and Interface Science 286, 102315, 2020. | revisión | [DOI](https://doi.org/10.1016/j.cis.2020.102315) | todavía no |
| R3 | Chinnappan B. A., Krishnaswamy M., Xu H., Hoque M. E., Electrospinning of biomedical nanofibers/nanomembranes: effects of process parameters, Polymers 14(18), 3719, 2022. | revisión | [DOI](https://doi.org/10.3390/polym14183719) | todavía no |
| R4 | Ahmadi Bonakdar M., Rodrigue D., Electrospinning: processes, structures, and materials, Macromol 4(1), 4, 2024. | revisión | [DOI](https://doi.org/10.3390/macromol4010004) | todavía no |

## Explicación

Una disolución (o un fundido) de polímero, que puede contener precursores inorgánicos o partículas, se impulsa a caudal constante por una aguja sometida a alta tensión (típicamente de 10 a 30 kV) frente a un colector conectado a tierra; el cono de Taylor emite un chorro cargado que se estira por inestabilidad de latigazo mientras el disolvente se evapora, y fibras de unas decenas de nanómetros a unos micrómetros se depositan en forma de estera. Las fibras cerámicas o de carbono se obtienen después por estabilización, calcinación o carbonización. El diámetro y la morfología (perlas, poros, núcleo-corteza, alineación) dependen conjuntamente de la disolución, del proceso y del entorno.

**Qué cubre la plantilla.** Incluidos: electrohilado en disolución o en fundido, con aguja única, coaxial, en paralelo (lado a lado) o sin aguja, sobre colector plano, tambor giratorio o electrodos paralelos, con las etapas de preparación de la disolución y los tratamientos térmicos que transforman las fibras (estabilización en aire, calcinación, carbonización). Excluidos: la pulverización electrostática de gotas (electrospraying), que usa el mismo montaje pero produce partículas, a clasificar en spray o solution_film_deposition según el uso; el hilado en húmedo o por soplado sin campo eléctrico; la carbonización de un polímero no hilado (pyrolysis_carbonization). La síntesis del sol precursor corresponde a sol_gel cuando se describe por separado.

**Pasos habituales**: `dissolve`, luego `stir`, luego `age`, luego `electrospin`, luego `dry`, luego `calcine`, luego `pyrolyze`.

## Parámetros

### Esenciales (14)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Polímero portador: naturaleza y masa molar**<br/>`polymer_molecular_weight` | g/mol | dissolve | La masa molar fija el grado de enmarañamiento de las cadenas a una concentración dada, condición para que el chorro no se fragmente en gotas: con una masa molar demasiado baja se obtienen perlas o electropulverización; con una más alta, fibras continuas y más lisas. El mismo polímero (PVP, PAN, PVA) existe en varios grados, y el grado se omite a menudo aunque cambia la concentración útil en un factor importante. | R1, R3, R4 |
| **Concentración del polímero en la disolución**<br/>`mass_concentration` | % en masa o g/mL | dissolve | Concentración, masa molar y viscosidad están ligadas: por debajo de una concentración crítica de enmarañamiento, el chorro se rompe en perlas; por encima, el diámetro de las fibras aumenta con la concentración; demasiado alta, la disolución obstruye la aguja. Existe, pues, una concentración óptima para cada par polímero-disolvente. Precisar si el porcentaje es en masa o masa por volumen. | R1, R3, R4 |
| **Disolvente o mezcla de disolventes**<br/>`solvent` |  | dissolve | La volatilidad del disolvente fija la solidificación del chorro (un disolvente poco volátil da fibras húmedas y pegadas; uno demasiado volátil obstruye la aguja); su constante dieléctrica y su conductividad fijan el estiramiento eléctrico; su miscibilidad con el agua determina la separación de fases inducida por la humedad y la porosidad superficial. Las mezclas (DMF/THF, etanol/agua) deben darse con sus proporciones. | R1, R2, R4 |
| **Relación precursor inorgánico o carga / polímero**<br/>`mass_ratio` | relación en masa | dissolve | En fibras cerámicas o de carbono dopado, la proporción de sal metálica, alcóxido o partículas respecto al polímero fija la contracción en la calcinación, la continuidad de las fibras finales, su porosidad y el tamaño de los cristalitos. Una carga demasiado alta vuelve la disolución no hilable o da fibras quebradizas. A menudo se da en masas absolutas sin volumen de disolvente, lo que impide recalcular la concentración. | R1 |
| **Tensión aplicada (y polaridad)**<br/>`potential_current` | kV | electrospin | La tensión, referida a la distancia (campo en kV/cm), proporciona la fuerza electrostática que estira el chorro: por encima del umbral de formación del cono de Taylor, una tensión mayor tiende a afinar las fibras, pero si es demasiado alta desestabiliza el cono, multiplica los chorros y puede aumentar las perlas. Existe un intervalo óptimo propio de cada disolución. Deben precisarse la polaridad y la posible tensión negativa en el colector. | R1, R3, R4 |
| **Caudal de la disolución (bomba de jeringa)**<br/>`addition_rate` | mL/h | electrospin | El caudal (a menudo de 0,1 a 2 mL/h) debe equilibrar la cantidad de disolución que arrastra el chorro: demasiado alto, da fibras más gruesas, húmedas y con perlas; demasiado bajo, el cono se retrae y el chorro se interrumpe. En el hilado coaxial, los caudales del núcleo y de la corteza fijan la relación de espesores. | R1, R3, R4 |
| **Distancia entre la punta de la aguja y el colector**<br/>`distance` | cm | electrospin | La distancia fija el campo eléctrico a una tensión dada y el tiempo de vuelo del chorro y, por tanto, el tiempo de evaporación del disolvente: demasiado corta, las fibras llegan húmedas y se funden entre sí; más larga, son más finas y secas. Es habitual un intervalo de 10 a 20 cm, y a menudo se da 13 a 15 cm como óptimo para polímeros biomédicos. | R3, R1 |
| **Configuración de la hilera (aguja simple, coaxial, lado a lado, multiaguja, sin aguja)**<br/>`spinneret_configuration` |  | electrospin | Una hilera coaxial permite obtener fibras núcleo-corteza, o huecas tras eliminar el núcleo, y una hilera lado a lado, fibras Janus; los dispositivos sin aguja cambian el campo y la producción. La morfología final no se reproduce sin esta información ni sin los caudales de cada canal. | R1, R4 |
| **Colector: naturaleza (placa, tambor, disco, electrodos paralelos, líquido) y soporte de depósito**<br/>`collector_type` |  | electrospin | Un colector plano da una estera aleatoria, un tambor o disco que gira a gran velocidad alinea las fibras, y dos electrodos paralelos separados por un hueco producen fibras alineadas suspendidas. El soporte colocado sobre el colector (lámina de aluminio, papel, sustrato conductor) determina la descarga de las fibras y el espesor de la estera. La alineación cambia las propiedades mecánicas y eléctricas de la estera. | R4, R1 |
| **Humedad relativa durante el hilado**<br/>`humidity` | % | electrospin | La humedad relativa gobierna la evaporación del disolvente y la disipación de las cargas; actúa sobre casi todas las propiedades de las fibras: morfología, porosidad superficial por separación de fases, diámetro, propiedades mecánicas, mojabilidad, fase cristalina. Una humedad alta da fibras más gruesas o porosas según el par polímero-disolvente; una humedad demasiado baja, roturas. Es el parámetro que falta con más frecuencia y una de las primeras causas de falta de reproducibilidad. | R2, R1, R3 |
| **Temperatura de estabilización en aire (fibras de PAN y polímeros carbonizables)**<br/>`temperature` | °C | calcine | La estabilización oxidativa (típicamente de 230 a 300 °C en aire para el PAN) cicla y reticula el polímero para que no funda en la carbonización; demasiado baja o corta, las fibras se funden entre sí; demasiado alta, se queman parcialmente. Debe darse con la duración y la rampa. | R1 |
| **Velocidad de calentamiento de la estabilización y la calcinación**<br/>`heating_rate` | °C/min | calcine | Una rampa lenta (de 1 a 5 °C/min) da tiempo a las reacciones exotérmicas de estabilización y a la salida de los orgánicos sin fundir ni romper las fibras; una rampa rápida da fibras fragmentadas o huecas por desgasificación. La rampa fija también el tamaño de grano de las fibras cerámicas. | R1 |
| **Temperatura de calcinación (fibras cerámicas) o de carbonización (fibras de carbono)**<br/>`temperature` | °C | pyrolyze | La temperatura final fija la fase cristalina y el tamaño de cristalito de las fibras de óxido, así como el grado de grafitización, la conductividad y el contenido de nitrógeno o heteroátomos restantes de las fibras de carbono. Va acompañada de una contracción que reduce el diámetro de las fibras a la mitad o más. | R1 |
| **Atmósfera del tratamiento térmico (aire, N2, Ar, NH3)**<br/>`atmosphere` |  | pyrolyze | En aire, el polímero arde y deja fibras de óxido; en gas inerte, se carboniza y puede reducir los cationes a metal o carburo en una matriz de carbono; en NH3, se dopa con nitrógeno. La atmósfera elige, pues, el material final a partir de las mismas fibras. | R1 |

### Recomendados (9)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Proporciones de una mezcla de disolventes**<br/>`volume_ratio` | v/v | dissolve | Cambiar la proporción de un codisolvente volátil cambia la velocidad de evaporación y la morfología (fibras lisas, porosas, cintas) sin cambiar el polímero; es una palanca de ajuste habitual, a menudo citada sin unidad (masa o volumen). | R2, R4 |
| **Conductividad de la disolución (sales o ácidos añadidos)**<br/>`solution_conductivity` | µS/cm | dissolve | Una conductividad mayor aumenta la densidad de carga del chorro y su estiramiento: la adición de sales o ácidos minerales da fibras más finas y suprime las perlas. Los precursores metálicos añadidos para las fibras inorgánicas cambian mucho la conductividad. Casi nunca se mide. | R1, R3 |
| **Viscosidad medida de la disolución**<br/>`solution_viscosity` | Pa·s | dissolve | La viscosidad resume el efecto conjunto de la concentración y la masa molar y permite trasladar una receta de un lote de polímero a otro. Junto con la humedad, interviene en la formación de poros y fibras aplanadas. Rara vez se mide. | R2, R3 |
| **Duración y temperatura de agitación para disolver y homogeneizar**<br/>`duration` | h | stir | Los polímeros de alta masa molar (PAN, PVP) requieren horas de agitación, a menudo en caliente, para disolverse por completo; una disolución mal disuelta contiene geles que obstruyen la aguja y crean defectos. En los soles de alcóxidos, el tiempo entre preparación e hilado (envejecimiento) hace subir la viscosidad por condensación. | R1 |
| **Diámetro interno de la aguja (calibre)**<br/>`dimension` | mm o gauge | electrospin | El diámetro del orificio fija el tamaño del cono de Taylor y la estabilidad del chorro; una aguja más fina da en general fibras más finas y menos perlas, pero se obstruye más fácilmente con disoluciones concentradas o cargadas. El calibre suele darse en gauge, que hay que convertir. | R4, R3 |
| **Velocidad de rotación o velocidad lineal del colector giratorio**<br/>`collector_rotation_speed`<br/>*solo si: colector giratorio* | rpm | electrospin | Por encima de una velocidad superficial próxima a la del chorro, el colector estira y alinea las fibras; por debajo, la orientación sigue siendo aleatoria. La velocidad lineal (diámetro del tambor × velocidad) es la magnitud transferible; el diámetro del tambor se omite a menudo. | R4 |
| **Temperatura ambiente de la cámara de hilado**<br/>`temperature` | °C | electrospin | Una temperatura más alta reduce la viscosidad y acelera la evaporación, lo que da en general fibras más finas; interacciona con la humedad. Rara vez se controla y rara vez se indica. | R3, R4 |
| **Duración del hilado (espesor o masa de la estera)**<br/>`duration` | h | electrospin | La duración fija la masa y el espesor de la estera recogida y, por tanto, la cantidad de material disponible y el espesor de los electrodos autosoportados; una estera gruesa aísla el colector y modifica el depósito de las últimas fibras. Es útil para reproducir la masa superficial. | R4 |
| **Duración de la meseta de calcinación o carbonización**<br/>`duration` | h | pyrolyze | La duración de la meseta regula el crecimiento de los granos y la sinterización entre fibras; una meseta larga vuelve las fibras cerámicas más cristalinas pero más frágiles. | R1 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Revisión de fondo sobre el electrohilado: principio y montaje, parámetros de proceso (tensión, caudal, distancia), de la disolución (conductividad aumentada con sales) y del entorno (humedad, temperatura), materiales orgánicos e inorgánicos, fibras cerámicas y de carbono por tratamiento térmico. DOI no mostrado en la página consultada (versión PMC).
- **R2**: Revisión dedicada a la humedad relativa, que se muestra determinante para la morfología, la mecánica, la mojabilidad, la fase y el potencial superficial de las fibras, en más de 20 polímeros; insiste en su papel en la repetibilidad del proceso.
- **R3**: Revisión de los efectos de los parámetros: concentración óptima, masa molar y conductividad, tensión y caudal, distancia óptima de 13 a 15 cm, humedad (fibras más gruesas) y temperatura (fibras más finas).
- **R4**: Revisión reciente que clasifica los parámetros en disolución (masa molar, concentración, conductividad, tensión superficial, disolvente), proceso (caudal, tensión, distancia, diámetro de la aguja, tipo de colector fijo o móvil) y ambiente (temperatura, humedad, velocidad del aire); estructuras obtenidas (núcleo-corteza, huecas, porosas, alineadas) y colectores.

</details>
