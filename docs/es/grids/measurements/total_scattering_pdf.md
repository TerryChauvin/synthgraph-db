<!-- langues --><p align="center"><a href="../../../en/grids/measurements/total_scattering_pdf.md">English</a> · <a href="../../../../grilles/mesures/total_scattering_pdf.md">Français</a> · <b>Español</b></p>

# Dispersión total y función de distribución de pares (PDF)

`total_scattering_pdf` · [Volver a las plantillas de medida](README.md)

> Da las distancias entre átomos, incluso en un sólido desordenado o nanométrico.

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 7 esenciales, 5 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| P1 | Egami T., Billinge S. J. L., Underneath the Bragg Peaks: Structural Analysis of Complex Materials, 2e éd., Pergamon Materials Series vol. 16, Elsevier, 2012. | libro de referencia | [enlace](https://www.sciencedirect.com/bookseries/pergamon-materials-series/vol/16/suppl/C) | todavía no |
| P2 | Keen D. A., A comparison of various commonly used correlation functions for describing total scattering, Journal of Applied Crystallography 34 (2001) 172–177. | revisión | [DOI](https://doi.org/10.1107/S0021889800019993) | todavía no |
| P3 | Chupas P. J., Qiu X., Hanson J. C., Lee P. L., Grey C. P., Billinge S. J. L., Rapid-acquisition pair distribution function (RA-PDF) analysis, Journal of Applied Crystallography 36 (2003) 1342–1347. | artículo fundacional | [DOI](https://doi.org/10.1107/S0021889803017564) | todavía no |
| P4 | Juhás P., Davis T., Farrow C. L., Billinge S. J. L., PDFgetX3: a rapid and highly automatable program for processing powder diffraction data into total scattering pair distribution functions, Journal of Applied Crystallography 46 (2013) 560–566. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1107/S0021889813005190) | todavía no |
| P5 | Farrow C. L., Juhás P., Liu J. W., Bryndin D., Božin E. S., Bloch J., Proffen Th., Billinge S. J. L., PDFfit2 and PDFgui: computer programs for studying nanostructure in crystals, Journal of Physics: Condensed Matter 19 (2007) 335219. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1088/0953-8984/19/33/335219) | todavía no |

## Explicación

Se mide toda la intensidad dispersada, reflexiones de Bragg y dispersión difusa, hasta una gran transferencia de momento Q (rayos X de alta energía en sincrotrón, varias decenas de keV, o neutrones en tiempo de vuelo), se corrige y se normaliza como factor de estructura S(Q), y después se transforma por Fourier en la función de distribución de pares G(r) = (2/π)∫Q[S(Q)−1]sin(Qr)dQ. G(r) da directamente las distancias interatómicas y su número: describe el orden local de materiales desordenados, amorfos o nanométricos que el refinamiento de Bragg no describe. Se analiza ajustando un modelo en el espacio real («small box», PDFgui) o mediante modelización de caja grande (RMC).

**Qué cubre la plantilla.** Incluye: PDF con rayos X (sincrotrón, laboratorio con ánodo de Mo o Ag) y con neutrones, medidas in situ, ajustes en el espacio real y comparaciones de modelos. Excluye: el refinamiento de Bragg solo (XRD, neutron_diffraction), la dispersión de ángulo pequeño (SAXS), la EXAFS (XAS), que también da un orden local pero por elemento absorbente.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Posición de un pico de G(r) y pares asignados** `pdf_peak_distance` | Å | Lectura directa en G(r): cada pico corresponde a una distancia interatómica; el área da el número de coordinación ponderado por los factores de dispersión. La resolución en r está limitada por Qmax, y las ondulaciones de truncamiento pueden crear picos falsos. | P1, P2 |
| **Resultado del ajuste en el espacio real (Rw, parámetros refinados)** `structure_fit` | % | Factor de acuerdo ponderado Rw del ajuste «small box» en un intervalo de r dado; los valores de Rw de una PDF, en general mucho más altos, no se comparan con los de un Rietveld de Bragg. El vocabulario clasifica este resultado como rietveld_fit; un nombre propio (pdf_fit) podría ser preferible. | P5 |
| **Parámetros de red locales o medios refinados en el espacio real** `lattice_parameter` | Å | Ajuste de un modelo cristalino a G(r) en un intervalo de r; una diferencia entre la celda ajustada a corta y a larga distancia señala una distorsión local. | P5, P1 |
| **Comparación de modelos estructurales a escala local** `structure_similarity` |  | Comparación de los Rw o de las distancias ajustadas de varios modelos en el mismo intervalo de r; depende de los parámetros liberados en cada modelo. | P5 |
| **Diámetro de dominio ordenado obtenido del amortiguamiento de G(r) (extensión propuesta)** `crystallite_size` | nm | Parámetro de diámetro de una envolvente esférica que multiplica la PDF de un cristal infinito (PDFgui); solo es separable del amortiguamiento instrumental si Qdamp se ha fijado con un patrón. El vocabulario aún no asigna crystallite_size a esta técnica. | P5, P1 |

## Ajustes

### Esenciales (7)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Radiación: energía o longitud de onda de los rayos X (o neutrones en tiempo de vuelo)**<br/>`radiation` | keV ; Å | instrumento | La Q máxima accesible es 4π/λ: un ánodo de Cu (λ ≈ 1,54 Å) tiene un límite de unos 8 Å⁻¹, insuficiente para una PDF resuelta, mientras que un haz de sincrotrón de alta energía permite superar 25 Å⁻¹ (Chupas et al. 2003). La energía condiciona además la absorción, la fluorescencia y la dispersión Compton que hay que corregir. Es el primer dato que un lector debe conocer para juzgar la resolución en r. | P1, P3 |
| **Distancia muestra-detector y su calibración (CeO2, LaB6, Ni)**<br/>`sample_to_detector_distance` | mm | calibración | Con un detector plano, la distancia fija a la vez el intervalo de Q cubierto (distancia corta para alcanzar una Q grande) y la resolución en Q (distancia grande para la resolución). Se calibra, junto con el centro del haz y la inclinación del detector, con un polvo patrón; un error de calibración dilata toda la escala de distancias r. | P3, P1 |
| **Patrón de calibración y de resolución instrumental (Ni, CeO2, LaB6 NIST SRM 660) y valores de Qdamp, Qbroad obtenidos de su ajuste**<br/>`instrument_standard` |  | calibración | El ajuste de la PDF de un patrón bien cristalizado fija los parámetros de amortiguamiento (Qdamp) y de ensanchamiento (Qbroad) ligados a la resolución en Q, que después se mantienen fijos para la muestra: sin ellos, el decaimiento de G(r) con r se atribuiría erróneamente a un tamaño de dominio pequeño. PDFgui prevé explícitamente estos parámetros experimentales. | P5, P1 |
| **Recipiente: capilar de Kapton, sílice o borosilicato, diámetro y espesor; capilar vacío medido**<br/>`sample_container` |  | muestra | La dispersión del capilar vacío se superpone a la de la muestra y debe medirse en las mismas condiciones y después restarse; un capilar de vidrio aporta sus propios picos de PDF (Si–O a 1,6 Å). El diámetro fija la absorción y la cantidad de materia en el haz. | P1, P4 |
| **Intervalo de Q medido y Qmax retenido para la transformada de Fourier (Qmin–Qmax)**<br/>`scan_range` | Å⁻¹ | tratamiento de datos | La resolución en el espacio real es de aproximadamente 2π/Qmax y el truncamiento en Qmax crea ondulaciones parásitas alrededor de los picos de G(r); dos PDF calculadas con Qmax distintos no se comparan. Debe publicarse el Qmax retenido, a menudo inferior al Qmax medido para cortar el ruido. | P1, P4, P2 |
| **Reducción de datos: integración azimutal, sustracción del fondo, composición química declarada, correcciones (Compton, polarización, absorción) o corrección ad hoc (parámetro rpoly), software (PDFgetX3, GudrunX, xPDFsuite)**<br/>`pdf_data_reduction` |  | tratamiento de datos | La normalización de I(Q) en S(Q) requiere la composición de la muestra y un conjunto de correcciones; PDFgetX3 las sustituye por un filtrado ad hoc de la señal de variación lenta, regulado por el parámetro rpoly, y da PDF casi idénticas a las de los métodos clásicos (Juhás et al.). Una composición errónea cambia la escala de G(r) y los factores de agitación refinados. | P4, P1 |
| **Ajuste en el espacio real: modelo (estructura de partida, grupo espacial, nanopartícula esférica), intervalo de r ajustado, parámetros refinados (celda, posiciones, Uiso, delta2, diámetro de partícula), software (PDFgui/PDFfit2, DiffPy-CMI, TOPAS, RMCProfile)**<br/>`fitting`<br/>*solo si: modelo estructural refinado* |  | tratamiento de datos | El resultado depende del intervalo de r ajustado (un modelo puede servir a distancias cortas y fallar más allá, que es la información buscada), de los parámetros liberados y de las correlaciones atómicas (delta1, delta2). PDFfit2 ajusta parámetros de red, posiciones, factores de agitación anisótropos y efectos experimentales; sin estas elecciones, el Rw publicado no es interpretable. | P5, P1 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Instalación y línea de luz (11-ID-B en APS, ID15 en ESRF, P02.1 en PETRA III…) o instrumento de neutrones**<br/>`beamline` |  | instrumento | La línea fija la energía disponible, el detector y la resolución en Q y, por tanto, el amortiguamiento instrumental de la PDF (parámetro Qdamp); conocerla permite usar los valores instrumentales publicados para esa línea. | P3 |
| **Detector bidimensional (placa de imagen, detector plano de Si amorfo) o barrido puntual**<br/>`detector` |  | instrumento | El método de adquisición rápida (RA-PDF) se basa en un detector 2D que cubre un amplio intervalo angular, con tiempos de medida de un segundo a unas decenas de segundos (Chupas et al. 2003); el detector impone sus propias correcciones (polarización, ángulo oblicuo, no linealidad) y su resolución en Q. | P3 |
| **Tiempo de exposición por difractograma y número de imágenes sumadas**<br/>`exposure_time` | s | adquisición | La estadística a Q alta, donde la intensidad es débil y se multiplica por Q en la transformada, gobierna el ruido de la PDF; Chupas et al. obtienen PDF de calidad en uno a unas decenas de segundos en sincrotrón, pero una fuente de laboratorio requiere horas. | P3 |
| **Temperatura de medida y entorno (criostato, horno, celda in situ)**<br/>`measurement_temperature` | K | adquisición | La anchura de los picos de G(r) contiene la agitación térmica: una medida a baja temperatura separa mejor el desorden estático del desorden térmico. Las medidas in situ (cristalización, reducción) siguen la evolución de las distancias en función del tiempo o de la temperatura. | P1 |
| **Función de correlación presentada y normalización: G(r), g(r), D(r), T(r)**<br/>`pdf_function_definition` |  | tratamiento de datos | Coexisten varias funciones de correlación, con definiciones y normalizaciones distintas, lo que crea confusiones en la bibliografía (Keen 2001): la altura o el área de un pico solo se comparan conociendo la función. | P2 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **P1**: Obra de referencia del método: teoría de la dispersión total y de la PDF, experimentos con rayos X, neutrones y electrones, reducción de datos, extracción de la información estructural, nanopartículas. DOI de la obra no recogido.
- **P2**: Conjunto coherente de definiciones de las funciones de correlación (G(r), g(r), D(r), T(r)) y comparación con las definiciones alternativas.
- **P3**: Método de adquisición rápida con rayos X de alta energía y detector 2D (Qmax hasta 28,5 Å⁻¹, de uno a unas decenas de segundos), convertido en la práctica corriente en sincrotrón.
- **P4**: Software de reducción más empleado; describe la corrección ad hoc y el efecto de los parámetros de cálculo (entre ellos Qmax y rpoly) sobre la PDF obtenida.
- **P5**: Programa de referencia de ajuste en el espacio real: parámetros estructurales, correlaciones atómicas y factores experimentales (Qdamp, Qbroad), envolvente de nanopartícula.

</details>
