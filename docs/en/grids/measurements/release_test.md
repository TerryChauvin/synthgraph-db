<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/release_test.md">Français</a> · <a href="../../../es/grids/measurements/release_test.md">Español</a></p>

# In vitro release test of a loaded molecule (drug, pesticide, biocide)

`release_test` · [Back to the measurement grids](README.md)

> Follows the release over time of a molecule loaded into the material.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 4 recommended |
| **Sources** | 3, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | D'Souza S., A review of in vitro drug release test methods for nano-sized dosage forms, Advances in Pharmaceutics 2014 (2014) 304757. | review | [DOI](https://doi.org/10.1155/2014/304757) | not yet |
| R2 | Costa P., Sousa Lobo J. M., Modeling and comparison of dissolution profiles, European Journal of Pharmaceutical Sciences 13 (2001) 123–133. | review | [DOI](https://doi.org/10.1016/S0928-0987(01)00095-1) | not yet |
| R3 | United States Pharmacopeia, USP 38–NF 33, chapitre général <711> Dissolution, 2015. | standard | [link](https://drugfuture.com/Pharmacopoeia/usp38/data/v38332/usp38nf33s2_c711.html) | not yet |

## Explanation

The loaded carrier is dispersed or placed in a release medium (buffer, simulated fluid) at fixed temperature and stirring; the medium is sampled over time and the released molecule is quantified, expressed as a cumulative percentage of the loaded amount. The shape of the profile is fitted by models (zero order, first order, Higuchi, Korsmeyer-Peppas, Weibull) that give information on the mechanism. The profile depends on the device (dialysis bag, sampling and separation, standardized apparatus), sink conditions, pH and the way the total loaded amount is counted.

plasma_treat

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Cumulative percentage released over time** `drug_release` | % | Cumulative amount quantified (corrected for sampling) relative to the loaded amount determined separately. | R1, R2 |
| **Release model parameters (k, Korsmeyer-Peppas exponent n, Higuchi constant)** `kinetics_fit` |  | Fit of Mt/M∞ = k·tⁿ, Mt/M∞ = kH·√t, etc., within the validity range of the model. | R2 |

## Settings

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Device (dialysis bag, sampling-centrifugation, continuous flow, paddle or basket dissolution apparatus, Franz cell)**<br/>`release_apparatus` |  | instrument | With a dialysis bag, one measures release followed by diffusion through the membrane, which may be rate-limiting or retain the molecule; D'Souza shows that the methods do not give the same profiles for the same nanocarrier and that none is compendial. | R1, R3 |
| **Dialysis membrane: molecular weight cut-off (MWCO), material, internal volume**<br/>`membrane_cutoff`<br/>*only if: release through a dialysis bag* | kDa | instrument | The cut-off must let the free molecule pass freely and retain the carrier; a hydrophobic molecule adsorbs on regenerated cellulose and slows the apparent release. | R1 |
| **Amount of loaded carrier (and corresponding amount of molecule) introduced**<br/>`tested_material_dose` | mg | sample | Together with the volume, it sets the maximum concentration reachable in the medium and therefore the sink conditions; it is the basis of the percentage released. Stated in the v2 measurement. | R1 |
| **Determination of the total loaded amount taken as 100% (complete dissolution, TGA, extraction) and loading ratio**<br/>`total_payload_determination` | wt% | data processing | The cumulative percentage is relative to a loaded amount measured by another method; an underestimate of the loading gives releases above 100% or flattering ones. The method and the loading value must accompany the profile. | R1, R2 |
| **Release medium (buffer and its concentration, surfactant, enzyme, simulated fluid)**<br/>`test_medium` |  | acquisition | The solubility of the molecule in the medium, the addition of a surfactant (Tween 80) or enzymes change the profile; a low-capacity buffer drifts in pH during the test. Stated in the v2 measurement. | R1, R3 |
| **pH of the medium (and successive pH values for triggered release)**<br/>`solution_ph` |  | acquisition | pH-sensitive carriers (chitosan, polyacids, aminated silica) release differently at pH 5.0 and 7.4; pH is the variable of interest of many papers. Stated in the v2 measurement. | R1 |
| **Test temperature**<br/>`temperature` | °C | acquisition | Diffusion and dissolution depend on temperature; 37 ± 0.5 °C is the reference for biological tests (USP <711>), 25 °C for pesticides. Stated in the v2 measurement. | R3 |
| **Stirring (type, speed: orbital shaker, paddle in rpm)**<br/>`agitation` | rpm | acquisition | Stirring controls the thickness of the diffusion layer and the homogeneity of the samples; standardized apparatus fix a geometry and speed so that hydrodynamics are reproducible. Stated in the v2 measurement. | R3 |
| **Volume of release medium (inside and outside the dialysis bag)**<br/>`solution_volume` | mL | acquisition | The volume sets the sink conditions: the concentration reached must stay well below the solubility, otherwise release slows artificially. Stated in the v2 measurement. | R1, R3 |
| **Sampling: times, volume withdrawn, replacement with fresh medium**<br/>`sampling_protocol` | mL | acquisition | Each sample removes some molecule; without replacement or correction, the cumulative value is wrong, and replacement changes the sink conditions. The sampling schedule also determines the quality of the model fit. | R1 |
| **Quantification (UV-visible at a given λ, fluorescence, HPLC) and separation of the carrier before quantification**<br/>`concentration_assay` |  | data processing | Nanoparticles remaining in the sample scatter light and distort a UV assay; a molecule that degrades in the medium (hydrolysis, photolysis) must be quantified by a separation method. Stated in the v2 measurement. | R1 |
| **Number of replicate tests**<br/>`replicates` |  | acquisition | Release profiles are scattered; profile comparisons (similarity factor f2) require several replicates. Stated in the v2 measurement. | R2 |

### Recommended (4)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Verification of sink conditions (volume / saturation volume ratio)**<br/>`sink_condition` |  | acquisition | The usual definition requires a volume at least three times that needed to saturate the medium; for a poorly soluble molecule, a surfactant or renewal of the medium is necessary. | R3, R1 |
| **Correction of the cumulative value for sampling and dilution**<br/>`cumulative_correction` |  | data processing | The cumulative percentage at sample n must add the amounts removed in previous samples; omitting this underestimates late release. | R2 |
| **Calibration of the assay in the release medium**<br/>`calibration` |  | calibration | The absorption coefficient depends on pH and surfactant; calibration must be done in each medium. | R1 |
| **Fitted models (zero order, first order, Higuchi, Korsmeyer-Peppas, Weibull) and range (often < 60% released for Korsmeyer-Peppas)**<br/>`fitting` |  | data processing | The Korsmeyer-Peppas exponent n has mechanistic meaning only over the first part of the profile and for a given geometry; Costa and Sousa Lobo recall the conditions of application of each model. | R2 |

<details>
<summary>What each source contributes (3)</summary>

- **R1**: Review of in vitro release methods for nanocarriers (sample and separate, continuous flow, dialysis bag): no compendial method; the dialysis membrane may retain the molecule and slow the apparent release.
- **R2**: Review of dissolution and release profile models (zero order, first order, Higuchi, Korsmeyer-Peppas, Weibull…) and of methods for statistical comparison of profiles.
- **R3**: Standardized dissolution apparatus (basket, paddle…) at 37 ± 0.5 °C, vessel geometry, volumes and sampling; reference for test conditions even for non-pharmaceutical forms.

</details>
