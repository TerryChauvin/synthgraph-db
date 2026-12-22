<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/heat_up.md">Français</a> · <a href="../../../es/grids/methods/heat_up.md">Español</a></p>

# Gradual heating (colloidal 'heat-up' synthesis)

`heat_up` · [Back to method grids](README.md)

> All the reagents are mixed cold, then heated following a controlled ramp.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 7 recommended |
| **Sources** | 11, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Park J., An K., Hwang Y., Park J.-G., Noh H.-J., Kim J.-Y., Park J.-H., Hwang N.-M., Hyeon T., Ultra-large-scale syntheses of monodisperse nanocrystals, Nature Materials 3, 891–895, 2004. | seminal article | [DOI](https://doi.org/10.1038/nmat1251) | not yet |
| R2 | Kwon S. G., Piao Y., Park J., Angappane S., Jo Y., Hwang N.-M., Park J.-G., Hyeon T., Kinetics of monodisperse iron oxide nanocrystal formation by « heating-up » process, Journal of the American Chemical Society 129, 12571–12584, 2007. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ja074633q) | not yet |
| R3 | Kwon S. G., Hyeon T., Formation mechanisms of uniform nanocrystals via hot-injection and heat-up methods, Small 7, 2685–2702, 2011. | review | [DOI](https://doi.org/10.1002/smll.201002022) | not yet |
| R4 | van Embden J., Chesman A. S. R., Jasieniak J. J., The heat-up synthesis of colloidal nanocrystals, Chemistry of Materials 27, 2246–2285, 2015. | review | [DOI](https://doi.org/10.1021/cm5028964) | not yet |
| R5 | Kwon S. G., Hyeon T., Colloidal chemical synthesis and formation kinetics of uniformly sized nanocrystals of metals, oxides, and chalcogenides, Accounts of Chemical Research 41, 1696–1709, 2008. | review | [DOI](https://doi.org/10.1021/ar8000537) | not yet |
| R6 | Hufschmid R., Arami H., Ferguson R. M., Gonzales M., Teeman E., Brush L. N., Browning N. D., Krishnan K. M., Synthesis of phase-pure and monodisperse iron oxide nanoparticles by thermal decomposition, Nanoscale 7, 11142–11154, 2015. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/c5nr01651g) | not yet |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | not yet |
| R8 | Nader K., Castellanos-Rubio I., Orue I., Iglesias-Rojas D., Barón A., Gil de Muro I., Lezama L., Insausti M., Getting insight into how iron(III) oleate precursors affect the features of magnetite nanoparticles, Journal of Solid State Chemistry 316, 123619, 2022. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.jssc.2022.123619) | not yet |
| R9 | Sun S., Zeng H., Size-Controlled Synthesis of Magnetite Nanoparticles, Journal of the American Chemical Society 124, 8204–8205, 2002. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ja026501x) | not yet |
| R10 | Ullrich A., Rahman M. M., Azhar A., Kühn M., Albrecht M., Synthesis of iron oxide nanoparticles by decomposition of iron-oleate: influence of the heating rate on the particle size, Journal of Nanoparticle Research 24, 183, 2022. | article on the effect of a parameter | [DOI](https://doi.org/10.1007/s11051-022-05554-9) | not yet |
| R11 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | review | [DOI](https://doi.org/10.1002/anie.200603148) | not yet |

## Explanation

Synthesis of colloidal nanocrystals in which all the reagents (metal precursor, often a metal carboxylate complex or an acetylacetonate, ligands and high-boiling solvent) are mixed at low temperature and then heated following a controlled program to an aging temperature (often reflux, 250–330 °C). Monomers accumulate during the ramp up to a burst nucleation, followed by size focusing: the same theoretical framework as hot injection applies. The heating rate, any intermediate dwell, the final temperature and duration set size and shape; the method lends itself to producing tens of grams.

**What the grid covers.** Included: heating of a complete mixture from room temperature (or after degassing) with ramp, dwells and reflux, including the 'non-injection' variants of quantum dots. Excluded: rapid injection of a reagent into a hot medium (hot_injection); heating in an autoclave (solvothermal); reflux in a polar solvent without a controlled nucleation program (solution_reflux, e.g. a simple polyol route); separate preparation of the metal oleate complex (precursor_preparation, a route of its own if the authors detail it). The route also carries thermal_decomposition when the precursor is a complex that decomposes (iron oleate).

**Usual steps**: `dissolve`, then `mix`, then `degas`, then `heat`, then `react`, then `cool`, then `add`, then `centrifuge`, then `wash`, then `disperse`, then `store`, then `collect`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Nature of the metal precursor (oleate, acetylacetonate, carbonyl; prepared or commercial)**<br/>`precursor_identity` |  | mix | The decomposition temperature of the precursor sets the moment of nucleation: the iron oleate complex decomposes at about 320 °C, iron acetylacetonate much lower, giving different programs and sizes. An 'iron oleate' precursor is not a defined species: how it is prepared changes the size and shape of the particles obtained. | R4, R9, R7 |
| **Preparation of the metal carboxylate complex (reagents, solvents, washing, drying, aging)**<br/>`metal_complex_preparation` |  | mix | Five different preparations of iron(III) oleate give magnetites of 10 to 40 nm with cuboctahedral, octahedral or spherical shapes; an iron/oleate ratio of 3 or less gives octahedra. Drying (residual water and solvent, free acid) and aging of the complex change its composition. This is the main source of irreproducibility of the method and the step most often summarized in one sentence. | R9, R7, R8 |
| **Purity and supplier of ligands and solvents (oleic acid, sodium oleate, octadecene)**<br/>`reagent_purity` | % | mix | With low-quality sodium oleate, the size and shape selectivity of iron oxide nanocubes is partly lost; technical oleic acid (90%) and octadecene contain isomers and oxides that change the kinetics. | R7 |
| **High-boiling solvent (1-octadecene, dioctyl ether, docosene) and volume**<br/>`solvent` |  | mix | The boiling point of the solvent sets the reflux temperature, hence the ceiling of the synthesis: switching from dioctyl ether to octadecene or a heavier alkane varies the size by several nanometers, as exploited by large-scale iron oxide syntheses. Adding the precursor slightly raises the reflux temperature. | R1, R6, R7 |
| **Concentration of the metal precursor**<br/>`molar_concentration` | mol/L | mix | The precursor concentration, along with the amount of surfactant, temperature, ramp and duration, is among the parameters adjusted to obtain sizes from 2 to 30 nm; it also changes the amount of heat to be supplied and the actual ramp time at the gram scale. | R6, R1 |
| **Excess ligand (oleic acid, oleylamine, sodium oleate): nature and ratio to the metal**<br/>`ligand_concentration` | mol/mol | mix | A large excess of oleic acid (up to 25:1) delays nucleation and gives larger, uniform particles, with a trade-off between large size and narrow distribution; the oleic acid/sodium oleate ratio controls the shape (spheres or cubes). The ratio to report is moles of free ligand per mole of metal. | R6, R7 |
| **Degassing: temperature, duration and vacuum before the ramp**<br/>`temperature` | °C | degas | A dwell under vacuum at about 100 °C for around one hour removes water and light solvents (hexane) from the complex; residual water changes the decomposition and may favor hydroxides or modify the shape. No heat-up route appears in the v2 extractions; in injection routes, degassing is described when it exists. | R7, R6 |
| **Atmosphere (nitrogen, argon, flowing or static) during the ramp and reflux**<br/>`atmosphere` |  | heat | For iron oxides, the available oxygen determines the phase (wüstite Fe1−xO, magnetite, core-shell Fe1−xO\|Fe3−δO4) and hence the magnetic properties; phase purity is controlled partly by the atmosphere. A gas flow also carries away volatile decomposition products. | R6, R7 |
| **Heating rate toward the aging temperature**<br/>`heating_rate` | °C/min | heat | This is the parameter specific to the method: with iron acetylacetonate, going from 6.4 to 0.8 °C/min increases the size from about 6 to 27 nm; with iron oleate, the effect of the ramp on size is measured between 1 and several °C/min, and too slow a ramp (2.2 °C/min) gave polydisperse particles. The actual ramp depends on the power of the heating mantle and the volume, and failure to hold the ramp set point is common. | R10, R7, R6 |
| **Aging or reflux temperature (measured in the solution)**<br/>`temperature_final` | °C | react | Burst nucleation occurs near the decomposition temperature of the complex (about 320 °C for iron oleate): a few degrees more or less change the decomposition rate and size. The actual reflux temperature depends on the solvent, the precursor added and the loss of volatile compounds; it must be measured in the solution with a controlling thermocouple. | R2, R7, R6 |
| **Duration of the dwell at the final temperature**<br/>`duration` | min | react | After nucleation, the distribution narrows (focusing) and then broadens if the dwell is prolonged (ripening); the reflux time, together with temperature and surfactant, sets the size and shape of iron oxide nanocrystals. It must be counted from the moment the final temperature is reached. | R2, R7, R3 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Intermediate dwell (nucleation or decomposition): temperature and duration**<br/>`temperature_intermediate` | °C | heat | Many protocols include a dwell (for example around 200 °C) to accumulate monomers or decompose the precursor before raising to reflux; this dwell separates nucleation and growth and its duration changes the size. Its absence must be distinguished from an omission. | R11, R2, R5 |
| **Temperature measurement and control (thermocouple in the solution, controller, heating mantle)**<br/>`temperature_measurement_method` |  | heat | The ramp and final temperature are reproducible only if measured in the solution and controlled; a heating-mantle set point or a bath temperature does not tell the temperature of the mixture. Careful protocols state the controller used. | R7 |
| **Stirring during the ramp and dwell**<br/>`stirring_speed` | rpm | react | Mixing homogenizes the temperature in a flask heated from below; at large scale (tens of grams), the thermal gradient and mixing quality become limiting for monodispersity. | R1, R4 |
| **Cooling after the dwell (removal of heating, air, bath)**<br/>`cooling` |  | cool | Slow cooling from 300 °C lasts several minutes during which growth continues; it may also be when oxidation occurs if the atmosphere is not maintained. | R6 |
| **Post-synthesis oxidation or treatment in solution (air, oxidant, mild annealing) to fix the phase**<br/>`post_oxidation` |  | react | Iron oxides obtained by decomposition often contain a wüstite core; controlled oxidation after synthesis gives a single phase and strongly changes the magnetic properties. When it exists, it must be described as a step. | R6, R7 |
| **Purification: antisolvent, volume ratio, redispersion solvent**<br/>`antisolvent` | v/v | add | Ethanol, acetone or isopropanol precipitate the particles and remove excess ligand; the choice and number of cycles set the amount of residual ligand, hence dispersibility and subsequent ligand exchange. | R6 |
| **Centrifugation (speed, duration, number of cycles) and size selection**<br/>`centrifuge_speed` | rpm | centrifuge | As with hot injection, selective centrifugation sorts sizes; the published distribution may depend on it. For magnetic particles, magnetic separation sometimes replaces centrifugation and must then be described. | R1 |

## Results to record on the product

- Yield and mass per batch `yield` (%)

<details>
<summary>What each source contributes (11)</summary>

- **R1**: Founding article on the heat-up route by decomposition of metal oleate complexes: up to 40 g of monodisperse nanocrystals per batch, without size sorting; size set by the solvent (boiling point).
- **R2**: Kinetics of the heat-up route: decomposition of the iron oleate complex at about 320 °C, intermediates acting as monomers, burst nucleation then focusing; model showing that heat-up and hot injection fall under the same LaMer framework.
- **R3**: Review of formation mechanisms in both methods; background reference for focusing and the role of the monomer supply rate.
- **R4**: Review dedicated to the heat-up method (mechanisms, choice of precursors, control by ramp and reactivity); serves as a handbook. Title, authors, year and DOI taken from the bibliography of a Springer chapter; article not opened.
- **R5**: Describes the heat-up route in three stages (monomer accumulation, burst nucleation at the dwell, growth) and its variants (thermal decomposition, non-hydrolytic sol-gel, thermal reduction of Pd(acac)2). Secondary background reference.
- **R6**: Template for the synthesis of iron oxide nanoparticles from 2 to 30 nm: precursor concentration, excess surfactant (up to 25:1, larger particles), temperature, ramp and duration tuned for size; control of phase purity.
- **R7**: Relative importance of reagent purity (low-quality sodium oleate), oleic acid/sodium oleate ratio, reflux temperature and ramp (2.2 versus 2.6–3.3 °C/min) for size (8–27 nm) and shape; temperature regulated by a controller; adding the precursor raises the reflux temperature.
- **R8**: Five iron(III) oleates prepared under different conditions give magnetites of 10 to 40 nm and different shapes; an Fe/oleate ratio of 3 or less gives well-faceted octahedra.
- **R9**: Reference route by decomposition of Fe(acac)3 in the presence of oleic acid, oleylamine and a diol, with intermediate dwells and reflux; title, year and DOI taken from the bibliographies of R6 and R10.
- **R10**: Effect of the heating rate (from 1 °C/min, up to 318 °C) on the size of iron oxides from oleate; recalls that for Fe(acac)3 the size goes from 6.3 to 27 nm when the ramp goes from 6.4 to 0.8 °C/min.
- **R11**: Reference review covering the decomposition of metal-surfactant complexes, aging dwells and digestive ripening; source for intermediate dwells.

</details>
