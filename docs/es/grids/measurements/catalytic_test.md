<!-- langues --><p align="center"><a href="../../../en/grids/measurements/catalytic_test.md">English</a> · <a href="../../../../grilles/mesures/catalytic_test.md">Français</a> · <b>Español</b></p>

# Ensayo catalítico o fotocatalítico (fase líquida o gaseosa, en discontinuo o en continuo)

`catalytic_test` · [Volver a las plantillas de medida](README.md)

> Mide la conversión y la selectividad de una reacción, con o sin luz.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 17 esenciales, 8 recomendados |
| **Fuentes** | 7, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | revisión | [DOI](https://doi.org/10.1021/acscatal.6b00183) | todavía no |
| R2 | Hoque M. A., Guzman M. I., Photocatalytic activity: experimental features to report in heterogeneous photocatalysis, Materials (2018). | revisión | [enlace](https://pmc.ncbi.nlm.nih.gov/articles/PMC6213138/) | todavía no |
| R3 | Boudart M., Turnover rates in heterogeneous catalysis, Chemical Reviews 95 (1995) 661–666. | revisión | [enlace](https://typeset.io/pdf/turnover-rates-in-heterogeneous-catalysis-1ibj8wwjqm.pdf) | todavía no |
| R4 | Kisch H., Bahnemann D., Best practice in photocatalysis: comparing rates or apparent quantum yields?, Journal of Physical Chemistry Letters (2015). | revisión | sin enlace | todavía no |
| R5 | Madon R. J., Boudart M., Experimental criterion for the absence of artifacts in the measurement of rates of heterogeneous catalytic reactions, Industrial & Engineering Chemistry Fundamentals 21 (1982) 438–447. | artículo fundacional | [DOI](https://doi.org/10.1021/i100008a022) | todavía no |
| R6 | Buriak J. M., Kamat P. V., Schanze K. S., Best practices for reporting on heterogeneous photocatalysis, ACS Applied Materials & Interfaces 6 (2014) 11815–11816. | revisión | [DOI](https://doi.org/10.1021/am504389z) | todavía no |
| R7 | ISO 10678:2010, determinación de la actividad fotocatalítica de superficies en medio acuoso mediante degradación de azul de metileno (sustituida por la edición de 2024). | norma | [enlace](https://www.iso.org/standard/46019.html) | todavía no |

## Explicación

El material se pone en contacto con uno o varios reactivos en un reactor (discontinuo agitado, lecho fijo atravesado, fotorreactor) con temperatura, presión y, en fotocatálisis, iluminación controladas; se cuantifican reactivos y productos a lo largo del tiempo o a la salida. De ahí se obtienen conversión, selectividad, rendimiento, velocidad, frecuencia de recambio (TOF) y estabilidad. Estas magnitudes solo miden una propiedad del catalizador si el ensayo se realiza en régimen cinético (sin limitaciones de transferencia de calor ni de materia), si se hacen los blancos y si el balance de materia cierra; en fotocatálisis, la velocidad depende tanto del reactor y de la lámpara como del material.

**Qué cubre la plantilla.** Incluye: catálisis heterogénea en fase gaseosa o líquida, catálisis homogénea o soportada en discontinuo, fotocatálisis (degradación de contaminantes, producción de H2, reducción de CO2), foto-Fenton y activación de persulfato, ensayos de reciclado. Excluye: la electrocatálisis en celda (electrochemistry); la adsorción sin transformación (adsorption_test), que no obstante hay que medir en la oscuridad antes de cualquier fotocatálisis; la caracterización de la acidez (TPD_TPR).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Conversión, selectividad, rendimiento, velocidad de producción, TOF** `catalytic_performance` | % ; µmol/(g·h) ; s⁻¹ | Conversión = (n0 − n)/n0; selectividad = n(producto)·νC/Σ; TOF = velocidad molar/número de centros (Boudart); precisar tiempo, conversión y base de normalización. | R3, R1 |
| **Constante de velocidad aparente y orden** `kinetics_fit` | min⁻¹ | Ajuste de ln(C0/C) = k·t (pseudoprimer orden, Langmuir-Hinshelwood a baja concentración) o de una ley de orden n; depende del reactor, de la dosis y de la iluminación. | R2 |
| **Energía de activación aparente** `activation_energy` | kJ/mol | Pendiente de Arrhenius de ln k en función de 1/T en régimen cinético verificado. | R5 |
| **Rendimiento cuántico aparente** `apparent_quantum_yield` | % | Número de moléculas convertidas (× número de electrones necesarios) dividido por el número de fotones incidentes a la longitud de onda indicada, medido por actinometría o radiometría. | R4 |
| **Estabilidad en el reciclado o en continuo** `retention_stability` | % | Actividad en el ciclo n o tras t horas respecto a la actividad inicial, con determinación de la lixiviación. | R1 |
| **Magnitudes de activación (ΔH‡, ΔS‡) o termodinámicas de reacción** `thermodynamic_parameter` | kJ/mol | Ajuste de Eyring o de van 't Hoff sobre constantes medidas a varias temperaturas. | R1 |

## Ajustes

### Esenciales (17)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Reactor (discontinuo agitado, autoclave, lecho fijo, fotorreactor: geometría, material, ventana, distancia a la lámpara)**<br/>`reactor_type` |  | instrumento | En lecho fijo se mide una conversión en función del tiempo de contacto; en discontinuo, una evolución en el tiempo; en fotocatálisis, la geometría (espesor de suspensión, ventana de cuarzo o de vidrio, distancia) fija la fracción de fotones absorbidos. Kisch y Bahnemann subrayan que una velocidad fotocatalítica depende del reactor y no puede compararse entre laboratorios. | R1, R4 |
| **Masa o dosis de catalizador (g/L en suspensión, mg en lecho fijo) y contenido de fase activa**<br/>`catalyst_mass` | g/L | muestra | La velocidad global es proporcional a la masa mientras el régimen sea cinético; en fotocatálisis, por encima de una dosis óptima, la suspensión dispersa la luz y la velocidad se satura. El contenido de fase activa es necesario para la normalización por centro. Citada en 31 medidas v2 de 37. | R5, R2 |
| **Pretratamiento o activación del catalizador antes del ensayo (reducción, calcinación, secado, acondicionamiento)**<br/>`pretreatment` |  | muestra | Un catalizador metálico soportado no reducido antes del ensayo no tiene la misma fase activa; un fotocatalizador sin lavar conserva residuos orgánicos que también se degradan. Visto fuera de plantilla en 10 medidas v2. | R1 |
| **Concentración inicial del sustrato o composición de la alimentación (presiones parciales)**<br/>`reactant_concentration` | mg/L | adquisición | La velocidad depende de la concentración (orden de reacción); una degradación del 95 % en 60 min solo tiene sentido a una concentración inicial dada, y una concentración demasiado baja favorece el resultado. Citada en 31 medidas v2 de 37. | R2, R1 |
| **Disolvente o medio de reacción (agua, tampón, disolvente orgánico) y aditivos**<br/>`reaction_solvent`<br/>*solo si: reacción en fase líquida* |  | adquisición | El disolvente modifica la solubilidad de los reactivos (O2, H2), la competencia en la adsorción y la selectividad; en la fotocatálisis para producir H2, el agente de sacrificio (metanol, trietanolamina) aporta los electrones y debe tratarse como un reactivo. Visto fuera de plantilla en 4 medidas v2. | R1 |
| **Oxidante o correactivo (H2O2, persulfato, TBHP, O2): naturaleza y cantidad**<br/>`oxidant`<br/>*solo si: reacción de oxidación* |  | adquisición | En oxidación catalítica o en un proceso de tipo Fenton, el oxidante es un reactivo y su cantidad limita la conversión; un ensayo sin oxidante (blanco) muestra lo que corresponde al catalizador. Visto fuera de plantilla en 12 medidas v2, es el ajuste fuera de plantilla más frecuente de la técnica. | R1 |
| **Volumen de reacción (o caudal y volumen de lecho en continuo)**<br/>`reaction_volume` | mL | adquisición | Junto con la masa y la concentración, fija la cantidad de sustrato por gramo de catalizador y, por tanto, la velocidad específica; en fotocatálisis, el volumen iluminado y el volumen total pueden diferir. Citado en 29 medidas v2 de 37. | R2 |
| **Temperatura de reacción (y su medida en el medio o en el lecho)**<br/>`reaction_temperature` | °C | adquisición | La velocidad sigue una ley de Arrhenius; en fotocatálisis, la lámpara calienta el medio varios grados si el reactor no está termostatizado, lo que también acelera la reacción en disolución. Ausente en 14 medidas v2 de 37. | R1, R2 |
| **Presión total y presiones parciales (gas, autoclave)**<br/>`reaction_pressure`<br/>*solo si: reacción en fase gaseosa o a presión* | bar | adquisición | En una hidrogenación, una oxidación con O2 o una reacción en fase gaseosa, la presión fija la concentración del reactivo gaseoso y la velocidad; suele faltar cuando el gas se «burbujea». | R1 |
| **Lecho fijo: caudal de alimentación y velocidad espacial (GHSV, WHSV) o tiempo de contacto**<br/>`space_velocity`<br/>*solo si: reactor de flujo* | h⁻¹ | adquisición | En continuo, la conversión depende del tiempo de contacto; una conversión sin velocidad espacial no es una actividad. Para comparar velocidades intrínsecas hay que trabajar a baja conversión (régimen diferencial). | R1, R3 |
| **Duración del ensayo e instantes de muestreo**<br/>`reaction_time` | min | adquisición | La conversión y la selectividad evolucionan con el tiempo (productos secundarios, desactivación); un valor en un único instante no permite obtener una constante de velocidad ni comparar. Ausente en 12 medidas v2 de 37. | R2 |
| **Agitación (velocidad, tipo) en discontinuo**<br/>`agitation` | rpm | adquisición | En suspensión, una agitación insuficiente limita la transferencia de materia hacia las partículas y la velocidad medida pasa a ser la de la difusión; se comprueba mostrando que la velocidad no cambia al agitar más. Visto fuera de plantilla en 8 medidas v2. | R5, R1 |
| **Fotocatálisis: lámpara (tipo, potencia eléctrica), espectro, filtros (corte < 420 nm…), irradiancia o flujo de fotones a la altura de la muestra**<br/>`light_intensity`<br/>*solo si: ensayo fotocatalítico (con luz)* | mW/cm² | instrumento | La velocidad fotocatalítica es proporcional al flujo de fotones absorbidos a baja iluminación; la potencia eléctrica de la lámpara no dice nada de la irradiancia recibida. Un ensayo «con luz visible» sin filtro de corte puede deberse a la radiación UV de la lámpara. Ausente o incompleta en 19 medidas v2 de 37; Hoque y Guzman y el editorial de Buriak et al. la señalan como el primer dato que debe declararse. | R2, R6, R4 |
| **Fotocatálisis: duración del equilibrio de adsorción en la oscuridad antes de iluminar y cantidad adsorbida**<br/>`dark_adsorption_time`<br/>*solo si: ensayo fotocatalítico* | min | adquisición | Un colorante adsorbido desaparece de la disolución sin degradarse; sin equilibrio de adsorción en la oscuridad, y sin decirlo, parte de la «degradación» es adsorción. La norma ISO 10678 prevé este acondicionamiento. | R7, R2 |
| **Ensayos de control: sin catalizador, sin luz, soporte solo, sin oxidante, catalizador de referencia**<br/>`control_experiments` |  | adquisición | La fotólisis directa de un colorante, la descomposición térmica del H2O2 o la actividad del soporte pueden explicar parte de la conversión; Bligaard et al. recomiendan además un catalizador de referencia común (P25 en fotocatálisis) para situar los resultados. | R1, R2, R6 |
| **Cuantificación (UV-visible y longitud de onda, HPLC, GC, COT) y preparación de las muestras (filtración, centrifugación)**<br/>`concentration_assay` |  | tratamiento de datos | El seguimiento de un colorante por absorbancia solo mide la desaparición del cromóforo, no la mineralización; un intermedio que absorba a la misma longitud de onda falsea el porcentaje. La filtración de la muestra retira el catalizador, pero puede adsorber el sustrato. Citada en 33 medidas v2 de 37. | R2, R7 |
| **Definición y fórmula de las magnitudes (conversión, selectividad en base carbono, rendimiento, TOF, velocidad de producción) y balance de carbono**<br/>`performance_metric_definition` |  | tratamiento de datos | La selectividad puede calcularse sobre los productos detectados o sobre el reactivo convertido; sin balance de carbono, una selectividad del 100 % puede ocultar productos no detectados o un depósito de coque. Boudart define la TOF por centro y distingue el rendimiento espacio-temporal por centro. | R3, R1 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Fotocatálisis: medida del flujo de fotones (actinometría, radiómetro, medidor de potencia) para el rendimiento cuántico aparente**<br/>`photon_flux_measurement` |  | calibración | El rendimiento cuántico aparente (moléculas convertidas por fotón incidente) hace comparables ensayos realizados en reactores distintos; exige un flujo de fotones medido a la longitud de onda del ensayo. | R4, R2 |
| **pH del medio (inicial, ajustado, final)**<br/>`solution_ph` |  | adquisición | El pH modifica la carga superficial del catalizador y la especiación del sustrato y, por tanto, la adsorción y la velocidad; evoluciona durante una degradación. Visto fuera de plantilla en 3 medidas v2. | R2 |
| **Verificación del régimen cinético (criterio de Madon-Boudart, variación del tamaño de grano o de la agitación, criterio de Weisz-Prater)**<br/>`transport_limitation_test` |  | adquisición | Una velocidad limitada por la transferencia de materia o de calor no es una propiedad del catalizador; Madon y Boudart muestran que la velocidad por centro debe ser la misma en catalizadores con distinto contenido. Rara vez se hace en los artículos de materiales, pero es indispensable para una TOF. | R5, R3 |
| **Fotocatálisis: atrapadores de especies activas (naturaleza, concentración)**<br/>`radical_scavenger` | mM | adquisición | Los atrapadores (isopropanol para •OH, benzoquinona para O2•−, EDTA para los huecos) sirven para identificar la especie activa; deben indicarse su concentración y la ausencia de efecto propio (absorción de luz, reacción directa). Visto fuera de plantilla en 2 medidas v2. | R2 |
| **Patrón interno y calibración de los productos (GC, HPLC)**<br/>`internal_standard` |  | calibración | La conversión y la selectividad obtenidas de las áreas de los picos exigen factores de respuesta calibrados; un patrón interno corrige las variaciones de inyección. Visto fuera de plantilla en 4 medidas v2. | R1 |
| **Recuento de centros para la TOF (quimisorción, dispersión, contenido metálico por ICP, valoración)**<br/>`active_site_quantification` | µmol/g | tratamiento de datos | La TOF depende por completo del número de centros supuesto: referida al metal total, subestima la actividad por centro superficial; referida a una dispersión medida, se acerca a ella. Debe indicarse el método de recuento. | R3, R1 |
| **Reciclado: recuperación del catalizador, lavado, secado o recalcinación entre ciclos, número de ciclos, pérdida de masa**<br/>`regeneration_procedure` |  | adquisición | Una actividad estable durante cinco ciclos solo tiene sentido si se indican la masa recuperada y el tratamiento entre ciclos; la lixiviación de la fase activa (análisis del filtrado, ensayo de filtración en caliente) distingue la catálisis heterogénea de la homogénea. | R1 |
| **Número de ensayos repetidos y barras de error**<br/>`replicates` |  | adquisición | Las velocidades fotocatalíticas varían varios puntos porcentuales de un ensayo a otro (posición de la lámpara, envejecimiento); Hoque y Guzman cuentan la reproducibilidad entre los cuatro elementos que deben comunicarse. | R2 |

<details>
<summary>Lo que aporta cada fuente (7)</summary>

- **R1**: Perspectiva sobre la comparación equitativa de catalizadores (heterogéneos, moleculares, electrocatálisis): medidas en régimen cinético, normalización por centro, materiales de referencia, documentación y compartición de datos.
- **R2**: Lista de elementos que deben declararse en fotocatálisis: caracterización del material, evaluación de la actividad (fuente, irradiancia, geometría, controles), estabilidad y reproducibilidad, mecanismo; señala las incoherencias habituales de la bibliografía.
- **R3**: Define la frecuencia de recambio (TOF, s−1) referida al número de centros y la distingue del rendimiento espacio-temporal por centro; subraya que el recuento de centros debe ser explícito.
- **R4**: Aboga por comparar rendimientos cuánticos aparentes (moléculas convertidas por fotón incidente) en lugar de velocidades, que dependen del reactor y de la lámpara.
- **R5**: Criterio de Madon-Boudart: la velocidad por centro debe ser la misma en catalizadores con distinto contenido de fase activa; en caso contrario, las limitaciones de transferencia de calor o de materia falsean la medida.
- **R6**: Editorial de revista que fija lo que un artículo de fotocatálisis heterogénea debe declarar (fuente de luz, ensayos de control, rendimiento cuántico) para ser evaluado.
- **R7**: Ensayo normalizado de degradación de azul de metileno bajo UV: acondicionamiento en la oscuridad, irradiancia UV fijada, seguimiento por absorbancia; excluye la actividad bajo luz visible.

</details>
