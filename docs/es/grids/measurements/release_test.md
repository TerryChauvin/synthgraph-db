<!-- langues --><p align="center"><a href="../../../en/grids/measurements/release_test.md">English</a> · <a href="../../../../grilles/mesures/release_test.md">Français</a> · <b>Español</b></p>

# Ensayo de liberación in vitro de una molécula cargada (fármaco, plaguicida, biocida)

`release_test` · [Volver a las plantillas de medida](README.md)

> Sigue a lo largo del tiempo la liberación de una molécula cargada en el material.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 4 recomendados |
| **Fuentes** | 3, de las cuales 0 verificadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | D'Souza S., A review of in vitro drug release test methods for nano-sized dosage forms, Advances in Pharmaceutics 2014 (2014) 304757. | revisión | [DOI](https://doi.org/10.1155/2014/304757) | todavía no |
| R2 | Costa P., Sousa Lobo J. M., Modeling and comparison of dissolution profiles, European Journal of Pharmaceutical Sciences 13 (2001) 123–133. | revisión | [DOI](https://doi.org/10.1016/S0928-0987(01)00095-1) | todavía no |
| R3 | United States Pharmacopeia, USP 38–NF 33, chapitre général <711> Dissolution, 2015. | norma | [enlace](https://drugfuture.com/Pharmacopoeia/usp38/data/v38332/usp38nf33s2_c711.html) | todavía no |

## Explicación

El soporte cargado se dispersa o se coloca en un medio de liberación (tampón, medio simulado) a temperatura y agitación fijadas; se toman muestras del medio a lo largo del tiempo y se cuantifica la molécula liberada, expresada como porcentaje acumulado de la cantidad cargada. La forma del perfil se ajusta con modelos (orden cero, primer orden, Higuchi, Korsmeyer-Peppas, Weibull) que informan sobre el mecanismo. El perfil depende del dispositivo (bolsa de diálisis, toma de muestra y separación, aparato normalizado), de las condiciones sink, del pH y de la forma de contabilizar la cantidad total cargada.

plasma_treat

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Porcentaje acumulado liberado a lo largo del tiempo** `drug_release` | % | Cantidad acumulada cuantificada (corregida por las tomas de muestra) referida a la cantidad cargada determinada por otra vía. | R1, R2 |
| **Parámetros del modelo de liberación (k, exponente n de Korsmeyer-Peppas, constante de Higuchi)** `kinetics_fit` |  | Ajuste de Mt/M∞ = k·tⁿ, Mt/M∞ = kH·√t, etc., en el intervalo de validez del modelo. | R2 |

## Ajustes

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Dispositivo (bolsa de diálisis, toma de muestra y centrifugación, flujo continuo, aparato de disolución de paleta o de cestillo, celda de Franz)**<br/>`release_apparatus` |  | instrumento | Con una bolsa de diálisis se mide la liberación y después la difusión a través de la membrana, que puede ser la etapa limitante o retener la molécula; D'Souza muestra que los métodos no dan los mismos perfiles para un mismo nanovector y que ninguno es farmacopeico. | R1, R3 |
| **Membrana de diálisis: corte molecular (MWCO), material, volumen interno**<br/>`membrane_cutoff`<br/>*solo si: liberación a través de una bolsa de diálisis* | kDa | instrumento | El corte debe dejar pasar libremente la molécula libre y retener el soporte; una molécula hidrófoba se adsorbe en la celulosa regenerada y frena la liberación aparente. | R1 |
| **Cantidad de soporte cargado (y cantidad de molécula correspondiente) introducida**<br/>`tested_material_dose` | mg | muestra | Junto con el volumen, fija la concentración máxima alcanzable en el medio y, por tanto, las condiciones sink; es la base del porcentaje liberado. Citada en la medida v2. | R1 |
| **Determinación de la cantidad total cargada que sirve de 100 % (disolución completa, ATG, extracción) y porcentaje de carga**<br/>`total_payload_determination` | % en masa | tratamiento de datos | El porcentaje acumulado se refiere a una cantidad cargada medida por otro método; una subestimación de la carga da liberaciones superiores al 100 % o demasiado favorables. El método y el valor de la carga deben acompañar al perfil. | R1, R2 |
| **Medio de liberación (tampón y su concentración, tensioactivo, enzima, medio simulado)**<br/>`test_medium` |  | adquisición | La solubilidad de la molécula en el medio y la adición de un tensioactivo (Tween 80) o de enzimas cambian el perfil; un tampón de baja capacidad deriva en pH durante el ensayo. Citado en la medida v2. | R1, R3 |
| **pH del medio (y pH sucesivos en una liberación activada)**<br/>`solution_ph` |  | adquisición | Los soportes sensibles al pH (quitosano, poliácidos, sílice aminada) liberan de forma distinta a pH 5,0 y 7,4; el pH es la variable de interés de muchos artículos. Citado en la medida v2. | R1 |
| **Temperatura del ensayo**<br/>`temperature` | °C | adquisición | La difusión y la disolución dependen de la temperatura; 37 ± 0,5 °C es la referencia en los ensayos biológicos (USP <711>), 25 °C en plaguicidas. Citada en la medida v2. | R3 |
| **Agitación (tipo, velocidad: agitador orbital, paleta en rpm)**<br/>`agitation` | rpm | adquisición | La agitación regula el espesor de la capa de difusión y la homogeneidad de las muestras; los aparatos normalizados fijan una geometría y una velocidad para que la hidrodinámica sea reproducible. Citada en la medida v2. | R3 |
| **Volumen del medio de liberación (dentro y fuera de la bolsa de diálisis)**<br/>`solution_volume` | mL | adquisición | El volumen fija las condiciones sink: la concentración alcanzada debe quedar muy por debajo de la solubilidad; si no, la liberación se frena artificialmente. Citado en la medida v2. | R1, R3 |
| **Muestreo: instantes, volumen extraído, reposición con medio nuevo**<br/>`sampling_protocol` | mL | adquisición | Cada toma de muestra retira molécula; sin reposición o sin corrección, el acumulado es erróneo, y la reposición modifica las condiciones sink. El calendario de muestreo determina además la calidad del ajuste de los modelos. | R1 |
| **Cuantificación (UV-visible a una λ dada, fluorescencia, HPLC) y separación del soporte antes de cuantificar**<br/>`concentration_assay` |  | tratamiento de datos | Las nanopartículas que quedan en la muestra dispersan la luz y falsean un análisis UV; una molécula que se degrada en el medio (hidrólisis, fotólisis) debe cuantificarse con un método separativo. Citado en la medida v2. | R1 |
| **Número de ensayos repetidos**<br/>`replicates` |  | adquisición | Los perfiles de liberación son dispersos; las comparaciones de perfiles (factor de similitud f2) exigen varias repeticiones. Citado en la medida v2. | R2 |

### Recomendados (4)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Verificación de las condiciones sink (relación volumen / volumen de saturación)**<br/>`sink_condition` |  | adquisición | La definición habitual exige un volumen de al menos tres veces el necesario para saturar el medio; para una molécula poco soluble, se necesita un tensioactivo o una renovación del medio. | R3, R1 |
| **Corrección del acumulado por las tomas de muestra y la dilución**<br/>`cumulative_correction` |  | tratamiento de datos | El porcentaje acumulado en la toma n debe sumar las cantidades retiradas en las tomas anteriores; omitirlo subestima la liberación tardía. | R2 |
| **Calibración del análisis en el medio de liberación**<br/>`calibration` |  | calibración | El coeficiente de absorción depende del pH y del tensioactivo; la calibración debe hacerse en cada medio. | R1 |
| **Modelos ajustados (orden cero, primer orden, Higuchi, Korsmeyer-Peppas, Weibull) e intervalo (a menudo < 60 % liberado para Korsmeyer-Peppas)**<br/>`fitting` |  | tratamiento de datos | El exponente n de Korsmeyer-Peppas solo tiene sentido mecanístico en la primera parte del perfil y para una geometría dada; Costa y Sousa Lobo recuerdan las condiciones de aplicación de cada modelo. | R2 |

<details>
<summary>Lo que aporta cada fuente (3)</summary>

- **R1**: Revisión de los métodos de liberación in vitro de nanovectores (toma de muestra y separación, flujo continuo, bolsa de diálisis): ningún método farmacopeico; la membrana de diálisis puede retener la molécula y frenar la liberación aparente.
- **R2**: Revisión de los modelos de perfiles de disolución y de liberación (orden cero, primer orden, Higuchi, Korsmeyer-Peppas, Weibull…) y de los métodos de comparación estadística de perfiles.
- **R3**: Aparatos de disolución normalizados (cestillo, paleta…) a 37 ± 0,5 °C, geometría de los vasos, volúmenes y muestreos; referencia de las condiciones de ensayo incluso para formas no farmacéuticas.

</details>
