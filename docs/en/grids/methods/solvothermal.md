<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/solvothermal.md">Français</a> · <a href="../../../es/grids/methods/solvothermal.md">Español</a></p>

# Solvothermal synthesis

`solvothermal` · [Back to the method grids](README.md)

> Same principle as hydrothermal, with a solvent other than water (alcohol, DMF) or a mixture.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 14 essential, 9 recommended |
| **Sources** | 10, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Byrappa K., Yoshimura M., Handbook of Hydrothermal Technology, 2nd edition, William Andrew (Elsevier), 2013. | reference book | [DOI](https://doi.org/10.1016/C2009-0-20354-0) | not yet |
| R2 | Demazeau G., Solvothermal reactions: an original route for the synthesis of novel materials, Journal of Materials Science 43, 2104–2114, 2008. | review | [link](https://www.mdpi.com/2304-6740/9/6/40) | not yet |
| R3 | Walton R. I., Subcritical solvothermal synthesis of condensed inorganic materials, Chemical Society Reviews 31, 230–238, 2002. | review | [DOI](https://doi.org/10.1039/b105762f) | not yet |
| R4 | Modeshia D. R., Walton R. I., Solvothermal synthesis of perovskites and pyrochlores: crystallisation of functional oxides under mild conditions, Chemical Society Reviews 39, 4303–4325, 2010. | review | [DOI](https://doi.org/10.1039/b904702f) | not yet |
| R5 | Stock N., Biswas S., Synthesis of Metal-Organic Frameworks (MOFs): Routes to Various MOF Topologies, Morphologies, and Composites, Chemical Reviews 112, 933–969, 2012. | review | [DOI](https://doi.org/10.1021/cr200304e) | not yet |
| R6 | Annis J. W., Fisher J. M., Thompsett D., Walton R. I., Solvothermal Synthesis Routes to Substituted Cerium Dioxide Materials, Inorganics 9(6), 40, 2021. | review | [DOI](https://doi.org/10.3390/inorganics9060040) | not yet |
| R7 | Muller D. A., Musser A. J., Milner P. J. et al., Kinetic Trapping of Photoluminescent Frameworks During High-Concentration Synthesis of Non-Emissive Metal-Organic Frameworks, Chemistry of Materials 35, 10086–10098, 2023 (full author list not recorded). | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.chemmater.3c02121) | not yet |
| R8 | Łuczak J., Kroczewska M., Baluk M., Sowik J., Mazierski P., Zaleska-Medynska A., Morphology control through the synthesis of metal-organic frameworks, Advances in Colloid and Interface Science 314, 102864, 2023. | review | [DOI](https://doi.org/10.1016/j.cis.2023.102864) | not yet |
| R9 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | not yet |
| R10 | Trunschke A., Synthesis of Inorganic Materials by Solvothermal Methods, lecture notes Modern Methods in Heterogeneous Catalysis Research, Fritz-Haber-Institut, 2008. | review | [link](https://www.fhi.mpg.de/1073012/Annette_Trunschke_Solvothermal_synthesis_12_08.pdf) | not yet |

## Explanation

Reaction or crystallization in a non-aqueous or mixed solvent (alcohols, polyols, DMF, DEF, amines, toluene, water-alcohol mixtures) in a closed vessel heated above the boiling point of the solvent, under autogenous pressure. The solvent is not inert: its polarity, viscosity, coordinating, reducing (alcohols, polyols) or basic (DMF, which decomposes into dimethylamine) power take part in the reaction. Common range: 80–250 °C, in a PTFE-lined autoclave or a sealed glass vial. Typical products: MOFs and coordination polymers, nanoscale oxides and chalcogenides, perovskites, metal nanoparticles.

**What the grid covers.** Included: closed vessel with a mostly non-aqueous solvent or a water-organic solvent mixture (including the water-ethanol case), heated in an oven, block or furnace; sealed glass vials (MOF synthesis at 80–120 °C) included. Excluded: water alone or with a minor cosolvent (hydrothermal); microwave heating (microwave_assisted); reflux or open flask at atmospheric pressure (solution_reflux, heat_up, hot_injection); ionic liquid or eutectic solvent as the medium (deep_eutectic_solvent_synthesis, which covers ionothermal); continuous reactor (flow_synthesis). When an article says "solvothermal" for a reflux flask, the route falls under solution_reflux.

**Usual steps**: `dissolve`, then `sonicate`, then `mix`, then `add`, then `stir`, then `transfer`, then `solvothermal_treatment`, then `cool`, then `centrifuge`, then `filter`, then `wash`, then `dry`, then `activate`, then `collect`.

## Parameters

### Essential (14)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Exact nature of the precursors (metal salt and counter-ion, hydration, organic ligand and its acid or salt form)**<br/>`precursor_identity` |  | dissolve | In organic medium, the counter-ion and water of hydration supply most of the water and acidity of the system: a nitrate hexahydrate and an anhydrous chloride do not give the same speciation, either for a MOF or for an oxide formed by solvolysis. For a MOF, the form of the ligand (free acid or sodium salt) changes the deprotonation required. The hydration state is often missing. | R5, R6 |
| **Solvent (nature, and for a mixture: composition)**<br/>`solvent` |  | mix | The solvent sets the solubility, dielectric constant, viscosity and autogenous pressure at a given temperature, and it reacts: alcohols and polyols reduce noble cations, DMF hydrolyzes into dimethylamine, which deprotonates the MOF ligand, and amines coordinate surfaces. Changing the solvent often changes the phase or morphology, as shown by syntheses of substituted cerium oxides and by MOFs. The solvent is generally given, but not always its grade. | R2, R3, R7, R8 |
| **Solvent ratio of a mixture (for example water/ethanol, DMF/ethanol/water)**<br/>`volume_ratio` | v/v | mix | The proportion of water in an alcohol or amide tunes the rate of hydrolysis and condensation, hence crystallinity and size; for complex oxides, a cosolvent modifies the crystal facets. Articles sometimes write "water/ethanol" without a proportion, which cannot be reproduced. | R6, R4 |
| **Precursor concentration in the vessel**<br/>`molar_concentration` | mol/L | mix | MOFs are classically synthesized under dilute conditions (on the order of 0.01 M) to remain under thermodynamic control; on concentrating, different kinetic phases appear, partly because the amount of base from DMF decomposition relative to the ligand decreases. For oxides, concentration sets the number of nuclei and the size. | R7, R5 |
| **Molar ratios (metal/ligand, metal/metal, added base or acid/metal)**<br/>`molar_ratio` |  | mix | The metal/ligand ratio of a MOF or coordination polymer determines the topology obtained and the presence of impurity phases; for a mixed oxide, an excess of one cation is often needed. This ratio is the most directly reusable datum and must be given explicitly, not only as masses. | R5, R4 |
| **Modulator or acid-base additive (monocarboxylic acid, HCl, amine, base): nature and equivalents**<br/>`modulator` | equiv. | add | Modulators compete with the ligand and shift the deprotonation equilibria: they set the number of nuclei, hence the size and shape of MOF crystals, and the defect density. The type (acidic or basic) and the amount (often 10 to 100 equivalents) change the morphology. An amount expressed without a basis of calculation (per metal or per ligand) is unusable. | R8, R5 |
| **Surface agent or stabilizing ligand (PVP, oleylamine, oleic acid, CTAB): nature and amount**<br/>`capping_agent` |  | add | For oxide or metal nanoparticles, the adsorbed ligand limits the growth of certain faces and prevents aggregation; its nature and ratio to the metal set size and shape, and it remains on the surface of the product (which affects catalysis or conduction). The molar mass of a polymer is often omitted. | R4, R8 |
| **Internal volume of the vessel**<br/>`autoclave_volume` | mL | solvothermal_treatment | Essential for calculating the fill fraction, hence the pressure; it also changes the thermal mass and the actual heating profile. It is given in fewer than half of the solvothermal steps of the v2 extractions. | R1 |
| **Fill fraction of the vessel**<br/>`fill_fraction` | % | solvothermal_treatment | Organic solvents have higher vapor pressures and lower critical points than water (methanol and ethanol about 240 °C, versus 374 °C for water): at 200–250 °C, a vessel overfilled with alcohol approaches the critical region and pressure rises fast. The filling therefore determines the pressure, the state of the fluid and safety; no solvothermal step of the v2 extractions states it explicitly. | R2, R10, R1 |
| **Treatment temperature (set point and heating apparatus)**<br/>`temperature` | °C | solvothermal_treatment | Temperature acts on solubility and kinetics, but also on the chemistry of the solvent: decomposition of DMF into dimethylamine, reducing power of polyols, conversion of kinetic phases into the stable phase (CORN-MOF-1 transformed into M2(dobdc) by prolonged heating in DMF at 150 °C). For complex oxides, perovskites crystallize from about 200 °C. Both the set point and the apparatus are needed. | R7, R4, R3 |
| **Dwell time**<br/>`duration` | h | solvothermal_treatment | Duration often separates a kinetic product from a thermodynamic one: a kinetically trapped phase converts into the stable phase after several days in hot DMF. For nanoparticles, it controls ripening and size. State whether the ramp is included. | R7, R3 |
| **Cooling mode and rate**<br/>`cooling` |  | cool | Slow, programmed cooling is used to grow MOF single crystals; rapid cooling stops nanoparticle growth and can prevent reprecipitation of species soluble when hot. It is stated in 2 solvothermal steps out of 7 in the v2 extractions. | R5, R1 |
| **Washing and exchange solvents (DMF then methanol, ethanol, acetone)**<br/>`wash_solvent` |  | wash | For a MOF, exchanging the synthesis solvent for a volatile solvent before activation determines the accessible porosity: residual DMF blocks the pores or causes collapse on drying. For nanoparticles, the washing solvent removes more or less of the surface ligand. | R5 |
| **Final activation or drying: temperature, duration, vacuum or gas**<br/>`temperature` | °C | activate | For a porous solid, activation (for example 120–200 °C under dynamic vacuum) frees the pores; too hot, it collapses the framework or reduces metal sites. For a dense solid, the drying temperature is enough. A published specific surface area is reproducible only with these conditions. | R5 |

### Recommended (9)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Purity, grade and supplier of the reagents and solvent (including water content and opening date of the DMF)**<br/>`reagent_purity` | % | dissolve | Aged amide solvents already contain dimethylamine and formic acid; "dry" or technical-grade solvents do not bring the same water. These impurities act as base, modulator or hydrolysis reagent and explain batch-to-batch differences. The grade is the minimum to ask for. | R7 |
| **Total water in the medium (added water, water of hydration of the salts, water in the solvent)**<br/>`water_content` | mol/mol | mix | In non-aqueous solvolysis, water is a reagent: its amount, and the temperature at which it is added, change the size, shape and assembly of oxide particles (study of water in the polyol route). It is rarely quantified in solvothermal work, although it can be recalculated from the hydration of the salts and the volumes. | R9 |
| **Order of addition and dissolution mode (sonication, stirring, gentle heating) before sealing**<br/>`addition_order` |  | mix | Dissolving the salt and the ligand separately and then mixing them, or the reverse, changes the intermediate complex; sonication can already form nuclei. The "clear solution" criterion before sealing is useful information and often present; the order not always. | R4 |
| **Type and material of the closed vessel (PTFE-lined autoclave, screw-cap glass vial, sealed tube)**<br/>`reactor_type` |  | solvothermal_treatment | MOFs are often prepared in 20 mL glass vials at 80–120 °C, oxides in PTFE-lined autoclaves at 150–250 °C: the vessel limits the allowable pressure and temperature (PTFE beyond about 220–250 °C), and glass can release silica in basic medium. Laboratory autoclaves must be chosen with their technical limits and a rupture disc. | R1, R10 |
| **Headspace atmosphere (air, inert gas) and solvent degassing**<br/>`atmosphere` |  | solvothermal_treatment | For metals, chalcogenides and low-valence oxides, dissolved and headspace oxygen change the phase (partial oxidation); in a reducing solvent, air can on the contrary limit reduction. Most articles do not specify it. | R3 |
| **Heating ramp rate or placement in a preheated oven**<br/>`heating_rate` | °C/min | solvothermal_treatment | The heat-up time of an autoclave or vial sets the actual nucleation temperature; for MOFs crystallized within a few hours, a slow ramp favors large single crystals. Not stated in the v2 extractions: at least specify whether the oven was preheated. | R1 |
| **Stirring during treatment (static or stirred)**<br/>`stirring_speed` | rpm | solvothermal_treatment | MOF single crystals are grown under static conditions; stirring gives microcrystalline powders and changes the size. The static character is rarely declared. | R5 |
| **Estimated or measured autogenous pressure**<br/>`pressure` | MPa | solvothermal_treatment | The pressure depends on the solvent, temperature, filling and gases formed (CO2, NH3, amines); it is almost never measured but should be when an instrumented reactor is used, since it explains differences between autoclaves and determines safety. | R2, R10 |
| **Number of washes or solvent exchanges and their duration**<br/>`repetitions` |  | wash | Solvent exchange of a MOF requires several renewals over one to several days; an insufficient number leaves heavy solvent in the pores, which makes the BET surface area vary between laboratories. | R5 |

## Results to record on the product

- Yield (relative to the limiting metal or ligand) `yield` (%)

<details>
<summary>What each source contributes (10)</summary>

- **R1**: Background reference for the equipment (autoclaves, liners, safety) and the physical chemistry of crystallization in closed vessels, also valid for non-aqueous solvents. No open-access handbook dedicated to solvothermal synthesis was found.
- **R2**: Review defining the solvothermal route (role of solvent, temperature and pressure), seen in the bibliography of R6; DOI not displayed on the page consulted.
- **R3**: Critical review of the solvothermal crystallization of dense solids (functional oxides) and of formation mechanisms from heterogeneous mixtures; used for the role of solvent, temperature and duration.
- **R4**: Critical review (232 references) on the crystallization of mixed oxides from 200 °C, shape control by solvents and additives, and accessible compositions; used for mixed solvents, cation ratios and additives.
- **R5**: Reference review on MOF synthesis (solvothermal, microwave, electrochemical, mechanochemical) and on compositional and process parameters; DOI and title seen in several bibliographies (PMC6358622, PMC7469125).
- **R6**: Open-access review: trends toward facet control by non-aqueous solvents and additives for substituted cerium oxides; illustrates the effect of solvent and precursors.
- **R7**: Concentrated solvothermal synthesis of M2(dobdc): a kinetic phase (CORN-MOF-1) appears, attributed in part to the lower relative amount of dimethylamine from DMF decomposition; prolonged heating in DMF at 150 °C to return to the stable phase. Effects of concentration, solvent and duration.
- **R8**: Open-access review on the effect of pH, acidic or basic modulators, temperature, solvent, surfactants and ionic liquids on MOF morphology, by mechanism (nucleation, growth, coordination modulation).
- **R9**: Shows in polyol medium (reflux) that the amount of water and its injection temperature set the size and morphology of iron oxides; transposed here to the role of water in non-aqueous solvolysis.
- **R10**: Course material (not peer-reviewed): definitions (autogenous pressure, mineralizer), pressure–filling diagram of water after Rabenau, solvents other than water, safety rules (technical limits of the autoclave, rupture discs).

</details>
