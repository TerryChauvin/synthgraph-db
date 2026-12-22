<!-- langues --><p align="center"><a href="../../../en/grids/measurements/device_test.md">English</a> · <a href="../../../../grilles/mesures/device_test.md">Français</a> · <b>Español</b></p>

# Ensayo de un dispositivo completo (célula fotovoltaica, diodo emisor de luz, fotodetector, sensor, batería completa)

`device_test` · [Volver a las plantillas de medida](README.md)

> Mide las prestaciones de un dispositivo completo: célula solar, diodo, sensor, batería.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 4 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Christians J. A., Manser J. S., Kamat P. V., Best practices in perovskite solar cell efficiency measurements. Avoiding the error of making bad cells look good, Journal of Physical Chemistry Letters 6 (2015) 852–857. | revisión | [DOI](https://doi.org/10.1021/acs.jpclett.5b00289) | todavía no |
| R2 | IEC 60904-3:2019 (éd. 4.0), Photovoltaic devices — Part 3: Measurement principles for terrestrial photovoltaic (PV) solar devices with reference spectral irradiance data. | norma | [enlace](https://knowledge.bsigroup.com/products/photovoltaic-devices-measurement-principles-for-terrestrial-photovoltaic-pv-solar-devices-with-reference-spectral-irradiance-data) | todavía no |
| R3 | Khenkin M. V. et al., Consensus statement for stability assessment and reporting for perovskite photovoltaics based on ISOS procedures, Nature Energy 5 (2020) 35–49. | recomendación | [DOI](https://doi.org/10.1038/s41560-019-0529-5) | todavía no |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1149/2.0691614jes) | todavía no |
| R5 | Anaya M., Rand B. P., Holmes R. J., Credgington D., Bolink H. J., Friend R. H., Wang J., Greenham N. C., Stranks S. D., Best practices for measuring emerging light-emitting diode technologies, Nature Photonics 13 (2019) 818–821. | revisión | [DOI](https://doi.org/10.1038/s41566-019-0543-y) | todavía no |

## Explicación

El material se integra en un dispositivo (célula solar, LED, fotodetector, sensor de gas o de humedad, batería completa) cuyas prestaciones se miden en condiciones normalizadas o declaradas: característica corriente-tensión bajo iluminación AM1.5G, eficiencia cuántica externa, luminancia y espectro de emisión, respuesta y tiempo de respuesta a un estímulo, capacidad y energía de una celda completa, estabilidad en el tiempo. Las prestaciones dependen de toda la arquitectura, del área activa realmente medida, de la calibración de la fuente, del protocolo de barrido y del entorno, y se comparan sobre un número suficiente de dispositivos.

**Qué cubre la plantilla.** Incluye: células fotovoltaicas (perovskita, orgánicas, de colorante, silicio, calcogenuros), LED (OLED, QLED, PeLED) y fósforos convertidores para LED, fotodetectores, sensores resistivos de gas o de humedad, transistores, baterías completas y supercondensadores ensamblados, dispositivos termoeléctricos. Excluye: el electrodo solo en semicelda (electrochemistry), la resistividad de una película (electrical_measurement), la fotoluminiscencia del material (PL), la membrana en filtración (membrane_filtration).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Eficiencia de conversión fotovoltaica** `PCE` | % | PCE = Jsc·Voc·FF/Pin bajo AM1.5G a 100 mW/cm², sobre el área de la máscara; precisar el sentido de barrido o dar el valor estabilizado. | R2, R1 |
| **Tensión en circuito abierto** `Voc` | V | Tensión a corriente nula en la curva J-V bajo iluminación. | R1 |
| **Densidad de corriente de cortocircuito** `Jsc` | mA/cm² | Corriente a tensión nula referida al área de la máscara; debe controlarse con la integral de la EQE. | R1 |
| **Factor de forma** `fill_factor` | % | FF = Pmax/(Jsc·Voc). | R1 |
| **Eficiencia cuántica externa (célula) o EQE de emisión (LED)** `IPCE_EQE` | % | Célula: electrones recogidos por fotón incidente en función de λ; LED: fotones emitidos por electrón inyectado, con la geometría de recogida declarada. | R1, R5 |
| **Coordenadas CIE, temperatura de color, luminancia, eficacia luminosa** `emission_color_metrics` | cd/m² ; lm/W | Calculadas a partir del espectro medido con espectrorradiómetro y de las funciones colorimétricas; luminancia medida según la geometría declarada. | R5 |
| **Fotocorriente, responsividad, detectividad** `photocurrent` | A ; A/W | Corriente bajo iluminación menos corriente de oscuridad, referida a la potencia óptica incidente sobre el área activa a la tensión declarada. |  |
| **Relación de corrientes bajo iluminación y en oscuridad** `photocurrent_on_off_ratio` |  | Iluz/Ioscuridad a tensión e iluminación declaradas. |  |
| **Tiempos de subida y de caída** `photoresponse_time` | ms | Tiempo entre el 10 y el 90 % (o 90 y 10 %) de la señal al conmutar la luz; depende de la resistencia de carga y del osciloscopio. |  |
| **Respuesta de un sensor, tiempos de respuesta y de recuperación, límite de detección** `sensor_response` | % ; s | Respuesta = Ra/Rg (gas reductor, tipo n) o ΔR/R0 a una concentración dada; tiempo hasta el 90 % de la variación. |  |
| **Estabilidad del dispositivo (T80, retención de capacidad de una celda completa)** `retention_stability` | h ; % | Tiempo al cabo del cual la prestación cae al 80 % de su valor inicial (o tras el rodaje) según el protocolo ISOS declarado. | R3, R4 |

## Ajustes

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Arquitectura completa del dispositivo (apilamiento de capas, materiales, espesores, electrodos; n-i-p o p-i-n; N/P de una batería completa)**<br/>`device_architecture` |  | muestra | La prestación de un dispositivo es la del apilamiento: el mismo material absorbente da eficiencias distintas según las capas de transporte y los electrodos. En una batería completa, la relación de capacidad negativo/positivo (N/P) y la cantidad de electrolito determinan el comportamiento en ciclado. Citada en 5 medidas v2 de 6. | R1, R4 |
| **Área activa del dispositivo y máscara de apertura (área de la máscara)**<br/>`active_area` | cm² | muestra | Sin máscara, la luz dispersada en los bordes aumenta la fotocorriente y la eficiencia aparente de una célula pequeña; Christians et al. recomiendan una máscara de área conocida menor que el electrodo. La densidad de corriente depende directamente del área utilizada. Ausente en las 6 medidas v2: es la casilla más omitida de la técnica. | R1 |
| **Iluminación: espectro (AM1.5G), irradiancia (100 mW/cm²), clase del simulador, filtro; longitud de onda y potencia en un fotodetector**<br/>`illumination`<br/>*solo si: dispositivo fotoactivo* | mW/cm² | instrumento | La eficiencia de conversión se define bajo el espectro de referencia AM1.5G a 1 000 W/m² (IEC 60904-3); un simulador fuera de clase o una irradiancia mal ajustada cambian directamente Jsc y la eficiencia. En un fotodetector, la responsividad solo tiene sentido a una longitud de onda y potencia óptica dadas. Citada en 5 medidas v2 de 6. | R2, R1 |
| **Calibración de la iluminación (célula de referencia certificada, filtro KG5) y corrección del desajuste espectral**<br/>`calibration` |  | calibración | Ajustar la irradiancia con una célula de referencia de respuesta espectral distinta de la del dispositivo introduce un error de desajuste espectral; la comparación de Jsc con la integral de la EQE sobre el espectro AM1.5G sirve de control. | R2, R1 |
| **Barrido corriente-tensión: sentido (directo, inverso), velocidad o paso y retardo, intervalo, preacondicionamiento (luz, tensión)**<br/>`jv_scan_protocol`<br/>*solo si: dispositivo caracterizado por curva J-V (célula solar, diodo)* |  | adquisición | Las células de perovskita presentan histéresis: la eficiencia cambia con el sentido y la velocidad del barrido y con el preacondicionamiento; Christians et al. piden publicar ambos sentidos y la velocidad para no «hacer que una mala célula parezca buena». | R1 |
| **LED: recogida de la emisión (esfera integradora o goniómetro, hipótesis lambertiana), espectrorradiómetro, luminancímetro**<br/>`emission_collection_geometry`<br/>*solo si: dispositivo emisor de luz* |  | instrumento | La eficiencia cuántica externa de un LED calculada a partir de la luminancia frontal supone una emisión lambertiana; si la emisión no lo es, el error puede ser importante. Anaya et al. recomiendan una esfera integradora o una medida angular. | R5 |
| **Sensor: analito, intervalo de concentraciones, gas portador, caudal, temperatura de funcionamiento, humedad, tiempos de exposición y de recuperación, definición de la respuesta**<br/>`analyte_exposure_protocol`<br/>*solo si: sensor* |  | adquisición | La respuesta de un sensor de gas resistivo depende de la temperatura de funcionamiento, de la humedad y del caudal; la definición de la respuesta (Ra/Rg, ΔR/R) y de los tiempos de respuesta (90 % de la señal) debe ser explícita para comparar dos sensores. | ninguna |
| **Batería completa o supercondensador ensamblado: regímenes, tensiones de corte, ciclos de formación, temperatura**<br/>`cycling_protocol`<br/>*solo si: dispositivo ciclado (batería, supercondensador)* |  | adquisición | Como en semicelda, la capacidad y la retención de una celda completa dependen del régimen, de las tensiones de corte y de la formación; Long et al. estandarizan estos protocolos para las celdas completas. | R4 |
| **Entorno de medida (caja de guantes, aire, humedad relativa, temperatura) y encapsulado**<br/>`atmosphere` |  | adquisición | Los dispositivos de perovskita y orgánicos se degradan con la humedad y el oxígeno; una medida en caja de guantes y una medida al aire de un dispositivo sin encapsular no dan las mismas prestaciones ni la misma estabilidad. Sustituye al ajuste comodín measurement_conditions, citado en las 6 medidas v2. | R3 |
| **Protocolo de estabilidad (ISOS-D, ISOS-L, ISOS-T…; iluminación, temperatura, carga, duración, criterio T80)**<br/>`stability_protocol` | h | adquisición | La declaración de consenso de Khenkin et al. define protocolos de envejecimiento y la información que debe publicarse (condiciones, encapsulado, estado eléctrico); una «estabilidad de 1 000 h» sin protocolo no es comparable. | R3 |
| **Número de dispositivos medidos y estadística (media, desviación estándar, histograma), además del mejor**<br/>`replicates` |  | adquisición | El mejor dispositivo no es representativo; Christians et al. piden la distribución de las prestaciones sobre un lote de dispositivos. Visto fuera de plantilla en 1 medida v2. | R1, R3 |

### Recomendados (4)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Potencia estabilizada (seguimiento del punto de máxima potencia o corriente a tensión fija) y duración**<br/>`stabilized_output_measurement` | s | adquisición | El seguimiento en el punto de máxima potencia durante unos minutos da una eficiencia no afectada por la histéresis; se recomienda para toda célula con histéresis. | R1 |
| **Eficiencia cuántica externa: montaje (monocromador, luz de fondo, modulación), intervalo espectral, calibración con fotodiodo**<br/>`eqe_measurement` |  | adquisición | La EQE integrada sobre el espectro AM1.5G debe recuperar Jsc con pocos puntos porcentuales de diferencia; una discrepancia indica un problema de irradiancia o de área. | R1, R2 |
| **Tensión de polarización o de puerta aplicada (fotodetector, transistor, sensor)**<br/>`applied_potential` | V | adquisición | La fotocorriente, la relación on/off y la responsividad de un fotodetector aumentan con la tensión aplicada; un valor sin tensión no es comparable. | ninguna |
| **Temperatura del dispositivo durante la medida**<br/>`measurement_temperature` | °C | adquisición | La tensión de circuito abierto de una célula disminuye cuando aumenta la temperatura; bajo simulador, una célula sin termostatizar se calienta. La norma de referencia fija 25 °C. | R2 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Punto de vista sobre los errores de medida de las células de perovskita: histéresis J-V según el sentido y la velocidad de barrido, máscara de apertura, seguimiento del punto de máxima potencia, estadística sobre varias células.
- **R2**: Espectro de referencia terrestre (AM1.5G) y principios de medida de la potencia de los dispositivos fotovoltaicos; sirve también para clasificar los simuladores solares (IEC 60904-9).
- **R3**: Declaración de consenso (59 autores) basada en los protocolos ISOS: condiciones de envejecimiento (oscuridad, luz, calor, ciclado), magnitudes que deben comunicarse (T80, condiciones, encapsulado) para comparar estabilidades.
- **R4**: Estandariza el ensamblaje de pilas de botón y los protocolos de ciclado (formación, regímenes, número de celdas); muestra que la reproducibilidad de las pilas de botón exige parámetros de ensamblaje fijados y estadística sobre varias celdas.
- **R5**: Recomendaciones para medir de forma fiable y comparable los LED orgánicos, de puntos cuánticos y de perovskita (eficiencia cuántica externa, luminancia, espectro, vida útil).

</details>
