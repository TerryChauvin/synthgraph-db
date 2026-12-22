<!-- langues --><p align="center"><a href="../../../en/grids/measurements/TPD_TPR.md">English</a> · <a href="../../../../grilles/mesures/TPD_TPR.md">Français</a> · <b>Español</b></p>

# Desorción, reducción y oxidación a temperatura programada (TPD de NH3, CO2; TPR-H2; TPO)

`TPD_TPR` · [Volver a las plantillas de medida](README.md)

> Sigue los gases liberados o consumidos durante un calentamiento: acidez, basicidad, reducibilidad.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 2 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Monti D. A. M., Baiker A., Temperature-programmed reduction. Parametric sensitivity and estimation of kinetic parameters, Journal of Catalysis 83 (1983) 323–335. | artículo fundacional | [DOI](https://doi.org/10.1016/0021-9517(83)90058-1) | todavía no |
| R2 | Katada N., Niwa M., Analysis of acidic properties of zeolitic and non-zeolitic solid acid catalysts using temperature-programmed desorption of ammonia, Catalysis Surveys from Asia 8 (2004) 161–170. | revisión | [DOI](https://doi.org/10.1023/B:CATS.0000038534.37849.16) | todavía no |
| R3 | Malet P., Caballero A., The selection of experimental conditions in temperature-programmed reduction experiments, Journal of the Chemical Society, Faraday Transactions 1, 84 (1988) 2369–2375. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1039/F19888402369) | todavía no |
| R4 | Niwa M., Katada N., New method for the temperature-programmed desorption (TPD) of ammonia experiment for characterization of zeolite acidity: a review, The Chemical Record (2013). | revisión | [DOI](https://doi.org/10.1002/tcr.201300009) | todavía no |

## Explicación

La muestra, colocada en un microrreactor atravesado por un gas, se calienta a velocidad constante; un detector (catarómetro o espectrómetro de masas) sigue la desorción de una molécula sonda previamente adsorbida (NH3 o piridina para la acidez, CO2 para la basicidad), el consumo de hidrógeno por reducción de los óxidos (TPR) o el de oxígeno (TPO). La posición de los picos informa sobre la fuerza de los centros o la reducibilidad, su área sobre el número de centros o la cantidad de especie reducida, una vez calibrado el detector. Los perfiles dependen mucho de la velocidad de calentamiento, de la masa y del caudal.

**Qué abarca la plantilla.** Incluye: TPD de NH3, piridina, CO2, H2; TPR con H2 o CO; TPO; quimisorción por pulsos asociada al mismo equipo (dispersión metálica). Excluye: el ATG (TGA); la espectroscopía infrarroja de piridina adsorbida (FTIR), que distingue Brønsted y Lewis; el ensayo catalítico (catalytic_test).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Cantidad y fuerza de los centros ácidos (o básicos)** `acidity` | mmol/g | Área del pico de desorción de NH3 (o CO2) convertida mediante calibración y referida a la masa; la fuerza se lee en la temperatura del pico o se calcula como entalpía de desorción (método de Niwa-Katada). | R2, R4 |
| **Temperatura de reducción y consumo de hidrógeno (TPR)** `reducibility` | °C; mmol H2/g | Temperatura de los máximos de los picos de TPR y área convertida en H2 consumido; la relación H2/metal da el grado de reducción esperado para una estequiometría supuesta. | R1, R3 |
| **Energía de activación de desorción o de reducción** `activation_energy` | kJ/mol | Desplazamiento de la temperatura del pico con la velocidad de calentamiento (método de Kissinger o equivalente), en condiciones sin limitación por transporte. | R1, R3 |

## Ajustes

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Gas sonda o reactivo y su concentración (NH3, CO2, 5–10 % H2/Ar…)**<br/>`probe_gas` |  | instrumento | La sonda define lo que se mide (acidez total con NH3, basicidad con CO2, reducibilidad con H2); en TPR, la concentración de H2 fija la sensibilidad y, junto con el caudal, la forma de los picos (Monti y Baiker). Citado en la única medida v2. | R1, R2 |
| **Pretratamiento (temperatura, duración, gas) antes de la adsorción o de la reducción**<br/>`pretreatment` |  | muestra | Un catalizador sin calcinar o hidratado libera agua que se confunde con la desorción de NH3 y oculta centros; en TPR, una oxidación previa fija el estado inicial. Falta en la única medida v2, y sin embargo es lo que hace comparables dos perfiles. | R2, R3 |
| **Adsorción de la sonda: temperatura, duración o número de pulsos, purga de lo fisisorbido (temperatura, duración, tratamiento con vapor)**<br/>`adsorption_conditions` |  | adquisición | El NH3 adsorbido a temperatura demasiado baja o mal purgado añade un pico de NH3 fisisorbido o débilmente unido hacia 100–200 °C, que infla la acidez «débil». Katada y Niwa proponen una purga con vapor de agua para eliminarlo. Las condiciones de adsorción y de purga fijan la frontera entre centros débiles y fisisorción. | R2, R4 |
| **Velocidad de calentamiento**<br/>`heating_rate` | °C/min | adquisición | La temperatura de los picos aumenta con la velocidad de calentamiento; una velocidad demasiado alta fusiona las etapas de reducción sucesivas. Malet y Caballero muestran que la velocidad, la masa y el caudal deben cumplir un criterio común para evitar perfiles deformados; varias velocidades permiten obtener una energía de activación (Kissinger). Falta en la única medida v2. | R3, R1 |
| **Masa de muestra**<br/>`sample_mass` | mg | muestra | Junto con el caudal y la concentración de H2, la masa fija el número característico de Monti y Baiker: demasiada materia reducible agota localmente el hidrógeno y ensancha los picos, demasiado poca da una señal débil. La masa es además la base de la cantidad de centros en µmol/g. | R1, R3 |
| **Gas portador y caudal total**<br/>`carrier_gas_flow` | mL/min | adquisición | El caudal regula el tiempo de residencia y la readsorción: a bajo caudal, el NH3 se readsorbe en los poros y los picos de TPD se desplazan hacia temperaturas altas; en TPR, interviene en el criterio de Monti y Baiker. | R1, R2 |
| **Detector (catarómetro, espectrómetro de masas, masas seguidas) y trampa de agua**<br/>`detector` |  | instrumento | El catarómetro responde a toda variación de conductividad térmica: el agua formada en TPR o desorbida en TPD debe atraparse, de lo contrario se suma a la señal; el espectrómetro de masas identifica la especie (NH3 m/z 16/17, H2O 18). Visto fuera de plantilla en la única medida v2. | R4, R3 |
| **Calibración de la respuesta del detector (bucle de gas, reducción de CuO o Ag2O de referencia)**<br/>`calibration` |  | calibración | La conversión del área de los picos en µmol de H2 consumido o de NH3 desorbido exige una calibración con pulsos de volumen conocido o con la reducción de un óxido de estequiometría conocida. Sin ella, solo son aprovechables las posiciones de los picos. | R1 |

### Recomendados (2)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Intervalo de temperatura del programa**<br/>`temperature_range` | °C | adquisición | Un programa detenido demasiado pronto trunca los picos de reducción de las especies masivas o de desorción de los centros fuertes; por encima de la temperatura de calcinación, la muestra se transforma durante la medida. | R3 |
| **Descomposición de los perfiles en picos (número, forma, línea base)**<br/>`peak_deconvolution` |  | tratamiento de datos | El reparto de los centros en débiles, medios y fuertes depende del número de gaussianas ajustadas y de los límites de temperatura elegidos; estas elecciones deben indicarse para que las cantidades por clase sean reproducibles. | R2 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Artículo de referencia sobre TPR: sensibilidad del perfil a la velocidad de calentamiento, a la cantidad de especie reducible, al caudal y a la concentración de H2; propone un número característico para elegir estas condiciones.
- **R2**: Revisión de la TPD de NH3: papel de la adsorción física y de la readsorción, tratamiento con vapor de agua para eliminar el NH3 débilmente retenido, cálculo de la cantidad y la fuerza de los centros ácidos.
- **R3**: Muestra que una mala elección de la velocidad de calentamiento, la masa y el caudal de H2 deforma los perfiles de TPR y fusiona las etapas de reducción; propone un criterio que relaciona estas tres magnitudes.
- **R4**: Método IRMS-TPD (infrarrojo y espectrometría de masas acoplados) que distingue centros de Brønsted y de Lewis; muestra los límites de la TPD de NH3 simple.

</details>
