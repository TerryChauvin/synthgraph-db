<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/biological_test.md">Français</a> · <a href="../../../es/grids/measurements/biological_test.md">Español</a></p>

# In vitro biological assays: antibacterial and antifungal activity, cytotoxicity, hemolysis, antioxidant activity

`biological_test` · [Back to the measurement grids](README.md)

> Tests the effect on bacteria, fungi or cells in vitro.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 13 essential, 3 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | CLSI M07-Ed12, Methods for Dilution Antimicrobial Susceptibility Tests for Bacteria That Grow Aerobically, 12nd edition, Clinical and Laboratory Standards Institute, 2024. | recommendation | [link](https://clsi.org/shop/standards/m07/) | not yet |
| R2 | ISO 10993-5:2009, Biological evaluation of medical devices — Part 5: Tests for in vitro cytotoxicity (confirmed in 2022). | standard | [link](https://committee.iso.org/standard/36406.html) | not yet |
| R3 | Balouiri M., Sadiki M., Ibnsouda S. K., Methods for in vitro evaluating antimicrobial activity: A review, Journal of Pharmaceutical Analysis 6 (2016) 71–79. | review | [DOI](https://doi.org/10.1016/j.jpha.2015.11.005) | not yet |
| R4 | Wiegand I., Hilpert K., Hancock R. E. W., Agar and broth dilution methods to determine the minimal inhibitory concentration (MIC) of antimicrobial substances, Nature Protocols 3 (2008) 163–175. | review | [DOI](https://doi.org/10.1038/nprot.2007.521) | not yet |
| R5 | ISO 22196:2011, Measurement of antibacterial activity on plastics and other non-porous surfaces, 2nd edition, 2011. | standard | [link](https://webstore.ansi.org/standards/iso/iso221962011) | not yet |
| R6 | Kroll A., Pillukat M. H., Hahn D., Schnekenburger J., Current in vitro methods in nanoparticle risk assessment: limitations and challenges, European Journal of Pharmaceutics and Biopharmaceutics 72 (2009) 370–377. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.ejpb.2008.08.009) | not yet |

## Explanation

The material (dispersed powder, extract, surface or impregnated disc) is brought into contact with microorganisms or cells under defined culture conditions, then a response is measured: bacterial growth (minimum inhibitory concentration by dilution, inhibition zone diameter by diffusion, logarithmic reduction on a surface), cell viability (MTT, XTT, resazurin, neutral red), hemolysis or radical scavenging (DPPH, ABTS). Results depend on the strain or cell line, inoculum, medium, mode of exposure, controls and interference between nanomaterials and colorimetric reading.

**What the grid covers.** Included: MIC, MBC, agar diffusion (disc, well), surface tests (ISO 22196, JIS Z 2801), growth curves, biofilm inhibition, cytotoxicity (ISO 10993-5), hemolysis, antioxidant assays, antifungal assays. Excluded: in vivo tests (outside the corpus), bioactivity by immersion in SBF (SBF_immersion), release of an active ingredient (release_test), imaging of bacteria alone (SEM).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Antibacterial or antifungal activity (MIC, MBC, inhibition zone, logarithmic reduction)** `antibacterial` | µg/mL; mm; log | MIC: lowest concentration without visible growth; MBC: lowest concentration killing 99.9% of the inoculum; log reduction = log(control) − log(treated) after 24 h (ISO 22196). | R1, R4, R5 |
| **Cell viability, IC50, hemolysis rate, antioxidant activity** `biological` | %; µg/mL | Viability = (A_treated − A_blank)/(A_control − A_blank); a material is deemed non-cytotoxic if viability stays ≥ 70% of the control (ISO 10993-5 criterion for extracts); IC50 by fitting a dose-response curve. | R2, R6 |

## Settings

### Essential (13)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Assay method (broth microdilution, agar dilution, disc or well diffusion, ISO 22196, MTT, XTT, hemolysis, DPPH)**<br/>`assay_method` |  | acquisition | Agar diffusion is qualitative: the zone diameter depends on diffusion of the agent through agar, which is low for nanoparticles; dilution gives a quantitative MIC (Balouiri et al.). An 'antibacterial activity' without a method is not comparable. Stated in the 41 v2 measurements. | R3, R4 |
| **Reference standard or protocol followed (CLSI M07, CLSI M02, ISO 22196, ISO 10993-5)**<br/>`standard` |  | acquisition | Standards fix medium, inoculum, incubation, reading and control strains; a test 'according to CLSI' can be redone without further detail, an 'adapted' test must say what changes. | R1, R5, R2 |
| **Strain or cell line with its collection reference (ATCC, DSM) and origin**<br/>`organism_or_cell_line` |  | sample | Sensitivity varies widely between Gram-positive and Gram-negative bacteria, between strains of the same species (reference strains or resistant clinical isolates) and between cell lines (cancer cells, fibroblasts, osteoblasts). Without a collection number, the test cannot be reproduced. Stated in 33 v2 measurements out of 36. | R1, R2 |
| **Inoculum: density (McFarland scale, CFU/mL), growth phase, volume**<br/>`inoculum` | CFU/mL | sample | The MIC increases with inoculum density (inoculum effect); CLSI M07 and the protocol of Wiegand et al. set a standardized density (≈ 5 × 10⁵ CFU/mL in microdilution) prepared from an exponential-phase culture. Seen off-grid in 5 v2 measurements. | R4, R1 |
| **Cytotoxicity: cell seeding density, attachment time before exposure**<br/>`cell_seeding_density` | cells/well | sample | The MTT signal is proportional to the number of metabolically active cells; too high a density reaches confluence and masks toxicity, too low a density makes the signal noisy. | R2 |
| **Culture medium (Mueller-Hinton, LB, DMEM + % serum) and additives**<br/>`test_medium` |  | acquisition | The composition of the medium changes growth and the bioavailability of the agent: phosphate and chloride ions precipitate Ag+, serum proteins form a corona on nanoparticles and modulate their toxicity. Standards require Mueller-Hinton for MIC. Seen off-grid in 2 v2 measurements. | R1, R6 |
| **Mode of exposure (dispersion of the material, extract according to ISO 10993-12, direct contact, surface) and preparation of the dispersion (ultrasound, dispersant)**<br/>`exposure_mode` |  | sample | An extract, a direct contact and a nanoparticle dispersion do not measure the same thing (ISO 10993-5); agglomeration and sedimentation of nanoparticles change the dose actually received by the cells. | R2, R6 |
| **Range of concentrations tested (and serial dilutions)**<br/>`concentration_range` | µg/mL | acquisition | A MIC or IC50 is meaningful only within the tested range; too narrow a range gives 'MIC > x'. Stated in 29 v2 measurements out of 35. | R4, R2 |
| **Incubation: temperature, duration, atmosphere (5% CO2, aerobic), shaking, darkness or light**<br/>`incubation_conditions` |  | acquisition | The MIC is read after 16–20 h at 35 °C for most aerobic bacteria (CLSI M07); cytotoxicity tests last 24 to 72 h; a photo-induced activity requires the illumination to be stated. Stated in 38 v2 measurements out of 40. | R1, R2 |
| **Controls: negative (without material, support alone), positive (reference antibiotic, cytotoxic agent), solvent, quality control strains**<br/>`control_treatments` |  | acquisition | The positive control validates the sensitivity of the test, the support or solvent control (DMSO, free ligand, precursor) shows what is not due to the material; standards require quality control strains. | R1, R2 |
| **Controls for interference of the material with the reading (wells without cells with material, dye adsorption, intrinsic absorbance)**<br/>`assay_interference_control` |  | calibration | Nanoparticles adsorb dyes and reagents, absorb or scatter light and can themselves reduce MTT; Kroll et al. recommend cell-free wells containing the material to subtract these artifacts. Rarely done, although a 'viability' of 120% is often the sign of it. | R6 |
| **Reading and calculation: wavelength, blank subtraction, normalization to the untreated control, definition of MIC or IC50, zone measurement (total or net diameter)**<br/>`viability_calculation` |  | data processing | Viability is expressed relative to the untreated control after blank subtraction; the MIC is the lowest concentration without visible growth (Wiegand et al.); a zone diameter may or may not include the disc. The definition changes the reported value. | R4, R2, R3 |
| **Technical and biological replicates (independent cultures or experiments)**<br/>`replicates` |  | acquisition | Three wells from the same suspension are not three experiments; ISO 22196 requires at least triplicates, and differences between materials can only be interpreted with biological replicates. Missing in 8 v2 measurements out of 34. | R5, R4 |

### Recommended (3)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Amount of material per disc, per well or per surface (diffusion, surface)**<br/>`tested_material_dose` | µg | sample | In diffusion, the zone diameter depends on the disc loading; in a surface test, on the content of agent in the material. Seen off-grid in 9 v2 measurements. | R3 |
| **Sterilization or decontamination of the material before testing (autoclave, UV, ethanol, filtration)**<br/>`material_sterilization` |  | sample | Microbial contamination distorts cell assays; sterilization can modify the material (aggregation in the autoclave, oxidation under UV) and must be declared. | R2 |
| **Statistical treatment (test, significance level, correction for multiple comparisons)**<br/>`statistical_test` |  | data processing | Viability differences of a few percent are significant only with an appropriate test; the test and number of replicates must accompany the significance stars. | R2 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference methods for MIC by macrodilution, broth microdilution and agar dilution: media, inoculum, incubation, quality control strains. Agar diffusion falls under CLSI M02.
- **R2**: In vitro cytotoxicity tests by extract, direct or indirect contact, on mammalian cells; evaluation criteria (morphology, MTT, XTT, neutral red, colony formation).
- **R3**: Review of antimicrobial methods (disc or well diffusion, dilution, cytometry, bioluminescence) with their advantages and limits; diffusion is qualitative and depends on diffusion of the agent through agar.
- **R4**: Detailed protocol for MIC in agar and microplate: preparation of the standardized inoculum, dilution range, reading of the lowest concentration without visible growth.
- **R5**: Antibacterial activity of a treated surface: inoculum covered with a film, 24 h in a humid atmosphere, comparison as log reduction with an untreated surface, in triplicate; excludes textiles (ISO 20743) and photocatalysts (ISO 27447).
- **R6**: Shows that nanoparticles interfere with cytotoxicity assays (adsorption of reagents, intrinsic absorbance and fluorescence, catalytic activity) and recommends cell-free controls and validation of the assays.

</details>
