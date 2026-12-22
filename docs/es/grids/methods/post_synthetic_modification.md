<!-- langues --><p align="center"><a href="../../../en/grids/methods/post_synthetic_modification.md">English</a> · <a href="../../../../grilles/methodes/post_synthetic_modification.md">Français</a> · <b>Español</b></p>

# Modificación postsintética (MOF, zeolitas, sílices, superficies: injerto, funcionalización, intercambio de ligando o de metal)

`post_synthetic_modification` · [Volver a las plantillas de método](README.md)

> La química de un material poroso (MOF, sílice) se modifica después de su síntesis, sin romper su armazón.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 6 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Cohen S. M., Postsynthetic methods for the functionalization of metal-organic frameworks, Chemical Reviews 112(2), 970-1000, 2012. | revisión | [DOI](https://doi.org/10.1021/cr200179u) | todavía no |
| R2 | Tanabe K. K., Cohen S. M., Postsynthetic modification of metal-organic frameworks - a progress report, Chemical Society Reviews 40, 498-519, 2011. | revisión | [DOI](https://doi.org/10.1039/C0CS00031K) | todavía no |
| R3 | Kim M., Cahill J. F., Fei H., Prather K. A., Cohen S. M., Postsynthetic ligand and cation exchange in robust metal-organic frameworks, Journal of the American Chemical Society 134(43), 18082-18088, 2012. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ja3079219) | todavía no |
| R4 | Kim M., Cahill J. F., Su Y., Prather K. A., Cohen S. M., Postsynthetic ligand exchange as a route to functionalization of 'inert' metal-organic frameworks, Chemical Science 3(1), 126-130, 2012. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/c1sc00394a) | todavía no |
| R5 | Fei H., Cahill J. F., Prather K. A., Cohen S. M., Tandem postsynthetic metal ion and ligand exchange in zeolitic imidazolate frameworks, Inorganic Chemistry 52(7), 4011-4016, 2013. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/ic400048g) | todavía no |
| R6 | Brozek C. K., Dincă M., Cation exchange at the secondary building units of metal-organic frameworks, Chemical Society Reviews, 2014. | revisión | sin enlace | todavía no |
| R7 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | revisión | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | todavía no |

## Explicación

Un material ya sintetizado y en general activado se hace reaccionar, casi siempre en suspensión en un disolvente, con un reactivo que modifica su química conservando su armazón: reacción covalente sobre un grupo del ligando (amina de un MOF con un anhídrido o un isocianato), coordinación de una molécula a un sitio metálico abierto, intercambio de ligandos o de cationes de los nodos (MOF, ZIF), injerto de organosilanos sobre una sílice, desaluminación o desilicación de una zeolita. El avance, la conservación de la cristalinidad y de la porosidad, y la eliminación de los reactivos no consumidos definen el producto. Para los MOF, esta ruta da acceso a materiales que no se saben preparar directamente (UiO-66 con titanio, ZIF con manganeso).

**Qué abarca la plantilla.** Incluido: PSM covalente y dativa de MOF y COF, intercambio postsintético de ligandos (incluido el asistido por disolvente, SALE), intercambio de metal en los nodos, funcionalización de los nodos en disolución, injerto de silanos o aminas sobre sílices y óxidos, intercambio de ligandos superficiales de nanopartículas, desaluminación y desilicación de zeolitas con ácido, base o vapor, dopado postsintético por vía líquida. Excluido: el intercambio de los cationes compensadores de una zeolita o de una arcilla (ion_exchange); la impregnación de una fase activa sobre un soporte (impregnation); el depósito ALD en un MOF (atomic_layer_deposition); los tratamientos puramente térmicos (thermal_treatment) o por plasma (plasma_synthesis); la carbonización de un MOF (pyrolysis_carbonization). La activación de un MOF sin modificación química corresponde a una etapa activate de la ruta de síntesis.

**Etapas habituales**: `activate`, después `disperse`, después `functionalize`, después `ion_exchange_step`, después `react`, después `filter`, después `centrifuge`, después `wash`, después `dry`, después `collect`.

