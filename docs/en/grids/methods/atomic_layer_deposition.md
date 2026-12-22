<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/atomic_layer_deposition.md">Français</a> · <a href="../../../es/grids/methods/atomic_layer_deposition.md">Español</a></p>

# Atomic layer deposition (ALD, thermal or plasma-enhanced)

`atomic_layer_deposition` · [Back to the method grids](README.md)

> Two gases react in turn with the surface: the film grows layer by layer.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 8 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | George S. M., Atomic layer deposition: an overview, Chemical Reviews 110(1), 111-131, 2010. | review | [DOI](https://doi.org/10.1021/cr900056b) | not yet |
| R2 | Puurunen R. L., Surface chemistry of atomic layer deposition: a case study for the trimethylaluminum/water process, Journal of Applied Physics 97(12), 121301, 2005. | review | [DOI](https://doi.org/10.1063/1.1940727) | not yet |
| R3 | Sønsteby H. H., Yanguas-Gil A., Elam J. W., Consistency and reproducibility in atomic layer deposition, Journal of Vacuum Science & Technology A 38(2), 020804, 2020. | review | [DOI](https://doi.org/10.1116/1.5140603) | not yet |
| R4 | Li J., Chai G., Wang X., Atomic layer deposition of thin films: from a chemistry perspective, International Journal of Extreme Manufacturing 5, 032003, 2023. | review | [DOI](https://doi.org/10.1088/2631-7990/acd88e) | not yet |

## Explanation

The substrate is exposed alternately to two (or more) gaseous reagents, separated by inert-gas purges; each surface half-reaction stops by itself when the reactive sites are saturated, so that one cycle deposits a fixed amount of material (growth per cycle, often 0.5 to 2 Å). Thickness is set by the number of cycles, with exceptional conformality on three-dimensional surfaces and powders. The textbook process is Al2O3 from trimethylaluminum and water, between about 100 and 300 °C; plasma-enhanced ALD replaces one co-reactant with plasma species (O2, N2, H2).

**What the grid covers.** Included: thermal ALD, plasma-enhanced ALD (PEALD), spatial ALD, ALD on powders or in a fluidized bed, supercycles for doped or mixed films, molecular layer deposition (MLD) when it follows the same principle of self-limiting pulses, and the post-deposition annealing that is part of the recipe. Excluded: CVD, where the reagents are present in the reactor at the same time (chemical_vapor_deposition); an ALD whose purges are too short or whose temperature is outside the window partly produces CVD-type growth, which the grid must make it possible to detect; impregnation of a support with precursor solutions (impregnation); PVD (physical_vapor_deposition). Layer-by-layer grafting in solution (SILAR, layer-by-layer of polyelectrolytes) falls under self_assembly or solution_film_deposition.

**Usual steps**: `wash`, then `etch`, then `ald_cycles`, then `anneal`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Metal (or first-element) precursor: nature, purity, supplier**<br/>`precursor_identity` |  | ald_cycles | The precursor (trimethylaluminum, TDMAT, TTIP, diethylzinc, amidinates, cyclopentadienyls) sets the temperature window, the steric bulk of the ligands and hence the growth per cycle, as well as residual impurities (C, N, Cl). Two precursors of the same metal give films of different density and crystallinity. The nature is almost always given, the purity and supplier more rarely. | R1, R4, R2 |
| **Co-reactant: nature (H2O, O3, O2 plasma, NH3, H2S) and purity**<br/>`co_reactant` |  | ald_cycles | The co-reactant determines the chemistry of the second half-reaction, the hydrogen and carbon content of the film, the growth per cycle and the crystallinity: ozone and O2 plasma oxidize more completely than water, at the cost of possible oxidation of the substrate. A change of co-reactant amounts to a different process. | R1, R4 |
| **Temperature of the precursor source (bubbler, reservoir) and of the line**<br/>`precursor_source_temperature` | °C | ald_cycles | Low-volatility precursors (TTIP, amidinates, β-diketonates) are heated to deliver a sufficient dose within a reasonable pulse time; the delivered dose follows the vapor pressure, hence the reservoir temperature. A line colder than the reservoir makes the precursor condense. Without this temperature, a pulse time does not correspond to any dose. | R3, R4 |
| **Substrate or reactor temperature during the cycles**<br/>`temperature` | °C | ald_cycles | The reactions are self-limiting only within a temperature range, the ALD window: below it, precursor condensation or incomplete reaction; above it, thermal decomposition (CVD component) or desorption. Even within the window, the growth per cycle can vary with the surface hydroxyl density. Temperature also sets the crystallinity (amorphous or anatase TiO2). | R2, R4, R1 |
| **Pulse duration of each reagent**<br/>`pulse_time` | s | ald_cycles | The pulse must deliver a dose sufficient to saturate the whole surface; the proof is the saturation curve, growth per cycle as a function of pulse time. Usual durations range from a few tens of milliseconds on wafers to several seconds or minutes on powders or high-aspect-ratio structures. A sub-saturating pulse makes growth reactor-dependent. | R3, R4 |
| **Purge duration after each pulse**<br/>`purge_time` | s | ald_cycles | An insufficient purge leaves the previous reagent in the gas phase or physisorbed; the two reagents then meet and a CVD component is added, with thickness gradients along the reactor. The growth per cycle must be independent of the purge duration. Linear growth with the number of cycles does not by itself prove that the purge is sufficient. | R3 |
| **Number of cycles**<br/>`repetitions` | cycles | ald_cycles | The number of cycles is the thickness set point; but growth is linear only after a nucleation period that depends on the substrate (growth delay on poorly reactive surfaces, island growth at the start). For deposits of nanoparticles or of a few cycles on a catalyst, it is the number of cycles, not the thickness, that describes the sample. | R2, R3 |
| **Ratio of sub-cycles in a supercycle (doped, mixed or nanolaminate films)**<br/>`supercycle_ratio` | dimensionless | ald_cycles | For a doped (ZnO:Al) or ternary oxide, the composition is set by the ratio of the sub-cycles (for example 1 Al cycle per 20 Zn cycles) and by their order; the resulting composition does not follow this ratio linearly, because the growth of one sub-cycle depends on the surface left by the other. Without this ratio, the composition is not reproducible. | R3 |
| **Substrate: nature, surface termination, geometry (wafer, powder, membrane)**<br/>`substrate` |  | ald_cycles | Initial growth depends on the density and nature of the reactive sites (OH, Si-H): the chemical name of the substrate is almost never enough, its termination and orientation modulate nucleation. For a powder, the specific surface area sets the required dose. | R3, R2 |
| **Substrate pretreatment (HF etching, plasma, annealing, prior exposure)**<br/>`substrate_cleaning` |  | etch | The pretreatment (wet etching, plasma, annealing, prior exposure to a gas) sets the surface termination and hence nucleation: an HF-deoxidized (Si-H) silicon delays Al2O3 growth compared with a hydroxylated oxide. Conditioning of the reactor by previous depositions also plays a part. This point is rarely described. | R3 |
| **Power and duration of the plasma step (PEALD)**<br/>`power` | W, s | ald_cycles | In PEALD, the power and duration of the plasma exposure set the amount of reactive species (O, N, H radicals) and the ion bombardment: they allow low-temperature deposition, but can damage or oxidize the substrate. The source (inductive coupling, remote plasma) must be specified. | R4, R1 |

### Recommended (8)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Exposure time in static mode (pump valve closed)**<br/>`exposure_time` | s | ald_cycles | For powders, membranes and high-aspect-ratio structures, pumping is shut off during the pulse to let the precursor diffuse to the bottom of the pores; the exposure time sets the penetration depth and the uniformity throughout the volume. It then replaces the pulse duration as the dose parameter. | R3, R1 |
| **Reactor pressure during the process**<br/>`pressure` | Pa or Torr | ald_cycles | Pressure (typically 0.1 to 10 Torr in a viscous-flow reactor) sets precursor diffusion, the time needed for purges and the actual dose per pulse. It helps transfer a recipe from one reactor to another. | R3 |
| **Flow rate of the carrier and purge gas**<br/>`gas_flow` | sccm | ald_cycles | The inert-gas flow carries the precursor and sweeps the reactor; together with pressure, it sets the residence time and the efficiency of the purges. In a cross-flow reactor, it governs the thickness profiles along the substrate. | R3 |
| **Reactor type (cross-flow, showerhead, fluidized bed, spatial, thermal or plasma)**<br/>`reactor_type` |  | ald_cycles | The reactor geometry governs precursor transport and the competition between ligands, which produces different saturation profiles; a recipe optimized in a cross-flow reactor does not necessarily saturate in another. Spatial ALD reaches saturation through the travel speed rather than the pulse time. | R3 |
| **Mass of powder or surface area treated (ALD on powders)**<br/>`mass` | g or m2 | ald_cycles | On a powder or porous support, the dose needed for saturation is proportional to the total surface area, the product of mass and specific surface area; the same recipe on 0.1 g or 10 g does not saturate in the same way. The treated mass also makes it possible to estimate the metal loading deposited. | R1, R3 |
| **Thickness obtained and measurement method**<br/>`thickness` | nm | ald_cycles | The measured thickness (ellipsometry, X-ray reflectivity, cross-sectional TEM) confirms the growth per cycle and the conformality; for very thin films, the method and the optical model change the value by several ångströms. It must be given with the method. | R3 |
| **Post-deposition annealing temperature**<br/>`temperature` | °C | anneal | Many oxides deposited by ALD at low temperature are amorphous and crystallize only on annealing, with a phase that depends on thickness and substrate; annealing also reduces ligand impurities. Give the temperature, duration and atmosphere. | R4 |
| **Atmosphere of the post-deposition annealing**<br/>`atmosphere` |  | anneal | Annealing in air or O2 completes oxidation and removes residual carbon, annealing in forming gas reduces metals or passivates interfaces; the atmosphere changes the stoichiometry and defects of the final film. | R4 |

## Results to record on the product

- Measured growth per cycle `growth_per_cycle` (Å/cycle)

<details>
<summary>What each source contributes (4)</summary>

- **R1**: In-depth ALD review (more than 5,000 citations): principle of self-limiting sequential reactions, TMA/H2O process, plasma-enhanced ALD, ALD on powders and polymers, metal and nitride processes.
- **R2**: Review of ALD surface chemistry: conditions for self-limiting reactions, chemisorption mechanisms, causes of saturation and of growth below one monolayer per cycle, effect of temperature and number of cycles on growth per cycle, growth mode.
- **R3**: Review devoted to ALD reproducibility: scatter of published growth-per-cycle values for TMA/H2O (about 1 to 3 Å), effect of insufficient purges (CVD component), saturation curves, role of the substrate, pretreatment and reactor conditioning, supercycles; recommendations for describing processes.
- **R4**: Recent open-access review focused on the chemistry of precursors and co-reactants, chemisorption saturation, the ALD window and the temperature dependence of growth per cycle.

</details>
