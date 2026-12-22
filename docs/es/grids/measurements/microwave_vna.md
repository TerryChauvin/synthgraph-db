<!-- langues --><p align="center"><a href="../../../en/grids/measurements/microwave_vna.md">English</a> · <a href="../../../../grilles/mesures/microwave_vna.md">Français</a> · <b>Español</b></p>

# Medida en microondas con analizador vectorial de redes: permitividad, permeabilidad y pérdida por reflexión de absorbentes

`microwave_vna` · [Volver a las plantillas de medida](README.md)

> Mide la respuesta de un material a las microondas, por ejemplo para los absorbentes de ondas.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 2 recomendados |
| **Fuentes** | 2, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Nicolson A. M., Ross G. F., Measurement of the intrinsic properties of materials by time-domain techniques, IEEE Transactions on Instrumentation and Measurement 19 (1970) 377–382. | artículo fundacional | [DOI](https://doi.org/10.1109/TIM.1970.4313932) | todavía no |
| R2 | ASTM D7449/D7449M-22a, Standard Test Method for Measuring Relative Complex Permittivity and Relative Magnetic Permeability of Solid Materials at Microwave Frequencies Using Coaxial Air Line, ASTM International, 2022. | norma | [enlace](https://webstore.ansi.org/standards/astm/astmd7449d7449m22a) | todavía no |

## Explicación

Una muestra (normalmente el polvo disperso en una matriz de parafina, prensado en un toro coaxial o una plaquita para guía de onda) se coloca en una línea de transmisión conectada a un analizador vectorial de redes; se miden los parámetros S (reflexión S11, transmisión S21) en un intervalo de frecuencias, típicamente 2–18 GHz. Un algoritmo (Nicolson-Ross-Weir o iterativo) extrae de ellos la permitividad y la permeabilidad complejas. La pérdida por reflexión de una capa adosada a un metal se calcula después con la teoría de líneas de transmisión para espesores elegidos: es una propiedad de una capa de espesor y carga dados, no una propiedad intrínseca del polvo.

**Qué cubre la plantilla.** Incluye: línea coaxial, guía de onda rectangular, espacio libre, sonda coaxial abierta, cálculo de la pérdida por reflexión, de la banda de absorción y del espesor de adaptación, medidas de apantallamiento (eficacia de apantallamiento por S21). Excluye: la permitividad a baja frecuencia por impedancia (impedance_spectroscopy), las medidas magnéticas estáticas (magnetometry).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Permitividad (ε′, ε″) y permeabilidad (µ′, µ″) complejas, tangentes de pérdidas, constante de atenuación** `electromagnetic_parameter` |  | Extraídas de los parámetros S con el algoritmo declarado; tan δε = ε″/ε′, tan δµ = µ″/µ′; α calculada a partir de ε y µ. | R1, R2 |
| **Pérdida por reflexión mínima y su frecuencia** `microwave_reflection_loss` | dB | Mínimo de RL(f, d) calculada por la línea de transmisión para una capa adosada a un metal; precisar el espesor y la carga. | R1 |
| **Banda de absorción efectiva (RL < −10 dB)** `microwave_absorption_bandwidth` | GHz | Anchura del intervalo de frecuencias en el que RL se mantiene por debajo del umbral, a un espesor dado; limitada por el intervalo medido. | R1 |
| **Espesor de adaptación** `microwave_matching_thickness` | mm | Espesor simulado que da el mínimo de RL a una frecuencia dada (condición de adaptación de impedancia o de cuarto de onda). | R1 |

## Ajustes

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Intervalo de frecuencias y número de puntos**<br/>`frequency_range` | GHz | adquisición | Las magnitudes publicadas (banda de absorción, mínimo de pérdida por reflexión) solo existen dentro del intervalo medido; una línea coaxial cubre ≈ 1 a más de 20 GHz según sus dimensiones, una guía de onda una sola banda (X: 8,2–12,4 GHz). Citada en las 2 medidas v2. | R2, R1 |
| **Carga de polvo en la matriz (% en masa) y naturaleza de la matriz (parafina, resina epoxi)**<br/>`filler_loading`<br/>*solo si: material disperso en una matriz* | % en masa | muestra | La permitividad y la permeabilidad efectivas dependen de la fracción de polvo y de la percolación de las partículas conductoras; un mismo material da pérdidas por reflexión muy distintas al 10, 30 o 50 % en masa. Es la casilla que más condiciona la comparación entre artículos. | R2 |
| **Preparación de la probeta (mezcla, fusión de la parafina, prensado, mecanizado, defectos)**<br/>`sample_preparation` |  | muestra | Un entrehierro entre la probeta y los conductores de la línea o una probeta heterogénea falsean mucho la permitividad extraída; la norma ASTM D7449 trata la colocación de la probeta como una fuente principal de error. Citada en las 2 medidas v2. | R2 |
| **Geometría de la probeta (toro: diámetros interior y exterior, por ejemplo 3,04/7,00 mm; espesor) **<br/>`specimen_geometry` | mm | muestra | Las dimensiones deben corresponder a la línea; el espesor de la probeta fija el límite inferior de frecuencia (desfase mínimo) y la aparición de resonancias de media longitud de onda que vuelven inestable la extracción NRW. Citada en las 2 medidas v2. | R2, R1 |
| **Montaje de medida (línea coaxial, guía de onda, espacio libre) y analizador**<br/>`test_fixture` |  | instrumento | La línea coaxial es preferible para una medida de banda ancha sobre una muestra pequeña (ASTM D7449); la guía de onda exige plaquitas mayores y una banda por guía; el espacio libre mide placas enteras. El montaje condiciona los errores sistemáticos. | R2 |
| **Calibración del analizador y de los planos de referencia (SOLT, TRL), desincrustación (de-embedding)**<br/>`calibration` |  | calibración | Los parámetros S deben referirse a las caras de la probeta; un error de plano de referencia se traduce en un error de fase y, por tanto, de permitividad. El procedimiento de calibración debe declararse. | R2 |
| **Algoritmo de extracción de ε y µ (Nicolson-Ross-Weir, iterativo NIST, hipótesis µ = 1)**<br/>`permittivity_extraction_algorithm` |  | tratamiento de datos | El algoritmo NRW da ε y µ simultáneamente, pero se vuelve inestable a las frecuencias en que la probeta mide un múltiplo de media longitud de onda; los métodos iterativos que suponen µ = 1 no sirven para los absorbentes magnéticos. La elección explica picos artificiales en las curvas de permitividad. | R1, R2 |
| **Modelo de cálculo de la pérdida por reflexión (línea de transmisión, capa adosada a un metal) y espesores simulados**<br/>`reflection_loss_model`<br/>*solo si: se comunica pérdida por reflexión* | mm | tratamiento de datos | RL = 20 log\|(Zin − Z0)/(Zin + Z0)\| con Zin = Z0 √(µr/εr) tanh(j 2πfd √(µr εr)/c): el resultado depende del espesor d elegido y supone una capa homogénea sobre placa metálica con incidencia normal. La RL es, pues, una propiedad de esa capa (espesor, carga), no del polvo; deben indicarse los espesores simulados y su paso. | R1 |

### Recomendados (2)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Temperatura de medida**<br/>`measurement_temperature` | °C | adquisición | La permitividad de las matrices poliméricas y de los materiales magnéticos varía con la temperatura; la parafina se reblandece hacia 50 °C. Medidas normalmente a temperatura ambiente, a declarar. | R2 |
| **Número de probetas medidas**<br/>`replicates` |  | adquisición | La dispersión entre probetas de la misma mezcla (homogeneidad, colocación) suele ser mayor que las diferencias entre materiales parecidos; una sola probeta no permite interpretar una diferencia de unos pocos dB. | R2 |

<details>
<summary>Qué aporta cada fuente (2)</summary>

- **R1**: Origen del método Nicolson-Ross(-Weir): permitividad y permeabilidad complejas obtenidas de los parámetros de reflexión y transmisión (S11, S21) de una muestra colocada en una línea TEM.
- **R2**: Norma de la medida en línea coaxial (≈ 1 a más de 20 GHz según la línea y la muestra): límites superior (modos superiores) e inferior (desfase mínimo medible) de frecuencia, materiales isótropos no giromagnéticos.

</details>
