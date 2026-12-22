<!-- langues --><p align="center"><a href="../../../en/grids/methods/microwave_assisted.md">English</a> · <a href="../../../../grilles/methodes/microwave_assisted.md">Français</a> · <b>Español</b></p>

# Síntesis en disolución asistida por microondas

`microwave_assisted` · [Volver a las plantillas de método](README.md)

> Las microondas calientan directamente la disolución, y por tanto con rapidez y en todo su volumen.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 12 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Kappe C. O., Controlled Microwave Heating in Modern Organic Synthesis, Angewandte Chemie International Edition 43, 6250–6284, 2004. | revisión | [DOI](https://doi.org/10.1002/anie.200400655) | todavía no |
| R2 | Bilecka I., Niederberger M., Microwave chemistry for inorganic nanomaterials synthesis, Nanoscale 2, 1358–1374, 2010. | revisión | [DOI](https://doi.org/10.1039/b9nr00377k) | todavía no |
| R3 | Baghbanzadeh M., Carbone L., Cozzoli P. D., Kappe C. O., Microwave-assisted synthesis of colloidal inorganic nanocrystals, Angewandte Chemie International Edition 50, 11312–11359, 2011. | revisión | [DOI](https://doi.org/10.1002/anie.201101274) | todavía no |
| R4 | Herrero M. A., Kremsner J. M., Kappe C. O., Nonthermal Microwave Effects Revisited: On the Importance of Internal Temperature Monitoring and Agitation in Microwave Chemistry, Journal of Organic Chemistry 73, 36–47, 2008. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/jo7022697) | todavía no |
| R5 | Obermayer D., Kappe C. O., On the importance of simultaneous infrared/fiber-optic temperature monitoring in the microwave-assisted synthesis of ionic liquids, Organic & Biomolecular Chemistry 8, 114–121, 2010. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/b918407d) | todavía no |
| R6 | Damm M., Kappe C. O., Parallel microwave chemistry in silicon carbide reactor platforms: an in-depth investigation into heating characteristics, Molecular Diversity 13, 529–543, 2009. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1007/s11030-009-9167-3) | todavía no |
| R7 | Pein A., Baghbanzadeh M., Rath T., Haas W., Maier E., Amenitsch H., Hofer F., Kappe C. O., Trimmel G., Investigation of the formation of CuInS2 nanoparticles by the oleylamine route: comparison of microwave-assisted and conventional syntheses, Inorganic Chemistry 50, 193–200, 2011. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ic101651p) | todavía no |
| R8 | Chikan V., McLaurin E. J., Rapid Nanoparticle Synthesis by Magnetic and Microwave Heating, Nanomaterials 6(5), 85, 2016. | revisión | [DOI](https://doi.org/10.3390/nano6050085) | todavía no |
| R9 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3762/bjoc.9.244) | todavía no |

## Explicación

Síntesis en disolución cuyo calentamiento se debe a la absorción dieléctrica de una radiación de microondas (lo más habitual, 2,45 GHz) por el disolvente, los iones o los precursores, en recipiente abierto (reflujo) o cerrado (vial sellado, reactor a presión). El calentamiento volumétrico y rápido («flash heating») acorta las duraciones de varias horas a unos minutos y favorece una nucleación breve; los estudios controlados atribuyen la mayor parte de las diferencias con el calentamiento convencional a la temperatura real y a su homogeneidad, no a un efecto no térmico. Intervalo: 60–250 °C, hasta 20–30 bar en reactor específico. Productos: nanocristales coloidales, óxidos, MOF, zeolitas, puntos de carbono.

**Qué cubre la plantilla.** Incluidos: toda ruta en fase líquida en la que las microondas son la fuente de calor, en horno doméstico modificado o en reactor específico monomodo o multimodo, abierto o sellado; las variantes «microondas hidrotermal» y «microondas solvotermal» pertenecen a este método, eventualmente asociado a hydrothermal o solvothermal si el artículo insiste en el autoclave. Excluidos: sinterización o calcinación de un sólido por microondas (thermal_treatment), plasma de microondas (plasma_synthesis), combustión iniciada por microondas (solution_combustion), secado por microondas solo (paso dry de otra ruta), reactor continuo calentado por microondas (flow_synthesis con este método en segundo lugar).

