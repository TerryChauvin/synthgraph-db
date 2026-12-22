<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/DLS_zeta.md">Français</a> · <a href="../../../es/grids/measurements/DLS_zeta.md">Español</a></p>

# Dynamic light scattering (hydrodynamic size) and zeta potential (electrophoresis)

`DLS_zeta` · [Back to the measurement grids](README.md)

> Measures the size of particles in suspension and their surface charge.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 8 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | ISO 22412:2017, Particle size analysis — Dynamic light scattering (DLS) (replaced by ISO 22412:2025). | standard | [link](https://statnano.com/standard/iso/1532/ISO-22412-2017) | not yet |
| R2 | Delgado A. V., González-Caballero F., Hunter R. J., Koopal L. K., Lyklema J., Measurement and interpretation of electrokinetic phenomena (IUPAC Technical Report), Pure and Applied Chemistry 77 (2005) 1753–1805. | recommendation | [DOI](https://doi.org/10.1351/pac200577101753) | not yet |
| R3 | Bhattacharjee S., DLS and zeta potential – What they are and what they are not?, Journal of Controlled Release 235 (2016) 337–351. | review | [DOI](https://doi.org/10.1016/j.jconrel.2016.06.017) | not yet |
| R4 | ISO 13099-2:2025, Colloidal systems — Methods for zeta-potential determination — Part 2: Optical methods, 2nd edition, 2025. | standard | [link](https://www.iso.org/standard/86762.html) | not yet |

## Explanation

DLS measures the fluctuations of the intensity scattered by particles in Brownian motion; the autocorrelation function yields a diffusion coefficient, converted into a hydrodynamic diameter through the Stokes-Einstein relation (viscosity and temperature of the medium). The zeta potential is calculated from the electrophoretic mobility measured by electrophoretic light scattering under an electric field, using the Henry equation (Smoluchowski or Hückel approximations). Both quantities depend strongly on the medium (ionic strength, pH, dispersant) and on preparation.

**What the grid covers.** Included: DLS (PCS, QELS), cumulants analysis (Z-average, polydispersity index) and distributions, zeta potential by ELS or PALS, zeta titrations as a function of pH (isoelectric point). Excluded: static or small-angle scattering (SAXS); sizes measured on images (TEM, SEM); the point-of-zero-charge pH measured by pH drift in adsorption (adsorption_test).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Hydrodynamic diameter (Z-average or peak of a distribution)** `hydrodynamic_size` | nm | Diffusion coefficient D obtained from the autocorrelation, converted by d_H = kT/(3πηD); the Z-average is the intensity-weighted harmonic mean; includes the solvation layer and the ligands. | R1, R3 |
| **Polydispersity index (PDI)** `size_dispersity` |  | Normalized second cumulant of the cumulants analysis (PDI = µ2/Γ²); above ≈ 0.7, the distribution is too broad for DLS. | R1, R3 |
| **Zeta potential** `zeta_potential` | mV | Electrophoretic mobility µ converted by the Henry equation ζ = 3ηµ/(2ε f(κa)) with the stated approximation; depends on pH and ionic strength. | R2, R4 |
| **Electrophoretic mobility** `electrophoretic_mobility` | µm·cm/(V·s) | Directly measured quantity (particle velocity per unit field); to be reported when the conversion model is uncertain. | R4, R2 |
| **Isoelectric point (pH at which ζ = 0)** `point_of_zero_charge` |  | Interpolation of the ζ(pH) titration at constant ionic strength; distinct from the point of zero charge (acid-base titration) when specific adsorption occurs. | R2 |

## Settings

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Dispersion medium: nature, viscosity, refractive index, ionic strength (background salt)**<br/>`dispersant` |  | sample | The hydrodynamic size depends on the viscosity of the medium through Stokes-Einstein; the zeta potential depends on ionic strength (compression of the double layer) and on specifically adsorbed ions. IUPAC asks for the background electrolyte always to be given. Missing in 9 v2 measurements out of 12, which makes most zeta potentials non-comparable. | R2, R3 |
| **pH of the suspension at the time of measurement**<br/>`solution_ph` |  | sample | For an oxide, the zeta potential changes sign at the isoelectric point (often between pH 2 and 10): a value without a pH is meaningless. Aggregation, and hence the DLS size, also follows pH. Seen off-grid in 2 v2 measurements. | R2 |
| **Particle concentration in the cuvette**<br/>`mass_concentration` | mg/mL | sample | If too concentrated, the suspension scatters multiple times and particle interactions distort the apparent size (ISO 22412 treats this as a special case); if too dilute, the signal is noisy. Missing in 11 v2 measurements out of 12. | R1, R3 |
| **Reported quantity: Z-average (cumulants), intensity, volume or number distribution**<br/>`size_distribution_weighting`<br/>*only if: hydrodynamic size measured* |  | data processing | The Z-average and the polydispersity index come from the cumulants analysis and are intensity-weighted; conversion to volume or number assumes homogeneous spheres and a refractive index, and can shift the main peak by a large factor. Many papers compare a number-weighted 'DLS size' with a TEM size without saying so. | R3, R1 |
| **Mobility → zeta potential conversion model (Smoluchowski, Hückel, Henry with f(κa))**<br/>`zeta_model`<br/>*only if: zeta potential measured* |  | data processing | The zeta potential is calculated, not measured: Smoluchowski (f(κa) = 1.5) applies to particles that are large compared with the Debye length in aqueous media, Hückel (1.0) to small particles in low-conductivity media. The IUPAC report also details surface-conductivity corrections. A wrong choice changes the value by a factor of 1.5. | R2, R4 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Preparation: dispersion (ultrasound: duration, power), filtration, waiting time before measurement**<br/>`sample_preparation` |  | sample | Ultrasound breaks up agglomerates and changes the measured size; filtration removes the large aggregates and dust that dominate the scattered intensity (proportional to d⁶ in the Rayleigh regime). These steps define the dispersion state actually measured. | R3, R1 |
| **Measurement temperature and equilibration time**<br/>`measurement_temperature` | °C | acquisition | Temperature enters Stokes-Einstein directly and through viscosity (that of water drops by about 2% per degree around 25 °C); a non-equilibrated sample creates convection currents that distort the correlation. Missing in 10 v2 measurements out of 12. | R1 |
| **Detection angle (173° backscattering, 90°) and laser wavelength**<br/>`scattering_angle` | ° | instrument | Backscattering allows more concentrated suspensions to be measured and reduces the effect of dust, but the angle changes the sensitivity to large particles; for non-spherical particles, the apparent size varies with angle. Seen off-grid in 1 v2 measurement. | R1, R3 |
| **Refractive index and absorption of the material used for the conversions**<br/>`refractive_index_material` |  | data processing | The intensity → volume → number conversion (Mie theory) requires the complex index of the particles; a wrong value distorts the volume and number distributions, without changing the Z-average. | R1 |
| **Measurement cell (disposable cuvette, folded capillary cell, dip electrode)**<br/>`cell_type` |  | instrument | Electroosmosis in the cell and electrode wear distort the mobility; ISO 13099-2 flags contamination of optical surfaces and excessively high fields as sources of error. | R4 |
| **Number of measurements and sub-runs**<br/>`replicates` |  | acquisition | The scatter between successive measurements reveals ongoing sedimentation or aggregation; a single value without a standard deviation does not allow a difference of a few mV or nm to be judged. | R3 |
| **Check with a standard (latex of certified size, zeta potential standard)**<br/>`instrument_standard` |  | calibration | Instruments are checked with latex spheres of certified size and mobility standards; this validates the optical alignment and temperature, especially for inter-laboratory comparisons. | R1, R4 |
| **Technique (batch DLS, particle tracking analysis, ELS, PALS)**<br/>`scattering_mode` |  | instrument | Single-particle tracking (NTA) is number-weighted and sees particles one by one, DLS is intensity-weighted; PALS measures low mobilities in high-salt media. Seen off-grid in 4 v2 measurements. | R3, R4 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: DLS standard: mean hydrodynamic size and distribution of submicron particles; requirements specific to concentrated suspensions (multiple scattering, interactions) that make the apparent size differ.
- **R2**: IUPAC report on electrokinetic phenomena: mobility → zeta potential conversion according to κa, surface conductivity, consistency tests; recommends always giving the background electrolyte and the pH.
- **R3**: Highly cited review: principles of DLS and zeta potential, Stokes-Einstein and Henry relations (Smoluchowski and Hückel approximations), intensity, volume and number weightings, common pitfalls.
- **R4**: Measurement of electrophoretic mobility by videomicroscopy or electrophoretic light scattering; going to zeta potential assumes a theoretical model (ISO 13099-1); operating points: surface contamination, excessive field.

</details>