## Parámetros

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Material de partida: identidad, lote, tamaño de los cristales, defectos, estado (solvatado o activado)**<br/>`parent_material` |  | functionalize | El avance de una PSM depende del acceso del reactivo al interior de los cristales (tamaño de los cristales y de las ventanas) y de la densidad de grupos reactivos o de defectos (ligandos ausentes de UiO-66); una misma receta aplicada a cristales de 100 nm o de 10 µm da una modificación homogénea o limitada a la superficie. El lote de partida debe caracterizarse antes de la modificación para que los cambios puedan atribuirse a la PSM. | R1, R2 |
| **Preparación del material de partida antes de la modificación: intercambio de disolvente, activación térmica o al vacío**<br/>`parent_activation` |  | activate | El intercambio del disolvente de síntesis (DMF) por un disolvente volátil y la posterior activación liberan los poros y, para la PSM dativa, los sitios metálicos abiertos; un material de partida aún lleno de DMF o de agua coordinada reacciona poco o mal. Las condiciones de activación (temperatura, vacío, duración) deben ser compatibles con la estabilidad del armazón. | R1, R2 |
| **Reactivo de modificación: naturaleza (anhídrido, isocianato, silano, nuevo ligando, sal metálica, ácido o base), pureza, aditivos (base, catalizador de acoplamiento)**<br/>`modifying_reagent` |  | functionalize | El reactivo define la nueva función y la reacción implicada; su tamaño debe ser compatible con las ventanas del material de partida, o de lo contrario solo se modifica la superficie. Los aditivos (trietilamina, agentes de acoplamiento) pueden atacar el armazón. En la desaluminación o la desilicación, el ácido o la base y su concentración determinan la magnitud de la extracción. | R1, R2, R7 |
| **Cantidad de reactivo por sitio reactivo (equivalentes por grupo funcional, por ligando o por metal)**<br/>`molar_ratio` | equivalentes | functionalize | El avance de la PSM covalente y el grado de intercambio de ligando o de metal dependen del exceso de reactivo por sitio; un exceso moderado da una modificación parcial y materiales mixtos, un gran exceso una conversión más completa. Los artículos suelen dar una masa de reactivo sin referirla al número de sitios, lo que impide recalcular. | R1, R3 |
| **Disolvente de la modificación**<br/>`solvent` |  | functionalize | El disolvente condiciona la estabilidad del armazón durante la reacción, la solubilidad del reactivo y, para el intercambio de ligando en UiO-66, la propia existencia del intercambio: se ha demostrado que depende del disolvente. Para el injerto de silanos, un disolvente anhidro (tolueno seco) evita la policondensación en fase líquida; en agua, el silano forma multicapas. El disolvente del intercambio de metal en los nodos determina también la solvatación de los cationes. | R4, R6, R1 |
| **Temperatura de la modificación**<br/>`temperature` | °C | functionalize | La temperatura acelera la reacción y la difusión, pero puede degradar el armazón o provocar una disolución-recristalización en lugar de un intercambio; el intercambio de ligando o de metal en los MOF llamados inertes suele hacerse a temperatura moderada, desde la ambiente hasta menos de 100 °C, y la inercia cinética de los iones (Cr(III)) puede impedirlo. Falta en todas las etapas de funcionalización de las extracciones v2. | R3, R5, R1 |
| **Duración de la modificación**<br/>`duration` | h | functionalize | El avance crece con la duración hasta una meseta fijada por la accesibilidad de los sitios; el intercambio de ligando o de metal puede requerir días. Una duración demasiado larga en un disolvente agresivo inicia la degradación. La duración permite comparar las tasas de conversión publicadas. | R3, R5 |
| **Sal metálica del intercambio en los nodos (naturaleza, contraión, concentración)**<br/>`metal_salt` | mol/L | ion_exchange_step | En el intercambio de metal en las unidades de construcción secundarias de un MOF, la naturaleza de la sal, la concentración y el disolvente determinan la termodinámica y el grado de intercambio; algunos iones inertes no se intercambian, otros cambian de estado de oxidación. Este intercambio permite introducir metales inaccesibles por síntesis directa, como Ti(IV) en UiO-66 o Mn(II) en los ZIF. | R6, R3, R5 |
| **Lavado tras la modificación (disolventes, número de lavados, extracción Soxhlet)**<br/>`wash_solvent` |  | wash | El reactivo no consumido, los ligandos desplazados y los subproductos permanecen en los poros si no se extraen; falsean la tasa de conversión medida, la superficie específica y las prestaciones. Deben indicarse el número de lavados y el disolvente, y es deseable una comprobación (RMN tras digestión, ausencia del reactivo). | R1, R2 |
| **Temperatura de activación tras la modificación**<br/>`temperature` | °C | activate | Los grupos injertados suelen ser menos estables térmicamente que el armazón; la temperatura de activación final debe eliminar el disolvente sin descomponer la función introducida ni hundir la porosidad. Condiciona la superficie específica y la capacidad de adsorción medidas. | R2, R1 |