**Pasos habituales**: `dissolve`, luego `mix`, luego `add`, luego `adjust_ph`, luego `stir`, luego `transfer`, luego `microwave_heating`, luego `cool`, luego `centrifuge`, luego `filter`, luego `dialyze`, luego `wash`, luego `dry`, luego `collect`.

## Parámetros

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza de los precursores (sal y contraión, hidratación, complejo o ligando)**<br/>`precursor_identity` |  | dissolve | Los iones y los precursores polares absorben por sí mismos las microondas: cambiar de contraión o de concentración iónica cambia la absorción y la velocidad de calentamiento, además de la química. La naturaleza exacta de los precursores es, por tanto, doblemente necesaria. | R2, R3 |
| **Disolvente (naturaleza y mezcla), con su capacidad de absorción (tangente de pérdidas)**<br/>`solvent` |  | mix | La velocidad de calentamiento depende de la tangente de pérdidas del medio: el etilenglicol, el agua iónica o el DMSO se calientan muy rápido; el octadeceno o el tolueno, casi nada, salvo que un precursor o un susceptor absorba. En disolventes poco absorbentes es la pared la que se calienta y el sensor de infrarrojos sobrestima la temperatura de la disolución. El disolvente fija así tanto la química como la realidad del calentamiento. | R3, R8, R2 |
| **Concentración de los precursores**<br/>`molar_concentration` | mol/L | mix | Como en el calentamiento convencional, la concentración fija la sobresaturación y el número de núcleos; a ello se añade que una disolución más iónica absorbe más y se calienta más deprisa. Las comparaciones entre microondas y calentamiento convencional solo son válidas con concentración, volumen y perfil idénticos. | R7, R3 |
| **Relaciones molares de los reactivos (cationes, ligando, base, agente de superficie)**<br/>`molar_ratio` |  | mix | Las relaciones fijan la fase y la estequiometría como en la ruta convencional correspondiente; en las duraciones muy cortas del microondas, una desviación en la relación puede dejar intermedios sin transformar. Deben indicarse explícitamente, no solo como masas. | R2 |
| **Ligando, tensioactivo o polímero estabilizante (naturaleza, cantidad)**<br/>`capping_agent` |  | add | Los nanocristales coloidales preparados por microondas se basan en los mismos ligandos que con calentamiento convencional (oleilamina, ácido oleico, PVP); su cantidad fija el tamaño y la forma, y algunos ligandos polares contribuyen a la absorción. | R3, R7 |
| **Equipo (reactor específico monomodo o multimodo, horno doméstico modificado), marca y modelo**<br/>`microwave_reactor_type` |  | microwave_heating | Un horno doméstico no controla ni la temperatura ni la homogeneidad del campo: la potencia se trocea por ciclos, la posición del recipiente cuenta y la temperatura real se desconoce, lo que hace la síntesis difícilmente reproducible. Un reactor monomodo concentra el campo en un volumen pequeño; uno multimodo trata varios recipientes, con puntos calientes. El modelo permite averiguar el modo de medida de la temperatura y la potencia máxima. | R1, R2 |
| **Recipiente (abierto a reflujo o sellado; vidrio, PTFE, carburo de silicio; volumen)**<br/>`reactor_type` |  | microwave_heating | En recipiente sellado se supera el punto de ebullición bajo presión; en abierto, la temperatura queda limitada al reflujo. El material cuenta: un vial de carburo de silicio absorbe las microondas y calienta el medio por conducción, lo que suprime el efecto propio del campo y los puntos calientes (método de control de los efectos no térmicos). El volumen del recipiente fija además el llenado y la presión. | R6, R5 |
| **Temperatura de meseta (consigna alcanzada)**<br/>`temperature` | °C | microwave_heating | Cuando la temperatura interna se mide correctamente y la mezcla se agita, microondas y calentamiento convencional dan los mismos nanocristales de CuInS2 (fase, tamaño, distribución, propiedades ópticas): la temperatura es, pues, el parámetro que concentra lo esencial del efecto. Una síntesis descrita solo por una potencia no es reproducible. | R7, R4 |
| **Modo de medida de la temperatura (sensor de infrarrojos exterior, sonda de fibra óptica interna, termopar blindado)**<br/>`temperature_measurement_method` |  | microwave_heating | El sensor de infrarrojos lee la superficie exterior del vial: se retrasa o se equivoca en varias decenas de grados con los líquidos iónicos muy absorbentes, y sobrestima la temperatura en disolventes poco absorbentes (oleilamina, octadeceno), donde el vidrio se calienta más que el líquido. La sonda de fibra óptica sumergida da la temperatura real; existen modelos de calibración de IR frente a fibra. Muchos «efectos de microondas» publicados resultaron ser errores de temperatura. | R5, R4, R8, R9 |
| **Potencia de microondas (máxima o aplicada) y, en horno doméstico, ciclos de encendido/apagado**<br/>`power` | W | microwave_heating | A potencia constante o en horno doméstico, la potencia y el ciclo de trabajo son los únicos datos de calentamiento: deben indicarse con el volumen para estimar la velocidad de calentamiento. Con regulación de temperatura, la potencia máxima autorizada fija la velocidad de subida. La potencia por sí sola no fija la temperatura. | R2, R3, R1 |
| **Duración de la meseta a temperatura (y duración total de irradiación)**<br/>`duration` | min | microwave_heating | Se obtienen nanocristales de CuInS2 en 90 s en total; a estas escalas de tiempo, un minuto más cambia el tamaño en algunos nanómetros. Indicar si la duración anunciada incluye la rampa. | R7 |
| **Agitación durante la irradiación**<br/>`stirring_speed` | rpm | microwave_heating | El campo de una cavidad no es homogéneo: sin agitación eficaz se forman gradientes de temperatura en la mezcla, y son ellos, junto con una medida de temperatura exterior, los que explicaban diferencias de conversión atribuidas a efectos no térmicos. La agitación es, por tanto, una condición de reproducibilidad, no un detalle. | R4 |

