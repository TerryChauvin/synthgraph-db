<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/mechanical_test.md">Français</a> · <a href="../../../es/grids/measurements/mechanical_test.md">Español</a></p>

# Mechanical tests: tension, compression, bending, hardness, nanoindentation

`mechanical_test` · [Back to the measurement grids](README.md)

> Measures stiffness, strength and hardness (tension, compression, indentation).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 2 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | ISO 527-1:2019, Plastics — Determination of tensile properties — Part 1: General principles, 3e édition, 2019. | standard | [link](https://www.iso.org/standard/527-1) | not yet |
| R2 | ASTM C1161-18(2023), Standard Test Method for Flexural Strength of Advanced Ceramics at Ambient Temperature, ASTM International, 2023. | standard | [link](https://store.astm.org/c1161-18r23.html) | not yet |
| R3 | Oliver W. C., Pharr G. M., An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments, Journal of Materials Research 7 (1992) 1564–1583. | seminal article | [DOI](https://doi.org/10.1557/JMR.1992.1564) | not yet |
| R4 | ISO 6507-1:2023, Metallic materials — Vickers hardness test — Part 1: Test method, 2023. | standard | [link](https://scc-ccn.ca/standardsdb/standards/8184850) | not yet |

## Explanation

A controlled load (displacement or force) is applied to a specimen and the force and deformation are recorded: tension, compression or bending to failure give the modulus, yield strength, strength and elongation; indentation (Vickers, Berkovich) gives hardness and, in instrumented nanoindentation, the reduced modulus by the Oliver and Pharr method. The results depend on specimen geometry, rate, surface condition, defects and humidity, hence the value of standards and replicates.

**What the grid covers.** Included: quasi-static tensile, compression, three- and four-point bending and shear tests, Vickers, Knoop, Brinell and Shore hardness, nanoindentation, fracture toughness by indentation or notch, tests on films (bulge, tension of free-standing membranes), compression of aerogels and foams. Excluded: rheology of fluids and soft gels (rheometry), dynamic mechanical analysis in temperature if used for a thermal transition (to be related to TGA/DSC), tribology.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Modulus of elasticity (Young's, flexural, reduced in indentation)** `elastic_modulus` | GPa | Slope of the linear part of the stress-strain curve in the declared range; in nanoindentation, Er = (√π/2β)·S/√A from the unloading stiffness S (Oliver-Pharr), then E with the assumed Poisson's ratio. | R1, R3 |
| **Strength (tensile, compressive, flexural) or yield strength** `strength` | MPa | Maximum force over the cross-section; four-point bending: σ = 3F(L − Li)/(2bd²) for the 1/4 configuration; state the mode and standard. | R2, R1 |
| **Hardness (Vickers, nanoindentation)** `hardness` | GPa ; HV | Vickers: HV = 0.1891·F/d² (F in N, d in mm); nanoindentation: H = Pmax/Ac with the contact area from the area function. | R4, R3 |
| **Other mechanical property (elongation at break, toughness, fracture energy, Weibull modulus)** `mechanical` |  | Elongation at break on the extensometer; fracture toughness by indentation or notch according to the declared model; Weibull modulus by fitting the failure probabilities. | R2, R1 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Type of test (tension, compression, 3- or 4-point bending, Vickers hardness, nanoindentation, toughness)**<br/>`mechanical_test_mode` |  | acquisition | The strength of a ceramic in three-point bending is markedly higher than in four-point bending (ASTM C1161), because the volume under maximum stress is smaller; a "mechanical strength" without a test mode is therefore not comparable. Seen off-grid (method) in 1 v2 measurement. | R2, R1 |
| **Standard followed (ISO 527, ASTM D638, ASTM C1161, ISO 6507, ISO 14577…)**<br/>`standard` |  | acquisition | A standard sets geometry, rate, conditioning and calculation together; citing it makes the test reproducible in one line. Stated in 1 of 2 v2 measurements. | R1, R2, R4 |
| **Specimen geometry and dimensions (dumbbell, bar, cylinder, film), gauge length, spans**<br/>`specimen_geometry` | mm | sample | The cross-section enters the stress calculation and the gauge length the strain calculation; in bending, the spans enter the stress formula. Scale effects (volume under stress) change the strength of brittle materials. Stated in both v2 measurements. | R1, R2 |
| **Test rate (crosshead displacement, strain rate, loading rate)**<br/>`loading_rate`<br/>*only if: tensile, compression or bending test* | mm/min | acquisition | Polymers and gels are viscoelastic: modulus and strength increase with rate; glasses and oxides undergo slow crack growth at low rates in the presence of humidity. Stated in both v2 measurements. | R1, R2 |
| **Specimen preparation (molding, cutting, machining, polishing, edge chamfering) and conditioning (temperature, humidity, duration)**<br/>`sample_preparation` |  | sample | Surface and edge defects initiate fracture in brittle materials; polishing is indispensable for indentation; polymers and hydrophilic materials must be conditioned in humidity, which plasticizes them. Seen off-grid in 1 v2 measurement. | R2, R1 |
| **Strain measurement (extensometer, digital image correlation, crosshead displacement corrected for compliance)**<br/>`strain_measurement`<br/>*only if: tensile, compression or bending test* |  | instrument | Crosshead displacement includes the compliance of the machine and grips: a modulus calculated with it is underestimated, sometimes by a large factor for stiff materials. ISO 527 requires an extensometer for the modulus. | R1 |
| **Indentation: maximum load, hold time, depth, loading-unloading rate**<br/>`indentation_load`<br/>*only if: indentation or hardness* | mN | acquisition | Hardness depends on load (indentation size effect) and the hold lets creep take place before unloading; on a film, an indentation too deep relative to the thickness brings the substrate into play. ISO 6507 sets the Vickers force ranges. | R3, R4 |
| **Indenter (Vickers, Berkovich, Knoop, sphere) and calibration of its area function and frame compliance**<br/>`indenter_geometry`<br/>*only if: indentation or hardness* |  | calibration | The Oliver and Pharr method derives the contact area from depth via the area function calibrated on fused silica; a worn tip that is not recalibrated distorts hardness and modulus at shallow depths. | R3 |
| **Thickness or cross-section used in the calculation (film, membrane, fiber) and its measurement**<br/>`thickness_used`<br/>*only if: film or coating* | µm | data processing | For a film or membrane, a thickness error carries over directly to stress and modulus; the measurement (micrometer, SEM, profilometer) must be stated. Seen off-grid in 1 v2 measurement. | R1 |
| **Number of specimens or indentations and statistics (mean, standard deviation, Weibull)**<br/>`replicates` |  | acquisition | The strength of brittle materials is scattered and is described by Weibull statistics over a sufficient number of specimens; a value from one or two specimens does not allow two materials to be compared. Seen off-grid in both v2 measurements. | R2, R1 |

### Recommended (2)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Strain or stress range used for the modulus, definition of the yield strength (0.2%) and failure criterion**<br/>`modulus_fit_range` |  | data processing | The tensile modulus of plastics is calculated by the standard between 0.05 and 0.25% strain; another range gives another value. The compressive strength of a foam or aerogel has no failure peak: the stress at x% strain must be defined. | R1 |
| **Test temperature and humidity**<br/>`measurement_temperature` | °C ; %RH | acquisition | The modulus of polymers drops near the glass transition and water plasticizes polyamides, hydrogels and bio-based composites; humidity lowers the strength of glasses and oxides (ASTM C1161). | R2, R1 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Principles of tensile testing of plastics and composites: standardized specimens, test speed, calculation of strength, modulus and elongation.
- **R2**: Three- and four-point bending of ceramics on 3 × 4 × 45–50 mm bars: the three-point flexural strength is markedly higher than the four-point one; humidity lowers the strength of oxides and glasses.
- **R3**: Oliver and Pharr method: hardness and reduced modulus derived from the unloading curve (contact stiffness, contact depth, area function of the Berkovich indenter).
- **R4**: Vickers hardness test (diagonals from 0.020 to 1.400 mm), force ranges; refers to ISO 14577 for smaller (instrumented) indentations.

</details>
