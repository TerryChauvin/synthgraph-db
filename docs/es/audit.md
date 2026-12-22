<!-- langues --><p align="center"><a href="../en/audit.md">English</a> · <a href="../audit.md">Français</a> · <b>Español</b></p>

# La auditoría cada 50 publicaciones

[← Inicio](../../README.es.md)

**Definición.** Las críticas releen un artículo cada vez. La auditoría controla **un lote de 50 publicaciones que ya están en la base** y luego plantea la pregunta de la regla fundamental: *con lo que contiene el grafo, ¿puede un químico rehacer estas síntesis y obtener las mismas propiedades?*

Produce tres cosas:

1. **Un informe**: las anomalías encontradas, los valores releídos, lo que se ha corregido.
2. **Propuestas**: reglas que añadir o modificar, excepciones, cambios en las plantillas o en el vocabulario. El humano las acepta o las rechaza.
3. **[El historial de las decisiones](decisions.md)**: lo que el humano ha decidido, cuándo y por qué.

```mermaid
flowchart TB
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  L["Lote de 50 publicaciones en la base"]:::fich --> A["1 · El código controla todo el lote<br/>citas, valores imposibles, química, coherencia"]:::prog
  A --> B(["2 · Los agentes releen una muestra<br/>y corrigen volviendo al artículo"]):::agent
  B --> D1["Informe<br/>anomalías, valores releídos, correcciones"]:::fich
  B --> D2["Propuestas<br/>reglas, excepciones, plantillas, vocabulario"]:::fich
  D1 & D2 --> H{{"3 · El humano decide, con una pregunta:<br/>¿ayuda esto a un químico a repetir la síntesis<br/>y a obtener las mismas propiedades?"}}:::hum
  H -- "acepta o rechaza" --> J["Historial de decisiones<br/>fecha, elección, motivo"]:::fich
  J --> G["Reglas y plantillas actualizadas<br/>si se acepta la propuesta"]:::prog
  H -- "error que corregir" --> B
  G --> N["50 publicaciones siguientes"]:::fich
  J -. "releído antes de proponer" .-> B
```

<sub><b>Figura 1. La auditoría de un lote, con el humano en el bucle.</b> Azul: programa; amarillo: agente de IA; violeta: decisión humana; gris: datos e informe.</sub>

## Lo que puede proponer la auditoría

| Propuesta | Cuándo | Ejemplo |
|---|---|---|
| **Regla nueva** | El mismo error se repite en varios artículos. | Una variante «sin X» no hereda ninguna condición que el artículo no justifique *(V1, lote 3)*. |
| **Excepción** | Una regla no se ajusta a un caso real. | En un bioproceso solo se conserva la ruta del material *(V1, lote 2, decidido por el autor)*. |
| **Control que ajustar** | El código señala un error que no lo es. | Reconocer «1,73 × 10−4» y el signo menos tipográfico *(V1, lote 2)*. |
| **Plantilla que completar** | Un valor fuera de plantilla aparece a menudo. | Añadir el volumen o el modo de secado donde faltan *(V2.1, por examinar)*. |
| **Nombre por decidir** | Un agente ha creado un nombre. | Conservarlo si está bien definido y se usa en al menos 2 artículos, fusionarlo o rechazarlo *(V2.1, regla R10.1)*. |

Cada propuesta indica la observación, los artículos afectados, el cambio solicitado y lo que habrá que rehacer en la base. Si ninguna regla nueva resulta útil, el informe lo dice: así fue en los cinco últimos lotes de la V1.

## El historial de decisiones

Las decisiones del humano están en un archivo aparte: **[el historial de decisiones](decisions.md)**. Cada línea indica la pregunta, la elección, el motivo y el efecto, **incluso en caso de rechazo**. El agente deberá releerlo antes de cada auditoría, para no volver a plantear una cuestión ya resuelta.

## Lo que controla la auditoría, punto por punto

