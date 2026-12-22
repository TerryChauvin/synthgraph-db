<!-- langues --><p align="center"><a href="../../../en/grids/methods/ion_exchange.md">English</a> · <a href="../../../../grilles/methodes/ion_exchange.md">Français</a> · <b>Español</b></p>

# Intercambio iónico (zeolitas, arcillas, sólidos laminares, nanocristales; en disolución o en estado sólido)

`ion_exchange` · [Volver a las plantillas de método](README.md)

> Los iones móviles de un sólido (zeolita, arcilla, nanocristal) se sustituyen por otros.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 15 esenciales, 7 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Townsend R. P., Coker E. N., capítulo sobre el intercambio iónico en zeolitas, en van Bekkum H., Flanigen E. M., Jacobs P. A., Jansen J. C. (eds.), Introduction to Zeolite Science and Practice, Studies in Surface Science and Catalysis 137, 467-524, Elsevier, 2001. | libro de referencia | sin enlace | todavía no |
| R2 | Karge H. G., Solid-state ion exchange in zeolites, dans Handbook of Heterogeneous Catalysis, Wiley-VCH, 2008. | libro de referencia | [DOI](https://doi.org/10.1002/9783527610044.hetcat0023) | todavía no |
| R3 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | todavía no |
| R4 | Son D. H., Hughes S. M., Yin Y., Alivisatos A. P., Cation exchange reactions in ionic nanocrystals, Science 306(5698), 1009-1012, 2004. | artículo fundacional | [DOI](https://doi.org/10.1126/science.1103755) | todavía no |
| R5 | Beberwyck B. J., Surendranath Y., Alivisatos A. P., Cation exchange: a versatile tool for nanomaterials synthesis, Journal of Physical Chemistry C 117(39), 2013. | revisión | [DOI](https://doi.org/10.1021/jp405989z) | todavía no |

## Explicación

Los iones móviles de un sólido (cationes compensadores de una zeolita o arcilla, cationes o aniones interlaminares de un sólido laminar, cationes de la red de un nanocristal iónico) se sustituyen por otros iones aportados por una disolución o, en estado sólido, por una sal mezclada y calentada. Se conserva la estructura o la subred aniónica, lo que permite ajustar la composición (forma H, Na, Cu, Ag, Zn de una zeolita; nanocristales de Cu2-xS o PbS obtenidos a partir de CdS) sin volver a sintetizar el material. El grado de intercambio depende del equilibrio (isoterma de intercambio, selectividad), de la cinética de difusión en los poros o en la red y del número de ciclos.

**Qué cubre la plantilla.** Incluidos: intercambio en disolución acuosa u orgánica en zeolitas, zeotipos, arcillas e hidróxidos dobles laminares; intercambio con amonio seguido de calcinación para obtener la forma protónica; intercambio en estado sólido por mezcla con una sal y calentamiento; intercambio de cationes (o de aniones) en nanocristales coloidales, total o parcial. Excluidos: la impregnación, donde el precursor permanece íntegramente en el soporte sin lavado (impregnation); el intercambio de metal o de ligando en un MOF, clasificado en post_synthetic_modification; la desaluminación o desilicación con ácido, base o vapor (post_synthetic_modification); la intercalación seguida de exfoliación (exfoliation). La síntesis del material de partida corresponde a su propia ruta (hydrothermal, hot_injection…).

**Pasos habituales**: `disperse`, luego `ion_exchange_step`, luego `filter`, luego `centrifuge`, luego `wash`, luego `dry`, luego `grind`, luego `heat`, luego `calcine`, luego `collect`.

## Parámetros

### Esenciales (15)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Material de partida: tipo de estructura o de lámina, relación Si/Al, forma catiónica inicial, proveedor o ruta de síntesis**<br/>`parent_material` |  | ion_exchange_step | La capacidad de intercambio de una zeolita viene fijada por su contenido de aluminio (un sitio por Al de red): una zeolita con baja relación Si/Al intercambia más; el tamaño de las ventanas limita los cationes que pueden entrar. La forma de partida (Na, NH4, H) cambia la selectividad y el equilibrio. En un nanocristal, la composición, el tamaño y la forma fijan la cinética y la conservación de la morfología. | R1, R3, R4 |
| **Sal que aporta el ion entrante (nitrato, cloruro, acetato, sulfato, NH4NO3) y su pureza**<br/>`exchange_salt` |  | ion_exchange_step | El contraión de la sal cambia el pH de la disolución, la formación de complejos y, por tanto, la especie realmente intercambiada (Cu2+ o [Cu(OH)]+ según sea acetato o nitrato); los cloruros residuales pueden quedar en el sólido. En el intercambio en estado sólido, la fusión o descomposición de la sal condiciona la difusión hacia los sitios. | R2, R3 |
| **Concentración de la disolución de intercambio**<br/>`molar_concentration` | mol/L | ion_exchange_step | La isoterma de intercambio relaciona la fracción intercambiada en el sólido con la fracción del ion entrante en disolución; en intercambios entre iones de distinta carga, la concentración total desplaza además el equilibrio (efecto de dilución sobre la selectividad). Se usan disoluciones diluidas (0,01 a 0,1 mol/L) para los metales de transición a fin de limitar la hidrólisis, y concentradas (1 mol/L) para el amonio. | R1, R3 |
| **Relación volumen de disolución / masa de sólido**<br/>`liquid_solid_ratio` | mL/g | ion_exchange_step | Junto con la concentración, esta relación fija el número de equivalentes del ion entrante por sitio de intercambio y, por tanto, el grado de intercambio alcanzado en el equilibrio; una relación baja con disolución concentrada y una relación alta con disolución diluida no son equivalentes. Permite recalcular el exceso de iones, que rara vez se da directamente. | R1 |
| **Temperatura del intercambio**<br/>`temperature` | °C | ion_exchange_step | La temperatura acelera la difusión de los cationes hidratados en los poros estrechos y puede facilitar que pierdan su esfera de hidratación para alcanzar los sitios de las cajas pequeñas; modifica además el equilibrio de intercambio. Son habituales intercambios a 60 a 80 °C para el amonio. Solo se cita en uno de cada dos pasos de intercambio de las extracciones v2. | R1, R3 |
| **Duración de cada intercambio**<br/>`duration` | h | ion_exchange_step | El intercambio está limitado por la difusión en el sólido; la duración debe bastar para acercarse al equilibrio, desde unos minutos para los nanocristales (mucho más rápidos que los sólidos masivos) hasta varias horas para las zeolitas de poro pequeño. Una duración demasiado corta da un intercambio parcial y heterogéneo. | R1, R4 |
| **Número de ciclos de intercambio con disolución fresca**<br/>`repetitions` | ciclos | ion_exchange_step | Un solo contacto se detiene en el equilibrio de la isoterma; varios ciclos con disolución renovada (a menudo 2 a 3, con lavado intermedio) empujan el intercambio hacia la saturación, en particular para eliminar los últimos Na+ de los sitios poco accesibles. Este número falta en los dos pasos de intercambio de las extracciones v2. | R1, R3 |
| **pH de la disolución de intercambio**<br/>`ph` | sin unidad | ion_exchange_step | A pH bajo, los protones compiten con los cationes y pueden desaluminar la red; a pH alto, los cationes de transición se hidrolizan y precipitan como hidróxidos en la superficie en lugar de intercambiarse, lo que da óxidos superficiales en vez de cationes aislados. El intercambio lento con los iones hidronio en disolución acuosa falsea además las isotermas medidas. | R3, R1 |
| **Temperatura de calcinación (desamoniación a la forma H, activación de los cationes)**<br/>`temperature` | °C | calcine | La calcinación de la forma amonio libera NH3 y deja los sitios ácidos protónicos; si es demasiado alta o en presencia de vapor de agua, desalumina parcialmente la red y crea aluminio extrarred. En las zeolitas intercambiadas con metales, fija la posición y el estado de oxidación de los cationes. | R3, R1 |
| **Relación sal / material de partida (intercambio en estado sólido)**<br/>`mass_ratio` | relación en masa o molar | grind | En el intercambio en estado sólido, la sal (cloruro, óxido) se mezcla íntimamente con el sólido en forma H o NH4; la cantidad de sal por sitio fija el grado de intercambio, que puede alcanzar el 100 % en una sola etapa, mientras que es difícil de lograr en disolución. El exceso permanece en el sólido si no se lava. | R2 |
| **Temperatura y duración del calentamiento en el intercambio en estado sólido**<br/>`temperature` | °C | heat | El calentamiento de la mezcla por encima de la temperatura de fusión o descomposición de la sal permite la difusión de los iones hacia los sitios y la salida de HCl o NH3; la temperatura, la duración y el barrido gaseoso fijan el grado de intercambio y la formación de agregados de óxido en lugar de cationes aislados. | R2 |
| **Atmósfera del intercambio en estado sólido (vacío, gas inerte, flujo)**<br/>`atmosphere` |  | heat | El barrido o el vacío evacua los productos gaseosos (HCl, NH3, H2O) y desplaza el equilibrio hacia el intercambio; en aire húmedo, los cationes se hidrolizan y forman óxidos. La atmósfera fija además el estado de oxidación del catión introducido (Cu+ frente a Cu2+). | R2 |
| **Disolvente del intercambio (agua, metanol, tolueno, mezclas) para nanocristales**<br/>`solvent` |  | ion_exchange_step | En los nanocristales coloidales, la solvatación de los cationes entrante y saliente fija la termodinámica del intercambio: el metanol solvata fuertemente el Cd2+ y hace favorable su sustitución por Ag+ o Cu+; lo inverso requiere otro disolvente o un ligando. El disolvente debe además mantener los nanocristales en dispersión. | R5, R4 |
| **Ligando o complejante añadido (fosfinas, aminas, ácidos grasos) y su cantidad**<br/>`coordinating_agent` | mmol | ion_exchange_step | Un complejante selectivo (la trioctilfosfina para Cu+, por ejemplo) une fuertemente el ion saliente o el entrante y puede invertir el sentido favorable del intercambio; es la principal palanca para acceder a composiciones inaccesibles de otro modo. Los ligandos superficiales residuales de los nanocristales influyen también en la velocidad. | R5 |
| **Relación molar ion entrante / ion saliente del nanocristal**<br/>`molar_ratio` | sin unidad | ion_exchange_step | En los nanocristales, la cantidad de ion entrante controla estequiométricamente el avance de la reacción: un defecto de ion entrante da un intercambio parcial y heteroestructuras (núcleo-corteza, segmentos), y un exceso, un intercambio completo. El control estequiométrico es lo que permite obtener nanocristales dopados o multicomponentes. | R5, R4 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Capacidad de intercambio del material de partida (CIC o capacidad teórica)**<br/>`exchange_capacity` | meq/g | ion_exchange_step | La capacidad de intercambio es la referencia para expresar un grado de intercambio y para calcular el exceso de cationes aportado por la disolución; las diferencias entre isotermas publicadas para un mismo sistema provienen en gran parte de haber supuesto capacidades distintas. Rara vez se mide y a menudo se toma de una ficha del proveedor. | R1, R3 |
| **Agitación durante el intercambio**<br/>`stirring_speed` | rpm | ion_exchange_step | La agitación reduce la resistencia a la transferencia externa y mantiene el sólido en suspensión; importa sobre todo en intercambios cortos. A menudo solo se describe cualitativamente. | R3 |
| **Lavado tras el intercambio (disolvente, número de lavados, control de ausencia de sal)**<br/>`wash_solvent` |  | wash | El lavado retira la sal en exceso que, de lo contrario, precipitaría como óxido en el secado y se contaría erróneamente como catión intercambiado; un lavado demasiado prolongado con agua puede provocar un intercambio inverso parcial por los protones (hidrólisis). Deben indicarse el número de lavados y el criterio de parada (prueba de cloruros, conductividad). | R3, R1 |
| **Temperatura de secado tras el intercambio**<br/>`temperature` | °C | dry | El secado deshidrata parcialmente los cationes, que migran entonces a otros sitios; un secado a alta temperatura de un sólido mal lavado hace precipitar las sales residuales. Acompaña a la descripción del lavado. | R1 |
| **Atmósfera de calcinación (aire seco, flujo, vapor de agua)**<br/>`atmosphere` |  | calcine | El vapor de agua desprendido por la desamoniación en un lecho grueso (condiciones de «self-steaming») desalumina más que un tratamiento en flujo de aire seco en capa fina; la atmósfera fija, pues, la acidez final. | R3 |
| **Velocidad de rampa de la calcinación**<br/>`heating_rate` | °C/min | calcine | Una rampa lenta evacua el amoniaco y el agua progresivamente y limita la desaluminación local; rara vez se indica. | R3 |
| **Atmósfera del intercambio en disolución orgánica (gas inerte, caja de guantes)**<br/>`atmosphere` |  | ion_exchange_step | Los cationes entrantes de bajo estado de oxidación (Cu+, Sn2+) y los nanocristales de calcogenuros se oxidan al aire; el intercambio suele hacerse en gas inerte. No es pertinente para el intercambio acuoso de zeolitas, cosa que el artículo puede simplemente decir. | R5 |

## Resultados que registrar en el producto

- Grado de intercambio medido (fracción de sitios o cationes sustituidos, método de valoración) `exchange_degree` (%)

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Capítulo de referencia sobre el intercambio iónico en zeolitas (isotermas, selectividad, capacidad, cinética), citado como referencia de método en una revisión consultada (npj Materials Sustainability 2024). El título exacto del capítulo y el del volumen están por confirmar: solo se han visto los autores, los editores, el volumen 137 y las páginas 467-524.
- **R2**: Capítulo de referencia sobre el intercambio en estado sólido: mezcla de la sal y la zeolita en forma H o NH4, calentamiento, incorporación completa de los cationes en una etapa, casos de Co, Ni, Cu, Zn; dependencia de la capacidad respecto a la relación SiO2/Al2O3.
- **R3**: Revisión reciente: intercambio alcalino, luego de amonio y calcinación para obtener la forma protónica, modificaciones postsíntesis (intercambio, desilicación, funcionalización, calcinación, tratamiento con vapor), afinidades de intercambio, problema del intercambio lento con H3O+ en las medidas de isotermas. Coautores intermedios por completar.
- **R4**: Artículo fundacional del intercambio de cationes en nanocristales: intercambio completo y reversible, mucho más rápido que en los sólidos masivos, tamaño crítico por debajo del cual la forma evoluciona y por encima del cual se conservan la subred aniónica y la forma.
- **R5**: Revisión de las bases termodinámicas y cinéticas del intercambio de cationes en nanocristales coloidales: papel de la coordinación selectiva de los iones en disolución, conservación de la morfología, control estequiométrico del avance, fases metaestables, dopado y heteroestructuras.

</details>
