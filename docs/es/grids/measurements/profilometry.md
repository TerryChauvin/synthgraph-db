<!-- langues --><p align="center"><a href="../../../en/grids/measurements/profilometry.md">English</a> · <a href="../../../../grilles/mesures/profilometry.md">Français</a> · <b>Español</b></p>

# Perfilometría de superficie (de palpador, óptica interferométrica o confocal): rugosidad y espesor de película por escalón

`profilometry` · [Volver a las plantillas de medida](README.md)

> Mide la rugosidad de una superficie o el espesor de una película a partir de un escalón.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 7 recomendados |
| **Fuentes** | 8, de las cuales 0 contrastadas con Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| F1 | Leach R. K., The Measurement of Surface Texture using Stylus Instruments, Measurement Good Practice Guide No. 37, issue 2, National Physical Laboratory, Teddington (1re édition 2001). | libro de referencia | [enlace](https://eprintspublications.npl.co.uk/2041/1/mgpg37.pdf) | todavía no |
| F2 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997, ISO 13565-2 et -3). | norma | [enlace](https://www.iso.org/standard/72226.html) | todavía no |
| F3 | ISO 21920-3:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 3: Specification operators (sustituye a ISO 4288). | norma | [enlace](https://www.ptb.de/cms/en/ptb/fachabteilungen/abt5/fb-51/ag-514/ag-514-rauheitskenngroessen/rauheitsmesstechniknormen515.html) | todavía no |
| F4 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | norma | [enlace](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | todavía no |
| F5 | ISO 25178-601:2025, Geometrical product specifications (GPS) — Surface texture: Areal — Part 601: Design and characteristics of contact (stylus) instruments, 2e éd. (remplace ISO 3274:1996). | norma | [enlace](https://www.iso.org/standard/79673.html) | todavía no |
| F6 | ISO 5436-1:2000, Geometrical Product Specifications (GPS) — Surface texture: Profile method; Measurement standards — Part 1: Material measures. | norma | [enlace](https://www.iso.org/committee/54924/x/catalogue/p/0/u/0/w/1/d/0) | todavía no |
| F7 | ISO 12179, Geometrical product specifications (GPS) — Surface texture: Profile method — Calibration of contact (stylus) instruments (édition 2021 retirée, remplacée par l'édition 2026). | norma | [enlace](https://www.iso.org/standard/72758.html) | todavía no |
| F8 | Palová K., Kelemenová T., Kelemen M., Measuring procedures for evaluating the surface roughness of machined parts, Applied Sciences 13(16) (2023) 9385. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.3390/app13169385) | todavía no |

## Explicación

Un perfilómetro de palpador desplaza una punta de diamante de radio micrométrico sobre la superficie con una fuerza débil y registra su desplazamiento vertical, con una resolución vertical nanométrica en longitudes de unos milímetros; un perfilómetro óptico (interferometría de luz blanca, microscopía confocal o variación de foco) reconstruye sin contacto un mapa de alturas. De ahí se obtiene la rugosidad según parámetros normalizados (Ra, Rq, Rz en perfil; Sa, Sq, Sz en superficie) tras separar por filtrado la forma, la ondulación y la rugosidad, y el espesor de una película por la altura de un escalón entre película y sustrato.

**Qué cubre la plantilla.** Incluye: perfilometría de contacto con palpador (perfil 2D o superficial por barridos yuxtapuestos), interferometría óptica de luz blanca, microscopía confocal y variación de foco empleadas para la topografía; rugosidad y altura de escalón. Excluye: la microscopía de fuerza atómica (AFM), la elipsometría y la reflectometría para el espesor de películas, la medida de curvatura para las tensiones. El vocabulario agrupa hoy la perfilometría óptica y la de palpador bajo un solo nombre con el ajuste method; la plantilla mantiene esta elección.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Rugosidad superficial** `roughness` | nm; µm | Parámetro normalizado calculado sobre el perfil o la superficie filtrados: Ra (media aritmética de las desviaciones), Rq (media cuadrática), Rz (altura máxima) según ISO 21920-2, o Sa, Sq, Sz según ISO 25178-2; depende de los cortes λs/λc, de la longitud evaluada y del radio de punta o del objetivo. | F2, F4, F3 |
| **Espesor de película por altura de escalón (extensión propuesta)** `thickness_layers` | nm; µm | Diferencia de los niveles medios a ambos lados de un escalón película/sustrato, medida fuera de la zona de transición en varios escalones; el vocabulario aún no asigna thickness_layers a la perfilometría. | F6, F1 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Principio: palpador (contacto), interferometría de luz blanca (CSI), confocal, variación de foco, láser**<br/>`profilometer_principle` |  | instrumento | Los principios no miden la misma superficie: el palpador filtra mecánicamente los valles más estrechos que su punta, y los métodos ópticos se ven falseados por los materiales transparentes o de reflectividad heterogénea (películas delgadas transparentes, interfases metal/óxido) y por las pendientes fuertes. Una misma superficie da rugosidades distintas según el método. Citado en las 2 medidas v2. | F1, F5 |
| **Palpador: radio y ángulo de cono de la punta**<br/>`stylus_tip_radius`<br/>*solo si: perfilómetro de palpador* | µm | instrumento | La punta actúa como un filtro mecánico: un radio de 2 µm (valor corriente, empleado por ejemplo por Palová et al.) no penetra en los valles más estrechos y subestima la rugosidad de las superficies finas. Las normas de perfil asocian un radio de punta a cada combinación de filtros (λs, λc); sin radio, una rugosidad de palpador no es comparable con otra. | F1, F5, F8 |
| **Perfilómetro óptico: objetivo (aumento, apertura numérica), modo de interferometría**<br/>`objective`<br/>*solo si: perfilómetro óptico* |  | instrumento | La apertura numérica fija la resolución lateral y la pendiente máxima medible; el aumento fija el campo y el tamaño de píxel. Como el radio de punta en el palpador, el objetivo fija la menor longitud de onda de rugosidad que se ve. | F4 |
| **Longitud de evaluación (perfil) o superficie medida, número de perfiles**<br/>`scan_size` | mm ; µm | adquisición | Las normas de perfil fijan la longitud de evaluación como un múltiplo de la longitud de corte (cinco longitudes de muestreo por defecto); una rugosidad medida sobre 100 µm y sobre 4 mm no abarca las mismas longitudes de onda. Una superficie o varios perfiles paralelos dan una media más representativa que un único perfil. | F3, F1 |
| **Filtrado: longitudes de corte λs y λc (perfil) u operadores S y L / índices de anidamiento (superficie), filtro gaussiano, eliminación de la forma**<br/>`filter_cutoff`<br/>*solo si: se comunica rugosidad* | mm ; µm | tratamiento de datos | La rugosidad es por definición la parte del perfil comprendida entre los cortes λs y λc; cambiar λc cambia Ra en una misma superficie, como muestran Palová et al. en perfiles no periódicos. ISO 21920-3 (que sustituye a ISO 4288) fija las reglas de elección de los cortes e ISO 25178-2 las superficies filtradas S-L. Los artículos de química de materiales casi nunca los indican. | F3, F2, F4, F8 |
| **Parámetro comunicado: Ra, Rq, Rz (perfil); Sa, Sq, Sz (superficie)**<br/>`roughness_parameter`<br/>*solo si: se comunica rugosidad* | nm; µm | tratamiento de datos | Los parámetros no son intercambiables: Rz, altura pico-valle, es varias veces mayor que Ra para la misma superficie. ISO 21920-2 (perfil, sustituye a ISO 4287) e ISO 25178-2 (superficie) dan las definiciones; «roughness = 50 nm» sin parámetro no es interpretable. | F2, F4 |
| **Espesor de película: creación del escalón (enmascarado durante el depósito, rayado, grabado, cinta despegada) y número de escalones medidos**<br/>`step_height_preparation`<br/>*solo si: espesor medido en un escalón* |  | muestra | Un rayado con bisturí puede morder el sustrato o dejar rebabas, y una máscara puede crear un borde engrosado por sombreado: la altura del escalón depende de su preparación. La altura debe evaluarse a ambos lados del escalón excluyendo la zona de transición, como en los patrones de altura de escalón de ISO 5436-1. | F6, F1 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Equipo (fabricante y modelo)**<br/>`instrument_model` |  | instrumento | El modelo fija la resolución vertical, el intervalo de medida y las opciones de filtrado por defecto del software; permite recuperar las características nominales descritas por ISO 25178-601 para los instrumentos de palpador. | F5 |
| **Palpador: fuerza de apoyo**<br/>`stylus_force` | mg ; mN | adquisición | Una fuerza demasiado alta raya o hunde las películas blandas (polímeros, capas porosas, hidrogeles), lo que falsea la altura del escalón y la rugosidad y puede dañar la muestra; la guía de buenas prácticas del NPL describe este efecto y el desgaste de la punta. | F1 |
| **Velocidad de desplazamiento del palpador o de barrido**<br/>`scan_speed` | µm/s | adquisición | Con palpador, una velocidad demasiado alta hace que la punta se despegue en las asperezas; un estudio de procedimientos de medida de rugosidad de piezas mecanizadas halla un efecto significativo de la velocidad de barrido sobre Ra, Rz, Sa y Sz. | F8, F1 |
| **Paso de muestreo lateral (puntos por perfil, separación de los perfiles)**<br/>`sampling_interval` | µm | adquisición | El paso debe ser pequeño frente a la longitud de corte λs para que el filtrado sea correcto; el mismo estudio muestra que la separación de los puntos afecta a todos los parámetros de perfil y de superficie. | F8, F3 |
| **Eliminación de la forma y de la inclinación (recta, polinomio, plano), enmascarado, interpolación de puntos no medidos**<br/>`image_processing` |  | tratamiento de datos | La eliminación de la forma precede al filtrado y modifica la rugosidad; una curvatura del sustrato no eliminada aparece como ondulación. En perfilometría óptica, los puntos no medidos (pendientes fuertes, baja reflectividad) suelen interpolarse, lo que alisa la superficie. | F4, F1 |
| **Calibración vertical y lateral con patrones de altura de escalón y de rugosidad (ISO 5436-1), verificación según ISO 12179**<br/>`calibration` |  | calibración | La amplificación vertical del sensor y la linealidad lateral se calibran con patrones materiales de altura de escalón y de rugosidad (ISO 5436-1); ISO 12179 describe la calibración de los instrumentos de palpador. Un espesor de película de 50 nm solo es trazable con un patrón de altura del mismo orden. | F6, F7 |
| **Software de análisis (software del fabricante, MountainsMap, Gwyddion)**<br/>`software` |  | tratamiento de datos | Los ajustes de filtrado por defecto difieren de un software a otro; ISO 5436-2 prevé patrones de software para verificar el cálculo de los parámetros. Citado en las 2 medidas v2. | F1, F2 |

<details>
<summary>Qué aporta cada fuente (8)</summary>

- **F1**: Guía de buenas prácticas del laboratorio nacional británico: instrumentos de palpador (ISO 3274), puntas y fuerzas, filtros y cortes, parámetros de perfil (ISO 4287), patrones (ISO 5436-1) y fuentes de error. Referencia de base accesible; no cubre los métodos ópticos. Fecha de la edición 2 no recogida.
- **F2**: Definiciones de los parámetros de rugosidad de perfil (Ra, Rq, Rz…), que sustituyen a las de ISO 4287 aún citadas por la mayoría de los artículos.
- **F3**: Reglas de elección de los operadores de especificación (longitudes de corte, longitud de evaluación); título y sustitución vistos en la página de normas de rugosidad del PTB.
- **F4**: Parámetros superficiales (Sa, Sq, Sz…) y superficies filtradas S-L y S-F para las medidas de topografía 3D (ópticas o de palpador).
- **F5**: Diseño y características metrológicas de los instrumentos de palpador, aplicables también a las medidas de perfil.
- **F6**: Patrones materiales (altura de escalón, rugosidad) y su método de evaluación, al que se reduce la medida de un espesor de película por escalón.
- **F7**: Calibración y ajuste de las características metrológicas de los instrumentos de palpador mediante patrones.
- **F8**: Estudio con palpador (punta de 2 µm, 60°) sobre un patrón de rugosidad que muestra el efecto significativo de la velocidad de barrido y de la separación de los puntos sobre Ra, Rz, Sa y Sz, el efecto de la elección del corte y el número mínimo de medidas; aplica ISO 21920-3.

</details>
