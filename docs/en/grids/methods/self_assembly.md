<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/self_assembly.md">Français</a> · <a href="../../../es/grids/methods/self_assembly.md">Español</a></p>

# Self-assembly (evaporation-induced, colloidal, layer-by-layer)

`self_assembly` · [Back to method grids](README.md)

> Molecules or particles organize on their own into an ordered structure, for example as the solvent evaporates.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 7 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Brinker C. J., Lu Y., Sellinger A., Fan H., Evaporation-induced self-assembly: nanostructures made easy, Advanced Materials 11 (1999) 579–585. | seminal article | [DOI](https://doi.org/10.1002/(SICI)1521-4095(199905)11:7<579::AID-ADMA579>3.0.CO;2-R) | not yet |
| R2 | Grosso D., Cagnol F., Soler-Illia G. J. de A. A., Crepaldi E. L., Amenitsch H., Brunet-Bruneau A., Bourgeois A., Sanchez C., Fundamentals of mesostructuring through evaporation-induced self-assembly, Advanced Functional Materials 14 (2004) 309–322. | review | [DOI](https://doi.org/10.1002/adfm.200305036) | not yet |
| R3 | Jiang P., Bertone J. F., Hwang K. S., Colvin V. L., Single-crystal colloidal multilayers of controlled thickness, Chemistry of Materials 11 (1999) 2132–2140. | seminal article | [DOI](https://doi.org/10.1021/cm990080+) | not yet |
| R4 | Decher G., Fuzzy nanoassemblies: toward layered polymeric multicomposites, Science 277 (1997) 1232–1237. | seminal article | [DOI](https://doi.org/10.1126/science.277.5330.1232) | not yet |
| R5 | Kimura T., Evaporation-induced self-assembly process controlled for obtaining highly ordered mesoporous materials with demanded morphologies, Chemical Record 16 (2016) 445–457. | review | [DOI](https://doi.org/10.1002/tcr.201500262) | not yet |

## Explanation

Building blocks (amphiphiles and inorganic oligomers, colloidal particles, polyelectrolytes) organize into ordered structures through non-covalent interactions, under an imposed driving force: solvent evaporation, alternate adsorption, sedimentation. In evaporation-induced self-assembly (EISA), an initially dilute solution (below the critical micelle concentration) concentrates on drying and forms a surfactant-oxide mesophase that inorganic condensation freezes. In colloidal assembly (opals, colloidal crystals), monodisperse spheres stack by convective or vertical deposition; in layer-by-layer assembly, oppositely charged species adsorb alternately. The products are mainly films, monoliths and mesostructured powders or photonic crystals, at room or moderate temperature.

**What the grid covers.** Included: EISA (films by dip or spin coating, powders and monoliths dried in a Petri dish, aerosols), colloidal crystals and opals, layer-by-layer assembly, assembly of micelles or nanoparticles by evaporation. Excluded or to be combined: mesoporous silicas precipitated in dilute solution belong to templating (combine templating when the template is removed after EISA); the precursor chemistry belongs to sol_gel; the settings specific to deposition (spin coating rotation speed) belong to solution_film_deposition, only the withdrawal speed, decisive for dip-coating EISA, is repeated here. The current vocabulary also files "room-temperature crystallization of MOFs/COFs" under self_assembly: this grid is not designed for it, and it is proposed to attach it to room_temperature_solution (point to be decided).

**Usual steps**: `dissolve`, then `mix`, then `age`, then `dip_coat`, then `spin_coat`, then `evaporate`, then `dry`, then `calcine`, then `solvent_extraction`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Assembly building blocks: amphiphilic template and inorganic precursor, or nature of the colloids, or polyelectrolytes**<br/>`precursor_identity` |  | dissolve | The size and geometry of the building blocks set the periodicity of the structure: length of the surfactant or copolymer for a mesophase, sphere diameter for an opal, nature and molar mass of the polyelectrolytes for a multilayer. For EISA, the precursor reactivity must remain low during evaporation so that organization precedes condensation. Articles name the building blocks but often omit the molar mass of polymers or the source of colloids. | R1, R2, R4 |
| **Initial concentration (template below the CMC in EISA; volume fraction of colloids)**<br/>`molar_concentration` | mol/L | mix | In EISA, the starting solution must be below the critical micelle concentration so that self-assembly occurs during evaporation, progressively and homogeneously through the thickness; the initial concentration also sets the film thickness. In vertical deposition of colloids, Jiang et al. show that the number of layers is proportional to the volume fraction and inversely proportional to the sphere diameter. Concentrations are needed, not just masses without volume. | R1, R3 |
| **Template / inorganic precursor molar ratio**<br/>`molar_ratio_template_precursor` | mol/mol | mix | As in solution, this ratio sets the organic volume fraction and hence the mesophase obtained on drying (2D hexagonal, cubic, lamellar); Grosso et al. draw up texture diagrams for silica and transition metal oxide films. A small variation can switch from one phase to another or to a disordered film. | R2, R1 |
| **Water / precursor ratio and sol acidity (prehydrolysis)**<br/>`molar_ratio_h2o_precursor` | mol/mol | age | For EISA, the sol is prehydrolyzed in acidic medium (pH ≈ 2 for silica) to produce small, weakly condensed oligomers still able to organize around the micelles; too condensed or too basic a sol freezes before organization and gives a disordered film. The water and acid supplied, and their ratio to the precursor, are therefore master parameters, often given as volumes of solutions without concentration. | R1, R2 |
| **Volatile solvent (ethanol, THF…) and its proportion**<br/>`solvent` |  | mix | The volatility of the solvent sets the speed at which the solution crosses the phase diagram; too volatile a solvent freezes the system before it organizes, a low-volatility solvent leaves the film fluid too long and sensitive to humidity. The water/alcohol proportion also changes the composition remaining once the alcohol has gone. | R1, R2 |
| **Relative humidity during deposition and aging of the film**<br/>`humidity` | % | dip_coat | Grosso et al. show that ambient humidity controls the amount of water retained by the film after the alcohol has left, hence the mobility of the hybrid system: at high humidity the film remains modulable ("tunable steady state") and the mesophase can order or change; at low humidity it freezes in disorder. It is the most often omitted parameter and the one most often responsible for reproduction failures. | R2, R5 |
| **Deposition or evaporation temperature**<br/>`temperature` | °C | evaporate | Temperature controls both the evaporation rate and that of inorganic condensation, whose ratio determines whether organization has time to occur. For powders and monoliths dried in a Petri dish, it is often unspecified room temperature; for EO-PO copolymers, it also affects their solubility. | R2, R5 |
| **Substrate withdrawal speed (dipping) or meniscus displacement speed**<br/>`deposition_rate` | mm/s | dip_coat | In dip coating, film thickness increases with withdrawal speed (Landau-Levich regime) and, at low speeds, the capillary regime reverses the trend; the speed also sets the time spent in the drying zone and hence the order. For opals by vertical deposition, the meniscus speed (evaporation or withdrawal) controls the number of layers and crystalline quality. | R1, R3 |
| **Substrate and its preparation (nature, cleaning, hydrophilicity)**<br/>`substrate` |  | dip_coat | Substrate wetting determines the uniform spreading of the solution and the orientation of the mesopores at the interface; glass cleaned with piranha or plasma and glass merely rinsed do not give the same coverage. For layer-by-layer assembly, the initial surface charge sets the adsorption of the first layer. | R3, R4, R2 |
| **Colloids: mean diameter and size dispersity (relative standard deviation)**<br/>`particle_size_dispersity` | % | mix | A colloidal crystal appears only with very monodisperse spheres (dispersity of a few percent); beyond that, the assembly becomes glassy. The diameter sets the position of the photonic band gap and the thickness obtained per layer. Articles often give the supplier's nominal diameter without the measured dispersity. | R3 |
| **Number of layers or deposition cycles**<br/>`repetitions` |  | dip_coat | In layer-by-layer, thickness and composition grow with the number of bilayers, linearly or exponentially depending on the pairs; for EISA films deposited in several passes, each layer must be consolidated before the next. The number is generally given; the adsorption time and rinsing between layers less so. | R4 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Pre-aging of the sol before deposition or casting (duration and temperature)**<br/>`duration` | h | age | The condensation state of the oligomers at the time of deposition depends on the time elapsed since mixing; the same sol used after 1 h or after 3 days does not give the same order or thickness. Kimura highlights the gap between a "simple" EISA and a controlled EISA in which each stage is mastered. | R5, R2 |
| **pH and ionic strength of the solutions (electrostatic, layer-by-layer assembly)**<br/>`ph` |  | mix | For layer-by-layer assembly, the pH sets the degree of ionization of weak polyelectrolytes and the ionic strength screens the charges: the thickness per bilayer varies strongly with salt concentration. For colloids, pH and salt control the stability of the suspension during assembly. Decher describes these levers. | R4, R3 |
| **Adsorption time per layer and intermediate rinsing**<br/>`duration` | min | dip_coat | Too short an adsorption time gives incomplete layers; insufficient rinsing leaves unbound polyelectrolytes that form complexes in solution at the next step. Decher uses a few minutes per layer with rinses; these durations are often omitted. | R4 |
| **Evaporation geometry (vessel, area, liquid depth, lid)**<br/>`reactor_type` |  | evaporate | For EISA powders and monoliths, the free surface and liquid depth in the Petri dish set the evaporation time and the concentration gradient through the thickness; a lid or enclosure changes everything. For opals, the vessel and substrate tilt influence the convective flow. | R5, R3 |
| **Post-deposition consolidation (temperature, duration, humidity)**<br/>`temperature` | °C | age | A mild treatment after deposition (for example 24 h at controlled humidity then 60–130 °C) condenses the inorganic network and freezes the mesophase before template removal; without it, calcination collapses a still soft structure. Grosso et al. detail this post-deposition aging. | R2, R5 |
| **Template removal (calcination, extraction, UV-ozone) and its conditions**<br/>`template_removal_method` |  | calcine | In films, removal by calcination causes a contraction mainly perpendicular to the substrate, which distorts the lattice and can close the pores; extraction or UV-ozone limit this contraction. The detailed conditions belong to the templating grid, to be applied when the template is removed. | R1, R2 |
| **Film thickness or number of colloid layers obtained (measured)**<br/>`thickness` | nm | dry | The thickness, measured by ellipsometry or profilometry, is the simplest check a reader can redo to verify that they have reproduced the concentration and withdrawal speed; for EISA films, the order also depends on the thickness. | R3, R2 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Founding article of EISA: dilute solution below the CMC, gradual concentration by evaporation, weakly condensed acidic sol, dip-coated films, aerosol particles. DOI taken from the bibliography of an open-access article (PMC13387280).
- **R2**: Reference article on EISA parameters: initial composition, relative humidity, deposition and aging conditions, texture diagrams; serves as background for the grid.
- **R3**: Vertical convective deposition of colloidal crystals: thickness control by volume fraction and sphere diameter, monodispersity requirement.
- **R4**: Founding article of layer-by-layer assembly by alternate adsorption of polyanions and polycations, extended to colloids and proteins.
- **R5**: Review distinguishing simple EISA from controlled EISA and detailing the physical and chemical stages to master for films, monoliths and powders.

</details>
