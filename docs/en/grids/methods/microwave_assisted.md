<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/microwave_assisted.md">Français</a> · <a href="../../../es/grids/methods/microwave_assisted.md">Español</a></p>

# Microwave-assisted synthesis in solution

`microwave_assisted` · [Back to method grids](README.md)

> Microwaves heat the solution directly, hence quickly and throughout its volume.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 12 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Kappe C. O., Controlled Microwave Heating in Modern Organic Synthesis, Angewandte Chemie International Edition 43, 6250–6284, 2004. | review | [DOI](https://doi.org/10.1002/anie.200400655) | not yet |
| R2 | Bilecka I., Niederberger M., Microwave chemistry for inorganic nanomaterials synthesis, Nanoscale 2, 1358–1374, 2010. | review | [DOI](https://doi.org/10.1039/b9nr00377k) | not yet |
| R3 | Baghbanzadeh M., Carbone L., Cozzoli P. D., Kappe C. O., Microwave-assisted synthesis of colloidal inorganic nanocrystals, Angewandte Chemie International Edition 50, 11312–11359, 2011. | review | [DOI](https://doi.org/10.1002/anie.201101274) | not yet |
| R4 | Herrero M. A., Kremsner J. M., Kappe C. O., Nonthermal Microwave Effects Revisited: On the Importance of Internal Temperature Monitoring and Agitation in Microwave Chemistry, Journal of Organic Chemistry 73, 36–47, 2008. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/jo7022697) | not yet |
| R5 | Obermayer D., Kappe C. O., On the importance of simultaneous infrared/fiber-optic temperature monitoring in the microwave-assisted synthesis of ionic liquids, Organic & Biomolecular Chemistry 8, 114–121, 2010. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/b918407d) | not yet |
| R6 | Damm M., Kappe C. O., Parallel microwave chemistry in silicon carbide reactor platforms: an in-depth investigation into heating characteristics, Molecular Diversity 13, 529–543, 2009. | article on the effect of a parameter | [DOI](https://doi.org/10.1007/s11030-009-9167-3) | not yet |
| R7 | Pein A., Baghbanzadeh M., Rath T., Haas W., Maier E., Amenitsch H., Hofer F., Kappe C. O., Trimmel G., Investigation of the formation of CuInS2 nanoparticles by the oleylamine route: comparison of microwave-assisted and conventional syntheses, Inorganic Chemistry 50, 193–200, 2011. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ic101651p) | not yet |
| R8 | Chikan V., McLaurin E. J., Rapid Nanoparticle Synthesis by Magnetic and Microwave Heating, Nanomaterials 6(5), 85, 2016. | review | [DOI](https://doi.org/10.3390/nano6050085) | not yet |
| R9 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | article on the effect of a parameter | [DOI](https://doi.org/10.3762/bjoc.9.244) | not yet |

## Explanation

Solution synthesis heated by dielectric absorption of microwave radiation (most often 2,45 GHz) by the solvent, ions or precursors, in an open vessel (reflux) or a closed one (sealed vial, pressure reactor). Rapid volumetric heating ('flash heating') shortens reaction times from several hours to a few minutes and favors a brief nucleation; controlled studies attribute most of the differences from conventional heating to the actual temperature and its homogeneity, not to a non-thermal effect. Range: 60–250 °C, up to 20–30 bar in a dedicated reactor. Products: colloidal nanocrystals, oxides, MOFs, zeolites, carbon dots.

**What the grid covers.** Included: any liquid-phase route in which microwaves are the heat source, in a modified domestic oven or a dedicated single- or multimode reactor, open or sealed; the 'microwave hydrothermal' and 'microwave solvothermal' variants fall under this method, possibly combined with hydrothermal or solvothermal if the article stresses the autoclave. Excluded: microwave sintering or calcination of a solid (thermal_treatment), microwave plasma (plasma_synthesis), microwave-ignited combustion (solution_combustion), microwave drying alone (a dry step of another route), microwave-heated continuous reactor (flow_synthesis with this method as secondary).

**Usual steps**: `dissolve`, then `mix`, then `add`, then `adjust_ph`, then `stir`, then `transfer`, then `microwave_heating`, then `cool`, then `centrifuge`, then `filter`, then `dialyze`, then `wash`, then `dry`, then `collect`.

## Parameters

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Nature of the precursors (salt and counter-ion, hydration state, complex or ligand)**<br/>`precursor_identity` |  | dissolve | Ions and polar precursors themselves absorb microwaves: changing the counter-ion or the ionic concentration changes the absorption and heating rate, in addition to the chemistry. The exact nature of the precursors is therefore doubly necessary. | R2, R3 |
| **Solvent (nature and mixture), with its absorbing ability (loss tangent)**<br/>`solvent` |  | mix | The heating rate depends on the loss tangent of the medium: ethylene glycol, ionic aqueous solutions or DMSO heat very fast, octadecene or toluene barely at all, unless a precursor or a susceptor absorbs. In weakly absorbing solvents, it is the wall that heats and the infrared sensor overestimates the solution temperature. The solvent therefore sets both the chemistry and the reality of the heating. | R3, R8, R2 |
| **Precursor concentration**<br/>`molar_concentration` | mol/L | mix | As with conventional heating, concentration sets supersaturation and the number of nuclei; in addition, a more ionic solution absorbs more and heats faster. Comparisons of microwave versus conventional heating are valid only at identical concentration, volume and profile. | R7, R3 |
| **Molar ratios of the reactants (cations, ligand, base, surfactant)**<br/>`molar_ratio` |  | mix | The ratios set the phase and stoichiometry as in the corresponding conventional route; within the very short microwave durations, a deviation in ratio can leave intermediates unconverted. To be given explicitly, not only as masses. | R2 |
| **Ligand, surfactant or stabilizing polymer (nature, amount)**<br/>`capping_agent` |  | add | Colloidal nanocrystals prepared under microwaves rely on the same ligands as with conventional heating (oleylamine, oleic acid, PVP); their amount sets size and shape, and some polar ligands contribute to absorption. | R3, R7 |
| **Apparatus (dedicated single-mode or multimode reactor, modified domestic oven), make and model**<br/>`microwave_reactor_type` |  | microwave_heating | A domestic oven controls neither temperature nor field homogeneity: power is chopped into cycles, the position of the vessel matters and the actual temperature is unknown, which makes the synthesis hard to reproduce. A single-mode reactor concentrates the field on a small volume; a multimode one processes several vessels, with hot spots. The model makes it possible to find the temperature measurement mode and the maximum power. | R1, R2 |
| **Vessel (open with reflux or sealed; glass, PTFE, silicon carbide; volume)**<br/>`reactor_type` |  | microwave_heating | In a sealed vessel, the boiling point is exceeded under pressure; in an open one, the temperature is capped at reflux. The material matters: a silicon carbide vial absorbs microwaves and heats the medium by conduction, which removes the specific effect of the field and the hot spots (a method for controlling for non-thermal effects). The vessel volume also sets the filling and the pressure. | R6, R5 |
| **Dwell temperature (set point reached)**<br/>`temperature` | °C | microwave_heating | When the internal temperature is correctly measured and the mixture stirred, microwave and conventional heating give the same CuInS2 nanocrystals (phase, size, distribution, optical properties): temperature is therefore the parameter carrying most of the effect. A synthesis described only by a power is not reproducible. | R7, R4 |
| **Temperature measurement mode (external infrared sensor, internal fiber-optic probe, shielded thermocouple)**<br/>`temperature_measurement_method` |  | microwave_heating | The infrared sensor reads the outer surface of the vial: it lags or errs by several tens of degrees with strongly absorbing ionic liquids, and overestimates the temperature in weakly absorbing solvents (oleylamine, octadecene) where the glass heats more than the liquid. The immersed fiber-optic probe gives the actual temperature; IR-versus-fiber calibration models exist. Many published 'microwave effects' turned out to be temperature errors. | R5, R4, R8, R9 |
| **Microwave power (maximum or applied) and, for a domestic oven, on/off cycles**<br/>`power` | W | microwave_heating | At constant power or in a domestic oven, power and duty cycle are the only heating data: they must be given with the volume to estimate the heating rate. In temperature-controlled mode, the maximum allowed power sets the ramp rate. Power alone does not set the temperature. | R2, R3, R1 |
| **Dwell time at temperature (and total irradiation time)**<br/>`duration` | min | microwave_heating | CuInS2 nanocrystals are obtained in 90 s in total; on these time scales, one more minute changes the size by a few nanometers. State whether the reported duration includes the ramp. | R7 |
| **Stirring during irradiation**<br/>`stirring_speed` | rpm | microwave_heating | The field of a cavity is not homogeneous: without effective stirring, temperature gradients form in the mixture, and it is these, together with external temperature measurement, that explained conversion differences attributed to non-thermal effects. Stirring is therefore a condition of reproducibility, not a detail. | R4 |

### Recommended (12)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Initial pH in aqueous medium**<br/>`ph` |  | adjust_ph | In microwave hydrothermal synthesis, pH controls hydrolysis and phase as in a conventional autoclave; it also changes the ionic strength, hence the absorption. Not applicable in organic solvents. | R2 |
| **Volume of irradiated reaction mixture**<br/>`volume` | mL | microwave_heating | The penetration depth of microwaves is on the order of a centimeter in absorbing solvents: a larger volume heats less uniformly and more slowly, which weighs on scale-up. At equal power, the heating rate depends directly on the volume. | R2, R3 |
| **Filling fraction of the sealed vessel**<br/>`fill_fraction` | % | microwave_heating | In a sealed vial, it conditions the pressure reached at the target temperature and the safety margin; dedicated reactors impose a minimum and maximum volume per vial size. It is rarely given, but can be deduced from the mixture volume and the vial volume. | R1 |
| **Control mode (imposed temperature with variable power, or constant power)**<br/>`heating_control_mode` |  | microwave_heating | In temperature-controlled mode, the delivered power varies and is only secondary information; at constant power, the temperature depends on the volume, solvent and conductivity. The reader needs to know which of the two quantities was imposed to interpret the reported power and temperature. | R1, R7 |
| **Radiation frequency**<br/>`frequency` | GHz | microwave_heating | Almost all instruments operate at 2,45 GHz; other frequencies (915 MHz, 5,8 GHz) change the penetration depth and absorption. To be given only if non-standard, but not to be confused with power. | R2 |
| **Ramp time or rate up to the dwell (ramp)**<br/>`heating_rate` | °C/min | microwave_heating | A ramp of a few tens of seconds is the main asset of microwaves: it brings the synthesis close to burst nucleation, as in hot injection. For dwells of a few minutes, the ramp is a large part of the total time and must be given. | R3, R2 |
| **Maximum pressure reached or safety limit of the reactor**<br/>`pressure` | bar | microwave_heating | In a sealed vessel, the pressure recorded by the reactor confirms the temperature reached and reveals gas evolution (decomposition of nitrates, of urea); it is given in only one of the four microwave steps of the v2 extractions. | R1 |
| **Vial atmosphere (air, inert gas) and degassing**<br/>`atmosphere` |  | microwave_heating | Syntheses of oxidation-sensitive nanocrystals are carried out under inert gas even in a microwave vial; the trapped air is enough to oxidize low-valent precursors. Rarely reported. | R3 |
| **Cooling at the end of irradiation (compressed air, passive cooling, bath)**<br/>`cooling` |  | cool | Dedicated reactors cool with a jet of compressed air in one to two minutes; passive cooling extends growth for a time comparable to the dwell itself when the dwell lasts only a few minutes. | R1 |
| **Separation (centrifugation, filtration, dialysis) and its conditions**<br/>`centrifuge_speed` | rpm | centrifuge | For nanocrystals and carbon dots prepared under microwaves, purification (centrifugation, filter, dialysis cutoff) selects the fraction subsequently measured; its conditions are part of the definition of the product. | none |
| **Washing solvents and number of cycles**<br/>`wash_solvent` |  | wash | Washing removes salts or excess ligand; it changes the surface ligand content and therefore the dispersibility and optical properties. | none |
| **Drying mode and temperature**<br/>`drying_mode` |  | dry | Drying a nanoscale product conditions its agglomeration and can oxidize it; it is stated in about half of the drying steps of the v2 extractions. | none |

## Results to record on the product

- Yield `yield` (%)

<details>
<summary>What each source contributes (9)</summary>

- **R1**: Reference review (free access on the publisher's site) on controlled microwave heating: single-mode and multimode reactors, sealed vessels, control, physical phenomena and the question of microwave effects. Background reference for equipment and control.
- **R2**: Review of microwave inorganic synthesis (oxides, metals, chalcogenides): principles of dielectric heating, role of the solvent and precursors, process parameters. DOI seen in the bibliography of R8.
- **R3**: Critical review of microwave colloidal nanocrystals; assesses the specific role of irradiation (flash heating, selective absorption by precursors and ligands) and the conditions for a valid comparison with conventional heating.
- **R4**: Using multiple fiber-optic probes: insufficient stirring creates temperature gradients due to field inhomogeneities, and external IR sensors are wrong; at equal internal temperature and with stirring, no non-thermal effect.
- **R5**: Large discrepancies between an external IR sensor and an internal fiber-optic probe with a strongly absorbing medium; a silicon carbide vessel makes it possible to control the exotherm.
- **R6**: Silicon carbide plates heat quickly and uniformly under microwaves and smooth out field inhomogeneities; shows the effect of the vessel material on heating.
- **R7**: With identical heating profile, stirring, volume and concentration, microwave and conventional heating give the same nanoparticles (phase, size, distribution, optics); size 3–10 nm depending on duration, synthesis in 90 s possible.
- **R8**: Open-access review: in solvents with a low loss tangent (oleylamine, octadecene), the IR sensor overestimates the solution temperature because the glass heats more; fiber-optic probe measurement recommended for reproducibility.
- **R9**: Comparison of two IR sensors with an internal fiber-optic probe and statistical models for calibrating IR against actual temperature; shows that the temperature read depends on the sensor and the solvent.

</details>
