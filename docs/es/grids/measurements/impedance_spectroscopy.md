<!-- langues --><p align="center"><a href="../../../en/grids/measurements/impedance_spectroscopy.md">English</a> · <a href="../../../../grilles/mesures/impedance_spectroscopy.md">Français</a> · <b>Español</b></p>

# Espectroscopia de impedancia de un sólido entre dos contactos (electrolitos sólidos, cerámicas, dieléctricos)

`impedance_spectroscopy` · [Volver a las plantillas de medida](README.md)

> Separa la conducción de los granos, de las juntas de grano y de los electrodos de un sólido con una corriente alterna.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 3 recomendados |
| **Fuentes** | 2, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Irvine J. T. S., Sinclair D. C., West A. R., Electroceramics: characterization by impedance spectroscopy, Advanced Materials 2 (1990) 132–138. | artículo fundacional | [DOI](https://doi.org/10.1002/adma.19900020304) | todavía no |
| R2 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | revisión | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | todavía no |

## Explicación

Se aplica a una pastilla o una película colocada entre dos electrodos una pequeña tensión (o corriente) sinusoidal de frecuencia variable y se mide la impedancia compleja Z(ω). Las contribuciones del volumen de los granos, de los bordes de grano y de las interfases electrodo-muestra se separan por sus constantes de tiempo (capacidades típicas del orden de pF, nF y µF) y se ajustan con un circuito equivalente. La conductividad se calcula a partir de las resistencias y de la geometría; su evolución con la temperatura da la energía de activación (ley de Arrhenius). La validez se basa en la linealidad, la estacionariedad y una geometría bien conocida.

**Qué cubre la plantilla.** Incluye: impedancia de pastillas de electrolitos sólidos (Li+, Na+, O2−, H+), de cerámicas electrónicas y dieléctricas, de películas entre electrodos, en función de la temperatura y de la atmósfera; medidas de permitividad a baja frecuencia. Excluye: la impedancia de un electrodo en un electrolito líquido (Rs, Rct: electrochemistry), la permitividad en microondas (microwave_vna), la resistividad continua de cuatro puntas (electrical_measurement).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Conductividad iónica (volumen, bordes de grano, total)** `conductivity` | S/cm | σ = L/(R·A) con la resistencia de la contribución considerada, obtenida del ajuste, y el factor geométrico; la conductividad «específica» de los bordes de grano exige un modelo de microestructura (brick-layer). | R1 |
| **Resistencias de volumen, de bordes de grano y de interfase** `impedance_resistance` | Ω | Diámetros de los arcos del diagrama de Nyquist o resistencias del circuito equivalente ajustado. | R1, R2 |
| **Energía de activación de la conducción** `activation_energy` | eV | Pendiente de ln(σT) (o ln σ) en función de 1/T (ley de Arrhenius) en un intervalo sin transición de fase. | R1 |
| **Permitividad relativa y pérdidas dieléctricas** `dielectric` |  | ε′ = C·L/(ε0·A) obtenida de la capacidad ajustada o de la parte imaginaria de la admitancia; tan δ = ε″/ε′ a una frecuencia dada. | R1 |

## Ajustes

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Intervalo de frecuencias barrido y número de puntos por década**<br/>`frequency_range` | Hz | adquisición | El intervalo decide qué contribuciones son visibles: el semicírculo de volumen de un buen conductor iónico puede quedar por encima de 1 MHz a temperatura ambiente, y la respuesta de los electrodos bloqueantes solo aparece a bajas frecuencias. Citado en las 3 medidas v2. | R1, R2 |
| **Amplitud de la señal alterna**<br/>`ac_amplitude` | mV | adquisición | El análisis supone una respuesta lineal: la amplitud debe ser lo bastante baja para seguir siendo lineal (típicamente 10 a 100 mV en una pastilla) pero lo bastante alta para una buena relación señal/ruido en una muestra resistiva. Lazanas y Prodromidis recuerdan que hay que verificar la linealidad. Ausente en 1 medida v2 de 3. | R2 |
| **Electrodos de contacto: naturaleza (Au, Pt, Ag pulverizada o en pasta, Li), depósito, recocido, presión de apriete**<br/>`electrode_contacts` |  | muestra | Los electrodos bloqueantes (Au, Pt) hacen aparecer una capacidad interfacial a bajas frecuencias; los electrodos no bloqueantes (Li sobre un conductor de Li+) dan una resistencia de interfase. Un contacto mal adherido añade un arco parásito que puede confundirse con los bordes de grano. Citados en las 3 medidas v2. | R1 |
| **Preparación de la pastilla o de la película: prensado (presión, duración), sinterización, densidad relativa, pulido**<br/>`sample_preparation` |  | muestra | La conductividad total de un electrolito sólido depende mucho de la densidad relativa y de la microestructura (porosidad, bordes de grano): una pastilla simplemente prensada en frío y una pastilla sinterizada al 95 % no dan la misma conductividad. La densidad relativa debe acompañar toda conductividad. Citada en las 3 medidas v2. | R1 |
| **Espesor y área de los electrodos usados para el factor geométrico L/A**<br/>`thickness_used` | mm ; cm² | tratamiento de datos | σ = L/(R·A): un error en el espesor o en el área de los electrodos (a menudo menor que la cara de la pastilla) se traslada directamente a la conductividad. | R1 |
| **Temperaturas de medida, tiempo de estabilización y sentido del programa (calentamiento o enfriamiento)**<br/>`measurement_temperature` | °C | adquisición | La conductividad iónica varía varios órdenes de magnitud con la temperatura; cada punto debe estar estabilizado, y una histéresis entre calentamiento y enfriamiento revela una transición de fase o una pérdida de disolvente. Citadas en las 3 medidas v2. | R1 |
| **Atmósfera de medida (aire seco, argón, caja de guantes, humedad controlada)**<br/>`atmosphere` |  | adquisición | Los electrolitos sulfuro se hidrolizan al aire, los conductores protónicos dependen de la humedad, los óxidos conductores mixtos de la presión de oxígeno; la conductividad medida solo tiene sentido en la atmósfera declarada. Vista fuera de plantilla en 1 medida v2. | R1 |
| **Circuito equivalente ajustado (R‖CPE en serie…), software y asignación de los arcos**<br/>`fitting`<br/>*solo si: circuito equivalente ajustado* |  | tratamiento de datos | Varios circuitos ajustan igual de bien un mismo espectro; la asignación de un arco al volumen o a los bordes de grano se justifica por el orden de magnitud de su capacidad (pF para el volumen, nF para los bordes, µF para el electrodo, Irvine et al.). El circuito y las capacidades ajustadas deben publicarse junto con las resistencias. Visto fuera de plantilla en 2 medidas v2. | R1, R2 |

### Recomendados (3)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Analizador de impedancia y correcciones (circuito abierto, cortocircuito, cables, celda)**<br/>`instrument_correction` |  | calibración | A altas frecuencias, la inductancia de los cables y la capacidad parásita de la celda deforman el espectro; son necesarias las correcciones de circuito abierto y de cortocircuito para separar un semicírculo de volumen por encima de 1 MHz. | R2 |
| **Validación de los espectros (transformada de Kramers-Kronig, repetibilidad, estacionariedad)**<br/>`data_validation` |  | tratamiento de datos | Una muestra que evoluciona durante el barrido (reacción con el electrodo, absorción de agua) da un espectro no causal; la prueba de Kramers-Kronig detecta estas derivas antes de cualquier ajuste. | R2 |
| **Polarización continua superpuesta**<br/>`dc_bias` | V | adquisición | En una unión o un semiconductor, una polarización continua cambia las capacidades de la zona de carga espacial y las resistencias; en una pastilla de electrolito se mide normalmente sin polarización, lo que debe indicarse. | R2 |

<details>
<summary>Qué aporta cada fuente (2)</summary>

- **R1**: Artículo de referencia sobre la impedancia de cerámicas: separación de las contribuciones del volumen, de los bordes de grano y de los electrodos por sus capacidades (órdenes de magnitud pF, nF, µF) y sus frecuencias características.
- **R2**: Tutorial completo: linealidad y amplitud de la señal, estacionariedad, validación de los espectros (Kramers-Kronig), circuitos equivalentes y elementos de fase constante, ejemplos en energía y sensores.

</details>
