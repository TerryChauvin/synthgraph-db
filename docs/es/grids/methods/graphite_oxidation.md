<!-- langues --><p align="center"><a href="../../../en/grids/methods/graphite_oxidation.md">English</a> · <a href="../../../../grilles/methodes/graphite_oxidation.md">Français</a> · <b>Español</b></p>

# Oxidación del grafito a óxido de grafeno (Hummers y variantes) y reducción eventual

`graphite_oxidation` · [Volver a las plantillas de método](README.md)

> Un oxidante fuerte en medio ácido transforma el grafito en óxido de grafeno (Hummers y variantes).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 19 esenciales, 7 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | W. S. Hummers Jr., R. E. Offeman, Preparation of graphitic oxide, Journal of the American Chemical Society 80(6), 1339, 1958. | artículo fundacional | [DOI](https://doi.org/10.1021/ja01539a017) | todavía no |
| R2 | D. C. Marcano et al., Improved synthesis of graphene oxide, ACS Nano 4(8), 4806–4814, 2010. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/nn1006368) | todavía no |
| R3 | D. R. Dreyer, S. Park, C. W. Bielawski, R. S. Ruoff, The chemistry of graphene oxide, Chemical Society Reviews 39(1), 228–240, 2010. | revisión | [DOI](https://doi.org/10.1039/B917103G) | todavía no |
| R4 | A. M. Dimiev, J. M. Tour, Mechanism of graphene oxide formation, ACS Nano 8, 3060–3068, 2014. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/nn500606a) | todavía no |
| R5 | S. Pei, H.-M. Cheng, The reduction of graphene oxide, Carbon 50, 3210–3228, 2012. | revisión | [DOI](https://doi.org/10.1016/j.carbon.2011.11.010) | todavía no |
| R6 | S. Stankovich, D. A. Dikin, R. D. Piner, K. A. Kohlhaas, A. Kleinhammes, Y. Jia, Y. Wu, S. T. Nguyen, R. S. Ruoff, Synthesis of graphene-based nanosheets via chemical reduction of exfoliated graphite oxide, Carbon 45, 1558–1565, 2007. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.carbon.2007.02.034) | todavía no |

## Explicación

Oxidación química del grafito en medio ácido concentrado con un oxidante fuerte, casi siempre KMnO4 en H2SO4 (método de Hummers, con NaNO3, o variante de Tour con H3PO4 sin NaNO3), más raramente KClO3 en HNO3 (Brodie, Staudenmaier). El grafito pasa por un compuesto de intercalación con sulfato, luego por un óxido de grafito «prístino» cuya formación, controlada por la difusión, es la etapa lenta, y después se convierte en óxido de grafeno al contacto con el agua; a continuación se purifica mediante lavados y diálisis y se exfolia en láminas con ultrasonidos. El producto lleva epóxidos, hidroxilos, carbonilos y carboxilos (relación C/O del orden de 2); a menudo se reduce después por vía química o térmica a óxido de grafeno reducido.

**Qué cubre la plantilla.** Incluidos: todas las variantes de oxidación del grafito en medio ácido (Hummers, Hummers modificado, Tour, Brodie, Staudenmaier), la posible preoxidación, la purificación, la exfoliación a óxido de grafeno y la reducción de este óxido cuando forma parte de la misma ruta (reductor químico en disolución o reducción térmica). Excluidos: exfoliación del grafito sin oxidación (exfoliation), grafeno por CVD (chemical_vapor_deposition), reducción hidrotermal en autoclave (añadir hydrothermal como segundo método y su plantilla), óxido de grafeno comprado (commercial_material), funcionalización posterior del óxido de grafeno (post_synthetic_modification).

**Pasos habituales**: `mix`, luego `add`, luego `stir`, luego `react`, luego `quench`, luego `wash`, luego `centrifuge`, luego `dialyze`, luego `sonicate`, luego `dry`, luego `reduce`.

## Parámetros

