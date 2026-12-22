<!-- langues --><p align="center"><a href="../../../en/grids/measurements/magnetometry.md">English</a> · <a href="../../../../grilles/mesures/magnetometry.md">Français</a> · <b>Español</b></p>

# Magnetometría (VSM, SQUID): ciclos de magnetización, curvas ZFC/FC, susceptibilidad

`magnetometry` · [Volver a las plantillas de medida](README.md)

> Mide la imanación en función del campo aplicado y de la temperatura.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 6 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Foner S., Versatile and sensitive vibrating-sample magnetometer, Review of Scientific Instruments 30 (1959) 548–557. | artículo fundacional | [DOI](https://doi.org/10.1063/1.1716679) | todavía no |
| R2 | Bedanta S., Kleemann W., Supermagnetism, Journal of Physics D: Applied Physics 42 (2009) 013001. | revisión | [DOI](https://doi.org/10.1088/0022-3727/42/1/013001) | todavía no |
| R3 | Sawicki M., Stefanowicz W., Ney A., Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26 (2011) 064006. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1088/0268-1242/26/6/064006) | todavía no |
| R4 | Cullity B. D., Graham C. D., Introduction to Magnetic Materials, 2.ª edición, IEEE Press et Wiley, Hoboken, 2009. | libro de referencia | [enlace](https://libcat.library.tamu.edu/Record/in00002747771) | todavía no |
| R5 | Quantum Design, Application Note 1500-012 (SQUID VSM, champs rémanents de la bobine supraconductrice), 2010. | nota técnica | [enlace](https://qdusa.com/siteDocs/appNotes/1500-012.pdf) | todavía no |
| R6 | Goldfarb R. B., Fickett F. R., Units for Magnetic Properties, NBS Special Publication 696, National Bureau of Standards, 1985. | recomendación | [DOI](https://doi.org/10.6028/NBS.SP.696) | todavía no |

## Explicación

Se mide el momento magnético global de una muestra en función del campo aplicado (ciclo de histéresis M(H)) y de la temperatura (M(T), curvas enfriadas sin campo y con campo, ZFC/FC), con un magnetómetro de muestra vibrante (VSM, Foner 1959) o un SQUID (medida por extracción o SQUID-VSM). El momento, normalizado por la masa o el volumen, da la magnetización de saturación, la magnetización remanente, el campo coercitivo, la temperatura de bloqueo de nanopartículas superparamagnéticas, las temperaturas de ordenamiento y la susceptibilidad. La señal medida es la suma de todo lo que hay en el portamuestras: la calidad del resultado depende tanto de la sustracción de las contribuciones parásitas como del equipo.

**Qué cubre la plantilla.** Incluye: VSM, SQUID (DC, RSO, VSM), magnetómetro de gradiente alterno, medidas M(H), M(T), ZFC/FC, susceptibilidad AC, termorremanencia. Excluye: EPR (plantilla EPR), espectroscopia Mössbauer, dicroísmo magnético (XMCD, variante de XAS), medidas de absorción de microondas (plantilla microwave_vna), separación magnética cualitativa con un imán (propiedad sin medida).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Magnetización de saturación Ms** `saturation_magnetization` | emu/g | Ms: magnetización al campo máximo o extrapolada mediante M en función de 1/H (ley de aproximación), a indicar con el campo y la base de normalización. Mr y Hc: intersecciones del ciclo con los ejes, tras sustraer el fondo y corregir el campo remanente. TB: máximo de la curva ZFC (o máximo de la derivada de ZFC − FC), depende del campo y de la velocidad; relacionada con la anisotropía por KV ≈ 25 kB·TB en un modelo de Néel–Brown sin interacciones (Bedanta y Kleemann). Susceptibilidad paramagnética: ajuste de Curie–Weiss χ = C/(T − θ), de donde se obtiene el momento efectivo. El sufijo precisa la magnitud (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Magnetización remanente Mr** `remanent_magnetization` | emu/g | Ms: magnetización al campo máximo o extrapolada mediante M en función de 1/H (ley de aproximación), a indicar con el campo y la base de normalización. Mr y Hc: intersecciones del ciclo con los ejes, tras sustraer el fondo y corregir el campo remanente. TB: máximo de la curva ZFC (o máximo de la derivada de ZFC − FC), depende del campo y de la velocidad; relacionada con la anisotropía por KV ≈ 25 kB·TB en un modelo de Néel–Brown sin interacciones (Bedanta y Kleemann). Susceptibilidad paramagnética: ajuste de Curie–Weiss χ = C/(T − θ), de donde se obtiene el momento efectivo. El sufijo precisa la magnitud (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Campo coercitivo Hc** `coercivity` | Oe | Ms: magnetización al campo máximo o extrapolada mediante M en función de 1/H (ley de aproximación), a indicar con el campo y la base de normalización. Mr y Hc: intersecciones del ciclo con los ejes, tras sustraer el fondo y corregir el campo remanente. TB: máximo de la curva ZFC (o máximo de la derivada de ZFC − FC), depende del campo y de la velocidad; relacionada con la anisotropía por KV ≈ 25 kB·TB en un modelo de Néel–Brown sin interacciones (Bedanta y Kleemann). Susceptibilidad paramagnética: ajuste de Curie–Weiss χ = C/(T − θ), de donde se obtiene el momento efectivo. El sufijo precisa la magnitud (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Temperatura de bloqueo TB** `blocking_temperature` | K | Ms: magnetización al campo máximo o extrapolada mediante M en función de 1/H (ley de aproximación), a indicar con el campo y la base de normalización. Mr y Hc: intersecciones del ciclo con los ejes, tras sustraer el fondo y corregir el campo remanente. TB: máximo de la curva ZFC (o máximo de la derivada de ZFC − FC), depende del campo y de la velocidad; relacionada con la anisotropía por KV ≈ 25 kB·TB en un modelo de Néel–Brown sin interacciones (Bedanta y Kleemann). Susceptibilidad paramagnética: ajuste de Curie–Weiss χ = C/(T − θ), de donde se obtiene el momento efectivo. El sufijo precisa la magnitud (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |

## Ajustes

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tipo y modelo de magnetómetro (VSM, SQUID-VSM, SQUID DC o RSO, AGM)**<br/>`magnetometer_type` |  | instrumento | La sensibilidad va de unos 10−6 emu para un VSM con electroimán a 10−8 emu para un SQUID; el campo máximo va de 1–2 T (electroimán) a 7–14 T (bobina superconductora); los artefactos difieren (campo remanente de las bobinas superconductoras, efecto del tamaño de la muestra). Sawicki et al. describen los artefactos propios de los magnetómetros SQUID comerciales. El tipo suele indicarse, y también el modelo. | R1, R4, R3 |
| **Campo máximo aplicado e intervalo del ciclo**<br/>`field_range` | kOe o T | adquisición | Una magnetización «de saturación» leída al campo máximo de un electroimán (1–2 T) subestima la saturación de las nanopartículas, cuya magnetización se acerca lentamente a la saturación debido a los espines superficiales desordenados; se necesita el campo máximo para juzgar si se alcanza la saturación, o extrapolar M en función de 1/H. Indicado en 4 medidas v2 de 5. | R3, R2 |
| **Temperatura de medida de los ciclos (e intervalo para M(T))**<br/>`measurement_temperature` | K | adquisición | La misma muestra de nanopartículas es superparamagnética (sin coercitividad) por encima de su temperatura de bloqueo y ferromagnética por debajo; la magnetización de saturación y la coercitividad cambian mucho entre 5 K y 300 K. Siempre indicada en las medidas v2 (5 de 5), a veces solo implícitamente «a temperatura ambiente». | R2, R3 |
| **Protocolo ZFC/FC (campo de enfriamiento, campo de medida, intervalo y velocidad de temperatura, desmagnetización previa de la bobina)**<br/>`zfc_fc_protocol`<br/>*solo si: curvas ZFC/FC medidas* | Oe, K/min | adquisición | La temperatura de bloqueo leída en la curva ZFC depende del campo de medida (disminuye cuando aumenta el campo) y de la velocidad de barrido; un campo residual de la bobina durante el enfriamiento «sin campo» hace que la curva ZFC sea en parte FC. Bedanta y Kleemann describen estas medidas para distinguir el superparamagnetismo de los estados colectivos. Esencial en cuanto se publican curvas ZFC/FC. | R2, R5 |
| **Masa (o volumen) de la muestra y magnitud de normalización (masa total, masa de la fase magnética, masa de metal)**<br/>`sample_mass` | mg | muestra | La magnetización en emu/g se calcula dividiendo el momento por una masa: la de la muestra entera (con ligandos, recubrimiento de sílice o de polímero, soporte) o la de la fase magnética sola. Una magnetización «baja» de una partícula recubierta puede no ser más que un efecto de dilución; sin la base de normalización, las comparaciones son imposibles. Rara vez se explicita. | R3, R1 |
| **Sustracción del portamuestras, del sustrato y de las contribuciones diamagnéticas o paramagnéticas**<br/>`sample_holder_background` | emu | tratamiento de datos | En una muestra poco magnética (óxido dopado, «ferromagnetismo» de materiales no magnéticos, película delgada sobre sustrato), la señal del portamuestras, del sustrato diamagnético y de una contaminación ferrosa (pinzas, espátula, pegamento) puede dominar; Sawicki et al. detallan estos artefactos y sus correcciones. Una pendiente diamagnética restada a mano también puede crear una saturación artificial. Casi nunca se describe. | R3 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Velocidad o modo de barrido del campo (continuo, escalonado, oscilación hasta cero)**<br/>`field_sweep_rate` | Oe/s | adquisición | En partículas próximas al bloqueo, el campo coercitivo depende del tiempo de medida (relajación térmicamente activada); la forma de aproximarse a los campos cambia además el campo remanente de la bobina superconductora (1 Oe tras la puesta a cero, 2,5 Oe tras oscilar desde varios teslas según la nota 1500-012 de Quantum Design). Rara vez se indica. | R5, R2 |
| **Acondicionamiento (polvo compactado en cápsula, inmovilizado en resina o parafina, dispersión congelada, película y orientación respecto al campo)**<br/>`sample_preparation` |  | muestra | Un polvo móvil se reorienta en el campo y deforma el ciclo; una dispersión líquida por encima de su punto de fusión se relaja por rotación de las partículas (relajación browniana); una película no tiene la misma coercitividad en el plano que fuera del plano. Sawicki et al. muestran además el efecto de la forma y de la posición de la muestra respecto a las bobinas. Indicado en 1 medida v2 (fuera de plantilla). | R3, R2 |
| **Corrección del campo remanente de la bobina (patrón paramagnético Pd o Gd2O3, desmagnetización)**<br/>`remanent_field_correction` | Oe | calibración | El campo mostrado por un magnetómetro de bobina superconductora se calcula a partir de la corriente: tras pasar por un campo alto, el campo real difiere de unos pocos Oe a varias decenas de Oe, lo que falsea las coercitividades bajas e incluso puede invertir un ciclo. Quantum Design documenta estos campos remanentes y su corrección. Esencial para coercitividades de unas decenas de Oe. | R5, R3 |
| **Calibración del momento (patrón de Ni, Pd, YIG) y fecha**<br/>`calibration` |  | calibración | El momento medido depende de la geometría de detección: la calibración con un patrón de la misma forma y posición que la muestra fija la exactitud absoluta (unos %); una muestra de forma distinta exige un factor de corrección (Sawicki et al.). Citada en 1 medida v2 (fuera de plantilla). | R3, R1 |
| **Corrección del campo desmagnetizante (factor de forma)**<br/>`demagnetization_correction` |  | tratamiento de datos | El campo interno de una muestra imanada es H − N·M; en una película medida perpendicularmente o un material muy imanado, no corregir cambia la susceptibilidad inicial y la forma del ciclo. Cullity y Graham tratan este factor en detalle. Rara vez necesario en polvos diluidos, pero debe precisarse en películas y muestras masivas. | R4 |
| **Sistema de unidades y conversiones (emu/g, A·m²/kg, Oe, T)**<br/>`unit_system` |  | tratamiento de datos | Los artículos mezclan unidades CGS y SI (1 emu/g = 1 A·m²/kg; 1 Oe ≈ 79,6 A/m; μ0H en T) y a veces confunden campo e inducción; la nota NBS SP 696 de Goldfarb y Fickett da las conversiones de referencia. Una unidad mal leída falsea un valor en un factor 4π o 1000. | R6 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Artículo fundacional del magnetómetro de muestra vibrante: principio, sensibilidad, medidas en campo, en temperatura y en orientación.
- **R2**: Revisión del magnetismo de los conjuntos de nanopartículas: superparamagnetismo (modelo de Néel–Brown), vidrios de superespines, superferromagnetismo; medidas ZFC/FC, relajación y efectos de las interacciones.
- **R3**: Artefactos de los magnetómetros SQUID comerciales, ligados al equipo y al usuario: tamaño y posición de la muestra (factores de corrección), sustrato, contaminación ferrosa, sustracción del fondo. Prepublicación arXiv en acceso abierto.
- **R4**: Manual de referencia: magnitudes y unidades, medidas (VSM, SQUID, AGM), campo desmagnetizante, anisotropía, ciclos de histéresis, superparamagnetismo. Base de toda la plantilla.
- **R5**: Nota de fabricante (sin revisión por pares): campos remanentes típicos (alrededor de 1 Oe tras la puesta a cero, 2,5 Oe tras oscilar desde varios teslas), efecto en las medidas ZFC y a campo bajo. Título exacto no recogido.
- **R6**: Tabla de conversión CGS–SI de las magnitudes magnéticas, convenciones B = μ0(H + M).

</details>
