<!-- langues --><p align="center"><a href="../../../en/grids/methods/electrochemical_synthesis.md">English</a> · <a href="../../../../grilles/methodes/electrochemical_synthesis.md">Français</a> · <b>Español</b></p>

# Síntesis electroquímica (electrodepósito, anodizado, electrosíntesis)

`electrochemical_synthesis` · [Volver a las plantillas de método](README.md)

> Una corriente o un potencial hace crecer el material sobre un electrodo (electrodepósito, anodizado).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 13 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | M. Paunovic, M. Schlesinger, Fundamentals of Electrochemical Deposition, 2.ª edición, John Wiley & Sons, 2006 (ISBN 978-0-471-71221-3). | libro de referencia | [enlace](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0471712213,descCd-authorInfo.html) | todavía no |
| R2 | G. H. A. Therese, P. V. Kamath, Electrochemical synthesis of metal oxides and hydroxides, Chemistry of Materials 12(5), 1195–1204, 2000. | revisión | [DOI](https://doi.org/10.1021/cm990447a) | todavía no |
| R3 | I. Gurrappa, L. Binder, Electrodeposition of nanostructured coatings and their characterization — a review, Science and Technology of Advanced Materials 9(4), 043001, 2008. | revisión | [DOI](https://doi.org/10.1088/1468-6996/9/4/043001) | todavía no |
| R4 | P. Roy, S. Berger, P. Schmuki, TiO2 nanotubes: synthesis and applications, Angewandte Chemie International Edition, 2011. | revisión | [enlace](https://www.sigmaaldrich.com/CZ/en/tech-docs/paper/473880) | todavía no |
| R5 | H. Masuda, K. Fukuda, Ordered metal nanohole arrays made by a two-step replication of honeycomb structures of anodic alumina, Science 268, 1466, 1995. | artículo fundacional | sin enlace | todavía no |
| R6 | J. Heinze, B. A. Frontana-Uribe, S. Ludwigs, Electrochemistry of conducting polymers — persistent models and new concepts, Chemical Reviews 110(8), 4724–4771, 2010. | revisión | [DOI](https://doi.org/10.1021/cr900226k) | todavía no |

## Explicación

Formación de un material por transferencia de electrones en un electrodo bajo potencial o corriente impuestos: reducción catódica de cationes a metal o aleación (electrodepósito), precipitación de un hidróxido u óxido por generación electroquímica de base en el cátodo (reducción de nitratos, de agua o de O2), oxidación anódica de un metal a óxido compacto o poroso (anodizado del aluminio o del titanio), depósito anódico de óxidos, electropolimerización. La cantidad formada sigue la ley de Faraday salvo por el rendimiento; la morfología depende del sobrepotencial, la densidad de corriente, el transporte de materia y la química del baño. Intervalo habitual: 0–90 °C, presión atmosférica, electrolitos acuosos, orgánicos o líquidos iónicos.

**Qué cubre la plantilla.** Incluidos: electrodepósito potenciostático, galvanostático, pulsado o por voltamperometría cíclica; electrogeneración de base; anodizado en una o dos etapas; electropolimerización (pirrol, anilina, EDOT) sobre electrodo; electrosíntesis en disolución (partículas formadas por disolución anódica). Excluidos: depósito sin corriente por reducción química (chemical_reduction o chemical_bath_deposition), depósito electroforético de partículas ya formadas (señalarlo, véase el diario), activación o ciclado de un electrodo ya formado antes de la medida (action electrochemical_conditioning), polimerización química oxidativa (polymerization), recocido posterior (action anneal, método thermal_treatment), fabricación del electrodo de ensayo (device_fabrication).

**Pasos habituales**: `polish`, luego `etch`, luego `wash`, luego `dissolve`, luego `degas`, luego `electrodeposit`, luego `dry`.

## Parámetros

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Configuración de la celda (2 o 3 electrodos, compartimento separado o no, volumen)**<br/>`cell_configuration` |  | electrodeposit | En un montaje de tres electrodos se conoce el potencial del electrodo de trabajo; en un montaje de dos electrodos (anodizado, electrodepósito galvanostático) solo se conoce la tensión total, que incluye la caída óhmica y el potencial del contraelectrodo. Un compartimento separado evita que los productos del contraelectrodo (O2, Cl2, protones) contaminen el depósito. Los artículos omiten a menudo el número de electrodos en el anodizado. | R1, R2 |
| **Electrodo de trabajo o sustrato (naturaleza, estado cristalino, espesor)**<br/>`substrate` |  | electrodeposit | La naturaleza del sustrato fija la nucleación (sobretensión de nucleación, epitaxia, adherencia) y, en el anodizado, es el propio metal el que se convierte: la pureza del aluminio o del titanio (99,99 % frente a una aleación) cambia el orden de los poros y la composición del óxido. El sustrato casi siempre se nombra; su pureza, con menos frecuencia. | R1, R5, R4 |
| **Superficie geométrica expuesta del electrodo de trabajo**<br/>`electrode_area` | cm² | electrodeposit | Sin la superficie, una corriente impuesta no puede convertirse en densidad de corriente, que es la magnitud que gobierna la morfología, ni una masa depositada en carga superficial. La parte enmascarada (cinta, resina) debe excluirse. A menudo falta cuando el autor da una corriente en mA. | R1, R3 |
| **Preparación de la superficie (pulido, desengrasado, decapado, electropulido, activación)**<br/>`substrate_cleaning` |  | polish | Una capa de óxido nativo o una contaminación orgánica bloquea la nucleación y da un depósito no adherente o islas; en el anodizado del aluminio, el electropulido previo condiciona el orden de los poros. Los pasos (papel de SiC, pasta de diamante, acetona, HCl diluido, electropulido en HClO4/etanol) suelen indicarse, pero sin duraciones ni concentraciones. | R1, R5 |
| **Electrodo de referencia (naturaleza, relleno, puente)**<br/>`reference_electrode` |  | electrodeposit | Un potencial impuesto solo tiene sentido referido a su referencia (ECS, Ag/AgCl en KCl 3 mol/L o saturado, ERH); dos referencias Ag/AgCl con rellenos distintos difieren en varias decenas de milivoltios, suficiente para cambiar la composición de una aleación o la fase de un óxido. No aplicable en modo galvanostático de dos electrodos. | R1, R2 |
| **Composición del baño (sales, concentraciones, electrolito soporte, complejantes)**<br/>`electrolyte_composition` | mol/L | dissolve | La concentración de iones electroactivos fija la corriente límite de difusión y la velocidad de depósito; los complejantes (citrato, amoniaco, cianuro) acercan los potenciales de depósito de dos metales y hacen posibles las aleaciones; el electrolito soporte asegura la conductividad. En la electrogeneración de base, la concentración de nitrato controla la velocidad de producción de OH⁻. Las concentraciones suelen indicarse; el electrolito soporte, con menos frecuencia. | R1, R2, R3 |
| **pH del baño**<br/>`ph` |  | dissolve | El pH fija la especiación de los cationes, la competencia del desprendimiento de hidrógeno (y, por tanto, el rendimiento faradaico) y, cerca del cátodo, la precipitación de hidróxidos incluidos en un depósito metálico; en la electrogeneración de base, es la subida local del pH la que forma el hidróxido. El pH deriva durante un depósito largo sin tampón; a menudo solo se da su valor inicial. | R1, R2 |
| **Temperatura del baño**<br/>`temperature` | °C | electrodeposit | La temperatura acelera la difusión y las cinéticas de transferencia y cambia la conductividad y la solubilidad; en el anodizado del aluminio, una temperatura más alta acelera la disolución del óxido y ensancha los poros, de ahí que se trabaje a 0–10 °C para las películas ordenadas. A menudo se indica como «ambiente». | R1, R5 |
| **Modo de control (potenciostático, galvanostático, pulsado, voltamperometría cíclica, tensión constante)**<br/>`electrical_control_mode` |  | electrodeposit | A potencial impuesto, la corriente disminuye a medida que el depósito cambia la superficie; a corriente impuesta, el potencial deriva y puede alcanzar la reducción de otras especies; en corriente pulsada, los tiempos de parada permiten que la capa de difusión se reconstituya y favorecen los granos finos. El modo cambia, pues, la composición y la microestructura a igual carga. En general puede deducirse del texto. | R1, R3 |
| **Potencial, tensión, corriente o densidad de corriente impuestos (con la referencia)**<br/>`potential_current` | V o mA/cm² | electrodeposit | El sobrepotencial o la densidad de corriente fijan la relación entre nucleación y crecimiento (sobrepotencial alto: muchos núcleos, granos finos; bajo: cristales grandes) y la composición de aleaciones y óxidos; en el anodizado, la tensión fija la distancia entre poros de la alúmina, que le es aproximadamente proporcional, o el diámetro de los nanotubos de TiO2. El valor casi siempre se indica; la referencia, con menos frecuencia. | R1, R3, R4, R5 |
| **Duración del depósito o del anodizado (o número de ciclos)**<br/>`duration` | min | electrodeposit | La duración fija, junto con la corriente, la carga pasada y, por tanto, el espesor o la masa del depósito; en el anodizado, fija la longitud de los poros o tubos hasta el equilibrio entre crecimiento y disolución química. Casi siempre se indica. | R1, R4 |

### Recomendados (13)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Contraelectrodo (naturaleza, superficie)**<br/>`counter_electrode` |  | electrodeposit | Un contraelectrodo soluble (ánodo del metal depositado) mantiene la concentración del baño, mientras que uno inerte (Pt, grafito) produce en él O2 o Cl2 y acidifica la disolución; un contraelectrodo demasiado pequeño limita la corriente y deforma la distribución de potencial. El término existe como ajuste de medida en el vocabulario, no como parámetro de síntesis. | R1 |
| **Aditivos del baño (abrillantador, nivelador, tensioactivo, fluoruro, agua en medio orgánico)**<br/>`bath_additive` |  | dissolve | Los aditivos orgánicos (sacarina, tiourea) se adsorben y afinan el grano de los depósitos metálicos hasta la escala nanométrica; en el anodizado del titanio, el contenido de fluoruro y de agua de un electrolito en etilenglicol decide la formación de nanotubos, su diámetro y su longitud. Esencial cuando está presente; el contenido de agua se omite a menudo. | R3, R4 |
| **Parámetros de pulsación (tiempos de encendido y apagado, ciclo de trabajo, corriente de pico)**<br/>`pulse_parameters` | ms | electrodeposit | En el electrodepósito pulsado, el tiempo de encendido fija la densidad de corriente de pico y la nucleación, y el de apagado la relajación de la capa de difusión; el ciclo de trabajo decide la densidad de corriente media. El tamaño de grano de los depósitos nanocristalinos depende de ello. No aplicable en corriente continua. | R3 |
| **Velocidad de barrido o de subida de tensión (depósito por voltamperometría, rampa de anodizado)**<br/>`potential_sweep_rate` | mV/s | electrodeposit | En un depósito por voltamperometría cíclica o una electropolimerización, la velocidad de barrido y el número de ciclos fijan la cantidad depositada y su estructura; en el anodizado, una rampa de tensión al inicio evita la ruptura dieléctrica y el crecimiento desordenado. A menudo se indica para la voltamperometría, raramente para el anodizado. | R6, R4 |
| **Carga pasada por unidad de superficie**<br/>`charge_density` | C/cm² | electrodeposit | La carga superficial, leída en el culombímetro o integrada a partir del cronoamperograma, es la medida más directa de la cantidad depositada en modo potenciostático, donde la corriente varía; con la ley de Faraday y el rendimiento faradaico, da la masa y el espesor. Raramente se indica, aunque algunos autores detienen el depósito a carga fija. | R1 |
| **Hidrodinámica (agitación, electrodo rotatorio, circulación) o baño en reposo**<br/>`stirring_speed` | rpm | electrodeposit | La agitación adelgaza la capa de difusión y eleva la corriente límite, lo que cambia la morfología (dendritas en régimen de difusión pura, depósitos compactos con agitación) y la composición de las aleaciones; además, evacua las burbujas de hidrógeno que crean picaduras. El baño en reposo suele sobrentenderse sin decirlo. | R1 |
| **Desaireación del baño (N2, Ar) o trabajo al aire**<br/>`atmosphere` |  | degas | El oxígeno disuelto se reduce en el cátodo en competencia con el depósito, eleva el pH local y oxida los metales no nobles; en la electrogeneración de base, su reducción puede, al contrario, servir de fuente de OH⁻. La desgasificación (duración, gas) rara vez se indica. | R2, R1 |
| **Distancia entre electrodos**<br/>`distance` | cm | electrodeposit | La distancia fija la resistencia del electrolito entre los electrodos y, por tanto, la caída óhmica en un montaje de dos electrodos y la uniformidad del depósito; en el anodizado a tensión constante, cambia la tensión que ve realmente la interfaz. A menudo falta. | R1 |
| **Anodizado en dos etapas: eliminación de la primera capa (disolución, temperatura, duración)**<br/>`first_layer_removal` |  | etch | En el anodizado en dos etapas, la primera capa de alúmina se disuelve (por ejemplo, en una mezcla H3PO4/CrO3 en caliente) para dejar una huella ordenada que guía el segundo anodizado: es lo que da las redes de poros hexagonales regulares. No aplicable en una sola etapa; esencial para reproducir una red ordenada. | R5 |
| **Rendimiento faradaico o masa depositada medida**<br/>`faradaic_efficiency` | % | electrodeposit | El rendimiento faradaico (masa pesada sobre masa calculada con la ley de Faraday) indica qué parte de la carga sirvió para el depósito y qué parte para el desprendimiento de hidrógeno o reacciones parásitas; sin él, la carga no da el espesor. Rara vez se mide. | R1, R2 |
| **Enjuague tras el depósito**<br/>`wash_solvent` |  | wash | Un enjuague inmediato con agua desionizada retira el electrolito que, de lo contrario, cristaliza o ataca el depósito al secarse; las películas frágiles de hidróxido o polímero pueden desprenderse con un enjuague enérgico. A menudo se menciona sin detalles. | R2 |
| **Temperatura de secado del depósito**<br/>`temperature` | °C | dry | Los hidróxidos electrodepositados pierden agua y los óxidos amorfos pueden cristalizar al secarse; un secado en nitrógeno limita la oxidación de los depósitos metálicos. Un recocido posterior a mayor temperatura corresponde a la action anneal. | R2 |
| **Masa depositada por unidad de superficie (o espesor)**<br/>`areal_density` | mg/cm² | electrodeposit | La masa superficial (pesada antes y después) o el espesor medido caracteriza el producto y sirve para normalizar las prestaciones (capacidad específica, actividad catalítica); es indispensable para trasladar un depósito a otra superficie. A menudo se da en la parte de electroquímica más que en la de síntesis. | R1 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Obra de referencia sobre el electrodepósito: celda y electrodos, cinética de nucleación y crecimiento, transporte de materia, ley de Faraday, aditivos, aleaciones. Fondo de la plantilla; contenido no consultado más allá de las fichas bibliográficas.
- **R2**: Revisión de la electrosíntesis de óxidos e hidróxidos: electrogeneración de base, oxidación anódica, síntesis con corriente alterna. Fuente para el pH, el baño y la atmósfera.
- **R3**: Revisión en acceso abierto sobre depósitos nanoestructurados: papel de la densidad de corriente, la corriente pulsada y los aditivos en el tamaño de grano.
- **R4**: Revisión del anodizado del titanio en nanotubos de TiO2 (electrolito fluorado, tensión, duración); fuente para los parámetros de anodizado. DOI, volumen y páginas no consultados.
- **R5**: Artículo fundacional del anodizado en dos etapas del aluminio que da redes de poros ordenadas; fuente para la eliminación de la primera capa. DOI no consultado.
- **R6**: Revisión de la electroquímica de polímeros conductores, incluida la electropolimerización; fuente para la velocidad de barrido y el número de ciclos. Solo se ha consultado la ficha bibliográfica.

</details>
