<!-- langues --><p align="center"><a href="../../../en/grids/measurements/biological_test.md">English</a> · <a href="../../../../grilles/mesures/biological_test.md">Français</a> · <b>Español</b></p>

# Ensayos biológicos in vitro: actividad antibacteriana y antifúngica, citotoxicidad, hemólisis, actividad antioxidante

`biological_test` · [Volver a las plantillas de medida](README.md)

> Ensaya el efecto sobre bacterias, hongos o células in vitro.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 13 esenciales, 3 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | CLSI M07-Ed12, Methods for Dilution Antimicrobial Susceptibility Tests for Bacteria That Grow Aerobically, 12.ª edición, Clinical and Laboratory Standards Institute, 2024. | recomendación | [enlace](https://clsi.org/shop/standards/m07/) | todavía no |
| R2 | ISO 10993-5:2009, Biological evaluation of medical devices — Part 5: Tests for in vitro cytotoxicity (confirmada en 2022). | norma | [enlace](https://committee.iso.org/standard/36406.html) | todavía no |
| R3 | Balouiri M., Sadiki M., Ibnsouda S. K., Methods for in vitro evaluating antimicrobial activity: A review, Journal of Pharmaceutical Analysis 6 (2016) 71–79. | revisión | [DOI](https://doi.org/10.1016/j.jpha.2015.11.005) | todavía no |
| R4 | Wiegand I., Hilpert K., Hancock R. E. W., Agar and broth dilution methods to determine the minimal inhibitory concentration (MIC) of antimicrobial substances, Nature Protocols 3 (2008) 163–175. | revisión | [DOI](https://doi.org/10.1038/nprot.2007.521) | todavía no |
| R5 | ISO 22196:2011, Measurement of antibacterial activity on plastics and other non-porous surfaces, 2.ª edición, 2011. | norma | [enlace](https://webstore.ansi.org/standards/iso/iso221962011) | todavía no |
| R6 | Kroll A., Pillukat M. H., Hahn D., Schnekenburger J., Current in vitro methods in nanoparticle risk assessment: limitations and challenges, European Journal of Pharmaceutics and Biopharmaceutics 72 (2009) 370–377. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.ejpb.2008.08.009) | todavía no |

## Explicación

El material (polvo disperso, extracto, superficie o disco impregnado) se pone en contacto con microorganismos o células en condiciones de cultivo definidas, y después se mide una respuesta: crecimiento bacteriano (concentración mínima inhibitoria por dilución, diámetro del halo de inhibición por difusión, reducción logarítmica en superficie), viabilidad celular (MTT, XTT, resazurina, rojo neutro), hemólisis o captación de radicales (DPPH, ABTS). Los resultados dependen de la cepa o la línea celular, del inóculo, del medio, del modo de exposición, de los controles y de las interferencias entre nanomateriales y lectura colorimétrica.

**Qué abarca la plantilla.** Incluye: CMI, CMB, difusión en agar (disco, pocillo), ensayos de superficie (ISO 22196, JIS Z 2801), curvas de crecimiento, inhibición de biopelículas, citotoxicidad (ISO 10993-5), hemólisis, ensayos antioxidantes, ensayos antifúngicos. Excluye: los ensayos in vivo (fuera del corpus), la bioactividad por inmersión en SBF (SBF_immersion), la liberación de un principio activo (release_test), la imagen de bacterias por sí sola (SEM).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Actividad antibacteriana o antifúngica (CMI, CMB, halo de inhibición, reducción logarítmica)** `antibacterial` | µg/mL; mm; log | CMI: concentración más baja sin crecimiento visible; CMB: concentración más baja que mata el 99,9 % del inóculo; reducción log = log(control) − log(tratado) tras 24 h (ISO 22196). | R1, R4, R5 |
| **Viabilidad celular, CI50, tasa de hemólisis, actividad antioxidante** `biological` | %; µg/mL | Viabilidad = (A_tratado − A_blanco)/(A_control − A_blanco); un material se considera no citotóxico si la viabilidad se mantiene ≥ 70 % del control (criterio de la ISO 10993-5 para extractos); CI50 por ajuste de una curva dosis-respuesta. | R2, R6 |

## Ajustes

### Esenciales (13)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Método de ensayo (microdilución en caldo, dilución en agar, difusión en disco o en pocillo, ISO 22196, MTT, XTT, hemólisis, DPPH)**<br/>`assay_method` |  | adquisición | La difusión en agar es cualitativa: el diámetro del halo depende de la difusión del agente en el agar, baja para las nanopartículas; la dilución da una CMI cuantitativa (Balouiri et al.). Una «actividad antibacteriana» sin método no es comparable. Citado en las 41 medidas v2. | R3, R4 |
| **Norma o protocolo de referencia seguido (CLSI M07, CLSI M02, ISO 22196, ISO 10993-5)**<br/>`standard` |  | adquisición | Las normas fijan medio, inóculo, incubación, lectura y cepas de control; un ensayo «según CLSI» se repite sin más precisiones, un ensayo «adaptado» debe decir qué cambia. | R1, R5, R2 |
| **Cepa o línea celular con su referencia de colección (ATCC, DSM) y su origen**<br/>`organism_or_cell_line` |  | muestra | La sensibilidad varía mucho entre Gram positivos y Gram negativos, entre cepas de una misma especie (cepas de referencia o aislados clínicos resistentes) y entre líneas celulares (cancerosas, fibroblastos, osteoblastos). Sin número de colección, el ensayo no se puede reproducir. Citada en 33 medidas v2 de 36. | R1, R2 |
| **Inóculo: densidad (escala McFarland, UFC/mL), fase de crecimiento, volumen**<br/>`inoculum` | UFC/mL | muestra | La CMI aumenta con la densidad del inóculo (efecto inóculo); la norma CLSI M07 y el protocolo de Wiegand et al. fijan una densidad estandarizada (≈ 5 × 10⁵ UFC/mL en microdilución) preparada a partir de un cultivo en fase exponencial. Visto fuera de plantilla en 5 medidas v2. | R4, R1 |
| **Citotoxicidad: densidad de siembra de las células, tiempo de adhesión antes de la exposición**<br/>`cell_seeding_density` | células/pocillo | muestra | La señal MTT es proporcional al número de células metabólicamente activas; una densidad demasiado alta alcanza la confluencia y enmascara la toxicidad, una demasiado baja hace ruidosa la señal. | R2 |
| **Medio de cultivo (Mueller-Hinton, LB, DMEM + % de suero) y aditivos**<br/>`test_medium` |  | adquisición | La composición del medio cambia el crecimiento y la biodisponibilidad del agente: los iones fosfato y cloruro precipitan Ag+, las proteínas del suero forman una corona sobre las nanopartículas y modulan su toxicidad. Las normas imponen Mueller-Hinton para la CMI. Visto fuera de plantilla en 2 medidas v2. | R1, R6 |
| **Modo de exposición (dispersión del material, extracto según ISO 10993-12, contacto directo, superficie) y preparación de la dispersión (ultrasonidos, dispersante)**<br/>`exposure_mode` |  | muestra | Un extracto, un contacto directo y una dispersión de nanopartículas no miden lo mismo (ISO 10993-5); la aglomeración y la sedimentación de las nanopartículas cambian la dosis que las células reciben realmente. | R2, R6 |
| **Intervalo de concentraciones ensayadas (y diluciones sucesivas)**<br/>`concentration_range` | µg/mL | adquisición | Una CMI o una CI50 solo tiene sentido dentro del intervalo ensayado; un intervalo demasiado estrecho da «CMI > x». Citado en 29 medidas v2 de 35. | R4, R2 |
| **Incubación: temperatura, duración, atmósfera (CO2 5 %, aerobiosis), agitación, oscuridad o luz**<br/>`incubation_conditions` |  | adquisición | La CMI se lee tras 16–20 h a 35 °C para la mayoría de las bacterias aerobias (CLSI M07); los ensayos de citotoxicidad duran de 24 a 72 h; una actividad fotoinducida exige declarar la iluminación. Citada en 38 medidas v2 de 40. | R1, R2 |
| **Controles: negativo (sin material, soporte solo), positivo (antibiótico de referencia, agente citotóxico), disolvente, cepas de control de calidad**<br/>`control_treatments` |  | adquisición | El control positivo valida la sensibilidad del ensayo, el control del soporte o del disolvente (DMSO, ligando libre, precursor) muestra lo que no se debe al material; las normas exigen cepas de control de calidad. | R1, R2 |
| **Controles de interferencia del material con la lectura (pocillos sin células con material, adsorción del colorante, absorbancia propia)**<br/>`assay_interference_control` |  | calibración | Las nanopartículas adsorben colorantes y reactivos, absorben o dispersan la luz y pueden reducir ellas mismas el MTT; Kroll et al. recomiendan pocillos sin células con el material para restar estos artefactos. Rara vez se hace, aunque una «viabilidad» del 120 % suele ser señal de ello. | R6 |
| **Lectura y cálculo: longitud de onda, sustracción del blanco, normalización al control no tratado, definición de la CMI o de la CI50, medida del halo (diámetro total o neto)**<br/>`viability_calculation` |  | tratamiento de datos | La viabilidad se refiere al control no tratado tras restar el blanco; la CMI es la concentración más baja sin crecimiento visible (Wiegand et al.); un diámetro de halo puede incluir o no el disco. La definición cambia el valor indicado. | R4, R2, R3 |
| **Repeticiones técnicas y biológicas (cultivos o experimentos independientes)**<br/>`replicates` |  | adquisición | Tres pocillos de una misma suspensión no son tres experimentos; ISO 22196 pide al menos triplicados, y las diferencias entre materiales solo se interpretan con repeticiones biológicas. Ausentes en 8 medidas v2 de 34. | R5, R4 |

### Recomendados (3)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Cantidad de material por disco, por pocillo o por superficie (difusión, superficie)**<br/>`tested_material_dose` | µg | muestra | En difusión, el diámetro del halo depende de la carga del disco; en ensayo de superficie, del contenido de agente en el material. Visto fuera de plantilla en 9 medidas v2. | R3 |
| **Esterilización o descontaminación del material antes del ensayo (autoclave, UV, etanol, filtración)**<br/>`material_sterilization` |  | muestra | Una contaminación microbiana falsea los ensayos celulares; la esterilización puede modificar el material (agregación en autoclave, oxidación con UV) y debe declararse. | R2 |
| **Tratamiento estadístico (prueba, nivel de significación, corrección por comparaciones múltiples)**<br/>`statistical_test` |  | tratamiento de datos | Las diferencias de viabilidad de unos pocos por ciento solo son significativas con una prueba apropiada; la prueba y el número de repeticiones deben acompañar a los asteriscos de significación. | R2 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Métodos de referencia de la CMI por macrodilución, microdilución en caldo y dilución en agar: medios, inóculo, incubación, cepas de control de calidad. La difusión en agar corresponde a CLSI M02.
- **R2**: Ensayos de citotoxicidad in vitro por extracto, contacto directo o indirecto, en células de mamífero; criterios de evaluación (morfología, MTT, XTT, rojo neutro, formación de colonias).
- **R3**: Revisión de los métodos antimicrobianos (difusión en disco o en pocillo, dilución, citometría, bioluminiscencia) con sus ventajas y límites; la difusión es cualitativa y depende de la difusión del agente en el agar.
- **R4**: Protocolo detallado de la CMI en agar y en microplaca: preparación del inóculo estandarizado, intervalo de diluciones, lectura de la menor concentración sin crecimiento visible.
- **R5**: Actividad antibacteriana de una superficie tratada: inóculo cubierto con una película, 24 h en atmósfera húmeda, comparación en reducción log con una superficie no tratada, por triplicado; excluye textiles (ISO 20743) y fotocatalizadores (ISO 27447).
- **R6**: Muestra que las nanopartículas interfieren con los ensayos de citotoxicidad (adsorción de los reactivos, absorbancia y fluorescencia propias, actividad catalítica) y recomienda controles sin células y la validación de los ensayos.

</details>
