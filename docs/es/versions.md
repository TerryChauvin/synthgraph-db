<!-- langues --><p align="center"><a href="../en/versions.md">English</a> · <a href="../versions.md">Français</a> · <b>Español</b></p>

# Las versiones en detalle

[← Inicio](../../README.es.md)

| | V1 | V2 | V2.1 |
|---|---|---|---|
| **Cita verificada para cada valor** | sí | sí | sí |
| **[Vocabulario común](grids/common_parameters.md)** | no | sí | sí |
| **[Plantillas de parámetros esenciales de síntesis](grids/methods/README.md)** | no | **creadas** | sí |
| **[Reglas del proyecto y reglas del grafo](rules.md)** | no redactadas | **creadas** | sí |
| **[Plantillas de medida de las propiedades](grids/measurements/README.md)** | no | no | **añadidas** |

## V1: probar cada valor

**El problema de partida.** Las recetas solo existían en prosa, y un valor extraído por una IA no vale nada sin prueba.

**Lo que aporta**
- una cita verificada por el código para cada valor;
- rutas base y sus variantes y, por tanto, el efecto de cada variación ensayada;
- dos críticas independientes y luego una corrección, sobre 500 publicaciones.

**Ejemplo anotado.** La frase del artículo: «*This was followed by the slow addition of 3.0 g of KMnO₄ to the reaction mixture with continuous stirring.*» <sub>(óxido de grafeno, PMC5238663)</sub>

| Lo que registra la V1 | Anotación |
|---|---|
| `addition_rate` = slow | **①** El valor se conserva con la frase exacta. |
| no citado: `duration`, `temperature` | **②** Las carencias se anotan, pero según una lista corta y general. |
| *(nada sobre la agitación)* | **③** «Continuous stirring» se pierde: ninguna casilla lo pedía. |

**Lo que demostró.** Los métodos eran demasiado genéricos y sus parámetros esenciales no estaban definidos en ninguna parte: para el 28,6 % de ellos, el agente no había escrito nada, ni valor ni «no citado».

**Para saber más**: [metodología V1](methodology_v1.md) · [límites y advertencias](limits.md)

## V2: definir qué hay que buscar, y las reglas

**El problema de partida.** Sin una lista de parámetros esenciales ni reglas escritas, cada extracción dependía del criterio del agente.

**Lo que aporta**

**1. [Plantillas de parámetros esenciales](grids/methods/README.md).** Una plantilla para cada uno de los [43 métodos de síntesis](grids/methods/README.md): 863 parámetros, de ellos 502 esenciales, cada uno justificado. Los que no tienen fuente están marcados.

| Una casilla de la plantilla «hydrothermal» | Anotación |
|---|---|
| `fill_fraction`, en % | **①** Un nombre único para una magnitud física, con su unidad. |
| nivel: esencial | **②** Sin ella no se puede repetir la síntesis. |
| «La presión en un recipiente cerrado depende del llenado» | **③** El motivo está escrito, con sus fuentes. |

**2. [Reglas fundamentales del proyecto](rules.md#las-reglas-de-extracción).** Una cita exacta para cada valor; ningún valor inventado; un nombre = una magnitud; lo que se mide en el producto es un resultado, no un parámetro.

**3. [Reglas claras para el grafo](rules.md#las-reglas-del-grafo).** 66 reglas dicen qué es un nodo, un enlace y una rama, y cómo se comparan dos rutas.

| Un fragmento del grafo | Anotación |
|---|---|
| nodos: artículo, entrada, etapa, muestra | **①** Cada cosa tiene un único tipo de nodo. |
| enlaces: *consume*, *siguiente*, *produce* | **②** Una etapa consume entradas y produce una muestra: la receta se lee en orden. |

**4. [Un vocabulario común](grids/common_parameters.md).** Contaba con 476 nombres definidos tras el primer ensayo; el agente puede añadir uno, con su definición. La página muestra los 159 parámetros presentes en varias plantillas, y en cuáles; la lista completa está en [`vocabulaire/`](../../vocabulaire/vocabulaire.json).

**Lo que demostró.** El primer ensayo con 50 publicaciones recoge el 95,6 % de las celdas de las tablas, frente al 71,6 % en V1. También demostró que un vocabulario no basta: eso es lo que llevó a las plantillas.

**Para saber más**: [metodología V2](methodology_v2.md) · [reglas del proyecto y del grafo](rules.md) · [plantillas de síntesis](grids/README.md) · [informe del primer ensayo](../../audits/v2/rapport.md)

## V2.1: saber cómo se midió cada propiedad

**El problema de partida.** Una superficie de 800 m²/g solo se compara con otra si se sabe cómo se midió. Ahora bien, **cada laboratorio tiene sus propios equipos y su propio método**: el mismo polvo puede dar dos valores distintos en dos laboratorios. Sin los ajustes de medida no se sabe si la diferencia viene del material o de la medida.

**Lo que aporta**
- una plantilla para cada una de las [45 técnicas de medida](grids/measurements/README.md): 662 ajustes, de ellos 366 esenciales;
- 275 propiedades vinculadas a las técnicas que las proporcionan;
- tres estados para cada casilla: extraída, no citada o no aplicable.

**Ejemplo anotado.** La superficie BET del Zn-MOF del ejemplo de la portada.

| Lo que registra la V2.1 | Anotación |
|---|---|
| `BET_surface_area` = 800 m²/g | **①** La propiedad se vincula a la medida que la proporciona. |
| `adsorbate` = N2, equipo ASAP 2460 | **②** Los ajustes citados por el artículo. |
| no citado: `degassing`, `measurement_temperature`, `bet_pressure_range` | **③** El artículo no dice cómo se desgasificó la muestra: la comparación exige prudencia. |
| no aplicable: `dft_kernel` | **④** Este ajuste no afecta a un cálculo BET. |

Y la frase sobre el KMnO₄ ahora da también la agitación (`stirring_speed` = continuous stirring) y la relación oxidante/grafito, porque la plantilla los pide.

**Lo que demostró.** En 50 publicaciones se encuentran 375 parámetros esenciales de síntesis, frente a 194 en V1, y ninguna casilla pedida queda vacía. Quedan por resolver los «no aplicable» cuyo motivo se redacta libremente (28 %) y algunas series de puntos en figuras, peor leídas que en el primer ensayo.

**Para saber más**: [metodología V2.1](methodology_v2_1.md) · [plantillas de medida](grids/measurements/README.md) · [informe de la prueba](../v2_1/rapport_test_v2_1.md)
