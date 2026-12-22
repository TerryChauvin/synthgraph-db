<!-- langues --><p align="center"><a href="../../../en/grids/measurements/electrochemistry.md">English</a> · <a href="../../../../grilles/mesures/electrochemistry.md">Français</a> · <b>Español</b></p>

# Medidas electroquímicas de electrodos: voltamperometría, carga-descarga galvanostática, polarización, electrocatálisis, sensores

`electrochemistry` · [Volver a las plantillas de medida](README.md)

> Mide las prestaciones de un electrodo: capacidad, ciclado, electrocatálisis, detección.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 19 esenciales, 4 recomendados |
| **Fuentes** | 8, de las cuales 0 contrastadas con Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Elgrishi N., Rountree K. J., McCarthy B. D., Rountree E. S., Eisenhart T. T., Dempsey J. L., A practical beginner's guide to cyclic voltammetry, Journal of Chemical Education 95 (2018) 197–206. | revisión | [DOI](https://doi.org/10.1021/acs.jchemed.7b00361) | todavía no |
| R2 | Wei C., Rao R. R., Peng J., Huang B., Stephens I. E. L., Risch M., Xu Z. J., Shao-Horn Y., Recommended practices and benchmark activity for hydrogen and oxygen electrocatalysis in water splitting and fuel cells, Advanced Materials 31 (2019) 1806296. | revisión | [DOI](https://doi.org/10.1002/adma.201806296) | todavía no |
| R3 | Stoller M. D., Ruoff R. S., Best practice methods for determining an electrode material's performance for ultracapacitors, Energy & Environmental Science 3 (2010) 1294–1301. | revisión | [DOI](https://doi.org/10.1039/C0EE00074D) | todavía no |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1149/2.0691614jes) | todavía no |
| R5 | Gogotsi Y., Penner R. M., Energy storage in nanomaterials – capacitive, pseudocapacitive, or battery-like?, ACS Nano 12 (2018) 2081–2083. | revisión | [DOI](https://doi.org/10.1021/acsnano.8b01914) | todavía no |
| R6 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | revisión | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | todavía no |
| R7 | Zheng W., iR compensation for electrocatalysis studies: considerations and recommendations, ACS Energy Letters 8 (2023) 1952–1958. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1021/acsenergylett.3c00366) | todavía no |
| R8 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | revisión | [DOI](https://doi.org/10.1021/acscatal.6b00183) | todavía no |

## Explicación

El electrodo que contiene el material (electrodo de trabajo) se polariza en un electrolito, en un montaje de tres electrodos (referencia y contraelectrodo) o en celda completa de dos electrodos, y se mide la corriente en función del potencial (voltamperometría cíclica o lineal, polarización), el potencial en función del tiempo a corriente impuesta (carga-descarga galvanostática, cronopotenciometría) o la corriente a potencial impuesto (cronoamperometría). De ahí se obtienen capacidades, capacidades específicas, eficiencias coulómbicas, sobrepotenciales, pendientes de Tafel, números de electrones intercambiados o sensibilidades de sensor. Todas estas magnitudes dependen de la preparación del electrodo (masa, formulación, soporte), del electrolito, de la escala de potencial y de las correcciones aplicadas (caída óhmica, corriente capacitiva).

**Qué cubre la plantilla.** Incluye: CV, LSV, voltamperometría diferencial de impulsos, GCD, ciclado de baterías y supercondensadores en semicelda o celda completa de laboratorio, electrocatálisis (HER, OER, ORR, CO2RR) sobre electrodo fijo o rotatorio (RDE, RRDE), Mott-Schottky, sensores electroquímicos, impedancia sobre un electrodo en un electrolito líquido (Rs, Rct). Excluye: la impedancia de una pastilla de electrolito sólido entre contactos bloqueantes (impedance_spectroscopy), la resistividad de una película o pastilla (electrical_measurement), el ensayo de un dispositivo completo terminado (célula solar, LED, batería comercial: device_test), la electrosíntesis (electrochemical_synthesis).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Capacidad específica de un electrodo de batería** `specific_capacity` | mAh/g | Carga que pasa durante un semiperiodo galvanostático Q = I·t referida a la masa de materia activa, en el ciclo y régimen indicados. | R4, R5 |
| **Capacitancia específica (comportamiento capacitivo)** `specific_capacitance` | F/g | GCD: C = I·Δt/(m·ΔV) sin la caída IR; CV: C = ∫I dV/(2·m·v·ΔV); precisar electrodo o celda (factor 4 en celda simétrica). | R3, R5 |
| **Eficiencia coulómbica** `coulombic_efficiency` | % | Relación entre la carga de descarga y la carga de carga (o a la inversa para un ánodo) en el mismo ciclo. | R4 |
| **Retención de capacidad o de actividad tras n ciclos o t horas** `retention_stability` | % | Capacidad o corriente en el ciclo n referida al valor inicial (o al máximo, a precisar), con el protocolo declarado. | R4, R2 |
| **Sobrepotencial a una densidad de corriente dada y pendiente de Tafel** `overpotential_tafel` | mV ; mV/déc | η = E(RHE) − E° a una j dada (a menudo 10 mA/cm²) tras la corrección iR; pendiente de Tafel = dη/dlog j en una zona cinética sin limitación por transporte. | R2, R7 |
| **Potencial característico (picos redox, meseta, potencial de inicio)** `voltage_window_potential` | V | Lectura en la CV o en la curva galvanostática, con la escala de referencia; el potencial de inicio depende del umbral de corriente elegido. | R1 |
| **Resistencias obtenidas de una impedancia de electrodo (Rs, Rct)** `impedance_resistance` | Ω | Ajuste de un circuito equivalente (Randles con elemento de fase constante) al espectro medido a un potencial dado. | R6 |
| **Número de electrones intercambiados (ORR)** `electron_transfer_number` |  | Pendiente de Koutecky-Levich (1/j frente a ω^−1/2) o relación de las corrientes de disco y anillo en RRDE n = 4·Id/(Id + Ir/N) con la eficiencia de recogida N. | R2 |
| **Proporción de peróxido formado (RRDE)** `peroxide_yield` | % | %HO2− = 200·(Ir/N)/(Id + Ir/N) al potencial indicado. | R2 |
| **Densidad de corriente límite (RDE)** `limiting_current_density` | mA/cm² | Meseta de la LSV a un potencial y una velocidad de rotación dados, referida al área geométrica. | R2 |
| **Capacitancia de doble capa (Cdl)** `double_layer_capacitance` | mF/cm² | Pendiente de (ja − jc)/2 en función de la velocidad de barrido en una zona no faradaica. | R2 |
| **Potencial de banda plana (Mott-Schottky)** `band_edge_potential` | V | Intersección de 1/C² en función del potencial con el eje de potenciales, a frecuencia fija; supone una unión ideal. |  |
| **Eficiencia faradaica, actividad másica o específica** `catalytic_performance` | % ; A/g | Carga convertida en el producto cuantificado referida a la carga total; corriente a un potencial dado referida a la masa o a la ECSA. | R2, R8 |
| **Sensibilidad, límite de detección e intervalo lineal de un sensor** `analytical_sensitivity` | µA/(µM·cm²) | Pendiente de la recta de calibración de la corriente en función de la concentración; LOD = 3σ(blanco)/pendiente. |  |
| **Coeficiente de difusión aparente (Randles-Sevcik, GITT)** `diffusion_coefficient` | cm²/s | Pendiente de la corriente de pico en función de v^1/2 (Randles-Sevcik) o análisis de los transitorios GITT; supone un área y una concentración conocidas. | R1 |

## Ajustes

### Esenciales (19)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Técnica (CV, LSV, GCD, cronoamperometría, cronopotenciometría, DPV, EIS, RDE/RRDE, Mott-Schottky) y potenciostato**<br/>`electrochemical_technique` |  | adquisición | La misma magnitud (capacidad, actividad) toma valores distintos según se obtenga de una CV o de una GCD, de una LSV o de una medida en estado estacionario; la técnica fija por tanto la definición del resultado. El modelo de potenciostato indica la precisión de la corriente y la compensación óhmica disponible. | R1, R2 |
| **Montaje: dos o tres electrodos, tipo de celda (vaso, celda en H, pila de botón CR2032, celda Swagelok), separador, volumen de electrolito**<br/>`cell_configuration` |  | instrumento | Con tres electrodos se mide un solo electrodo y la ventana de potencial es la de ese electrodo; con dos electrodos (supercondensador simétrico, pila de botón), la capacidad y la tensión se refieren a toda la celda. Stoller y Ruoff muestran que las medidas de tres electrodos sobrestiman la capacidad de un material de supercondensador; Long et al. estandarizan el ensamblaje de pilas de botón (separador, volumen de electrolito, presión) para que los ciclados sean reproducibles. | R3, R4 |
| **Formulación del electrodo: relación materia activa / aditivo conductor / aglutinante, naturaleza del aglutinante y del disolvente, tinta (Nafion), secado, calandrado, espesor**<br/>`electrode_formulation`<br/>*solo si: electrodo con material activo depositado* |  | muestra | El carbono conductor y el aglutinante añaden su propia capacidad o enmascaran la del material; una relación 80/10/10 y una 60/30/10 no dan la misma capacidad específica. El espesor y la porosidad del electrodo gobiernan el transporte iónico y, por tanto, el comportamiento a distintos regímenes. En electrocatálisis, la carga de catalizador, el Nafion y el secado de la tinta cambian la homogeneidad de la película y la actividad aparente (Wei et al.). | R3, R2, R4 |
| **Soporte o colector de corriente del electrodo de trabajo (carbono vítreo, espuma de níquel, papel de carbono, lámina de Cu o de Al, FTO)**<br/>`current_collector` |  | muestra | La espuma de níquel es activa por sí misma en OER en medio alcalino, y su gran superficie aumenta la corriente capacitiva; el carbono vítreo pulido es inerte. El soporte puede, pues, contribuir a la corriente atribuida al material; hay que indicarlo y, idealmente, medir el soporte desnudo. | R2 |
| **Masa de materia activa (mg) o carga superficial (mg/cm²) del electrodo de trabajo**<br/>`active_mass_loading`<br/>*solo si: electrodo con material activo depositado* | mg/cm² | muestra | Todas las magnitudes específicas (F/g, mAh/g, A/g) se refieren a esta masa; un electrodo muy poco cargado (< 1 mg/cm²) da capacidades específicas favorables que no se encuentran en un electrodo realista (Stoller y Ruoff). Citada en 33 medidas v2 de 40, pero a menudo sin precisar si la masa incluye el carbono y el aglutinante. | R3, R5 |
| **Área geométrica del electrodo de trabajo**<br/>`active_area` | cm² | muestra | Las densidades de corriente en electrocatálisis (mA/cm²) y los sobrepotenciales a 10 mA/cm² se refieren al área geométrica; en una espuma o un papel de carbono, la superficie real es mucho mayor, de ahí el interés de dar también la ECSA. Sin área, una densidad de corriente no puede convertirse en corriente. | R2 |
| **Electrolito: naturaleza, concentración, pH, disolvente y aditivos, pureza**<br/>`electrolyte` |  | instrumento | El pH desplaza los potenciales termodinámicos (−0,059 V por unidad de pH a 25 °C frente a ENH); las impurezas de hierro en KOH cambian la actividad OER de los óxidos de níquel; en baterías, la sal, los disolventes y los aditivos (FEC, VC) determinan la interfase y el comportamiento en ciclado. Citada en 38 medidas v2 de 40. | R2, R1 |
| **Gas de saturación o de burbujeo del electrolito (O2, N2, Ar, CO2) y duración**<br/>`purge_gas` |  | adquisición | En ORR, el electrolito saturado en O2 da la corriente faradaica y la medida bajo N2 o Ar da el fondo capacitivo que hay que restar; en HER y OER, un electrolito sin desairear añade la reducción de O2. El gas fija la concentración de reactivo disuelto. | R2 |
| **Electrodo de referencia (Ag/AgCl, ECS, Hg/HgO, Li/Li+, RHE) y su disolución de relleno**<br/>`reference_electrode` |  | instrumento | El potencial solo tiene sentido respecto a una referencia; Hg/HgO es adecuado en medio alcalino, Ag/AgCl en medio ácido o neutro, Li/Li+ en semipila de litio, donde el contraelectrodo sirve además de referencia. Citada en las 40 medidas v2. | R1, R2 |
| **Conversión de escala de potencial (a RHE o ENH): ecuación, valor de la referencia y calibración**<br/>`reference_conversion`<br/>*solo si: potenciales convertidos a otra referencia (RHE…)* | V | tratamiento de datos | Los sobrepotenciales de electrocatálisis se dan frente a RHE: E(RHE) = E(réf) + E°(réf) + 0,059 pH; un valor de E°(réf) o un pH inexactos desplazan todos los sobrepotenciales. Wei et al. recomiendan calibrar la referencia contra un electrodo reversible de hidrógeno en el electrolito utilizado en lugar de aplicar un valor tabulado. | R2 |
| **Contraelectrodo (hilo o malla de Pt, barra de grafito, Li metálico) y separación, en su caso**<br/>`counter_electrode` |  | instrumento | Un contraelectrodo de platino puede disolverse y redepositarse sobre el electrodo de trabajo durante una HER o un ciclado largo, lo que falsea la actividad de un catalizador sin metales nobles; Wei et al. recomiendan grafito o un compartimento separado. Citada en las 40 medidas v2. | R2 |
| **Ventana de potencial o tensiones de corte**<br/>`potential_window` | V | adquisición | La capacidad de un electrodo aumenta con la anchura de la ventana, que puede englobar reacciones parásitas (desprendimiento de gas, descomposición del electrolito); en baterías, las tensiones de corte fijan la capacidad accesible y la degradación. Ausente en 19 medidas v2 de 40. | R5, R4 |
| **Velocidad de barrido de potencial**<br/>`scan_rate`<br/>*solo si: voltamperometría* | mV/s | adquisición | En CV, la corriente capacitiva crece con la velocidad y la corriente difusiva con su raíz cuadrada; la capacidad obtenida de una CV disminuye cuando aumenta la velocidad. En electrocatálisis, una LSV demasiado rápida añade corriente capacitiva a la curva de polarización. Ausente en 30 medidas v2 de 40, es la casilla más omitida. | R1, R2 |
| **Densidad de corriente de carga-descarga o régimen C (y su base: por g de materia activa, por cm²)**<br/>`current_density`<br/>*solo si: medida galvanostática* | A/g | adquisición | La capacidad disminuye cuando aumenta la corriente (comportamiento a distintos regímenes); una capacidad sin corriente no es interpretable. El régimen C depende de la capacidad tomada como referencia (teórica o medida), que hay que indicar. Ausente en 24 medidas v2 de 40. | R3, R4 |
| **Protocolo de ciclado o de estabilidad: ciclos de formación, número de ciclos, reposo, regímenes sucesivos, duración de la cronopotenciometría**<br/>`cycling_protocol`<br/>*solo si: ciclado o ensayo de estabilidad* |  | adquisición | La retención de capacidad depende del número y el régimen de los ciclos de formación y de las tensiones de corte; una estabilidad de electrocatalizador de 10 h a 10 mA/cm² no es comparable con 1 000 ciclos de CV acelerados. Long et al. muestran que un protocolo fijado y unos ciclos de formación definidos son indispensables para comparar pilas de botón. | R4, R2 |
| **Velocidad de rotación del electrodo rotatorio (RDE, RRDE)**<br/>`rotation_rate`<br/>*solo si: electrodo rotatorio (RDE, RRDE)* | rpm | adquisición | La corriente limitada por la difusión varía como la raíz cuadrada de la velocidad de rotación (Levich); el análisis de Koutecky-Levich y el número de electrones exigen varias velocidades. Vista fuera de plantilla en 5 medidas v2. | R2 |
| **Corrección de la caída óhmica: resistencia no compensada (método: EIS, interrupción de corriente), porcentaje compensado, en línea o a posteriori**<br/>`ir_compensation` | % | tratamiento de datos | A 10–100 mA/cm², una resistencia no compensada de unos pocos ohmios desplaza el potencial decenas de mV: el sobrepotencial y la pendiente de Tafel publicados dependen de la corrección. Zheng (2023) recomienda indicar cómo se mide Ru y qué fracción se compensa; una compensación en línea del 100 % puede hacer oscilar el potenciostato. | R7, R2 |
| **Fórmula y base de cálculo de la capacidad o de la capacitancia específica (CV o GCD, masa de un electrodo o de los dos, exclusión de la caída IR, F/g o mAh/g)**<br/>`capacity_calculation_basis`<br/>*solo si: se comunica capacidad o capacitancia* |  | tratamiento de datos | Una capacitancia específica obtenida de una GCD con C = I·Δt/(m·ΔV) cambia en un factor 4 según se refiera a un electrodo o a la celda simétrica; Gogotsi y Penner recuerdan que una capacitancia en F/g solo tiene sentido para una respuesta capacitiva (V lineal en t) y que un material de tipo batería se describe en mAh/g. La fórmula debe ser explícita. | R5, R3 |
| **Normalización de la actividad electrocatalítica (área geométrica, masa, ECSA por Cdl, BET) y método de ECSA (intervalo no faradaico, velocidades, capacitancia específica de referencia)**<br/>`activity_normalization`<br/>*solo si: se comunica actividad electrocatalítica* |  | tratamiento de datos | La misma curva da clasificaciones de catalizadores distintas según la normalización; la ECSA por capacitancia de doble capa supone una capacitancia específica de referencia por cm² de superficie real, rara vez justificada para el material estudiado. Wei et al. piden declarar la normalización y el método de estimación de la superficie. | R2, R8 |

### Recomendados (4)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Potencial impuesto (cronoamperometría, impedancia, electrólisis) y su escala**<br/>`applied_potential` | V | adquisición | Una estabilidad o una eficiencia faradaica solo tienen sentido al potencial indicado; una impedancia de electrodo depende del potencial continuo al que se mide. Visto fuera de plantilla en 5 medidas v2. | R2, R6 |
| **Corrección de la corriente de fondo (resta de la corriente capacitiva, de la medida bajo N2, promedio de los barridos de ida y vuelta)**<br/>`background_correction` |  | tratamiento de datos | En ORR y OER, la corriente capacitiva de la capa y del soporte se suma a la corriente faradaica; Wei et al. recomiendan restar la curva bajo gas inerte o promediar los barridos para obtener la actividad intrínseca. | R2 |
| **Temperatura de la celda**<br/>`measurement_temperature` | °C | adquisición | La conductividad del electrolito, la cinética y los potenciales de equilibrio dependen de la temperatura; un ciclado de batería a 25 o a 45 °C da degradaciones distintas. Vista fuera de plantilla en 14 medidas v2, es el ajuste fuera de plantilla más frecuente. | R4 |
| **Número de electrodos o de celdas medidos y dispersión**<br/>`replicates` |  | adquisición | Long et al. muestran que la dispersión entre pilas de botón nominalmente idénticas es importante y exige varias celdas y una estadística; una sola celda no permite afirmar que un dopado mejora la retención en unos pocos puntos porcentuales. | R4 |

<details>
<summary>Qué aporta cada fuente (8)</summary>

- **R1**: Guía de la voltamperometría cíclica: papel de la velocidad de barrido, del electrolito soporte, de la referencia y su calibración, de la caída óhmica, y lectura de los voltamperogramas.
- **R2**: Protocolos para HER, HOR, OER y ORR: diseño de la celda, electrodos de referencia y contraelectrodos, preparación del electrodo de trabajo, corrección óhmica y de la corriente capacitiva, estimación de la superficie, actividades específicas y másicas de referencia.
- **R3**: Métodos de medida de supercondensadores: montaje de dos electrodos preferible al de tres, masa y espesor de electrodo comparables a un dispositivo real; un electrodo muy delgado o muy poco cargado sobrestima la capacidad.
- **R4**: Estandariza el ensamblaje de pilas de botón y los protocolos de ciclado (formación, regímenes, número de celdas); muestra que la reproducibilidad de las pilas de botón exige parámetros de ensamblaje fijados y estadística sobre varias celdas.
- **R5**: Editorial que recuerda que una capacitancia en F/g solo tiene sentido para un comportamiento capacitivo; un material de tipo batería se describe en mAh/g; criterios de forma de los voltamperogramas y de las curvas galvanostáticas.
- **R6**: Tutorial completo: linealidad y amplitud de la señal, estacionariedad, validación de los espectros (Kramers-Kronig), circuitos equivalentes y elementos de fase constante, ejemplos en energía y sensores.
- **R7**: Recomendaciones sobre la medida de la resistencia no compensada y la elección de la compensación (en línea o a posteriori, porcentaje): una corrección mal declarada cambia el sobrepotencial comunicado.
- **R8**: Perspectiva sobre la comparación equitativa de catalizadores (heterogéneos, moleculares, electrocatálisis): medidas en régimen cinético, normalización por centro, materiales de referencia, documentación y compartición de datos.

</details>
