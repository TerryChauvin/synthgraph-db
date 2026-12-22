<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/thermal_analysis.md">Français</a> · <a href="../../../es/grids/measurements/thermal_analysis.md">Español</a></p>

# Thermal analysis (TGA, DTA, DSC)

`thermal_analysis` · [Back to the measurement grids](README.md)

> Follows mass and heat exchanges during heating (TGA, DTA, DSC).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 3 essential, 10 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Vyazovkin S., Chrissafis K., Di Lorenzo M. L., Koga N., Pijolat M., Roduit B., Sbirrazzuoli N., Suñol J. J., ICTAC Kinetics Committee recommendations for collecting experimental thermal analysis data for kinetic computations, Thermochimica Acta 590 (2014). | recommendation | [DOI](https://doi.org/10.1016/j.tca.2014.05.036) | not yet |
| R2 | ISO 11358-1:2022, Plastics — Thermogravimetry (TG) of polymers — Part 1: General principles, ISO/TC 61/SC 5, 2022. | standard | [link](https://www.iso.org/standard/79999.html) | not yet |
| R3 | ASTM E1131-25, Standard Test Method for Compositional Analysis by Thermogravimetry, ASTM International, 2025. | standard | [DOI](https://doi.org/10.1520/E1131-25) | not yet |
| R4 | Vyazovkin S. et al., ICTAC Kinetics Committee recommendations for performing kinetic computations on thermal analysis data, Thermochimica Acta (2011). | recommendation | no link | not yet |

## Explanation

TGA records the mass of a sample during a temperature program under a controlled atmosphere; the derivative (DTG) separates the mass loss steps (water, solvent, ligand, decomposition, carbon combustion). Differential thermal analysis (DTA) and differential scanning calorimetry (DSC), often measured simultaneously, detect thermal effects without mass loss (melting, glass transition, crystallization, phase transition). Coupling to a mass or infrared spectrometer identifies the evolved gases. Characteristic temperatures depend on heating rate, mass, crucible and gas.

**What the grid covers.** Included: TGA alone or coupled (TGA-DTA, TGA-DSC, TGA-MS, TGA-IR), DSC alone, isothermal measurements, compositional analysis (organic loading, carbon content, ash) and decomposition kinetics. Excluded: the synthesis calcination itself (thermal_treatment); TPR and TPD (TPD_TPR), which follow a consumed or desorbed gas rather than a mass; temperature-dependent diffraction (XRD).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Mass loss per step and final residue** `mass_loss_residue` | % | Mass difference between two plateaus of the TGA curve (limits read on the DTG), relative to the declared basis; the residue is the final mass, assumed to be the oxide or metal stable in the atmosphere used. | R3, R2 |
| **Decomposition or thermal stability temperature** `decomposition_temperature` | °C | Onset, DTG maximum or T at x% loss according to the declared definition, at a given heating rate. | R1 |
| **Melting, crystallization or glass transition temperature (DSC/DTA)** `melting_glass_transition` | °C | Endothermic (melting) or exothermic (crystallization) peak or baseline step (glass transition, midpoint or onset) on the DSC/DTA signal, at a given rate. | R1, R2 |
| **Solid-solid phase transition temperature** `phase_transition_temperature` | °C | DSC/DTA peak or shoulder without associated mass loss; reversibility is checked on cooling. | R1 |
| **Content of loaded or grafted molecule deduced from mass loss** `bioactive_loading` | wt% | Loss attributed to the molecule (declared temperature limits) minus the loss of the support alone measured under the same conditions, converted into mg/g or mmol/g. | R3 |
| **Activation energy of decomposition** `activation_energy` | kJ/mol | Isoconversional methods (Friedman, Ozawa-Flynn-Wall, Kissinger-Akahira-Sunose) over several heating rates, as a function of conversion. | R4 |

## Settings

### Essential (3)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Purge gas (N2, Ar, air, O2) and gas changes during the program**<br/>`atmosphere` |  | acquisition | Under inert gas, an organic ligand pyrolyzes leaving carbon; under air, it burns and the total loss is larger; a reducible oxide may lose oxygen under inert gas. The ASTM E1131 method even bases compositional analysis on an inert → oxidizing switch. Missing in 4 of 14 v2 measurements. | R1, R3 |
| **Heating rate (and isothermal dwells)**<br/>`heating_rate` | °C/min | acquisition | The higher the rate, the more the steps shift to higher temperatures (often by several tens of degrees between 2 and 20 °C/min) and overlap; a decomposition temperature is comparable only at equal rate. A kinetic study requires several rates (isoconversional methods). Stated in 12 of 14 v2 measurements. | R1, R4 |
| **Temperature range (start, end) of the program**<br/>`temperature_range` | °C | acquisition | The end of the program decides whether decomposition is complete and whether the residue is the final oxide; a program stopped at 600 °C may leave carbonates or carbon. Stated in 12 of 14 v2 measurements. | R3, R2 |

### Recommended (10)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Purge gas flow rate**<br/>`carrier_gas_flow` | mL/min | acquisition | The flow sweeps away decomposition products: too low, it leaves a partial pressure of evolved gases (H2O, CO2) that shifts reversible steps to higher temperatures; it also changes the apparent buoyancy. The ICTAC recommendations list it among the conditions to be set and declared. | R1, R2 |
| **Initial sample mass**<br/>`sample_mass` | mg | sample | A large mass creates temperature gradients and retains evolved gases, which broadens and shifts the steps; too small a mass makes a small loss (grafting ratio of a few %) imprecise. The ICTAC recommendations advise small masses and checking the absence of a mass effect. | R1 |
| **Crucible (alumina, platinum, aluminum; open, lidded, pierced)**<br/>`sample_container` |  | instrument | A lidded or pierced crucible retains gases and changes the steps; platinum catalyzes the oxidation of some compounds and alloys with reduced metals; aluminum does not go beyond ≈ 600 °C. The crucible is one of the conditions that change the observed kinetics. | R1 |
| **Sample preparation and condition (prior drying, grinding, powder or film, storage)**<br/>`sample_preparation` |  | sample | Water adsorbed during storage gives a first loss (25–150 °C) that changes the percentage of the following steps if referred to the initial mass; particle size modifies gas diffusion. Seen off-grid in 3 v2 measurements. | R1, R2 |
| **Instrument (TGA alone or simultaneous TGA-DSC/DTA, MS or IR coupling)**<br/>`instrument_model` |  | instrument | A simultaneous instrument links each mass loss to a thermal effect (endothermic or exothermic), which distinguishes dehydration, decomposition and combustion; MS/IR coupling identifies the gases. The instrument tells which quantities can be expected. | R1 |
| **Temperature (melting points, Curie points) and mass calibration**<br/>`calibration` |  | calibration | The temperature measured by the thermocouple differs from that of the sample; calibration with reference metals or Curie points corrects this offset, which depends on flow rate and heating rate. ISO 11358 describes these calibrations. | R2, R1 |
| **Baseline correction (empty crucible under the same conditions)**<br/>`blank_reference` |  | calibration | Gas buoyancy varies with temperature and gives an apparent mass gain of a few tenths of mg; a blank under the same conditions is subtracted. Without it, a low grafting ratio or loading is poorly measured. | R2 |
| **Calculation basis of the percentages (initial mass, dry mass at 150 °C, residue)**<br/>`mass_loss_reference_basis` |  | data processing | An organic content or grafting ratio calculated on the initial mass or on the dry mass differs by the share of physisorbed water; the choice must be stated to convert the loss into mmol/g of ligand. | R3 |
| **Definition of the characteristic temperature (onset, DTG peak, T5%, T10%)**<br/>`characteristic_temperature_definition` |  | data processing | The "decomposition temperature" may be the onset temperature (intersection of tangents), the DTG maximum or the temperature at 5 or 10% loss; these definitions differ by tens of degrees. Without the definition, the thermal stability of two materials cannot be compared. | R1, R2 |
| **Kinetic analysis method (Kissinger, Friedman, Ozawa-Flynn-Wall, model fitting) and rates used**<br/>`kinetic_method` |  | data processing | An activation energy derived from a single curve by model fitting is unreliable; ICTAC recommends isoconversional methods over at least three heating rates. The method and rates condition the published value. | R4, R1 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: ICTAC recommendations: sample mass, particle shape, crucible type, nature and flow of the gas and heating rate change the TGA/DSC curve; they must be chosen and declared. Background reference of the TGA grid.
- **R2**: General conditions of thermogravimetric analysis (temperature and mass calibration, gas, heating rate, sample form); written for polymers but transferable.
- **R3**: Compositional analysis by TGA with a switch from inert to reactive gas: volatile matter, combustible material (carbon), ash; illustrates why the atmosphere and the moment of the gas change define the result.
- **R4**: ICTAC recommendations on computation: isoconversional methods at several heating rates rather than a fit on a single curve; seen cited in the 2014 recommendations.

</details>
