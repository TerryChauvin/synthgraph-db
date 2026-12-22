<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/solid_state_reaction.md">Français</a> · <a href="../../../es/grids/methods/solid_state_reaction.md">Español</a></p>

# Solid-state reaction (ceramic route)

`solid_state_reaction` · [Back to method grids](README.md)

> Weighed, mixed and pressed powders react at high temperature (ceramic route).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 8 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2nd edition, Wiley, 2014. | reference book | no link | not yet |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2nd edition, CRC Press, 2003. | reference book | [DOI](https://doi.org/10.1201/9781315274126) | not yet |
| R3 | Miura A., Bartel C. J., Goto Y., Mizuguchi Y., Moriyoshi C., Kuroiwa Y., Wang Y., Yaguchi T., Shirai M., Nagao M., Rosero-Navarro N. C., Tadanaga K., Ceder G., Sun W., Observing and modeling the sequential pairwise reactions that drive solid-state ceramic synthesis, Advanced Materials 33 (2021) e2100312. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/adma.202100312) | not yet |
| R4 | Bianchini M., Wang J., Clément R. J., Ouyang B., Xiao P., Kitchaev D., Shi T., Zhang Y., Wang Y., Kim H., Zhang M., Bai J., Wang F., Sun W., Ceder G., The interplay between thermodynamics and kinetics in the solid-state synthesis of layered oxides, Nature Materials 19 (2020) 1088–1095. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/s41563-020-0688-6) | not yet |
| R5 | Liu K. et al., Excess lithium salt functions more than compensating for lithium loss when synthesizing Li6.5La3Ta0.5Zr1.5O12 in alumina crucible, Journal of Power Sources 260 (2014) 109–114. | article on the effect of a parameter | [link](https://www.sciencedirect.com/science/article/abs/pii/S0378775314002584) | not yet |
| R6 | Badami P., Smetaczek S., Limbeck A., Rettenwander D. et al., Facile synthesis of Al-stabilized lithium garnets by a solution-combustion technique for all solid-state batteries, Materials Advances 2 (2021) 5181–5188. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/D1MA00393C) | not yet |
| R7 | Ionic conductivity and air stability of Al-doped Li7La3Zr2O12 sintered in alumina and Pt crucibles, ACS Applied Materials & Interfaces 8 (2016) 5335 et seq. | article on the effect of a parameter | [link](https://pubs.acs.org/aamick/article/8/8/5335/768547/Ionic-Conductivity-and-Air-Stability-of-Al-Doped) | not yet |

## Explanation

Powdered precursors (oxides, carbonates, hydroxides, nitrates, peroxides) weighed in stoichiometric proportions are intimately mixed, often pressed, then heated to high temperature (typically 700–1500 °C) to react by diffusion at the interfaces between grains. The reaction proceeds through a series of intermediates formed between pairs of precursors; it is slow and often requires several heating-grinding cycles. It gives polycrystalline complex oxides (perovskites, spinels, garnets, layered battery oxides, phosphors).

**What the grid covers.** Included: mixing of powders (mortar, dry or wet ball mill, simple homogenization), pelletizing, calcinations and recalcinations with intermediate grinding, reaction under controlled gas, deliberate excess of a volatile element. Excluded or to be combined: energetic milling that makes powders react cold belongs to mechanochemical; a mixture prepared in solution (citrate, coprecipitation) then calcined belongs to the corresponding solution route; densification of a pellet (sintering, hot pressing) is described with the thermal_treatment grid, to be combined. The settings common to any thermal treatment (temperature measurement, furnace type) are in thermal_treatment; those that make the reaction are kept here.

**Usual steps**: `dry`, then `grind`, then `ball_mill`, then `mix`, then `press`, then `calcine`, then `cool`, then `sinter`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Nature of the precursors (oxide, carbonate, hydroxide, peroxide, nitrate; polymorph)**<br/>`precursor_identity` |  | mix | The choice of precursor changes the reaction path, not only the rate: Miura et al. show that replacing BaCO3 with BaO2 takes the synthesis of YBa2Cu3O6+x through a low-temperature eutectic and completes it in 30 min instead of more than 12 h. A carbonate must decompose before reacting, which delays the reaction and releases CO2. The exact precursor is indispensable, with its polymorph for oxides (anatase or rutile, γ- or α-Al2O3). | R3, R4, R1 |
| **Pretreatment of precursors before weighing (drying, decarbonation: for example La2O3 at 900–1000 °C)**<br/>`precursor_pretreatment` |  | dry | Several oxides (La2O3, Nd2O3, MgO, CaO) take up water and CO2 from the air and weigh more than their oxide: without prior calcination, the weighed stoichiometry is off by several percent. Hydrated carbonates and nitrates must also be dried. LLZO garnet articles systematically preheat La2O3; many others omit it, which explains secondary phases. | R1, R6 |
| **Deliberate excess of a volatile element (Li, Na, K, Bi, Pb…) as a percentage of stoichiometry**<br/>`volatile_excess` | % | mix | Oxides of lithium, sodium, bismuth or lead volatilize at high temperature; 5 to 15% excess is commonly added to compensate. Liu et al. show that, for a Li6.5La3Ta0.5Zr1.5O12 garnet in an alumina crucible, the excess lithium salt does more than compensate for the loss: it reacts with the crucible and makes aluminum diffuse into the product. The excess must be quantified and referred to a specific element. | R5, R6 |
| **Mixing method (mortar, dry or wet ball mill, mixer) and milling liquid**<br/>`mixing_method` |  | ball_mill | The homogeneity of the mixture sets the diffusion distances and hence the temperature and number of cycles required: wet milling for several hours in isopropanol or ethanol gives a far more intimate mixture than 15 min of hand grinding. The liquid may dissolve a precursor (LiOH in water) and make it segregate on drying. The detailed mill settings follow the mechanochemical grid when milling is energetic. | R1, R2, R6 |
| **Crucible or boat (alumina, platinum, MgO, zirconia, gold) and contact with the powder**<br/>`crucible_material` |  | calcine | At high temperature, the crucible reacts with some powders: alumina brings aluminum into lithium compounds (Al doping of LLZO was first a crucible accident), platinum alloys with reduced metals, silica reacts with alkalis. Garnets calcined in a platinum or alumina crucible do not have the same density or conductivity. The crucible is often omitted or reduced to "crucible". | R5, R6, R7 |
| **Calcination (reaction) temperature**<br/>`temperature` | °C | calcine | Temperature sets the diffusion rate (Arrhenius law) and the thermodynamically stable phase; a few tens of degrees often separate a pure phase from a mixture, or one polymorph from another (tetragonal LLZO around 700–900 °C, cubic above 1000 °C with Al). It must be given for each dwell and each cycle. | R1, R4, R6 |
| **Dwell time of each calcination**<br/>`duration` | h | calcine | Conversion progresses with the square root of time in diffusion models; non-equilibrium intermediates can persist for hours. Bianchini et al. observe metastable phases formed within a few minutes before the equilibrium P2 phase: too short a duration freezes an intermediate. The duration of each cycle is needed. | R4, R1 |
| **Atmosphere (static air, O2, N2, Ar, reducing gas) and renewal**<br/>`atmosphere` |  | calcine | The atmosphere sets the oxidation state (Ni3+ of LiNiO2 under O2, Fe2+ of LiFePO4 under inert or reducing gas), the oxygen stoichiometry (YBCO) and the removal of CO2 from carbonates. Static "air" in a closed furnace is not an air flow. The atmosphere is implicit in many articles, which is enough to prevent reproduction of mixed-valence oxides. | R1, R3 |
| **Cooling (in the furnace, controlled rate, quenching in air or water)**<br/>`cooling` | °C/min | cool | Quenching freezes the high-temperature phase and disorder; slow cooling lets the cations order, oxygen be taken back up (YBCO) or a low-temperature phase form. The cooling mode therefore changes the phase and properties, although it is often omitted ("cooled to room temperature"). | R1, R2 |
| **Number of calcination-intermediate grinding cycles**<br/>`repetitions` |  | grind | The product layer formed between grains slows diffusion; intermediate grinding renews the interfaces and homogenizes. Two or three cycles are common; the number and the conditions of each cycle (temperature, duration, grinding) are needed, and are often condensed into "with intermediate grindings". | R1, R2 |

### Recommended (8)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Purity and supplier of the precursors**<br/>`reagent_purity` | % | mix | At high temperature, impurities of a few hundred ppm (Si, Na, Fe) act as dopants, fluxes or sintering aids and modify phases and conductivities; for phosphors and solid electrolytes, a purity of 99.9% or higher is often needed. Purity is often given in the Materials section, but not always for each precursor. | R1, R2 |
| **Particle size or specific surface area of the starting powders**<br/>`precursor_particle_size` | µm | mix | The reaction is limited by diffusion over distances of the order of the grain size: submicron powders react at lower temperature and in fewer cycles than 10 µm powders. West and Rahaman present it as a first-order factor. Rarely given beyond the supplier's reference. | R1, R2 |
| **Mixing or milling time**<br/>`duration` | h | ball_mill | The duration determines homogeneity and grain size reduction, hence reactivity; too long a milling contaminates through ball wear. Often given for the mill, almost never for the mortar. | R2 |
| **Pelletizing before reaction: pressure and pellet dimensions**<br/>`pressure` | MPa | press | Pressing the powder multiplies contacts between grains and accelerates the reaction; the pellet also limits the exposed surface, hence the loss of volatile elements. The pressure is often given in tons without die diameter, which prevents conversion to MPa. | R1, R2 |
| **Lid, sacrificial mother powder or wrapping around the sample**<br/>`crucible_cover` |  | calcine | Covering the sample or burying it in a powder of the same composition creates an atmosphere saturated in the volatile species and limits lithium or bismuth losses; Badami et al. cover their LLZO pellets with mother powder in a covered MgO crucible. This precaution changes the final composition and is often mentioned in passing, without quantities. | R6, R5 |
| **Heating ramp rate**<br/>`heating_rate` | °C/min | calcine | The ramp decides which intermediates form first and how long they live; it also controls the rate of decarbonation and water release, hence the porosity and cracking of pellets. Bianchini et al. and Miura et al. follow these heating-dependent sequences by in situ diffraction. Often omitted. | R4, R3 |
| **Purge gas flow rate**<br/>`gas_flow` | mL/min | calcine | The flow rate removes the evolved CO2 and water and renews the oxygen; a low flow leaves a partial pressure of CO2 that slows decarbonation and favors residual carbonates (Li2CO3 at the surface of lithium oxides). Rarely quantified. | R1 |
| **Powder mass per batch and bed height in the crucible**<br/>`mass` | g | calcine | A thick bed exchanges poorly with the gas (CO2 that stays, oxygen that is lacking) and loses fewer volatile elements than a thin bed; the result can therefore change with scale. The mass is useful for transferring a recipe and rarely given. | R1 |

## Results to record on the product

- Mass loss during reaction and final mass `yield` (%)

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Reference textbook of solid-state chemistry: ceramic method, reactivity factors (contact area, diffusion, grain size, number of grindings), atmosphere and vessels. Reference taken from the bibliography of Miura et al. (2021); publisher's page not consulted, ISBN and DOI not recorded.
- **R2**: Reference book on the preparation of ceramic powders, their mixing, shaping and sintering; used for mixing, pelletizing, cooling and cycles.
- **R3**: Shows by in situ diffraction that the reaction proceeds by pairs of interfaces and that the choice of precursor (BaO2 instead of BaCO3) changes the path and cuts the synthesis of YBCO from more than 12 h to 30 min.
- **R4**: Follows by in situ synchrotron diffraction the formation of NaxCoO2 and NaxMnO2: metastable O3, O3', P3 intermediates formed within minutes before the equilibrium P2 phase; guides the choice of precursors, temperatures and durations. Open-access author version on eScholarship.
- **R5**: Shows that the excess lithium salt reacts with the alumina crucible and makes Al3+ diffuse into the garnet, in addition to compensating for volatilization. Full author list and DOI not recorded.
- **R6**: Open-access article documenting typical precautions: 10% lithium excess, pellets covered with mother powder in a covered MgO crucible, dwell at 950 °C to remove LiOH and Li2CO3; comparison table of solid-state route conditions (milling, temperatures, crucibles).
- **R7**: Compares LLZO pellets sintered in platinum and alumina crucibles: relative density (≈ 96% in platinum), ionic conductivity and air stability differ. Authors not recorded on the page consulted: to be completed.

</details>
