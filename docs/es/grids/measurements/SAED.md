<!-- langues --><p align="center"><a href="../../../en/grids/measurements/SAED.md">English</a> · <a href="../../../../grilles/mesures/SAED.md">Français</a> · <b>Español</b></p>

# Difracción de electrones de área seleccionada (TEM)

`SAED` · [Volver a las plantillas de medida](README.md)

> Da el diagrama de difracción de una pequeña zona elegida en el microscopio electrónico.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 4 esenciales, 5 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| E1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | libro de referencia | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | todavía no |
| E2 | ISO 25498:2025, Microbeam analysis — Analytical electron microscopy — Selected area electron diffraction analysis using a transmission electron microscope (sustituye a ISO 25498:2018 y 2010). | norma | [enlace](https://standards.iteh.ai/catalog/standards/iso/ca4713de-bc0e-4451-be7c-dc83428e3511/iso-25498-2025) | todavía no |
| E3 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revisión | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | todavía no |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/nmeth.2089) | todavía no |

## Explicación

En un microscopio electrónico de transmisión, un diafragma situado en el plano imagen del objetivo selecciona una zona de la muestra (del orden de 0,1 a unos pocos micrómetros) cuyo patrón de difracción se registra en el plano focal. Como la longitud de onda de los electrones (2,51 pm a 200 kV) es muy corta, los ángulos de Bragg son pequeños y el patrón es una sección plana de la red recíproca: manchas para un monocristal orientado según un eje de zona, anillos para un policristal, halos difusos para un amorfo. Las distancias d se obtienen mediante la relación de cámara R·d = λL, tras calibrar la constante λL.

**Qué abarca la plantilla.** Incluye: difracción de área seleccionada en polvos dispersos, cortes y láminas delgadas, en modo de manchas o de anillos, indexación y medida de d. Las variantes con haz convergente o nanométrico (CBED, NBED, precesión) y la transformada de Fourier de imágenes de alta resolución no pertenecen a esta plantilla: la FFT de una imagen HRTEM se trata en la plantilla TEM. La difracción de electrones 3D para resolver una estructura no está cubierta.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Distancia interplanar** `d_spacing` | Å; nm | d = λL / R, con R la distancia entre la mancha (o el anillo) y el centro, medida preferiblemente como la semidistancia entre manchas simétricas; λL es la constante de cámara calibrada. Precisión del orden del uno por ciento como máximo. | E2, E1 |
| **Fase identificada por indexación** `phase` |  | Correspondencia de las d y de los ángulos entre manchas (o de la secuencia de anillos) con una estructura de referencia; poco discriminante entre fases próximas sin calibración, debe contrastarse con la difracción de rayos X. | E2, E1 |
| **Carácter monocristalino, policristalino o amorfo de la zona seleccionada** `crystallinity` |  | Manchas discretas (monocristal), anillos continuos o punteados (policristal, más o menos texturado), halos difusos (amorfo); vale para la zona seleccionada y puede modificarse por la irradiación. | E1, E3 |
| **Parámetros de red estimados** `lattice_parameter` | Å | Calculados a partir de varias d indexadas; incertidumbre muy superior a la de un refinamiento de difracción de rayos X. | E2 |
| **Manchas de superestructura atribuidas a un orden de vacantes** `oxygen_vacancy_evidence` |  | Reflexiones adicionales (superestructura) interpretadas como un orden de vacantes; deben distinguirse de la doble difracción y de las reflexiones prohibidas que el espesor hace visibles. | E1 |

## Ajustes

