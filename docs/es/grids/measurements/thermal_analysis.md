<!-- langues --><p align="center"><a href="../../../en/grids/measurements/thermal_analysis.md">English</a> · <a href="../../../../grilles/mesures/thermal_analysis.md">Français</a> · <b>Español</b></p>

# Análisis térmico (ATG, ATD, DSC)

`thermal_analysis` · [Volver a las plantillas de medida](README.md)

> Sigue la masa y los intercambios de calor durante un calentamiento (ATG, ATD, DSC).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 3 esenciales, 10 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Vyazovkin S., Chrissafis K., Di Lorenzo M. L., Koga N., Pijolat M., Roduit B., Sbirrazzuoli N., Suñol J. J., ICTAC Kinetics Committee recommendations for collecting experimental thermal analysis data for kinetic computations, Thermochimica Acta 590 (2014). | recomendación | [DOI](https://doi.org/10.1016/j.tca.2014.05.036) | todavía no |
| R2 | ISO 11358-1:2022, Plastics — Thermogravimetry (TG) of polymers — Part 1: General principles, ISO/TC 61/SC 5, 2022. | norma | [enlace](https://www.iso.org/standard/79999.html) | todavía no |
| R3 | ASTM E1131-25, Standard Test Method for Compositional Analysis by Thermogravimetry, ASTM International, 2025. | norma | [DOI](https://doi.org/10.1520/E1131-25) | todavía no |
| R4 | Vyazovkin S. et al., ICTAC Kinetics Committee recommendations for performing kinetic computations on thermal analysis data, Thermochimica Acta (2011). | recomendación | sin enlace | todavía no |

## Explicación

La ATG registra la masa de una muestra durante un programa de temperatura bajo atmósfera controlada; la derivada (DTG) separa las etapas de pérdida de masa (agua, disolvente, ligando, descomposición, combustión del carbono). El análisis térmico diferencial (ATD) y la calorimetría diferencial de barrido (DSC), a menudo medidos simultáneamente, detectan los efectos térmicos sin pérdida de masa (fusión, transición vítrea, cristalización, transición de fase). El acoplamiento a un espectrómetro de masas o de infrarrojo identifica los gases desprendidos. Las temperaturas características dependen de la velocidad de calentamiento, de la masa, del crisol y del gas.

**Qué cubre la plantilla.** Incluye: ATG sola o acoplada (ATG-ATD, ATG-DSC, ATG-EM, ATG-IR), DSC sola, medidas isotermas, análisis de composición (carga orgánica, contenido de carbono, cenizas) y cinética de descomposición. Excluye: la propia calcinación de síntesis (thermal_treatment); la TPR y la TPD (TPD_TPR), que siguen un gas consumido o desorbido y no una masa; la difracción en temperatura (XRD).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Pérdida de masa por etapa y residuo final** `mass_loss_residue` | % | Diferencia de masa entre dos mesetas de la curva ATG (límites leídos en la DTG), referida a la base declarada; el residuo es la masa final, que se supone es el óxido o el metal estable en la atmósfera utilizada. | R3, R2 |
| **Temperatura de descomposición o de estabilidad térmica** `decomposition_temperature` | °C | Inicio, máximo de DTG o T al x % de pérdida según la definición declarada, a una velocidad de calentamiento dada. | R1 |
| **Temperatura de fusión, de cristalización o de transición vítrea (DSC/ATD)** `melting_glass_transition` | °C | Pico endotérmico (fusión), exotérmico (cristalización) o escalón de la línea base (transición vítrea, punto medio o inicio) en la señal DSC/ATD, a una velocidad dada. | R1, R2 |
| **Temperatura de una transición de fase sólido-sólido** `phase_transition_temperature` | °C | Pico u hombro DSC/ATD sin pérdida de masa asociada; la reversibilidad se comprueba en el enfriamiento. | R1 |
| **Contenido de molécula cargada o injertada deducido de la pérdida de masa** `bioactive_loading` | % en masa | Pérdida atribuida a la molécula (límites de temperatura declarados) menos la pérdida del soporte solo medido en las mismas condiciones, convertida en mg/g o mmol/g. | R3 |
| **Energía de activación de la descomposición** `activation_energy` | kJ/mol | Métodos isoconversionales (Friedman, Ozawa-Flynn-Wall, Kissinger-Akahira-Sunose) con varias velocidades de calentamiento, en función del grado de conversión. | R4 |

## Ajustes

### Esenciales (3)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Gas de purga (N2, Ar, aire, O2) y cambios de gas durante el programa**<br/>`atmosphere` |  | adquisición | En gas inerte, un ligando orgánico se piroliza dejando carbono; en aire, arde y la pérdida total es mayor; un óxido reducible puede perder oxígeno en gas inerte. El método ASTM E1131 basa incluso el análisis de composición en un cambio de inerte → oxidante. Ausente en 4 medidas v2 de 14. | R1, R3 |
| **Velocidad de calentamiento (y mesetas isotermas)**<br/>`heating_rate` | °C/min | adquisición | Cuanto mayor es la velocidad, más se desplazan las etapas hacia temperaturas altas (a menudo varias decenas de grados entre 2 y 20 °C/min) y se solapan; una temperatura de descomposición solo es comparable a igual velocidad. Un estudio cinético exige varias velocidades (métodos isoconversionales). Citada en 12 medidas v2 de 14. | R1, R4 |
| **Intervalo de temperatura (inicio, fin) del programa**<br/>`temperature_range` | °C | adquisición | El final del programa decide si la descomposición es completa y si el residuo es el óxido final; un programa detenido a 600 °C puede dejar carbonatos o carbono. Citado en 12 medidas v2 de 14. | R3, R2 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Caudal del gas de purga**<br/>`carrier_gas_flow` | mL/min | adquisición | El caudal evacúa los productos de descomposición: si es demasiado bajo, deja una presión parcial de gases desprendidos (H2O, CO2) que desplaza las etapas reversibles hacia temperaturas altas; también modifica el empuje aparente. Las recomendaciones ICTAC lo sitúan entre las condiciones que deben fijarse y declararse. | R1, R2 |
| **Masa inicial de la muestra**<br/>`sample_mass` | mg | muestra | Una masa grande crea gradientes de temperatura y retiene los gases desprendidos, lo que ensancha y desplaza las etapas; una masa demasiado pequeña vuelve imprecisa una pérdida pequeña (porcentaje de injerto de unos %). Las recomendaciones ICTAC aconsejan masas pequeñas y verificar la ausencia de efecto de masa. | R1 |
| **Crisol (alúmina, platino, aluminio; abierto, tapado, perforado)**<br/>`sample_container` |  | instrumento | Un crisol tapado o perforado retiene los gases y modifica las etapas; el platino cataliza la oxidación de algunos compuestos y se alea con los metales reducidos; el aluminio no supera ≈ 600 °C. El crisol es una de las condiciones que cambian la cinética observada. | R1 |
| **Preparación y estado de la muestra (secado previo, molienda, polvo o película, almacenamiento)**<br/>`sample_preparation` |  | muestra | El agua adsorbida durante el almacenamiento da una primera pérdida (25–150 °C) que cambia el porcentaje de las etapas siguientes si se refiere a la masa inicial; la granulometría modifica la difusión de los gases. Vista fuera de plantilla en 3 medidas v2. | R1, R2 |
| **Equipo (ATG sola o simultánea ATG-DSC/ATD, acoplamiento EM o IR)**<br/>`instrument_model` |  | instrumento | Un equipo simultáneo asocia cada pérdida de masa a un efecto térmico (endotérmico o exotérmico), lo que distingue deshidratación, descomposición y combustión; el acoplamiento EM/IR identifica los gases. El equipo indica qué magnitudes cabe esperar. | R1 |
| **Calibración en temperatura (puntos de fusión, puntos de Curie) y en masa**<br/>`calibration` |  | calibración | La temperatura medida por el termopar difiere de la de la muestra; la calibración con metales de referencia o con puntos de Curie corrige este desfase, que depende del caudal y de la velocidad de calentamiento. La norma ISO 11358 describe estas calibraciones. | R2, R1 |
| **Corrección de línea base (crisol vacío en las mismas condiciones)**<br/>`blank_reference` |  | calibración | El empuje del gas varía con la temperatura y da una ganancia aparente de masa de unas décimas de mg; se resta un blanco en las mismas condiciones. Sin él, un porcentaje de injerto o una carga bajos se miden mal. | R2 |
| **Base de cálculo de los porcentajes (masa inicial, masa seca a 150 °C, residuo)**<br/>`mass_loss_reference_basis` |  | tratamiento de datos | Un contenido orgánico o un porcentaje de injerto calculado sobre la masa inicial o sobre la masa seca difiere en la parte de agua fisisorbida; hay que indicar la elección para convertir la pérdida en mmol/g de ligando. | R3 |
| **Definición de la temperatura característica (inicio, pico DTG, T5 %, T10 %)**<br/>`characteristic_temperature_definition` |  | tratamiento de datos | La «temperatura de descomposición» puede ser la temperatura de inicio (intersección de las tangentes), el máximo de DTG o la temperatura al 5 o 10 % de pérdida; estas definiciones difieren en decenas de grados. Sin la definición, no puede compararse la estabilidad térmica de dos materiales. | R1, R2 |
| **Método de análisis cinético (Kissinger, Friedman, Ozawa-Flynn-Wall, ajuste de modelo) y velocidades utilizadas**<br/>`kinetic_method` |  | tratamiento de datos | Una energía de activación obtenida de una sola curva por ajuste de un modelo es poco fiable; la ICTAC recomienda los métodos isoconversionales con al menos tres velocidades de calentamiento. El método y las velocidades condicionan el valor publicado. | R4, R1 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Recomendaciones ICTAC: la masa de muestra, la forma de las partículas, el tipo de crisol, la naturaleza y el caudal del gas y la velocidad de calentamiento cambian la curva ATG/DSC; deben elegirse y declararse. Referencia de base de la plantilla TGA.
- **R2**: Condiciones generales del análisis termogravimétrico (calibración en temperatura y en masa, gas, velocidad de calentamiento, forma de la muestra); redactada para polímeros pero trasladable.
- **R3**: Análisis de composición por ATG con cambio de gas inerte a gas reactivo: materias volátiles, materia combustible (carbono), cenizas; ilustra por qué la atmósfera y el momento del cambio de gas definen el resultado.
- **R4**: Recomendaciones ICTAC sobre el cálculo: métodos isoconversionales a varias velocidades de calentamiento en lugar de un ajuste sobre una sola curva; vista citada en las recomendaciones de 2014.

</details>
