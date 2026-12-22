<!-- langues --><p align="center"><a href="../../../en/grids/measurements/vapor_adsorption_test.md">English</a> · <a href="../../../../grilles/mesures/vapor_adsorption_test.md">Français</a> · <b>Español</b></p>

# Ensayo de adsorción de un gas o de un vapor (isoterma, ruptura en columna, ciclado) para una aplicación

`vapor_adsorption_test` · [Volver a las plantillas de medida](README.md)

> Mide cuánto retiene un material de un gas o de un vapor, en el equilibrio o en columna.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 5 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Thommes M., Kaneko K., Neimark A. V., Olivier J. P., Rodriguez-Reinoso F., Rouquerol J., Sing K. S. W., Physisorption of gases, with special reference to the evaluation of surface area and pore size distribution (IUPAC Technical Report), Pure and Applied Chemistry 87 (2015) 1051–1069. | recomendación | [enlace](https://www.posmat.cefetmg.br/wp-content/uploads/sites/120/2017/11/IUPAC_Recommendations_gas_sorption_2015.pdf) | todavía no |
| R2 | Wilkins N. S., Rajendran A., Measurement of competitive CO2 and N2 adsorption on Zeolite 13X for post-combustion CO2 capture, Adsorption 25 (2019) 115–133. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1007/s10450-018-00004-2) | todavía no |
| R3 | Canivet J., Fateeva A., Guo Y., Coasne B., Farrusseng D., Water adsorption in MOFs: fundamentals and applications, Chemical Society Reviews 43 (2014) 5594–5617. | revisión | [DOI](https://doi.org/10.1039/C4CS00078A) | todavía no |
| R4 | Nuhnen A., Janiak C., A practical guide to calculate the isosteric heat/enthalpy of adsorption via adsorption isotherms in metal–organic frameworks, MOFs, Dalton Transactions 49 (2020) 10295–10307. | revisión | [DOI](https://doi.org/10.1039/D0DT01784A) | todavía no |

## Explicación

Se mide la cantidad de un gas (CO2, CH4, H2) o de un vapor (agua, disolvente orgánico) retenida por un sólido a una temperatura próxima a la de uso, ya sea en equilibrio en función de la presión (isoterma volumétrica o gravimétrica, sorción dinámica de vapor), en flujo a través de un lecho fijo (curva de ruptura) o a lo largo de ciclos de adsorción-desorción. Los resultados son capacidades, selectividades, entalpías de adsorción, tiempos de ruptura y retenciones de capacidad; dependen de la activación del sólido, de la temperatura, de la presión parcial y, en lecho, de la cinética y la hidrodinámica.

**Qué cubre la plantilla.** Incluye: isotermas de CO2, CH4, H2, N2 entre ≈ 195 y 350 K para almacenamiento o separación, sorción de agua y de vapores orgánicos (gravimétrica, DVS, volumétrica), curvas de ruptura en lecho fijo de mezclas, ciclado térmico o de presión. Excluye: la isoterma criogénica usada para la textura (BET); la adsorción de un soluto en fase líquida (adsorption_test); la quimisorción a temperatura programada (TPD_TPR).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Capacidad de adsorción a presión y temperatura dadas** `adsorption_capacity` | mmol/g | Cantidad adsorbida leída en la isoterma, o integral de la curva de ruptura n = (F/m)·∫(1 − C/C0) dt menos el tiempo muerto; precisar exceso o absoluta, gas puro o mezcla. | R2, R4 |
| **Tiempo de ruptura** `breakthrough_time` | min | Instante en que la concentración a la salida alcanza un umbral (a menudo el 5 % de C0); depende de la masa, del caudal y de la cinética, de ahí su expresión por gramo de adsorbente. | R2 |
| **Entalpía isostérica de adsorción (Qst)** `thermodynamic_parameter` | kJ/mol | Clausius-Clapeyron sobre dos o tres isotermas ajustadas a temperaturas próximas, o método del virial, a cantidad adsorbida constante; no extrapolar a recubrimiento nulo fuera de los datos. | R4 |
| **Retención de capacidad tras n ciclos** `retention_stability` | % | Capacidad en el ciclo n referida a la capacidad inicial, en condiciones de regeneración declaradas. | R3 |
| **Forma de la isoterma de vapor (escalón, histéresis, clasificación IUPAC)** `isotherm_type` |  | Lectura cualitativa: posición del escalón de adsorción de agua en humedad relativa (hidrofilia), presencia de histéresis; informa sobre el mecanismo de llenado. | R3, R1 |
| **Selectividad de adsorción entre dos gases (IAST o relación de capacidades)** `adsorption_selectivity` |  | Relación (q1/q2)/(p1/p2) calculada con la teoría de la disolución adsorbida ideal a partir de isotermas ajustadas de gases puros, o medida en ruptura de mezcla; precisar la composición y la presión. | R2 |

## Ajustes

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Gas o vapor adsorbido (y composición de la mezcla en una ruptura)**<br/>`adsorbate` |  | instrumento | La capacidad y la selectividad dependen por completo de la molécula y, en una mezcla, de la composición (CO2/N2 15/85 para un gas de combustión, humedad relativa del aire); una capacidad de CO2 puro no es una capacidad en mezcla. Citado en las 7 medidas v2. | R2, R3 |
| **Temperatura de la isoterma o del lecho**<br/>`measurement_temperature` | K | adquisición | La adsorción física es exotérmica: la capacidad disminuye cuando aumenta la temperatura; dos o tres isotermas a temperaturas próximas sirven para calcular la entalpía isostérica. La temperatura del lecho en una ruptura varía durante la adsorción (frente térmico). Citada en las 7 medidas v2. | R4, R2 |
| **Intervalo de presión o de presión relativa (humedad relativa) y número de puntos**<br/>`pressure_range` | kPa | adquisición | Una capacidad solo tiene sentido a una presión dada (CO2 a 0,15 bar para un gas de combustión, a 1 bar para un cribado); para el agua, la posición del escalón de adsorción en humedad relativa es la magnitud de interés y debe cubrirse con suficientes puntos. Citado en 6 medidas v2 de 7. | R4, R3 |
| **Activación antes de la medida (temperatura, duración, vacío o gas de barrido)**<br/>`pretreatment` |  | muestra | Como en la fisisorción, el agua o el disolvente residuales ocupan los sitios y los poros; para la propia agua, el estado inicial (seco o prehumidificado) cambia la isoterma. Los MOF pueden degradarse al primer contacto con el agua: la activación y el estado inicial son inseparables de la medida. Citada en las 7 medidas v2. | R3, R1 |
| **Masa de adsorbente (y, en columna, masa y altura del lecho, diámetro de la columna)**<br/>`adsorbent_dose` | g | muestra | En una isoterma, la masa es la base de la capacidad; en una ruptura, fija junto con el caudal el tiempo de ruptura y el tiempo de residencia, y la geometría del lecho (relación altura/diámetro, compacidad) controla la dispersión axial. Ausente en 5 medidas v2 de 7, lo que impide convertir un tiempo de ruptura en capacidad. | R2 |
| **Caudal total y gas portador en ruptura o en ciclado**<br/>`carrier_gas_flow`<br/>*solo si: medida dinámica (curva de ruptura)* | mL/min | adquisición | El caudal fija la velocidad superficial y, por tanto, la forma del frente; un caudal demasiado alto ensancha la ruptura por limitación de la transferencia de materia y adelanta el tiempo de ruptura. La capacidad obtenida de la ruptura supone un balance de materia exacto a ese caudal. Ausente en 4 medidas v2 de 7. | R2 |
| **Principio de medida (volumétrico, gravimétrico, DVS, ruptura en lecho fijo) y equipo**<br/>`measurement_mode` |  | instrumento | La volumetría y la gravimetría miden la cantidad en exceso y deben corregir el empuje o el volumen muerto; la ruptura mide una capacidad dinámica en mezcla, que difiere de la capacidad de equilibrio si la cinética es lenta. Wilkins y Rajendran muestran que la ruptura da una capacidad fiable para CO2 pero no para N2 en la zeolita 13X. | R2 |
| **Regeneración entre ciclos (temperatura, vacío, gas de purga, duración) y número de ciclos**<br/>`regeneration_procedure`<br/>*solo si: ciclos de adsorción y desorción* |  | adquisición | La retención de capacidad tras ciclos depende de la severidad de la regeneración: una desorción incompleta hace caer la capacidad aparente, una regeneración demasiado caliente degrada el sólido. El número de ciclos y la condición de regeneración deben acompañar toda retención de capacidad. | R3, R2 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Criterio de equilibrio de cada punto (estabilidad de masa o de presión, duración)**<br/>`equilibration_interval` | min | adquisición | La sorción de agua en los microporos y los cambios de estructura (respiración de MOF) son lentos: un criterio demasiado corto subestima la capacidad y crea falsas histéresis. Los equipos DVS utilizan un umbral de variación de masa por minuto que hay que declarar. | R3 |
| **Cantidad en exceso o absoluta, y corrección de empuje o de volumen de esqueleto**<br/>`excess_absolute_correction` |  | tratamiento de datos | A alta presión (almacenamiento de H2 o CH4), la diferencia entre cantidad en exceso y cantidad absoluta se vuelve importante; la corrección supone un volumen de esqueleto (picnometría de He) y una densidad de la fase adsorbida. Una capacidad de almacenamiento sin esta precisión no es comparable. | R4 |
| **Modelo de isoterma ajustado (Langmuir de un sitio o de dos, Toth, virial) y método de ajuste**<br/>`isotherm_fit_model` |  | tratamiento de datos | La selectividad IAST y la entalpía isostérica se calculan a partir de isotermas ajustadas; el modelo y el intervalo de presión condicionan el resultado, y debe evitarse la extrapolación fuera del intervalo medido (Nuhnen y Janiak). | R4, R2 |
| **Modo de detección y de cálculo (sensor de presión, microbalanza, espectrómetro de masas o analizador a la salida de la columna)**<br/>`uptake_detection` |  | tratamiento de datos | En una ruptura, la concentración a la salida se sigue por espectrometría de masas, cromatografía o un analizador de infrarrojo; el tiempo muerto del montaje y la calibración del detector intervienen en el balance de materia. Citado en las 7 medidas v2. | R2 |
| **Blanco del montaje (columna vacía o rellena de inerte, volumen muerto)**<br/>`blank_reference` |  | calibración | El tiempo de ruptura de un lecho vacío o relleno de perlas inertes da el tiempo muerto que hay que restar antes de calcular la capacidad; sin él, la capacidad se sobrestima, tanto más cuanto menor es la masa de adsorbente. | R2 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Recomendaciones IUPAC vigentes: clasificación de las isotermas (I a VI) y de los ciclos de histéresis (H1 a H5), elección del adsortivo (N2 a 77 K, Ar a 87 K, CO2 a 273 K), criterios de elección del intervalo BET para sólidos microporosos, métodos NLDFT/QSDFT, límites del método BJH. Referencia de fondo de la plantilla BET.
- **R2**: Compara isotermas volumétricas y gravimétricas y curvas de ruptura en columna (22 °C, 0,98 bar): la ruptura da una capacidad fiable para CO2 pero no para N2; la desorción de un lecho saturado estima mejor la adsorción competitiva.
- **R3**: Revisión de la adsorción de agua en MOF: estabilidad al agua, mecanismos (llenado continuo o escalonado, histéresis, irreversibilidad), ciclado y aplicaciones (bombas de calor, conducción protónica); más de 60 MOF.
- **R4**: Cálculo de la entalpía isostérica de adsorción a partir de dos o tres isotermas a temperaturas próximas (Clausius-Clapeyron sobre ajuste de dos sitios, o método del virial); no extrapolar fuera del intervalo medido.

</details>
