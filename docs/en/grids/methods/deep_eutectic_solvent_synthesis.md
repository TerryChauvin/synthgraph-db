<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/deep_eutectic_solvent_synthesis.md">Français</a> · <a href="../../../es/grids/methods/deep_eutectic_solvent_synthesis.md">Español</a></p>

# Synthesis in deep eutectic solvent (and ionothermal)

`deep_eutectic_solvent_synthesis` · [Back to method grids](README.md)

> The solvent is a eutectic mixture (choline chloride and urea, for example), which can also direct the structure.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 8 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Abbott A. P., Capper G., Davies D. L., Rasheed R. K., Tambyrajah V., Novel solvent properties of choline chloride/urea mixtures, Chemical Communications, 70–71, 2003. | seminal article | [DOI](https://doi.org/10.1039/b210714g) | not yet |
| R2 | Smith E. L., Abbott A. P., Ryder K. S., Deep Eutectic Solvents (DESs) and Their Applications, Chemical Reviews 114, 11060–11082, 2014. | review | [DOI](https://doi.org/10.1021/cr300162p) | not yet |
| R3 | Wagle D. V., Zhao H., Baker G. A., Deep Eutectic Solvents: Sustainable Media for Nanoscale and Functional Materials, Accounts of Chemical Research 47, 2299–2308, 2014. | review | [DOI](https://doi.org/10.1021/ar5000488) | not yet |
| R4 | Hammond O. S., Bowron D. T., Edler K. J., The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition from Ionic Mixture to Aqueous Solution, Angewandte Chemie International Edition 56, 9782–9785, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/anie.201702486) | not yet |
| R5 | Cooper E. R., Andrews C. D., Wheatley P. S., Webb P. B., Wormald P., Morris R. E., Ionic liquids and eutectic mixtures as solvent and template in synthesis of zeolite analogues, Nature 430, 1012–1016, 2004. | seminal article | [DOI](https://doi.org/10.1038/nature02860) | not yet |
| R6 | Söldner A., Zach J., Iwanow M., Gärtner T., Schlosser M., Pfitzner A., König B., Preparation of Magnesium, Cobalt and Nickel Ferrite Nanoparticles from Metal Oxides using Deep Eutectic Solvents, Chemistry – A European Journal 22, 13108–13113, 2016. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/chem.201602821) | not yet |
| R7 | Hong S., Díez A. M., Adeyemi A. N., Sousa J. P. S., Salonen L. M., Lebedev O. I., Kolen'ko Y. V., Zaikina J. V., Deep Eutectic Solvent Synthesis of Perovskite Electrocatalysts for Water Oxidation, ACS Applied Materials & Interfaces, 2022. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsami.1c24223) | not yet |
| R8 | Natural Deep Eutectic Solvents in the Synthesis of Inorganic Nanoparticles (open-access review on PMC, authors not recorded). | review | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9862785/) | not yet |
| R9 | Richter J., Ruck M., Synthesis and Dissolution of Metal Oxides in Ionic Liquids and Deep Eutectic Solvents, Molecules 25(1), 78, 2019. | review | [DOI](https://doi.org/10.3390/molecules25010078) | not yet |

## Explanation

Synthesis in a deep eutectic solvent (DES: a hydrogen-bond acceptor, often choline chloride, mixed with a donor such as urea, ethylene glycol, glycerol or a carboxylic acid, liquid at low temperature) or in an ionic liquid (ionothermal route). The medium dissolves salts and even metal oxides, serves as a template or structure-directing agent, and may react (release of ammonia from urea, reduction by polyols). Two main uses: (a) a solution of precursors in the DES, followed by heat treatment in an open crucible (200–900 °C) that decomposes the solvent and crystallizes an oxide; (b) ionothermal synthesis in a heated vessel (100–250 °C) at low pressure, where the DES or ionic liquid is both solvent and template (zeotypes, MOFs).

**What the grid covers.** Included: DESs of types I to IV, natural eutectic solvents, ionic liquids used as reaction medium; dissolution of precursors, heating in solution (open or closed), calcination of the resulting solution or gel, precipitation by antisolvent (water, ethanol). Excluded: DES used only as an electrodeposition electrolyte (electrochemical_synthesis), as a solvent for biomass extraction (precursor_preparation) or as a mere washing agent; ionic liquid added in small amounts as an additive to a hydrothermal route (hydrothermal, with the additive as a reagent). The final calcination is part of the route when it decomposes the DES carrying the precursors; calcination of an already isolated solid falls under thermal_treatment.

**Usual steps**: `mix`, then `heat`, then `dissolve`, then `stir`, then `add`, then `react`, then `solvothermal_treatment`, then `calcine`, then `cool`, then `centrifuge`, then `wash`, then `dry`, then `grind`, then `collect`.

## Parameters

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Components of the DES or ionic liquid (hydrogen-bond acceptor and donor, or cation and anion)**<br/>`des_composition` |  | mix | Each pair gives a different liquid: acidity (carboxylic acids), basicity and ammonia release (urea), reducing power (polyols), metal complexation (chlorides). The solubility of metal oxides depends strongly on the donor, and the best spinel ferrites are obtained, for example, with choline chloride/maleic acid. A trade name or an acronym ('reline') without composition is not enough. | R1, R2, R6 |
| **DES acceptor/donor molar ratio**<br/>`molar_ratio` | mol/mol | mix | The low melting point exists only around the eutectic composition (1:2 for choline chloride/urea, 1:1 for choline chloride/malonic acid, melting near 10 °C); away from this ratio, the mixture may remain solid or crystallize, and the solubility of the precursors changes. The ratio must be given in moles, not in masses. | R1, R7 |
| **Water content of the DES (added water, drying of components, water of hydration of the salts)**<br/>`water_content` | wt% | dry | Choline chloride is very hygroscopic and hydrated salts bring in water. The structure of the choline chloride/urea DES changes even at low hydration, is partly retained up to about 42 wt% water, then becomes a simple aqueous solution around 51%: the authors explicitly recommend always reporting the water content. It changes the solubility, the viscosity and the hydrolysis of the precursors. | R4 |
| **Nature of the metal precursors (oxide, chloride, nitrate, acetate; hydration state)**<br/>`precursor_identity` |  | dissolve | DESs dissolve simple oxides (Mn2O3, Fe2O3, ZnO) as well as salts; the resulting speciation (chloro complexes, carboxylates) and the anion introduced change the subsequent decomposition and the phase purity. Dissolving an oxide rather than a salt avoids nitrates but may require a different DES. | R6, R7, R9 |
| **Precursor loading in the DES (mol/kg of DES, or precursor mass per mass of DES)**<br/>`molar_concentration` | mol/kg | dissolve | The amount of metal per mass of solvent sets the amount of organic matter to be burned per gram of oxide, hence the exotherm, the local temperature and aggregation during calcination; near the solubility limit, partial precipitation compromises the cationic homogeneity of a mixed oxide. To be expressed relative to the DES, not only as masses. | R7, R6 |
| **Ratio of the dissolved cations (mixed oxides, doping)**<br/>`metal_ratio` | mol/mol | dissolve | The benefit of the DES route for perovskites and spinels is that the cations are mixed at the molecular level; the ratio must be that of the target phase, and checking it after calcination (volatile chlorides, segregation) is part of the control. | R7, R6 |
| **Ionothermal treatment or heating in solution: temperature**<br/>`temperature` | °C | react | When hot, the urea in a DES decomposes and releases ammonia, which acts as a base or structure-directing agent but changes the composition of the medium; imidazolium ionic liquids give different frameworks depending on temperature. The temperature must be that of the medium, which is often viscous and poorly stirred. | R3, R5 |
| **Ionothermal treatment or heating in solution: duration**<br/>`duration` | h | react | The duration controls the extent of decomposition of the components (and hence the amount of ammonia or ammonium released) and crystallization; in a viscous medium, slow diffusion lengthens the times compared with water. | R5, R3 |
| **Calcination of the DES solution: dwell temperature(s) (including any intermediate decomposition dwell)**<br/>`temperature` | °C | calcine | Decomposition of the DES (often in one main step in TGA) occurs between 200 and 400 °C, and crystallization of the oxide then sometimes requires more; spinel ferrites and perovskites are thus obtained at markedly lower temperatures than by the solid-state route. The dwell temperature sets the crystallite size and the presence of residual oxychlorides or carbonates. | R6, R7, R9 |
| **Calcination: heating rate**<br/>`heating_rate` | °C/min | calcine | Combustion of several grams of organic matter per gram of oxide is exothermic: a fast ramp causes local runaway, overflow and aggregation, whereas a slow ramp lets the solvent evaporate or decompose gradually. | R6, R7 |
| **Calcination: duration of each dwell**<br/>`duration` | h | calcine | The dwell must be long enough to burn off residual carbon and convert the intermediates (chlorides, carbonates); too long a dwell makes crystallites grow and reduces the specific surface area. | R7 |
| **Calcination or reaction atmosphere (static air, air flow, inert gas)**<br/>`atmosphere` |  | calcine | In air, the organic matter burns and the oxide forms; under inert gas, carbon remains and a reduced phase (metal, carbide, low-valence oxide) may appear. Renewal of the atmosphere removes NH3, HCl and combustion gases that would otherwise modify the phase. | R6, R7 |

### Recommended (8)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **DES preparation: temperature and mixing time until a clear liquid**<br/>`temperature` | °C | heat | The DES is formed by heating (often 60–80 °C) the two solids until a homogeneous liquid is obtained; heating too strongly or too long initiates the decomposition of urea or the esterification of the acids by choline, which changes the actual composition even before the precursors are added. | R1, R2 |
| **Purity, supplier and prior drying of the components**<br/>`reagent_purity` | % | dry | DES components are often of 'synthesis' grade and contain water; vacuum drying before use, or the lack of it, explains differences in viscosity and reactivity between laboratories. | R2, R4 |
| **Dissolution of the precursors: temperature, duration and stirring**<br/>`temperature` | °C | dissolve | Dissolution of oxides is slow and typically carried out at 60–80 °C (70 °C for Mn2O3 and chlorides in choline chloride/malonic acid); incomplete dissolution leaves grains of starting oxide that reappear in the product. | R7, R6 |
| **Structure-directing agent or additive added to the DES or ionic liquid (ammonium, fluoride, added water)**<br/>`structure_directing_agent` | mol/mol | add | In the ionothermal route, the cation of the ionic liquid or a decomposition product of the DES (ammonium from urea) acts as a structure-directing agent and ends up in the pores of the zeotype; small amounts of water or fluoride change the framework obtained. These additions are decisive when present. | R5, R3 |
| **Vessel (open crucible, round-bottom flask, autoclave) and ratio of solution mass to crucible volume**<br/>`reactor_type` |  | calcine | When calcining the solution, a lightly filled open crucible (7 g of solution in a 30 mL crucible) lets NH3 and organic products escape; an overfilled or covered crucible traps the gases and favors residual chlorides and overflow. In ionothermal synthesis, the low vapor pressure allows working at ambient pressure, but water and decomposition products sometimes require a closed vessel. | R7, R5 |
| **Cooling after calcination or after treatment**<br/>`cooling` |  | cool | Cooling in the furnace or in air makes little difference to stable oxides, but may or may not freeze in a metastable phase and the oxidation state of variable-valence cations; few routes state it. | none |
| **Antisolvent or water added to precipitate or recover the product (nature, volume)**<br/>`antisolvent` | mL | add | In the variant without calcination, adding water or ethanol to an oxide dissolved in the DES reprecipitates nanostructures whose shape depends on the antisolvent; it is also the step that separates the product from the DES. | R8 |
| **Washing of the product (solvents, number of cycles) to remove the DES or ionic liquid**<br/>`wash_solvent` |  | wash | The DES and residual chlorides remain adsorbed and distort elemental analysis and specific surface area; washing with water then ethanol is the most common. In ionothermal syntheses, the recovered ionic liquid can be recycled. | R9, R5 |

## Results to record on the product

- Yield and mass obtained (scale of the preparation) `yield` (%)

<details>
<summary>What each source contributes (9)</summary>

- **R1**: Founding article on deep eutectic solvents: mixture of urea and quaternary ammonium salts liquid at room temperature, melting diagram, solvent properties.
- **R2**: Reference review (serves as a handbook): classification of DESs (types I to IV), physical properties, solubility of salts and metal oxides, applications in metal processing and as synthesis media. No dedicated handbook found.
- **R3**: Multiple roles of DESs in nanomaterial synthesis: supramolecular template, metal or carbon source, sacrificial agent (release of ammonia from urea), redox agent; importance of tuning their physicochemical properties.
- **R4**: Total neutron scattering on choline chloride/urea/water: the structure changes even at low hydration, persists up to about 42 wt% water and disappears around 51%; the authors ask that the water content always be reported.
- **R5**: Founding article on ionothermal synthesis: an imidazolium ionic liquid serves as solvent and template for four aluminophosphate frameworks depending on the conditions, at ambient pressure, and a choline chloride/urea eutectic gives a new framework; recycling of the ionic liquid.
- **R6**: Simple oxides dissolved in natural DESs give MFe2O4 spinel ferrites after low-temperature calcination; the choice of DES (choline chloride/maleic acid being the best) determines phase purity; decomposition of the mixtures in air in one main step in TGA.
- **R7**: Detailed protocol: choline chloride/malonic acid 1:1 DES (melting near 10 °C), dissolution of Mn2O3 and chlorides at 70 °C, calcination in an open crucible in air at 200–400 °C to drive off NH3, 7 g of solution in a 30 mL crucible; pure La perovskites on the gram scale.
- **R8**: Review of natural DESs for the synthesis of metal and oxide nanoparticles: classification, useful properties, antisolvent route (ZnO dissolved in choline chloride/urea then reprecipitated by water or ethanol). Authors and year to be retrieved from the PC.
- **R9**: Open-access review on the dissolution and synthesis of metal oxides in ionic liquids and DESs (ionothermal examples at 170–280 °C, subsequent calcinations), and on the need to separate the product from the ionic medium.

</details>
