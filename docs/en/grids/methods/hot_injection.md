<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/hot_injection.md">Français</a> · <a href="../../../es/grids/methods/hot_injection.md">Español</a></p>

# Hot injection (colloidal synthesis)

`hot_injection` · [Back to method grids](README.md)

> A precursor is injected all at once into a very hot solvent: all the crystals are born almost at the same time.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 14 essential, 5 recommended |
| **Sources** | 11, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | LaMer V. K., Dinegar R. H., Theory, Production and Mechanism of Formation of Monodispersed Hydrosols, Journal of the American Chemical Society 72, 4847–4854, 1950. | seminal article | [DOI](https://doi.org/10.1021/ja01167a001) | not yet |
| R2 | Murray C. B., Norris D. J., Bawendi M. G., Synthesis and characterization of nearly monodisperse CdE (E = S, Se, Te) semiconductor nanocrystallites, Journal of the American Chemical Society 115, 8706–8715, 1993. | seminal article | [DOI](https://doi.org/10.1021/ja00072a025) | not yet |
| R3 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | review | [DOI](https://doi.org/10.1002/anie.200603148) | not yet |
| R4 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | review | [DOI](https://doi.org/10.1002/smll.201002022) | not yet |
| R5 | Mourdikoudis S., Liz-Marzán L. M., Oleylamine in Nanoparticle Synthesis, Chemistry of Materials 25, 1465–1476, 2013. | review | [DOI](https://doi.org/10.1021/cm4000476) | not yet |
| R6 | Yu W. W., Peng X., Formation of high-quality CdS and other II–VI semiconductor nanocrystals in noncoordinating solvents: tunable reactivity of monomers, Angewandte Chemie International Edition 41, 2368–2371, 2002. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/1521-3773(20020703)41:13<2368::AID-ANIE2368>3.0.CO;2-G) | not yet |
| R7 | Wang F., Tang R., Buhro W. E., The trouble with TOPO; identification of adventitious impurities beneficial to the growth of cadmium selenide quantum dots, rods, and wires, Nano Letters 8, 3521–3524, 2008. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nl801692g) | not yet |
| R8 | Purification of Oleylamine for Materials Synthesis and Spectroscopic Diagnostics for trans Isomers, Chemistry of Materials 31, 1223–1230, 2019 (auteurs non relevés sur la page consultée). | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.chemmater.8b04198) | not yet |
| R9 | Zhang J., Crisp R. W., Gao J., Kroupa D. M., Beard M. C., Luther J. M., Synthetic Conditions for High-Accuracy Size Control of PbS Quantum Dots, Journal of Physical Chemistry Letters 6, 1830–1833, 2015. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.jpclett.5b00689) | not yet |
| R10 | Protesescu L., Yakunin S., Bodnarchuk M. I., Krieg F., Caputo R., Hendon C. H., Yang R. X., Walsh A., Kovalenko M. V., Nanocrystals of Cesium Lead Halide Perovskites (CsPbX3, X = Cl, Br, and I): Novel Optoelectronic Materials Showing Bright Emission with Wide Color Gamut, Nano Letters 15, 3692–3696, 2015. | seminal article | [DOI](https://doi.org/10.1021/nl5048779) | not yet |
| R11 | Vighnesh K., Wang S., Liu H., Rogach A. L., Hot-Injection Synthesis Protocol for Green-Emitting Cesium Lead Bromide Perovskite Nanocrystals, ACS Nano, 2022. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsnano.2c11689) | not yet |

## Explanation

Synthesis of colloidal nanocrystals by rapid injection of a precursor (often the anion: chalcogen complexed by a phosphine, silylamide, cesium oleate) into a hot solvent (120–350 °C) containing the other precursor and ligands (fatty acids, amines, phosphines, phosphine oxides). The injection creates a sudden supersaturation followed by a burst of nucleation; the temperature drop and monomer consumption stop nucleation, then the nuclei grow (LaMer nucleation-growth separation). Size is set by temperature, ligand concentration, precursor ratio and growth time. Products: II-VI, IV-VI and III-V quantum dots, halide perovskites, oxides and metals.

**What the grid covers.** Included: any colloidal route in which a reagent is injected all at once into an already hot medium, including injection of a shell precursor (shell growth by single injection) and the few-second syntheses of CsPbX3 perovskites. Excluded: gradual heating of all reagents from room temperature (heat_up); slow continuous addition by syringe pump during growth (addition_rate in a heat_up or hot_injection route depending on the article; to be flagged); injection at room temperature or antisolvent reprecipitation (room_temperature_solution); continuous reactor (flow_synthesis). A route may also carry thermal_decomposition if the injected precursor is a single molecular precursor that decomposes.

**Usual steps**: `dissolve`, then `mix`, then `degas`, then `heat`, then `inject`, then `react`, then `quench`, then `cool`, then `add`, then `centrifuge`, then `wash`, then `disperse`, then `store`, then `collect`.

## Parameters

### Essential (14)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Exact nature of the two precursors (cation and anion source, chemical form, preparation of the complexed precursor)**<br/>`precursor_identity` |  | dissolve | The reactivity of the precursors sets the rate of monomer formation, hence the number of nuclei: replacing dimethylcadmium with CdO or a carboxylate, or TOPSe with a selenourea, changes the size obtained at equal temperature. Preparation of the complexed precursor (cesium or lead oleate formed in situ, phosphine-chalcogen complex) is part of the definition of the reagent and must be given. | R2, R6, R10 |
| **Purity, grade, supplier and lot of solvents and ligands (TOPO, oleylamine, oleic acid, octadecene)**<br/>`reagent_purity` | % | dissolve | The phosphorus impurities of commercial TOPO (di-n-octylphosphine oxide, phosphinic and phosphonic acids) vary from lot to lot and determine shape: CdSe dots, rods or wires; hence syntheses that are not reproducible from one TOPO lot to another. Oleylamine is often technical grade (70% or 80–90%) with isomers and carbamates. Grade and supplier are the minimum; a stated purification is preferable. | R7, R8, R5 |
| **Reaction solvent (coordinating or not) and volume**<br/>`solvent` |  | mix | A non-coordinating solvent such as octadecene allows monomer reactivity to be tuned by ligand concentration alone, whereas a coordinating solvent (TOPO, oleylamine) binds to precursors and surfaces. The boiling point limits the injection and growth temperature. | R6, R3 |
| **Nature and amount of ligands (fatty acid, amine, phosphine) and ligand/metal ratio**<br/>`ligand_concentration` | mol/mol | mix | Increasing the free acid increases the solubility of the solute, decreases the number of nuclei and gives larger, more dispersed nanocrystals; for PbS, the position of the first excitonic peak varies linearly with the amount of oleic acid at a given injection temperature, making it the finest size lever. For CsPbX3, the oleic acid/oleylamine ratio sets the shape. An amount of ligand given as a volume without grade is ambiguous. | R9, R10, R6 |
| **Concentration of the precursors in the flask and in the injected solution**<br/>`molar_concentration` | mol/L | mix | The concentration sets the initial supersaturation, hence the number of nuclei and the final size at full conversion; a higher concentration generally gives smaller but more numerous crystals, with a risk of prolonged nucleation. It also governs scale-up. | R4, R3 |
| **Cation/anion molar ratio of the precursors**<br/>`molar_ratio` |  | mix | The deficient precursor limits the final size and the excess of the other remains in solution or on the surface; for perovskites and chalcogenides, the ratio also changes the surface composition and luminescence. It can often be calculated but is rarely written. | R9, R10 |
| **Degassing: temperature, duration and vacuum (or purge) before injection**<br/>`temperature` | °C | degas | Heating under vacuum (typically 100–120 °C for 30 min to 1 h) removes water, oxygen and the acetic acid or water formed by complexation of oxides and acetates; insufficient degassing leaves water that hydrolyzes the precursors or oxidizes surfaces, and changes reactivity. The detailed CsPbBr3 protocol makes it an external reproducibility factor. | R11, R10 |
| **Atmosphere during the reaction (nitrogen, argon, Schlenk line, glovebox for the precursors)**<br/>`atmosphere` |  | inject | Phosphine-chalcogen, silyl or organometallic precursors oxidize or hydrolyze in air; an air leak during growth degrades the quantum yield and may change the phase. Whether the precursors are prepared in a glovebox or not is useful information. | R2, R11 |
| **Injection temperature (flask temperature at the moment of injection)**<br/>`temperature` | °C | inject | The injection temperature sets the reactivity at the moment of nucleation: for CsPbX3, the size (4–15 nm) is set by temperature (140–200 °C) rather than duration, growth taking 1–3 s; for PbS, each injection temperature (95 to 185 °C) gives its own size/oleic acid line. It is stated in only one of the three injection steps in the v2 extractions. | R10, R9, R2 |
| **Injection mode (fast, all at once by syringe; injection time; needle and diameter)**<br/>`addition_mode` |  | inject | Nucleation-growth separation assumes injection in less than one second into a well-stirred medium; slow injection prolongs nucleation and broadens the size distribution. This is the hardest point to reproduce and scale up, hence the value of automated syringes. | R4, R1, R3 |
| **Growth temperature after injection (if different from the injection temperature)**<br/>`temperature_growth`<br/>*only if: different from the injection temperature* | °C | react | Growth is often conducted below the injection temperature (CdTe injected at about 240 °C and grown at 190–220 °C); too hot a growth triggers Ostwald ripening that broadens the distribution, too cold a growth leaves unconsumed monomers. Authors sometimes adjust this temperature during the synthesis by following the width of the absorption band. | R2, R4 |
| **Growth time between injection and quenching**<br/>`duration` | s | react | For chalcogenides, size increases over minutes to hours and aliquots give a series of sizes; for CsPbX3, most of it happens within a few seconds and quenching must follow in less than 5 s. The duration must be given with its starting point (end of injection). | R10, R11, R2 |
| **Quenching of the reaction (ice bath, removal of heating, addition of cold solvent) and delay**<br/>`cooling` |  | quench | For fast syntheses, immediate quenching in ice water stops growth and avoids impurity phases; air cooling lets growth continue for minutes. The mode and delay are needed to reproduce the size. | R11, R10 |
| **Purification: antisolvent (nature, volume ratio) and redispersion solvent**<br/>`antisolvent` | v/v | add | The polar antisolvent (acetone, methanol, methyl acetate) precipitates the nanocrystals but also removes part of the surface ligands; for halide perovskites, too polar an antisolvent degrades them. The ligand content after purification changes the quantum yield and colloidal stability. | R11, R2 |

### Recommended (5)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Volume and temperature of the injected solution**<br/>`volume` | mL | inject | A cold solution of a few milliliters injected into a few tens of milliliters lowers the temperature by several tens of degrees, which is part of the mechanism that stops nucleation; the volume ratio sets the size of this drop. Rarely specified, it can often be deduced from the amounts. | R2, R4 |
| **Stirring (speed, type of stirrer, flask size)**<br/>`stirring_speed` | rpm | react | Mixing of the injected solution determines the homogeneity of supersaturation, hence the width of the size distribution; it depends on the speed and the geometry of the stir bar and flask, which explains part of the scale-up difficulties. | R4 |
| **Centrifugation (speed or acceleration, duration) and any size selection**<br/>`centrifuge_speed` | rpm | centrifuge | Centrifugation and size-selective precipitation remove the smallest or largest particles; the published distribution may depend as much on this step as on the synthesis. Selective precipitation is explicitly used in the reference CdSe route. | R2, R11 |
| **Number of precipitation and redispersion cycles**<br/>`repetitions` |  | wash | Each cycle removes free and bound ligands; two or three cycles are common, beyond which colloidal stability and quantum yield decline. Given in about half of the washes in the v2 extractions. | R11 |
| **Storage (solvent, concentration, atmosphere, light, temperature, time before measurement)**<br/>`storage_conditions` |  | store | Nanocrystals evolve after synthesis (oxidation, ligand loss, phase transformation of perovskites); the delay and conditions between synthesis and measurement explain differences in quantum yield. The CsPbBr3 protocol ranks these conditions among the reproducibility factors. | R11 |

## Results to record on the product

- Chemical yield (fraction of the limiting precursor converted) `yield` (%)

<details>
<summary>What each source contributes (11)</summary>

- **R1**: Model of burst nucleation followed by controlled growth, underlying all syntheses of monodisperse nanocrystals.
- **R2**: Founding article on hot injection: rapid injection of organometallics into a hot coordinating solvent, discrete nucleation, controlled growth, tuning of the growth temperature, size-selective precipitation; injection and growth temperatures by composition.
- **R3**: Reference review on the synthesis of monodisperse nanocrystals (hot injection, gradual heating, thermal decomposition, polyol) and on the mechanisms of nucleation and size focusing. Serves as a handbook.
- **R4**: Review of the mechanisms of both methods (burst nucleation, diffusion-limited growth, focusing) and theoretical explanation of the role of supersaturation, concentration and mixing.
- **R5**: Roles of oleylamine (solvent, ligand, reducing agent, complexing agent forming secondary precursors); commercial quality and impurities. Cited for reagent_purity.
- **R6**: Introduces non-coordinating octadecene: monomer reactivity, hence size, is tuned by the oleic acid concentration (more acid, larger crystals).
- **R7**: The phosphorus impurities of commercial TOPO vary from lot to lot and determine the growth of CdSe dots, rods or wires; identification by 31P NMR and controlled re-addition into purified TOPO to make syntheses reproducible.
- **R8**: Compares 70% technical oleylamine with purer grades, identifies trans isomers and carbamates formed with CO2 from the air, and proposes a purification; justifies reporting grade and lot. Authors to be retrieved from the PC.
- **R9**: Reproducible linear relationship between the amount of oleic acid and the position of the PbS excitonic peak for injection temperatures of 95 to 185 °C; size is set by the oleic acid at a given injection temperature.
- **R10**: Reference route for CsPbX3: cesium oleate injected into PbX2 solubilized by oleylamine/oleic acid in octadecene at 140–200 °C; growth in 1–3 s, size set by temperature rather than duration.
- **R11**: Detailed protocol and intrinsic and extrinsic reproducibility factors: precursor preparation, ice-bath quenching in less than 5 s, purification and storage.

</details>