### Recomendados (12)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **pH inicial en medio acuoso**<br/>`ph` |  | adjust_ph | En microondas hidrotermal, el pH controla la hidrólisis y la fase como en un autoclave convencional; cambia también la fuerza iónica y, por tanto, la absorción. No aplicable en disolvente orgánico. | R2 |
| **Volumen de mezcla de reacción irradiada**<br/>`volume` | mL | microwave_heating | La profundidad de penetración de las microondas es del orden del centímetro en disolventes absorbentes: un volumen mayor se calienta de forma menos uniforme y más lenta, lo que pesa en el escalado. A igual potencia, la velocidad de calentamiento depende directamente del volumen. | R2, R3 |
| **Grado de llenado del recipiente sellado**<br/>`fill_fraction` | % | microwave_heating | En un vial sellado condiciona la presión alcanzada a la temperatura objetivo y el margen de seguridad; los reactores específicos imponen un volumen mínimo y máximo por tamaño de vial. Rara vez se indica, pero se deduce del volumen de mezcla y del volumen del vial. | R1 |
| **Modo de regulación (temperatura impuesta con potencia variable, o potencia constante)**<br/>`heating_control_mode` |  | microwave_heating | Con regulación de temperatura, la potencia suministrada varía y es solo un dato secundario; a potencia constante, la temperatura depende del volumen, del disolvente y de la conductividad. El lector debe saber cuál de las dos magnitudes se impuso para interpretar la potencia y la temperatura anunciadas. | R1, R7 |
| **Frecuencia de la radiación**<br/>`frequency` | GHz | microwave_heating | La casi totalidad de los equipos funciona a 2,45 GHz; otras frecuencias (915 MHz, 5,8 GHz) cambian la profundidad de penetración y la absorción. Indicarla solo si no es la estándar, pero sin confundirla con la potencia. | R2 |
| **Tiempo o velocidad de subida hasta la meseta (rampa)**<br/>`heating_rate` | °C/min | microwave_heating | La subida en unas decenas de segundos es la principal ventaja del microondas: acerca la síntesis a una nucleación en ráfaga, como una inyección en caliente. En mesetas de pocos minutos, la rampa representa una parte importante del tiempo total y debe indicarse. | R3, R2 |
| **Presión máxima alcanzada o límite de seguridad del reactor**<br/>`pressure` | bar | microwave_heating | En recipiente sellado, la presión registrada por el reactor confirma la temperatura alcanzada y revela los desprendimientos gaseosos (descomposición de nitratos, de urea); solo se indica en uno de los cuatro pasos de microondas de las extracciones v2. | R1 |
| **Atmósfera del vial (aire, gas inerte) y desgasificación**<br/>`atmosphere` |  | microwave_heating | Las síntesis de nanocristales sensibles a la oxidación se realizan bajo gas inerte incluso en vial de microondas; el aire encerrado basta para oxidar precursores de baja valencia. Rara vez se declara. | R3 |
| **Enfriamiento al final de la irradiación (aire comprimido, enfriamiento pasivo, baño)**<br/>`cooling` |  | cool | Los reactores específicos enfrían con un chorro de aire comprimido en uno o dos minutos; un enfriamiento pasivo prolonga el crecimiento durante un tiempo comparable a la propia meseta cuando esta solo dura unos minutos. | R1 |
| **Separación (centrifugación, filtración, diálisis) y sus condiciones**<br/>`centrifuge_speed` | rpm | centrifuge | En los nanocristales y puntos de carbono preparados por microondas, la purificación (centrifugación, filtro, umbral de diálisis) selecciona la fracción que se mide después; sus condiciones forman parte de la definición del producto. | ninguna |
| **Disolventes de lavado y número de ciclos**<br/>`wash_solvent` |  | wash | El lavado elimina las sales o el exceso de ligando; cambia el contenido de ligando superficial y, por tanto, la dispersabilidad y las propiedades ópticas. | ninguna |
| **Modo y temperatura de secado**<br/>`drying_mode` |  | dry | El secado de un producto nanométrico condiciona su aglomeración y puede oxidarlo; se cita en aproximadamente la mitad de los pasos de secado de las extracciones v2. | ninguna |

