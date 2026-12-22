<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/electrospinning.md">Français</a> · <a href="../../../es/grids/methods/electrospinning.md">Español</a></p>

# Electrospinning and heat treatments of the fibers

`electrospinning` · [Back to method grids](README.md)

> A high voltage draws a polymer solution into very fine fibers.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 14 essential, 9 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Xue J., Wu T., Dai Y., Xia Y., Electrospinning and electrospun nanofibers: methods, materials, and applications, Chemical Reviews, 2019. | review | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6589095/) | not yet |
| R2 | Szewczyk P. K., Stachewicz U., The impact of relative humidity on electrospun polymer fibers: from structural changes to fiber morphology, Advances in Colloid and Interface Science 286, 102315, 2020. | review | [DOI](https://doi.org/10.1016/j.cis.2020.102315) | not yet |
| R3 | Chinnappan B. A., Krishnaswamy M., Xu H., Hoque M. E., Electrospinning of biomedical nanofibers/nanomembranes: effects of process parameters, Polymers 14(18), 3719, 2022. | review | [DOI](https://doi.org/10.3390/polym14183719) | not yet |
| R4 | Ahmadi Bonakdar M., Rodrigue D., Electrospinning: processes, structures, and materials, Macromol 4(1), 4, 2024. | review | [DOI](https://doi.org/10.3390/macromol4010004) | not yet |

## Explanation

A polymer solution (or melt), possibly containing inorganic precursors or particles, is pushed at a constant flow rate into a needle held at high voltage (typically 10 to 30 kV) facing a grounded collector; the Taylor cone emits a charged jet that is stretched by whipping instability while the solvent evaporates, and fibers from a few tens of nanometers to a few micrometers are deposited as a mat. Ceramic or carbon fibers are then obtained by stabilization, calcination or carbonization. The diameter and morphology (beads, pores, core-shell, alignment) depend jointly on the solution, the process and the environment.

**What the grid covers.** Included: solution or melt electrospinning, with single, coaxial, side-by-side or needleless spinnerets, on a flat collector, rotating drum or parallel electrodes, with the solution preparation steps and the heat treatments that transform the fibers (stabilization in air, calcination, carbonization). Excluded: electrostatic spraying of droplets (electrospraying), which uses the same setup but produces particles, to be classed under spray or solution_film_deposition depending on use; wet spinning or blow spinning without an electric field; carbonization of a non-spun polymer (pyrolysis_carbonization). Synthesis of the precursor sol falls under sol_gel when described separately.

**Usual steps**: `dissolve`, then `stir`, then `age`, then `electrospin`, then `dry`, then `calcine`, then `pyrolyze`.

## Parameters

### Essential (14)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Carrier polymer: nature and molar mass**<br/>`polymer_molecular_weight` | g/mol | dissolve | The molar mass sets the degree of chain entanglement at a given concentration, which is the condition for the jet not to break into droplets: too low a molar mass gives beads or electrospraying, a higher one continuous, smoother fibers. The same polymer (PVP, PAN, PVA) exists in several grades, and the grade is often omitted although it changes the useful concentration by a large factor. | R1, R3, R4 |
| **Polymer concentration in the solution**<br/>`mass_concentration` | wt% or g/mL | dissolve | Concentration, molar mass and viscosity are linked: below a critical entanglement concentration, the jet breaks up into beads; above it, fiber diameter increases with concentration; if too high, the solution clogs the needle. There is therefore an optimal concentration for each polymer-solvent pair. State whether the percentage is by mass or mass per volume. | R1, R3, R4 |
| **Solvent or solvent mixture**<br/>`solvent` |  | dissolve | The volatility of the solvent sets the solidification of the jet (a solvent that is not volatile enough gives wet, fused fibers; one too volatile clogs the needle); its dielectric constant and conductivity set the electrical stretching; its miscibility with water determines humidity-induced phase separation and surface porosity. Mixtures (DMF/THF, ethanol/water) must be given with their proportions. | R1, R2, R4 |
| **Ratio of inorganic precursor or filler to polymer**<br/>`mass_ratio` | mass ratio | dissolve | For ceramic or doped carbon fibers, the proportion of metal salt, alkoxide or particles relative to the polymer sets the shrinkage on calcination, the continuity of the final fibers, their porosity and the crystallite size. Too high a loading makes the solution unspinnable or gives brittle fibers. It is often given as absolute masses without the solvent volume, which prevents recalculating the concentration. | R1 |
| **Applied voltage (and polarity)**<br/>`potential_current` | kV | electrospin | The voltage, relative to the distance (field in kV/cm), provides the electrostatic force that stretches the jet: above the threshold for Taylor cone formation, a higher voltage tends to thin the fibers, but too high a voltage destabilizes the cone, multiplies the jets and may increase beading. There is an optimal range specific to each solution. The polarity and any negative voltage on the collector must be specified. | R1, R3, R4 |
| **Solution flow rate (syringe pump)**<br/>`addition_rate` | mL/h | electrospin | The flow rate (often 0.1 to 2 mL/h) must balance the amount of solution carried off by the jet: too high, it gives thicker, wet, beaded fibers; too low, the cone retracts and the jet is interrupted. In coaxial spinning, the core and sheath flow rates set the thickness ratio. | R1, R3, R4 |
| **Needle tip-to-collector distance**<br/>`distance` | cm | electrospin | The distance sets the electric field at a given voltage and the flight time of the jet, hence the time for solvent evaporation: too short, the fibers arrive wet and fuse; longer, they are thinner and drier. A range of 10 to 20 cm is common, with 13 to 15 cm often given as optimal for biomedical polymers. | R3, R1 |
| **Spinneret configuration (single needle, coaxial, side-by-side, multi-needle, needleless)**<br/>`spinneret_configuration` |  | electrospin | A coaxial spinneret yields core-shell fibers, or hollow ones after removal of the core; a side-by-side spinneret yields Janus fibers; needleless devices change the field and the output. The final morphology cannot be reproduced without this information, or without the flow rates of each channel. | R1, R4 |
| **Collector: nature (plate, drum, disk, parallel electrodes, liquid) and deposition support**<br/>`collector_type` |  | electrospin | A flat collector gives a random mat, a drum or disk rotating at high speed aligns the fibers, and two parallel electrodes separated by a gap produce suspended aligned fibers. The support placed on the collector (aluminum foil, paper, conductive substrate) determines the discharge of the fibers and the mat thickness. Alignment changes the mechanical and electrical properties of the mat. | R4, R1 |
| **Relative humidity during spinning**<br/>`humidity` | % | electrospin | Relative humidity governs solvent evaporation and charge dissipation; it acts on almost all fiber properties: morphology, surface porosity by phase separation, diameter, mechanical properties, wettability, crystalline phase. High humidity gives thicker or porous fibers depending on the polymer-solvent pair; too low a humidity causes breaks. It is the parameter most often missing and one of the leading causes of irreproducibility. | R2, R1, R3 |
| **Stabilization temperature in air (PAN fibers and carbonizable polymers)**<br/>`temperature` | °C | calcine | Oxidative stabilization (typically 230 to 300 °C in air for PAN) cyclizes and crosslinks the polymer so that it does not melt during carbonization; too low or too short, the fibers fuse; too high, they partially burn. It must be given with the duration and ramp. | R1 |
| **Heating rate for stabilization and calcination**<br/>`heating_rate` | °C/min | calcine | A slow ramp (1 to 5 °C/min) allows time for the exothermic stabilization reactions and the release of organics without melting or breaking the fibers; a fast ramp gives fragmented or hollow fibers through outgassing. The ramp also sets the grain size of ceramic fibers. | R1 |
| **Calcination temperature (ceramic fibers) or carbonization temperature (carbon fibers)**<br/>`temperature` | °C | pyrolyze | The final temperature sets the crystalline phase and crystallite size of oxide fibers, and the degree of graphitization, conductivity and remaining nitrogen or heteroatom content of carbon fibers. It is accompanied by shrinkage that reduces fiber diameter by half or more. | R1 |
| **Heat-treatment atmosphere (air, N2, Ar, NH3)**<br/>`atmosphere` |  | pyrolyze | In air, the polymer burns and leaves oxide fibers; under inert gas, it carbonizes and may reduce the cations to metal or carbide in a carbon matrix; under NH3, it is nitrogen-doped. The atmosphere thus chooses the final material from the same fibers. | R1 |

### Recommended (9)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Proportions of a solvent mixture**<br/>`volume_ratio` | v/v | dissolve | Changing the proportion of a volatile cosolvent changes the evaporation rate and morphology (smooth or porous fibers, ribbons) without changing the polymer; it is a common tuning lever, often stated without a unit (mass or volume). | R2, R4 |
| **Solution conductivity (added salts or acids)**<br/>`solution_conductivity` | µS/cm | dissolve | Higher conductivity increases the charge density of the jet and its stretching: adding salts or mineral acids gives thinner fibers and eliminates beads. The metal precursors added for inorganic fibers change the conductivity considerably. It is almost never measured. | R1, R3 |
| **Measured solution viscosity**<br/>`solution_viscosity` | Pa·s | dissolve | Viscosity summarizes the combined effect of concentration and molar mass and makes it possible to transfer a recipe from one polymer batch to another. Together with humidity, it plays a role in the formation of pores and flattened fibers. It is rarely measured. | R2, R3 |
| **Stirring time and temperature to dissolve and homogenize**<br/>`duration` | h | stir | High-molar-mass polymers (PAN, PVP) require hours of stirring, often hot, to dissolve completely; a poorly dissolved solution contains gels that clog the needle and create defects. For alkoxide sols, the time between preparation and spinning (aging) raises the viscosity through condensation. | R1 |
| **Needle inner diameter (gauge)**<br/>`dimension` | mm or gauge | electrospin | The orifice diameter sets the size of the Taylor cone and the stability of the jet; a finer needle generally gives thinner fibers and fewer beads, but clogs more easily with concentrated or filled solutions. The size is often given in gauge, to be converted. | R4, R3 |
| **Rotation speed or linear velocity of the rotating collector**<br/>`collector_rotation_speed`<br/>*only if: rotating collector* | rpm | electrospin | Above a surface speed close to that of the jet, the collector stretches and aligns the fibers; below it, the orientation remains random. The linear velocity (drum diameter × speed) is the transferable quantity, the drum diameter often being omitted. | R4 |
| **Ambient temperature of the spinning chamber**<br/>`temperature` | °C | electrospin | A higher temperature lowers viscosity and accelerates evaporation, which generally gives thinner fibers; it interacts with humidity. It is rarely controlled and rarely reported. | R3, R4 |
| **Spinning duration (mat thickness or mass)**<br/>`duration` | h | electrospin | The duration sets the mass and thickness of the collected mat, hence the amount of material available and the thickness of freestanding electrodes; a thick mat insulates the collector and alters the deposition of the last fibers. It is useful for reproducing the areal mass. | R4 |
| **Duration of the calcination or carbonization dwell**<br/>`duration` | h | pyrolyze | The dwell duration controls grain growth and sintering between fibers; a long dwell makes ceramic fibers more crystalline but more brittle. | R1 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Background review of electrospinning: principle and setup, process parameters (voltage, flow rate, distance), solution parameters (conductivity increased by salts) and environmental parameters (humidity, temperature), organic and inorganic materials, ceramic and carbon fibers by heat treatment. DOI not displayed on the page consulted (PMC version).
- **R2**: Review devoted to relative humidity, shown to be decisive for the morphology, mechanics, wettability, phase and surface potential of fibers, across more than 20 polymers; stresses its role in the repeatability of the process.
- **R3**: Review of parameter effects: optimal concentration, molar mass and conductivity, voltage and flow rate, optimal distance of 13 to 15 cm, humidity (thicker fibers) and temperature (thinner fibers).
- **R4**: Recent review classifying the parameters into solution (molar mass, concentration, conductivity, surface tension, solvent), process (flow rate, voltage, distance, needle diameter, type of fixed or moving collector) and ambient (temperature, humidity, air velocity); resulting structures (core-shell, hollow, porous, aligned) and collectors.

</details>