| Control | Pregunta planteada | Quién | Parte controlada en V1 | Previsto en V2.1 | Si falla |
|---|---|---|---|---|---|
| **Citas** | ¿Está la frase citada en el artículo, con su valor? | Código | 100 % | 100 % | Bloqueante |
| **Valores imposibles** | ¿pH fuera de 0 a 14? | Código | 100 % | 100 % | Bloqueante |
| **Valores sospechosos** | ¿Agua a 170 °C sin autoclave? ¿Una etapa de más de 30 días? | Código | 100 % | 100 % | Advertencia |
| **Química** | ¿Procede cada elemento del producto de un reactivo? | Código | 100 % | 100 % | Advertencia |
| **Coherencia** | ¿Ha quedado alguna duda abierta? ¿Hay dos variantes idénticas? | Código | 100 % | 100 % | Bloqueante o advertencia |
| **Relectura íntegra** | ¿Son correctos todos los valores de la publicación? | Agentes | 19 % de las publicaciones | 20 % | Corrección |
| **Valores al azar** | ¿Respalda la cita el valor, para esta etapa y esta ruta? | Agentes | 1,6 % de los parámetros, 0 % de los resultados | **5 % de todos los valores**, resultados incluidos | Corrección |
| **Relectura humana** | La misma pregunta, frente al artículo | Humano | 0 % | **1 % de todos los valores** | Corrección |
| **Estequiometría** | ¿Dan las cantidades la fórmula buscada? | Agentes | 4 % de las rutas base | 5 % | Corrección o anotación |

<sub>Un porcentaje mantiene la misma exigencia cuando un lote contiene más valores. Un lote V2.1 tiene unos 7 300 valores (reactivos, parámetros, variaciones, resultados): el 5 % son 365, el 1 % son 73. Si ninguno de los 365 es falso, la tasa de error del lote es inferior al 0,8 % aproximadamente (confianza del 95 %).</sub>

Una anomalía **bloqueante** detiene el lote hasta su corrección. Una **advertencia** se verifica en el artículo: o se corrige la extracción, o el artículo dice exactamente eso y la advertencia se acepta con una explicación. Un error del artículo nunca se «repara»: se conserva tal cual y se anota.

**Balance de la V1**: 10 auditorías, 0 anomalías bloqueantes pendientes, 421 advertencias aceptadas con su motivo. Ninguno de los valores sacados al azar era falso; las relecturas íntegras encontraron 16 de 11 285, todos corregidos. El sorteo de la V1 solo abarcaba los parámetros: dejaba fuera los resultados y, por tanto, las propiedades.


## El humano en el bucle

| | Lo que ocurrió en la V1 | Lo previsto en la V2.1 |
|---|---|---|
| **Informe** | `audit.py` enumera las anomalías; el orquestador redacta el informe. | Igual, más las carencias que impiden repetir una síntesis. |
| **Propuestas** | El propio orquestador añadía la mayoría de las reglas a sus consignas. | Las propone; **solo el humano las valida**. |
| **Relectura de los valores** | Hecha por agentes de IA. | El humano relee además el 1 % de los valores del lote, frente al artículo. |
| **[Decisiones](decisions.md)** | Anotadas en varios sitios. | Reunidas en un historial único, releído antes de cada auditoría. |
| **Lote siguiente** | Lanzado por el humano, a veces varios lotes seguidos. | Espera la decisión del humano. |

**Límites**

| Versión | Lo que todavía no está garantizado |
|---|---|
| **V1** | Ningún valor ha sido controlado sistemáticamente por un químico. Los parámetros esenciales nunca buscados no se señalan. |
| **V2.1** | Probada en 50 publicaciones, sin auditoría de lote. Críticas solo en 15 publicaciones: 4 valores falsos encontrados. Recoge menos números de las tablas que la V2 (87 % frente a 96 %). Ninguna plantilla ha sido todavía validada una por una, y las fuentes de las plantillas no se han verificado en Crossref. |
| **Las dos** | Ninguna síntesis se ha repetido en el laboratorio a partir del grafo. La regla fundamental es un objetivo controlado sobre el papel, aún no demostrado en el banco de trabajo. |

**Informes**

| Versión | Informes | Estado |
|---|---|---|
| **V1** | [10 auditorías de 50 publicaciones](../../audits) | Hechos |
| **V2.1** | [Prueba con 50 publicaciones](../v2_1/rapport_test_v2_1.md) | Hecho: es una prueba, no una auditoría |
| **V2.1** | 10 auditorías de 50 publicaciones, en `audits/v2_1/`: informe, propuestas y decisiones de cada lote | **Previstos**, a partir del primer lote de la base V2.1 |
