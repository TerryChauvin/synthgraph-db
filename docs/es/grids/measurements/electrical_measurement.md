<!-- langues --><p align="center"><a href="../../../en/grids/measurements/electrical_measurement.md">English</a> · <a href="../../../../grilles/mesures/electrical_measurement.md">Français</a> · <b>Español</b></p>

# Medidas eléctricas en corriente continua: resistencia de hoja, resistividad, conductividad, efecto Hall

`electrical_measurement` · [Volver a las plantillas de medida](README.md)

> Mide la resistividad, la conductividad y el efecto Hall en corriente continua.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 5 recomendados |
| **Fuentes** | 3, de las cuales 0 verificadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Smits F. M., Measurement of sheet resistivities with the four-point probe, Bell System Technical Journal 37 (1958) 711–718. | artículo fundacional | [DOI](https://doi.org/10.1002/j.1538-7305.1958.tb03883.x) | todavía no |
| R2 | van der Pauw L. J., A method of measuring specific resistivity and Hall effect of discs of arbitrary shape, Philips Research Reports 13 (1958) 1–9. | artículo fundacional | sin enlace | todavía no |
| R3 | Naftaly M. et al., Sheet resistance measurements of conductive thin films: a comparison of techniques, Electronics 10 (2021) 960. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3390/electronics10080960) | todavía no |

## Explicación

Se hace pasar una corriente conocida por una película, una pastilla o una muestra masiva y se mide una tensión entre contactos. El método de cuatro puntas alineadas y el método de van der Pauw eliminan las resistencias de contacto y dan la resistencia de hoja, convertida en resistividad mediante el espesor; unos factores de corrección tienen en cuenta el tamaño finito de la muestra. Con un campo magnético, la tensión Hall da el tipo, la concentración y la movilidad de los portadores. Los resultados dependen de la geometría, de la calidad de los contactos, del espesor utilizado, de la temperatura y de la atmósfera.

**Qué cubre la plantilla.** Incluye: medidas de dos o cuatro puntas, van der Pauw, efecto Hall, conductividad en función de la temperatura, medidas sobre pastillas prensadas y películas; medidas I-V de una muestra sin dispositivo. Excluye: la impedancia alterna (impedance_spectroscopy), las medidas en celda electroquímica (electrochemistry), las características de un dispositivo terminado (transistor, fotodetector, célula: device_test), la resistencia de hoja por un método sin contacto (microondas, terahercios), señalada como alternativa por Naftaly et al.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Resistencia de hoja o resistividad** `resistivity` | Ω/□ ; Ω·cm | Cuatro puntas: Rs = (π/ln 2)·(V/I)·F con el factor de corrección F; van der Pauw: exp(−πRA/Rs) + exp(−πRB/Rs) = 1; ρ = Rs·t. | R1, R2 |
| **Conductividad eléctrica** `conductivity` | S/cm | σ = 1/ρ; en una pastilla porosa, conductividad aparente no corregida por la porosidad salvo indicación. | R2 |
| **Tipo, concentración y movilidad de los portadores (efecto Hall)** `carrier_transport` | cm⁻³ ; cm²/(V·s) | Coeficiente Hall RH = VH·t/(I·B), n = 1/(e·RH) (un solo tipo de portador), movilidad µ = σ·\|RH\|; el signo de RH da el tipo. | R2 |
| **Energía de activación de la conducción** `activation_energy` | eV | Pendiente de ln σ en función de 1/T en un intervalo sin transición. | R2 |

