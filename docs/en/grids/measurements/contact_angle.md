<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/contact_angle.md">Français</a> · <a href="../../../es/grids/measurements/contact_angle.md">Español</a></p>

# Contact angle (sessile drop, advancing and receding angles, surface energy)

`contact_angle` · [Back to the measurement grids](README.md)

> Measures the angle of a sessile drop: does the surface like water or repel it?

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 6 recommended |
| **Sources** | 2, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Huhtamäki T., Tian X., Korhonen J. T., Ras R. H. A., Surface-wetting characterization using contact-angle measurements, Nature Protocols 13 (2018) 1521–1538. | review | [DOI](https://doi.org/10.1038/s41596-018-0003-z) | not yet |
| R2 | Law K.-Y., Water–surface interactions and definitions for hydrophilicity, hydrophobicity and superhydrophobicity, Pure and Applied Chemistry 87 (2015). | review | [DOI](https://doi.org/10.1515/pac-2014-1206) | not yet |

## Explanation

A drop of a probe liquid is placed on a flat surface and the angle between the tangent to the drop profile and the surface at the three-phase point is measured by image analysis (goniometer). The static angle depends on the history of the drop; the advancing (growing drop) and receding (shrinking drop) angles bound the hysteresis and characterize the surface better. With several liquids of known tensions, the surface energy is calculated (Owens-Wendt, van Oss). Roughness, chemical heterogeneity, contamination and evaporation strongly change the values.

**What the grid covers.** Included: static and dynamic sessile drop (advancing, receding, tilted plate, sliding angle), captive bubble, Wilhelmy method, angles on compacted powders, surface energy calculation. Excluded: water vapor sorption (vapor_adsorption_test), the surface tension of a liquid alone.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Contact angle (static, advancing, receding, hysteresis)** `contact_angle` | ° | Angle between the tangent to the profile and the baseline, averaged over several drops; hysteresis = advancing − receding; state the mode. | R1 |
| **Surface free energy and its components** `surface_energy` | mJ/m² | Young's equation combined with the chosen model (Owens-Wendt: γL(1 + cos θ) = 2(√γSdγLd + √γSpγLp)) on at least two liquids. | R1 |
| **Sliding angle (tilted plate)** `sliding_angle` | ° | Tilt of the plate at which a drop of given volume starts to roll; depends on the volume and on the hysteresis. | R1, R2 |

## Settings

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Probe liquid (ultrapure water, diiodomethane, formamide…) and its purity**<br/>`probe_liquid` |  | instrument | The angle depends on the surface tension of the liquid; water is sensitive to surfactant contaminants that lower it; a surface energy calculation requires at least two liquids with known polar and dispersive components. Stated in all 3 v2 measurements. | R1, R2 |
| **Drop volume**<br/>`drop_volume` | µL | acquisition | Too large a drop flattens under gravity (beyond the capillary length ≈ 2.7 mm for water) and profile fitting becomes wrong; too small a drop evaporates quickly and the angle drifts. Usual volumes range from 2 to 10 µL; the Huhtamäki protocol varies the volume to measure advancing and receding angles. Stated in all 3 v2 measurements. | R1 |
| **Measurement mode (static, advancing-receding by volume variation, tilted plate, Wilhelmy)**<br/>`contact_angle_mode` |  | acquisition | A static angle can take any value between the receding and advancing angles depending on how the drop is placed; Huhtamäki et al. recommend measuring both angles, and Law proposes defining hydrophobicity by the receding angle. Without the mode, a value of 95° does not say whether the surface is hydrophobic. | R1, R2 |
| **Surface preparation (cleaning, drying, pelletizing a powder, deposited film) and roughness**<br/>`sample_preparation` |  | sample | A powder pressed into a pellet has a roughness and porosity that change the apparent angle (Wenzel and Cassie-Baxter regimes); organic contamination from the air makes an oxide hydrophobic within a few hours. Seen off-grid in 1 v2 measurement. | R1, R2 |
| **Number of drops and positions measured**<br/>`replicates` |  | acquisition | Surfaces are rarely homogeneous: the reference protocol calls for several drops at several places and a standard deviation. Seen off-grid in all 3 v2 measurements, it is a setting authors readily give and the grid must ask for. | R1 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Reading time after deposition and monitoring duration**<br/>`measurement_time` | s | acquisition | On a porous or hydrophilic surface, the drop spreads or is absorbed within seconds; evaporation reduces the angle over a minute. The reading time must be fixed and given. Seen off-grid (recording rate) in 1 v2 measurement. | R1 |
| **Image recording rate and duration**<br/>`recording_rate` | images/s | instrument | For dynamic measurements or on absorbent surfaces, the frame rate limits the time resolution of spreading; it conditions the published "initial" angle. | R1 |
| **Profile fitting method (Young-Laplace, polynomial, tangent, ellipse) and software**<br/>`fitting` |  | data processing | Near 0° and above 150°, fitting methods diverge and the position of the baseline becomes critical; the reference protocol insists on the baseline and fitting to reduce systematic error. | R1 |
| **Chamber temperature and humidity**<br/>`measurement_temperature` | °C | acquisition | The surface tension of water decreases with temperature and evaporation depends on humidity; a vapor-saturated chamber limits evaporation during dynamic measurements. Seen off-grid in 2 v2 measurements. | R1 |
| **Measurement atmosphere (air, gas, surrounding liquid for captive bubble)**<br/>`atmosphere` |  | acquisition | In captive bubble or in an oily medium, the measured angle is that of a different three-phase system; the atmosphere also conditions contaminant adsorption. Seen off-grid in 2 v2 measurements. | R1 |
| **Surface energy calculation model (Owens-Wendt, Wu, van Oss-Chaudhury-Good) and liquids used**<br/>`surface_energy_model` |  | data processing | The models split the surface energy into components differently and give different values for the same angles; the choice of liquids and of their reference components must accompany the result. | R1 |

<details>
<summary>What each source contributes (2)</summary>

- **R1**: Reference protocol for the sessile drop: measure the advancing and receding angles (drop that grows then shrinks) rather than a static angle, minimize random and systematic errors, repeat on several areas.
- **R2**: Proposes defining hydrophilicity and hydrophobicity by the receding angle (≈ 90°) rather than the static angle, and recalls the role of the surface tension of water.

</details>
