<!-- langues --><p align="center"><a href="../../../en/grids/measurements/SBF_immersion.md">English</a> · <a href="../../../../grilles/mesures/SBF_immersion.md">Français</a> · <b>Español</b></p>

# Ensayo de bioactividad por inmersión en un fluido corporal simulado (SBF)

`SBF_immersion` · [Volver a las plantillas de medida](README.md)

> Comprueba si se forma una capa de apatita en un fluido parecido al plasma humano.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 6 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Kokubo T., Takadama H., How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27 (2006) 2907–2915. | artículo fundacional | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | todavía no |
| R2 | ISO 23317:2014, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials (3.ª edición; 4.ª edición 2025: Simulated body fluid (SBF) preparation procedure and test method to detect apatite formation in SBF for initial screening of bone-contacting implant materials). | norma | [enlace](https://www.iso.org/standard/54163.html) | todavía no |
| R3 | Bohner M., Lemaitre J., Can bioactivity be tested in vitro with SBF solution?, Biomaterials 30 (2009) 2175–2179. | revisión | [DOI](https://doi.org/10.1016/j.biomaterials.2009.01.008) | todavía no |
| R4 | Maçon A. L. B. et al., A unified in vitro evaluation for apatite-forming ability of bioactive glasses and their variants, Journal of Materials Science: Materials in Medicine 26 (2015) 115. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1007/s10856-015-5403-9) | todavía no |

## Explicación

El material (pieza masiva, pastilla o polvo) se sumerge a 36,5–37 °C en un fluido corporal simulado cuyas concentraciones iónicas se aproximan a las del plasma humano (SBF de Kokubo, tamponado con Tris a pH 7,40), durante periodos que van de unas horas a varias semanas. Se sigue la formación de una capa de apatita en su superficie (DRX, FTIR, SEM-EDS) y la evolución del pH y de las concentraciones de Ca, P, Si del fluido. El ensayo se basa en la sobresaturación del SBF respecto a la apatita: la preparación, la relación superficie o masa/volumen, la renovación y el recipiente cambian el resultado, y su valor predictivo de la unión al hueso es objeto de debate.

**Qué abarca la plantilla.** Incluye: inmersión en SBF (c-SBF, r-SBF, m-SBF) de cerámicas, vidrios bioactivos, cementos, recubrimientos, composites y polvos; inmersión en medios afines (tampón Tris, PBS, medio de cultivo) cuando el artículo sigue la misma lógica. Excluye: la disolución de un material para la liberación de un principio activo (release_test), los ensayos celulares (biological_test).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Formación de apatita (presencia, momento de aparición, espesor, morfología, Ca/P)** `apatite_formation` |  | Observación al SEM de esferulitas o de una capa continua, confirmada por DRX (líneas a ≈ 26 y 32° 2θ Cu Kα) o FTIR (doblete P–O); cualitativa salvo que se mida el espesor. | R1, R2 |
| **pH del fluido durante la inmersión** `medium_ph` |  | Medida con pH-metro a temperatura declarada, en cada punto de muestreo y antes de la renovación. | R1, R3 |
| **Concentraciones de Ca, P, Si y alcalinos en el fluido a lo largo del tiempo** `solution_concentration` | mg/L | Análisis por ICP-OES de las alícuotas; una disminución de Ca y P indica la precipitación de fosfato de calcio, un aumento refleja la disolución del material. | R4 |

## Ajustes

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Fluido de inmersión: receta (c-SBF de Kokubo, r-SBF, otra), concentraciones iónicas, orden de disolución de los reactivos, tampón**<br/>`test_medium` |  | adquisición | El SBF es metaestable: las variantes difieren en sus concentraciones de HCO3− y Cl−, y de ellas depende la sobresaturación y por tanto la velocidad de precipitación. El orden de disolución de las sales está prescrito para evitar una precipitación durante la preparación (Kokubo y Takadama, ISO 23317). Citado en las medidas v2. | R1, R2 |
| **pH inicial del fluido y temperatura a la que se ajusta**<br/>`solution_ph` |  | adquisición | El SBF se ajusta a pH 7,40 a 36,5 °C; el pH del tampón Tris varía con la temperatura, de modo que un ajuste a temperatura ambiente da otro pH a 37 °C. La sobresaturación en apatita crece mucho con el pH. | R1, R2 |
| **Temperatura de inmersión**<br/>`reaction_temperature` | °C | adquisición | La solubilidad de la apatita disminuye al aumentar la temperatura, de modo que la sobresaturación y la velocidad de nucleación dependen de la temperatura; la norma fija 36,5 °C. Falta en la medida v2. | R2, R1 |
| **Duraciones de inmersión y momentos de análisis**<br/>`reaction_time` | j | adquisición | La formación de apatita es un criterio cinético: aparece en unas horas sobre un vidrio 45S5, en varias semanas sobre otros materiales; hay que indicar los momentos de análisis para poder comparar. | R1 |
| **Volumen de fluido y relación con la superficie (Vs = Sa/10) o con la masa de polvo**<br/>`solution_volume` | mL | adquisición | La norma fija el volumen en relación con la superficie de la probeta (Vs en mL = Sa en mm²/10) para que el fluido no se empobrezca en iones; para los polvos, de gran superficie específica, Maçon et al. proponen una relación masa/volumen fija, porque la norma pensada para piezas masivas no es adecuada. Falta en la medida v2. | R2, R4, R1 |
| **Forma, dimensiones y superficie de la probeta (o masa y granulometría del polvo)**<br/>`specimen_geometry` | mm² | muestra | La superficie condiciona la relación superficie/volumen y la cantidad de iones intercambiados; a igual composición, polvos de granulometrías diferentes no nuclean la apatita al mismo ritmo (Maçon et al.). Además, la edición de 2025 de la ISO 23317 restringe el ensayo normalizado a los materiales masivos. | R4, R2 |
| **Renovación del fluido (frecuencia) o fluido estático**<br/>`medium_renewal` |  | adquisición | Sin renovación, la disolución del material (Ca, Si, alcalinos) eleva el pH y modifica la sobresaturación; una renovación demasiado frecuente también cambia las condiciones. Hay que indicar la frecuencia para interpretar las curvas de pH y de concentraciones. | R3, R1 |
| **Métodos de detección de la apatita y de seguimiento del fluido (DRX, FTIR, SEM-EDS, ICP-OES de Ca, P, Si, pH-metro)**<br/>`apatite_detection` |  | tratamiento de datos | La DRX en incidencia normal no ve una capa de apatita muy delgada; el FTIR (bandas P–O a ≈ 560 y 600 cm⁻¹) y el SEM la detectan antes. La relación Ca/P medida por EDS en una capa delgada está influida por el sustrato. Citado en la medida v2. | R1, R2 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Agitación (estática, orbital: velocidad)**<br/>`agitation` | rpm | adquisición | Un polvo en el fondo de un frasco estático no intercambia con todo el volumen; el ensayo entre laboratorios de Maçon et al. agita la disolución para que los resultados sean reproducibles. | R4 |
| **Recipiente (polietileno, poliestireno; nunca vidrio) y cierre**<br/>`sample_container` |  | instrumento | Una superficie de vidrio puede servir de sitio de nucleación de apatita y empobrecer el fluido; la norma exige recipientes de plástico cerrados. | R2, R1 |
| **Presión parcial de CO2 sobre el fluido (recipiente cerrado, atmósfera controlada)**<br/>`co2_partial_pressure` | atm | adquisición | El intercambio de CO2 con el aire desplaza el pH y el contenido de carbonato del fluido; Bohner y Lemaitre recomiendan imponer una presión parcial de CO2 de unas 0,05 atm, en equilibrio con el suero humano. | R3 |
| **Control del fluido (filtración, ausencia de precipitado, tiempo de almacenamiento, concentraciones verificadas por análisis)**<br/>`sbf_stability_check` |  | calibración | Un SBF que ha precipitado durante el almacenamiento ya no tiene la sobresaturación nominal; Bohner y Lemaitre señalan las disoluciones sin filtrar y la preparación delicada entre las debilidades del ensayo. Un control de las concentraciones antes de usarlo lo valida. | R3, R2 |
| **Tratamiento tras la inmersión (enjuague con agua, secado: temperatura, duración)**<br/>`post_immersion_rinse` |  | muestra | Un enjuague insuficiente deja precipitar sales del SBF al secar (NaCl, fosfatos) que pueden confundirse con una capa de apatita; un enjuague enérgico puede arrancarla. Visto fuera de plantilla en 1 medida v2. | R2 |
| **Número de probetas por punto de muestreo**<br/>`replicates` |  | adquisición | La nucleación es heterogénea y aleatoria; hacen falta varias probetas por punto de muestreo para afirmar la ausencia o la presencia de apatita. | R4 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Referencia del fluido corporal simulado (composición iónica próxima al plasma, pH 7,40 a 36,5 °C, tampón Tris) y del ensayo de formación de apatita como predictor de la bioactividad ósea.
- **R2**: Norma de preparación del SBF y del ensayo de inmersión; la edición de 2025 limita el ámbito a los materiales masivos, excluye porosos y partículas, y precisa que un resultado de SBF por sí solo no establece la unión al hueso.
- **R3**: Crítica del ensayo SBF: la formación de apatita y la unión al hueso son dos fenómenos distintos; preparación delicada, disoluciones sin filtrar, contenido de carbonato; recomienda imponer la presión parcial de CO2 y controlar mejor la sobresaturación.
- **R4**: Ensayo entre laboratorios para polvos de vidrio bioactivo: relación masa/volumen fija y disolución agitada, porque la superficie específica de los polvos hace que la norma (pensada para piezas masivas) sea inadecuada; resultados reproducibles entre laboratorios.

</details>
