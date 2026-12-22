<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/solution_reflux.md">Français</a> · <a href="../../../es/grids/methods/solution_reflux.md">Español</a></p>

# Reflux synthesis in solution

`solution_reflux` · [Back to the method grids](README.md)

> The solution boils in a flask and the condensed solvent falls back: the temperature is set by the solvent.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 10 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Setianingsih T., Ewies E. F., Hydrothermal Methods in Synthesis of Inorganic Materials, ChemEngineering 10(8), 103, 2026. | review | [DOI](https://doi.org/10.3390/chemengineering10080103) | not yet |
| R2 | Ammar S., Fiévet F., Polyol Synthesis: A Versatile Wet-Chemistry Route for the Design and Production of Functional Inorganic Nanoparticles, Nanomaterials 10(6), 1217, 2020. | review | [DOI](https://doi.org/10.3390/nano10061217) | not yet |
| R3 | Fiévet F., Ammar-Merah S., Brayner R., Chau F., Giraud M., Mammeri F., Peron J., Piquemal J.-Y., Sicard L., Viau G., The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | review | no link | not yet |
| R4 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | not yet |
| R5 | Bibani M., Breitwieser R., Aubert A., Loyau V., Mercone S., Ammar S., Mammeri F., Tailoring the magnetic properties of cobalt ferrite nanoparticles using the polyol process, Beilstein Journal of Nanotechnology 10, 2019. | article on the effect of a parameter | [DOI](https://doi.org/10.3762/bjnano.10.116) | not yet |
| R6 | Baričić M., Nuñez J. M., Aguirre M. H., Hrabovsky D., Seydou M., Meneghini C., Peddis D., Ammar S., Advancements in polyol synthesis: expanding chemical horizons and Néel temperature tuning of CoO nanoparticles, Scientific Reports 14, 12529, 2024. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/s41598-024-54892-2) | not yet |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | not yet |

## Explanation

Reaction in solution held at boiling in a flask fitted with a condenser that condenses and returns the solvent, at atmospheric pressure. The temperature is capped by the boiling point of the mixture (water 100 °C, ethanol 78 °C, ethylene glycol about 197 °C, heavy polyols 250–320 °C) and remains stable without loss of solvent. Used for forced precipitation and hydrolysis (polyol route, oxides and hydroxides), reduction of metal salts, coordination complexes and some MOFs; a simple, scalable alternative to the autoclave when the target phase crystallizes below the boiling point.

**What the grid covers.** Included: heating to boiling under a condenser, in aqueous, alcoholic or polyol solvent, under air or inert gas, with or without reagent addition during reflux; the polyol route under reflux is part of it. Excluded: heating below the boiling point without reflux (react or heat of another method: precipitation, chemical_reduction, sol_gel, room_temperature_solution if ambient); sealed vessel (hydrothermal, solvothermal); colloidal nucleation program in a nonpolar solvent with ligands (heat_up, hot_injection, even if the final dwell is a reflux); open microwave (microwave_assisted). A route may also carry chemical_reduction or precipitation when the reflux serves a reduction or a precipitation.

**Usual steps**: `dissolve`, then `mix`, then `add`, then `adjust_ph`, then `degas`, then `heat`, then `reflux`, then `cool`, then `centrifuge`, then `filter`, then `wash`, then `dry`, then `collect`.

## Parameters

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Nature of the precursors (salt and counter-ion, hydration, starting oxide or hydroxide)**<br/>`precursor_identity` |  | dissolve | In the polyol route, hydrated cobalt or iron acetate is the starting point of a forced hydrolysis; a chloride or nitrate gives different kinetics and other intermediates (layered hydroxides). The water of hydration counts in the water balance, which is a key parameter of the route. | R2, R5 |
| **Solvent or mixture (nature, volume, grade)**<br/>`solvent` |  | mix | The solvent sets the reflux temperature, the viscosity and, for polyols, the reducing power: in the polyol route, switching from triethylene to tetraethylene glycol changes the reflux temperature (270 versus 290 °C in one study) and the size of the ferrites; a longer-chain polyol lifts the limits of CoO synthesis by allowing the size to be tuned without reducing the cobalt. The volume matters because it sets the concentration and the ramp time. | R5, R6, R2 |
| **Amount of water added (or water/metal ratio) and time of addition**<br/>`water_content` | mol/mol | add | In forced hydrolysis, water is a reagent: its amount and the temperature at which it is injected into the reflux change the size (from 4 to 37 nm) and the organization of iron oxide nanoparticles (single cores or flower-like multicores), all other parameters being constant. The water/cation ratio is also a tuned parameter in CoO synthesis. | R4, R6, R2 |
| **Precursor concentration**<br/>`molar_concentration` | mol/L | mix | As in any precipitation, concentration sets the supersaturation and the number of nuclei, hence size and aggregation; polyol suspensions can reach 20 wt% of stable solid, but the size then depends on the loading. | R2 |
| **Molar ratios (between cations, base or acid/metal, reductant/metal)**<br/>`molar_ratio` |  | mix | For ferrites, the cation ratio in solution sets the stoichiometry x of CoxFe3−xO4, which governs the magnetostrictive properties; excess base or acetate changes the hydrolysis rate. | R5 |
| **Reflux temperature actually measured in the liquid**<br/>`temperature` | °C | reflux | The reflux temperature of a mixture is not the boiling point of the pure solvent: solutes and added water lower or raise it, and it drops if water forms; it was found to be lower than expected for triethylene glycol. The temperature must be measured in the liquid; "under reflux" without a value is not enough for a mixture. | R5, R7, R6 |
| **Reflux duration**<br/>`duration` | h | reflux | Duration controls growth and crystallinity: cobalt ferrites held at reflux for 3, 6 or 15 h do not have the same size. It is usually given. | R5 |

### Recommended (10)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **pH or acid-base agent added (in aqueous or hydroalcoholic medium)**<br/>`ph` |  | adjust_ph | In aqueous medium under reflux, pH controls hydrolysis and phase (oxides, hydroxides, phosphates) as in a hydrothermal route, but capped at 100 °C; an unspecified pH makes the phase unpredictable. Not applicable in anhydrous polyol. | R1 |
| **Surface or shape-directing additive (PVP, citrate, amine, polyamine): nature and amount**<br/>`capping_agent` |  | add | In the polyol route, an added polymer or polyamine controls the size and shape of metal or oxide particles; a poly(hydroxy)amine mixed with the polyol changes the morphology obtained with the same amount of water. | R3, R4 |
| **Atmosphere (air, nitrogen, argon; bubbling or blanketing)**<br/>`atmosphere` |  | degas | At polyol reflux, reduced species (Co2+, Fe2+, metals) oxidize in air; conversely, air limits unwanted reduction. The blanketing gas must be given when the phase depends on the oxidation state. | R6, R3 |
| **Setup and heating (flask, condenser, oil bath, heating mantle, set point)**<br/>`heating_device` |  | heat | The set point of a bath or heating mantle does not tell the temperature of the liquid; an inefficient condenser or an open setup lets water and volatile compounds (NH3, acetate) escape, which changes the composition and the reflux temperature over time. The setup is simple, but the details determine reproducibility. | R1 |
| **Ramp to reflux (rate or duration)**<br/>`heating_rate` | °C/min | heat | The heating profile is among the known parameters of the polyol route (along with temperature, duration, solvent and precursor): in polyol, nucleation occurs near boiling, so the time spent ramping up determines the number of nuclei. | R4, R5 |
| **Addition of reagents during reflux (hot or cold, dropwise or all at once, rate)**<br/>`addition_mode` |  | add | Injecting water or a reagent into the medium already at reflux rather than at the start changes nucleation and morphology; the rate at which a solution is added during reflux sets the supersaturation. This mode is stated in several reflux routes of the v2 extractions. | R4 |
| **Stirring (speed, type)**<br/>`stirring_speed` | rpm | reflux | Stirring evens out the temperature in a flask heated from the bottom and keeps the solid in suspension; without it, deposits on the hot wall alter the phase. It is quantified only 5 times in the reflux routes of the v2 extractions. | none |
| **Cooling after reflux**<br/>`cooling` |  | cool | Slow cooling in the flask prolongs growth and can cause species soluble when hot to reprecipitate; rapid cooling freezes the state. It is stated 3 times in the reflux routes of the v2 extractions. | none |
| **Separation and washes (centrifugation or filtration, solvents, number of cycles)**<br/>`wash_solvent` |  | wash | In the polyol route, several cycles of centrifugation and washing with acetone or ethanol remove the adsorbed polyol; residual polyol modifies the surface and burns on heating. The washes are part of the definition of the product. | R5 |
| **Drying (mode, temperature, duration)**<br/>`drying_mode` |  | dry | Air drying at 50 °C is common for polyol oxides; a higher temperature can oxidize a reduced phase or dehydrate a hydroxide. The drying mode is stated only 4 times in the reflux routes of the v2 extractions. | R5 |

## Results to record on the product

- Yield `yield` (%)

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Section on reflux as an alternative to the autoclave: atmospheric pressure, temperature capped at the boiling point, setup (condenser, dropping funnel, stirring, water or oil bath, heating mantle), productivity and cost. No handbook dedicated to reflux in materials synthesis was found; reflux is a general laboratory technique.
- **R2**: Open-access editorial review by the founders of the polyol route: reaction near the boiling point to promote forced hydrolysis, role of water (hydrates or added water), oxides and ferrites crystallized under reflux at 150–225 °C, suspensions up to 20 wt%.
- **R3**: Reference review of the polyol route (metals: control of size, shape and composition through the polyol, additives and temperature). Title, authors, volume and pages taken from the bibliography of R5; DOI not displayed on the pages consulted.
- **R4**: Amount of water and temperature at which it is injected into the reflux: particles from 4 to 37 nm, single-core or multicore, with polyol alone or mixed with a poly(hydroxy)amine; recalls the known importance of temperature, duration, heating profile, polyol and precursor.
- **R5**: CoxFe3−xO4 ferrites by forced hydrolysis in triethylene or tetraethylene glycol at reflux (270 or 290 °C) for 3, 6 or 15 h: effect of the polyol, the actual reflux temperature (lower than expected for TriEG), duration and stoichiometry; acetone washes, drying at 50 °C.
- **R6**: CoO in polyol: the temperature must be controlled to nucleate CoO without reduction by diethylene glycol; a longer-chain polyol and the water/cation ratio make it possible to tune aggregates (20–150 nm), shape and crystallite size (8–35 nm).
- **R7**: Observes that adding the precursor slightly raises the reflux temperature of the solvent; illustrates the need to measure the actual temperature of the liquid at reflux.

</details>
