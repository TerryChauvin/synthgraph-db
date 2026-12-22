<!-- langues --><p align="center"><a href="../../../en/grids/measurements/NMR.md">English</a> · <a href="../../../../grilles/mesures/NMR.md">Français</a> · <b>Español</b></p>

# Resonancia magnética nuclear en disolución y en estado sólido (MAS, relajación, difusión)

`NMR` · [Volver a las plantillas de medida](README.md)

> Describe el entorno de núcleos como 1H, 13C o 29Si, en disolución o en un sólido.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 9 esenciales, 7 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Harris R. K., Becker E. D., Cabral de Menezes S., Goodfellow R., Granger P., NMR nomenclature. Nuclear spin properties and conventions for chemical shifts (IUPAC Recommendations 2001), Pure and Applied Chemistry 73 (2001) 1795–1818. | recomendación | [enlace](https://publications.iupac.org/ci/2002/2403/pac_harris.html) | todavía no |
| R2 | Harris R. K. et al., Further conventions for NMR shielding and chemical shifts (IUPAC Recommendations 2008), Pure and Applied Chemistry 80 (2008) 59. | recomendación | [enlace](https://publications.iupac.org/pac/80/1/0059/index.html) | todavía no |
| R3 | Duer M. J., Introduction to Solid-State NMR Spectroscopy, Blackwell, Oxford, 2004. | libro de referencia | [enlace](https://search.worldcat.org/oclc/53178681) | todavía no |
| R4 | Morcombe C. R., Zilm K. W., Chemical shift referencing in MAS solid state NMR, Journal of Magnetic Resonance 162 (2003) 479–486. | artículo sobre el efecto de un parámetro | [enlace](https://scholarhub.vn/publication/Chemical-shift-referencing-in-MAS-solid-state-NMR/848bd873-ffd5-4bfd-99c4-aa39cdafd844) | todavía no |
| R5 | Bharti S. K., Roy R., Quantitative 1H NMR spectroscopy, TrAC Trends in Analytical Chemistry 35 (2012) 5–26. | revisión | sin enlace | todavía no |
| R6 | Price W. S., Pulsed-field gradient nuclear magnetic resonance as a tool for studying translational diffusion: Part 1. Basic theory, Concepts in Magnetic Resonance 9 (1997) 299–336 ; Part 2. Experimental aspects, Concepts in Magnetic Resonance 10 (1998) 197–237. | revisión | [DOI](https://doi.org/10.1002/(sici)1099-0534(1997)9:5<299::aid-cmr2>3.0.co;2-u) | todavía no |

## Explicación

Los núcleos con espín no nulo (1H, 13C, 29Si, 27Al, 31P, 7Li, 19F…) situados en un campo magnético intenso absorben radiofrecuencia a su frecuencia de Larmor, modulada por su entorno electrónico (desplazamiento químico) y sus acoplamientos. En disolución, las interacciones anisótropas se promedian con el movimiento y las señales son estrechas; en los sólidos se necesitan la rotación en el ángulo mágico (MAS) y secuencias de desacoplamiento o de polarización cruzada. La RMN identifica y cuantifica los entornos (ligandos de un MOF tras la digestión, sitios Qn de una sílice, Al tetraédrico y octaédrico de una zeolita) y mide dinámica y transporte (relajación, difusión con gradientes pulsados).

**Qué cubre la plantilla.** Incluidos: RMN en disolución 1D y 2D, RMN cuantitativa (qNMR) con patrón interno, RMN de sólidos con MAS (pulso directo, polarización cruzada, núcleos cuadrupolares), relaxometría, RMN con gradientes de campo pulsados (PFG) para la difusión, RMN a temperatura variable. Excluidos: EPR (plantilla EPR), IRM, relaxometría de poros a bajo campo si se usa como porosimetría (a tratar como variante).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Señal de RMN (desplazamiento químico, integral, anchura)** `nmr_signal` | ppm | Desplazamiento δ = (ν − νref)/νref × 10⁶ respecto a la referencia declarada (escala unificada de la IUPAC); la integral relativa mide la proporción de núcleos si la adquisición es cuantitativa (pulso directo, tiempo de espera ≥ 5 T1, sin efecto Overhauser). En los núcleos cuadrupolares, la posición del máximo no es el desplazamiento isótropo. | R1, R5, R3 |
| **Coeficiente de difusión (PFG o relajación)** `diffusion_coefficient` | m²/s | Ajuste de la atenuación del eco mediante ln(I/I0) = −γ²g²δ²(Δ − δ/3)D (Stejskal–Tanner), suponiendo una difusión libre e isótropa durante Δ; en un sólido o un medio poroso, D depende de Δ. Gradientes calibrados y temperatura controlada. | R6 |
| **Energía de activación del movimiento (difusión, saltos iónicos)** `activation_energy` | eV o kJ/mol | Pendiente de una representación de Arrhenius de D, de la anchura de señal o de la velocidad de relajación en función de 1/T. Supone un único mecanismo en el intervalo de temperatura; las temperaturas deben estar calibradas. | R6 |
| **Conductividad iónica estimada a partir de D** `conductivity` | S/cm | Relación de Nernst–Einstein σ = Nq²D/(kT), que supone iones independientes (razón de Haven igual a 1) y una concentración de portadores N conocida; el valor es una estimación que debe contrastarse con la impedancia. No se ha identificado en este lote ninguna fuente específica del método (por completar). |  |
| **Frecuencia de intento de los saltos iónicos** `hopping_attempt_frequency` | s−1 | Factor preexponencial obtenido al ajustar la velocidad de relajación espín-red en función de la temperatura con un modelo de tipo Bloembergen–Purcell–Pound, τc = τ0·exp(Ea/kT). Deben precisarse las hipótesis del modelo (espectro de movimiento, dimensionalidad). No se ha identificado en este lote ninguna fuente específica del método (por completar). |  |

## Ajustes

### Esenciales (9)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Núcleo observado**<br/>`nucleus` |  | adquisición | El núcleo define la información y la escala de desplazamiento; en los núcleos cuadrupolares (27Al, 23Na, 11B, 17O), la forma y la posición aparentes de las señales dependen del campo, lo que hace que el núcleo sea inseparable de la frecuencia. Siempre indicado en la muestra v2 (23 medidas de 23). | R1, R3 |
| **Campo del espectrómetro (frecuencia de 1H) o frecuencia del núcleo observado**<br/>`spectrometer_frequency` | MHz | instrumento | La resolución en ppm aumenta con el campo; en los núcleos cuadrupolares, el desplazamiento inducido de segundo orden varía con el inverso del cuadrado del campo, de modo que la posición de un pico de 27Al difiere entre 400 y 800 MHz. Los tiempos de relajación también dependen del campo, lo que importa para las energías de activación obtenidas a partir de T1. Indicado en 18 de 23 medidas v2. | R3, R1 |
| **Disolvente deuterado (y concentración) o rotor (diámetro, material) para sólidos**<br/>`solvent_or_rotor` |  | muestra | En disolución, el desplazamiento químico depende del disolvente, de la concentración y del pH (D2O/NaOD para digerir un MOF); los residuos de disolvente no deuterado y el agua pueden enmascarar señales. En estado sólido, el diámetro del rotor fija la velocidad de giro máxima y la cantidad de muestra, y por tanto la sensibilidad. Indicado en 17 de 23 medidas v2. | R2, R3 |
| **Velocidad de giro en el ángulo mágico**<br/>`mas_spinning_rate`<br/>*solo si: RMN de sólidos con giro en el ángulo mágico* | kHz | adquisición | El giro promedia la anisotropía del desplazamiento químico y los acoplamientos dipolares; si es demasiado lento, deja bandas laterales de giro que pueden confundirse con sitios; además, calienta la muestra por fricción, lo que desvía las medidas a temperatura variable. Duer describe los regímenes de giro y la polarización cruzada con MAS. Esencial en estado sólido; a menudo queda escondida en la descripción del rotor. | R3 |
| **Referencia de desplazamiento químico (TMS, DSS, adamantano, referencia secundaria) y modo (interna, externa, Ξ)**<br/>`calibration_reference` | ppm | calibración | La IUPAC recomienda una escala unificada referida a la señal de 1H del TMS, y los demás núcleos se referencian mediante la razón de frecuencias Ξ; las diferencias de referencia entre TMS y DSS o entre referencias secundarias de sólidos alcanzan varias décimas de ppm. Morcombe y Zilm demuestran que la referenciación externa de los espectros MAS (adamantano) es reproducible a ±0,03 ppm si se hace correctamente. Indicada en 12 medidas v2 (fuera de plantilla). | R1, R2, R4 |
| **Secuencia de pulsos (pulso directo, polarización cruzada y tiempo de contacto, eco, PFG) y ángulo de pulso**<br/>`pulse_sequence` |  | adquisición | En polarización cruzada, la intensidad de cada sitio depende de su proximidad a los protones y del tiempo de contacto: un espectro de 29Si o 13C con polarización cruzada no es cuantitativo, mientras que un pulso directo con un tiempo de espera suficiente sí lo es. Una distribución Q3/Q4 o un contenido de grupos injertados solo se entienden conociendo la secuencia. Indicada en 16 medidas v2 (fuera de plantilla). | R3, R5 |
| **Tiempo de reciclaje entre adquisiciones (y T1 medido o estimado)**<br/>`recycle_delay` | s | adquisición | Para un resultado cuantitativo, el tiempo de espera debe ser unas cinco veces el T1 más largo (magnetización recuperada en más del 99 %); un tiempo corto subestima los sitios de relajación lenta, algo frecuente en 29Si, donde T1 alcanza cientos de segundos. Bharti y Roy detallan estas condiciones para la RMN de 1H cuantitativa. El tiempo de espera rara vez se indica, aunque condiciona toda proporción de sitios. | R5, R3 |
| **Temperatura de la muestra (calibrada)**<br/>`measurement_temperature` | K | adquisición | Los desplazamientos, anchuras, tiempos de relajación y coeficientes de difusión dependen de la temperatura; las energías de activación obtenidas de una serie a distintas temperaturas requieren una temperatura real calibrada (el giro MAS calienta la muestra por encima de la consigna). Price señala el control de la temperatura entre las dificultades prácticas de la PFG. Indicada en 4 medidas v2 (fuera de plantilla). | R6, R3 |
| **Tiempo de difusión Δ y duración de los gradientes δ (PFG)**<br/>`diffusion_time`<br/>*solo si: RMN de difusión (DOSY, PFG)* | ms | adquisición | En la ecuación de Stejskal–Tanner, la atenuación depende de γ²g²δ²(Δ − δ/3)D; en un medio poroso o granular, el coeficiente aparente varía con Δ (difusión restringida, intercambios entre granos), de modo que un valor sin Δ no es transferible. Esencial en PFG; citado en 2 medidas v2 (fuera de plantilla). | R6 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Desacoplamiento heteronuclear (tipo, potencia)**<br/>`decoupling` | kHz | adquisición | Sin desacoplamiento de protones, las señales de 13C o 29Si de un sólido se ensanchan por los acoplamientos dipolares; en disolución, desacoplar durante el tiempo de reciclaje introduce un efecto Overhauser nuclear que hace que las integrales de 13C no sean cuantitativas. Rara vez se precisa. | R3, R5 |
| **Número de adquisiciones acumuladas**<br/>`number_of_scans` |  | adquisición | La relación señal/ruido crece como la raíz del número de adquisiciones; en núcleos poco abundantes (29Si, 13C natural) o poco concentrados, condiciona la detección de sitios minoritarios y la incertidumbre de las integrales. | R5 |
| **Intensidad máxima de los gradientes y su calibración**<br/>`gradient_strength` | T/m | calibración | El coeficiente de difusión se calcula a partir de g²: un error de calibración del 5 % en g da un 10 % en D. Price dedica parte de su segundo artículo a la calibración de los gradientes y a las corrientes de Foucault. | R6 |
| **Patrón interno de cuantificación (naturaleza, masa, pureza)**<br/>`internal_standard` |  | calibración | En RMN cuantitativa (contenido de ligando de un MOF digerido, razón de ligandos mixtos, rendimiento de una reacción), la cantidad se deduce de la razón de integrales respecto a la de un patrón pesado; su pureza y su propio tiempo de relajación cuentan tanto como los del analito. El nombre existe en el vocabulario para la cromatografía; hay que ampliar su definición. | R5 |
| **Preparación (digestión del sólido, masa, secado, llenado del rotor, atmósfera)**<br/>`sample_preparation` |  | muestra | Un MOF o un híbrido suele disolverse en un ácido o una base deuterados antes de la RMN en disolución: las condiciones de digestión no deben degradar el ligando. En estado sólido, el agua adsorbida cambia los desplazamientos (27Al, 1H) y la movilidad; un rotor mal llenado gira mal. Rara vez se describe. | R3, R5 |
| **Procesado (ensanchamiento exponencial, relleno con ceros, fase, línea base)**<br/>`spectral_processing` |  | tratamiento de datos | Un ensanchamiento de línea de unas decenas de Hz mejora el ruido pero fusiona señales próximas; una línea base mal corregida cambia las integrales en varios puntos porcentuales, lo que importa en los análisis cuantitativos. Rara vez se describe. | R5 |
| **Descomposición de señales o ajuste de las curvas de relajación y difusión**<br/>`fitting` |  | tratamiento de datos | Las proporciones de sitios (Qn, Al(IV)/Al(VI)) proceden de una descomposición cuyo número de componentes, formas de línea y, en los cuadrupolares, modelo de forma de señal condicionan el resultado; los coeficientes de difusión y los T1 proceden de ajustes mono o multiexponenciales. Sin el modelo, los valores no se pueden rehacer. | R3, R6 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Recomendaciones de la IUPAC: escala unificada de desplazamiento químico referida al 1H del TMS mediante la razón Ξ, definición de δ, datos de espín de los isótopos. Reproducido en Solid State NMR 22 (2002) 458–483, DOI 10.1006/snmr.2002.0063.
- **R2**: Primeras recomendaciones de la IUPAC para referenciar e informar los desplazamientos químicos en sólidos (MAS), escritas junto con Zilm. No se han recogido la lista completa de autores ni las páginas finales.
- **R3**: Manual de RMN de sólidos: giro en el ángulo mágico, polarización cruzada, desacoplamiento, núcleos cuadrupolares. Base para la parte de sólidos de la plantilla.
- **R4**: Calibra el adamantano como referencia externa de 13C en sólidos, relaciona las escalas TMS y DSS y demuestra que la referenciación externa es reproducible a ±0,03 ppm con las correcciones de susceptibilidad.
- **R5**: Revisión sobre RMN cuantitativa: tiempo de reciclaje y T1, ángulo de pulso, patrones internos y externos, procesado e integración. Las condiciones generales (tiempo de espera ≥ 5 T1) valen para otros núcleos.
- **R6**: Teoría de la atenuación del eco por difusión (Stejskal–Tanner) y aspectos prácticos: corrientes de Foucault, calibración de gradientes, gradientes internos, control de la temperatura. El DOI es el de la parte 1.

</details>
