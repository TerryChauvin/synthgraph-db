<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/solution_combustion.md">Français</a> · <a href="../../../es/grids/methods/solution_combustion.md">Español</a></p>

# Solution combustion synthesis (auto-combustion)

`solution_combustion` · [Back to method grids](README.md)

> A mixture of nitrates and fuel ignites and yields an oxide within seconds.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 10 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Varma A., Mukasyan A. S., Rogachev A. S., Manukyan K. V., Solution combustion synthesis of nanoscale materials, Chemical Reviews 116 (2016) 14493–14586. | review | [DOI](https://doi.org/10.1021/acs.chemrev.6b00279) | not yet |
| R2 | Chick L. A., Pederson L. R., Maupin G. D., Bates J. L., Thomas L. E., Exarhos G. J., Glycine-nitrate combustion synthesis of oxide ceramic powders, Materials Letters 10 (1990) 6–12. | seminal article | [DOI](https://doi.org/10.1016/0167-577X(90)90003-5) | not yet |
| R3 | Mukasyan A. S., Epstein P., Dinka P., Solution combustion synthesis of nanomaterials, Proceedings of the Combustion Institute 31 (2007) 1789–1795. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.proci.2006.07.052) | not yet |
| R4 | Kang W., Ozgur D. O., Varma A., Solution combustion synthesis of high surface area CeO2 nanopowders for catalytic applications: reaction mechanism and properties, ACS Applied Nano Materials 1 (2018) 675–685. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsanm.7b00154) | not yet |
| R5 | Carlos E., Martins R., Fortunato E., Branquinho R., Solution combustion synthesis: towards a sustainable approach for metal oxides, Chemistry – A European Journal 26 (2020) 9099–9125. | review | [DOI](https://doi.org/10.1002/chem.202000678) | not yet |
| R6 | Mimani T., Patil K. C., Solution combustion synthesis of nanoscale oxides and their composites, Materials Physics and Mechanics 4 (2001) 134–137. | article on the effect of a parameter | [link](https://www.ipme.ru/e-journals/MPM/no_2401/mimani/mimani.pdf) | not yet |

## Explanation

An aqueous solution (or a gel) containing oxidizing salts, almost always metal nitrates, and an organic fuel (urea, glycine, citric acid, hydrazides) is heated: the water evaporates, a gel forms, then an exothermic redox reaction ignites around 150–300 °C and sustains itself within a few seconds. Flame temperatures reach 1000–1500 °C, but briefly, and the abundant gas release (N2, CO2, H2O) produces voluminous, nanocrystalline and porous oxide powders; depending on the fuel/oxidant ratio, metals or reduced phases are also obtained.

**What the grid covers.** Included: volume combustion in a preheated furnace or on a hot plate, self-propagating mode, microwave-assisted combustion, glycine-nitrate, urea-nitrate, citrate-nitrate ("sol-gel auto-combustion") routes, mixed fuels, addition of ammonium nitrate. Excluded: a citrate or Pechini resin decomposed gradually without ignition belongs to sol_gel; solid-state combustion of powders (SHS) is not covered; droplet pyrolysis in a flame belongs to spray_pyrolysis. Any calcination after combustion is described with the thermal_treatment grid.

**Usual steps**: `dissolve`, then `mix`, then `adjust_ph`, then `stir`, then `evaporate`, then `combust`, then `cool`, then `grind`, then `calcine`.

## Parameters

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Oxidizing salts (hydrated nitrates, ceric ammonium nitrate…) and their hydration**<br/>`precursor_identity` |  | dissolve | The nitrate is the oxidant of the reaction; its nature (simple nitrate, ceric ammonium nitrate) and number of waters of hydration set the oxidizing valence supplied, the ignition temperature and the water to be evaporated. Kang et al. obtain different CeO2 with cerium nitrate and ceric ammonium nitrate. A salt noted without hydration distorts the fuel/oxidant ratio calculation. | R4, R1 |
| **Fuel (urea, glycine, citric acid, hydrazine, mixed fuels)**<br/>`fuel_identity` |  | dissolve | The fuel plays three roles: reducing agent, complexing agent of the cations (glycine and citric acid keep the cations in solution and avoid their segregation) and gas source. It sets the ignition temperature, the adiabatic temperature and the gas volume: at equal φ, glycine burns hotter than citric acid and gives lower specific surface areas. Chick et al. obtain with glycine more homogeneous and less carbon-laden powders than with amorphous citrate. | R1, R2, R5 |
| **Fuel / oxidant ratio φ (and calculation method: Jain valences)**<br/>`fuel_to_oxidizer_ratio` | mol/mol | mix | φ = 1 corresponds to the stoichiometry where oxygen from the air is not needed; φ < 1 (lean) or φ > 1 (rich) changes the combustion temperature, gas volume and local atmosphere. Varma et al. show for the iron nitrate-glycine system that the adiabatic temperature varies from 600 to 1200 K with φ and that the equilibrium phases change; in rich medium, metals can be obtained (Ni instead of NiO). The value, the convention (total oxidizing and reducing valences) and the underlying quantities are needed, because articles use different definitions. | R1, R4, R3 |
| **Amount of water in the solution (cation concentration)**<br/>`molar_concentration` | mol/L | dissolve | Water absorbs part of the heat of reaction: Varma et al. show that its amount influences both the combustion temperature and the phase (Fe3O4 or Fe2O3 in the same system). A more dilute solution also takes longer to form the gel. The water volume is often omitted ("dissolved in a minimum amount of water"). | R1 |
| **Ignition mode (preheated furnace, hot plate, microwave, local ignition)**<br/>`heating_mode` |  | combust | Ignition in a preheated furnace (volume combustion, the whole gel at once) and on a hot plate (self-propagating front from the bottom) do not give the same maximum temperatures or durations; microwave heating heats in the bulk. Varma et al. describe these modes; comparative studies report markedly lower specific surface areas with microwaves. The mode must be explicit. | R1, R3 |
| **Furnace or plate temperature at ignition**<br/>`temperature` | °C | combust | Typically 300 to 600 °C: a higher temperature accelerates dehydration and ignition, and the product stays hot longer after combustion, which makes crystallites grow and reduces the surface area. The set point and, if possible, the moment of introduction (furnace already hot or ramp from room temperature) are needed. | R1, R6 |

### Recommended (10)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Additional oxidant (ammonium nitrate): ratio to the metal nitrate**<br/>`molar_ratio_ammonium_nitrate_metal` | mol/mol | mix | Ammonium nitrate serves as a gas-generating agent and supplementary oxidant: it increases the gas volume and can lower the crystallite size, or on the contrary raise the temperature. Kang et al. obtain a 7.9 nm CeO2 with an ammonium nitrate/metal nitrate ratio of 4; Mimani and Patil add it to make glycine burn with aluminum. Its amount must be given. | R4, R6 |
| **Solution pH (adjusted with ammonia for citrates)**<br/>`ph` |  | adjust_ph | The pH determines the complexation of cations by the fuel (deprotonated citric acid) and hence the homogeneity of the gel; the added ammonia also changes the redox balance. Carlos et al. stress that the choice of an acidic or basic fuel serves to adjust the pH and the interaction with the cations. | R5, R1 |
| **Gel formation: evaporation temperature and duration before combustion**<br/>`temperature` | °C | evaporate | Slow evaporation at 80–100 °C forms a homogeneous viscous gel; fast evaporation can let separate salts crystallize or trigger partial combustion. The residual water content at ignition modulates the temperature reached. These conditions are often summarized as "heated until a gel formed". | R1, R2 |
| **Observed regime (flaming or smoldering, explosive, combustion duration)**<br/>`combustion_mode` |  | combust | The observed regime informs about the temperature reached: Mimani and Patil describe a flameless smoldering combustion with glycine and ammonium nitrate, Chick et al. a fast flaming combustion at 1100–1450 °C. Reporting the regime and duration lets the reader check that they have reproduced the reaction and not a simple decomposition. | R6, R2 |
| **Maximum temperature measured during combustion (thermocouple, pyrometer)**<br/>`combustion_temperature` | °C | combust | The actual reaction temperature, measured and not calculated, explains the crystallinity, crystallite size and residual carbon; Mukasyan et al. and Varma et al. measure it with a thermocouple in the gel. It is rarely reported, although the calculated adiabatic temperature often overestimates reality because of losses. | R3, R1 |
| **Batch size (mass of precursors, solution volume)**<br/>`mass` | g | combust | Relative heat losses decrease as the batch grows: the temperature reached and hence the crystallite size change with scale. Chick et al. burn about 40 mL of solution at a time and warn against larger or confined quantities. Batch size is also a safety datum. | R2, R1 |
| **Vessel (material, volume, shape, covered or not)**<br/>`reactor_type` |  | combust | The vessel (stainless steel beaker, porcelain or alumina crucible, Pyrex dish) sets the heat losses, the spattering of the foam and possible contamination; too small a vessel overflows and loses product. NOx release and spattering require a fume hood: this is also a safety datum. | R2, R6 |
| **Combustion atmosphere (air, inert)**<br/>`atmosphere` |  | combust | In lean or stoichiometric combustion in air, external oxygen takes part; under inert gas or in rich medium, metals or reduced oxides can be stabilized. Varma et al. discuss the effect of atmospheric oxygen on the equilibrium; the atmosphere is implicit (air) in almost all articles. | R1 |
| **Residual carbon of the as-obtained product (CHN analysis, TGA)**<br/>`residual_carbon` | wt% | collect | A fuel-rich combustion leaves carbon that colors the powder, distorts the composition and can reduce the product during the following calcination; Chick et al. compare the residual carbon of the glycine-nitrate and citrate routes. Measuring it makes it possible to decide whether calcination is needed. | R2, R1 |
| **Grinding of the foam after combustion (means, duration)**<br/>`duration` | min | grind | The friable foam is almost always ground in a mortar; this grinding changes the measured agglomerate size and the accessible surface, without affecting the crystallites. It is rarely described beyond "ground". | R6 |

## Results to record on the product

- Mass of product recovered and yield `yield` (g)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference review of the method: thermodynamics and kinetics of reactive solutions, role of φ and water amount on temperature and phases (Fe2O3 or Fe3O4), heating modes (plate, preheated furnace), mechanisms. Serves as background for the grid; no open-access handbook was found.
- **R2**: Founding article of the glycine-nitrate process: self-ignition around 180 °C, flame at 1100–1450 °C, comparison with amorphous citrate (homogeneity, residual carbon, size). Free access indicated by the publisher ("complimentary access").
- **R3**: Combustion modes (volume, self-propagating) and measurement of temperature profiles in reactive solutions. DOI taken from the bibliography of an open-access article (PMC10446917).
- **R4**: Systematic study of the oxidant (cerium nitrate, ceric ammonium nitrate), fuel (glycine, hydrazine), φ (0.5–3) and ammonium nitrate on temperature, gases, crystallite size and surface area.
- **R5**: Review of the critical parameters (type of fuel, φ ratio according to Jain et al. 1981, pH, combustion of thin films); useful for the φ calculation convention.
- **R6**: Nitrate-ammonium nitrate-glycine protocols in a furnace preheated to 400 °C, smoldering combustion, role of the additional oxidant for alumina, glycine-urea comparison on surface area.

</details>
