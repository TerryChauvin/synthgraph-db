<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/microwave_vna.md">Français</a> · <a href="../../../es/grids/measurements/microwave_vna.md">Español</a></p>

# Microwave measurement with a vector network analyzer: permittivity, permeability and reflection loss of absorbers

`microwave_vna` · [Back to the measurement grids](README.md)

> Measures the response of a material to microwaves, for example for wave absorbers.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 2 recommended |
| **Sources** | 2, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Nicolson A. M., Ross G. F., Measurement of the intrinsic properties of materials by time-domain techniques, IEEE Transactions on Instrumentation and Measurement 19 (1970) 377–382. | seminal article | [DOI](https://doi.org/10.1109/TIM.1970.4313932) | not yet |
| R2 | ASTM D7449/D7449M-22a, Standard Test Method for Measuring Relative Complex Permittivity and Relative Magnetic Permeability of Solid Materials at Microwave Frequencies Using Coaxial Air Line, ASTM International, 2022. | standard | [link](https://webstore.ansi.org/standards/astm/astmd7449d7449m22a) | not yet |

## Explanation

A sample (most often the powder dispersed in a paraffin matrix, pressed into a coaxial toroid or a waveguide plate) is placed in a transmission line connected to a vector network analyzer; the S parameters (reflection S11, transmission S21) are measured over a frequency range, typically 2–18 GHz. An algorithm (Nicolson-Ross-Weir or iterative) extracts the complex permittivity and permeability. The reflection loss of a metal-backed layer is then calculated by transmission line theory for chosen thicknesses: it is a property of a layer of given thickness and filler loading, not an intrinsic property of the powder.

**What the grid covers.** Included: coaxial line, rectangular waveguide, free space, open-ended coaxial probe, calculation of reflection loss, absorption bandwidth and matching thickness, shielding measurements (shielding effectiveness from S21). Excluded: low-frequency permittivity by impedance (impedance_spectroscopy), static magnetic measurements (magnetometry).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Complex permittivity (ε′, ε″) and permeability (µ′, µ″), loss tangents, attenuation constant** `electromagnetic_parameter` |  | Extracted from the S parameters by the declared algorithm; tan δε = ε″/ε′, tan δµ = µ″/µ′; α calculated from ε and µ. | R1, R2 |
| **Minimum reflection loss and its frequency** `microwave_reflection_loss` | dB | Minimum of RL(f, d) calculated by the transmission line for a metal-backed layer; state the thickness and filler loading. | R1 |
| **Effective absorption bandwidth (RL < −10 dB)** `microwave_absorption_bandwidth` | GHz | Width of the frequency range where RL stays below the threshold, at a given thickness; limited by the measured range. | R1 |
| **Matching thickness** `microwave_matching_thickness` | mm | Simulated thickness that gives the minimum RL at a given frequency (impedance matching or quarter-wave condition). | R1 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Frequency range and number of points**<br/>`frequency_range` | GHz | acquisition | The published quantities (absorption bandwidth, minimum reflection loss) exist only within the measured range; a coaxial line covers ≈ 1 to more than 20 GHz depending on its dimensions, a waveguide a single band (X: 8.2–12.4 GHz). Stated in both v2 measurements. | R2, R1 |
| **Powder filler loading in the matrix (wt%) and nature of the matrix (paraffin, epoxy resin)**<br/>`filler_loading`<br/>*only if: material dispersed in a matrix* | wt% | sample | The effective permittivity and permeability depend on the powder fraction and on percolation of conductive particles; the same material gives very different reflection losses at 10, 30 or 50 wt%. This is the cell that most conditions comparison between papers. | R2 |
| **Specimen preparation (mixing, paraffin melting, pressing, machining, defects)**<br/>`sample_preparation` |  | sample | An air gap between the specimen and the line conductors or an inhomogeneous specimen strongly distort the extracted permittivity; ASTM D7449 treats specimen installation as a major source of error. Stated in both v2 measurements. | R2 |
| **Specimen geometry (toroid: inner and outer diameters, for example 3.04/7.00 mm; thickness) **<br/>`specimen_geometry` | mm | sample | The dimensions must match the line; the specimen thickness sets the low-frequency limit (minimum phase shift) and the appearance of half-wavelength resonances that make NRW extraction unstable. Stated in both v2 measurements. | R2, R1 |
| **Measurement setup (coaxial line, waveguide, free space) and analyzer**<br/>`test_fixture` |  | instrument | The coaxial line is preferred for a broadband measurement on a small sample (ASTM D7449); the waveguide requires larger plates and one band per guide; free space measures whole panels. The setup conditions the systematic errors. | R2 |
| **Calibration of the analyzer and reference planes (SOLT, TRL), de-embedding**<br/>`calibration` |  | calibration | The S parameters must be referred to the faces of the specimen; a reference plane error translates into a phase error and hence a permittivity error. The calibration procedure must be declared. | R2 |
| **Extraction algorithm for ε and µ (Nicolson-Ross-Weir, NIST iterative, assumption µ = 1)**<br/>`permittivity_extraction_algorithm` |  | data processing | The NRW algorithm gives ε and µ simultaneously but becomes unstable at frequencies where the specimen is a multiple of half a wavelength; iterative methods that assume µ = 1 are not suitable for magnetic absorbers. The choice explains artificial peaks in permittivity curves. | R1, R2 |
| **Reflection loss calculation model (transmission line, metal-backed layer) and simulated thicknesses**<br/>`reflection_loss_model`<br/>*only if: reflection loss reported* | mm | data processing | RL = 20 log\|(Zin − Z0)/(Zin + Z0)\| with Zin = Z0 √(µr/εr) tanh(j 2πfd √(µr εr)/c): the result depends on the chosen thickness d and assumes a homogeneous layer on a metal plate at normal incidence. RL is therefore a property of that layer (thickness, filler loading), not of the powder; the simulated thicknesses and their step must be given. | R1 |

### Recommended (2)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Measurement temperature**<br/>`measurement_temperature` | °C | acquisition | The permittivity of polymer matrices and magnetic materials varies with temperature; paraffin softens around 50 °C. Measurements are normally at room temperature, which should be declared. | R2 |
| **Number of specimens measured**<br/>`replicates` |  | acquisition | The scatter between specimens of the same mixture (homogeneity, installation) is often larger than the differences between similar materials; a single specimen does not allow a difference of a few dB to be interpreted. | R2 |

<details>
<summary>What each source contributes (2)</summary>

- **R1**: Origin of the Nicolson-Ross(-Weir) method: complex permittivity and permeability derived from the reflection and transmission parameters (S11, S21) of a sample placed in a TEM line.
- **R2**: Standard for coaxial line measurement (≈ 1 to more than 20 GHz depending on line and sample): upper (higher-order modes) and lower (minimum measurable phase shift) frequency limits, isotropic non-gyromagnetic materials.

</details>