### Esenciales (4)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Tensión de aceleración**<br/>`accelerating_voltage` | kV | instrumento | El voltaje fija la longitud de onda relativista de los electrones y por tanto, junto con la longitud de cámara, la conversión de los radios de los anillos en distancias d; condiciona además el daño por irradiación (desplazamiento de átomos por encima de un umbral de voltaje, radiólisis más intensa a bajo voltaje en materiales aislantes u orgánicos). Valores habituales: de 80 a 300 kV. | E1, E3 |
| **Longitud de cámara nominal (o constante de cámara λL)**<br/>`camera_length` | cm | adquisición | La distancia d se calcula mediante d = λL/R: sin una longitud de cámara calibrada, las distancias medidas en un patrón no son absolutas y la indexación no puede distinguir dos fases de celdas próximas. La longitud nominal que muestra el microscopio depende de la excitación de las lentes y de la altura de la muestra; la norma ISO 25498 describe la calibración de la constante de difracción. | E2, E1 |
| **Calibración de la constante de cámara con un patrón (oro o aluminio policristalino evaporado, TlCl) o con una fase conocida de la muestra**<br/>`calibration` |  | calibración | La calibración sobre una película policristalina de anillos conocidos, en las mismas condiciones ópticas y a la misma altura que la muestra, reduce la incertidumbre en d a alrededor del uno por ciento; sin ella, puede alcanzar varios por ciento, demasiado para separar polimorfos. ISO 25498 la convierte en una etapa del método. Los artículos escriben «SAED pattern indexed to» sin decir cómo se estableció la escala. | E2, E1 |
| **Ficha o estructura de referencia utilizada para la indexación (PDF, CIF)**<br/>`reference_pattern`<br/>*solo si: anillos o manchas indexados* |  | tratamiento de datos | La indexación consiste en hacer corresponder las distancias y los ángulos medidos con una estructura: sin la referencia, un lector no puede comprobar si se descartaron fases vecinas (anatasa y rutilo, espinelas). Como la precisión de la SAED es inferior a la de la difracción de rayos X, la asignación debe ser coherente con esta. | E2, E1 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Diafragma de selección de área: diámetro (o tamaño de la zona seleccionada referido a la muestra)**<br/>`selected_area_aperture` | µm | adquisición | El tamaño de la zona seleccionada decide lo que representa el patrón: un solo cristal, unos pocos granos o un agregado de numerosas nanopartículas (anillos). Una conclusión «monocristalino» o «policristalino» solo vale para esa zona; el error de selección debido a la aberración esférica limita la zona más pequeña realmente seleccionada. | E1, E2 |
| **Eje de zona e inclinación (patrón de manchas de un monocristal)**<br/>`zone_axis` |  | adquisición | Un patrón de manchas solo es indexable sin ambigüedad si se identifica el eje de zona y, a menudo, se confirma con un segundo eje obtenido por inclinación; una sola sección de la red recíproca puede ser compatible con varias fases. El eje de zona informa también sobre la dirección de crecimiento de los nanohilos o la orientación de las facetas. | E1, E2 |
| **Preparación: dispersión de polvo sobre rejilla (disolvente, sonicación), lámina delgada (adelgazamiento iónico, FIB, ultramicrotomía), soporte**<br/>`sample_preparation` |  | muestra | El espesor y el soporte (película de carbono amorfo) añaden dispersión difusa; un polvo molido o un adelgazamiento iónico pueden amorfizar o transformar la superficie. Se aplican las mismas condiciones que para la imagen TEM; se indican en 14 medidas TEM v2 de 53. | E1 |
| **Dosis o densidad de corriente electrónica, modo de baja dosis, temperatura del portaobjetos (crio)**<br/>`electron_dose` | e⁻/Å² | adquisición | Los MOF, COF, perovskitas híbridas, zeolitas y polímeros se amorfizan bajo el haz en unos segundos o minutos: un patrón «amorfo» puede deberse a la propia medida. Egerton et al. describen radiólisis, calentamiento, carga y desplazamiento de átomos, y las estrategias para reducirlos (baja dosis, enfriamiento). Casi nunca se indica. | E3 |
| **Medida del patrón: radios de los anillos o distancias entre manchas simétricas, perfil radial integrado, programa (ImageJ, CrysTBox, ProcessDiffraction, DigitalMicrograph)**<br/>`pattern_measurement_method` |  | tratamiento de datos | El centro del patrón, saturado por el haz transmitido, es difícil de localizar: ISO 25498 recomienda medir la distancia entre dos manchas simétricas hkl y −h−k−l en lugar de un radio. La integración radial de un patrón de anillos da un perfil comparable a un difractograma de rayos X. El método fija la precisión de las d publicadas. | E2, T6 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **E1**: Manual de referencia de microscopía electrónica de transmisión: formación e indexación de patrones de difracción, diafragma de selección de área, constante de cámara, ejes de zona, doble difracción.
- **E2**: Norma del método: adquisición de los patrones, indexación, calibración de la constante de difracción, medida de las distancias entre manchas simétricas y no desde el centro saturado.
- **E3**: Revisión muy citada sobre el daño por irradiación (calentamiento, carga, radiólisis, desplazamiento, pulverización, contaminación) y las estrategias para reducirlo; justifica el ajuste de la dosis.
- **T6**: Referencia del programa ImageJ, empleado para medir patrones e imágenes.

</details>
