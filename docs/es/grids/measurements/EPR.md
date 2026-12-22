<!-- langues --><p align="center"><a href="../../../en/grids/measurements/EPR.md">English</a> · <a href="../../../../grilles/mesures/EPR.md">Français</a> · <b>Español</b></p>

# Resonancia paramagnética electrónica (EPR, ESR) en onda continua

`EPR` · [Volver a las plantillas de medida](README.md)

> Detecta los electrones desapareados: radicales, vacantes, iones de metales de transición.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 10 recomendados |
| **Fuentes** | 4, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Weil J. A., Bolton J. R., Electron Paramagnetic Resonance: Elementary Theory and Practical Applications, 2.ª edición, Wiley-Interscience, Hoboken, 2007. | libro de referencia | [enlace](https://www.wiley-vch.de/en/areas-interest/natural-sciences/electron-paramagnetic-resonance-978-0-471-75496-1) | todavía no |
| R2 | Stoll S., Schweiger A., EasySpin, a comprehensive software package for spectral simulation and analysis in EPR, Journal of Magnetic Resonance 178 (2006) 42–55. | artículo fundacional | [DOI](https://doi.org/10.1016/j.jmr.2005.08.013) | todavía no |
| R3 | Eaton G. R., Eaton S. S., Barr D. P., Weber R. T., Quantitative EPR, Springer, Vienne, 2010. | libro de referencia | [DOI](https://doi.org/10.1007/978-3-211-92948-3) | todavía no |
| R4 | Kon H., Recommendation for EPR/ESR nomenclature and conventions for presenting experimental data in publications (Recommendations 1989), Pure and Applied Chemistry 61 (1989) 2195–2200. | recomendación | [DOI](https://doi.org/10.1351/pac198961122195) | todavía no |

## Explicación

Una muestra que contiene especies con electrones desapareados (iones de metales de transición y de tierras raras, radicales, electrones atrapados, vacantes cargadas) se coloca en una cavidad resonante sometida a una microonda de frecuencia fija (banda X hacia 9,4 GHz, Q hacia 34 GHz); se barre el campo magnético y se registra, por detección síncrona de una modulación de campo, la derivada de la absorción. La posición (factor g), las estructuras hiperfinas y finas y la forma de las líneas identifican la especie y su entorno; la integral doble, comparada con un patrón, da el número de espines.

**Qué abarca la plantilla.** Incluye: EPR en onda continua en bandas X y Q, a temperatura ambiente o criogénica, bajo irradiación (foto-EPR), con captura de radicales (DMPO, TEMP), cuantificación de espines. Excluye: EPR pulsada (ESEEM, HYSCORE, DEER) y doble resonancia (ENDOR), que se tratarán como variantes si aparecen; RMN (plantilla NMR); magnetometría (plantilla magnetometry).

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Parámetros de estructura fina (D, E) de un centro de alto espín** `epr_zfs_parameter` | MHz o cm−1 | Obtenidos por simulación del espectro de polvo con un hamiltoniano de espín que incluye el término de estructura fina (EasySpin); hipótesis: espín y simetría del centro, distribución de D y E, anchuras. El signo de D suele requerir una medida a baja temperatura o a alta frecuencia. | R2, R1 |
| **Estado de oxidación o de espín de un ion paramagnético** `oxidation_state` |  | Deducido de la presencia de una señal característica (Cu2+ con cuatro líneas hiperfinas, Fe3+ a g ≈ 4,3, Mn2+ con seis líneas, Ti3+ por debajo de g = 2) y de su ausencia en los estados diamagnéticos o silenciosos en EPR. Hipótesis: temperatura suficientemente baja para ver la especie, sin saturación; la ausencia de señal no prueba la ausencia del ion. | R1 |
| **Señal atribuida a vacantes de oxígeno o electrones atrapados** `oxygen_vacancy_evidence` |  | Línea isótropa hacia g ≈ 2,00 atribuida a electrones atrapados en vacantes; su intensidad relativa sirve de indicador de concentración. Atribución discutida (radicales carbonados, O2−, centros de superficie dan señales parecidas): hacen falta g medido con patrón, temperatura y potencia, e idealmente una cuantificación de espines. | R1, R3 |
| **Factor g** `g_factor` | sin unidad |  |  |
| **Concentración de espines** `spin_concentration` | espines/g |  |  |

## Ajustes

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Frecuencia de microondas medida (banda)**<br/>`microwave_frequency` | GHz | adquisición | El factor g se calcula mediante g = hν/(μB·B): sin la frecuencia medida con un frecuencímetro, un campo de resonancia no da g. Cambiar de banda separa los efectos de g (que varían con el campo) de los acoplamientos hiperfinos (que no dependen de él). Indicada en las 2 medidas v2. | R1, R4 |
| **Potencia de microondas (o atenuación)**<br/>`microwave_power` | mW | adquisición | La señal crece como la raíz de la potencia mientras la especie no esté saturada; más allá, se estanca y luego se ensancha, y las especies de relajación lenta (radicales, electrones atrapados a baja temperatura) desaparecen frente a las demás. Una cuantificación o una comparación de intensidades requiere una potencia por debajo de la saturación, verificada con una curva de saturación (Eaton et al.). Indicada en 2 medidas v2 (fuera de plantilla). | R3, R4 |
| **Amplitud de modulación del campo**<br/>`modulation_amplitude` | G o mT | adquisición | Una amplitud de modulación demasiado grande frente a la anchura de línea deforma y ensancha la línea y borra las estructuras hiperfinas; una amplitud demasiado pequeña reduce la señal. La intensidad varía con la amplitud, de modo que dos espectros solo se comparan a igual amplitud. La recomendación IUPAC pide indicarla; indicada en 2 medidas v2 (fuera de plantilla). | R3, R4 |
| **Temperatura de medida (y modo de regulación)**<br/>`measurement_temperature` | K | adquisición | La intensidad de un paramagnético varía como 1/T (ley de Curie); muchos iones (Co2+, Ti3+, Fe2+…) tienen una relajación tan rápida que solo son visibles a 4–77 K; la saturación también depende de la temperatura. Un espectro a temperatura ambiente y otro a 77 K no comparan las mismas especies. Indicada en las 2 medidas v2. | R1, R4 |
| **Patrón de campo y de g (DPPH, Mn2+ en MgO, gausímetro)**<br/>`calibration_reference` |  | calibración | El campo que muestra el electroimán no es exacto a menos de unos pocos gauss sin calibración; las señales de vacantes o de electrones atrapados cerca de g = 2,00 se distinguen por diferencias de unas pocas milésimas, del orden del error de ajuste. La recomendación IUPAC pide el método de medida de g y su incertidumbre. | R4, R1 |

### Recomendados (10)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Espectrómetro y cavidad (tipo de resonador, factor de calidad)**<br/>`instrument_model` |  | instrumento | El resonador (rectangular, cilíndrico, de doble cavidad) fija la distribución del campo de microondas B1 y del campo de modulación en la muestra, y por tanto la intensidad por espín: Eaton et al. lo consideran un factor principal de la cuantificación. La recomendación IUPAC de Kon pide precisar el tipo de resonador. | R3, R4 |
| **Frecuencia de modulación**<br/>`modulation_frequency` | kHz | adquisición | 100 kHz es lo habitual; para líneas muy finas, la frecuencia de modulación añade bandas laterales y ensancha la línea. También interviene en la respuesta del detector, y por tanto en la cuantificación. | R3 |
| **Intervalo de campo barrido (centro y anchura)**<br/>`field_range` | G o mT | adquisición | Las especies de alto espín (Fe3+ a g ≈ 4,3, Mn2+ con sus transiciones prohibidas, centros con estructura fina) se extienden a lo largo de miles de gauss; un barrido estrecho centrado en g ≈ 2 no las ve y no permite concluir que están ausentes. La doble integración requiere líneas base a cada lado de la señal. Indicado en 2 medidas v2 (fuera de plantilla). | R1, R3 |
| **Constante de tiempo, tiempo de conversión y número de barridos**<br/>`signal_time_constant` | ms | adquisición | Una constante de tiempo demasiado larga frente a la duración del barrido de una línea la desplaza y la deforma; el filtrado es uno de los elementos que la recomendación IUPAC pide indicar. El número de barridos fija el ruido, y por tanto el límite de detección de las especies minoritarias. | R4, R3 |
| **Patrón de concentración de espines (naturaleza, cantidad, misma geometría y mismos ajustes)**<br/>`spin_quantification_standard` | espines | calibración | El número de espines se deduce de la relación entre las integrales dobles de la muestra y de un patrón medido en el mismo tubo, en la misma posición y con los mismos ajustes; Eaton et al. detallan la elección del patrón, la posición en la cavidad y las correcciones de espín y de temperatura. Esencial cuando se da una concentración de espines o de vacantes. | R3 |
| **Preparación (masa, altura en el tubo, dilución, disolvente congelado, desgasificación)**<br/>`sample_preparation` |  | muestra | La masa y la altura de muestra en la cavidad condicionan la intensidad, y un polvo conductor o un disolvente polar (agua) absorben las microondas y reducen el factor de calidad. Para comparar intensidades entre muestras se necesita la masa; rara vez se indica. | R3, R4 |
| **Tubo o celda (cuarzo, diámetro, celda plana para disoluciones acuosas)**<br/>`sample_container` |  | muestra | Un tubo de vidrio corriente da él mismo una señal; un tubo demasiado ancho cargado de agua destruye la resonancia de la cavidad. El diámetro fija además el volumen activo, y por tanto la sensibilidad y la cuantificación. | R3 |
| **Irradiación in situ (fuente, longitud de onda, potencia, duración) para la foto-EPR**<br/>`in_situ_irradiation`<br/>*solo si: EPR bajo irradiación (foto-EPR)* |  | adquisición | En fotocatálisis, las señales de electrones atrapados (Ti3+) o de huecos aparecen bajo irradiación y decaen al detenerla: su intensidad depende de la fuente, la potencia y el tiempo de irradiación antes de la medida. Sin estos ajustes, el efecto de un dopado sobre la separación de cargas no se puede comparar. | R1 |
| **Trampa de espín (DMPO, TEMP, BMPO): concentración, disolvente, tiempo antes de la medida**<br/>`spin_trap` | mmol/L | muestra | Los aductos DMPO–OH o DMPO–OOH sirven para identificar las especies activas; su señal depende de la concentración de trampa, del disolvente (agua o metanol para el superóxido), del tiempo de irradiación y de la estabilidad del aducto. Una señal DMPO–OH también puede proceder de la descomposición de otros aductos. Esencial para cualquier conclusión sobre los radicales formados. | R1 |
| **Simulación o ajuste de los espectros (hamiltoniano de espín, programa, parámetros ajustados)**<br/>`fitting` |  | tratamiento de datos | Los valores de g, los acoplamientos hiperfinos y los parámetros de estructura fina (D, E) de un polvo no se leen directamente en la derivada: proceden de una simulación, hoy a menudo con EasySpin. El modelo (espín, isótopos, anchuras, distribución de parámetros) debe indicarse para que los valores puedan reproducirse. | R2, R1 |

<details>
<summary>Lo que aporta cada fuente (4)</summary>

- **R1**: Manual de referencia: factor g, acoplamientos hiperfinos, estructura fina, efectos de la temperatura y de la relajación, aplicaciones en química. Base para toda la plantilla.
- **R2**: Programa de simulación de espectros EPR en disolución y en estado sólido, utilizado para obtener g, A, D y E de los espectros de polvo.
- **R3**: Obra sobre la cuantificación: elección del patrón, resonador (Q, B1, campo de modulación), saturación por potencia, posición de la muestra, ajustes de adquisición.
- **R4**: Recomendación IUPAC sobre la terminología y los datos que deben darse en una publicación de EPR: matriz y concentración, temperatura y su regulación, resonador, frecuencia, potencia y saturación, modulación, método de medida de g e incertidumbre, filtrado.

</details>
