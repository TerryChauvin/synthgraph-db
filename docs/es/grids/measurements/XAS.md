<!-- langues --><p align="center"><a href="../../../en/grids/measurements/XAS.md">English</a> · <a href="../../../../grilles/mesures/XAS.md">Français</a> · <b>Español</b></p>

# Espectroscopía de absorción de rayos X (XANES y EXAFS)

`XAS` · [Volver a las plantillas de medida](README.md)

> Da el estado de oxidación y los vecinos de un elemento elegido, casi siempre en un sincrotrón.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 10 esenciales, 8 recomendados |
| **Fuentes** | 6, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Newville M., Fundamentals of XAFS, Reviews in Mineralogy and Geochemistry 78 (2014) 33–74. | revisión | [DOI](https://doi.org/10.2138/rmg.2014.78.2) | todavía no |
| R2 | Calvin S., XAFS for Everyone, CRC Press, 2013. | libro de referencia | [enlace](https://www.crcpress.com/9781439878637) | todavía no |
| R3 | Ravel B., Newville M., ATHENA, ARTEMIS, HEPHAESTUS: data analysis for X-ray absorption spectroscopy using IFEFFIT, Journal of Synchrotron Radiation 12 (2005) 537–541. | artículo fundacional | [DOI](https://doi.org/10.1107/S0909049505012719) | todavía no |
| R4 | International XAFS Society, Report of the International XAFS Society Standards and Criteria Committee, adopté le 25 julio 2000. | recomendación | [enlace](https://docs.xrayabsorption.org/StandardsCriteria_Reports/StandardsCriteria_2000.pdf) | todavía no |
| R5 | International XAFS Society Standards and Criteria Committee, Error Reporting Recommendations: A Report, adopté le 26 julio 2000. | recomendación | [enlace](https://docs.xrayabsorption.org/StandardsCriteria_Reports/SC00_error_reporting.pdf) | todavía no |
| R6 | Kraft S., Stümpel J., Becker P., Kuetgens U., High resolution x-ray absorption spectroscopy with absolute energy calibration for the determination of absorption edge energies, Review of Scientific Instruments 67 (1996) 681–687. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1063/1.1146657) | todavía no |

## Explicación

Se mide el coeficiente de absorción μ(E) de un elemento barriendo la energía de los fotones X (radiación sincrotrón casi siempre) alrededor y por encima de un borde de absorción (K, L3…). La región del borde (XANES, unas decenas de eV) informa sobre el estado de oxidación y la geometría de coordinación; las oscilaciones más allá (EXAFS, hasta varios centenares de eV) dan, por ajuste a trayectorias de dispersión calculadas, el número de vecinos, las distancias y el desorden en torno al átomo absorbente. La medida promedia todos los átomos del elemento sondeado, cristalizados o no.

**Qué abarca la plantilla.** Incluye: XANES y EXAFS en transmisión, fluorescencia o rendimiento de electrones, medidas in situ y operando, espectros de laboratorio. Excluye: XPS (fotoemisión, superficie), dispersión total y PDF (plantilla total_scattering_pdf), XMCD y RIXS (se tratarán como variantes si aparecen). La composición global se mide por elemental_analysis, no por el salto de absorción.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Característica de un espectro XANES o EXAFS (preborde, línea blanca, número de coordinación, distancia, σ²)** `xas_feature` | eV, Å, sin unidad | XANES: posición y área del preborde, posición y altura de la línea blanca tras la normalización. EXAFS: N, R, σ² y ΔE0 obtenidos del ajuste de χ(k) con la ecuación EXAFS sobre trayectorias calculadas (FEFF). Hipótesis: modelo estructural pertinente, S0² transferible desde la referencia, armonicidad de las vibraciones; N y σ² correlacionados, incertidumbres típicas del 10 al 20 % en N. Una distancia leída directamente en la transformada de Fourier no es una distancia interatómica (desfase). | R1, R3, R5 |
| **Estado de oxidación medio del elemento absorbente** `oxidation_state` |  | Interpolación de la posición del borde (E0 definido de forma constante) entre referencias de estados conocidos, o combinación lineal de espectros de referencia. Hipótesis: relación lineal entre la posición del borde y el estado de oxidación a geometría comparable (los cambios de coordinación también desplazan el borde), calibración de energía común. Da un promedio sobre todos los átomos del elemento. | R2, R1, R6 |
| **Indicio de vacantes de oxígeno en torno al metal** `oxygen_vacancy_evidence` |  | Disminución del número de coordinación metal–oxígeno ajustado o cambio de forma del preborde. Hipótesis fuerte: N está correlacionado con σ² y con S0², y una disminución de N puede reflejar desorden o el tamaño de las partículas (átomos superficiales) más que vacantes; debe contrastarse con otra prueba. | R1, R5 |

## Ajustes

### Esenciales (10)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Elemento y borde medidos (K, L3, L2…)**<br/>`edge` |  | adquisición | El borde fija la energía, la profundidad de penetración y la naturaleza de las transiciones: un borde K de metal 3d sondea los estados p (preborde cuadrupolar y dipolar según la centrosimetría), un borde L3 sondea directamente los estados d. Los espectros de dos bordes de un mismo elemento no se pueden comparar. El borde siempre se indica en la muestra v2 (5 medidas de 5). | R1, R2 |
| **Línea de luz, anillo y fuente (imán de curvatura, ondulador), o fuente de laboratorio**<br/>`beamline` |  | instrumento | La línea fija el flujo, la resolución en energía, el tamaño del haz y los detectores disponibles; es la forma más breve de describir el instrumento cuando falta lo demás. Dos líneas distintas dan, para una misma lámina de referencia, formas de espectro ligeramente diferentes, de ahí el interés de nombrarla. Se indica en 4 medidas v2 de 5. | R4, R1 |
| **Modo de detección (transmisión, fluorescencia con tipo de detector, rendimiento total de electrones)**<br/>`xas_detection_mode` |  | adquisición | La transmisión es adecuada para muestras concentradas de espesor apropiado; la fluorescencia para elementos diluidos, pero sufre autoabsorción en muestras concentradas, que aplasta las oscilaciones EXAFS y la línea blanca; el rendimiento de electrones solo sondea unos pocos nanómetros de superficie. Un mismo material puede así dar números de coordinación distintos según el modo. El modo se indica a menudo, pero no el detector ni la corrección de autoabsorción. | R1, R2 |
| **Preparación (pastilla diluida en BN o celulosa, masa, espesor o salto de absorción buscado, uniformidad, celda in situ)**<br/>`sample_preparation` |  | muestra | En transmisión, se necesita un salto de absorción Δμt próximo a 1 y una absorción total μt inferior a unos 4, sobre un espesor uniforme y sin agujeros; unos granos demasiado gruesos o una pastilla heterogénea deforman la amplitud EXAFS (efecto de espesor). Newville da el orden de magnitud del espesor útil (7 µm para Fe metálico, 10 a 25 µm para muchos óxidos). La preparación solo se describe en 3 medidas v2 de 5. | R1, R2 |
| **Calibración en energía (lámina de referencia medida simultáneamente, energía asignada, criterio: primer punto de inflexión)**<br/>`calibration_reference` | eV | calibración | La posición del borde sirve para deducir el estado de oxidación, con desplazamientos de 1 a 3 eV por unidad de carga: una deriva del monocromador de unas décimas de eV basta para falsear la conclusión. Lo habitual es medir al mismo tiempo una lámina metálica y ajustar su primer punto de inflexión a un valor tabulado; los propios valores tabulados varían (Kraft et al. encuentran, por ejemplo, 7110,75 eV para la lámina de Fe, distinto de las tablas antiguas). Hay que indicar por tanto la referencia y el valor adoptado; la calibración se cita como ajuste fuera de plantilla en 6 medidas v2. | R6, R3, R1 |
| **Intervalo en energía y en k (k máximo aprovechable)**<br/>`scan_range` | eV o Å−1 | adquisición | El intervalo en k fija la resolución en distancia (ΔR ≈ π/2Δk) y el número de parámetros ajustables (Nidp ≈ 2ΔkΔR/π): dos distancias próximas solo se separan con un k máximo suficiente (12–14 Å−1). Un espectro detenido en 10 Å−1 no permite las mismas conclusiones. El intervalo a menudo solo se indica para la transformada de Fourier, no para la adquisición. | R1, R5 |
| **Normalización (intervalos de preborde y posborde, orden de los polinomios, definición de E0)**<br/>`xas_normalization` | eV | tratamiento de datos | La altura de la línea blanca, la intensidad de los prebordes y las fracciones obtenidas por combinación lineal dependen de las rectas de preborde y posborde elegidas; E0 (primer punto de inflexión, media altura del salto o máximo de la derivada) cambia de 1 a 2 eV según la definición. Una posición de borde dada sin su definición no se puede comparar con otra. Estas elecciones se omiten casi siempre. | R1, R3 |
| **Transformada de Fourier (intervalo en k, ponderación k^n, ventana y dk, intervalo en R ajustado)**<br/>`ft_window`<br/>*solo si: análisis EXAFS* | Å−1, Å | tratamiento de datos | La forma y la posición de los picos de \|χ(R)\| dependen de la ponderación (k1, k2, k3) y de la ventana; las distancias leídas en la transformada están desplazadas de 0,3 a 0,5 Å por la fase y no son distancias interatómicas. El intervalo ajustado fija el número de puntos independientes. Las recomendaciones de la IXAS piden indicar estos intervalos; a menudo faltan. | R5, R1 |
| **Ajuste EXAFS (modelo estructural y trayectorias FEFF, S0² y su fuente, parámetros libres y restringidos, Nidp, factor R, χ² reducido) o combinación lineal XANES**<br/>`fitting`<br/>*solo si: análisis EXAFS o combinación lineal* |  | tratamiento de datos | Los números de coordinación dependen de S0² (fijado con una referencia o ajustado) y están correlacionados con σ²; las distancias dependen de ΔE0. Un ajuste con más parámetros libres que puntos independientes no tiene sentido, de ahí que la IXAS pida indicar el factor R, el χ² reducido y las incertidumbres. El ajuste se menciona en 11 líneas v2, pero rara vez con sus restricciones. | R5, R3, R1 |
| **Compuestos de referencia (óxidos, sales, lámina metálica) medidos en las mismas condiciones**<br/>`reference_compounds`<br/>*solo si: comparación con compuestos de referencia* |  | calibración | El estado de oxidación se deduce situando el borde de la muestra entre los de referencias de estado conocido, y las combinaciones lineales requieren referencias de todas las especies presentes; una referencia ausente o medida en otra línea falsea las fracciones. La elección de las referencias rara vez se justifica en los artículos de materiales. | R2, R1 |

### Recomendados (8)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Monocromador (cristal y reflexión, por ejemplo Si(111) o Si(311))**<br/>`monochromator` |  | instrumento | La reflexión del cristal fija la resolución en energía: Si(311) resuelve mejor los prebordes que Si(111), a costa del flujo. Las intensidades y anchuras de preborde, utilizadas para juzgar la simetría del sitio y el estado de oxidación, dependen de esta resolución, como muestran Kraft et al. con un monocromador de cuatro reflexiones. Rara vez se indica, y la línea sirve de indicación implícita. | R6, R1 |
| **Rechazo de armónicos (espejos, desajuste del segundo cristal)**<br/>`harmonic_rejection` |  | instrumento | Los armónicos (a menudo el tercero con Si(111)) atraviesan la muestra sin absorberse en el borde: reducen la amplitud aparente de las oscilaciones EXAFS y la altura de la línea blanca, lo que hace subestimar los números de coordinación. Newville lo incluye entre los errores sistemáticos que degradan el EXAFS. Rara vez se indica fuera de los artículos de especialistas. | R1 |
| **Temperatura de medida**<br/>`measurement_temperature` | K | adquisición | El desorden térmico aumenta el factor de Debye-Waller σ² y amortigua las oscilaciones a k alto; una medida a 10–80 K muestra capas lejanas que ya no se ven a temperatura ambiente. Como σ² y el número de coordinación están muy correlacionados en el ajuste, comparar dos muestras medidas a temperaturas diferentes puede hacer creer en un cambio de coordinación. | R1, R2 |
| **Atmósfera o condiciones in situ durante la medida (aire, gas, potencial, celda)**<br/>`atmosphere` |  | muestra | Un catalizador reducido o un electrodo litiado se oxidan al aire en unos minutos, y el haz intenso de un ondulador puede reducir ciertos iones (fotorreducción). El estado de oxidación medido solo es el del material junto con sus condiciones de medida; las medidas in situ deben indicar el gas, la temperatura y la celda. | R1, R4 |
| **Paso de muestreo (preborde, XANES, EXAFS) y tiempo de conteo**<br/>`scan_step` | eV | adquisición | Se necesita un paso de 0,2 a 0,5 eV en el XANES para describir los prebordes; un paso más grueso alisa los detalles. En el EXAFS, el muestreo suele ser constante en k (unos 0,05 Å−1) y el tiempo de conteo crece con k para compensar la amortiguación. Estas elecciones fijan el ruido a k alto, y por tanto la fiabilidad de las capas lejanas. | R1 |
| **Número de espectros promediados y control de su reproducibilidad**<br/>`number_of_scans` |  | adquisición | Promediar varios barridos reduce el ruido estadístico, y comparar los barridos sucesivos revela una deriva o una fotorreducción bajo el haz. ATHENA ofrece para ello el alineamiento y la fusión con desviación típica punto por punto. El número de barridos rara vez se indica. | R3, R1 |
| **Extracción de χ(k) (algoritmo, Rbkg, ponderación en k, intervalo de la spline)**<br/>`exafs_background_removal` | Å | tratamiento de datos | El fondo atómico restado (spline AUTOBK con un radio Rbkg típicamente de alrededor de 1 Å) determina lo que queda a R baja: un Rbkg demasiado grande se come la primera capa, demasiado pequeño deja picos parásitos. La elección la describen Ravel y Newville para ATHENA; condiciona la amplitud de la primera capa. | R3, R1 |
| **Programas de tratamiento y de cálculo (ATHENA, ARTEMIS, Larch, versión de FEFF)**<br/>`software` |  | tratamiento de datos | Los algoritmos de normalización y de fondo y las trayectorias teóricas cambian de un programa o de una versión de FEFF a otra; Ravel y Newville insisten en la publicación completa de los parámetros de análisis para que un tercero pueda rehacerlo. El programa se cita a menudo, la versión de FEFF rara vez. | R3 |

<details>
<summary>Lo que aporta cada fuente (6)</summary>

- **R1**: Capítulo de referencia (prepublicación del autor accesible): principio, ecuación EXAFS, modos de medida, preparación de muestras en transmisión (Δμt ≈ 1, μt < 4), errores sistemáticos, análisis. Sirve de base para toda la plantilla.
- **R2**: Manual completo de XANES y EXAFS (preparación, modos, referencias, ajuste, estudios de caso); segunda edición en 2024.
- **R3**: Programas de referencia para la calibración, el alineamiento, la fusión, la normalización, la extracción del fondo y el ajuste sobre trayectorias FEFF; aboga por la publicación completa de los parámetros de análisis.
- **R4**: Recomendaciones de la sociedad científica sobre las líneas de luz, el análisis de datos y la presentación de las medidas XAFS.
- **R5**: Terminología y métodos comunes para estimar e indicar las incertidumbres de los ajustes EXAFS (puntos independientes, factor R, χ² reducido).
- **R6**: Calibración absoluta en energía y nueva medida de las energías de borde de láminas metálicas; muestra las diferencias con los valores tabulados y el efecto de la resolución del monocromador.

</details>
