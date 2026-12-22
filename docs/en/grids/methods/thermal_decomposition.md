<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/thermal_decomposition.md">Français</a> · <a href="../../../es/grids/methods/thermal_decomposition.md">Español</a></p>

# Thermal decomposition of precursors (in hot solution or in the solid state)

`thermal_decomposition` · [Back to method grids](README.md)

> A molecular precursor decomposes on heating and forms the material, in solution or in the solid state.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 6 recommended |
| **Sources** | 12, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Park J., Joo J., Kwon S. G., Jang Y., Hyeon T., Synthesis of monodisperse spherical nanocrystals, Angewandte Chemie International Edition 46, 4630–4660, 2007. | review | [DOI](https://doi.org/10.1002/anie.200603148) | not yet |
| R2 | Kwon S. G., Piao Y., Park J., Angappane S., Jo Y., Hwang N.-M., Park J.-G., Hyeon T., Kinetics of monodisperse iron oxide nanocrystal formation by « heating-up » process, Journal of the American Chemical Society 129, 12571–12584, 2007. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ja074633q) | not yet |
| R3 | Hufschmid R., Arami H., Ferguson R. M., Gonzales M., Teeman E., Brush L. N., Browning N. D., Krishnan K. M., Synthesis of phase-pure and monodisperse iron oxide nanoparticles by thermal decomposition, Nanoscale 7, 11142–11154, 2015. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/c5nr01651g) | not yet |
| R4 | Wang D., Ma Q., Yang P., Synthesis of Fe3O4 nanoparticles with tunable and uniform size through simple thermal decomposition, Journal of Nanoscience and Nanotechnology 12, 6432–6438, 2012. | article on the effect of a parameter | [DOI](https://doi.org/10.1166/jnn.2012.6439) | not yet |
| R5 | Vyazovkin S., Chrissafis K., Koga N. et al., ICTAC Kinetics Committee recommendations for collecting experimental thermal analysis data for kinetic computations, Thermochimica Acta, 2014 (full author list not recorded). | recommendation | [link](http://hsta.gr/wp-content/uploads/2018/09/ICTAC_I.pdf) | not yet |
| R6 | Guo L., Arafune H., Teramae N., Synthesis of Mesoporous Metal Oxide by the Thermal Decomposition of Oxalate Precursor, Langmuir, 2013. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la400323f) | not yet |
| R7 | Barakat A., Al-Noaimi M., Suleiman M., Aldwayyan A. S., Hammouti B., Ben Hadda T., Haddad S. F., Boshaala A., Warad I., One Step Synthesis of NiO Nanoparticles via Solid-State Thermal Decomposition at Low-Temperature of Novel Aqua(2,9-dimethyl-1,10-phenanthroline)NiCl2 Complex, International Journal of Molecular Sciences 14, 2013. | article on the effect of a parameter | [link](https://www.mdpi.com/1422-0067/14/12/23941) | not yet |
| R8 | Itoh M., Kakuta T., Nagaoka M., Koyama Y., Sakamoto M., Kawasaki S., Umeda N., Kurihara M., Direct transformation into silver nanoparticles via thermal decomposition of oxalate-bridging silver oleylamine complexes, Journal of Nanoscience and Nanotechnology 9, 6655–6660, 2009. | article on the effect of a parameter | [DOI](https://doi.org/10.1166/jnn.2009.1324) | not yet |
| R9 | Thomas P., Dwarakanath K., Varma K. B. R., Kutty T. R. N., Nanoparticles of the giant dielectric material, CaCu3Ti4O12 from a precursor route, Journal of Physics and Chemistry of Solids 69, 2594, 2008 (prépublication arXiv:1301.4064). | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.jpcs.2008.05.022) | not yet |
| R10 | Mohamed M. A., Halawy S. A. et al., A comparative study of the thermal reactivities of some transition metal oxalates in selected atmospheres, Thermochimica Acta 429, 2005 (full author list not recorded). | article on the effect of a parameter | [link](https://www.sciencedirect.com/science/article/pii/004060319280019S) | not yet |
| R11 | Ullrich A., Rahman M. M., Azhar A., Kühn M., Albrecht M., Synthesis of iron oxide nanoparticles by decomposition of iron-oleate: influence of the heating rate on the particle size, Journal of Nanoparticle Research 24, 183, 2022. | article on the effect of a parameter | [DOI](https://doi.org/10.1007/s11051-022-05554-9) | not yet |
| R12 | Synthesis of Nanocrystalline Yttrium Oxide and Evolution of Morphology and Microstructure during Thermal Decomposition of Y2(C2O4)3·10H2O, Ceramics 6(1), 2, 2023 (auteurs non relevés). | article on the effect of a parameter | [link](https://www.mdpi.com/2571-6131/6/1/2) | not yet |

## Explanation

Formation of the material by thermal breakdown of a defined molecular precursor (carbonyl, acetylacetonate, metal carboxylate, oxalate, coordination complex, single-source precursor, MOF) that releases gases (CO, CO2, H2O, NH3, organic fragments) and leaves a metal, oxide, chalcogenide or carbide. Two regimes to distinguish: (a) in hot solution, in a high-boiling organic solvent with ligands (200–350 °C), where decomposition supplies the monomers of a colloidal nucleation; (b) in the solid state, in a furnace, crucible or boat under a chosen gas (150–900 °C), where the precursor turns into a porous pseudomorph and then crystallizes, with heterogeneous kinetics controlled by sample mass, atmosphere and heating rate.

**What the grid covers.** Included: decomposition of an isolated or in situ prepared precursor, with no other reagent than the medium (solvent and ligands in solution, gas in the solid route). In solution, the route also carries heat_up or hot_injection to describe the thermal program; the grid below repeats only what pertains to decomposition. Excluded: calcination of an already formed solid (thermal_treatment), reaction between several solids (solid_state_reaction), carbonization of an organic precursor or a MOF into carbon (pyrolysis_carbonization), self-sustained combustion of a nitrate-fuel mixture (solution_combustion), droplet pyrolysis (spray_pyrolysis), gas-phase decomposition on a substrate (chemical_vapor_deposition). Parameters marked "solution" or "solid" in their label apply only to the corresponding regime.

**Usual steps**: `mix`, then `dry`, then `grind`, then `degas`, then `heat`, then `react`, then `calcine`, then `cool`, then `add`, then `centrifuge`, then `wash`, then `collect`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Regime: in solution (hot solvent, ligands) or in the solid state**<br/>`decomposition_regime` |  | heat | The two regimes do not have the same parameters: solvent, ligands and injection in solution; mass, crucible and gas flow in the solid state. The regime decides which cells apply (applicable_if attribute). | none |
| **Decomposition regime (in hot solution or in the solid state; furnace, plate, flask)**<br/>`decomposition_mode` |  | heat | The same precursor gives very different products depending on whether it decomposes dispersed in a solvent with ligands (isolated, monodisperse nanocrystals) or in bulk in a crucible (porous aggregates of crystallites, pseudomorphs of the precursor). Articles often say "thermal decomposition" without specifying; the regime determines the whole rest of the grid. | R1, R6 |
| **Nature of the precursor (formula, ligands, hydration or solvation state, preparation method)**<br/>`precursor_identity` |  | mix | The decomposition temperature and stoichiometry depend on the ligands: oxalate decomposes releasing CO and CO2 and can reduce the metal, iron acetylacetonate or carbonyl decompose at temperatures very different from the oleate. A silver oxalate-oleylamine complex decomposes around 150 °C into silver nanoparticles without added solvent or reducing agent. Water of crystallization and included solvent change the first mass loss and the local atmosphere. | R7, R8, R2 |
| **Solid: mass of precursor treated per batch**<br/>`mass`<br/>*only if: solid-state regime* | g | calcine | A solid decomposition is heterogeneous: the heat of reaction and the gases produced create self-heating or self-cooling and a local atmosphere different from that of the furnace, all the more as the mass is large. For CaCu3Ti4O12 via the oxalate route, the amount of oxalate treated at once and the heating rate change the course of decomposition (CO back-reaction). The mass is almost never given. | R5, R9 (transposed from another field) |
| **Decomposition atmosphere (air, O2, N2, Ar, H2/Ar, vacuum; static or flowing)**<br/>`atmosphere` |  | calcine | Transition metal oxalates decompose into metal or lower oxide under inert or reducing gas, into higher oxide in air, and their decomposition temperatures change with the atmosphere. In solution, the presence of oxygen sets the phase of iron oxides (wüstite or magnetite). It is the parameter that decides the oxidation state of the product. | R10, R3 |
| **Heating rate up to the decomposition temperature**<br/>`heating_rate` | °C/min | heat | In solution, the ramp controls the onset and intensity of nucleation: for Fe(acac)3, the size goes from about 6 to 27 nm when the ramp decreases from 6.4 to 0.8 °C/min. In the solid route, a fast ramp raises the actual decomposition temperature and can cause exothermic runaway, but for mesoporous oxides from oxalates, it is mainly the temperature that sets the porosity. | R11, R6, R5 (transposed from another field) |
| **Decomposition temperature (dwell)**<br/>`temperature` | °C | calcine | In the solid route, the dwell temperature is the main factor of the mesoporous structure and crystallite size of oxides from oxalates; a temperature just above decomposition gives crystallites of a few nanometers and a high surface area, a higher temperature makes them grow and coalesce. In solution, the decomposition temperature of the complex (around 320 °C for iron oleate) sets that of nucleation. | R6, R2, R12 |
| **Duration of the decomposition dwell**<br/>`duration` | h | calcine | The duration must cover the end of decomposition (residual carbon and carbonates); beyond that, it makes crystallites grow and reduces the surface area. In solution, it controls growth and size focusing after nucleation. | R6, R3 |
| **Solution: high-boiling solvent (octadecene, dioctyl ether, oleylamine) and volume**<br/>`solvent`<br/>*only if: solution regime* |  | mix | The solvent sets the maximum temperature (reflux) and can take part in the reaction (oleylamine reduces and complexes); the solvent/ligand ratio changes the size of Fe3O4 nanoparticles obtained by decomposition of iron oleate. | R2, R4 |
| **Solution: ligands and ligand/metal ratio (oleic acid, oleylamine, diol)**<br/>`ligand_concentration` | mol/mol | mix | Excess ligand delays nucleation and increases size (Fe(CO)5 and iron oleate with excess oleic acid); it stabilizes the particles and determines their shape. Without ligand, decomposition in solution gives aggregates. | R3, R1 |
| **Solution: precursor concentration**<br/>`molar_concentration` | mol/L | mix | The complex concentration is among the conditions that strongly change the size and size distribution of Fe3O4 nanoparticles by decomposition of iron oleate; it also determines the amount of gas released per unit volume. | R4, R3 |

### Recommended (6)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Pretreatment of the solid precursor (drying, dehydration, grinding, particle size)**<br/>`precursor_hydration_state` |  | dry | In the solid route, the dehydration preceding decomposition changes the texture of the precursor and hence that of the oxide pseudomorph; grinding or a different particle size modify gas diffusion. ICTAC recommendations place sample preparation among the causes of differences between laboratories. | R5, R7 (transposed from another field) |
| **Solid: container (tall crucible or flat boat, material, lid) and bed depth**<br/>`crucible_type`<br/>*only if: solid-state regime* |  | calcine | A tall crucible confines the decomposition gases in contact with the solid whereas a flat boat with a thin layer lets them escape: for mixed oxalates, this geometry changes the reaction of CO with the intermediates and the phase obtained. A lid creates a local reducing atmosphere. | R9, R5 (transposed from another field) |
| **Solid: sweep gas flow rate**<br/>`gas_flow`<br/>*only if: solid-state regime* | mL/min | calcine | The inert gas flow rate shifts the mass loss curves of a solid decomposition, because it removes more or less quickly the product gas that otherwise accumulates in contact with the sample; ICTAC ranks it among the controlling factors with mass and heating. It is missing from almost all articles. | R5 (transposed from another field) |
| **Cooling (in the furnace, under maintained gas, quenching)**<br/>`cooling` |  | cool | A metal or low-valent oxide obtained under inert gas reoxidizes if taken out hot into air; a pyrophoric nanometric product must be passivated. Cooling under the same atmosphere is a condition of the claimed phase. | R10 |
| **Solution: degassing before decomposition (temperature, duration, vacuum or purge)**<br/>`temperature` | °C | degas | Degassing removes water and oxygen, which modify decomposition and the phase of oxides; it is all the more useful when the precursor was prepared in aqueous medium or contains residual solvent. | R3 |
| **Solution: purification (antisolvent, centrifugation, cycles)**<br/>`antisolvent` | v/v | add | Nanoparticles from decomposition in solution are recovered by adding ethanol or acetone followed by centrifugation; the conditions set the amount of residual ligand and the fraction of small particles kept. | R3 |

## Results to record on the product

- Observed mass loss and comparison with theoretical loss `mass_loss` (%)
- Yield `yield` (%)

<details>
<summary>What each source contributes (12)</summary>

- **R1**: Reference review for decomposition in solution: monodisperse nanocrystals of metals and oxides by thermal decomposition of metal-surfactant complexes. No handbook found covering both regimes.
- **R2**: In situ TG-MS and SQUID: the iron oleate complex decomposes around 320 °C into intermediates that serve as monomers; link between decomposition, burst nucleation and focusing.
- **R3**: Compares three decomposition protocols in solution (Fe(CO)5, iron oleate, iron oxyhydroxide): concentration, excess surfactant (delayed nucleation, larger particles), temperature, ramp, duration; control of phase purity.
- **R4**: Decomposition of iron oleate in octadecene/trioctylamine: duration, temperature, complex concentration and solvent ratio strongly change size and distribution.
- **R5**: ICTAC recommendations; the section on thermal decomposition of inorganic solids explains that sample mass, gaseous atmosphere (including flow rate) and heating conditions are the controlling factors of a solid decomposition, because of self-heating and accumulation of product gases. Recommendation for thermal analysis, transposed here to preparation.
- **R6**: Mesoporous oxides (γ-Fe2O3, ferrites, Co3O4, NiO) by decomposition of oxalates: study of the heating rate, duration and calcination temperature; temperature is the main factor of the mesoporous structure.
- **R7**: Example of solid decomposition of a defined coordination complex (characterized by single-crystal diffraction and TG/DTA) at 400 °C in air to obtain NiO; illustrates the importance of describing the precursor and its thermal analysis.
- **R8**: Silver oxalate-oleylamine complex decomposed around 150 °C without added solvent or reducing agent: oxalate is the two-electron reductant, yield above 80%; shows the role of the ligand in decomposition chemistry.
- **R9**: Decomposition of a complex oxalate: the course of decomposition (CO back-reaction) depends on container geometry (tall crucible versus flat boat), on the amount of oxalate treated and on the heating rate.
- **R10**: Non-isothermal decomposition of Mn, Fe, Co, Ni, Cu, Zn oxalates under N2, CO2, H2 and air: stability and product (metal or oxide) depend on the atmosphere, with lower temperatures in air. Seen as an abstract among the recommended articles of a ScienceDirect page.
- **R11**: Effect of heating rate on size in iron oleate decomposition, and recall of the results on Fe(acac)3 (6.3 to 27 nm for 6.4 to 0.8 °C/min).
- **R12**: Monitoring by thermal analysis and in situ diffraction of the decomposition steps of yttrium oxalate: the pseudomorph keeps the size of the precursor grain and the pores grow in stages; the exo- or endothermic character depends on the dehydration path. Authors to be recorded from the PC.

</details>
