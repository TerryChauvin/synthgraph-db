<!-- langues --><p align="center"><a href="../../../en/grids/methods/solid_state_reaction.md">English</a> · <a href="../../../../grilles/methodes/solid_state_reaction.md">Français</a> · <b>Español</b></p>

# Reacción en estado sólido (vía cerámica)

`solid_state_reaction` · [Volver a las plantillas de método](README.md)

> Unos polvos pesados, mezclados y prensados reaccionan a alta temperatura (vía cerámica).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 8 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2.ª edición, Wiley, 2014. | libro de referencia | sin enlace | todavía no |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2.ª edición, CRC Press, 2003. | libro de referencia | [DOI](https://doi.org/10.1201/9781315274126) | todavía no |
| R3 | Miura A., Bartel C. J., Goto Y., Mizuguchi Y., Moriyoshi C., Kuroiwa Y., Wang Y., Yaguchi T., Shirai M., Nagao M., Rosero-Navarro N. C., Tadanaga K., Ceder G., Sun W., Observing and modeling the sequential pairwise reactions that drive solid-state ceramic synthesis, Advanced Materials 33 (2021) e2100312. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1002/adma.202100312) | todavía no |
| R4 | Bianchini M., Wang J., Clément R. J., Ouyang B., Xiao P., Kitchaev D., Shi T., Zhang Y., Wang Y., Kim H., Zhang M., Bai J., Wang F., Sun W., Ceder G., The interplay between thermodynamics and kinetics in the solid-state synthesis of layered oxides, Nature Materials 19 (2020) 1088–1095. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1038/s41563-020-0688-6) | todavía no |
| R5 | Liu K. et al., Excess lithium salt functions more than compensating for lithium loss when synthesizing Li6.5La3Ta0.5Zr1.5O12 in alumina crucible, Journal of Power Sources 260 (2014) 109–114. | artículo sobre el efecto de un parámetro | [enlace](https://www.sciencedirect.com/science/article/abs/pii/S0378775314002584) | todavía no |
| R6 | Badami P., Smetaczek S., Limbeck A., Rettenwander D. et al., Facile synthesis of Al-stabilized lithium garnets by a solution-combustion technique for all solid-state batteries, Materials Advances 2 (2021) 5181–5188. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/D1MA00393C) | todavía no |
| R7 | Ionic conductivity and air stability of Al-doped Li7La3Zr2O12 sintered in alumina and Pt crucibles, ACS Applied Materials & Interfaces 8 (2016) 5335 y siguientes. | artículo sobre el efecto de un parámetro | [enlace](https://pubs.acs.org/aamick/article/8/8/5335/768547/Ionic-Conductivity-and-Air-Stability-of-Al-Doped) | todavía no |

## Explicación

Precursores en polvo (óxidos, carbonatos, hidróxidos, nitratos, peróxidos) pesados en proporciones estequiométricas se mezclan íntimamente, a menudo se prensan y después se calientan a alta temperatura (normalmente 700–1500 °C) para reaccionar por difusión en las interfaces entre granos. La reacción pasa por una sucesión de intermedios formados entre pares de precursores; es lenta y a menudo exige varios ciclos de calentamiento y molienda. Da óxidos complejos policristalinos (perovskitas, espinelas, granates, óxidos laminares para baterías, luminóforos).

**Qué abarca la plantilla.** Incluido: mezcla de polvos (mortero, molino de bolas en seco o en húmedo, simple homogeneización), empastillado, calcinaciones y recalcinaciones con moliendas intermedias, reacción bajo gas controlado, exceso deliberado de un elemento volátil. Excluido o a combinar: una molienda energética que hace reaccionar los polvos en frío corresponde a mechanochemical; una mezcla preparada en disolución (citrato, coprecipitación) y después calcinada corresponde a la ruta en disolución correspondiente; la densificación de una pastilla (sinterización, prensado en caliente) se describe con la plantilla thermal_treatment, a combinar. Los ajustes comunes a cualquier tratamiento térmico (medida de temperatura, tipo de horno) están en thermal_treatment; aquí se conservan los que determinan la reacción.

**Etapas habituales**: `dry`, después `grind`, después `ball_mill`, después `mix`, después `press`, después `calcine`, después `cool`, después `sinter`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Naturaleza de los precursores (óxido, carbonato, hidróxido, peróxido, nitrato; polimorfo)**<br/>`precursor_identity` |  | mix | La elección del precursor cambia el camino de reacción, no solo la velocidad: Miura et al. muestran que al sustituir BaCO3 por BaO2 la síntesis de YBa2Cu3O6+x pasa por un eutéctico a baja temperatura y se completa en 30 min en lugar de más de 12 h. Un carbonato debe descomponerse antes de reaccionar, lo que retrasa la reacción y desprende CO2. El precursor exacto es indispensable, con su polimorfo en el caso de los óxidos (anatasa o rutilo, γ- o α-Al2O3). | R3, R4, R1 |
| **Pretratamiento de los precursores antes de pesar (secado, descarbonatación: por ejemplo, La2O3 a 900–1000 °C)**<br/>`precursor_pretreatment` |  | dry | Varios óxidos (La2O3, Nd2O3, MgO, CaO) captan agua y CO2 del aire y pesan más que su óxido: sin calcinación previa, la estequiometría pesada es errónea en varios por ciento. Los carbonatos y nitratos hidratados también deben secarse. Los artículos sobre granates LLZO precalientan sistemáticamente el La2O3; muchos otros lo omiten, lo que explica fases secundarias. | R1, R6 |
| **Exceso deliberado de un elemento volátil (Li, Na, K, Bi, Pb…) en porcentaje de la estequiometría**<br/>`volatile_excess` | % | mix | Los óxidos de litio, sodio, bismuto o plomo se volatilizan a alta temperatura; habitualmente se añade un exceso del 5 al 15 % para compensar. Liu et al. muestran que, para un granate Li6,5La3Ta0,5Zr1,5O12 en crisol de alúmina, el exceso de sal de litio hace más que compensar la pérdida: reacciona con el crisol y hace difundir aluminio en el producto. El exceso debe cuantificarse y referirse a un elemento concreto. | R5, R6 |
| **Modo de mezcla (mortero, molino de bolas en seco o en húmedo, mezclador) y líquido de molienda**<br/>`mixing_method` |  | ball_mill | La homogeneidad de la mezcla fija las distancias de difusión y, por tanto, la temperatura y el número de ciclos necesarios: una molienda húmeda de varias horas en isopropanol o etanol da una mezcla mucho más íntima que una molienda manual de 15 min. El líquido puede disolver un precursor (LiOH en agua) y hacer que segregue al secar. Los ajustes detallados del molino siguen la plantilla mechanochemical cuando la molienda es energética. | R1, R2, R6 |
| **Crisol o navecilla (alúmina, platino, MgO, circona, oro) y contacto con el polvo**<br/>`crucible_material` |  | calcine | A alta temperatura, el crisol reacciona con ciertos polvos: la alúmina aporta aluminio a los compuestos de litio (el dopado con Al del LLZO fue al principio un accidente de crisol), el platino se alea con los metales reducidos, la sílice reacciona con los alcalinos. Los granates calcinados en crisol de platino o de alúmina no tienen la misma densidad ni la misma conductividad. El crisol a menudo se omite o se reduce a «crucible». | R5, R6, R7 |
| **Temperatura de calcinación (reacción)**<br/>`temperature` | °C | calcine | La temperatura fija la velocidad de difusión (ley de Arrhenius) y la fase termodinámicamente estable; unas decenas de grados separan a menudo una fase pura de una mezcla, o un polimorfo de otro (LLZO tetragonal hacia 700–900 °C, cúbico por encima de 1000 °C con Al). Debe indicarse para cada meseta y cada ciclo. | R1, R4, R6 |
| **Duración de la meseta de cada calcinación**<br/>`duration` | h | calcine | La conversión progresa con la raíz cuadrada del tiempo en los modelos difusionales; los intermedios fuera del equilibrio pueden persistir horas. Bianchini et al. observan fases metaestables formadas en unos minutos antes de la fase P2 de equilibrio: una duración demasiado corta congela un intermedio. Se necesita la duración de cada ciclo. | R4, R1 |
| **Atmósfera (aire estático, O2, N2, Ar, gas reductor) y renovación**<br/>`atmosphere` |  | calcine | La atmósfera determina el estado de oxidación (Ni3+ del LiNiO2 en O2, Fe2+ del LiFePO4 en inerte o reductor), la estequiometría de oxígeno (YBCO) y la eliminación del CO2 procedente de los carbonatos. Un «aire» estático en un horno cerrado no es un flujo de aire. La atmósfera queda implícita en muchos artículos, lo que basta para impedir la reproducción de los óxidos de valencia mixta. | R1, R3 |
| **Enfriamiento (en el horno, velocidad controlada, temple al aire o en agua)**<br/>`cooling` | °C/min | cool | Un temple congela la fase y el desorden de alta temperatura; un enfriamiento lento deja que los cationes se ordenen, que se recupere el oxígeno (YBCO) o que se forme una fase de baja temperatura. El modo de enfriamiento cambia, pues, la fase y las propiedades, aunque a menudo se omite («cooled to room temperature»). | R1, R2 |
| **Número de ciclos de calcinación y molienda intermedia**<br/>`repetitions` |  | grind | La capa de producto formada entre los granos ralentiza la difusión; la molienda intermedia renueva las interfaces y homogeneiza. Son corrientes dos o tres ciclos; se necesitan el número y las condiciones de cada ciclo (temperatura, duración, molienda), que a menudo se condensan en «with intermediate grindings». | R1, R2 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Pureza y proveedor de los precursores**<br/>`reagent_purity` | % | mix | A alta temperatura, impurezas de unos cientos de ppm (Si, Na, Fe) actúan como dopantes, fundentes o auxiliares de sinterización y modifican las fases y las conductividades; para los luminóforos y los electrolitos sólidos suele ser necesaria una pureza del 99,9 % o superior. La pureza suele indicarse en la sección de Materiales, pero no siempre para cada precursor. | R1, R2 |
| **Granulometría o superficie específica de los polvos de partida**<br/>`precursor_particle_size` | µm | mix | La reacción está limitada por la difusión en distancias del orden del tamaño de los granos: los polvos submicrométricos reaccionan a menor temperatura y en menos ciclos que los de 10 µm. West y Rahaman lo presentan como un factor de primer orden. Rara vez se indica más allá de la referencia del proveedor. | R1, R2 |
| **Duración de la mezcla o de la molienda**<br/>`duration` | h | ball_mill | La duración condiciona la homogeneidad y la reducción del tamaño de grano, y por tanto la reactividad; una molienda demasiado larga contamina por desgaste de las bolas. A menudo se indica para el molino, casi nunca para el mortero. | R2 |
| **Empastillado antes de la reacción: presión y dimensiones de la pastilla**<br/>`pressure` | MPa | press | Prensar el polvo multiplica los contactos entre granos y acelera la reacción; la pastilla limita además la superficie expuesta, y por tanto la pérdida de elementos volátiles. La presión suele darse en toneladas sin el diámetro de la matriz, lo que impide convertirla a MPa. | R1, R2 |
| **Tapa, polvo madre de sacrificio o envoltura alrededor de la muestra**<br/>`crucible_cover` |  | calcine | Cubrir la muestra o enterrarla en un polvo de la misma composición crea una atmósfera saturada en la especie volátil y limita las pérdidas de litio o de bismuto; Badami et al. cubren sus pastillas de LLZO con polvo madre en un crisol de MgO tapado. Esta precaución cambia la composición final y a menudo se menciona de pasada, sin cantidades. | R6, R5 |
| **Velocidad de calentamiento**<br/>`heating_rate` | °C/min | calcine | La rampa decide qué intermedios se forman primero y cuánto tiempo viven; regula además la velocidad de descarbonatación y de salida del agua, y por tanto la porosidad y el agrietamiento de las pastillas. Bianchini et al. y Miura et al. siguen por difracción in situ estas secuencias dependientes del calentamiento. A menudo se omite. | R4, R3 |
| **Caudal del gas de arrastre**<br/>`gas_flow` | mL/min | calcine | El caudal evacúa el CO2 y el agua desprendidos y renueva el oxígeno; un caudal bajo deja una presión parcial de CO2 que ralentiza la descarbonatación y favorece carbonatos residuales (Li2CO3 en la superficie de los óxidos de litio). Rara vez se cuantifica. | R1 |
| **Masa de polvo por lote y altura del lecho en el crisol**<br/>`mass` | g | calcine | Un lecho grueso intercambia mal con el gas (CO2 que permanece, oxígeno que falta) y pierde menos elementos volátiles que un lecho delgado; el resultado puede, por tanto, cambiar con la escala. La masa es útil para transferir una receta y rara vez se indica. | R1 |

## Resultados que registrar en el producto

- Pérdida de masa durante la reacción y masa final `yield` (%)

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Manual de referencia de química del estado sólido: método cerámico, factores de reactividad (superficie de contacto, difusión, tamaño de grano, número de moliendas), atmósfera y recipientes. Referencia tomada de la bibliografía de Miura et al. (2021); página de la editorial no consultada, ISBN y DOI no registrados.
- **R2**: Obra de referencia sobre la preparación de polvos cerámicos, su mezcla, conformado y sinterización; se usa para la mezcla, el empastillado, el enfriamiento y los ciclos.
- **R3**: Muestra por difracción in situ que la reacción avanza por pares de interfaces y que la elección del precursor (BaO2 en lugar de BaCO3) cambia el camino y reduce la síntesis de YBCO de más de 12 h a 30 min.
- **R4**: Sigue por difracción de sincrotrón in situ la formación de NaxCoO2 y NaxMnO2: intermedios metaestables O3, O3', P3 formados en minutos antes de la fase P2 de equilibrio; orienta la elección de precursores, temperaturas y duraciones. Versión de autor en acceso abierto en eScholarship.
- **R5**: Muestra que el exceso de sal de litio reacciona con el crisol de alúmina y hace difundir Al3+ en el granate, además de compensar la volatilización. Lista completa de autores y DOI no registrados.
- **R6**: Artículo en acceso abierto que documenta precauciones típicas: 10 % de exceso de litio, pastillas cubiertas con polvo madre en un crisol de MgO tapado, meseta a 950 °C para eliminar LiOH y Li2CO3; tabla comparativa de condiciones de rutas en estado sólido (molienda, temperaturas, crisoles).
- **R7**: Compara pastillas de LLZO sinterizadas en crisol de platino y de alúmina: densidad relativa (≈ 96 % en platino), conductividad iónica y estabilidad al aire distintas. Autores no registrados en la página consultada: por completar.

</details>
