<!-- langues --><p align="center"><a href="../../../en/grids/measurements/contact_angle.md">English</a> · <a href="../../../../grilles/mesures/contact_angle.md">Français</a> · <b>Español</b></p>

# Ángulo de contacto (gota sésil, ángulos de avance y retroceso, energía superficial)

`contact_angle` · [Volver a las plantillas de medida](README.md)

> Mide el ángulo de una gota depositada: ¿la superficie atrae el agua o la repele?

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 6 recomendados |
| **Fuentes** | 2, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Huhtamäki T., Tian X., Korhonen J. T., Ras R. H. A., Surface-wetting characterization using contact-angle measurements, Nature Protocols 13 (2018) 1521–1538. | revisión | [DOI](https://doi.org/10.1038/s41596-018-0003-z) | todavía no |
| R2 | Law K.-Y., Water–surface interactions and definitions for hydrophilicity, hydrophobicity and superhydrophobicity, Pure and Applied Chemistry 87 (2015). | revisión | [DOI](https://doi.org/10.1515/pac-2014-1206) | todavía no |

## Explicación

Se deposita una gota de un líquido sonda sobre una superficie plana y se mide, por análisis de imagen (goniómetro), el ángulo entre la tangente al perfil de la gota y la superficie en el punto triple. El ángulo estático depende de la historia de la gota; los ángulos de avance (gota que crece) y de retroceso (gota que se retrae) acotan la histéresis y caracterizan mejor la superficie. Con varios líquidos de tensiones conocidas se calcula la energía superficial (Owens-Wendt, van Oss). La rugosidad, la heterogeneidad química, la contaminación y la evaporación modifican mucho los valores.

**Qué cubre la plantilla.** Incluye: gota sésil estática y dinámica (avance, retroceso, plano inclinado, ángulo de deslizamiento), burbuja cautiva, método de Wilhelmy, ángulos sobre polvos compactados, cálculo de la energía superficial. Excluye: la sorción de vapor de agua (vapor_adsorption_test), la tensión superficial de un líquido solo.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Ángulo de contacto (estático, de avance, de retroceso, histéresis)** `contact_angle` | ° | Ángulo entre la tangente al perfil y la línea base, promedio de varias gotas; histéresis = avance − retroceso; precisar el modo. | R1 |
| **Energía libre superficial y sus componentes** `surface_energy` | mJ/m² | Ecuación de Young combinada con el modelo elegido (Owens-Wendt: γL(1 + cos θ) = 2(√γSdγLd + √γSpγLp)) sobre al menos dos líquidos. | R1 |
| **Ángulo de deslizamiento (plano inclinado)** `sliding_angle` | ° | Inclinación del plano a la que una gota de volumen dado empieza a rodar; depende del volumen y de la histéresis. | R1, R2 |

## Ajustes

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Líquido sonda (agua ultrapura, diyodometano, formamida…) y su pureza**<br/>`probe_liquid` |  | instrumento | El ángulo depende de la tensión superficial del líquido; el agua es sensible a contaminantes tensioactivos que la reducen; un cálculo de energía superficial exige al menos dos líquidos con componentes polar y dispersiva conocidas. Citado en las 3 medidas v2. | R1, R2 |
| **Volumen de gota**<br/>`drop_volume` | µL | adquisición | Una gota demasiado grande se aplana por la gravedad (más allá de la longitud capilar ≈ 2,7 mm para el agua) y el ajuste del perfil deja de ser válido; una gota demasiado pequeña se evapora deprisa y el ángulo deriva. Los volúmenes habituales van de 2 a 10 µL; el protocolo de Huhtamäki varía el volumen para medir avance y retroceso. Citado en las 3 medidas v2. | R1 |
| **Modo de medida (estático, avance-retroceso por variación de volumen, plano inclinado, Wilhelmy)**<br/>`contact_angle_mode` |  | adquisición | Un ángulo estático puede tomar cualquier valor entre el ángulo de retroceso y el de avance según cómo se deposite la gota; Huhtamäki et al. recomiendan medir ambos ángulos, y Law propone definir la hidrofobicidad por el ángulo de retroceso. Sin el modo, un valor de 95° no dice si la superficie es hidrófoba. | R1, R2 |
| **Preparación de la superficie (limpieza, secado, compactación de un polvo en pastilla, película depositada) y rugosidad**<br/>`sample_preparation` |  | muestra | Un polvo prensado en pastilla tiene una rugosidad y una porosidad que cambian el ángulo aparente (regímenes de Wenzel y de Cassie-Baxter); una contaminación orgánica del aire vuelve hidrófobo un óxido en pocas horas. Visto fuera de plantilla en 1 medida v2. | R1, R2 |
| **Número de gotas y de posiciones medidas**<br/>`replicates` |  | adquisición | La superficie rara vez es homogénea: el protocolo de referencia prevé varias gotas en varios puntos y una desviación estándar. Visto fuera de plantilla en las 3 medidas v2, es un ajuste que los autores suelen dar y que la plantilla debe pedir. | R1 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Instante de lectura tras el depósito y duración del seguimiento**<br/>`measurement_time` | s | adquisición | Sobre una superficie porosa o hidrófila, la gota se extiende o se absorbe en segundos; la evaporación reduce el ángulo en un minuto. El instante de lectura debe fijarse e indicarse. Visto fuera de plantilla (cadencia de registro) en 1 medida v2. | R1 |
| **Cadencia y duración del registro de imágenes**<br/>`recording_rate` | imágenes/s | instrumento | En medidas dinámicas o sobre superficies absorbentes, la cadencia limita la resolución temporal de la extensión; condiciona el ángulo «inicial» publicado. | R1 |
| **Método de ajuste del perfil (Young-Laplace, polinomio, tangente, elipse) y software**<br/>`fitting` |  | tratamiento de datos | Cerca de 0° y por encima de 150°, los métodos de ajuste divergen y la posición de la línea base se vuelve crítica; el protocolo de referencia insiste en la línea base y el ajuste para reducir el error sistemático. | R1 |
| **Temperatura y humedad del recinto**<br/>`measurement_temperature` | °C | adquisición | La tensión superficial del agua disminuye con la temperatura y la evaporación depende de la humedad; un recinto saturado de vapor limita la evaporación durante las medidas dinámicas. Vista fuera de plantilla en 2 medidas v2. | R1 |
| **Atmósfera de medida (aire, gas, líquido circundante en la burbuja cautiva)**<br/>`atmosphere` |  | adquisición | En burbuja cautiva o en medio oleoso, el ángulo medido es el de un sistema trifásico distinto; la atmósfera condiciona además la adsorción de contaminantes. Vista fuera de plantilla en 2 medidas v2. | R1 |
| **Modelo de cálculo de la energía superficial (Owens-Wendt, Wu, van Oss-Chaudhury-Good) y líquidos utilizados**<br/>`surface_energy_model` |  | tratamiento de datos | Los modelos dividen la energía superficial en componentes de formas distintas y dan valores diferentes para los mismos ángulos; la elección de los líquidos y de sus componentes de referencia debe acompañar al resultado. | R1 |

<details>
<summary>Qué aporta cada fuente (2)</summary>

- **R1**: Protocolo de referencia de la gota sésil: medir los ángulos de avance y de retroceso (gota que crece y luego se retrae) en lugar de un ángulo estático, minimizar los errores aleatorios y sistemáticos, repetir en varias zonas.
- **R2**: Propone definir la hidrofilia y la hidrofobia por el ángulo de retroceso (≈ 90°) en lugar del ángulo estático, y recuerda el papel de la tensión superficial del agua.

</details>
