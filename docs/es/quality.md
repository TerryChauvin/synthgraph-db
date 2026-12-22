<!-- langues --><p align="center"><a href="../en/quality.md">English</a> · <a href="../qualite.md">Français</a> · <b>Español</b></p>

# Medida de la calidad

[← Inicio](../../README.es.md)

Tres preguntas: ¿son correctos los valores (reextracción a ciegas: un agente solo, sin ver la base)? ¿Se buscó lo que había que buscar (parámetros esenciales de las plantillas)? ¿Se sostiene la química (crítica científica)?

<table>
<tr><td width="50%"><img src="../img/readme/carte_aveugle2_es.svg" width="100%"></td><td width="50%"><img src="../img/readme/carte_essentiels2_es.svg" width="100%"></td></tr>
<tr><td><img src="../img/readme/carte_science_es.svg" width="100%"></td><td>

**Valores falsos o inventados**

- Cita no encontrada en el artículo: **rechazada en la carga** (95 053 citas verificadas).
- Valores falsos en la relectura íntegra: **16 de 11 285** (V1, 0,14 %).
- Observaciones «falso» de la crítica, antes de la corrección, en las mismas 15 publicaciones: **1 en V1, 4 en V2.1**; en las 10 publicaciones criticadas en V2: **2 en V1, 2 en V2**. Estas cifras son demasiado pequeñas para distinguir entre las versiones.
- Tasa de alucinación por sí sola, y reextracción a ciegas en V2.1: **por medir**.

</td></tr>
</table>

<sub><b>Figura 1. Calidad del pipeline.</b> Medida en la V1, salvo indicación contraria.</sub>

## Evolución de la calidad entre versiones

La V2.1 **busca más parámetros y encuentra más**. Sus plantillas definen 502 parámetros esenciales para 43 métodos. La V1 no tenía una lista por método; para controlarla a posteriori se había redactado una lista corta de 119 parámetros para 20 familias de métodos.

## Las tres versiones sobre las mismas 50 publicaciones

Para comparar las tres versiones, estos son los mismos recuentos sobre **las mismas 50 publicaciones**:

| Sobre las mismas 50 publicaciones | V1 | V2 (ensayo) | V2.1 (prueba) |
|---|---|---|---|
| Rutas de síntesis, variantes incluidas | 407 | 414 | 442 |
| de las cuales variantes | 277 | 286 | 274 |
| Citas | 8 779 | 13 488 | 12 391 |
| Parámetros de síntesis | 1 211 | 1 350 | 1 736 |
| Resultados | 3 278 | 5 568 | 4 550 |
| Tokens por publicación, solo extracción | 166 k | 237 k | 210 k |

<sub>V1: después de las críticas y la corrección; V2 y V2.1: solo extracción. Tokens: mediana de las 44 publicaciones medidas en las tres versiones.</sub>

<p align="center"><img src="../img/readme/carte_versions_es.svg" width="100%"></p>

<sub><b>Figura 2. Las tres versiones comparadas.</b> «Números recogidos»: proporción de los números del artículo que se encuentran en la extracción. Algunos están fuera del tema (muestra comercial, por ejemplo): no se espera un 100 %.</sub>

- **Lo que mejora la V2.1**: los parámetros esenciales, encontrados casi el doble de veces que en V1.
- **Lo que la V2 ya había resuelto**: un vocabulario común y cada resultado vinculado a su medida.
- **Donde la V2.1 retrocede respecto a la V2**: los resultados de las tablas y las series leídas en figuras. La mitad de este descenso se debe a 4 publicaciones. Hay que corregirlo antes de pasar a las 500.

Sobre las mismas 50 publicaciones, las plantillas V2.1 piden 567 casillas esenciales:

| | V1 | V2 | V2.1 |
|---|---|---|---|
| Parámetros esenciales encontrados | 194 | 245 | **375** |
| Casillas nunca buscadas | 314 | 261 | **0** |

<p align="center"><img src="../img/readme/carte_evolution_es.svg" width="70%"></p>

<sub><b>Figura 3. Parámetros esenciales encontrados, por versión.</b> Una casilla = una publicación × un parámetro esencial. «Nunca buscado»: la versión no pedía ese parámetro, por lo que el agente no escribió nada. La V2 es el primer ensayo de octubre, anterior a las plantillas de referencia. V1: tras la corrección; V2 y V2.1: solo extracción. La V1 y la V2 nombraban las cosas de otra manera: los nombres se han equiparado y sus totales pueden estar algo subestimados.</sub>
