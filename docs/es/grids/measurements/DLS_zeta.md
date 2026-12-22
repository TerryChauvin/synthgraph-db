<!-- langues --><p align="center"><a href="../../../en/grids/measurements/DLS_zeta.md">English</a> · <a href="../../../../grilles/mesures/DLS_zeta.md">Français</a> · <b>Español</b></p>

# Dispersión dinámica de la luz (tamaño hidrodinámico) y potencial zeta (electroforesis)

`DLS_zeta` · [Volver a las plantillas de medida](README.md)

> Mide el tamaño de las partículas en suspensión y su carga superficial.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 8 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | ISO 22412:2017, Particle size analysis — Dynamic light scattering (DLS) (sustituida por ISO 22412:2025). | norma | [enlace](https://statnano.com/standard/iso/1532/ISO-22412-2017) | todavía no |
| R2 | Delgado A. V., González-Caballero F., Hunter R. J., Koopal L. K., Lyklema J., Measurement and interpretation of electrokinetic phenomena (IUPAC Technical Report), Pure and Applied Chemistry 77 (2005) 1753–1805. | recomendación | [DOI](https://doi.org/10.1351/pac200577101753) | todavía no |
| R3 | Bhattacharjee S., DLS and zeta potential – What they are and what they are not?, Journal of Controlled Release 235 (2016) 337–351. | revisión | [DOI](https://doi.org/10.1016/j.jconrel.2016.06.017) | todavía no |
| R4 | ISO 13099-2:2025, Colloidal systems — Methods for zeta-potential determination — Part 2: Optical methods, 2.ª edición, 2025. | norma | [enlace](https://www.iso.org/standard/86762.html) | todavía no |

## Explicación

La DLS mide las fluctuaciones de la intensidad dispersada por partículas en movimiento browniano; la función de autocorrelación proporciona un coeficiente de difusión, que se convierte en diámetro hidrodinámico mediante la relación de Stokes-Einstein (viscosidad y temperatura del medio). El potencial zeta se calcula a partir de la movilidad electroforética medida por dispersión electroforética de la luz bajo campo eléctrico, mediante la ecuación de Henry (aproximaciones de Smoluchowski o de Hückel). Ambas magnitudes dependen mucho del medio (fuerza iónica, pH, dispersante) y de la preparación.

**Qué abarca la plantilla.** Incluye: DLS (PCS, QELS), análisis de cumulantes (promedio Z, índice de polidispersidad) y distribuciones, potencial zeta por ELS o PALS, valoraciones de zeta en función del pH (punto isoeléctrico). Excluye: la dispersión estática o a ángulos pequeños (SAXS); los tamaños medidos en imágenes (TEM, SEM); el pH del punto de carga cero medido por deriva de pH en adsorción (adsorption_test).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Diámetro hidrodinámico (promedio Z o pico de una distribución)** `hydrodynamic_size` | nm | Coeficiente de difusión D obtenido de la autocorrelación, convertido mediante d_H = kT/(3πηD); el promedio Z es la media armónica ponderada en intensidad; incluye la capa de solvatación y los ligandos. | R1, R3 |
| **Índice de polidispersidad (PDI)** `size_dispersity` |  | Segundo cumulante normalizado del análisis de cumulantes (PDI = µ2/Γ²); por encima de ≈ 0,7, la distribución es demasiado ancha para la DLS. | R1, R3 |
| **Potencial zeta** `zeta_potential` | mV | Movilidad electroforética µ convertida mediante la ecuación de Henry ζ = 3ηµ/(2ε f(κa)) con la aproximación declarada; depende del pH y de la fuerza iónica. | R2, R4 |
| **Movilidad electroforética** `electrophoretic_mobility` | µm·cm/(V·s) | Magnitud medida directamente (velocidad de las partículas por unidad de campo); debe indicarse cuando el modelo de conversión es incierto. | R4, R2 |
| **Punto isoeléctrico (pH en el que ζ = 0)** `point_of_zero_charge` |  | Interpolación de la valoración ζ(pH) a fuerza iónica constante; distinto del punto de carga cero (valoración ácido-base) cuando hay adsorción específica. | R2 |

## Ajustes

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Medio de dispersión: naturaleza, viscosidad, índice de refracción, fuerza iónica (sal de fondo)**<br/>`dispersant` |  | muestra | El tamaño hidrodinámico depende de la viscosidad del medio según Stokes-Einstein; el potencial zeta depende de la fuerza iónica (compresión de la doble capa) y de los iones adsorbidos específicamente. La IUPAC pide indicar siempre el electrolito de fondo. Falta en 9 medidas v2 de 12, lo que hace que la mayoría de los potenciales zeta no sean comparables. | R2, R3 |
| **pH de la suspensión en el momento de la medida**<br/>`solution_ph` |  | muestra | En un óxido, el potencial zeta cambia de signo en el punto isoeléctrico (a menudo entre pH 2 y 10): un valor sin pH no tiene sentido. La agregación, y por tanto el tamaño DLS, también sigue al pH. Visto fuera de plantilla en 2 medidas v2. | R2 |
| **Concentración de partículas en la cubeta**<br/>`mass_concentration` | mg/mL | muestra | Si está demasiado concentrada, la suspensión dispersa la luz varias veces y las interacciones entre partículas falsean el tamaño aparente (la ISO 22412 lo trata como un caso particular); si está demasiado diluida, la señal es ruidosa. Falta en 11 medidas v2 de 12. | R1, R3 |
| **Magnitud indicada: promedio Z (cumulantes), distribución en intensidad, en volumen o en número**<br/>`size_distribution_weighting`<br/>*solo si: se mide el tamaño hidrodinámico* |  | tratamiento de datos | El promedio Z y el índice de polidispersidad proceden del análisis de cumulantes y están ponderados en intensidad; la conversión a volumen o a número supone esferas homogéneas y un índice de refracción, y puede desplazar el pico principal en un factor importante. Muchos artículos comparan un «tamaño DLS» en número con un tamaño TEM sin decirlo. | R3, R1 |
| **Modelo de conversión movilidad → potencial zeta (Smoluchowski, Hückel, Henry con f(κa))**<br/>`zeta_model`<br/>*solo si: se mide el potencial zeta* |  | tratamiento de datos | El potencial zeta se calcula, no se mide: Smoluchowski (f(κa) = 1,5) vale para partículas grandes frente a la longitud de Debye en medio acuoso, Hückel (1,0) para partículas pequeñas en un medio poco conductor. El informe de la IUPAC detalla también las correcciones de conductividad superficial. Una mala elección cambia el valor en un factor de 1,5. | R2, R4 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Preparación: dispersión (ultrasonidos: duración, potencia), filtración, tiempo de espera antes de la medida**<br/>`sample_preparation` |  | muestra | Los ultrasonidos rompen aglomerados y cambian el tamaño medido; una filtración retira los agregados grandes y el polvo que dominan la intensidad dispersada (proporcional a d⁶ en el régimen de Rayleigh). Estas etapas definen el estado de dispersión que realmente se mide. | R3, R1 |
| **Temperatura de medida y tiempo de equilibrado**<br/>`measurement_temperature` | °C | adquisición | La temperatura interviene en Stokes-Einstein directamente y a través de la viscosidad (la del agua disminuye alrededor de un 2 % por grado cerca de 25 °C); una muestra no equilibrada genera corrientes de convección que falsean la correlación. Falta en 10 medidas v2 de 12. | R1 |
| **Ángulo de detección (retrodispersión 173°, 90°) y longitud de onda del láser**<br/>`scattering_angle` | ° | instrumento | La retrodispersión permite medir suspensiones más concentradas y reduce el efecto del polvo, pero el ángulo cambia la sensibilidad a las partículas grandes; en partículas no esféricas, el tamaño aparente varía con el ángulo. Visto fuera de plantilla en 1 medida v2. | R1, R3 |
| **Índice de refracción y absorción del material utilizados en las conversiones**<br/>`refractive_index_material` |  | tratamiento de datos | La conversión intensidad → volumen → número (teoría de Mie) exige el índice complejo de las partículas; un valor erróneo deforma las distribuciones en volumen y en número, sin cambiar el promedio Z. | R1 |
| **Celda de medida (cubeta desechable, celda capilar plegada, electrodo de inmersión)**<br/>`cell_type` |  | instrumento | La electroósmosis en la celda y el desgaste de los electrodos falsean la movilidad; la norma ISO 13099-2 señala como fuentes de error la contaminación de las superficies ópticas y los campos demasiado altos. | R4 |
| **Número de medidas y de subadquisiciones**<br/>`replicates` |  | adquisición | La dispersión entre medidas sucesivas revela una sedimentación o una agregación en curso; un valor único sin desviación típica no permite juzgar una diferencia de unos pocos mV o nm. | R3 |
| **Control con un patrón (látex de tamaño certificado, patrón de potencial zeta)**<br/>`instrument_standard` |  | calibración | Los equipos se verifican con esferas de látex de tamaño certificado y patrones de movilidad; esto valida el alineamiento óptico y la temperatura, sobre todo para comparaciones entre laboratorios. | R1, R4 |
| **Técnica (DLS en lote, análisis de seguimiento de partículas, ELS, PALS)**<br/>`scattering_mode` |  | instrumento | El seguimiento de partículas individuales (NTA) pondera en número y ve las partículas una a una, la DLS pondera en intensidad; PALS mide movilidades bajas en medios concentrados en sal. Visto fuera de plantilla en 4 medidas v2. | R3, R4 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Norma de la DLS: tamaño hidrodinámico medio y distribución de partículas submicrométricas; exigencias propias de las suspensiones concentradas (dispersión múltiple, interacciones) que hacen que el tamaño aparente difiera.
- **R2**: Informe de la IUPAC sobre los fenómenos electrocinéticos: conversión movilidad → potencial zeta según κa, conductividad superficial, pruebas de coherencia; recomienda indicar siempre el electrolito de fondo y el pH.
- **R3**: Revisión muy citada: principios de la DLS y del potencial zeta, relaciones de Stokes-Einstein y de Henry (aproximaciones de Smoluchowski y Hückel), ponderaciones en intensidad, volumen y número, errores frecuentes.
- **R4**: Medida de la movilidad electroforética por videomicroscopía o dispersión electroforética de la luz; el paso al potencial zeta supone un modelo teórico (ISO 13099-1); puntos operativos: contaminación de las superficies, campo demasiado alto.

</details>
