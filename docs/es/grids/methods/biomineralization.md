<!-- langues --><p align="center"><a href="../../../en/grids/methods/biomineralization.md">English</a> · <a href="../../../../grilles/methodes/biomineralization.md">Français</a> · <b>Español</b></p>

# Biomineralización y mineralización biomimética

`biomineralization` · [Volver a las plantillas de método](README.md)

> Un mineral se forma en condiciones cercanas a las de los seres vivos, con un organismo o una molécula que lo guía.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 8 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | T. Kokubo, H. Takadama, How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27(15), 2907–2915, 2006. | artículo fundacional | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | todavía no |
| R2 | ISO 23317:2025, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials, Organisation internationale de normalisation, 2025 (remplace ISO 23317:2014). | norma | [enlace](https://www.iso.org/standard/82119.html) | todavía no |
| R3 | F. Baino, S. Yamaguchi, The use of simulated body fluid (SBF) for assessing materials bioactivity in the context of tissue engineering: review and challenges, Biomimetics 5(4), 57, 2020. | revisión | [DOI](https://doi.org/10.3390/biomimetics5040057) | todavía no |
| R4 | P. Habibovic, F. Barrère, C. A. van Blitterswijk, K. de Groot, P. Layrolle, Biomimetic hydroxyapatite coating on metal implants, Journal of the American Ceramic Society 85(3), 517–522, 2002. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1111/j.1151-2916.2002.tb00126.x) | todavía no |
| R5 | M. J. Olszta, X. Cheng, S. S. Jee, R. Kumar, Y.-Y. Kim, M. J. Kaufman, E. P. Douglas, L. B. Gower, Bone structure and formation: a new perspective, Materials Science and Engineering R: Reports 58(3–5), 77–116, 2007. | revisión | [DOI](https://doi.org/10.1016/j.mser.2007.05.001) | todavía no |
| R6 | S. V. Dorozhkin, Calcium orthophosphates (CaPO4): occurrence and properties, Progress in Biomaterials 5, 9–70, 2016 (en ligne 2015). | revisión | [DOI](https://doi.org/10.1007/s40204-015-0045-z) | todavía no |

## Explicación

Formación de un mineral (apatita y otros fosfatos de calcio, carbonato de calcio, sílice, óxidos de hierro) en condiciones cercanas a las fisiológicas, bien por un sistema biológico (células, bacterias, enzimas, proteínas, matriz de colágeno), bien por una disolución metaestable que imita un fluido biológico (fluido corporal simulado, SBF) sobre un sustrato o un molde. La sobresaturación es baja y la nucleación heterogénea, guiada por la química de superficie del sustrato, por macromoléculas o por precursores amorfos; los productos son capas de apatita carbonatada, compuestos mineral-matriz y partículas de morfología controlada. Intervalo: 20–40 °C, pH 7–7,6, presión atmosférica, duraciones de unas horas a varias semanas.

**Lo que cubre la plantilla.** Incluido: recubrimiento biomimético de apatita por inmersión en un SBF (simple o concentrado), mineralización intra y extrafibrilar del colágeno (incluido el proceso de precursor líquido inducido por un polímero), precipitación de carbonato de calcio inducida por bacterias o enzimas (ureasa), mineralización en células o hidrogeles. Excluido: el ensayo de bioactividad por inmersión en un SBF de un material ya fabricado (técnica de medida SBF_immersion, no una síntesis), la precipitación de hidroxiapatita con una base a pH elevado (precipitation), la vía hidrotermal o sol-gel, la síntesis con un extracto vegetal reductor (green_synthesis).

**Pasos habituales**: `polish`, luego `etch`, luego `functionalize`, luego `dissolve`, luego `adjust_ph`, luego `add`, luego `transfer`, luego `age`, luego `wash`, luego `dry`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Disolución mineralizante (tipo de SBF o receta, concentraciones iónicas, orden de disolución)**<br/>`mineralizing_solution` | mmol/L | dissolve | Las recetas de SBF difieren (SBF «corregido» de Kokubo, SBF revisado, disoluciones sin tampón, medios de cultivo) en sus concentraciones de Ca²⁺, HPO4²⁻, HCO3⁻ y Mg²⁺, lo que cambia la sobresaturación respecto a la apatita y la velocidad de depósito; el orden de disolución de las sales y el ajuste del pH a 36,5 °C evitan una precipitación durante la preparación. Los artículos escriben a menudo «SBF preparado según Kokubo» sin decir qué versión. | R1, R2, R3 |
| **Factor de concentración de la disolución (1×, 1,5×, 5×, 10× SBF)**<br/>`solution_concentration_factor` |  | dissolve | Los recubrimientos biomiméticos rápidos usan disoluciones varias veces más concentradas que el plasma para depositar una capa en horas en vez de semanas: la fase depositada (apatita, fosfato octacálcico, fosfato amorfo), su cristalinidad y su adherencia cambian con este factor. Los procesos en dos etapas encadenan una disolución concentrada de siembra y después una disolución de crecimiento. | R4, R3 |
| **Tampón (Tris/HCl, HEPES, ninguno) y concentración**<br/>`buffer` | mmol/L | adjust_ph | El tampón mantiene el pH cerca de 7,4; el Tris compleja débilmente el calcio y su pKa depende mucho de la temperatura, el HEPES se comporta de otro modo, y una disolución sin tampón deriva por pérdida de CO2. Cambiar de tampón cambia el depósito. A menudo queda sobreentendido en la receta. | R3, R1 |
| **pH de la disolución (y temperatura a la que se ajusta)**<br/>`ph` |  | adjust_ph | La sobresaturación respecto a la apatita crece muy deprisa con el pH: unas décimas de unidad por encima de 7,4 bastan para provocar una precipitación homogénea en la disolución en vez de un depósito sobre el sustrato. El pH debe ajustarse a la temperatura de uso (36,5 °C para el SBF), algo que los artículos rara vez precisan. | R2, R3 |
| **Sustrato o molde (metal, vidrio bioactivo, polímero, colágeno, hidrogel, células)**<br/>`substrate` |  | transfer | La nucleación heterogénea depende de los grupos superficiales (Ti–OH, Si–OH, carboxilatos, fosfatos) y de la carga: sin un grupo funcional adecuado, un metal o un polímero no se recubre en disolución diluida. En un molde orgánico (fibrillas de colágeno), su naturaleza, su densidad y su estado de reticulación condicionan la mineralización intrafibrilar. | R1, R5, R4 |
| **Pretratamiento del sustrato (pulido, decapado, tratamiento alcalino y térmico, funcionalización)**<br/>`substrate_cleaning` |  | etch | El tratamiento del titanio con NaOH concentrado seguido de calentamiento, o una funcionalización con grupos carboxilo o fosfato, crea los sitios que desencadenan la nucleación de la apatita; sin este pretratamiento, el mismo sustrato queda desnudo en el mismo SBF. Las concentraciones, temperaturas y duraciones de estos tratamientos deben registrarse como un paso propio. | R1, R4 |
| **Temperatura de inmersión o de incubación**<br/>`temperature` | °C | age | La solubilidad de los fosfatos de calcio disminuye al subir la temperatura, por lo que la sobresaturación aumenta; el SBF se define a 36,5 °C, y una inmersión a 37 °C en lugar de a temperatura ambiente cambia la velocidad de depósito. Hay que precisar las estufas y los baños. | R2, R1 |
| **Relación entre volumen de disolución y superficie de la muestra**<br/>`solution_volume_to_area` | mL/mm² | transfer | Una pequeña cantidad de disolución se agota en iones y su pH deriva, sobre todo en contacto con materiales que liberan iones; la norma y las recomendaciones de Kokubo fijan el volumen en función de la superficie (Vs = Sa/10, con Vs en mL y Sa en mm²). Los materiales porosos o en polvo, de gran superficie, quedan fuera del ámbito de esta regla. El volumen se indica a menudo; la superficie, rara vez. | R2, R1, R3 |
| **Duración de la inmersión o de la incubación**<br/>`duration` | j | age | La capa pasa por un periodo de inducción, una nucleación y después un crecimiento que la engrosa; unas horas en disolución concentrada, de una a cuatro semanas en SBF simple. La fase y la cristalinidad evolucionan con la duración (fosfato amorfo y luego apatita). Siempre se indica. | R1, R4 |
| **Renovación de la disolución (frecuencia) o circulación**<br/>`solution_renewal` | h | age | Renovar la disolución cada 24 a 48 h compensa el agotamiento de calcio y fosfato y la deriva del pH; una circulación continua (régimen dinámico) se acerca a las condiciones in vivo y cambia la capa formada. Sin esta información, una inmersión de dos semanas no es reproducible. A menudo se omite. | R3, R1 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Aditivo de control (poliaspartato, proteínas no colágenas, citrato, Mg²⁺) y concentración**<br/>`growth_modifier` |  | dissolve | Un polielectrolito ácido (poliaspartato) estabiliza un precursor amorfo líquido que se infiltra en las fibrillas de colágeno antes de cristalizar: es lo que permite la mineralización intrafibrilar; el Mg²⁺ y el citrato inhiben u orientan la cristalización. Esencial cuando está presente, con su masa molar y su concentración. | R5, R6 |
| **Agente biológico (cepa bacteriana, línea celular, enzima: naturaleza, concentración, medio de cultivo)**<br/>`biological_agent` |  | add | Cuando la mineralización la induce un organismo o una enzima (bacteria ureolítica, osteoblastos, ureasa), la cepa o la línea, la densidad celular o la actividad enzimática y el medio fijan la velocidad de producción de los iones y el lugar de depósito. No aplicable para un SBF solo; esencial en una vía biológica. | R6, R5 |
| **Régimen hidrodinámico (estático, agitado, en flujo)**<br/>`stirring_speed` | rpm | age | En estático, los precipitados formados en la disolución se depositan sobre la cara superior de la muestra y pueden confundirse con una capa formada por nucleación superficial; una agitación o un flujo homogeneizan la disolución. Hay que anotar la posición de la muestra (vertical, cara hacia abajo) y el régimen. | R3 |
| **Recipiente (polietileno, poliestireno, vidrio) y cierre**<br/>`reactor_type` |  | age | El vidrio libera silicato y ofrece sitios de nucleación que consumen los iones de la disolución; las recomendaciones aconsejan recipientes de plástico cerrados para limitar además el intercambio de CO2 con el aire. Rara vez se precisa. | R1, R2 |
| **Atmósfera de incubación (aire, 5 % de CO2, frasco cerrado)**<br/>`atmosphere` |  | age | El sistema carbonato-bicarbonato de la disolución se equilibra con el CO2 de la atmósfera: un frasco abierto pierde CO2 y sube de pH, un incubador con 5 % de CO2 lo estabiliza. La atmósfera condiciona por tanto la carbonatación de la apatita y la deriva del pH. A menudo implícito. | R3 |
| **Seguimiento de la disolución (pH, concentraciones de Ca y P durante la inmersión)**<br/>`solution_monitoring` |  | age | El seguimiento del pH y de las concentraciones de calcio y fosfato muestra si la disolución se ha agotado o ha precipitado en su seno, lo que distingue un verdadero crecimiento superficial de un depósito de precipitados. Forma parte de los controles recomendados para interpretar una capa. | R3, R2 |
| **Aclarado tras la retirada (agua desionizada, suave)**<br/>`wash_solvent` |  | wash | Un aclarado suave con agua desionizada retira las sales de la disolución sin arrancar una capa todavía poco adherente; un aclarado enérgico o con etanol cambia la masa y el espesor medidos. A menudo se menciona sin detalle. | R2 |
| **Temperatura de secado**<br/>`temperature` | °C | dry | Los fosfatos de calcio hidratados (fosfato octacálcico, brushita) y el fosfato amorfo se transforman o se deshidratan al secar en caliente; un secado a temperatura ambiente o en desecador conserva la fase formada. Los compuestos orgánicos requieren a menudo liofilización. | R6 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Artículo de referencia sobre el SBF: composición, preparación, relación volumen/superficie, correlación entre la formación de apatita in vitro y la bioactividad in vivo; base de la disolución mineralizante y de las condiciones de inmersión. Su alcance predictivo se discute (Bohner et al.).
- **R2**: Norma de preparación del SBF y del ensayo de formación de apatita en materiales masivos; excluye los materiales porosos y particulados. Solo se han visto las fichas de catálogo.
- **R3**: Revisión en acceso abierto de las formulaciones de SBF y de los parámetros del ensayo (formulación, circulación, renovación, geometría, tampón) y de sus efectos; fuente principal de los parámetros de disolución y de régimen.
- **R4**: Recubrimiento biomimético en dos etapas (disolución sobresaturada de siembra y después de crecimiento) sobre titanio y tántalo porosos; fuente para el factor de concentración y el sustrato. Copia en un repositorio institucional.
- **R5**: Revisión de la mineralización del colágeno y del proceso de precursor líquido inducido por un polímero (PILP): papel del molde y de los aditivos polianiónicos en la mineralización intrafibrilar.
- **R6**: Revisión en acceso abierto sobre los fosfatos de calcio (fases, solubilidades, estabilidad, biomineralización); fuente para las fases hidratadas y los aditivos.

</details>
