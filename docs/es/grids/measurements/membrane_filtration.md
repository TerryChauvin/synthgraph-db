<!-- langues --><p align="center"><a href="../../../en/grids/measurements/membrane_filtration.md">English</a> · <a href="../../../../grilles/mesures/membrane_filtration.md">Français</a> · <b>Español</b></p>

# Ensayo de filtración o de permeación de una membrana (flujo, permeanza, rechazo, ensuciamiento)

`membrane_filtration` · [Volver a las plantillas de medida](README.md)

> Mide el caudal y el rechazo de una membrana.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 9 esenciales, 3 recomendados |
| **Fuentes** | 2, de las cuales 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Koros W. J., Ma Y. H., Shimidzu T., Terminology for membranes and membrane processes (IUPAC Recommendations 1996), Pure and Applied Chemistry 68 (1996) 1479–1489. | recomendación | [DOI](https://doi.org/10.1351/pac199668071479) | todavía no |
| R2 | Tiraferri A., Malaguti M., Mohamed M., Giagnorio M., Aschmoneit F., Standardizing practices and flux predictions in membrane science via simplified equations and membrane characterization, npj Clean Water 6 (2023) 58. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/s41545-023-00270-w) | todavía no |

## Explicación

Una membrana de área conocida se coloca en una celda (frontal agitada o tangencial) y se alimenta con agua pura o una disolución a una presión transmembrana dada; se miden el caudal de permeado (flujo, y luego permeanza referida a la presión) y la concentración del soluto en la alimentación y en el permeado (rechazo). Las prestaciones dependen de la compactación previa, de la polarización por concentración en la superficie (agitación o velocidad tangencial), de la composición de la alimentación y de la temperatura.

**Qué cubre la plantilla.** Incluye: ultrafiltración, nanofiltración, ósmosis inversa y directa, microfiltración, separación aceite-agua, permeación de gases a través de membranas densas si el corpus las contiene (mismas nociones de permeanza y selectividad), ensayos de ensuciamiento y de limpieza. Excluye: la adsorción en una membrana sin flujo (adsorption_test); la caracterización estructural de la membrana (SEM, contact_angle, BET).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Flujo y permeanza con agua pura o con la disolución** `water_flux` | L/(m²·h) ; L/(m²·h·bar) | J = V/(A·Δt); permeanza = J/ΔP (o J/(ΔP − Δπ)) tras la compactación, a la temperatura declarada. | R1, R2 |
| **Rechazo o porcentaje de eliminación de un soluto** `removal_rate` | % | R = 100·(1 − Cp/Cf) (rechazo observado); precisar la definición de Cf y la hidrodinámica. | R1 |
| **Porcentaje de recuperación de flujo y estabilidad del flujo en el tiempo** `retention_stability` | % | Flujo de agua pura tras ensuciamiento y limpieza referido al flujo inicial; o flujo en t referido al flujo inicial. | R2 |

## Ajustes