### Esenciales (19)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Grafito de partida (natural en escamas, sintético, expandido; proveedor, pureza)**<br/>`graphite_source` |  | mix | La cristalinidad, los defectos y la morfología del grafito cambian la velocidad de intercalación del oxidante y el grado de oxidación alcanzado: grafitos naturales y sintéticos de proveedores distintos, oxidados del mismo modo, dan relaciones C/O diferentes. Los artículos dan a menudo el proveedor sin el tipo ni la referencia del producto. | R4, R3 |
| **Tamaño de las escamas de grafito (malla, µm)**<br/>`graphite_particle_size` | µm | mix | La oxidación avanza desde los bordes de las escamas hacia el centro por difusión: las escamas más grandes se oxidan más despacio y de forma menos homogénea, y el tamaño de las láminas de óxido de grafeno obtenidas depende en parte de ello (la bibliografía no es unánime sobre la relación). El tamaño se da a menudo en mesh, que debe anotarse tal cual. | R4, R2 |
| **Medio ácido (H2SO4 concentrado, mezcla H2SO4/H3PO4 y proporción, HNO3) y volumen por gramo de grafito**<br/>`acid_medium` | mL/g | mix | El ácido sulfúrico concentrado forma el compuesto de intercalación y disuelve el oxidante; la mezcla 9:1 H2SO4/H3PO4 de la variante de Tour da un óxido más hidrófilo y más oxidado, con menos defectos de tipo agujero. El volumen de ácido por gramo de grafito fija la viscosidad y la homogeneidad del medio. Las proporciones suelen darse; la concentración del ácido, no siempre. | R1, R2, R4 |
| **Nitrato de sodio (presencia y masa por gramo de grafito)**<br/>`sodium_nitrate_ratio` | g/g | add | El NaNO3 del método original produce in situ ácido nítrico, que ayuda a la intercalación, pero libera gases tóxicos (NO2, N2O4) y deja iones; las variantes sin nitrato lo compensan con más KMnO4 o con H3PO4. Su presencia o ausencia distingue dos familias de protocolos y debe ser explícita. | R1, R2 |
| **Oxidante (naturaleza) y relación en masa oxidante/grafito**<br/>`oxidant_to_graphite_ratio` | g/g | add | La cantidad de KMnO4 (3 equivalentes en masa en el método original, 6 en la variante de Tour) fija el grado de oxidación hasta una meseta: por encima de unos 4 equivalentes, la relación C/O ya no cambia mucho. Menos oxidante deja un óxido parcialmente oxidado y grafito no exfoliable. La relación puede calcularse si se dan las masas. | R1, R2, R4 |
| **Adición del oxidante (por porciones, duración total de la adición)**<br/>`addition_rate` | g/min | add | El KMnO4 en H2SO4 concentrado forma Mn2O7, explosivo en contacto con materia orgánica o por encima de unos 55 °C: el oxidante se añade lentamente, en pequeñas porciones, para contener la exotermia. Una adición demasiado rápida es peligrosa y cambia además el grado de oxidación local. El modo («lentamente», «por porciones») se da a menudo; la duración total, menos. | R1, R3 |
| **Temperatura durante la adición del oxidante (baño de hielo, límite)**<br/>`temperature` | °C | add | El método original mantiene la mezcla por debajo de 20 °C durante la adición, por seguridad y para controlar la intercalación; superarlo acelera la oxidación de forma incontrolada. El baño de hielo se menciona a menudo; la temperatura límite, más raramente. | R1 |
| **Temperatura de oxidación**<br/>`temperature` | °C | react | La oxidación propiamente dicha se realiza hacia 35 °C (Hummers) o 50 °C (Tour); como la etapa lenta está controlada por la difusión del oxidante en las galerías, la temperatura gobierna el grado de oxidación alcanzado en un tiempo dado y la cantidad de defectos. Se indica a menudo. | R1, R2, R4 |
| **Duración de la oxidación**<br/>`duration` | h | react | La conversión del compuesto de intercalación en óxido de grafito avanza con el tiempo (30 min en el método original, 12 h en la variante de Tour); una duración demasiado corta deja un núcleo grafítico, y una más larga aumenta la oxidación y la fragmentación de las láminas. Casi siempre se indica. | R1, R2, R4 |
| **Dilución con agua (volumen, velocidad de adición, temperatura alcanzada, mantenimiento)**<br/>`dilution_procedure` | mL | add | La adición de agua al ácido concentrado es muy exotérmica (el método original sube hacia 98 °C y lo mantiene 15 min); es la etapa en la que el óxido de grafito «prístino» se hidroliza a óxido de grafeno (hidrólisis de los sulfatos covalentes) y en la que se pierde el orden entre láminas. Verter el agua sobre el ácido o el ácido sobre hielo da recorridos térmicos distintos. El volumen se da a menudo; la temperatura, raramente. | R1, R4, R2 |
| **Detención de la oxidación con H2O2 (concentración, volumen)**<br/>`quenching_agent` | mL | quench | El peróxido de hidrógeno reduce el permanganato y el MnO2 residuales a Mn²⁺ soluble (viraje a amarillo vivo); sin esta etapa, o con muy poco H2O2, quedan óxidos de manganeso en el producto que falsean análisis y propiedades. El volumen y la concentración (30 %, 3 %) se dan a menudo. | R1, R2 |
| **Lavados (HCl diluido, agua, etanol; número)**<br/>`wash_solvent` |  | wash | Un lavado con HCl diluido (5–10 %) retira los iones metálicos, en particular el manganeso, que el agua sola elimina mal porque el óxido de grafeno se hincha y gelifica; los lavados con agua retiran después el ácido. El manganeso y el azufre residuales cambian las propiedades electroquímicas y catalíticas comunicadas. | R2, R3 |
| **Criterio de fin de purificación (pH del sobrenadante, conductividad, ausencia de sulfato), duración de la diálisis**<br/>`wash_endpoint` |  | dialyze | La purificación hasta un pH próximo a la neutralidad o mediante diálisis de varios días retira el ácido y las sales; un óxido mal lavado sigue ácido, se agrega y contiene sulfatos que se descomponen al calentar. El criterio (pH del sobrenadante, ensayo con cloruro de bario) es más transferible que un número de lavados. | R3, R2 |
| **Exfoliación: potencia (y tipo) de sonicación**<br/>`power` | W | sonicate | La sonicación separa las láminas del óxido de grafito pero las fragmenta: el tamaño lateral de las láminas disminuye con la energía entregada. Baño o sonda, potencia y volumen cambian la energía recibida en un orden de magnitud; la potencia falta en la mayoría de los pasos de sonicación. | R3, R6 |
| **Exfoliación: duración de la sonicación**<br/>`duration` | min | sonicate | Junto con la potencia, la duración fija el grado de exfoliación y el tamaño de las láminas; una exfoliación incompleta deja partículas multicapa, y una sonicación prolongada reduce las láminas a fragmentos submicrométricos. Casi siempre se indica. | R6, R3 |
| **Reducción: reductor (hidrazina, NaBH4, ácido ascórbico, HI) o reducción térmica**<br/>`reducing_agent` |  | reduce | El reductor determina qué grupos oxigenados se eliminan, la relación C/O final, la incorporación de heteroátomos (nitrógeno con la hidrazina) y la conductividad; la reducción térmica en gas inerte actúa de otro modo (desprendimiento de CO y CO2, exfoliación). No aplicable si la ruta se detiene en el óxido de grafeno. | R5, R6 |
| **Reducción: relación reductor/óxido de grafeno**<br/>`mass_ratio_reducer_go` | g/g | reduce | La cantidad de reductor por masa de óxido fija el grado de reducción alcanzado en un tiempo dado; un defecto deja un óxido parcialmente reducido y un exceso puede introducir impurezas. Esta relación puede calcularse si se dan la concentración de la dispersión y la cantidad de reductor. | R6, R5 |
| **Reducción: temperatura**<br/>`temperature` | °C | reduce | La reducción con hidrazina se realiza hacia 80–100 °C y la reducción térmica de 200 a más de 1000 °C: la temperatura fija la relación C/O final y la restauración de la red sp². Para la reducción térmica hay que anotar también la atmósfera y la rampa. | R5, R6 |
| **Reducción: duración**<br/>`duration` | h | reduce | Para un reductor y una temperatura dados, la duración fija el grado de reducción alcanzado: la reducción con hidrazina a 100 °C requiere del orden de un día para alcanzar una relación C/O alta, y una parada antes deja un material intermedio, menos conductor. Se indica a menudo, a veces solo mediante un criterio visual (precipitado negro). | R6, R5 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Preoxidación o pretratamiento del grafito (K2S2O8/P2O5, expansión térmica)**<br/>`graphite_pretreatment` |  | mix | Una preoxidación o expansión previa abre las galerías y facilita la intercalación, lo que da un óxido más completamente oxidado y con menos grafito residual. Cuando se realiza, sus reactivos, temperatura y duración deben anotarse como un paso propio. | R3, R4 |
| **Agitación de la pasta de reacción**<br/>`stirring_speed` | rpm | react | La mezcla se convierte en una pasta espesa en la que el oxidante difunde mal; una agitación mecánica o magnética eficaz homogeneiza la oxidación y evita puntos calientes. La velocidad rara vez se da; al menos el agitador (mecánico, magnético) se indica a veces. | R2 |
| **Límite de exclusión de la membrana de diálisis**<br/>`dimension`<br/>*solo si: purificación por diálisis* | kDa | dialyze | El límite de la membrana decide qué pequeños fragmentos oxidados (restos de oxidación) se eliminan con las sales; estos restos adsorbidos modifican las propiedades ópticas y la reducción posterior. Se indica a menudo cuando se emplea diálisis. | R3 |
| **Centrifugación para eliminar las partículas no exfoliadas (velocidad, duración)**<br/>`centrifuge_speed` | rpm | centrifuge | Una centrifugación suave tras la exfoliación retira el óxido de grafito no exfoliado y el grafito residual; selecciona, por tanto, la población de láminas conservada. Debe distinguirse de las centrifugaciones de lavado, más fuertes. | R3 |
| **Concentración de la dispersión de óxido de grafeno**<br/>`mass_concentration` | mg/mL | sonicate | La concentración de la dispersión condiciona la exfoliación, la estabilidad coloidal y la reducción posterior (agregación más rápida en dispersión concentrada); se mide pesando un extracto seco. Permite además convertir volúmenes de dispersión en masas de óxido. | R6 |
| **Secado del óxido de grafeno (liofilización, vacío, estufa) y temperatura**<br/>`drying_mode` |  | dry | El óxido de grafeno es térmicamente inestable (pérdida de grupos oxigenados desde 150–200 °C) y se reapila al secarse: la liofilización da un polvo redispersable, el secado en estufa una película compacta menos dispersable, y un calentamiento excesivo lo reduce parcialmente. Modo y temperatura deben anotarse juntos. | R3, R5 |
| **Reducción: pH de la dispersión (adición de amoniaco)**<br/>`ph` |  | reduce | En la reducción química, las láminas pierden sus grupos cargados y se agregan; un pH básico (amoniaco) mantiene la repulsión electrostática y da una dispersión estable de óxido reducido. El pH cambia además la cinética de algunos reductores. | R5 |

