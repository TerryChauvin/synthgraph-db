<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/pyrolysis_carbonization.md">Français</a> · <a href="../../../es/grids/methods/pyrolysis_carbonization.md">Español</a></p>

# Pyrolysis and carbonization (biomass, polymers, MOFs)

`pyrolysis_carbonization` · [Back to method grids](README.md)

> An organic material (biomass, polymer, MOF) is heated without oxygen and becomes a carbon.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 9 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Antal M. J., Grønli M., The art, science, and technology of charcoal production, Industrial & Engineering Chemistry Research 42 (2003) 1619–1640. | review | [DOI](https://doi.org/10.1021/ie0207919) | not yet |
| R2 | Weber K., Quicker P., Properties of biochar, Fuel (2018). | review | [DOI](https://doi.org/10.1016/j.fuel.2017.12.054) | not yet |
| R3 | Franklin R. E., Crystallite growth in graphitizing and non-graphitizing carbons, Proceedings of the Royal Society A 209 (1951) 196–218. | seminal article | [DOI](https://doi.org/10.1098/rspa.1951.0197) | not yet |
| R4 | Nair R. R. et al., The influence of sample mass (scaling effect) on the synthesis and structure of non-graphitizing carbon (biochar) during the analytical pyrolysis of biomass, RSC Advances (2023). | article on the effect of a parameter | [DOI](https://doi.org/10.1039/D3RA01911J) | not yet |

## Explanation

An organic precursor (lignocellulosic biomass, polymer, resin, sugar, MOF or ZIF, ionic liquid) is heated under an inert or oxygen-poor atmosphere, typically between 400 and 1100 °C: it loses its heteroatoms as gases and tars, and the residue aromatizes and then organizes into disordered carbon (non-graphitizable for most biomasses and resins, graphitizable for pitches). With a MOF, one obtains an N-doped carbon containing metal nanoparticles or single atoms, or a porous carbon after evaporation of zinc or acid washing. The carbon yield, surface area, conductivity and composition depend on the precursor and the thermal program.

**What the grid covers.** Included: slow carbonization of biomass (biochar), pyrolysis of polymers and resins, carbonization of MOFs and ZIFs, carbonization of a precursor in a template (to be combined with templating), doping by co-pyrolysis (urea, melamine). Excluded or to be combined: hydrothermal carbonization belongs to hydrothermal; activation with KOH, ZnCl2, H3PO4, CO2 or steam belongs to chemical_activation (often combined); decomposition of a metal precursor into oxide in air belongs to thermal_treatment or thermal_decomposition; graphitization annealing beyond 2000 °C stays here (peak temperature). The common furnace settings are in thermal_treatment.

**Usual steps**: `wash`, then `dry`, then `grind`, then `sieve`, then `impregnate`, then `pyrolyze`, then `cool`, then `etch`.

## Parameters

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Precursor: species and part of the biomass, polymer and molar mass, MOF (identity, batch)**<br/>`precursor_identity` |  | pyrolyze | The lignin, cellulose and hemicellulose content of a biomass sets the char yield and its structure; Weber and Quicker show that biochar properties depend first on the feedstock, then on temperature. For a MOF, the metal and linker set the nitrogen content and the fate of the metal (Zn evaporates, Co or Fe remain as particles). Articles name the plant without the part used, or the MOF without referring to its synthesis route. | R2, R1 |
| **Peak carbonization temperature**<br/>`temperature` | °C | pyrolyze | This is the first-order parameter: going from 400 to 900 °C, the yield decreases, the fixed carbon content, aromaticity and conductivity increase, and the oxygen and nitrogen groups gradually disappear (pyridinic and graphitic N depending on temperature). Franklin distinguishes graphitizable and non-graphitizable carbons by their evolution beyond 1000 °C. For zinc ZIFs, the metal evaporates above about 900 °C, which opens up the porosity. The temperature should be the dwell set point and, if possible, the measured temperature. | R2, R3, R1 |
| **Heating rate**<br/>`heating_rate` | °C/min | pyrolyze | A slow ramp gives the vapors time to react with the solid (secondary reactions) and increases the char yield; a fast ramp favors tars and gases. Antal and Grønli make it one of the major levers of charcoal production. For MOFs, it affects the collapse or retention of morphology. It was missing from all five `pyrolyze` steps of the v2 audit. | R1, R2 |
| **Dwell time at peak temperature**<br/>`duration` | h | pyrolyze | At a given temperature, carbonization continues during the dwell (loss of H and O, aromatic condensation); durations range from a few minutes to several hours. For MOFs, the duration controls the amount of metal evaporated or aggregated into particles. | R2, R1 |
| **Atmosphere (N2, Ar, NH3, CO2, vacuum, limited air) and gas purity**<br/>`atmosphere` |  | pyrolyze | Nitrogen and argon are considered inert, but traces of oxygen or water partially burn the carbon at high temperature and open unwanted porosity; NH3 dopes with nitrogen and attacks the carbon; CO2 activates. The v2 audit found the atmosphere omitted in all five `pyrolyze` steps described, although it changes the nature of the product. | R1, R2 |
| **Acid post-treatment (HCl, H2SO4, HF): acid, concentration, duration, temperature**<br/>`molar_concentration` | mol/L | etch | Acid washing removes the ash of a biomass or the unprotected metal nanoparticles of a MOF-derived carbon; it frees porosity, changes the metal content (hence the active sites) and partially oxidizes the surface. HF is needed to remove silica from the ash. The acid, its concentration and the duration determine the final composition and are often summarized as "acid washed". | R2 |

### Recommended (9)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Precursor composition (moisture, ash, ultimate or proximate analysis)**<br/>`precursor_composition` | wt% | dry | Biomass minerals (K, Ca, Si) catalyze pyrolysis, modify the yield and remain in the carbon as ash that distorts the mass-specific surface area; moisture consumes heat and changes the apparent yield. Antal and Grønli, like Weber and Quicker, consider the ash content a basic datum, rarely provided in materials articles. | R1, R2 |
| **Mechanical pretreatment: particle size or sieve mesh of the precursor**<br/>`dimension` | µm | sieve | Particle size controls heat transfer and the residence time of vapors within the grain: large particles favor secondary reactions of the tars and increase the char yield. Grinding and mesh are often stated, the actual distribution rarely. | R1 |
| **Purge gas flow rate**<br/>`gas_flow` | mL/min | pyrolyze | The flow rate sets the residence time of vapors in contact with the solid: a strong sweep reduces secondary reactions and char yield; too low a flow lets air in by back-diffusion. Antal and Grønli relate pressure and vapor residence time to yield. The flow rate must be given with the tube diameter to be transferable. | R1 |
| **Reactor pressure (atmospheric, pressurized, vacuum)**<br/>`pressure` | kPa | pyrolyze | A high pressure holds the vapors in the solid and increases the char yield, a vacuum removes them and decreases it; Antal and Grønli describe this effect for charcoal production. Implicitly atmospheric in almost all articles. | R1 |
| **Precursor mass, container (boat, covered crucible) and bed height**<br/>`mass` | g | pyrolyze | Nair et al. show, in analytical pyrolysis of biomass, that the sample mass changes the mechanism and structure of the carbon obtained (notably microporosity) up to a threshold mass beyond which the effect becomes weak. A covered crucible creates a self-generated atmosphere different from that of a swept boat. An often omitted parameter, important for transferring a recipe. | R4, R1 |
| **Reactor or furnace (swept tube, muffle with covered crucible, rotary furnace, thermobalance)**<br/>`reactor_type` |  | pyrolyze | A muffle furnace without sweep gas, a swept tube and a thermobalance impose neither the same heat transfer nor the same vapor removal, hence different yields and structures for the same set point. The type of furnace is the context needed to interpret temperature and flow rate. | R1, R4 |
| **Cooling (under inert gas down to what temperature)**<br/>`cooling` |  | cool | A hot carbon exposed to air oxidizes or ignites; carbons containing reduced metals can be pyrophoric. Cooling under inert gas to room temperature preserves the surface chemistry measured afterwards. Rarely specified beyond "naturally cooled". | R1 |
| **Co-pyrolyzed doping agent (urea, melamine, thiourea, boric acid) and ratio to the precursor**<br/>`dopant_ratio` | g/g | impregnate | The amount of nitrogen or sulfur agent sets the heteroatom content and form (pyridinic, pyrrolic, graphitic) at a given temperature; it also modifies yield and porosity. The mass ratio and mixing method (grinding, impregnation) must be given. | R2 |
| **Final washing to neutrality (solvent, end criterion)**<br/>`wash_solvent` |  | wash | Residual acid or trapped salts add inert mass and electrochemically active species; the criterion (neutral filtrate pH, no chloride) guarantees a reproducible state. Often reduced to "washed with water until neutral". | R2 |

## Results to record on the product

- Carbon yield (mass of char / mass of dry precursor) `yield` (%)

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Reference review on biomass carbonization: effect of temperature, heating rate, pressure, vapor residence time, minerals and particle size on char yield and properties; definition of fixed-carbon yield.
- **R2**: Review of biochar properties as a function of feedstock and pyrolysis conditions (temperature, duration, process): composition, ash, structure, porosity. Volume and pages not recorded.
- **R3**: Founding article distinguishing graphitizable and non-graphitizable carbons by their structural evolution between 1000 and 3000 °C; justifies the dependence of structure on precursor and temperature.
- **R4**: Shows that the pyrolyzed sample mass changes the pyrolysis mechanism, the heat of reaction and the carbon structure (microporosity), with a threshold mass beyond which the effect becomes weak. Full author list not recorded.

</details>
