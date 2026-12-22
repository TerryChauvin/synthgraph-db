<!-- langues --><p align="center"><a href="../../../en/grids/measurements/calculation.md">English</a> · <a href="../../../../grilles/mesures/calculation.md">Français</a> · <b>Español</b></p>

# Cálculo y simulación: teoría del funcional de la densidad (DFT), dinámica molecular, simulaciones ópticas

`calculation` · [Volver a las plantillas de medida](README.md)

> Predice una propiedad a partir de un modelo atómico (DFT, dinámica molecular, óptica).

| Ficha de la plantilla | |
|---|---|
| **Estado** | 🟡 Por validar |
| **Validada por** | nadie por ahora |
| **Redactada por** | un agente Claude Opus, el 03/11/2026 |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 12 esenciales, 5 recomendados |
| **Fuentes** | 5, de ellas 0 comprobadas en Crossref |

## Fuentes

| N° | Fuente | Tipo | Enlace | Comprobada |
|---|---|---|---|---|
| R1 | Lejaeghere K. et al., Reproducibility in density functional theory calculations of solids, Science 351 (2016) aad3000. | artículo sobre el efecto de un parámetro | [DOI](https://doi.org/10.1126/science.aad3000) | todavía no |
| R2 | Bosoni E. et al., How to verify the precision of density-functional-theory implementations via reproducible and universal workflows, Nature Reviews Physics 6 (2024) 45–58. | revisión | [DOI](https://doi.org/10.1038/s42254-023-00655-3) | todavía no |
| R3 | Monkhorst H. J., Pack J. D., Special points for Brillouin-zone integrations, Physical Review B 13 (1976) 5188–5192. | artículo fundacional | [DOI](https://doi.org/10.1103/PhysRevB.13.5188) | todavía no |
| R4 | Dudarev S. L., Botton G. A., Savrasov S. Y., Humphreys C. J., Sutton A. P., Electron-energy-loss spectra and the structural stability of nickel oxide: An LSDA+U study, Physical Review B 57 (1998) 1505–1509. | artículo fundacional | [DOI](https://doi.org/10.1103/PhysRevB.57.1505) | todavía no |
| R5 | Grimme S., Antony J., Ehrlich S., Krieg H., A consistent and accurate ab initio parametrization of density functional dispersion correction (DFT-D) for the 94 elements H-Pu, Journal of Chemical Physics 132 (2010) 154104. | artículo fundacional | [DOI](https://doi.org/10.1063/1.3382344) | todavía no |

## Explicación

Una ruta de tipo cálculo predice propiedades (estructura relajada, energías de adsorción, de formación o de reacción, barreras, estructura de bandas, densidad de estados, espectros) a partir de un modelo atomístico. En DFT, el resultado depende del funcional de intercambio-correlación y sus correcciones (dispersión, U de Hubbard, híbrido), de la representación de los electrones (ondas planas y pseudopotenciales, PAW, bases localizadas, todos los electrones), de los parámetros numéricos (energía de corte, malla de puntos k, criterios de convergencia) y del modelo estructural (supercelda, superficie, vacío). Lejaeghere et al. y Bosoni et al. mostraron que, con los ajustes declarados y convergidos, los códigos modernos concuerdan con la precisión experimental; sin ellos, un cálculo no se puede rehacer.

**Qué abarca la plantilla.** Incluye: DFT periódica y molecular, DFT+U, híbridos, cálculos de fonones y de espectros, dinámica molecular ab initio y clásica, Monte Carlo, simulaciones ópticas (FDTD, matrices de transferencia) y ajustes de modelos físicos cuando constituyen una ruta de cálculo. Excluye: los ajustes de datos experimentales con un modelo (kinetics_fit, isotermas), que siguen siendo tratamientos de medida de la técnica correspondiente; el aprendizaje automático sobre bases de datos fuera del corpus.

## Propiedades medidas

| Propiedad | Unidad | Cómo se obtiene | Fuentes |
|---|---|---|---|
| **Valor calculado (energía, longitud de enlace, momento, propiedad óptica), que debe precisarse con un sufijo** `calculated_value` |  | Valor obtenido de la energía total o de la estructura electrónica convergidas, con el funcional y las referencias declarados. | R2, R1 |
| **Energía de adsorción calculada** `calculated_value_adsorption_energy` | eV | Eads = E(superficie + adsorbato) − E(superficie) − E(adsorbato de referencia); signo y referencia deben declararse, con dispersión incluida o no. | R5 |
| **Banda prohibida calculada** `calculated_value_band_gap` | eV | Diferencia entre el máximo de la banda de valencia y el mínimo de la banda de conducción en la estructura de bandas o la densidad de estados; depende mucho del funcional (GGA, +U, híbrido). | R4 |
| **Energía de formación (compuesto, defecto, vacante)** `calculated_value_formation_energy` | eV | Diferencia entre la energía del sistema y las de las referencias (elementos, potenciales químicos), con corrección de carga para los defectos cargados. | R2 |
| **Barrera de activación calculada** `calculated_value_reaction_barrier` | eV | Diferencia de energía entre el estado de transición (NEB, dímero) y el estado inicial. | R2 |

## Ajustes

### Esenciales (12)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Código de cálculo y versión (VASP, Quantum ESPRESSO, CASTEP, Gaussian, CP2K, LAMMPS, Lumerical…)**<br/>`software` |  | instrumento | Los códigos difieren en sus potenciales, sus bases y sus ajustes por defecto; Lejaeghere et al. muestran que la concordancia entre códigos depende de los potenciales utilizados. La versión importa cuando cambian los valores por defecto. Ausente en 9 cálculos v2 de 15. | R1, R2 |
| **Funcional de intercambio-correlación (LDA, PBE, PBEsol, SCAN, HSE06, B3LYP) o campo de fuerzas**<br/>`functional_or_model` |  | adquisición | El funcional fija la calidad de la predicción: una GGA subestima la banda prohibida, a menudo desde varias décimas de eV hasta más de 1 eV, mientras que un híbrido la corrige en parte; las energías de adsorción y los parámetros de red también dependen de él. Citado en los 15 cálculos v2. | R1 |
| **Tratamiento de los electrones internos (pseudopotenciales: biblioteca, electrones de valencia; PAW; todos los electrones)**<br/>`pseudopotential`<br/>*solo si: cálculo DFT con pseudopotenciales* |  | instrumento | La elección del pseudopotencial es un ajuste de primer orden: los antiguos conjuntos de pseudopotenciales se apartan de los cálculos de todos los electrones mucho más que los códigos recientes entre sí (Lejaeghere et al.). El número de electrones de valencia (semicore de los metales de transición) también cambia las energías. | R1, R2 |
| **Base (ondas planas: energía de corte; base localizada: nombre de la base) y prueba de convergencia**<br/>`basis_or_cutoff` | eV | adquisición | Una energía de corte insuficiente da energías y tensiones no convergidas, sobre todo en las relajaciones de celda (tensión de Pulay); el valor solo no basta, hay que decir que se ha convergido. Ausente en 11 cálculos v2 de 15. | R2, R1 |
| **Muestreo de la zona de Brillouin (malla Monkhorst-Pack o centrada en Γ, densidad de puntos k)**<br/>`kpoint_mesh`<br/>*solo si: cálculo periódico* |  | adquisición | La integración sobre la zona de Brillouin mediante los puntos especiales de Monkhorst y Pack converge con la densidad de la malla; una malla demasiado gruesa da errores de energía mayores que las diferencias estudiadas, en particular para los metales. La malla debe indicarse para cada celda (masiva, superficie). | R3, R2 |
| **Criterios de convergencia (energía electrónica, fuerzas residuales, tensiones)**<br/>`convergence_criteria` | eV/Å | adquisición | Una estructura relajada hasta 0,05 eV/Å y otra hasta 0,01 eV/Å no dan las mismas geometrías de superficie ni las mismas energías de adsorción con una precisión de 0,05 eV; los criterios son indispensables para la reproducción. | R2 |
| **Polarización de espín y orden magnético inicial (ferro, antiferro), acoplamiento espín-órbita**<br/>`spin_treatment` |  | adquisición | En los compuestos de metales de transición, el orden magnético y la polarización de espín cambian la estructura electrónica y las energías; el acoplamiento espín-órbita es indispensable para los elementos pesados (perovskitas de plomo, telururos). | R4 |
| **DFT+U: formulación (Dudarev, Liechtenstein), valores de U (y J) por elemento y orbital, origen de los valores**<br/>`hubbard_u`<br/>*solo si: cálculo DFT+U* | eV | adquisición | El valor de U modifica la banda prohibida, los momentos y las energías de reacción de los óxidos de metales de transición; a menudo se elige para reproducir un dato experimental. Sin la formulación y el valor, el cálculo no se puede rehacer y sus energías no se pueden comparar con otras. | R4 |
| **Corrección de dispersión (DFT-D2, D3, D3(BJ), TS, vdW-DF)**<br/>`dispersion_correction` |  | adquisición | Los funcionales semilocales no describen las interacciones de van der Waals; para la adsorción de moléculas, los sólidos laminares y los MOF, la corrección de dispersión cambia las energías de adsorción en varias décimas de eV (Grimme et al.). | R5 |
| **Modelo estructural: celda o supercelda, fuente de la estructura inicial, superficie (plano, espesor, capas fijas), espesor del vacío, defectos, nivel de dopado**<br/>`structural_model` |  | muestra | El tamaño de la supercelda fija la concentración de defectos y las interacciones entre imágenes periódicas; el espesor de la lámina y del vacío condiciona la energía de superficie y de adsorción. Un dopado experimental del 3 % se modela a menudo al 12,5 % por falta de una celda grande: hay que decir la diferencia. | R2 |
| **Estados de referencia de las energías (moléculas en fase gas, fase masiva, potenciales químicos) y correcciones de energía libre**<br/>`reference_states` |  | tratamiento de datos | Una energía de adsorción o de formación es una diferencia de energías: cambiar la referencia (O2 calculado o corregido, H2O, metal masivo) desplaza todos los valores. Las energías de formación solo se reproducen si las referencias son explícitas (Bosoni et al. discuten su reutilización). | R2 |
| **Dinámica molecular: colectividad, termostato y barostato, paso de tiempo, duración de equilibrado y de producción, campo de fuerzas**<br/>`md_protocol`<br/>*solo si: dinámica molecular* | fs; ps | adquisición | Las propiedades medias (difusión, estructura) solo convergen con una duración suficiente; un paso de tiempo demasiado largo hace derivar la energía. En dinámica, estos ajustes sustituyen a la base y a los puntos k. | R2 |

### Recomendados (5)

Se anotan solo si el artículo los indica.

| Ajuste | Unidad | Categoría | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Ocupación electrónica (método de ensanchamiento: gaussiano, Methfessel-Paxton, Marzari-Vanderbilt, tetraedros; anchura)**<br/>`smearing` | eV | adquisición | En los metales, el ensanchamiento acelera la convergencia en puntos k pero introduce un error de entropía electrónica; una anchura demasiado grande falsea las energías y las fuerzas. | R2 |
| **Relajación: solo posiciones o posiciones y celda, restricciones, algoritmo; estados de transición (NEB, número de imágenes)**<br/>`relaxation_scheme` |  | adquisición | Una celda fijada en el valor experimental y una celda relajada con el funcional dan energías diferentes; el método de búsqueda del estado de transición condiciona la barrera. | R2 |
| **Solvatación y electrolito (implícita, explícita) y corrección de potencial (electrodo de hidrógeno computacional)**<br/>`solvation_model` |  | adquisición | Las energías de los intermedios en electrocatálisis dependen de la solvatación y de la referencia de potencial; las correcciones de energía libre (punto cero, entropía) deben indicarse. | R2 |
| **Simulación óptica: constantes ópticas de entrada (n, k, fuentes), método (FDTD, matrices de transferencia), mallado, condiciones de contorno**<br/>`input_optical_constants` |  | adquisición | El resultado de una simulación óptica depende por completo de las constantes ópticas de entrada, a menudo tomadas de la bibliografía para un material próximo; debe citarse su fuente. Visto fuera de plantilla en 1 cálculo v2. | R2 |
| **Disponibilidad de las entradas y salidas (estructuras, archivos de entrada, depósito de datos)**<br/>`data_availability` |  | tratamiento de datos | Bosoni et al. defienden flujos de trabajo reproducibles en los que se publican las entradas; un archivo de estructura y un archivo de entrada depositados bastan para rehacer el cálculo. | R2 |

<details>
<summary>Lo que aporta cada fuente (5)</summary>

- **R1**: Compara 15 códigos DFT y 40 conjuntos de potenciales o de bases en las ecuaciones de estado PBE de 71 cristales elementales: los códigos recientes concuerdan con la precisión experimental, los pseudopotenciales antiguos no; la elección del potencial es un ajuste de primer orden.
- **R2**: Recomendación de expertos: 960 ecuaciones de estado de referencia (Z = 1 a 96) calculadas con dos códigos de todos los electrones, protocolos de verificación y flujos de trabajo reproducibles (AiiDA); fija lo que hay que declarar para que un cálculo pueda rehacerse.
- **R3**: Mallas de puntos k de Monkhorst-Pack para la integración sobre la zona de Brillouin, utilizadas por la mayoría de los códigos de ondas planas.
- **R4**: Formulación simplificada de DFT+U (U efectivo = U − J) que corrige la localización de los electrones d en NiO; el valor de U cambia la banda prohibida, los momentos y las energías.
- **R5**: Corrección de dispersión DFT-D3: coeficientes y radios de corte por par de átomos; reduce de un 15 a un 40 % el error en las interacciones no covalentes; indispensable para la adsorción y los sólidos laminares.

</details>