## Resultados que registrar en el producto

- Rendimiento `yield` (%)

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **R1**: Revisión de referencia (de acceso gratuito en la editorial) sobre el calentamiento controlado por microondas: reactores monomodo y multimodo, recipientes sellados, regulación, fenómenos físicos y cuestión de los efectos de las microondas. Referencia de fondo sobre los equipos y la regulación.
- **R2**: Revisión de la síntesis inorgánica por microondas (óxidos, metales, calcogenuros): principios del calentamiento dieléctrico, papel del disolvente y de los precursores, parámetros de proceso. DOI visto en la bibliografía de R8.
- **R3**: Revisión crítica de los nanocristales coloidales por microondas; evalúa el papel específico de la irradiación (calentamiento flash, absorción selectiva por precursores y ligandos) y las condiciones de una comparación válida con el calentamiento convencional.
- **R4**: Con sondas de fibra óptica múltiples: una agitación insuficiente crea gradientes de temperatura debidos a las inhomogeneidades del campo, y los sensores IR exteriores se equivocan; a igual temperatura interna y con agitación, no hay ningún efecto no térmico.
- **R5**: Diferencias importantes entre un sensor IR exterior y una sonda de fibra óptica interna con un medio muy absorbente; un recipiente de carburo de silicio permite controlar la exotermia.
- **R6**: Las placas de carburo de silicio se calientan de forma rápida y homogénea bajo microondas y suavizan las inhomogeneidades del campo; muestra el efecto del material del recipiente sobre el calentamiento.
- **R7**: Con idénticos perfil de calentamiento, agitación, volumen y concentración, microondas y calentamiento convencional dan las mismas nanopartículas (fase, tamaño, distribución, óptica); tamaño de 3–10 nm según la duración, síntesis posible en 90 s.
- **R8**: Revisión en acceso abierto: en disolventes de baja tangente de pérdidas (oleilamina, octadeceno), el sensor IR sobrestima la temperatura de la disolución porque el vidrio se calienta más; se recomienda la medida con sonda de fibra óptica para la reproducibilidad.
- **R9**: Comparación de dos sensores IR con una sonda de fibra óptica interna y modelos estadísticos de calibración del IR frente a la temperatura real; muestra que la temperatura leída depende del sensor y del disolvente.

</details>
