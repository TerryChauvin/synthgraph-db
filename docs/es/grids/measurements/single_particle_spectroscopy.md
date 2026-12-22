<!-- langues --><p align="center"><a href="../../../en/grids/measurements/single_particle_spectroscopy.md">English</a> · <a href="../../../../grilles/mesures/single_particle_spectroscopy.md">Français</a> · <b>Español</b></p>

# Espectroscopia de fotoluminiscencia de partículas individuales (correlación de fotones, espectroscopia anunciada)

`single_particle_spectroscopy` · [Volver a las plantillas de medida](README.md)

> Mide la luz emitida por una sola partícula cada vez.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 5 recomendados |
| **Fuentes** | 3, de las cuales 0 verificadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Lubin G. et al., Resolving the controversy in biexciton binding energy of cesium lead halide perovskite nanocrystals through heralded single-particle spectroscopy, ACS Nano (2021). | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsnano.1c06624) | todavía no |
| R2 | Nair G., Zhao J., Bawendi M. G., Biexciton quantum yield of single semiconductor nanocrystals from photon statistics, Nano Letters 11 (2011) 1136–1140. | artículo fundacional | [DOI](https://doi.org/10.1021/nl104054t) | todavía no |
| R3 | Nirmal M., Dabbousi B. O., Bawendi M. G., Macklin J. J., Trautman J. K., Harris T. D., Brus L. E., Fluorescence intermittency in single cadmium selenide nanocrystals, Nature 383 (1996) 802–804. | artículo fundacional | [DOI](https://doi.org/10.1038/383802a0) | todavía no |

## Explicación

Nanocristales muy diluidos en una matriz se observan uno a uno en un microscopio confocal o invertido de gran apertura numérica, con excitación láser pulsada; los fotones emitidos se cuentan con detectores de fotones individuales con marcado temporal (fotodiodos de avalancha, matrices SPAD). La correlación de segundo orden de los tiempos de llegada g(2)(τ), medida en un montaje de Hanbury Brown y Twiss, demuestra que se observa un único emisor (antiagrupamiento, g(2)(0) < 0,5) y da la relación de los rendimientos del biexcitón y del excitón; la llamada espectroscopia anunciada aísla las cascadas biexcitón–excitón y obtiene de ellas la energía de enlace del biexcitón partícula a partícula. Las trazas de intensidad revelan el parpadeo.

**Qué cubre la plantilla.** Incluye: espectros, decaimientos y g(2) de nanocristales, puntos cuánticos, centros de color o moléculas aisladas, a temperatura ambiente o en frío; trazas de parpadeo; espectroscopia anunciada con matriz SPAD. Excluye: fotoluminiscencia de conjunto (plantilla PL), microscopía de fluorescencia de imagen biológica, catodoluminiscencia.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Energía de enlace del biexcitón** `biexciton_binding_energy` | meV | Diferencia entre la energía de emisión del excitón y la del biexcitón, leídas en los espectros de los primeros y segundos fotones de las cascadas aisladas por espectroscopia anunciada (positiva para una interacción atractiva). Hipótesis: una sola partícula (criterio de g(2) filtrada), cascadas biexcitón–excitón correctamente separadas de los triones y de los estados de orden superior (⟨N⟩ bajo). Debe darse por partícula o como media con dispersión y número de partículas. | R1 |
| **Correlación de segundo orden a retardo nulo g(2)(0), filtrada o no** `photon_antibunching_g2` |  | Área del pico central del histograma de retardos entre fotones dividida por el área media de los picos laterales (excitación pulsada). Con excitación débil, g(2)(0) se aproxima a la relación de los rendimientos cuánticos del biexcitón y del excitón (Nair et al.); la versión filtrada en el tiempo descarta los multiexcitones y sirve de criterio de partícula única. | R2, R1 |
| **Energía de emisión de una partícula** `PL_emission_peak` | eV | Máximo ajustado del espectro de una partícula; refleja su grado de confinamiento (tamaño) y sirve para correlacionar las demás magnitudes partícula a partícula. | R1 |
| **Anchura de línea de una partícula** `FWHM` | meV | Anchura de la lorentziana ajustada; ensanchamiento homogéneo y difusión espectral durante la adquisición, sin ensanchamiento inhomogéneo de conjunto. Depende de la temperatura y del tiempo de adquisición. | R1 |
| **Tiempo de vida de una partícula (excitón, biexcitón)** `PL_lifetime` | ns | Ajuste de los histogramas de retardos fotón–impulso, tras una eventual selección por intensidad (estados encendidos) o por orden del fotón en la cascada. Resolución limitada por la respuesta temporal del montaje. | R1 |
| **Traza de intensidad y parpadeo** `PL_intensity` | cuentas/s | Intensidad en función del tiempo por intervalos (10 ms a 1 s); Nirmal et al. mostraron que la emisión de un nanocristal individual se enciende y se apaga de forma intermitente, algo que una medida de conjunto no ve. Las estadísticas (fracción de tiempo encendido) dependen de la anchura de los intervalos y del umbral elegido. | R3 |

## Ajustes

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Longitud de onda del láser de excitación**<br/>`excitation_wavelength` | nm | adquisición | Fija la sección eficaz de absorción y, por tanto, la relación entre potencia y número medio de excitaciones, así como la energía en exceso depositada (calentamiento, fotoionización). Siempre indicada en las 4 medidas v2. | R1, R2 |
| **Frecuencia de repetición del láser pulsado**<br/>`excitation_repetition_rate` | MHz | adquisición | El intervalo entre impulsos (200 ns a 5 MHz) debe superar con creces el tiempo de vida del excitón para que cada cascada se atribuya a un impulso; fija además la ventana disponible para el filtrado temporal y la normalización de g(2) sobre los picos laterales. | R1, R2 |
| **Potencia de excitación (media, en el plano de la muestra)**<br/>`laser_power` | µW | adquisición | A alta potencia aparecen estados multiexcitónicos de orden superior y la partícula se degrada deprisa; Nair et al. obtienen el rendimiento del biexcitón de una medida con excitación débil precisamente para evitar el fotoblanqueo. La potencia sola no se traslada de un montaje a otro: también se necesita el número medio de excitaciones por impulso. | R2, R1 |
| **Número medio de excitaciones absorbidas por partícula y por impulso ⟨N⟩, y método de estimación**<br/>`average_excitation_number` |  | adquisición | Es la magnitud transferible entre laboratorios: g(2)(0) y la proporción de cascadas dependen de ⟨N⟩ a través de la estadística de Poisson. Lubin et al. lo mantienen por debajo de 0,4 para limitar la degradación y la excitación de estados de orden superior, y describen su estimación en el anexo. Rara vez se indica fuera de los artículos especializados. | R1, R2 |
| **Detectores de fotones individuales (fotodiodos de avalancha, matriz SPAD, eficiencia, fluctuación temporal)**<br/>`detector` |  | instrumento | La eficiencia de detección depende de la longitud de onda (la mitad en el pico de CsPbI3 que en el de CsPbBr3 para la matriz de Lubin et al.), lo que cambia la estadística acumulada por partícula; la fluctuación temporal limita la resolución de los decaimientos y de g(2); el tiempo muerto y la diafonía entre píxeles crean falsas coincidencias. | R1 |
| **Ventana temporal de selección de fotones (respecto al impulso)**<br/>`time_gate` | ns | tratamiento de datos | La g(2)(0) filtrada (fotones que llegan de 1 a 30 ns tras el impulso en Lubin et al.) descarta la emisión rápida de los multiexcitones y sirve de criterio de partícula única; el valor obtenido depende directamente de los límites de la ventana. Indicada en las 4 medidas v2. | R1 |
| **Criterio para aceptar una partícula como única (umbral de g(2)(0) o de g(2)(0) filtrada)**<br/>`single_particle_criterion` |  | tratamiento de datos | Dos partículas vecinas en el punto de excitación simulan un biexcitón; el umbral elegido sobre la g(2)(0) filtrada elimina estos agregados, pero un umbral demasiado estricto selecciona también las partículas según su rendimiento de biexcitón. El criterio condiciona por tanto la población descrita por las estadísticas publicadas. | R1, R2 |
| **Número de partículas medidas y retenidas**<br/>`particles_counted` |  | adquisición | Las magnitudes varían mucho de una partícula a otra (energía de enlace del biexcitón de 10 ± 6 meV para CsPbBr3, rendimiento del biexcitón muy disperso en Nair et al.): una media solo tiene sentido junto con el número de partículas y la dispersión. El nombre existe en el vocabulario para las distribuciones de tamaño; su definición debe ampliarse. | R1, R2 |
| **Dilución y depósito (matriz polimérica, concentración, sustrato, encapsulado)**<br/>`sample_preparation` |  | muestra | La dilución debe dejar menos de una partícula por punto; la matriz (PMMA al 3 % en tolueno, depositado por centrifugación sobre cubreobjetos en Lubin et al.) protege más o menos del oxígeno y de la humedad y modifica el parpadeo y la estabilidad. Indicada en 2 medidas v2 (fuera de plantilla). | R1, R3 |
| **Temperatura de medida (ambiente o criogénica)**<br/>`measurement_temperature` | K | adquisición | A baja temperatura, las líneas de una partícula individual se estrechan en varios órdenes de magnitud y aparece la estructura fina; a temperatura ambiente domina el ensanchamiento por fonones y solo es accesible una energía media por partícula, de ahí el interés de la espectroscopia anunciada. Una energía de enlace medida a 4 K y a 295 K no se compara directamente. | R1 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Montaje (microscopio, objetivo, espectrómetro, electrónica de marcado temporal)**<br/>`instrument_model` |  | instrumento | Estos montajes se construyen en el laboratorio: la combinación de microscopio, filtros dicroicos, espectrómetro y electrónica (convertidores tiempo-digital) fija la eficiencia de recogida, la resolución espectral y la respuesta temporal (unos 180 ps de anchura a media altura en el montaje de Lubin et al.). Su descripción detallada es la única forma de reproducir la medida. | R1 |
| **Objetivo (aumento, apertura numérica, inmersión)**<br/>`objective_numerical_aperture` |  | instrumento | La apertura numérica fija la fracción de fotones recogidos y el tamaño del punto de excitación y, por tanto, el número medio de excitaciones por impulso a una potencia dada y el tiempo de adquisición necesario antes de la fotodegradación. Las medidas de referencia utilizan un objetivo de inmersión de apertura 1,3–1,4. | R1 |
| **Tiempo de adquisición por partícula**<br/>`exposure_time` | min | adquisición | La precisión de g(2) y de los espectros anunciados crece con el número de pares detectados y, por tanto, con la duración (5 min por partícula en Lubin et al.), pero las partículas poco estables se degradan antes del final; las partículas perdidas sesgan la muestra hacia las más estables. | R1 |
| **Resolución espectral (dispersión por píxel, anchura de rendija)**<br/>`spectral_resolution` | nm | instrumento | Unos 1,5 nm por píxel en la matriz SPAD de Lubin et al.: la energía de enlace del biexcitón (unos pocos meV) se obtiene ajustando dos espectros, y su precisión depende de la resolución y del número de fotones. Indicada en 2 medidas v2 (fuera de plantilla). | R1 |
| **Ajuste de los espectros anunciados y normalización de g(2) (forma de línea, área de los picos laterales)**<br/>`fitting` |  | tratamiento de datos | La energía de enlace es la diferencia entre los máximos de los espectros ajustados del biexcitón y del excitón (lorentzianas en Lubin et al.); g(2)(0) se calcula normalizando el pico central con los picos laterales. Estas elecciones cambian los valores en unos pocos meV y unas centésimas. Citado en 2 medidas v2 (fuera de plantilla). | R1, R2 |

<details>
<summary>Lo que aporta cada fuente (3)</summary>

- **R1**: Artículo del corpus (PMC8717625) que describe en detalle el montaje (microscopio invertido, objetivo ×100 1,3 NA, láser de 470 nm a 5 MHz, matriz SPAD de 512 píxeles, respuesta de unos 180 ps), el criterio de g(2)(0) filtrada (1–30 ns), ⟨N⟩ < 0,4, la preparación en PMMA y la obtención de la energía de enlace. Solo se ha recogido el primer autor: lista por completar. No se ha encontrado ningún manual de espectroscopia de partículas individuales; este artículo y R2 sirven de referencia de método.
- **R2**: Relaciona la amplitud del pico central de g(2) con excitación débil con la relación de los rendimientos del biexcitón y del excitón; muestra la gran dispersión de esta relación de una partícula a otra.
- **R3**: Descubrimiento del parpadeo de nanocristales individuales con excitación continua (tiempo característico de unos 0,5 s), invisible en las medidas de conjunto.

</details>
