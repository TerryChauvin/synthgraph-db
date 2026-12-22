<!-- langues --><p align="center"><a href="../../../en/grids/measurements/rheometry.md">English</a> · <a href="../../../../grilles/mesures/rheometry.md">Français</a> · <b>Español</b></p>

# Reometría rotacional y oscilatoria (viscosidad, módulos viscoelásticos, esfuerzo umbral)

`rheometry` · [Volver a las plantillas de medida](README.md)

> Mide la viscosidad y la elasticidad de una suspensión, un gel o una pasta.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 5 recomendados |
| **Fuentes** | 2, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Mezger T. G., The Rheology Handbook: for users of rotational and oscillatory rheometers, 5e édition, Vincentz Network, 2020. | libro de referencia | [DOI](https://doi.org/10.1515/9783748603702) | todavía no |
| R2 | Ewoldt R. H., Johnston M. T., Caretta L. M., Experimental challenges of shear rheology: how to avoid bad data, in Spagnolie S. (dir.), Complex Fluids in Biological Systems, Springer, 2015. | revisión | [DOI](https://doi.org/10.1007/978-1-4939-2065-5_6) | todavía no |

## Explicación

Un reómetro impone una velocidad de cizalla (o un esfuerzo) a la muestra colocada en una geometría conocida (cono-plato, plato-plato, cilindros coaxiales) y mide el par (o la velocidad). En flujo continuo se obtiene la viscosidad en función de la velocidad de cizalla; en oscilación, los módulos de almacenamiento G′ y de pérdida G″ en función de la amplitud y la frecuencia, de donde se deducen la región viscoelástica lineal, el carácter de gel o de líquido y el esfuerzo umbral. Las medidas son sensibles al deslizamiento en las paredes, a la evaporación, a la historia de cizalla y a los límites de par y de inercia del equipo.

**Qué cubre la plantilla.** Incluye: curvas de flujo, barridos en amplitud y en frecuencia, fluencia y recuperación, tixotropía, seguimiento de la gelificación en el tiempo o en temperatura, tintas de impresión, suspensiones de nanoláminas, hidrogeles. Excluye: los ensayos mecánicos sobre sólidos (mechanical_test), la viscosidad capilar de una disolución polimérica para la masa molar (chromatography_ms o medida específica).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Viscosidad (a una velocidad de cizalla dada, a cizalla nula)** `viscosity` | Pa·s | η = τ/γ̇ en régimen estacionario; viscosidad a cizalla nula por extrapolación de un modelo (Cross, Carreau). | R1 |
| **Módulos de almacenamiento G′ y de pérdida G″ (y tan δ)** `viscoelastic_modulus` | Pa | Respuesta en oscilación en la región lineal, a frecuencia y amplitud declaradas; gel si G′ > G″ y poco dependiente de la frecuencia. | R1 |
| **Esfuerzo umbral** `yield_stress` | Pa | Ajuste Herschel-Bulkley de la curva de flujo, fin de la región lineal o cruce G′ = G″ en un barrido de amplitud; precisar el método. | R1 |

## Ajustes

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo de ensayo (flujo continuo, barrido de amplitud, barrido de frecuencia, fluencia, rampa de temperatura, tixotropía)**<br/>`rheology_test_mode` |  | adquisición | Cada ensayo da una magnitud distinta: la viscosidad de flujo continuo y la viscosidad compleja oscilatoria solo coinciden en algunos fluidos (regla de Cox-Merz); un módulo G′ solo tiene sentido en la región lineal identificada por un barrido de amplitud. | R1 |
| **Geometría de medida (cono-plato: diámetro, ángulo; plato-plato: diámetro, entrehierro; Couette) y estado de la superficie**<br/>`specimen_geometry` | mm | instrumento | La geometría fija el campo de cizalla (homogéneo en cono-plato, variable en plato-plato) y el volumen; un entrehierro demasiado pequeño frente al tamaño de las partículas o agregados falsea la medida, y las superficies lisas favorecen el deslizamiento en las paredes de suspensiones y geles. Citada en la medida v2. | R2, R1 |
| **Intervalo barrido (velocidades de cizalla, frecuencias, amplitudes) y número de puntos**<br/>`scan_range` | s⁻¹ ; rad/s | adquisición | A bajas velocidades, el par medido puede caer por debajo de la resolución del equipo y crear una falsa pseudoplasticidad; a altas velocidades, la inercia, las inestabilidades y la expulsión de la muestra crean una falsa dilatancia (Ewoldt et al.). El intervalo debe mantenerse dentro de los límites del equipo. Citado en la medida v2. | R2 |
| **Amplitud de deformación o de esfuerzo de los ensayos oscilatorios y región lineal identificada**<br/>`strain_amplitude`<br/>*solo si: medida oscilatoria* | % | adquisición | Más allá de la región viscoelástica lineal, G′ y G″ dependen de la amplitud y la estructura del gel se destruye; el barrido de frecuencia debe hacerse a una amplitud elegida dentro de esa región. | R1 |
| **Temperatura de medida y regulación (Peltier, baño)**<br/>`measurement_temperature` | °C | adquisición | La viscosidad de los líquidos disminuye unos puntos porcentuales por grado; la gelificación termosensible (gelatina, poloxámeros) se produce en unos pocos grados. Citada en la medida v2. | R1 |
| **Concentración o fracción volumétrica de la muestra (y medio)**<br/>`mass_concentration` | % en masa | muestra | La viscosidad de una suspensión crece muy fuertemente al acercarse a la fracción de empaquetamiento; la de una dispersión de nanoláminas depende además de su tamaño y exfoliación. Citada en la medida v2. | R1 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Colocación e historia de cizalla (precizalla, tiempo de reposo, carga)**<br/>`preshear_protocol` | s | muestra | Los materiales tixotrópicos conservan la memoria de la carga; una precizalla seguida de un reposo fijado borra esta historia y hace repetibles los ensayos. | R1, R2 |
| **Limitación de la evaporación (trampa de disolvente, aceite de sellado, tapa)**<br/>`evaporation_control` |  | adquisición | La evaporación en el borde de la geometría forma una piel que aumenta el par y falsea G′ con el tiempo, sobre todo en plato-plato y en ensayos largos; Ewoldt et al. la incluyen entre los artefactos habituales. | R2 |
| **Duración de medida por punto (tiempo de integración, criterio de régimen estacionario)**<br/>`equilibration_interval` | s | adquisición | En flujo, un punto leído antes del régimen estacionario subestima o sobrestima la viscosidad de un fluido estructurado; a baja frecuencia se necesitan varios ciclos. | R2 |
| **Reómetro (de esfuerzo o de deformación impuestos, par mínimo, inercia)**<br/>`instrument_model` |  | instrumento | Los límites inferiores de par y la inercia del equipo definen la ventana de medida válida; Ewoldt et al. proponen trazar estos límites en las curvas para detectar los datos fuera de la ventana. | R2 |
| **Modelo ajustado (ley de potencia, Herschel-Bulkley, Cross, Carreau) e intervalo de ajuste**<br/>`fitting` |  | tratamiento de datos | El índice de flujo, la consistencia y el esfuerzo umbral dependen del modelo y del intervalo; un umbral obtenido de un ajuste Herschel-Bulkley y otro obtenido del cruce G′ = G″ no son la misma magnitud. | R1 |

<details>
<summary>Qué aporta cada fuente (2)</summary>

- **R1**: Manual de referencia de los ensayos rotacionales y oscilatorios: geometrías de medida, barridos en amplitud y en frecuencia, región viscoelástica lineal, fluencia y relajación, guía de elección de ensayos.
- **R2**: Muestra cómo la resolución del equipo a baja velocidad y los flujos no ideales a alta velocidad hacen aparecer falsamente un comportamiento pseudoplástico o dilatante; límites de par, inercia, deslizamiento y evaporación.

</details>
