<!-- langues --><p align="center"><a href="../../../en/grids/methods/mechanochemical.md">English</a> · <a href="../../../../grilles/methodes/mechanochemical.md">Français</a> · <b>Español</b></p>

# Mecanoquímica (molienda reactiva, mecanosíntesis, molienda asistida por líquido)

`mechanochemical` · [Volver a las plantillas de método](README.md)

> Los impactos de un molino hacen reaccionar los polvos, con poco o ningún disolvente.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 7 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Baláž P., Achimovičová M., Baláž M., Billik P., Cherkezova-Zheleva Z., Criado J. M., Delogu F., Dutková E., Gaffet E., Gotor F. J., Kumar R., Mitov I., Rojac T., Senna M., Streletskii A., Wieczorek-Ciurowa K., Hallmarks of mechanochemistry: from nanoparticles to technology, Chemical Society Reviews 42 (2013) 7571–7637. | revisión | [DOI](https://doi.org/10.1039/c3cs35468g) | todavía no |
| R2 | Suryanarayana C., Mechanical alloying and milling, Progress in Materials Science 46 (2001) 1–184. | revisión | [DOI](https://doi.org/10.1016/S0079-6425(99)00010-9) | todavía no |
| R3 | Burmeister C. F., Kwade A., Process engineering with planetary ball mills, Chemical Society Reviews 42 (2013) 7660–7667. | revisión | [DOI](https://doi.org/10.1039/c3cs35455e) | todavía no |
| R4 | James S. L., Adams C. J., Bolm C., Braga D., Collier P., Friščić T., Grepioni F., Harris K. D. M., Hyett G., Jones W., Krebs A., Mack J., Maini L., Orpen A. G., Parkin I. P., Shearouse W. C., Steed J. W., Waddell D. C., Mechanochemistry: opportunities for new and cleaner synthesis, Chemical Society Reviews 41 (2012) 413–447. | revisión | [DOI](https://doi.org/10.1039/C1CS15171A) | todavía no |
| R5 | Friščić T., Childs S. L., Rizvi S. A. A., Jones W., The role of solvent in mechanochemical and sonochemical cocrystal formation: a solubility-based approach for predicting cocrystallisation outcome, CrystEngComm 11 (2009) 418–426. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/B815174A) | todavía no |
| R6 | Friščić T., New opportunities for materials synthesis using mechanochemistry, Journal of Materials Chemistry 20 (2010) 7599–7605. | revisión | [DOI](https://doi.org/10.1039/c0jm00872a) | todavía no |

## Explicación

La energía mecánica de los impactos y de la cizalla en un molino (planetario, vibratorio, de atrición) o en un mortero fractura los granos, crea defectos y superficies frescas y pone los reactivos en contacto íntimo, lo que provoca una reacción química a temperatura próxima a la ambiente (mecanosíntesis de óxidos, sulfuros, aleaciones, MOF, cocristales) o hace la mezcla mucho más reactiva para un recocido posterior (activación mecánica). La molienda puede ser en seco, asistida por una pequeña cantidad de líquido (LAG) o por iones y líquido (ILAG). Los productos son polvos nanocristalinos o amorfos, a menudo con un núcleo cristalino y una superficie desordenada.

**Qué cubre la plantilla.** Incluidos: molienda reactiva, mecanosíntesis, aleado mecánico, activación mecánica antes del recocido, molienda asistida por líquido, síntesis por metátesis en matriz salina. Excluidos o a combinar: una simple mezcla de polvos sin reacción corresponde a physical_mixing (o a la mezcla de una solid_state_reaction); una molienda de reducción de tamaño de un producto ya formado es un paso `ball_mill` de otra ruta; el recocido tras la molienda se describe con thermal_treatment; la exfoliación por molienda corresponde a exfoliation.

**Pasos habituales**: `dry`, luego `mix`, luego `ball_mill`, luego `grind`, luego `collect`, luego `wash`, luego `calcine`.

## Parámetros

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Reactivos sólidos (naturaleza, hidratación, polimorfo) y estequiometría**<br/>`precursor_identity` |  | mix | Las reacciones mecanoquímicas dependen de la dureza, la fragilidad y la reactividad de los reactivos: un hidrato aporta agua que actúa como líquido de molienda, un óxido duro se activa menos que una sal blanda. Baláž et al. destacan el papel de los defectos creados en cada reactivo. La naturaleza exacta, con la hidratación, y las cantidades son indispensables. | R1, R4 |
| **Tipo y modelo de molino (planetario, vibratorio o mezclador, de atrición, mortero manual o automático)**<br/>`mill_type` |  | ball_mill | La energía transmitida por impacto y su modo (impacto o fricción) difieren mucho de un molino a otro: un molino vibratorio a 30 Hz y uno planetario a 400 rpm no son intercambiables, y un tiempo de molienda solo tiene sentido para un equipo determinado. Burmeister y Kwade muestran que la energía transferida depende de la geometría del molino planetario. El modelo exacto suele indicarse; el tipo por sí solo no basta. | R3, R2 |
| **Velocidad de rotación (rpm) o frecuencia de oscilación (Hz)**<br/>`milling_speed` | rpm | ball_mill | La energía de los impactos crece fuertemente con la velocidad; por encima de una velocidad crítica, las bolas quedan pegadas a la pared y la eficacia cae. La velocidad fija también el calentamiento de la jarra. En un molino planetario importa además la relación entre la velocidad del plato y la de las jarras. Parámetro que se indica a menudo, a veces sin unidad clara (rpm del plato o de las jarras). | R3, R2 |
| **Duración efectiva de molienda (sin pausas) y duración total**<br/>`duration` | h | ball_mill | El grado de conversión, la amorfización y el tamaño de cristalito evolucionan con el tiempo de molienda; más allá de un óptimo, la contaminación aumenta y algunas fases metaestables se descomponen. Los protocolos por ciclos (por ejemplo, 15 min de molienda, 15 min de pausa) deben distinguir duración efectiva y duración total, algo que los artículos rara vez hacen. | R2, R1 |
| **Relación másica bolas/polvo (BPR)**<br/>`mass_ratio` | g/g | ball_mill | La relación bolas/polvo fija la energía recibida por gramo de polvo: Suryanarayana recoge valores muy dispersos de un laboratorio a otro, siendo 10:1 habitual en molinos planetarios; con una relación alta, la reacción es más rápida, pero la contaminación también. Se indica en menos de la mitad de los artículos en la práctica real (citada en 2 de 12 pasos `ball_mill` en la auditoría v2). | R2, R3 |
| **Material de la jarra y de las bolas, diámetro y número de bolas, volumen de la jarra**<br/>`milling_media` |  | ball_mill | La densidad del material de las bolas (acero, circona, carburo de wolframio, ágata) y su diámetro regulan la energía de cada impacto; su número regula la frecuencia de los impactos. El material determina también la contaminación: hierro con el acero, circonio con la circona, silicio con el ágata. Estos datos suelen estar incompletos (se indica el material y se omiten el diámetro y el número). | R3, R2, R1 |
| **Atmósfera en la jarra (aire, argón en caja de guantes, jarra sellada)**<br/>`atmosphere` |  | ball_mill | Las superficies frescas creadas por la molienda son muy reactivas: al aire, los metales se oxidan y los sulfuros o hidruros se degradan; la humedad del aire hidrata algunos productos. Suryanarayana describe la contaminación atmosférica como una causa principal de discrepancias en mecanosíntesis. Debe precisarse si la jarra se cargó en caja de guantes. | R2, R1 |
| **Molienda asistida por líquido: naturaleza del líquido y relación η (µL de líquido por mg de sólido)**<br/>`lag_liquid_ratio` | µL/mg | ball_mill | Una pequeña cantidad de líquido (η ≈ 0,1–1 µL/mg) acelera mucho las reacciones y puede cambiar el producto (polimorfo, solvato, topología del MOF); Friščić et al. definieron η para hacer comparables estas condiciones y muestran el papel de la solubilidad de los reactivos en el líquido. Por encima de unos pocos µL/mg se pasa a una suspensión. El líquido y su volumen suelen indicarse en gotas. | R5, R4, R6 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Grado de llenado de la jarra (bolas + polvo / volumen de la jarra)**<br/>`jar_fill_fraction` | % | ball_mill | Una jarra demasiado llena limita el recorrido de las bolas; una demasiado vacía desperdicia impactos contra la pared; Burmeister y Kwade identifican el grado de llenado entre los parámetros principales de la molienda planetaria (a menudo un tercio del volumen). Se deduce del volumen de la jarra, el número de bolas y la masa de polvo, que por tanto deben indicarse. | R3 |
| **Agente de control del proceso (ácido esteárico, etanol, hexano) y cantidad**<br/>`process_control_agent` | % en masa | ball_mill | En polvos dúctiles (metales), un agente de control limita la soldadura en frío entre granos y sobre las bolas; su cantidad regula el equilibrio fractura-soldadura, pero puede aportar carbono u oxígeno al producto. Suryanarayana lo describe como un parámetro por sí mismo. | R2 |
| **Programa de molienda (duración de los ciclos, pausas, inversión del sentido de giro)**<br/>`milling_cycle` | min | ball_mill | Las pausas limitan el calentamiento de la jarra, que se calienta notablemente en molienda continua y puede modificar la reacción (deshidratación, descomposición, recristalización); la inversión del sentido homogeneiza. El programa exacto es necesario para reproducir la historia térmica del polvo. | R3, R1 |
| **Temperatura de la jarra o refrigeración (criomolienda)**<br/>`temperature` | °C | ball_mill | La temperatura media de la jarra y los puntos calientes en el contacto de las bolas influyen en la cinética y en la estabilidad de las fases; la criomolienda con nitrógeno líquido favorece la amorfización y limita la soldadura. Baláž et al. discuten estos efectos térmicos. Rara vez se mide. | R1, R2 |
| **Masa de polvo por jarra**<br/>`mass` | g | ball_mill | Junto con la relación bolas/polvo y el volumen de la jarra, la masa de polvo permite reconstruir el llenado y la energía por gramo; condiciona además el escalado. Suele faltar cuando solo se indica la BPR. | R3 |
| **Lavado tras la molienda (eliminación de una matriz salina o de un subproducto): disolvente y número de lavados**<br/>`wash_solvent` |  | wash | En las síntesis por metátesis (por ejemplo, MCl2 + Na2S → MS + 2 NaCl), la sal formada separa las nanopartículas y debe disolverse después; el disolvente y el número de lavados fijan la pureza y pueden oxidar o aglomerar el producto. En los MOF, el lavado retira el ligando sin reaccionar. | R1, R4 |
| **Contaminación por el desgaste de las bolas y de la jarra (Fe, Zr, W, Si medidos)**<br/>`milling_contamination` | % en masa | collect | El desgaste aporta impurezas que pueden alcanzar varios puntos porcentuales tras moliendas largas en acero; modifican las propiedades magnéticas, catalíticas o electroquímicas. Burmeister y Kwade, y Baláž et al., la tratan como un resultado que hay que medir; rara vez se cuantifica. | R3, R1, R2 |

## Resultados que registrar en el producto

- Masa recuperada y rendimiento (pérdidas por adherencia a las paredes) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Revisión de fondo (822 referencias): activación mecánica, defectos, transformaciones de fase, nanopartículas de núcleo cristalino y superficie desordenada, contaminación, aspectos industriales.
- **R2**: Monografía de referencia sobre el aleado mecánico: tipos de molino, variables del proceso (velocidad, duración, BPR, medio, atmósfera, agente de control, temperatura), contaminación. DOI tomado de la bibliografía de Do y Friščić (ACS Cent. Sci. 2017).
- **R3**: Parámetros de proceso de un molino planetario: propiedades de las bolas, grado de llenado, velocidad, transferencia de energía (simulaciones DEM), desgaste y contaminación.
- **R4**: Revisión crítica que abarca aleaciones, óxidos, MOF, cocristales y síntesis orgánica por molienda, definición de la molienda asistida por líquido (LAG).
- **R5**: Introduce el parámetro η (volumen de líquido por masa de sólido) para describir la molienda asistida por líquido y relaciona el resultado de la reacción con la solubilidad de los reactivos. DOI tomado de la bibliografía de Do y Friščić (ACS Cent. Sci. 2017).
- **R6**: Presenta la molienda asistida por líquido (LAG) y por iones y líquido (ILAG) para materiales orgánicos y organometálicos.

</details>