### Recomendados (6)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Concentración del reactivo en la disolución de modificación**<br/>`molar_concentration` | mol/L | functionalize | La concentración determina la velocidad de reacción y la fuerza motriz de difusión en los poros; en el intercambio de ligando, una disolución concentrada del nuevo ligando desplaza el equilibrio. En los tratamientos ácidos o básicos de zeolitas, la concentración determina la cantidad de aluminio o de silicio extraída del armazón. | R4, R7 |
| **Relación volumen de disolución / masa de sólido**<br/>`liquid_solid_ratio` | mL/g | functionalize | La relación líquido/sólido, junto con la concentración, determina el número de equivalentes realmente disponibles y la cantidad de materia extraída en los tratamientos ácidos o básicos de zeolitas; es necesaria para cambiar de escala. | R7 |
| **Atmósfera de la modificación (aire, gas inerte, condiciones anhidras)**<br/>`atmosphere` |  | functionalize | Los cationes entrantes de bajo estado de oxidación (Cu+, Sn2+) y los nanocristales de calcogenuros se oxidan al aire; el intercambio suele hacerse en gas inerte. No es pertinente para el intercambio acuoso de zeolitas, cosa que el artículo puede simplemente decir. | R1 |
| **Agitación durante la modificación (estática, agitación magnética, rotación) y velocidad**<br/>`stirring_speed` | rpm | functionalize | La agitación magnética muele los cristales y puede reducir su tamaño o su cristalinidad; muchos protocolos de PSM de MOF se realizan en estático. El intercambio puede producirse también entre dos sólidos puestos en contacto, sin disolución de ligando libre. Debe indicarse el modo de contacto. | R3 |
| **Número de ciclos de modificación con disolución fresca**<br/>`repetitions` | ciclos | functionalize | En el intercambio de ligando o de metal y en algunas funcionalizaciones, renovar la disolución desplaza el equilibrio y aumenta el grado de modificación; varios intercambios sucesivos (metal y después ligando) permiten modificar los dos constituyentes de un ZIF. | R5 |
| **Condiciones de activación tras la modificación (vacío, flujo de gas, duración)**<br/>`atmosphere` |  | activate | La activación al vacío dinámico o bajo flujo de gas, y su duración, determinan la cantidad de disolvente residual; una activación incompleta subestima la superficie y la capacidad. Debe indicarse junto con la temperatura. | R2 |

## Resultados que registrar en el producto

- Grado de modificación medido (fracción de ligandos convertidos o intercambiados, relación de metales) y método `conversion_degree` (%)

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Revisión de fondo de los métodos postsintéticos en MOF: modificaciones covalentes, dativas, intercambios, condiciones de reacción y caracterización del avance.
- **R2**: Revisión tutorial de la PSM de MOF: definición (modificación heterogénea de la red), efectos sobre la adsorción de gases, la catálisis, la bioactividad y la robustez.
- **R3**: Muestra el intercambio de ligando y de metal en MOF llamados inertes (MIL-53, MIL-68, ZIF, UiO-66, incluido el análogo de Ti(IV)), entre sólidos en contacto, la ausencia de intercambio con MIL-101(Cr) atribuida a la inercia del Cr(III), y experimentos que descartan la disolución-recristalización.
- **R4**: Muestra que el intercambio de ligandos en UiO-66 depende del disolvente y permite obtener MOF funcionalizados difíciles de preparar por vía solvotermal.
- **R5**: Intercambio de Mn(II) en ZIF-71 y ZIF-8 a temperatura ambiente y después intercambio sucesivo del metal y del ligando; caracterización de la composición por EDX, espectrometría de masas de partícula individual, XRF y superficie BET.
- **R6**: Revisión del intercambio de cationes en los nodos de los MOF (termodinámica, papel del disolvente, cambios de estado de oxidación). Referencia tomada de una lista de OSTI; DOI y páginas no mostrados.
- **R7**: Enumera las modificaciones postsintéticas de las zeolitas (desilicación, funcionalización superficial, tratamiento con vapor, calcinación, intercambio iónico); referencia de fondo para la parte de zeolitas, sin un protocolo detallado de desilicación.

</details>
