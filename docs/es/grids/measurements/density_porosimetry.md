<!-- langues --><p align="center"><a href="../../../en/grids/measurements/density_porosimetry.md">English</a> · <a href="../../../../grilles/mesures/density_porosimetry.md">Français</a> · <b>Español</b></p>

# Densidad y porosidad: picnometría de gas, empuje de Arquímedes, porosimetría de mercurio, densidad geométrica

`density_porosimetry` · [Volver a las plantillas de medida](README.md)

> Mide la densidad y los poros grandes (helio, Arquímedes, mercurio).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 7 recomendados |
| **Fuentes** | 3, de las cuales 0 verificadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | ISO 15901-1:2016, Evaluation of pore size distribution and porosity of solid materials by mercury porosimetry and gas adsorption — Part 1: Mercury porosimetry, 2.ª edición, 2016. | norma | [enlace](https://www.iso.org/standard/56005.html) | todavía no |
| R2 | ISO 12154:2014, Determination of density by volumetric displacement — Skeleton density by gas pycnometry, 1re édition, 2014. | norma | [enlace](https://www.iso.org/standard/54731.html) | todavía no |
| R3 | ASTM B962-23, Standard Test Methods for Density of Compacted or Sintered Powder Metallurgy (PM) Products Using Archimedes' Principle, ASTM International, 2023. | norma | [enlace](https://store.astm.org/b0962-23.html) | todavía no |

## Explicación

Varias medidas complementarias dan las densidades de un sólido según el volumen considerado: la picnometría de helio mide el volumen del esqueleto (poros cerrados incluidos); el empuje de Arquímedes en un líquido da la densidad aparente de una pieza y su porosidad abierta; la porosimetría de mercurio hace penetrar el mercurio, que no moja, en los poros bajo una presión creciente y da la distribución de tamaños de entrada de poro (≈ 4 nm a varios cientos de µm) mediante la ecuación de Washburn, así como la densidad aparente. La relación entre estas densidades y la densidad teórica da la densidad relativa y la porosidad.

**Qué cubre la plantilla.** Incluye: picnometría de gas (He, N2), método de Arquímedes (agua, etanol, xileno, con o sin impregnación), densidad geométrica (masa/volumen medido), densidad apisonada o a granel de un polvo, porosimetría de mercurio (intrusión-extrusión). Excluye: la fisisorción de gases (BET), que cubre micro y mesoporos; la obtención de imágenes de la porosidad (SEM, tomografía). La densidad relativa de una cerámica sinterizada corresponde aquí; la densidad teórica cristalográfica es un dato de cálculo (theoretical_density).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Densidad (de esqueleto, aparente, a granel, apisonada) o densidad relativa** `density` | g/cm³ | Masa dividida por el volumen medido: volumen de esqueleto (picnometría de He), volumen aparente (Arquímedes: ρ = m_sec·ρ_liq/(m_sat − m_imm)), volumen de envoltura (geométrico o mercurio a baja presión). Densidad relativa = ρ/ρ_théorique; precisar cuál. | R2, R3, R1 |
| **Porosidad total, abierta o cerrada** `porosity` | % | Total: 1 − ρ_apparente/ρ_théorique; abierta (Arquímedes): (m_sat − m_sec)/(m_sat − m_imm); o volumen de mercurio introducido referido al volumen aparente. La porosidad cerrada es la diferencia entre la total y la abierta. | R3, R1 |
| **Volumen de poro introducido (porosimetría de Hg)** `pore_volume_total` | cm³/g | Volumen de mercurio introducido entre la presión de llenado y la presión máxima, por gramo; excluye los poros menores que el diámetro accesible y puede incluir los huecos entre partículas de un polvo. | R1 |
| **Diámetro de entrada de poro (moda o mediana de la distribución de Hg)** `pore_diameter` | µm | Ecuación de Washburn d = −4γ cos θ / p aplicada a la curva de intrusión; diámetro de entrada (cuello) y no de cavidad, de ahí la histéresis intrusión-extrusión. | R1 |

## Ajustes

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Método de medida (picnometría de He, Arquímedes, geométrico, porosimetría de Hg, densidad apisonada)**<br/>`density_principle` |  | adquisición | Cada método mide un volumen distinto: esqueleto (picnometría), aparente con poros cerrados y abiertos según la impregnación (Arquímedes), envoltura (geométrico, mercurio a baja presión). Una «densidad» sin método no puede convertirse en porosidad. La única medida v2 de esta técnica sí cita el método. | R1, R2, R3 |
| **Fluido de medida (helio, nitrógeno, agua, etanol, mercurio) y su pureza**<br/>`probe_fluid` |  | instrumento | El helio penetra en los poros más finos y da el volumen de esqueleto; el nitrógeno o un líquido no penetran en los ultramicroporos y dan una densidad más baja. En el método de Arquímedes, un líquido que moja y de baja tensión superficial (etanol, xileno) rellena la porosidad abierta mejor que el agua; su densidad debe conocerse a la temperatura de medida. | R2, R3 |
| **Preparación: secado o desgasificación, forma (polvo, pastilla, pieza sinterizada), estado de la superficie**<br/>`sample_preparation` |  | muestra | El agua adsorbida o un disolvente residual falsean la masa y, en picnometría, se desgasifican durante la medida haciendo derivar el volumen. Para Arquímedes, la pieza debe estar seca, pesarse, y luego saturarse y pesarse sumergida; para el mercurio, la muestra se desgasifica a vacío antes del llenado. La norma ISO 12154 dedica una sección al pretratamiento. | R2, R1 |
| **Porosimetría de Hg: intervalo de presión (baja presión de llenado, presión máxima) y número de puntos**<br/>`pressure_range`<br/>*solo si: porosimetría de mercurio* | MPa | adquisición | La presión máxima fija el menor diámetro accesible (≈ 4 nm a 400 MPa); la presión de llenado inicial fija el poro más grande medido y la densidad aparente. A alta presión, algunos materiales se comprimen, se fisuran o se hunden, abriendo poros cerrados: por esta razón la norma ISO 15901-1 califica el método de comparativo. | R1 |
| **Porosimetría de Hg: ángulo de contacto y tensión superficial del mercurio usados en la ecuación de Washburn**<br/>`mercury_contact_angle_surface_tension`<br/>*solo si: porosimetría de mercurio* | ° | tratamiento de datos | El diámetro de entrada de los poros se calcula con d = −4γ cos θ / p; los valores habituales (γ = 0,480–0,485 N/m, θ = 130–141°) cambian el diámetro calculado en más de un 10 % de un juego a otro. Sin ellos, una distribución de mercurio no es comparable con otra. | R1 |
| **Densidad teórica tomada como referencia (y su fuente: celda unidad, mezcla, ficha)**<br/>`theoretical_density` | g/cm³ | tratamiento de datos | La densidad relativa y la porosidad total se calculan respecto a la densidad teórica; en una disolución sólida, un composite o un material dopado, el valor elegido (calculado sobre la celda refinada, regla de las mezclas, ficha) cambia el resultado en varios puntos porcentuales. Vista fuera de plantilla en la medida v2. | R1 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Impregnación o sellado de los poros abiertos antes de la inmersión (Arquímedes)**<br/>`pore_sealing` |  | muestra | En una pieza con porosidad abierta, el agua entra en los poros superficiales y la masa sumergida sobrestima el volumen de sólido; la norma ASTM B962 prescribe impregnar con aceite o sellar los poros, o pesar la pieza saturada y secada superficialmente, para separar la porosidad abierta y la cerrada. | R3 |
| **Temperatura de medida**<br/>`measurement_temperature` | °C | adquisición | La densidad del líquido de inmersión (agua: 0,9982 g/cm³ a 20 °C, 0,9970 a 25 °C) y el volumen del gas en picnometría dependen de la temperatura; un error de unos grados cambia el tercer decimal de la densidad, lo que importa para una densidad relativa de 98 frente a 99 %. Vista fuera de plantilla en la medida v2. | R2, R3 |
| **Picnometría: número de purgas y de ciclos, presión de llenado, criterio de equilibrio**<br/>`pycnometer_cycles` |  | adquisición | La medida repite ciclos de expansión hasta que el volumen se estabiliza; un polvo fino o microporoso que retiene humedad da un volumen que deriva a lo largo de los ciclos. El número de ciclos y el criterio de parada indican si el valor se ha estabilizado. | R2 |
| **Calibración del volumen de la celda (esferas patrón) y de la balanza**<br/>`calibration` |  | calibración | La picnometría mide una diferencia de volúmenes: la calibración del volumen de la celda y del volumen de referencia con una esfera de volumen certificado condiciona la exactitud. La norma ISO 12154 prevé un procedimiento de calibración. | R2 |
| **Porosimetría de Hg: tiempo de equilibrio por escalón de presión**<br/>`equilibration_interval` | s | adquisición | La intrusión en poros en cuello de botella o en una red estrecha es lenta; un escalón demasiado corto desplaza la intrusión hacia las altas presiones y, por tanto, hacia los diámetros pequeños. | R1 |
| **Porosimetría de Hg: corrección de la compresibilidad de la muestra y del blanco de celda**<br/>`compressibility_correction` |  | tratamiento de datos | A alta presión, la compresión del mercurio, de la celda y de la propia muestra aparece como una falsa intrusión en poros pequeños; son necesarios el blanco de celda y, si es posible, una corrección de compresibilidad (ISO 15901-1). | R1 |
| **Número de medidas o de piezas medidas**<br/>`replicates` |  | adquisición | La densidad de una cerámica sinterizada varía de una pieza a otra; para comparar dos condiciones de sinterización se necesita un promedio de varias piezas con su desviación estándar. | R3 |

<details>
<summary>Lo que aporta cada fuente (3)</summary>

- **R1**: Norma de la porosimetría de mercurio (método de Ritter y Drake): presión máxima ≈ 400 MPa, es decir ≈ 4 nm, carácter comparativo de la medida (compresión, rotura o amalgamación de la muestra), definiciones de las densidades aparente y de esqueleto y de la porosidad. Las partes 2 y 3 tratan los meso y microporos por adsorción de gases.
- **R2**: Norma de la picnometría de gas: pretratamiento y pesada de la muestra, medida del volumen de esqueleto, calibración, interferencias (anexo).
- **R3**: Método de Arquímedes para piezas con porosidad abierta: impregnación o sellado de los poros superficiales antes de la inmersión, sin lo cual el agua penetra y falsea el volumen.

</details>
