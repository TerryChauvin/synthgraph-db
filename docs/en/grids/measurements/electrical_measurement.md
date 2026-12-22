<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/electrical_measurement.md">Français</a> · <a href="../../../es/grids/measurements/electrical_measurement.md">Español</a></p>

# Direct-current electrical measurements: sheet resistance, resistivity, conductivity, Hall effect

`electrical_measurement` · [Back to the measurement grids](README.md)

> Measures resistivity, conductivity and the Hall effect in direct current.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 5 recommended |
| **Sources** | 3, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Smits F. M., Measurement of sheet resistivities with the four-point probe, Bell System Technical Journal 37 (1958) 711–718. | seminal article | [DOI](https://doi.org/10.1002/j.1538-7305.1958.tb03883.x) | not yet |
| R2 | van der Pauw L. J., A method of measuring specific resistivity and Hall effect of discs of arbitrary shape, Philips Research Reports 13 (1958) 1–9. | seminal article | no link | not yet |
| R3 | Naftaly M. et al., Sheet resistance measurements of conductive thin films: a comparison of techniques, Electronics 10 (2021) 960. | article on the effect of a parameter | [DOI](https://doi.org/10.3390/electronics10080960) | not yet |

## Explanation

A known current is passed through a film, a pellet or a bulk sample and a voltage is measured between contacts. The collinear four-point method and the van der Pauw method eliminate contact resistances and give the sheet resistance, converted into resistivity using the thickness; correction factors account for the finite size of the sample. Under a magnetic field, the Hall voltage gives the carrier type, concentration and mobility. The results depend on the geometry, the quality of the contacts, the thickness used, the temperature and the atmosphere.

**What the grid covers.** Included: two- or four-point measurements, van der Pauw, Hall effect, conductivity as a function of temperature, measurements on pressed pellets and films; I-V measurements on a sample without a device. Excluded: alternating-current impedance (impedance_spectroscopy), measurements in an electrochemical cell (electrochemistry), characteristics of a finished device (transistor, photodetector, cell: device_test), sheet resistance by a contactless method (microwave, terahertz), noted as an alternative by Naftaly et al.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Sheet resistance or resistivity** `resistivity` | Ω/□ ; Ω·cm | Four-point: Rs = (π/ln 2)·(V/I)·F with correction factor F; van der Pauw: exp(−πRA/Rs) + exp(−πRB/Rs) = 1; ρ = Rs·t. | R1, R2 |
| **Electrical conductivity** `conductivity` | S/cm | σ = 1/ρ; on a porous pellet, apparent conductivity not corrected for porosity unless stated. | R2 |
| **Carrier type, concentration and mobility (Hall effect)** `carrier_transport` | cm⁻³ ; cm²/(V·s) | Hall coefficient RH = VH·t/(I·B), n = 1/(e·RH) (single carrier type), mobility µ = σ·\|RH\|; the sign of RH gives the type. | R2 |
| **Activation energy of conduction** `activation_energy` | eV | Slope of ln σ against 1/T over a range without transition. | R2 |

## Settings

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Method (two-point, collinear four-point, van der Pauw, Hall bar, contactless measurement)**<br/>`probe_configuration` |  | acquisition | The two-point measurement includes contact and lead resistances, which may dominate for a conductive sample; four-contact methods eliminate them. The method also sets the applicable correction factors. Stated in the v2 measurement. | R1, R2, R3 |
| **Sample geometry (shape, lateral dimensions) and contact positions**<br/>`specimen_geometry` | mm | sample | The sheet resistance of a finite sample is calculated with a correction factor that depends on the ratio of probe spacing to sample dimensions (Smits); the van der Pauw method requires small contacts, at the periphery, on a sample without holes. | R1, R2 |
| **Thickness used to convert sheet resistance into resistivity, and its measurement method (profilometer, SEM cross-section, micrometer)**<br/>`thickness_used` | nm | data processing | ρ = Rs·t: a poorly measured thickness (film roughness, porosity) carries over entirely to the conductivity; on a pressed pellet, porosity lowers the apparent conductivity. Stated in the v2 measurement. | R2, R3 |
| **Contacts: nature (Au, Ag, In, silver paste), deposition, ohmic character verified (linear I-V)**<br/>`electrode_contacts` |  | sample | A rectifying contact (Schottky barrier) makes the voltage non-proportional to the current and distorts the resistivity, especially on lightly doped semiconductors; I-V linearity is checked in both current directions before measuring. | R2 |
| **Measurement temperature (and program if σ(T))**<br/>`measurement_temperature` | K | acquisition | The conductivity of a semiconductor or ionic conductor depends exponentially on temperature; that of a metal varies linearly. A value without a temperature cannot be compared. Stated in the v2 measurement. | R2 |
| **Hall effect: applied magnetic field and field reversal**<br/>`magnetic_field`<br/>*only if: Hall effect measurement* | T | acquisition | The Hall voltage is proportional to the field; reversing the field and current eliminates the contact misalignment voltage. Without the field, concentration and mobility cannot be calculated. | R2 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Probe spacing and tip radius**<br/>`probe_spacing` | mm | instrument | The relation ρs = (π/ln 2)·V/I holds only for an infinite thin film; as soon as the thickness or size of the sample is not large compared with the spacing, a correction factor based on that spacing is needed. | R1 |
| **Injected current (or applied voltage) and polarity reversal**<br/>`source_current` | A | acquisition | Too high a current heats the sample and changes its resistance; polarity reversal eliminates thermoelectric voltages. The current also conditions the signal-to-noise ratio for very resistive samples. | R1 |
| **Correction factors applied (finite size, thickness, position) and their source**<br/>`geometric_correction_factor` |  | data processing | Smits tabulated the factors for rectangular and circular samples; omitting them may overestimate the sheet resistance by several tens of percent on a small sample. The one applied must be stated. | R1 |
| **Measurement atmosphere and humidity (air, vacuum, inert gas)**<br/>`atmosphere` |  | acquisition | Semiconducting oxides, conducting polymers and carbon materials exchange oxygen or water with air, which changes their surface conductivity; this is the very principle of gas sensors. | R3 |
| **Preparation: pressing a pellet (pressure, relative density), film (substrate, annealing), cleaning**<br/>`sample_preparation` |  | sample | The conductivity of a pressed powder pellet is dominated by grain-to-grain contacts and increases with pressing pressure; that of a film depends on the substrate and annealing. This information is needed to compare values. | R3 |

<details>
<summary>What each source contributes (3)</summary>

- **R1**: Geometric correction factors of the four-point probe for rectangular and circular samples of finite size.
- **R2**: Van der Pauw method: resistivity and Hall effect of a flat sample of arbitrary shape from two resistances, provided the thickness is uniform and small compared with the lateral dimensions and the contacts are small and at the periphery.
- **R3**: Compares four-point probe, microwave resonator and terahertz spectroscopy on the same thin films: the sheet resistances agree when each method is properly applied.

</details>
