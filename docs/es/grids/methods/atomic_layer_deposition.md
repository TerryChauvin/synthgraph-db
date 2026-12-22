<!-- langues --><p align="center"><a href="../../../en/grids/methods/atomic_layer_deposition.md">English</a> · <a href="../../../../grilles/methodes/atomic_layer_deposition.md">Français</a> · <b>Español</b></p>

# Depósito de capas atómicas (ALD, térmico o asistido por plasma)

`atomic_layer_deposition` · [Volver a las plantillas de método](README.md)

> Dos gases reaccionan alternativamente con la superficie: la película crece capa a capa.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 8 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | George S. M., Atomic layer deposition: an overview, Chemical Reviews 110(1), 111-131, 2010. | revisión | [DOI](https://doi.org/10.1021/cr900056b) | todavía no |
| R2 | Puurunen R. L., Surface chemistry of atomic layer deposition: a case study for the trimethylaluminum/water process, Journal of Applied Physics 97(12), 121301, 2005. | revisión | [DOI](https://doi.org/10.1063/1.1940727) | todavía no |
| R3 | Sønsteby H. H., Yanguas-Gil A., Elam J. W., Consistency and reproducibility in atomic layer deposition, Journal of Vacuum Science & Technology A 38(2), 020804, 2020. | revisión | [DOI](https://doi.org/10.1116/1.5140603) | todavía no |
| R4 | Li J., Chai G., Wang X., Atomic layer deposition of thin films: from a chemistry perspective, International Journal of Extreme Manufacturing 5, 032003, 2023. | revisión | [DOI](https://doi.org/10.1088/2631-7990/acd88e) | todavía no |

## Explicación

El sustrato se expone alternativamente a dos reactivos gaseosos (o más), separados por purgas de gas inerte; cada semirreacción de superficie se detiene por sí sola cuando se saturan los sitios reactivos, de modo que un ciclo deposita una cantidad fija de materia (crecimiento por ciclo, a menudo de 0,5 a 2 Å). El espesor se regula con el número de ciclos, con una conformidad excepcional sobre superficies tridimensionales y polvos. El proceso tipo es Al2O3 a partir de trimetilaluminio y agua, entre unos 100 y 300 °C; el ALD asistido por plasma sustituye un correactivo por especies de plasma (O2, N2, H2).

**Lo que cubre la plantilla.** Incluido: ALD térmico, ALD asistido por plasma (PEALD), ALD espacial, ALD sobre polvos o en lecho fluidizado, superciclos para películas dopadas o mixtas, depósito de capas moleculares (MLD) cuando sigue el mismo principio de pulsos autolimitados, y el recocido posterior al depósito que forma parte de la receta. Excluido: el CVD, en el que los reactivos están presentes al mismo tiempo en el reactor (chemical_vapor_deposition); un ALD con purgas demasiado cortas o temperatura fuera de la ventana produce en parte un crecimiento de tipo CVD, que la plantilla debe permitir detectar; la impregnación de un soporte con disoluciones de precursores (impregnation); el PVD (physical_vapor_deposition). El injerto en disolución capa a capa (SILAR, capa a capa de polielectrolitos) corresponde a self_assembly o a solution_film_deposition.

**Pasos habituales**: `wash`, luego `etch`, luego `ald_cycles`, luego `anneal`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Precursor metálico o del primer elemento: naturaleza, pureza, proveedor**<br/>`precursor_identity` |  | ald_cycles | El precursor (trimetilaluminio, TDMAT, TTIP, dietilzinc, amidinatos, ciclopentadienilos) fija la ventana de temperatura, el impedimento estérico de los ligandos y por tanto el crecimiento por ciclo, así como las impurezas residuales (C, N, Cl). Dos precursores del mismo metal dan películas de densidad y cristalinidad distintas. La naturaleza se indica casi siempre; la pureza y el proveedor, más raramente. | R1, R4, R2 |
| **Correactivo: naturaleza (H2O, O3, plasma de O2, NH3, H2S) y pureza**<br/>`co_reactant` |  | ald_cycles | El correactivo determina la química de la segunda semirreacción, el contenido de hidrógeno y carbono de la película, el crecimiento por ciclo y la cristalinidad: el ozono y el plasma de O2 oxidan de forma más completa que el agua, a costa de una posible oxidación del sustrato. Cambiar de correactivo equivale a otro proceso. | R1, R4 |
| **Temperatura de la fuente de precursor (borboteador, depósito) y de la línea**<br/>`precursor_source_temperature` | °C | ald_cycles | Los precursores poco volátiles (TTIP, amidinatos, β-dicetonatos) se calientan para suministrar una dosis suficiente en un tiempo de pulso razonable; la dosis suministrada sigue la presión de vapor, y por tanto la temperatura del depósito. Una línea más fría que el depósito hace condensar el precursor. Sin esta temperatura, un tiempo de pulso no corresponde a ninguna dosis. | R3, R4 |
| **Temperatura del sustrato o del reactor durante los ciclos**<br/>`temperature` | °C | ald_cycles | Las reacciones solo son autolimitadas en un intervalo de temperatura, la ventana ALD: por debajo, condensación del precursor o reacción incompleta; por encima, descomposición térmica (componente CVD) o desorción. Incluso dentro de la ventana, el crecimiento por ciclo puede variar con la densidad de hidroxilos superficiales. La temperatura fija además la cristalinidad (TiO2 amorfo o anatasa). | R2, R4, R1 |
| **Duración del pulso de cada reactivo**<br/>`pulse_time` | s | ald_cycles | El pulso debe aportar una dosis suficiente para saturar toda la superficie; la prueba es la curva de saturación, crecimiento por ciclo en función del tiempo de pulso. Las duraciones habituales van de unas decenas de milisegundos en obleas a varios segundos o minutos en polvos o estructuras de alta relación de aspecto. Un pulso subsaturante hace que el crecimiento dependa del reactor. | R3, R4 |
| **Duración de la purga tras cada pulso**<br/>`purge_time` | s | ald_cycles | Una purga insuficiente deja el reactivo anterior en la fase gaseosa o fisisorbido; los dos reactivos se encuentran entonces y se añade una componente CVD, con gradientes de espesor a lo largo del reactor. El crecimiento por ciclo debe ser independiente de la duración de la purga. Un crecimiento lineal con el número de ciclos no basta por sí solo para probar que la purga es suficiente. | R3 |
| **Número de ciclos**<br/>`repetitions` | ciclos | ald_cycles | El número de ciclos es la consigna de espesor; pero el crecimiento solo es lineal tras un periodo de nucleación que depende del sustrato (retraso del crecimiento en superficies poco reactivas, crecimiento en islas al principio). En depósitos de nanopartículas o de pocos ciclos sobre un catalizador, es el número de ciclos y no el espesor lo que describe la muestra. | R2, R3 |
| **Relación de subciclos en un superciclo (películas dopadas, mixtas o nanolaminadas)**<br/>`supercycle_ratio` | sin unidad | ald_cycles | En un óxido dopado (ZnO:Al) o ternario, la composición se regula con la relación de los subciclos (por ejemplo, 1 ciclo de Al por 20 ciclos de Zn) y con su orden; la composición obtenida no sigue linealmente esta relación, porque el crecimiento de un subciclo depende de la superficie que deja el otro. Sin esta relación, la composición no es reproducible. | R3 |
| **Sustrato: naturaleza, terminación superficial, geometría (oblea, polvo, membrana)**<br/>`substrate` |  | ald_cycles | El crecimiento inicial depende de la densidad y la naturaleza de los sitios reactivos (OH, Si-H): el nombre químico del sustrato casi nunca basta, su terminación y su orientación modulan la nucleación. En un polvo, la superficie específica fija la dosis necesaria. | R3, R2 |
| **Pretratamiento del sustrato (ataque con HF, plasma, recocido, exposición previa)**<br/>`substrate_cleaning` |  | etch | El pretratamiento (ataque húmedo, plasma, recocido, exposición previa a un gas) fija la terminación superficial y por tanto la nucleación: un silicio desoxidado con HF (Si-H) retrasa el crecimiento de Al2O3 respecto a un óxido hidroxilado. El acondicionamiento del reactor por los depósitos anteriores también influye. Este punto rara vez se describe. | R3 |
| **Potencia y duración de la etapa de plasma (PEALD)**<br/>`power` | W, s | ald_cycles | En PEALD, la potencia y la duración de la exposición al plasma fijan la cantidad de especies reactivas (radicales O, N, H) y el bombardeo iónico: permiten depositar a baja temperatura, pero pueden dañar u oxidar el sustrato. Hay que precisar la fuente (acoplamiento inductivo, plasma remoto). | R4, R1 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tiempo de exposición en modo estático (válvula de bombeo cerrada)**<br/>`exposure_time` | s | ald_cycles | En polvos, membranas y estructuras de alta relación de aspecto, se cierra el bombeo durante el pulso para dejar que el precursor difunda hasta el fondo de los poros; el tiempo de exposición fija la profundidad de penetración y la uniformidad en el volumen. Sustituye entonces a la duración del pulso como parámetro de dosis. | R3, R1 |
| **Presión del reactor durante el proceso**<br/>`pressure` | Pa o Torr | ald_cycles | La presión (típicamente de 0,1 a 10 Torr en un reactor de flujo viscoso) fija la difusión de los precursores, la duración necesaria de las purgas y la dosis real por pulso. Ayuda a transferir una receta de un reactor a otro. | R3 |
| **Caudal del gas portador y de purga**<br/>`gas_flow` | sccm | ald_cycles | El caudal de gas inerte transporta el precursor y barre el reactor; junto con la presión, fija el tiempo de residencia y la eficacia de las purgas. En un reactor de flujo transversal, condiciona los perfiles de espesor a lo largo del sustrato. | R3 |
| **Tipo de reactor (flujo transversal, ducha, lecho fluidizado, espacial, térmico o plasma)**<br/>`reactor_type` |  | ald_cycles | La geometría del reactor regula el transporte de los precursores y la competencia entre ligandos, lo que produce perfiles de saturación distintos; una receta optimizada en un reactor de flujo transversal no satura necesariamente en otro. El ALD espacial alcanza la saturación mediante la velocidad de desplazamiento más que mediante el tiempo de pulso. | R3 |
| **Masa de polvo o superficie tratada (ALD sobre polvos)**<br/>`mass` | g o m2 | ald_cycles | En un polvo o un soporte poroso, la dosis necesaria para la saturación es proporcional a la superficie total, producto de la masa por la superficie específica; una misma receta en 0,1 g o 10 g no satura de la misma manera. La masa tratada permite además estimar la carga de metal depositada. | R1, R3 |
| **Espesor obtenido y método de medida**<br/>`thickness` | nm | ald_cycles | El espesor medido (elipsometría, reflectividad de rayos X, MET en sección transversal) confirma el crecimiento por ciclo y la conformidad; en películas muy delgadas, el método y el modelo óptico cambian el valor en varios ångströms. Debe indicarse junto con el método. | R3 |
| **Temperatura del recocido posterior al depósito**<br/>`temperature` | °C | anneal | Muchos óxidos depositados por ALD a baja temperatura son amorfos y solo cristalizan con el recocido, con una fase que depende del espesor y del sustrato; el recocido reduce además las impurezas de ligando. Indicar la temperatura, la duración y la atmósfera. | R4 |
| **Atmósfera del recocido posterior al depósito**<br/>`atmosphere` |  | anneal | Un recocido en aire u O2 completa la oxidación y elimina el carbono residual, un recocido en forming gas reduce los metales o pasiva las interfaces; la atmósfera cambia la estequiometría y los defectos de la película final. | R4 |

## Resultados que registrar en el producto

- Crecimiento por ciclo medido `growth_per_cycle` (Å/ciclo)

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Revisión de fondo sobre ALD (más de 5 000 citas): principio de las reacciones secuenciales autolimitadas, proceso TMA/H2O, ALD asistido por plasma, ALD sobre polvos y polímeros, procesos de metales y nitruros.
- **R2**: Revisión de la química de superficie del ALD: condiciones de las reacciones autolimitadas, mecanismos de quimisorción, causas de la saturación y de un crecimiento inferior a una monocapa por ciclo, efecto de la temperatura y del número de ciclos sobre el crecimiento por ciclo, modo de crecimiento.
- **R3**: Revisión dedicada a la reproducibilidad del ALD: dispersión de los crecimientos por ciclo publicados para TMA/H2O (aproximadamente de 1 a 3 Å), efecto de las purgas insuficientes (componente CVD), curvas de saturación, papel del sustrato, del pretratamiento y del acondicionamiento del reactor, superciclos; recomendaciones para describir los procesos.
- **R4**: Revisión reciente en acceso abierto centrada en la química de los precursores y correactivos, la saturación de la quimisorción, la ventana ALD y la dependencia del crecimiento por ciclo con la temperatura.

</details>