### Esenciales (9)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Celda y modo de filtración (frontal agitada, tangencial; fabricante, volumen)**<br/>`device_architecture` |  | instrumento | En modo frontal, la polarización por concentración y el ensuciamiento se acumulan y el flujo decrece con el tiempo; en tangencial, la velocidad de flujo los limita. El volumen muerto de la celda y la adsorción del soluto falsean el rechazo en modo frontal (Tiraferri et al.). Citada en las 2 medidas v2. | R2, R1 |
| **Área activa de membrana**<br/>`active_area` | cm² | muestra | El flujo es el caudal referido al área; el área realmente expuesta (junta incluida) puede diferir de la del cupón. Citada en las 2 medidas v2. | R1 |
| **Acondicionamiento y compactación (mojado, presión y duración de la precompactación hasta flujo estable)**<br/>`pretreatment` |  | adquisición | Una membrana polimérica se comprime bajo presión durante las primeras horas y su flujo disminuye; una medida sin precompactación sobrestima la permeanza. El mojado previo (etanol, agua) abre los poros de las membranas hidrófobas. Citado en las 2 medidas v2. | R2 |
| **Presión transmembrana**<br/>`operating_pressure` | bar | adquisición | El flujo de agua es proporcional a la presión efectiva (menos la presión osmótica en una disolución salina); Tiraferri et al. recomiendan publicar la permeanza (flujo/presión) en lugar del flujo bruto. Ausente en las 2 medidas v2, pese a que un flujo sin presión no es comparable. | R2, R1 |
| **Composición de la alimentación (soluto, concentración, pH, sales de fondo, agua real o sintética)**<br/>`feed_solution` |  | adquisición | El rechazo de una sal depende de su valencia y de la concentración (exclusión de Donnan), el de una molécula orgánica de su tamaño y su carga; un rechazo medido con una sola sal no se traslada a una mezcla. Citada en las 2 medidas v2. | R2 |
| **Hidrodinámica del lado de la alimentación: velocidad de agitación (frontal) o velocidad tangencial y caudal de recirculación**<br/>`agitation` | rpm ; m/s | adquisición | La polarización por concentración aumenta la concentración en la superficie y reduce el rechazo observado, así como el flujo; se controla mediante la agitación o la velocidad tangencial, que por tanto hay que declarar. | R2, R1 |
| **Temperatura de la alimentación**<br/>`temperature` | °C | adquisición | La viscosidad del agua varía ≈ 2 % por grado en torno a 25 °C, y el flujo con ella; las permeanzas se normalizan a menudo a 25 °C. | R2 |
| **Cuantificación en la alimentación y el permeado (conductimetría, UV-visible, COT, HPLC)**<br/>`concentration_assay` |  | tratamiento de datos | El rechazo se calcula a partir de dos concentraciones; el método de cuantificación y su límite de cuantificación acotan el rechazo medible (un rechazo del 99,9 % exige una cuantificación precisa a bajas concentraciones). Citado en las 2 medidas v2. | R1 |
| **Definición de las magnitudes: flujo, permeanza, rechazo observado o real, concentración de alimentación de referencia (inicial, media)**<br/>`rejection_definition` |  | tratamiento de datos | El rechazo observado 1 − Cp/Cf difiere del rechazo real corregido por la polarización; en modo frontal, Cf cambia durante el ensayo. Koros et al. dan la terminología IUPAC; la definición debe acompañar a cada valor. | R1, R2 |

### Recomendados (3)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Recogida del permeado: duración o volumen, porcentaje de recuperación, instante tras la estabilización**<br/>`permeate_sampling` |  | adquisición | Al comienzo de la filtración, la adsorción del soluto en la membrana da rechazos transitoriamente altos; una recuperación elevada en modo frontal concentra la alimentación y reduce el rechazo. | R2 |
| **Ensayo de ensuciamiento: agente ensuciante y concentración, duración, limpieza, ciclos, cálculo del porcentaje de recuperación de flujo**<br/>`fouling_protocol` |  | adquisición | El porcentaje de recuperación de flujo depende del agente ensuciante (BSA, ácido húmico, aceite), de la duración y de la limpieza; sin protocolo, dos valores «antiensuciamiento» no pueden compararse. | R2 |
| **Número de cupones de membrana ensayados**<br/>`replicates` |  | adquisición | Las membranas de laboratorio varían de un cupón a otro (defectos, espesor); un promedio de varios cupones da la incertidumbre real. | R2 |

<details>
<summary>Qué aporta cada fuente (2)</summary>

- **R1**: Terminología IUPAC de membranas: flujo, permeanza, permeabilidad, rechazo, factor de separación, polarización por concentración; base de las definiciones de la plantilla.
- **R2**: Aboga por comunicar la permeanza en lugar del flujo bruto y el rechazo observado, propone ecuaciones simplificadas de flujo y de permeabilidad a la sal y remite a la base abierta Open Membrane Database para obtener datos comparables.

</details>
