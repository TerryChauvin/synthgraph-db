<!-- langues --><p align="center"><a href="../../../en/grids/measurements/Raman.md">English</a> · <a href="../../../../grilles/mesures/Raman.md">Français</a> · <b>Español</b></p>

# Espectroscopia Raman (micro-Raman)

`Raman` · [Volver a las plantillas de medida](README.md)

> Detecta las vibraciones de los enlaces con un láser: fases, defectos de los carbonos, tensiones.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 4 esenciales, 11 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Ferrari A. C., Robertson J., Interpretation of Raman spectra of disordered and amorphous carbon, Physical Review B 61 (2000) 14095–14107. | artículo fundacional | [DOI](https://doi.org/10.1103/PhysRevB.61.14095) | todavía no |
| R2 | Ferrari A. C., Robertson J., Resonant Raman spectroscopy of disordered, amorphous, and diamondlike carbon, Physical Review B 64 (2001) 075414. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1103/PhysRevB.64.075414) | todavía no |
| R3 | Cançado L. G., Jorio A., Martins Ferreira E. H., Stavale F., Achete C. A., Capaz R. B., Moutinho M. V. O., Lombardo A., Kulmala T. S., Ferrari A. C., Quantifying defects in graphene via Raman spectroscopy at different excitation energies, Nano Letters 11 (2011) 3190–3196. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/nl201432g) | todavía no |
| R4 | Pimenta M. A., Dresselhaus G., Dresselhaus M. S., Cançado L. G., Jorio A., Saito R., Studying disorder in graphite-based systems by Raman spectroscopy, Physical Chemistry Chemical Physics 9 (2007) 1276–1291. | revisión | [DOI](https://doi.org/10.1039/b613962k) | todavía no |
| R5 | ASTM E1840-96(2022), Standard Guide for Raman Shift Standards for Spectrometer Calibration, ASTM International, 2022. | norma | [DOI](https://doi.org/10.1520/E1840-96R22) | todavía no |
| R6 | ASTM E2911-23, Standard Guide for Relative Intensity Correction of Raman Spectrometers, ASTM International, 2023. | norma | [enlace](https://store.astm.org/e2911-23.html) | todavía no |
| R7 | Alim K. A., Fonoberov V. A., Shamsa M., Balandin A. A., Micro-Raman investigation of optical phonons in ZnO nanocrystals, Journal of Applied Physics 97 (2005) 124313. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1063/1.1944222) | todavía no |

## Explicación

Un láser monocromático excita la muestra; una pequeña fracción de la luz dispersada ha perdido (Stokes) o ganado (anti-Stokes) la energía de un modo de vibración que hace variar la polarizabilidad. El espectro, en desplazamiento Raman (cm−1), identifica las fases (huella de los polimorfos de óxidos), informa sobre el orden de los carbonos (bandas D y G), el número de capas de un material 2D, las tensiones y el dopado. La medida suele hacerse bajo microscopio, sobre un punto del orden del micrómetro, lo que la hace local y sensible al calentamiento por el láser.

**Qué cubre la plantilla.** Incluidos: Raman dispersivo bajo microscopio, Raman por transformada de Fourier (1064 nm), Raman resonante, cartografía Raman, Raman en función de la temperatura. Excluidos: dispersión Raman mejorada en superficie (SERS) cuando sirve como ensayo de detección de un analito (a tratar como ensayo), fotoluminiscencia registrada en un espectrómetro Raman (plantilla PL), infrarrojo (plantilla FTIR).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Banda Raman (posición, asignación)** `raman_band` | cm−1 | Posición del máximo o del centro ajustado, referida al eje calibrado; asignación por comparación con los espectros de referencia de la fase. Hipótesis: eje calibrado, sin desplazamiento por calentamiento láser (control a varias potencias), sin tensión del sustrato. | R5, R7 |
| **Razón de intensidades de las bandas D y G de los carbonos** `raman_ID_IG` |  | Razón de las alturas o de las áreas de las bandas D (hacia 1350 cm−1) y G (hacia 1580–1600 cm−1) tras la descomposición. En un grafito nanocristalino, el tamaño de cristalito La se obtiene de una relación empírica inversamente proporcional a la razón, con una constante que depende de la longitud de onda; en el grafeno, la distancia entre defectos LD depende además de E_L (Cançado et al. 2011). En los carbonos muy desordenados, la relación se invierte (trayectoria de amorfización de Ferrari y Robertson): una misma razón corresponde a dos niveles de desorden. | R1, R3, R4 |
| **Anchura a media altura de una banda Raman** `FWHM` | cm−1 | Anchura de la componente ajustada, ensanchada por la resolución del equipo. Sirve como indicador de desorden (anchura de G) o de tamaño (confinamiento); un ensanchamiento simétrico puede deberse al calentamiento; uno asimétrico, al confinamiento o al acoplamiento electrón-fonón. | R1, R7 |
| **Fase identificada por su huella Raman** `phase` |  | Presencia de las bandas características de un polimorfo (anatasa, rutilo; fases de MoS2; carbonatos) comparadas con espectros de referencia. Local (punto de 1 µm) y sensible a fases mal cristalizadas que la difracción no ve; el calentamiento láser puede crear la fase observada. | R7, R4 |
| **Grado de orden o de cristalinidad obtenido por Raman** `crystallinity` |  | Cualitativo o semicuantitativo: anchura y posición de G, razón ID/IG, presencia de la banda 2D en los carbonos. Supone un modelo de orden adaptado al régimen (nanocristalino o amorfo) según Ferrari y Robertson. | R1, R2 |
| **Número de capas de un material 2D** `thickness_layers` | capas | Forma y anchura de la banda 2D, razón I2D/IG en el grafeno; separación entre dos modos en los dicalcogenuros. Hipótesis: misma longitud de onda que la calibración, efecto del sustrato y del dopado controlado; Pimenta et al. resumen la identificación monocapa/multicapa. | R4 |

## Ajustes

### Esenciales (4)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Longitud de onda del láser de excitación**<br/>`excitation_wavelength` | nm | adquisición | En los carbonos, la posición de la banda D y la razón ID/IG dependen de la energía del láser (la razón varía como E_L^−4 para una misma densidad de defectos según Cançado et al.); en los semiconductores, una excitación cercana a la banda prohibida vuelve resonante la dispersión y cambia las intensidades relativas y el calentamiento. Una excitación visible sobre un material luminiscente puede ahogar el espectro en la fluorescencia. Indicada en 7 de 9 medidas v2. | R2, R3, R7 |
| **Potencia del láser sobre la muestra (tras los filtros) y densidad de potencia**<br/>`laser_power` | mW | adquisición | Los polvos nanométricos y los óxidos conducen mal el calor: un punto de 1 µm y unos pocos mW pueden calentarlos varios cientos de grados. Alim et al. atribuyen al calentamiento local, y no al confinamiento de fonones, desplazamientos de hasta 14 cm−1 hacia el rojo en nanocristales de ZnO; el calentamiento también puede transformar una fase (anatasa en rutilo, oxidación de un sulfuro). Los autores de referencia sobre el grafeno trabajan por debajo de 1 mW para evitarlo. La potencia solo se indica en 3 de 9 medidas v2. | R7, R3 |
| **Calibración en número de ondas (silicio a 520,7 cm−1, líneas de lámpara, patrones ASTM E1840)**<br/>`instrument_standard` |  | calibración | Los artículos interpretan desplazamientos de unos pocos cm−1 (tensión, dopado, tamaño, sustitución); sin una calibración reciente del eje de número de ondas, una deriva del equipo de la misma magnitud es indistinguible del efecto. ASTM E1840 proporciona desplazamientos de referencia de compuestos puros, útiles cuando la longitud de onda exacta del láser es incierta. Casi nunca se informa. | R5 |
| **Descomposición de bandas (número de bandas, formas lorentziana, gaussiana o BWF, alturas o áreas)**<br/>`fitting`<br/>*solo si: se informa una deconvolución o una razón de intensidades (ID/IG…)* |  | tratamiento de datos | La razón ID/IG puede ser de alturas o de áreas, y la región de 1000–1700 cm−1 de los carbonos desordenados se descompone en entre dos y cinco bandas según los autores; estas elecciones cambian claramente el valor, de modo que dos razones publicadas solo se comparan con el mismo método. Ferrari y Robertson definen los parámetros que hay que extraer (posiciones, anchuras, razón de intensidades) y su relación con la estructura. El ajuste rara vez se describe. | R1, R4 |

### Recomendados (11)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Espectrómetro (fabricante, modelo), red y detector**<br/>`instrument_model` |  | instrumento | La red (líneas por mm) y la focal fijan la dispersión y la resolución; el detector fija la respuesta espectral, de ahí intensidades relativas distintas de un equipo a otro, que ASTM E2911 propone corregir. El modelo casi siempre se indica, la red rara vez. | R6 |
| **Objetivo (aumento, apertura numérica) y tamaño del punto**<br/>`objective_magnification` |  | instrumento | El objetivo fija el tamaño del punto (alrededor de 1 µm con un ×100) y, por tanto, la densidad de potencia a igual potencia, así como el volumen sondeado; un ×50 de larga distancia de trabajo reparte la potencia sobre un área mayor. Sin él, la potencia sola no permite estimar el calentamiento. Indicado en 2 medidas v2 (fuera de plantilla). | R3, R7 |
| **Corrección de la respuesta espectral en intensidad (patrones NIST SRM 224x, lámpara calibrada)**<br/>`intensity_axis_correction` |  | calibración | La transmisión de la óptica y la eficiencia del detector varían con la longitud de onda: dos equipos dan razones de intensidades distintas para la misma muestra. ASTM E2911 describe la corrección con los vidrios luminiscentes del NIST. Importa cuando se comparan razones de bandas alejadas (ID/IG e I2D/IG) entre laboratorios. | R6 |
| **Resolución espectral (red, rendija)**<br/>`spectral_resolution` | cm⁻¹ | instrumento | Una resolución de 1 a 4 cm−1 basta para la mayoría de las bandas de sólidos; una resolución más gruesa ensancha las bandas finas, lo que falsea las anchuras a media altura usadas como indicadores de orden o de tamaño, e impide separar D' de G en los carbonos. | R4, R3 |
| **Intervalo de desplazamiento Raman registrado**<br/>`wavenumber_range` | cm⁻¹ | adquisición | Los modos de red de los óxidos y calcogenuros suelen estar por debajo de 200 cm−1, accesibles solo con filtros de rechazo adecuados; la banda 2D de los carbonos (hacia 2700 cm−1), indispensable para contar las capas, queda fuera de una ventana centrada en 1000–1800 cm−1. El intervalo indica qué significa la ausencia de una banda. | R4 |
| **Tiempo de adquisición por espectro**<br/>`exposure_time` | s | adquisición | El tiempo de exposición fija la señal recogida, pero también la dosis recibida: un material fotosensible o frágil (MOF, polímero, óxido de grafeno) puede evolucionar durante la adquisición. Se indica en 3 medidas v2 (fuera de plantilla). | R7 |
| **Número de acumulaciones por espectro**<br/>`number_of_scans` |  | adquisición | La acumulación mejora la relación señal/ruido y permite eliminar los rayos cósmicos comparando las adquisiciones; también multiplica la dosis. Junto con el tiempo de exposición, condiciona la detección de las bandas débiles (D' y D3 en los carbonos, fases minoritarias). | R4 |
| **Número de puntos o zonas medidos (cartografía)**<br/>`replicates` |  | adquisición | El punto de 1 µm solo ve una parte ínfima de un polvo o una película: una razón ID/IG o una fase minoritaria varían de un punto a otro. Un único espectro presentado como representativo no dice nada de la dispersión; la media y la desviación estándar en varios puntos, o un mapa, sí. Rara vez se indica. | R4 |
| **Preparación (polvo prensado, depósito sobre portaobjetos o sustrato, película transferida, encapsulación)**<br/>`sample_preparation` |  | muestra | El sustrato (Si/SiO2, vidrio, metal) añade sus bandas y modula las intensidades de los materiales 2D por interferencias; un polvo compactado evacua mejor el calor que uno suelto. En materiales sensibles al aire, la encapsulación evita la oxidación fotoinducida. | R3, R7 |
| **Temperatura de medida (ambiente o platina calefactora/refrigerada)**<br/>`measurement_temperature` | K | adquisición | Las posiciones y anchuras de las bandas varían con la temperatura (anarmonicidad); una medida en función de la temperatura sirve además para calibrar el calentamiento por el láser. La razón anti-Stokes/Stokes da la temperatura local real, a menudo superior a la consigna. | R7 |
| **Tratamientos (sustracción del fondo de fluorescencia, eliminación de rayos cósmicos, normalización)**<br/>`spectral_processing` |  | tratamiento de datos | El fondo de fluorescencia, a menudo importante en carbonos dopados y materiales orgánicos, se sustrae con un polinomio o una línea base cuya elección cambia las áreas y las razones de bandas. La normalización (a G, a la banda más intensa) condiciona las comparaciones de intensidad entre muestras. | R4, R2 |

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Modelo en tres etapas que relaciona las posiciones, intensidades y anchuras de las bandas D y G con el orden de los carbonos; referencia para interpretar ID/IG.
- **R2**: Dispersión de las bandas con la longitud de onda de excitación (785 a 229 nm): muestra que la posición de D y la razón ID/IG dependen del láser.
- **R3**: Relación entre ID/IG, densidad de defectos y energía del láser; medidas a aproximadamente 1 mW para evitar el calentamiento, punto de unos 1 µm con un ×100.
- **R4**: Revisión de las bandas D, D' y G' (2D), de la relación empírica entre tamaño de cristalito y razón de intensidades, y de la identificación monocapa/multicapa. No se ha encontrado ningún manual de Raman de acceso abierto para materiales en general.
- **R5**: Desplazamientos Raman de referencia de compuestos puros (promedios de siete laboratorios) para calibrar el eje de número de ondas.
- **R6**: Corrección de la respuesta espectral en intensidad con los patrones NIST SRM 2241 a 2246 o una fuente calibrada, y validación de la corrección.
- **R7**: Muestra que incluso un láser UV poco potente calienta intensamente nanocristales de ZnO (desplazamientos de hasta 14 cm−1) y que estos desplazamientos no proceden del confinamiento; la excitación no resonante no calienta de forma apreciable.

</details>