## Ajustes

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Método (dos puntas, cuatro puntas alineadas, van der Pauw, barra Hall, medida sin contacto)**<br/>`probe_configuration` |  | adquisición | La medida de dos puntas incluye las resistencias de contacto y de los cables, que pueden dominar en una muestra conductora; los métodos de cuatro contactos las eliminan. El método fija además los factores de corrección aplicables. Citada en la medida v2. | R1, R2, R3 |
| **Geometría de la muestra (forma, dimensiones laterales) y posición de los contactos**<br/>`specimen_geometry` | mm | muestra | La resistencia de hoja de una muestra finita se calcula con un factor de corrección que depende de la relación entre la separación de las puntas y las dimensiones de la muestra (Smits); el método de van der Pauw exige contactos pequeños, en la periferia, sobre una muestra sin agujeros. | R1, R2 |
| **Espesor utilizado para pasar de la resistencia de hoja a la resistividad, y su método de medida (perfilómetro, corte MEB, micrómetro)**<br/>`thickness_used` | nm | tratamiento de datos | ρ = Rs·t: un espesor mal medido (rugosidad, porosidad de la película) se traslada íntegramente a la conductividad; en una pastilla prensada, la porosidad reduce la conductividad aparente. Citada en la medida v2. | R2, R3 |
| **Contactos: naturaleza (Au, Ag, In, pasta de plata), depósito, carácter óhmico verificado (I-V lineal)**<br/>`electrode_contacts` |  | muestra | Un contacto rectificador (barrera de Schottky) hace que la tensión no sea proporcional a la corriente y falsea la resistividad, sobre todo en semiconductores poco dopados; antes de medir se comprueba la linealidad I-V en ambos sentidos de corriente. | R2 |
| **Temperatura de medida (y programa si σ(T))**<br/>`measurement_temperature` | K | adquisición | La conductividad de un semiconductor o de un conductor iónico depende exponencialmente de la temperatura; la de un metal varía linealmente. Un valor sin temperatura no es comparable. Citada en la medida v2. | R2 |
| **Efecto Hall: campo magnético aplicado e inversión del campo**<br/>`magnetic_field`<br/>*solo si: medida de efecto Hall* | T | adquisición | La tensión Hall es proporcional al campo; la inversión del campo y de la corriente elimina la tensión de desalineación de los contactos. Sin el campo, no pueden calcularse la concentración ni la movilidad. | R2 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Separación de las puntas y radio de sus extremos**<br/>`probe_spacing` | mm | instrumento | La relación ρs = (π/ln 2)·V/I solo vale para una película delgada infinita; en cuanto el espesor o el tamaño de la muestra no son grandes frente a la separación, se necesita un factor de corrección basado en esa separación. | R1 |
| **Corriente inyectada (o tensión aplicada) e inversión de polaridad**<br/>`source_current` | A | adquisición | Una corriente demasiado alta calienta la muestra y cambia su resistencia; la inversión de polaridad elimina las tensiones termoeléctricas. La corriente condiciona además la relación señal/ruido en muestras muy resistivas. | R1 |
| **Factores de corrección aplicados (tamaño finito, espesor, posición) y su fuente**<br/>`geometric_correction_factor` |  | tratamiento de datos | Smits tabuló los factores para muestras rectangulares y circulares; omitirlos puede sobrestimar la resistencia de hoja en varias decenas por ciento en una muestra pequeña. Hay que decir cuál se aplica. | R1 |
| **Atmósfera y humedad de medida (aire, vacío, gas inerte)**<br/>`atmosphere` |  | adquisición | Los óxidos semiconductores, los polímeros conductores y los materiales carbonosos intercambian oxígeno o agua con el aire, lo que cambia su conductividad superficial; es el principio mismo de los sensores de gas. | R3 |
| **Preparación: prensado de una pastilla (presión, densidad relativa), película (sustrato, recocido), limpieza**<br/>`sample_preparation` |  | muestra | La conductividad de una pastilla de polvo prensado está dominada por los contactos entre granos y aumenta con la presión de prensado; la de una película depende del sustrato y del recocido. Esta información es necesaria para comparar valores. | R3 |

<details>
<summary>Lo que aporta cada fuente (3)</summary>

- **R1**: Factores de corrección geométrica de la sonda de cuatro puntas para muestras rectangulares y circulares de tamaño finito.
- **R2**: Método de van der Pauw: resistividad y efecto Hall de una muestra plana de forma cualquiera a partir de dos resistencias, siempre que el espesor sea uniforme y pequeño frente a las dimensiones laterales y los contactos sean pequeños y estén en la periferia.
- **R3**: Compara la sonda de cuatro puntas, el resonador de microondas y la espectroscopia de terahercios en las mismas películas delgadas: las resistencias de hoja concuerdan cuando cada método se aplica correctamente.

</details>
