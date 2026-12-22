<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/chemical_bath_deposition.md">Français</a> · <a href="../../../es/grids/methods/chemical_bath_deposition.md">Español</a></p>

# Chemical bath deposition

`chemical_bath_deposition` · [Back to the method grids](README.md)

> A film grows on a substrate immersed in a warm solution, without electric current.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 10 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | G. Hodes, Chemical Solution Deposition of Semiconductor Films, Marcel Dekker, New York, 2002 (ISBN 978-0-8247-0851-1). | reference book | [link](https://www.routledge.com/Chemical-Solution-Deposition-Of-Semiconductor-Films/Hodes/p/book/9780429221583) | not yet |
| R2 | G. Hodes, Semiconductor and ceramic nanoparticle films deposited by chemical bath deposition, Physical Chemistry Chemical Physics 9, 2181–2196, 2007. | review | [DOI](https://doi.org/10.1039/B616684A) | not yet |
| R3 | R. S. Mane, C. D. Lokhande, Chemical deposition method for metal chalcogenide thin films, Materials Chemistry and Physics 65(1), 1–31, 2000. | review | [DOI](https://doi.org/10.1016/S0254-0584(00)00217-0) | not yet |
| R4 | L. Vayssieres, Growth of arrayed nanorods and nanowires of ZnO from aqueous solutions, Advanced Materials 15(5), 464–466, 2003. | seminal article | [DOI](https://doi.org/10.1002/adma.200390108) | not yet |
| R5 | L. E. Greene, M. Law, J. Goldberger, F. Kim, J. C. Johnson, Y. Zhang, R. J. Saykally, P. Yang, Low-temperature wafer-scale production of ZnO nanowire arrays, Angewandte Chemie International Edition 42, 3031–3034, 2003. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/anie.200351461) | not yet |

## Explanation

Growth of a film or of an array of nanostructures on a substrate immersed in a precursor solution, at low temperature (room temperature to about 95 °C), at ambient pressure and without applied current. Supersaturation is kept low by the slow release of one of the ions (thiourea or thioacetamide for S²⁻, selenosulfate for Se²⁻, hexamethylenetetramine or urea for OH⁻) and by complexation of the cation (ammonia, citrate, triethanolamine), so that growth proceeds ion by ion on the substrate or by adsorption of colloidal clusters formed in the bath. Typical products: CdS, ZnS, PbS, CdSe films, arrays of ZnO nanorods on a seed layer, oxides and hydroxides.

**What the grid covers.** Included: deposition in an open bath or in a closed flask placed in an oven below 100 °C, growth of ZnO nanorods on a seed layer (often called "hydrothermal" by authors), SILAR if described as successive baths (to be flagged, see log). Preparation of the seed layer (spin coating, sputtering, annealing) is part of the route and is described by the seed_layer parameter; its own steps keep the grids of their actions. Excluded: sealed autoclave heated above 100 °C (hydrothermal), deposition under current (electrochemical_synthesis), deposition of an ink or solution by spin coating or dip coating (solution_film_deposition), precipitation as a powder without substrate (precipitation), subsequent annealing (action anneal, method thermal_treatment).

**Usual steps**: `wash`, then `spin_coat`, then `anneal`, then `dissolve`, then `mix`, then `adjust_ph`, then `transfer`, then `heat`, then `react`, then `dry`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Substrate (nature, crystal orientation, conductive or not)**<br/>`substrate` |  | transfer | Growth starts by heterogeneous nucleation on the substrate: glass, ITO, FTO, silicon or polymer do not offer the same sites, and the orientation of a crystalline substrate can impose epitaxy. The substrate is almost always named, but its quality (supplier, sheet resistance of a conducting oxide) rarely. | R1, R3 |
| **Substrate cleaning and activation (detergent, ultrasound, solvents, acid, plasma, UV-ozone)**<br/>`substrate_cleaning` |  | wash | Organic contamination or a hydrophobic surface prevents uniform nucleation and gives patchy or non-adherent films; protocols chain detergent, acetone, ethanol and water under ultrasound, sometimes an acid or plasma treatment. The sequence is often given, the durations rarely. | R1, R3 |
| **Seed layer (method, precursor, number of coats, thickness, annealing)**<br/>`seed_layer` |  | spin_coat | For ZnO nanorods, the layer of seed nanocrystals (5–10 nm, deposited by spin coating or dip coating then annealed, or by sputtering) sets the density, alignment and diameter of the rods; annealing the layer improves adhesion and texture. Without a seed layer, growth is sparse or disoriented. Articles sometimes describe the layer in a separate route or by reference to earlier work. | R5, R4 |
| **Metal salt (nature, counter-ion, hydration)**<br/>`precursor_identity` |  | dissolve | The salt supplies the cation and a counter-ion that can complex or be incorporated (acetate, chloride, nitrate, sulfate); for ZnO, zinc nitrate and zinc acetate do not give the same morphology, and for sulfides the counter-ion changes the deposition rate. Hydration sets the actual quantity. | R2, R3 |
| **Cation concentration in the bath**<br/>`molar_concentration` | mol/L | dissolve | The cation concentration, together with the release rate of the anion, sets the supersaturation: too high, and homogeneous precipitation in the bath takes over, consumes the reagents and deposits powdery aggregates; too low, and deposition is slow and thin. For ZnO, it also modulates the rod diameter. It is generally given. | R1, R4 |
| **Slow-release anion or base source (thiourea, thioacetamide, selenosulfate, HMTA, urea)**<br/>`anion_source` |  | dissolve | The principle of the method is the slow generation of the anion throughout the bath: thiourea and thioacetamide hydrolyze to S²⁻ at different rates, hexamethylenetetramine releases OH⁻ and serves as buffer and shape-directing agent for ZnO. The nature and concentration of this source control the growth rate and mechanism (ion by ion or by clusters). | R1, R2, R3 |
| **Complexing agent (ammonia, citrate, triethanolamine, EDTA) and concentration**<br/>`complexing_agent` | mol/L | dissolve | The complexing agent keeps the free cation at a very low concentration to avoid precipitation in the bath and favor growth on the substrate; changing the complexing agent or its concentration changes the deposition rate, final thickness and crystallite size. For sulfides, it is often the first parameter adjusted. | R1, R3 |
| **Molar ratios of the reagents (cation / anion source / complexing agent)**<br/>`molar_ratio` | mol/mol | mix | The cation/anion-source ratio (for example Zn/HMTA often equimolar) and the complexing-agent/cation ratio together set the supersaturation and the stoichiometry of the film; an excess of sulfur or cation ends up in the film. It can be calculated if all the concentrations are given. | R3, R4 |
| **Bath pH**<br/>`ph` |  | adjust_ph | The pH controls the hydrolysis of thiourea or thioacetamide (much faster in basic medium), the complexation equilibrium with ammonia and the formation of parasitic hydroxides; for ZnO, it changes the growth rate along the c axis. It is set by ammonia or HMTA and rarely measured. | R1, R3 |
| **Bath temperature during deposition**<br/>`temperature` | °C | react | Temperature speeds up the decomposition of the anion source and growth; sulfide depositions are carried out from room temperature to 80 °C, ZnO growth around 85–95 °C. Above 100 °C in a sealed vessel, it is a hydrothermal route. Always to be recorded, along with the heating method (oven, thermostated bath). | R1, R5 |
| **Deposition duration**<br/>`duration` | h | react | The thickness or rod length increases with duration until the bath is depleted, then levels off or decreases (redissolution, detachment); two durations given at the same temperature are therefore not interchangeable. Almost always given. | R2, R4 |

### Recommended (10)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Heating-up (preheated bath or bath heated with the substrate, ramp)**<br/>`heating_rate` | °C/min | heat | If the substrate is dipped into an already hot bath, growth starts immediately; if the bath is heated with the substrate, part of the nucleation takes place during the ramp, with a different ratio between homogeneous precipitation and growth on the substrate. This information is almost always absent. | R1 |
| **Substrate position (face down, vertical, tilted, floating)**<br/>`substrate_orientation` |  | transfer | Aggregates formed in the bath settle on a face turned upward and leave a powdery deposit there; placing the substrate face down or vertically limits this parasitic deposit, as in ZnO growth on a whole wafer. The position is often stated ("face down") and must be recorded. | R5, R1 |
| **Vessel (open, closed flask, beaker, glass or PTFE bottle) and heating mode**<br/>`reactor_type` |  | react | An open vessel loses ammonia and water, which makes pH and concentrations drift during deposition; a closed flask in an oven keeps the composition. The vessel material also offers competing nucleation sites. The vessel further makes it possible to distinguish this route from a hydrothermal route in an autoclave. | R5, R1 |
| **Bath volume (and immersed substrate area)**<br/>`volume` | mL | mix | The ratio between bath volume and area to be coated sets the amount of matter available per unit area, hence the maximum thickness attainable before depletion; transferring a protocol to a larger substrate without changing the volume gives a thinner film. The volume is often given, the area rarely. | R1 |
| **Bath stirring**<br/>`stirring_speed` | rpm | react | Stirring renews the solution in contact with the substrate and can improve uniformity, but it also favors homogeneous precipitation and the deposition of aggregates; many ZnO growths are carried out without stirring. One needs to know whether the bath was stirred or still. | R1 |
| **Shape-directing additive (polyethylenimine, citrate, surfactant) and concentration**<br/>`growth_modifier` |  | dissolve | An additive that adsorbs on the lateral faces (polyethylenimine for ZnO) increases the length-to-diameter ratio of the rods; citrate, on the contrary, favors platelets. Essential when present. | R4, R2 |
| **Number of successive depositions (bath renewal)**<br/>`repetitions` |  | react | Since a bath becomes depleted, thick films or long rods are obtained by several depositions in fresh baths; the number of cycles then sets the thickness and can create interfaces between layers. To be recorded with the duration of each cycle. | R1 |
| **Rinsing after deposition (solvent, ultrasound)**<br/>`wash_solvent` |  | wash | Rinsing, sometimes under ultrasound, removes loosely bound aggregates deposited from the bath; it therefore changes the measured thickness and roughness. Often given without a duration. | R1, R2 |
| **Drying temperature**<br/>`temperature` | °C | dry | Drying removes water and adsorbed species; hot drying can already dehydrate a hydroxide into an oxide. The higher-temperature annealing that often follows falls under the anneal action. | R1 |
| **Film thickness or length of the nanostructures obtained**<br/>`thickness` | nm | react | The thickness reached (profilometry, cross-sectional SEM) is the most direct check that the protocol was reproduced and is used to normalize optical and electrical properties. It is often given in the results rather than in the synthesis. | R2 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Reference book on chemical bath deposition: principles, ion-by-ion and cluster mechanisms, complexing agents, pH, temperature, substrate, deposited semiconductors. Background of the grid; catalogs give 2002 or 2003. Content not consulted beyond the table of contents.
- **R2**: Review of sulfide, selenide and oxide films deposited in a chemical bath: crystallite size, morphology, effect of conditions.
- **R3**: Highly cited review of chemical bath deposition of chalcogenides: preparation parameters (concentrations, complexing agent, pH, temperature, substrate) and growth mechanisms.
- **R4**: Growth in aqueous solution, without template or surfactant, of oriented arrays of ZnO nanorods; reference for the concentration, duration and Zn/HMTA ratio parameters.
- **R5**: Seed layer of ZnO nanocrystals (5–10 nm, annealed at 150 °C) then growth at 90 °C, wafer suspended face down in an open vessel; source for the seed layer, substrate position and vessel. Author's copy online.

</details>
