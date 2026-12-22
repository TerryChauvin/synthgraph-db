<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/EPR.md">Français</a> · <a href="../../../es/grids/measurements/EPR.md">Español</a></p>

# Continuous-wave electron paramagnetic resonance (EPR, ESR)

`EPR` · [Back to the measurement grids](README.md)

> Detects unpaired electrons: radicals, vacancies, transition-metal ions.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 10 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Weil J. A., Bolton J. R., Electron Paramagnetic Resonance: Elementary Theory and Practical Applications, 2nd edition, Wiley-Interscience, Hoboken, 2007. | reference book | [link](https://www.wiley-vch.de/en/areas-interest/natural-sciences/electron-paramagnetic-resonance-978-0-471-75496-1) | not yet |
| R2 | Stoll S., Schweiger A., EasySpin, a comprehensive software package for spectral simulation and analysis in EPR, Journal of Magnetic Resonance 178 (2006) 42–55. | seminal article | [DOI](https://doi.org/10.1016/j.jmr.2005.08.013) | not yet |
| R3 | Eaton G. R., Eaton S. S., Barr D. P., Weber R. T., Quantitative EPR, Springer, Vienne, 2010. | reference book | [DOI](https://doi.org/10.1007/978-3-211-92948-3) | not yet |
| R4 | Kon H., Recommendation for EPR/ESR nomenclature and conventions for presenting experimental data in publications (Recommendations 1989), Pure and Applied Chemistry 61 (1989) 2195–2200. | recommendation | [DOI](https://doi.org/10.1351/pac198961122195) | not yet |

## Explanation

A sample containing species with unpaired electrons (transition metal and rare-earth ions, radicals, trapped electrons, charged vacancies) is placed in a resonant cavity fed with microwaves of fixed frequency (X band near 9.4 GHz, Q near 34 GHz); the magnetic field is swept and the derivative of the absorption is recorded by phase-sensitive detection of a field modulation. The position (g factor), the hyperfine and fine structures and the line shape identify the species and its environment; the double integral, compared with a standard, gives the number of spins.

**What the grid covers.** Included: continuous-wave EPR in X and Q bands, at room or cryogenic temperature, under irradiation (photo-EPR), with radical trapping (DMPO, TEMP), spin quantification. Excluded: pulsed EPR (ESEEM, HYSCORE, DEER) and double resonance (ENDOR), to be treated as variants if they appear; NMR (NMR grid); magnetometry (magnetometry grid).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Fine-structure parameters (D, E) of a high-spin center** `epr_zfs_parameter` | MHz or cm−1 | Obtained by simulating the powder spectrum with a spin Hamiltonian including the fine-structure term (EasySpin); assumptions: spin and symmetry of the center, distribution of D and E, linewidths. The sign of D often requires a low-temperature or high-frequency measurement. | R2, R1 |
| **Oxidation or spin state of a paramagnetic ion** `oxidation_state` |  | Deduced from the presence of a characteristic signal (Cu2+ with four hyperfine lines, Fe3+ at g ≈ 4.3, Mn2+ with six lines, Ti3+ below g = 2) and from its absence for diamagnetic or EPR-silent states. Assumptions: temperature low enough to see the species, no saturation; the absence of a signal does not prove the absence of the ion. | R1 |
| **Signal assigned to oxygen vacancies or trapped electrons** `oxygen_vacancy_evidence` |  | Isotropic line near g ≈ 2.00 assigned to electrons trapped at vacancies; its relative intensity serves as an indicator of concentration. A debated assignment (carbon radicals, O2−, surface centers give similar signals): g measured with a standard, temperature and power are needed, and ideally a spin quantification. | R1, R3 |
| **g factor** `g_factor` | dimensionless |  |  |
| **Spin concentration** `spin_concentration` | spins/g |  |  |

## Settings

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Measured microwave frequency (band)**<br/>`microwave_frequency` | GHz | acquisition | The g factor is calculated as g = hν/(μB·B): without the frequency measured with a frequency counter, a resonance field does not give g. Changing band separates g effects (which scale with field) from hyperfine couplings (which do not depend on it). Given in the 2 v2 measurements. | R1, R4 |
| **Microwave power (or attenuation)**<br/>`microwave_power` | mW | acquisition | The signal grows as the square root of power as long as the species is not saturated; beyond that, it levels off and then broadens, and slowly relaxing species (radicals, electrons trapped at low temperature) disappear relative to the others. A quantification or an intensity comparison requires a power below saturation, checked by a saturation curve (Eaton et al.). Given in 2 v2 measurements (off-grid). | R3, R4 |
| **Field modulation amplitude**<br/>`modulation_amplitude` | G or mT | acquisition | A modulation amplitude too large relative to the linewidth distorts and broadens the line and wipes out hyperfine structure; too small an amplitude reduces the signal. Intensity varies with amplitude, so two spectra can only be compared at equal amplitude. The IUPAC recommendation asks for it to be reported; given in 2 v2 measurements (off-grid). | R3, R4 |
| **Measurement temperature (and control mode)**<br/>`measurement_temperature` | K | acquisition | The intensity of a paramagnet varies as 1/T (Curie law); many ions (Co2+, Ti3+, Fe2+…) relax so fast that they are only visible at 4–77 K; saturation also depends on temperature. A spectrum at room temperature and one at 77 K do not compare the same species. Given in the 2 v2 measurements. | R1, R4 |
| **Field and g standard (DPPH, Mn2+ in MgO, gaussmeter)**<br/>`calibration_reference` |  | calibration | The field displayed by the electromagnet is not accurate to better than a few gauss without calibration; vacancy or trapped-electron signals near g = 2.00 differ by a few thousandths, on the order of the setting error. The IUPAC recommendation asks for the method of measuring g and its uncertainty. | R4, R1 |

### Recommended (10)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrometer and cavity (resonator type, quality factor)**<br/>`instrument_model` |  | instrument | The resonator (rectangular, cylindrical, dual cavity) determines the distribution of the microwave field B1 and of the modulation field in the sample, and hence the intensity per spin: Eaton et al. consider it a major factor in quantification. Kon's IUPAC recommendation asks for the resonator type to be specified. | R3, R4 |
| **Modulation frequency**<br/>`modulation_frequency` | kHz | acquisition | 100 kHz is customary; for very narrow lines, the modulation frequency adds sidebands and broadens the line. It also enters the detector response, and therefore quantification. | R3 |
| **Swept field range (center and width)**<br/>`field_range` | G or mT | acquisition | High-spin species (Fe3+ at g ≈ 4.3, Mn2+ with its forbidden transitions, centers with fine structure) extend over thousands of gauss; a narrow sweep centered on g ≈ 2 does not see them and does not allow their absence to be concluded. Double integration requires baselines on each side of the signal. Given in 2 v2 measurements (off-grid). | R1, R3 |
| **Time constant, conversion time and number of scans**<br/>`signal_time_constant` | ms | acquisition | A time constant too long relative to the time taken to sweep a line shifts and distorts it; filtering is one of the items the IUPAC recommendation asks to be reported. The number of scans sets the noise, and hence the detection limit for minority species. | R4, R3 |
| **Spin concentration standard (nature, amount, same geometry and same settings)**<br/>`spin_quantification_standard` | spins | calibration | The number of spins is deduced from the ratio of the double integrals of the sample and of a standard measured in the same tube, at the same position and with the same settings; Eaton et al. detail the choice of standard, the position in the cavity and the spin and temperature corrections. Essential when a concentration of spins or vacancies is given. | R3 |
| **Preparation (mass, height in the tube, dilution, frozen solvent, degassing)**<br/>`sample_preparation` |  | sample | The mass and height of sample in the cavity determine the intensity, and a conductive powder or a polar solvent (water) absorbs microwaves and lowers the quality factor. To compare intensities between samples, the mass is needed; it is rarely given. | R3, R4 |
| **Tube or cell (quartz, diameter, flat cell for aqueous solutions)**<br/>`sample_container` |  | sample | An ordinary glass tube gives a signal of its own; too wide a tube filled with water destroys the cavity resonance. The diameter also sets the active volume, and hence sensitivity and quantification. | R3 |
| **In situ irradiation (source, wavelength, power, duration) for photo-EPR**<br/>`in_situ_irradiation`<br/>*only if: EPR under irradiation (photo-EPR)* |  | acquisition | In photocatalysis, trapped-electron (Ti3+) or hole signals appear under irradiation and decay when it stops: their intensity depends on the source, power and irradiation time before measurement. Without these settings, the effect of doping on charge separation cannot be compared. | R1 |
| **Spin trap (DMPO, TEMP, BMPO): concentration, solvent, time before measurement**<br/>`spin_trap` | mmol/L | sample | DMPO–OH or DMPO–OOH adducts serve to identify active species; their signal depends on the trap concentration, the solvent (water or methanol for superoxide), the irradiation time and the stability of the adduct. A DMPO–OH signal can also come from the decomposition of other adducts. Essential for any conclusion about the radicals formed. | R1 |
| **Spectrum simulation or fitting (spin Hamiltonian, software, fitted parameters)**<br/>`fitting` |  | data processing | The g values, hyperfine couplings and fine-structure parameters (D, E) of a powder cannot be read directly from the derivative: they come from a simulation, today often with EasySpin. The model (spin, isotopes, linewidths, parameter distribution) must be given for the values to be reproduced. | R2, R1 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Reference manual: g factor, hyperfine couplings, fine structure, effects of temperature and relaxation, applications in chemistry. Background for the whole grid.
- **R2**: Software for simulating EPR spectra in solution and in the solid state, used to extract g, A, D and E from powder spectra.
- **R3**: Book on quantification: choice of standard, resonator (Q, B1, modulation field), power saturation, sample position, acquisition settings.
- **R4**: IUPAC recommendation on the terminology and data to be given in an EPR publication: matrix and concentration, temperature and its control, resonator, frequency, power and saturation, modulation, method of measuring g and uncertainty, filtering.

</details>