## Resultados que registrar en el producto

- Rendimiento (masa de óxido de grafeno por masa de grafito) `yield` (%)

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Método original: grafito, NaNO3 y KMnO4 en H2SO4 concentrado, adición con refrigeración, oxidación hacia 35 °C, dilución, detención con H2O2. Base de los parámetros de oxidación.
- **R2**: Variante sin NaNO3, con 6 equivalentes de KMnO4 y una mezcla H2SO4/H3PO4 9:1: más material oxidado hidrófilo, sin gases tóxicos. En las páginas consultadas solo se ha visto el primer autor (artículo del grupo de J. M. Tour).
- **R3**: Revisión crítica de referencia: métodos de Brodie, Staudenmaier y Hummers, seguridad del Mn2O7, estructura, purificación y reducción del óxido de grafeno. Fondo de la plantilla; no se ha encontrado ningún manual en acceso abierto.
- **R4**: Tres etapas: compuesto de intercalación, óxido de grafito prístino (etapa lenta controlada por la difusión), hidrólisis al contacto con el agua; justifica el tamaño de las escamas, la duración, la temperatura y la etapa de dilución.
- **R5**: Revisión de las técnicas y mecanismos de reducción del óxido de grafeno (química, térmica, otras); fuente de los parámetros de reducción.
- **R6**: Exfoliación del óxido de grafito con ultrasonidos y reducción con hidrato de hidrazina; fuente para la exfoliación y la relación reductor/óxido. Copia del autor en línea.

</details>
