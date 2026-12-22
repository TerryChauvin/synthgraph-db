<!-- langues --><p align="center"><a href="../../../en/grids/measurements/neutron_diffraction.md">English</a> · <a href="../../../../grilles/mesures/neutron_diffraction.md">Français</a> · <b>Español</b></p>

# Difracción de neutrones en polvo (longitud de onda fija o tiempo de vuelo)

`neutron_diffraction` · [Volver a las plantillas de medida](README.md)

> Localiza los átomos ligeros y el orden magnético, que los rayos X ven mal.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 6 esenciales, 7 recomendados |
| **Fuentes** | 8, de las cuales 0 contrastadas con Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| N1 | Copley J. R. D., The Fundamentals of Neutron Powder Diffraction, NIST Recommended Practice Guide, NIST Special Publication 960-2, 2001. | libro de referencia | [DOI](https://doi.org/10.6028/NBS.SP.960-2) | todavía no |
| N2 | Kisi E. H., Howard C. J., Applications of Neutron Powder Diffraction, Oxford University Press, Oxford, 2008. | libro de referencia | sin enlace | todavía no |
| N3 | Sears V. F., Neutron scattering lengths and cross sections, Neutron News 3(3) (1992) 26–37 ; table reprise par le NIST Center for Neutron Research. | libro de referencia | [enlace](https://www.ncnr.nist.gov/resources/n-lengths/list.html) | todavía no |
| N4 | McCusker L. B., Von Dreele R. B., Cox D. E., Louër D., Scardi P., Rietveld refinement guidelines, Journal of Applied Crystallography 32 (1999) 36–50 (Commission on Powder Diffraction de l'IUCr). | recomendación | [DOI](https://doi.org/10.1107/S0021889898009856) | todavía no |
| N5 | Rietveld H. M., A profile refinement method for nuclear and magnetic structures, Journal of Applied Crystallography 2 (1969) 65–71. | artículo fundacional | [DOI](https://doi.org/10.1107/S0021889869006558) | todavía no |
| N6 | Black D. R., Mendenhall M. H., Henins A., Filliben J., Cline J. P., Certification of SRM 640f line position and line shape standard for powder diffraction, Powder Diffraction (2020). | recomendación | [DOI](https://doi.org/10.1017/S0885715620000366) | todavía no |
| N7 | Toby B. H., R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21 (2006) 67–70. | revisión | [DOI](https://doi.org/10.1154/1.2179804) | todavía no |
| N8 | Peterson V. K., Liu Y., Brown C. M., Kepert C. J., Neutron powder diffraction study of D2 sorption in Cu3(1,3,5-benzenetricarboxylate)2, Journal of the American Chemical Society 128 (2006) 15578. | artículo sobre el efecto de un parámetro | [enlace](https://www.ncnr.nist.gov/instruments/bt1/pdf/bt1_papers_2006NDP%20study.pdf) | todavía no |

## Explicación

Neutrones térmicos (reactor, longitud de onda fija seleccionada por un monocromador, típicamente 1–2,5 Å) o un espectro policromático pulsado (fuente de espalación, análisis por tiempo de vuelo) son difundidos por los núcleos de la muestra; las reflexiones de Bragg obedecen a la misma ley que con rayos X. La longitud de dispersión varía de forma irregular de un elemento y de un isótopo a otro y no disminuye con el ángulo: la técnica localiza átomos ligeros (H/D, Li, O, N) junto a átomos pesados, distingue elementos vecinos de la tabla periódica y, gracias al momento magnético del neutrón, determina estructuras magnéticas. El análisis se hace por refinamiento Rietveld.

**Qué cubre la plantilla.** Incluye: difracción de neutrones en polvo, a longitud de onda fija o por tiempo de vuelo, a temperatura ambiente, baja o alta, bajo gas adsorbido (D2, CO2) o in operando; refinamiento Rietveld y combinado rayos X + neutrones. Excluye: la dispersión total de neutrones analizada como función de distribución de pares (asignada a total_scattering_pdf, cuya plantilla vale también para neutrones), la dispersión de ángulo pequeño (SANS), la dispersión inelástica y cuasielástica, la difracción en monocristal.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Resultado del refinamiento: factores de acuerdo, posiciones atómicas, ocupaciones de sitios, factores de agitación térmica, fracciones de fases** `structure_fit` | % | Refinamiento Rietveld (Rietveld 1969, concebido para neutrones) con las longitudes de dispersión de Sears; las ocupaciones de los átomos ligeros (Li, H/D, O) son el principal valor añadido respecto a los rayos X. Los factores de acuerdo dependen del fondo (alto en una muestra hidrogenada). | N5, N4, N7 |
| **Parámetros de red** `lattice_parameter` | Å | Refinados sobre todo el difractograma; su valor absoluto depende de la calibración de la longitud de onda o de las constantes de tiempo de vuelo con un patrón. | N4, N6 |
| **Fases presentes** `phase` |  | Identificación mediante las reflexiones de Bragg nucleares (y magnéticas); las del recipiente o del entorno deben identificarse y excluirse. | N1 |
| **Longitudes de enlace y distancias interatómicas, incluidas las de H/D o Li** `bond_length` | Å | Calculadas a partir de los parámetros de red y de las posiciones refinadas; más precisas que con rayos X para los átomos ligeros gracias a su longitud de dispersión comparable a la de los átomos pesados. | N1, N8 |
| **Similitud entre modelos estructurales** `structure_similarity` |  | Comparación de las estructuras refinadas (desplazamientos atómicos, deformación espontánea) a partir de los resultados del refinamiento. | N4 |
| **Estructura magnética y momento por sitio (extensión propuesta de la propiedad magnetic)** `magnetic` | μB | Refinamiento de las reflexiones magnéticas (dispersión por el momento del neutrón); el vocabulario asigna hoy magnetic solo a la magnetometría; aquí se propone esta asignación. | N1, N5 |

## Ajustes

### Esenciales (6)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Fuente e instrumento: reactor o fuente de espalación, nombre de la instalación y del difractómetro (D2B, HRPD, POLARIS, BT-1, ECHIDNA…)**<br/>`beamline` |  | instrumento | El instrumento fija la resolución (muy distinta entre un difractómetro de alta resolución y un instrumento de alto flujo), el intervalo de d accesible y la función de perfil que debe usarse en el refinamiento; las directrices de la IUCr tratan por separado la longitud de onda fija y el tiempo de vuelo. Sin el nombre del instrumento, un lector no puede recuperar ni el perfil instrumental ni el intervalo medido. | N2, N4 |
| **Longitud de onda (instrumento de longitud de onda fija) o intervalo de tiempo de vuelo y bancos de detectores (tiempo de vuelo)**<br/>`radiation` | Å | instrumento | A longitud de onda fija, λ convierte 2θ en d y debe refinarse o calibrarse con un patrón, ya que el valor nominal del monocromador no es lo bastante exacto para parámetros de red absolutos. En tiempo de vuelo, la conversión tiempo → d depende de constantes de calibración propias de cada banco (DIFC, DIFA, ZERO). La longitud de onda fija además la absorción, proporcional a λ para la mayoría de los elementos (Copley). | N1, N4 |
| **Recipiente: vanadio, aluminio, aleación Ti-Zr de dispersión nula, sílice; diámetro y espesor de pared; montaje estanco (caja de guantes, indio)**<br/>`sample_container` |  | muestra | El vanadio dispersa casi únicamente de forma incoherente y prácticamente no da reflexiones de Bragg, de ahí su uso corriente (Copley); el aluminio o el cobre de un entorno de muestra añaden reflexiones que hay que excluir o refinar. El diámetro fija la corrección de absorción y contribuye a la anchura de los picos. Las muestras sensibles al aire (hidruros, materiales de batería) deben sellarse en caja de guantes, lo que debe indicarse. | N1, N8 |
| **Sustitución isotópica: deuteración (D en lugar de H), 7Li en lugar del litio natural, 11B, otros isótopos**<br/>`isotopic_substitution` |  | muestra | El hidrógeno tiene una sección eficaz incoherente de unos 80 barns que crea un fondo muy elevado; por eso se deuteran las muestras o se carga D2 en lugar de H2 (Copley; Peterson et al.). El 6Li, el 10B, el cadmio o el gadolinio absorben mucho y obligan a usar un isótopo enriquecido o una corrección de absorción. La composición isotópica cambia además las longitudes de dispersión que hay que introducir en el refinamiento (Sears 1992). Es una etapa de síntesis en sí misma, a menudo descrita solo en el anexo. | N1, N3, N8 |
| **Temperatura de medida y entorno (criostato, horno, celda de gas o electroquímica), con la presión de gas cargado**<br/>`measurement_temperature` | K | adquisición | A menudo se mide a baja temperatura (unos pocos kelvin) para reducir la agitación térmica y localizar moléculas adsorbidas u ordenamientos magnéticos; las posiciones, las ocupaciones y los parámetros de red dependen de la temperatura. En una medida bajo gas, la cantidad cargada por sitio (por ejemplo D2 por metal) es la variable del experimento. | N8, N1 |
| **Refinamiento: Rietveld solo o combinado con datos de rayos X, software (GSAS-II, FullProf, TOPAS, Jana), función de perfil (gaussiana, pseudo-Voigt, convolución de tiempo de vuelo), parámetros refinados y restricciones**<br/>`profile_fitting` |  | tratamiento de datos | El resultado de un refinamiento de neutrones depende del modelo de partida, de las restricciones (ocupaciones ligadas, factores de agitación comunes) y de la función de perfil propia del instrumento; un refinamiento combinado rayos X + neutrones restringe mejor las ocupaciones mixtas. Las directrices de la IUCr y Toby (2006) indican lo que hay que publicar para juzgar un refinamiento. | N4, N5, N7 |

### Recomendados (7)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Intervalo angular en 2θ o intervalo de d cubierto (por banco en tiempo de vuelo)**<br/>`scan_range` | ° 2θ ; Å | adquisición | Los valores pequeños de d (ángulos altos, bancos de retrodispersión) aportan la información sobre los desplazamientos atómicos y los factores de agitación térmica; los valores grandes de d son necesarios para las reflexiones magnéticas. Un intervalo truncado limita el número de parámetros refinables de forma independiente. | N4, N1 |
| **Masa o volumen de muestra medida**<br/>`sample_amount` | g | muestra | Como la dispersión de neutrones es débil, en general se necesitan varios gramos de polvo (las directrices de la IUCr indican muestras claramente mayores que con rayos X), lo que condiciona la síntesis; la masa determina la estadística, la absorción y la dispersión múltiple. Una síntesis hecha a escala de miligramos y una muestra de neutrones de 5 g no son forzosamente el mismo material. | N4 |
| **Tiempo de adquisición por difractograma (o carga de protones acumulada en tiempo de vuelo, en µA·h)**<br/>`exposure_time` | h | adquisición | La duración fija la estadística y, por tanto, la incertidumbre de los parámetros refinados, en particular las ocupaciones de los átomos ligeros; en tiempo de vuelo suele expresarse como carga de protones sobre el blanco, que debe comunicarse tal cual. | N4, N8 |
| **Patrón: silicio NIST SRM 640, LaB6 (con 11B) SRM 660, Na2Ca3Al2F14 (NAC), Y2O3; medida del vanadio para la normalización de los detectores**<br/>`instrument_standard` |  | calibración | El patrón fija la longitud de onda (o las constantes tiempo → d) y el perfil instrumental; el NIST certifica el SRM 640 para difractómetros de polvo de rayos X y de neutrones. La medida de una barra de vanadio normaliza la eficiencia de los detectores. Sin patrón, los parámetros de red absolutos no son comparables entre instrumentos. | N6, N1 |
| **Corrección de absorción y de dispersión múltiple (coeficiente μR, modelo cilíndrico)**<br/>`absorption_correction` |  | tratamiento de datos | En muestras que contienen Li, B, Cd, Gd o mucho hidrógeno, la absorción atenúa las reflexiones de forma distinta según el ángulo (o la longitud de onda en tiempo de vuelo) y sesga los factores de agitación térmica y las ocupaciones si no se corrige. Las directrices de la IUCr lo consideran una etapa del refinamiento. | N1, N4 |
| **Longitudes de dispersión utilizadas (tabla de Sears 1992 o valores isotópicos)**<br/>`scattering_lengths` | fm | tratamiento de datos | Las ocupaciones refinadas son proporcionales al contraste de longitudes de dispersión; dos elementos de longitudes próximas (Mn −3,73 fm y Ti −3,44 fm) no se distinguen, y una composición isotópica enriquecida obliga a introducir valores no estándar. La tabla de referencia es la de Sears (1992), recogida por el NIST. | N3 |
| **Software de reducción de datos de la instalación y de refinamiento**<br/>`software` |  | tratamiento de datos | Los datos de neutrones pasan por una reducción propia de la instalación (normalización con vanadio, agrupación de detectores, corrección del fondo del recipiente) antes del refinamiento; nombrar el software permite rehacer el análisis sobre los datos depositados. | N4 |

<details>
<summary>Qué aporta cada fuente (8)</summary>

- **N1**: Guía de buenas prácticas del NIST: principios, fuentes e instrumentos, absorción (Li, B, Cd, Gd), dispersión incoherente del hidrógeno (~80 barns) e interés de la deuteración, recipientes de vanadio, difracción magnética, refinamiento Rietveld. Referencia de base accesible de la plantilla.
- **N2**: Obra de referencia sobre la difracción de neutrones en polvo y sus aplicaciones (instrumentos, resolución, estudios in situ, estructuras magnéticas). Vista citada en «Neutron diffraction: a primer» (Z. Kristallogr. 2024) con el año 2012 (reimpresión); año de la primera edición y DOI por verificar desde el PC.
- **N3**: Tabla de referencia de las longitudes de dispersión coherente e incoherente y de las secciones eficaces de absorción de todos los elementos e isótopos, utilizada por los programas de refinamiento.
- **N4**: Recomendaciones de la IUCr, con secciones específicas para neutrones de longitud de onda fija (geometría Debye-Scherrer, muestras más grandes) y tiempo de vuelo.
- **N5**: Artículo fundacional del refinamiento de perfil, desarrollado para estructuras nucleares y magnéticas en difracción de neutrones.
- **N6**: El NIST indica que sus materiales de referencia de difracción sirven para evaluar difractómetros de polvo de rayos X y de neutrones; certificación del parámetro de red del silicio.
- **N7**: Interpretación de los factores de acuerdo de un refinamiento y de su dependencia del fondo y del tiempo de recuento.
- **N8**: Ejemplo de protocolo completo: recipiente de vanadio, longitud de onda 2,0787 Å, intervalo 4–145° 2θ, carga de D2 (y no H2, por la dispersión incoherente del H) a relaciones D2/Cu dadas, medida a 5 K; muestra el efecto de la cantidad cargada en la ocupación de los sitios.

</details>
