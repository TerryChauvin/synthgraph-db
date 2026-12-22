<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/thermal_treatment.md">Français</a> · <a href="../../../es/grids/methods/thermal_treatment.md">Español</a></p>

# Thermal treatment (calcination, annealing, sintering, reduction under gas)

`thermal_treatment` · [Back to method grids](README.md)

> An already formed solid is heated to change its composition or its crystals: calcination, annealing, sintering, reduction.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 9 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2nd edition, Wiley, 2014. | reference book | no link | not yet |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2nd edition, CRC Press, 2003. | reference book | [DOI](https://doi.org/10.1201/9781315274126) | not yet |
| R3 | Hanaor D. A. H., Sorrell C. C., Review of the anatase to rutile phase transformation, Journal of Materials Science 46 (2011) 855–874. | review | [DOI](https://doi.org/10.1007/s10853-010-5113-0) | not yet |
| R4 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115 (2015) 6687–6718. | review | [DOI](https://doi.org/10.1021/cr500486u) | not yet |
| R5 | Argyle M. D., Bartholomew C. H., Heterogeneous catalyst deactivation and regeneration: a review, Catalysts 5 (2015) 145–269. | review | [DOI](https://doi.org/10.3390/catal5010145) | not yet |
| R6 | Rahaman M. N., Ceramic Processing, 2nd edition, CRC Press, 2017. | reference book | [link](https://www.routledge.com/Ceramic-Processing/Rahaman/p/book/9781498716413) | not yet |

## Explanation

Heating of an already formed solid (gel, precipitate, powder, film, pellet) at a controlled temperature and atmosphere to change its composition (removal of water, nitrates, template or organics; oxidation; reduction), phase and crystallinity (crystallization of an amorphous solid, polymorphic transition such as anatase-rutile), microstructure (grain growth, densification by sintering) or the dispersion of an active phase (catalysts). It is a cross-cutting method applied after another route; the result depends as much on the thermal program and gas as on the maximum temperature.

**What the grid covers.** Included: calcination in air or under gas, annealing of powders and films, sintering of a pellet (including hot pressing and spark plasma sintering or SPS), reduction under H2 or H2/Ar, nitridation under NH3, controlled oxidation, passivation after reduction. Excluded: drying below ≈ 200 °C (`dry` step of the route), carbonization of an organic precursor (pyrolysis_carbonization), activation of carbons (chemical_activation), reaction between powders that forms the compound (solid_state_reaction, whose common furnace settings this grid takes up). The vocabulary has no action for reduction under gas: the `reduce` action is proposed (to be decided), failing which `anneal` is used with the reducing atmosphere.

**Usual steps**: `press`, then `calcine`, then `anneal`, then `sinter`, then `reduce`, then `cool`, then `grind`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Dwell set-point temperature (calcination, annealing, sintering or reduction)**<br/>`temperature` | °C | calcine | The temperature sets the phase and crystallite size: according to Hanaor and Sorrell, the anatase-rutile transformation of TiO2 occurs over a wide temperature range that depends on dopants, grain size and atmosphere, so that the same set point gives different phase fractions depending on the material. For sintering, it controls densification and grain growth. It applies in the same way to the anneal, sinter and reduce actions; each dwell of a program must be given. | R3, R1, R2 |
| **Dwell time**<br/>`duration` | h | calcine | Crystallite growth, densification and conversion of a precursor progress with time at a given temperature; Hanaor and Sorrell recall that the anatase-rutile transformation is kinetic, hence duration-dependent. The duration of each dwell is needed, and the total cycle time does not replace it. | R3, R1 |
| **Heating rate**<br/>`heating_rate` | °C/min | calcine | During calcination of a precursor (nitrates, organics, template), the heating rate sets the concentration of evolved gases (NOx, H2O, CO2) around the grains and hence the dispersion of a supported phase, porosity and cracking; Munnik et al. describe these effects for supported catalysts. In sintering, it controls the competition between densification and grain growth. The v2 audit finds it missing from nearly half of the calcinations. | R4, R1 |
| **Atmosphere (static or flowing air, O2, N2, Ar, H2/Ar, NH3, vacuum)**<br/>`atmosphere` |  | calcine | The atmosphere sets the oxidation state, oxygen stoichiometry, vacancies and sometimes the phase (Hanaor and Sorrell show that the atmosphere shifts the anatase-rutile transformation); it also determines the sintering of supported metals, faster under O2 than under H2 and accelerated by water vapor according to Argyle and Bartholomew. The v2 audit finds it missing from 22 calcinations out of 31. | R3, R5, R4 |
| **Reduction: composition of the reducing gas (% H2 in Ar or N2, CO, NH3) and moisture**<br/>`gas_composition` | vol% | reduce | The hydrogen fraction and water content set the reducing strength and reduction rate: 5% H2/Ar and pure H2 do not reach the same degree of reduction or the same metal particle size, and the water formed by reduction accelerates metal sintering. Argyle and Bartholomew describe the effect of atmosphere and water vapor on the sintering of supported metals. | R5, R4 |
| **Reduction: reducing gas flow rate relative to sample mass**<br/>`gas_flow` | mL/min | reduce | The flow removes the water produced by reduction; a low flow for a large mass leaves a water partial pressure that slows reduction and coarsens the metal particles. The flow/mass ratio (or space velocity) is needed to transfer a reduction. | R5, R4 |
| **Reduction: temperature and duration of the reduction dwell**<br/>`temperature` | °C | reduce | The reduction temperature, usually chosen from a temperature-programmed reduction (TPR) profile, sets the degree of reduction and metal particle size; beyond it, the metal sinters and may interact strongly with the support. It must be given with the dwell duration. | R5, R4 |
| **Passivation after reduction (gas, % O2, duration) or transfer without exposure to air**<br/>`passivation` |  | cool | Freshly reduced Ni, Co, Fe or Cu nanoparticles oxidize violently in air, sometimes to the point of ignition; passivation under 1% O2 in N2 forms a protective oxide layer but changes the surface measured afterwards. If the sample is transferred without air exposure, it must be said. This point is almost always omitted. | R5 |
| **Cooling (in the furnace, controlled rate, quenching) and atmosphere during cooling**<br/>`cooling` | °C/min | cool | Cooling sets the retained phase and stoichiometry: quenching keeps a high-temperature phase or disorder, slow cooling under O2 reoxidizes, rapid cooling cracks dense ceramics by thermal shock. The v2 audit finds cooling missing from 17 calcinations out of 31 and from all anneals. | R1, R2 |
| **Sintering: compaction pressure of the green body and green density**<br/>`pressure` | MPa | press | The green density and homogeneity of the compact determine the final density and defects after sintering; Rahaman shows that compact heterogeneities limit densification. The pressure is often given in tons without the die diameter, or isostatic pressing is not distinguished from uniaxial pressing. | R2, R6 |

### Recommended (9)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Actual sample temperature (thermocouple position, calibration, deviation from set point)**<br/>`temperature_measurement` | °C | calcine | In a tube or muffle furnace, the sample may be several tens of degrees from the set point depending on its position in the homogeneous zone; an exothermic reaction (combustion of organics, oxidation) also exceeds the set point. Articles almost always give the set point alone; specifying the measurement makes phase transitions comparable between laboratories. | R1, R2 |
| **Multi-dwell program (intermediate drying, decomposition, debinding dwells)**<br/>`temperature_program` |  | calcine | An intermediate dwell (for example 300 °C to decompose nitrates or burn off a binder before the final ramp) avoids abrupt gas release and uncontrolled exothermic reactions, and changes the final microstructure. The full program is often reduced to the final dwell. | R1, R4 |
| **Gas flow rate (calcination, annealing)**<br/>`gas_flow` | mL/min | calcine | The flow removes decomposition gases (H2O, NOx) whose local partial pressure favors aggregation of supported particles; it renews the oxidant. Static "air" in a muffle furnace and an air sweep at 100 mL/min do not give the same dispersion. Rarely quantified. | R4, R5 |
| **Crucible, boat or support (alumina, quartz, platinum, porcelain) and sample form (powder bed, pellet, film)**<br/>`crucible_material` |  | calcine | The crucible may react (alkalis and lithium with alumina or silica) and its shape controls gas exchange; a powder in a thick bed, a pellet and a thin film do not see the same atmosphere or temperature. Indispensable for reactive compounds, rarely given. | R1, R6 |
| **Treated mass and bed height**<br/>`mass` | g | calcine | With the flow rate, the mass and bed height determine the local partial pressure of evolved gases and the diffusion of oxidant or reductant into the bed: the same program on 50 mg or 10 g does not always give the same product. A parameter useful for scale-up. | R4 |
| **Furnace type (muffle, tube, rotary, rapid thermal annealing RTA, microwave, spark plasma sintering SPS)**<br/>`reactor_type` |  | calcine | The heating mode changes the heating rate actually experienced, homogeneity and atmosphere: rapid thermal annealing of a film, SPS sintering (pulsed current and pressure) or a microwave furnace cannot be compared with a muffle furnace at the same set point. Rahaman describes these sintering techniques. | R6, R2 |
| **Sintering under load or vacuum: applied pressure or vacuum level during the dwell**<br/>`pressure` | MPa | sinter | Hot pressing and SPS densify at lower temperatures and in less time, which limits grain growth; vacuum annealing changes the oxygen stoichiometry. Pressure and vacuum level must be given when they apply. | R6, R2 |
| **Sintering aid (nature, content) and organic binder**<br/>`sintering_aid` | wt% | press | An additive (for example a few tenths of a percent of an oxide forming a liquid phase) lowers the sintering temperature and changes grain boundaries and hence properties; the organic binder must be burned off by a debinding dwell. Rahaman covers liquid-phase sintering and its additives. | R2 |
| **Number of successive treatments and intermediate grindings**<br/>`repetitions` |  | grind | Several treatments with intermediate grinding homogenize and complete the conversion; repeated annealing also changes grain size. The number and conditions of each treatment are needed. | R1 |

## Results to record on the product

- Mass loss measured during the treatment `mass_loss` (%)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference handbook: thermal treatments, atmospheres, vessels, phase transitions, quenching. Reference taken from the bibliography of Miura et al. (Adv. Mater. 2021); publisher's page not consulted.
- **R2**: Reference book on sintering (solid, liquid, under load), grain growth, compact heterogeneities and additives; serves as background for the sintering part.
- **R3**: Open-access review, a textbook case of the effect of temperature, duration, atmosphere, dopants and grain size on a phase transition during thermal treatment.
- **R4**: Review of supported catalyst preparation, including the drying, calcination and reduction steps and the effect of their conditions (gas, heating rate, flow) on the dispersion of the active phase.
- **R5**: Open-access review; section on thermal degradation and sintering: effect of temperature, atmosphere (O2, H2), water vapor and support on metal particle growth, useful for calcinations and reductions.
- **R6**: Recent edition covering pressing, additives, sintering under load, flash sintering and SPS; complements R2 for modern furnaces and techniques.

</details>
