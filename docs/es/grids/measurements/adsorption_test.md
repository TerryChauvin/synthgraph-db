<!-- langues --><p align="center"><a href="../../../en/grids/measurements/adsorption_test.md">English</a> · <a href="../../../../grilles/mesures/adsorption_test.md">Français</a> · <b>Español</b></p>

# Ensayo de adsorción en disolución (lote o columna): capacidad, cinética, isoterma, termodinámica

`adsorption_test` · [Volver a las plantillas de medida](README.md)

> Mide cuánto retiene un material de un contaminante o de una molécula en disolución.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 11 esenciales, 8 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Tran H. N. et al., Mistakes and inconsistencies regarding adsorption of contaminants from aqueous solutions: a critical review, Water Research 120 (2017) 88–116. | revisión | [DOI](https://doi.org/10.1016/j.watres.2017.04.014) | todavía no |
| R2 | Foo K. Y., Hameed B. H., Insights into the modeling of adsorption isotherm systems, Chemical Engineering Journal 156 (2010) 2–10. | revisión | [DOI](https://doi.org/10.1016/j.cej.2009.09.013) | todavía no |
| R3 | Lima E. C., Sher F., Guleria A., Saeb M. R., Anastopoulos I., Tran H. N., Hosseini-Bandegharaei A., Is one performing the treatment data of adsorption kinetics correctly?, Journal of Environmental Chemical Engineering 9 (2021) 104813. | artículo sobre el efecto de un parámetro | sin enlace | todavía no |
| R4 | Simonin J.-P., On the comparison of pseudo-first order and pseudo-second order rate laws in the modeling of adsorption kinetics, Chemical Engineering Journal 300 (2016) 254–263. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1016/j.cej.2016.04.079) | todavía no |
| R5 | Lima E. C., Hosseini-Bandegharaei A., Moreno-Piraján J. C., Anastopoulos I., A critical review of the estimation of the thermodynamic parameters on adsorption equilibria, Journal of Molecular Liquids (2019). | revisión | [enlace](https://typeset.io/papers/a-critical-review-of-the-estimation-of-the-thermodynamic-1tahe0dfmy) | todavía no |

## Explicación

Se pone en contacto una masa conocida de adsorbente con un volumen de disolución que contiene el soluto (colorante, ion metálico, fármaco, contaminante orgánico) a pH, temperatura y agitación fijos; tras la separación de fases, se determina la concentración restante. La capacidad q = (C0 − C)·V/m se sigue a lo largo del tiempo (cinética) y en función de la concentración en el equilibrio (isoterma), y después se ajusta con modelos (pseudoprimer y pseudosegundo orden, Langmuir, Freundlich…). Las magnitudes dependen de la dosis, la relación volumen/masa, el pH y la fuerza iónica, y los modelos linealizados introducen sesgos bien documentados.

**Qué abarca la plantilla.** Incluye: adsorción en lote y en columna de solutos en fase acuosa u orgánica, intercambio iónico medido por análisis, desorción y regeneración, punto de carga cero por deriva de pH, carga de una molécula bioactiva en un soporte. Excluye: la adsorción de gases y vapores (vapor_adsorption_test, BET), la degradación fotocatalítica (catalytic_test, aunque allí se mida el equilibrio en oscuridad), la liberación de una molécula cargada (release_test).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Capacidad de adsorción en el equilibrio o máxima (Langmuir)** `adsorption_capacity` | mg/g | qe = (C0 − Ce)·V/m; qmax obtenida del ajuste de Langmuir, válida si la meseta se alcanza experimentalmente. | R2, R1 |
| **Eficiencia de eliminación** `removal_efficiency` | % | 100·(C0 − Ce)/C0 en las condiciones declaradas (dosis, C0, volumen). | R1 |
| **Constantes cinéticas (pseudoprimer, pseudosegundo orden, difusión intrapartícula)** `kinetics_fit` | min⁻¹; g/(mg·min) | Ajuste no lineal de q(t); Simonin muestra que la elección del modelo por el R² de las formas linealizadas está sesgada. | R4, R3 |
| **Parámetros de isoterma (Langmuir KL, Freundlich KF y n, Sips, Temkin)** `adsorption_isotherm_fit` |  | Ajuste de qe(Ce) con las formas originales de los modelos (Foo y Hameed) y una función de error declarada. | R2, R1 |
| **ΔG°, ΔH°, ΔS° de adsorción** `thermodynamic_parameter` | kJ/mol | Van't Hoff sobre una constante de equilibrio adimensional, con al menos tres temperaturas. | R5 |
| **Tiempo de equilibrio** `adsorption_equilibrium_time` | min | Duración a partir de la cual q ya no varía más allá de la incertidumbre, leída en la cinética. | R3 |
| **Capacidad de intercambio iónico** `ion_exchange_capacity` | meq/g | Cantidad de ion fijada (o de ion liberado) por gramo en las condiciones declaradas. | R1 |
| **pH de carga cero (método de deriva de pH)** `point_of_zero_charge` |  | pH al que el pH final = pH inicial para una serie de suspensiones en un electrolito de fondo. | R1 |

## Ajustes

### Esenciales (11)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Soluto adsorbido (naturaleza, pureza, forma química o sal utilizada)**<br/>`adsorbate` |  | muestra | La capacidad depende de la molécula y de su especiación (Cr(VI) como cromato o dicromato según el pH, colorante catiónico o aniónico); la forma de la sal (nitrato, cloruro) aporta contraiones que compiten. | R1 |
| **Modo de ensayo (lote, columna de lecho fijo) y recipiente**<br/>`adsorption_mode` |  | instrumento | En lote se mide un equilibrio, en columna una capacidad dinámica hasta la ruptura, que depende del caudal y de la altura del lecho. Las dos magnitudes no son intercambiables. | R1 |
| **Masa o dosis de adsorbente (g/L)**<br/>`adsorbent_dose` | g/L | muestra | La capacidad q disminuye cuando aumenta la dosis (menos soluto por gramo), mientras que la eficiencia de eliminación aumenta: una eliminación del 99 % obtenida con 5 g/L no dice nada sobre la capacidad. Citada en 27 medidas v2 de 31. | R1 |
| **Concentración inicial (o intervalo para la isoterma)**<br/>`initial_concentration` | mg/L | adquisición | La capacidad aumenta con la concentración inicial hasta la saturación; la isoterma exige un intervalo que alcance la meseta, de lo contrario la qmax de Langmuir es una extrapolación. Citada en 27 medidas v2 de 31. | R2, R1 |
| **Volumen de disolución**<br/>`solution_volume` | mL | adquisición | Interviene directamente en q = (C0 − Ce)·V/m; sin él, una capacidad no puede recalcularse a partir de las concentraciones publicadas. Ausente en 16 medidas v2 de 31, es la casilla más omitida de la técnica. | R1 |
| **Tiempo de contacto (equilibrio) e instantes de muestreo en cinética**<br/>`contact_time` | min | adquisición | Una isoterma medida antes del equilibrio subestima las capacidades; la cinética debe cubrir la subida y la meseta con suficientes puntos para que el ajuste tenga sentido (Lima et al. 2021). Citado en 26 medidas v2 de 31. | R3, R4 |
| **pH inicial y final, reactivos de ajuste**<br/>`solution_ph` |  | adquisición | El pH gobierna la carga superficial del adsorbente (respecto a su punto de carga cero) y la especiación del soluto; el pH deriva durante el ensayo, de ahí el interés del pH final. Ausente en 13 medidas v2 de 31. | R1 |
| **Temperatura del ensayo (termostatizada o ambiente)**<br/>`temperature` | °C | adquisición | La adsorción depende de la temperatura, y las magnitudes termodinámicas se calculan a partir de isotermas a varias temperaturas; «temperatura ambiente» sin un valor no permite este cálculo. Ausente en 7 medidas v2 de 31. | R5 |
| **Agitación (tipo, velocidad)**<br/>`agitation` | rpm | adquisición | La velocidad de adsorción depende de la transferencia externa a través de la capa límite; una agitación débil ralentiza la cinética y cambia las constantes ajustadas. Citada en 26 medidas v2 de 31. | R1 |
| **Determinación de la concentración residual (UV-visible a una λ dada, ICP-OES, AAS, HPLC) e intervalo lineal**<br/>`concentration_assay` |  | tratamiento de datos | La precisión de q depende de la de C0 − Ce: cuando la eliminación es baja o total, la incertidumbre relativa se dispara. Una determinación UV debe mantenerse en el intervalo lineal (dilución) y verificar que el pH no desplaza λmax. Citado en todas las medidas v2. | R1 |
| **Ajuste de los modelos cinéticos y de isoterma: formas (no lineal o linealizada), función de error, criterio de elección**<br/>`fitting`<br/>*solo si: se ajusta un modelo de isoterma o cinético* |  | tratamiento de datos | Las formas linealizadas deforman los errores y favorecen el pseudosegundo orden (Simonin); Tran et al. señalan expresiones de modelos erróneas en la literatura. Se recomienda el ajuste no lineal con una función de error declarada y un criterio (R² ajustado, χ², AIC). | R4, R1, R2 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Fuerza iónica o sal añadida (naturaleza, concentración)**<br/>`added_salt` | mol/L | adquisición | Los iones en disolución apantallan las interacciones electrostáticas y compiten; una capacidad en agua pura no se traslada a un agua real. Visto fuera de plantilla en 1 medida v2. | R1 |
| **Separación de fases antes de la determinación (filtración: membrana y porosidad; centrifugación: velocidad, duración)**<br/>`phase_separation` |  | muestra | Un filtro puede adsorber el soluto o dejar pasar partículas finas de adsorbente que dispersan la luz en UV-visible; el método de separación condiciona la concentración medida. | R1 |
| **Calibración de la determinación (intervalo, R², blanco)**<br/>`calibration` |  | calibración | La recta de calibración en la misma matriz (pH, sal) fija la exactitud de las concentraciones residuales. Visto fuera de plantilla en 1 medida v2. | R1 |
| **Control sin adsorbente (pérdidas en el recipiente, el filtro, fotólisis)**<br/>`blank_reference` |  | calibración | El soluto puede adsorberse en el vidrio o el filtro, o degradarse con la luz; un control sin adsorbente resta estas pérdidas. | R1 |
| **Cálculo de las magnitudes termodinámicas: constante de equilibrio utilizada (adimensional) y conversión**<br/>`thermodynamic_calculation` |  | tratamiento de datos | ΔG° = −RT ln K exige una constante adimensional; usar KL en L/mg o Kd en mL/g sin conversión da valores erróneos, error frecuente señalado por Lima et al. (2019). | R5, R1 |
| **Columna: caudal, altura y masa del lecho, diámetro, concentración de alimentación**<br/>`flow_rate`<br/>*solo si: ensayo en columna (lecho fijo)* | mL/min | adquisición | La curva de ruptura y la capacidad dinámica dependen del tiempo de residencia y de la geometría del lecho; sin ellos, un tiempo de ruptura no es trasladable. | R1 |
| **Desorción y regeneración (eluyente, concentración, duración, número de ciclos)**<br/>`regeneration_procedure` |  | adquisición | La reutilización depende del eluyente (ácido, base, disolvente) y de la pérdida de masa en cada ciclo. Visto fuera de plantilla en 4 medidas v2. | R1 |
| **Número de repeticiones y barras de error**<br/>`replicates` |  | adquisición | Las capacidades obtenidas de pequeñas diferencias de concentración son inciertas; las repeticiones permiten juzgar la diferencia entre adsorbentes. Visto fuera de plantilla en 8 medidas v2. | R1 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Revisión crítica de los errores habituales de los ensayos de adsorción en disolución: formas erróneas de los modelos cinéticos y de isoterma, linealizaciones, cálculo de las magnitudes termodinámicas, puntos experimentales incoherentes, superficie específica mal medida.
- **R2**: Revisión muy citada de los modelos de isoterma (Langmuir, Freundlich, Temkin, Dubinin-Radushkevich, Sips, etc.), sus hipótesis y las funciones de error para el ajuste no lineal.
- **R3**: Recomendaciones para el tratamiento de los datos cinéticos de adsorción (ajuste no lineal, número de puntos, tiempo de equilibrio).
- **R4**: Muestra que la comparación habitual (R² de las formas linealizadas) favorece erróneamente el modelo de pseudosegundo orden; propone un análisis sin sesgo.
- **R5**: Revisión crítica del cálculo de ΔG, ΔH y ΔS de adsorción por van't Hoff: la constante de equilibrio debe ser adimensional; el uso de KL en L/mg da valores erróneos.

</details>
