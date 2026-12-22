<!-- langues --><p align="center"><a href="../../../en/grids/measurements/SAXS.md">English</a> · <a href="../../../../grilles/mesures/SAXS.md">Français</a> · <b>Español</b></p>

# Dispersión de rayos X a ángulos pequeños (SAXS, USAXS)

`SAXS` · [Volver a las plantillas de medida](README.md)

> Mide tamaños y organizaciones de unos 1 a 100 nm en toda la muestra.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 6 recomendados |
| **Fuentes** | 9, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| S1 | Glatter O., Kratky O. (eds.), Small Angle X-ray Scattering, Academic Press, Londres y Nueva York, 1982. | libro de referencia | sin enlace | todavía no |
| S2 | Guinier A., Fournet G., Small-Angle Scattering of X-rays, John Wiley and Sons, New York, 1955. | artículo fundacional | sin enlace | todavía no |
| S3 | Pauw B. R., Everything SAXS: small-angle scattering pattern collection and correction, Journal of Physics: Condensed Matter 25 (2013) 383201. | revisión | [DOI](https://doi.org/10.1088/0953-8984/25/38/383201) | todavía no |
| S4 | ISO 17867:2020, Particle size analysis — Small angle X-ray scattering (SAXS), 2e éd., ISO/TC 24/SC 4. | norma | [enlace](https://www.iso.org/standard/69213.html) | todavía no |
| S5 | Allen A. J., Zhang F., Kline R. J., Guthrie W. F., Ilavsky J., NIST Standard Reference Material 3600: Absolute Intensity Calibration Standard for Small-Angle X-ray Scattering, Journal of Applied Crystallography 50 (2017) 462–474. | recomendación | [DOI](https://doi.org/10.1107/S1600576717001972) | todavía no |
| S6 | Pauw B. R., Kästner C., Thünemann A. F., Nanoparticle size distribution quantification: results of a small-angle X-ray scattering inter-laboratory comparison, Journal of Applied Crystallography 50 (2017) 1280–1288. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1107/S160057671701010X) | todavía no |
| S7 | Bressler I., Pauw B. R., Thünemann A. F., McSAS: software for the retrieval of model parameter distributions from scattering patterns, Journal of Applied Crystallography 48 (2015) 962–969. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1107/S1600576715007347) | todavía no |
| S8 | Beaucage G., Kammler H. K., Pratsinis S. E., Particle size distributions from small-angle scattering using global scattering functions, Journal of Applied Crystallography (2004). | artículo sobre el efecto de un parámetro | [enlace](https://journals.iucr.org/paper?ks5024) | todavía no |
| S9 | Zhang F., Ilavsky J., Long G., Quintana J., Allen A., Jemian P., Glassy carbon as an absolute intensity calibration standard for small-angle scattering, Metallurgical and Materials Transactions A 41 (2010) 1151–1158. | artículo sobre el efecto de un parámetro | [enlace](https://usaxs.xray.aps.anl.gov/documentation/glassy-carbon-standard) | todavía no |

## Explicación

Se mide en transmisión la intensidad dispersada a ángulos muy pequeños (2θ de unas centésimas de grado a unos pocos grados), que procede de las fluctuaciones de densidad electrónica a una escala de 1 a 100 nm aproximadamente: partículas en suspensión, poros, precipitados, mesofases. La intensidad I(q), q = 4π sin θ / λ, se analiza con la ley de Guinier (radio de giro), la ley de Porod (interfase), modelos de factor de forma y de estructura, la transformada de Fourier indirecta o métodos de Monte Carlo, que dan tamaño, forma, distribución de tamaños, superficie específica y organización. En escala absoluta, da también la fracción en volumen o la concentración.

**Qué abarca la plantilla.** Incluye: SAXS y USAXS de laboratorio o de sincrotrón, en transmisión, en dispersiones, polvos, geles, películas o materiales masivos, incluida la medida de los picos de Bragg de mesofases (sílices mesoporosas, superredes) cuando se analizan como una organización. Excluye: la difracción de mesofases interpretada solo por la posición de una línea a bajo ángulo en un difractómetro de polvo (XRD), la dispersión a gran ángulo (WAXS, tratada en XRD), la dispersión de neutrones a ángulos pequeños (SANS, que se añadirá si aparece en el corpus, plantilla parecida con contraste isotópico), la dispersión en incidencia rasante (GISAXS), que requiere ajustes adicionales de ángulo de incidencia.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Tamaño de los objetos dispersores (radio de giro, radio o diámetro medio)** `particle_size` | nm | Radio de giro mediante la ley de Guinier I(q) = I0 exp(−q²Rg²/3) a q bajas (para una esfera homogénea R = √(5/3)·Rg); o radio medio de un modelo de factor de forma ajustado; precisar la ponderación (número, volumen) y el modelo. Intervalo de 1–100 nm aproximadamente según ISO 17867. | S2, S4, S6 |
| **Anchura de la distribución de tamaños** `size_dispersity` | nm; % | Desviación típica o parámetro de forma de la ley de distribución ajustada (lognormal), o distribución libre por Monte Carlo; índice de polidispersidad de Beaucage a partir de las constantes de Guinier y de Porod. | S7, S8, S6 |
| **Forma de los objetos (esfera, bastón, lámina, núcleo-corteza, fractal)** `morphology` |  | Pendiente de la curva log I – log q (q⁻¹ bastones, q⁻² láminas o cadenas gaussianas, q⁻⁴ interfases nítidas de Porod, pendientes fraccionarias de los agregados fractales) y elección del factor de forma que mejor se ajusta; no es única sin información independiente (microscopía). | S1, S3 |
| **Distancia de correlación entre objetos o periodo de una organización** `interparticle_spacing` | nm | Posición q* de un pico de correlación o de Bragg: d = 2π/q*; la relación entre las posiciones de los picos (1 : √3 : 2 para una fase hexagonal) identifica la simetría de la mesofase. | S1 |
| **Espesor de láminas o cortezas** `thickness_layers` | nm | Ajuste de un factor de forma de disco, lamela o núcleo-corteza; depende del contraste supuesto entre capas. | S1, S7 |
| **Tamaño de poros (materiales porosos) — extensión propuesta** `pore_diameter` | nm | El mismo análisis que para las partículas, con los poros como objetos dispersores; el vocabulario aún no vincula pore_diameter con SAXS. | S1, S5 |

## Ajustes

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Radiación: ánodo (Cu Kα, Mo Kα) o energía de sincrotrón, longitud de onda**<br/>`radiation` | Å; keV | instrumento | La longitud de onda convierte el ángulo en q y condiciona la absorción de la muestra, y por tanto el espesor óptimo y la transmisión; una energía próxima a un borde de absorción de un elemento de la muestra genera fluorescencia y falsea el fondo. No citada en las 2 medidas v2 de la plantilla actual. | S3, S1 |
| **Colimación e instrumento: orificio (pinhole), rendija (Kratky) con desemborronado, Bonse-Hart (USAXS), tamaño del haz; modelo de instrumento o línea de luz**<br/>`collimation` |  | instrumento | Una colimación por rendija «emborrona» la curva I(q) y obliga a un desemborronado (desmearing) antes de cualquier ajuste de modelo; una curva sin desemborronar analizada como una curva puntual da tamaños erróneos. La colimación fija además la resolución en q y la q mínima accesible, y por tanto el mayor tamaño medible. Pauw (2013) la considera el primer paso en la descripción de una medida. | S3, S5 |
| **Distancia muestra–detector (y número de configuraciones combinadas)**<br/>`sample_to_detector_distance` | m | instrumento | Junto con la longitud de onda, la distancia fija el intervalo de q medido: una distancia grande da acceso a las q bajas (objetos grandes), una corta a las q altas (objetos pequeños, interfase de Porod). Muchos estudios combinan dos o tres distancias; entonces hay que decir cómo se empalmaron las curvas. | S3, S4 |
| **Intervalo de q efectivamente utilizado**<br/>`scan_range` | nm⁻¹; Å⁻¹ | adquisición | La mayor dimensión medible es del orden de π/qmin: una distribución de tamaños ajustada más allá de este límite está extrapolada, no medida. La norma ISO 17867 limita el método a tamaños medios de 1 a 100 nm en dispersión diluida. No citado en las 2 medidas v2 de la plantilla actual. | S4, S3 |
| **Calibración de la escala de q con un patrón (behenato de plata, colágeno, silicio)**<br/>`instrument_standard` |  | calibración | El behenato de plata, con su largo periodo lamelar y sus numerosos armónicos, es el patrón habitual de la escala de q a ángulos pequeños; Allen et al. (2017) lo emplean para calibrar sus configuraciones antes de certificar el SRM 3600. Un error de la escala de q de unos pocos por ciento se traslada directamente a todos los tamaños. | S5, S3 |
| **Portamuestras: capilar (vidrio, cuarzo, poliimida) y diámetro, celda con ventanas, película autoportante; espesor de la muestra**<br/>`sample_container` |  | muestra | El espesor atravesado fija la transmisión (óptima hacia 1/e para una muestra homogénea) e interviene en la normalización absoluta; el recipiente vacío también dispersa y debe medirse para restarlo. Un capilar cuyo diámetro varía de una medida a otra falsea la sustracción del disolvente. | S3 |
| **Concentración o fracción en volumen de la muestra medida**<br/>`concentration`<br/>*solo si: muestra en dispersión* | g/L; % vol | muestra | Los análisis de forma y de distribución de tamaños suponen partículas sin interacción: por encima de unos pocos por ciento en volumen aparece un factor de estructura (pico de correlación, caída a q bajas) y el tamaño extraído de un simple factor de forma está sesgado. ISO 17867 restringe explícitamente el método a las dispersiones diluidas. Visto fuera de plantilla en PL y DLS, casi nunca se indica en SAXS. | S4, S3 |
| **Sustracción del fondo: recipiente vacío, disolvente, fondo plano incoherente; correcciones aplicadas (máscara, polarización, ángulo sólido)**<br/>`background_subtraction` |  | tratamiento de datos | Con tamaños pequeños y concentraciones bajas, la señal del objeto es solo una fracción de la del disolvente: una sustracción mal hecha crea una pendiente o una meseta a q altas que falsea la ley de Porod y el tamaño. Pauw (2013) detalla todas las correcciones y la propagación de su incertidumbre; los artículos se limitan a menudo a «background subtracted». | S3 |
| **Método de análisis: Guinier (intervalo de q·Rg), Porod, factor de forma (esfera, cilindro, núcleo-corteza) y ley de distribución (lognormal, gaussiana), factor de estructura, transformada de Fourier indirecta, Monte Carlo (McSAS), función unificada de Beaucage**<br/>`analysis_model` |  | tratamiento de datos | El tamaño extraído depende del modelo: Guinier solo da un radio de giro y solo vale para q·Rg < 1,3 aproximadamente, un modelo de esferas con distribución lognormal da radio medio y anchura, el método de Monte Carlo una distribución sin forma impuesta. La comparación entre laboratorios de Pauw et al. (2017) muestra que la elección del método de evaluación afecta un poco a los resultados, mientras que el instrumento no; ISO 17867 exige que se indique el método. | S4, S6, S7, S8 |
| **Ponderación de la distribución de tamaños indicada (en número, en volumen, en intensidad)**<br/>`size_weighting`<br/>*solo si: se indica un tamaño* |  | tratamiento de datos | La dispersión de una partícula crece como el cuadrado de su volumen: una media ponderada en volumen o en intensidad es mayor que una media en número (Pauw et al. 2017: Rn = 2,76 nm, Rv = 3,20 nm para la misma muestra). Comparar un tamaño SAXS con un tamaño TEM (ponderado en número) sin decirlo introduce una desviación sistemática. | S6, S7 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Puesta en escala absoluta de la intensidad (cm⁻¹ sr⁻¹): carbono vítreo NIST SRM 3600, agua, o sin calibración**<br/>`absolute_intensity_calibration` | cm⁻¹ | calibración | Solo una intensidad en unidades absolutas da la fracción en volumen o la concentración de partículas y la superficie específica mediante la constante de Porod; el carbono vítreo SRM 3600 está certificado para q de 0,008 a 0,25 Å⁻¹, el agua sirve de patrón primario. La comparación entre laboratorios de Pauw et al. (2017) muestra que la concentración solo es accesible con esta puesta en escala. | S5, S6, S9 |
| **Medio de dispersión (disolvente, tampón, matriz) y preparación (dilución, filtración, sonicación)**<br/>`dispersant` |  | muestra | El contraste de densidad electrónica entre objeto y medio fija la intensidad dispersada; un cambio de disolvente cambia ese contraste y el estado de agregación. El disolvente solo debe medirse en el mismo recipiente para restarlo. | S3, S1 |
| **Tiempo de adquisición (por imagen, número de imágenes)**<br/>`exposure_time` | s | adquisición | La estadística a q altas, donde la intensidad decrece como q⁻⁴, limita la determinación de la interfase (Porod) y del fondo; una exposición demasiado larga en el sincrotrón puede dañar las muestras orgánicas o biológicas. Debe indicarse junto con el número de imágenes promediadas. | S3 |
| **Medida de la transmisión de la muestra y del blanco (diodo, beamstop semitransparente)**<br/>`transmission_measurement` |  | adquisición | La sustracción del disolvente y del recipiente solo es correcta si cada curva se normaliza por su propia transmisión; es además un término de la puesta en escala absoluta. Pauw (2013) la sitúa entre las correcciones indispensables. | S3, S5 |
| **Temperatura de medida**<br/>`measurement_temperature` | °C | adquisición | Las micelas, geles, cristales líquidos y dispersiones estabilizadas con polímeros cambian de tamaño o de organización con la temperatura; una medida in situ (crecimiento, gelificación) solo tiene sentido con el perfil de temperatura. | S1 |
| **Programas de reducción y análisis (pyFAI, DAWN, Irena, SasView, SASfit, McSAS, GIFT)**<br/>`software` |  | tratamiento de datos | Los programas implementan modelos y restricciones diferentes (suavizado y positividad para la transformada indirecta, solo positividad para McSAS); nombrarlos permite rehacer el análisis. | S6, S7 |

<details>
<summary>Lo que aporta cada fuente (9)</summary>

- **S1**: Obra de referencia de la técnica: teoría, instrumentación, colimación y desemborronado, interpretación (Guinier, Porod, transformada indirecta). Vista citada en Allen et al. (2017) y Pauw et al. (2017); no consultada directamente.
- **S2**: Obra fundacional (ley de Guinier, radio de giro). Vista citada en Allen et al. (2017) y en «Small-angle scattering for beginners» (J. Appl. Cryst. 2021).
- **S3**: Revisión en acceso abierto de todas las etapas de adquisición y corrección de datos (transmisión, fondo, recipiente, calibración, incertidumbres) con una lista de comprobación de lo que hay que medir; base metodológica principal de la plantilla.
- **S4**: Norma de medida del tamaño medio de partículas de 1 a 100 nm en dispersión diluida; describe Guinier, ajuste de modelo, Monte Carlo, transformada de Fourier indirecta y maximización de la esperanza, y exige que se declare el método de evaluación.
- **S5**: Certificación del patrón de intensidad absoluta de carbono vítreo (q de 0,008 a 0,25 Å⁻¹), calibración de q con behenato de plata, sustracción del haz vacío.
- **S6**: Primera comparación SAXS entre laboratorios con nanopartículas de plata: resultados coherentes entre instrumentos, ligera dependencia del método de evaluación (GIFT, SASfit, McSAS), diferencia entre radios ponderados en número y en volumen, concentración accesible mediante la escala absoluta.
- **S7**: Método de Monte Carlo que da una distribución de tamaños sin forma impuesta, con incertidumbres; discute la ponderación de las distribuciones.
- **S8**: Función unificada (Guinier + Porod) e índice de polidispersidad PDI = B·Rg⁴/(1,62·G) para polvos de aerosol; comparación con el tamaño BET. Volumen y páginas no anotados.
- **S9**: Uso del carbono vítreo como patrón secundario de intensidad absoluta y método de conversión a sección eficaz diferencial; citado por la página de la línea USAXS de la APS (artículo indicado en acceso abierto).

</details>
