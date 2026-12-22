<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/SBF_immersion.md">Français</a> · <a href="../../../es/grids/measurements/SBF_immersion.md">Español</a></p>

# Bioactivity test by immersion in simulated body fluid (SBF)

`SBF_immersion` · [Back to the measurement grids](README.md)

> Tests whether an apatite layer forms in a fluid close to human plasma.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 6 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Kokubo T., Takadama H., How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27 (2006) 2907–2915. | seminal article | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | not yet |
| R2 | ISO 23317:2014, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials (3rd edition; 4th edition 2025: Simulated body fluid (SBF) preparation procedure and test method to detect apatite formation in SBF for initial screening of bone-contacting implant materials). | standard | [link](https://www.iso.org/standard/54163.html) | not yet |
| R3 | Bohner M., Lemaitre J., Can bioactivity be tested in vitro with SBF solution?, Biomaterials 30 (2009) 2175–2179. | review | [DOI](https://doi.org/10.1016/j.biomaterials.2009.01.008) | not yet |
| R4 | Maçon A. L. B. et al., A unified in vitro evaluation for apatite-forming ability of bioactive glasses and their variants, Journal of Materials Science: Materials in Medicine 26 (2015) 115. | article on the effect of a parameter | [DOI](https://doi.org/10.1007/s10856-015-5403-9) | not yet |

## Explanation

The material (bulk piece, pellet or powder) is immersed at 36.5–37 °C in a simulated body fluid whose ion concentrations are close to those of human plasma (Kokubo's SBF, Tris-buffered at pH 7.40), for periods from a few hours to several weeks. One follows the formation of an apatite layer on its surface (XRD, FTIR, SEM-EDS) and the change in pH and in the Ca, P, Si concentrations of the fluid. The test relies on the supersaturation of SBF with respect to apatite: preparation, surface or mass/volume ratio, renewal and vessel change the result, and its predictive value for bone bonding is debated.

**What the grid covers.** Included: immersion in SBF (c-SBF, r-SBF, m-SBF) of ceramics, bioactive glasses, cements, coatings, composites and powders; immersion in related media (Tris buffer, PBS, culture medium) when the paper follows the same logic. Excluded: dissolution of a material for drug release (release_test), cell assays (biological_test).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Apatite formation (presence, time of appearance, thickness, morphology, Ca/P)** `apatite_formation` |  | SEM observation of spherulites or a continuous layer, confirmed by XRD (reflections at ≈ 26 and 32° 2θ Cu Kα) or FTIR (P–O doublet); qualitative unless thickness is measured. | R1, R2 |
| **pH of the fluid during immersion** `medium_ph` |  | Measured with a pH meter at a stated temperature, at each time point and before renewal. | R1, R3 |
| **Ca, P, Si and alkali concentrations of the fluid over time** `solution_concentration` | mg/L | ICP-OES analysis of the aliquots; a drop in Ca and P indicates calcium phosphate precipitation, a rise reflects dissolution of the material. | R4 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Immersion fluid: recipe (Kokubo's c-SBF, r-SBF, other), ion concentrations, order of dissolution of reagents, buffer**<br/>`test_medium` |  | acquisition | SBF is metastable: the variants differ in their HCO3− and Cl− concentrations, and supersaturation, hence precipitation rate, depends on them. The order of dissolution of the salts is imposed to avoid precipitation during preparation (Kokubo and Takadama, ISO 23317). Stated in the v2 measurements. | R1, R2 |
| **Initial pH of the fluid and temperature at which it is adjusted**<br/>`solution_ph` |  | acquisition | SBF is adjusted to pH 7.40 at 36.5 °C; the pH of Tris buffer varies with temperature, so that adjustment at room temperature gives a different pH at 37 °C. Apatite supersaturation increases strongly with pH. | R1, R2 |
| **Immersion temperature**<br/>`reaction_temperature` | °C | acquisition | Apatite solubility decreases as temperature rises, so supersaturation and nucleation rate depend on temperature; the standard sets 36.5 °C. Missing in the v2 measurement. | R2, R1 |
| **Immersion durations and analysis time points**<br/>`reaction_time` | j | acquisition | Apatite formation is a kinetic criterion: it appears within a few hours on a 45S5 glass, in several weeks on other materials; the time points must be given for comparison. | R1 |
| **Fluid volume and ratio to surface area (Vs = Sa/10) or to powder mass**<br/>`solution_volume` | mL | acquisition | The standard sets the volume relative to the specimen surface area (Vs in mL = Sa in mm²/10) so that the fluid does not become depleted in ions; for powders, whose specific surface area is large, Maçon et al. propose a fixed mass/volume ratio, because the standard designed for bulk pieces is not suited. Missing in the v2 measurement. | R2, R4, R1 |
| **Shape, dimensions and surface area of the specimen (or mass and particle size of the powder)**<br/>`specimen_geometry` | mm² | sample | The surface area determines the surface/volume ratio and the amount of ions exchanged; at equal composition, powders of different particle sizes do not nucleate apatite at the same rate (Maçon et al.). Moreover, the 2025 edition of ISO 23317 restricts the standardized test to bulk materials. | R4, R2 |
| **Fluid renewal (frequency) or static fluid**<br/>`medium_renewal` |  | acquisition | Without renewal, dissolution of the material (Ca, Si, alkalis) raises the pH and changes the supersaturation; too frequent renewal also changes the conditions. The frequency must be stated to interpret the pH and concentration curves. | R3, R1 |
| **Methods for detecting apatite and monitoring the fluid (XRD, FTIR, SEM-EDS, ICP-OES of Ca, P, Si, pH meter)**<br/>`apatite_detection` |  | data processing | Normal-incidence XRD does not see a very thin apatite layer; FTIR (P–O bands at ≈ 560 and 600 cm⁻¹) and SEM detect it earlier. The Ca/P ratio measured by EDS on a thin layer is influenced by the substrate. Stated in the v2 measurement. | R1, R2 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Agitation (static, orbital: speed)**<br/>`agitation` | rpm | acquisition | A powder at the bottom of a static bottle does not exchange with the whole volume; the interlaboratory test of Maçon et al. agitates the solution to make results reproducible. | R4 |
| **Vessel (polyethylene, polystyrene; never glass) and closure**<br/>`sample_container` |  | instrument | A glass surface can act as an apatite nucleation site and deplete the fluid; the standard requires closed plastic vessels. | R2, R1 |
| **CO2 partial pressure above the fluid (closed vessel, controlled atmosphere)**<br/>`co2_partial_pressure` | atm | acquisition | CO2 exchange with air shifts the pH and the carbonate content of the fluid; Bohner and Lemaitre recommend imposing a CO2 partial pressure of about 0.05 atm, in equilibrium with human serum. | R3 |
| **Fluid check (filtration, absence of precipitate, storage time, concentrations verified by analysis)**<br/>`sbf_stability_check` |  | calibration | An SBF that has precipitated during storage no longer has the nominal supersaturation; Bohner and Lemaitre point to unfiltered solutions and delicate preparation among the weaknesses of the test. Checking the concentrations before use validates it. | R3, R2 |
| **Post-immersion treatment (rinsing with water, drying: temperature, duration)**<br/>`post_immersion_rinse` |  | sample | Insufficient rinsing lets SBF salts (NaCl, phosphates) precipitate on drying, which may be mistaken for an apatite layer; vigorous rinsing can tear it off. Seen off-grid in 1 v2 measurement. | R2 |
| **Number of specimens per time point**<br/>`replicates` |  | acquisition | Nucleation is heterogeneous and random; several specimens per time point are needed to assert the absence or presence of apatite. | R4 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Reference for simulated body fluid (ion composition close to plasma, pH 7.40 at 36.5 °C, Tris buffer) and for the apatite formation test as a predictor of bone bioactivity.
- **R2**: Standard for SBF preparation and the immersion test; the 2025 edition limits its scope to bulk materials, excludes porous materials and particles, and specifies that an SBF result alone does not establish bone bonding.
- **R3**: Critique of the SBF test: apatite formation and bone bonding are two distinct phenomena; delicate preparation, unfiltered solutions, carbonate content; recommends imposing the CO2 partial pressure and better controlling supersaturation.
- **R4**: Interlaboratory test for bioactive glass powders: fixed mass/volume ratio and agitated solution, because the specific surface area of powders makes the standard (designed for bulk pieces) unsuitable; reproducible results between laboratories.

</details>
