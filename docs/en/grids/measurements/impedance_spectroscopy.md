<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/impedance_spectroscopy.md">Français</a> · <a href="../../../es/grids/measurements/impedance_spectroscopy.md">Español</a></p>

# Impedance spectroscopy of a solid between two contacts (solid electrolytes, ceramics, dielectrics)

`impedance_spectroscopy` · [Back to the measurement grids](README.md)

> Separates the conduction of grains, grain boundaries and electrodes of a solid using an alternating current.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 3 recommended |
| **Sources** | 2, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Irvine J. T. S., Sinclair D. C., West A. R., Electroceramics: characterization by impedance spectroscopy, Advanced Materials 2 (1990) 132–138. | seminal article | [DOI](https://doi.org/10.1002/adma.19900020304) | not yet |
| R2 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | review | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | not yet |

## Explanation

A small sinusoidal voltage (or current) of variable frequency is applied to a pellet or film placed between two electrodes and the complex impedance Z(ω) is measured. The contributions of the grain bulk, grain boundaries and electrode-sample interfaces separate by their time constants (typical capacitances of the order of pF, nF and µF) and are fitted with an equivalent circuit. The conductivity is calculated from the resistances and the geometry; its change with temperature gives the activation energy (Arrhenius law). Validity relies on linearity, stationarity and a well-known geometry.

**What the grid covers.** Included: impedance of solid electrolyte pellets (Li+, Na+, O2−, H+), of electronic and dielectric ceramics, of films between electrodes, as a function of temperature and atmosphere; low-frequency permittivity measurements. Excluded: impedance of an electrode in a liquid electrolyte (Rs, Rct: electrochemistry), microwave permittivity (microwave_vna), four-point DC resistivity (electrical_measurement).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Ionic conductivity (bulk, grain boundaries, total)** `conductivity` | S/cm | σ = L/(R·A) with the resistance of the relevant contribution taken from the fit and the geometric factor; the "specific" grain boundary conductivity requires a microstructure model (brick-layer). | R1 |
| **Bulk, grain boundary and interface resistances** `impedance_resistance` | Ω | Diameters of the arcs of the Nyquist plot or resistances of the fitted equivalent circuit. | R1, R2 |
| **Activation energy of conduction** `activation_energy` | eV | Slope of ln(σT) (or ln σ) against 1/T (Arrhenius law) over a range without phase transition. | R1 |
| **Relative permittivity and dielectric losses** `dielectric` |  | ε′ = C·L/(ε0·A) derived from the fitted capacitance or from the imaginary part of the admittance; tan δ = ε″/ε′ at a given frequency. | R1 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Frequency range swept and number of points per decade**<br/>`frequency_range` | Hz | acquisition | The range decides which contributions are visible: the bulk semicircle of a good ionic conductor may lie beyond 1 MHz at room temperature, and the response of blocking electrodes appears only at low frequencies. Stated in all 3 v2 measurements. | R1, R2 |
| **Amplitude of the alternating signal**<br/>`ac_amplitude` | mV | acquisition | The analysis assumes a linear response: the amplitude must be small enough to remain linear (typically 10 to 100 mV on a pellet) but large enough for a good signal-to-noise ratio on a resistive sample. Lazanas and Prodromidis recall that linearity should be checked. Missing in 1 of 3 v2 measurements. | R2 |
| **Contact electrodes: nature (Au, Pt, sputtered or paste Ag, Li), deposition, annealing, clamping pressure**<br/>`electrode_contacts` |  | sample | Blocking electrodes (Au, Pt) make an interfacial capacitance appear at low frequencies; non-blocking electrodes (Li on a Li+ conductor) give an interface resistance. A poorly adhering contact adds a spurious arc that can be mistaken for grain boundaries. Stated in all 3 v2 measurements. | R1 |
| **Preparation of the pellet or film: pressing (pressure, duration), sintering, relative density, polishing**<br/>`sample_preparation` |  | sample | The total conductivity of a solid electrolyte depends strongly on relative density and microstructure (porosity, grain boundaries): a simply cold-pressed pellet and a pellet sintered to 95% do not give the same conductivity. The relative density must accompany any conductivity. Stated in all 3 v2 measurements. | R1 |
| **Thickness and electrode area used for the geometric factor L/A**<br/>`thickness_used` | mm ; cm² | data processing | σ = L/(R·A): an error on the thickness or on the electrode area (often smaller than the face of the pellet) carries over directly to the conductivity. | R1 |
| **Measurement temperatures, stabilization time and direction of the program (heating or cooling)**<br/>`measurement_temperature` | °C | acquisition | Ionic conductivity varies by several orders of magnitude with temperature; each point must be stabilized, and a hysteresis between heating and cooling reveals a phase transition or solvent loss. Stated in all 3 v2 measurements. | R1 |
| **Measurement atmosphere (dry air, argon, glove box, controlled humidity)**<br/>`atmosphere` |  | acquisition | Sulfide electrolytes hydrolyze in air, proton conductors depend on humidity, mixed-conducting oxides on oxygen pressure; the measured conductivity is meaningful only in the declared atmosphere. Seen off-grid in 1 v2 measurement. | R1 |
| **Fitted equivalent circuit (series R‖CPE…), software and arc assignment**<br/>`fitting`<br/>*only if: fitted equivalent circuit* |  | data processing | Several circuits fit the same spectrum equally well; assigning an arc to the bulk or grain boundaries is justified by the order of magnitude of its capacitance (pF for the bulk, nF for boundaries, µF for the electrode, Irvine et al.). The circuit and fitted capacitances must be published with the resistances. Seen off-grid in 2 v2 measurements. | R1, R2 |

### Recommended (3)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Impedance analyzer and corrections (open circuit, short circuit, cables, cell)**<br/>`instrument_correction` |  | calibration | At high frequencies, cable inductance and the stray capacitance of the cell distort the spectrum; open-circuit and short-circuit corrections are needed to separate a bulk semicircle beyond 1 MHz. | R2 |
| **Spectrum validation (Kramers-Kronig transform, repeatability, stationarity)**<br/>`data_validation` |  | data processing | A sample that changes during the sweep (reaction with the electrode, water uptake) gives a non-causal spectrum; the Kramers-Kronig test detects these drifts before any fitting. | R2 |
| **Superimposed DC bias**<br/>`dc_bias` | V | acquisition | On a junction or semiconductor, a DC bias changes the space-charge capacitances and resistances; on an electrolyte pellet, one normally measures at zero bias, which should be stated. | R2 |

<details>
<summary>What each source contributes (2)</summary>

- **R1**: Reference paper on ceramic impedance: separation of the bulk, grain boundary and electrode contributions by their capacitances (orders of magnitude pF, nF, µF) and characteristic frequencies.
- **R2**: Comprehensive tutorial: linearity and signal amplitude, stationarity, validation of spectra (Kramers-Kronig), equivalent circuits and constant phase elements, examples in energy and sensors.

</details>
