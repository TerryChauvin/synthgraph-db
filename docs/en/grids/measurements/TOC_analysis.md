<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/TOC_analysis.md">Français</a> · <a href="../../../es/grids/measurements/TOC_analysis.md">Español</a></p>

# Total or dissolved organic carbon analysis (TOC, DOC)

`TOC_analysis` · [Back to the measurement grids](README.md)

> Measures the total organic carbon of a water, for example to monitor pollutant removal.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 4 essential, 4 recommended |
| **Sources** | 3, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | ISO 8245:1987, Water quality — Guidelines for the determination of total organic carbon (TOC), 1re édition, ISO, 1987. | standard | [link](https://cdn.standards.iteh.ai/samples/15348/f4f2174a39fe4bff8521446f3c7ed881/ISO-8245-1987.pdf) | not yet |
| R2 | US EPA, Method 415.3, Determination of Total Organic Carbon and Specific UV Absorbance at 254 nm in Source Water and Drinking Water, revision 1.1. | standard | [link](https://webarchive.library.unt.edu/web/20090508195131/http:/www.epa.gov/nerlcwww/m_415_3Rev1_1.pdf) | not yet |
| R3 | ASTM D7573-18, Standard Test Method for Total Carbon and Organic Carbon in Water by High Temperature Catalytic Combustion and Infrared Detection, ASTM International, 2018. | standard | [link](https://cdn.standards.iteh.ai/samples/100710/8899043e943e4c098c82cc33f3c6596a/ASTM-D7573-18.pdf) | not yet |

## Explanation

The carbon in an aqueous sample is oxidized to CO2, by high-temperature catalytic combustion or by a wet route (persulfate, UV), and the CO2 is measured, most often by non-dispersive infrared. Total organic carbon is obtained either as the difference between total carbon and inorganic carbon, or directly after acidification and purging of inorganic carbon (non-purgeable organic carbon, NPOC); dissolved organic carbon is measured on a sample filtered at 0.45 µm. In materials science, it serves mainly to measure the mineralization of a pollutant in photocatalysis or advanced oxidation, and the release of organic matter by a material.

**What the grid covers.** Included: TOC, DOC, NPOC, total and inorganic carbon of liquid samples, mineralization monitoring. Excluded: carbon in a solid by combustion (elemental_analysis grid, CHNS analysis), chemical oxygen demand, determination of a specific compound (chromatography_ms, UV_vis grids).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Total or dissolved organic carbon** `solution_concentration` | mg/L (as C) | Read from the calibration, in NPOC or TC − IC mode, blank subtracted. Assumptions: complete oxidation of all organic matter (depends on the oxidation principle), no loss of volatiles (NPOC mode), sample free of material particles. | R1, R2, R3 |
| **Degree of mineralization (or TOC removal)** `removal_rate` | % | (1 − TOC_t/TOC_0) × 100 between the start and end of the test. Assumptions: same measurement mode at both times, catalyst removed, any carbon adsorbed on the material counted separately (a TOC that drops by adsorption is not mineralization). The vocabulary currently links this property to membrane_filtration and adsorption_test: to be extended to TOC_analysis. | R2, R1 |

## Settings

### Essential (4)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Oxidation principle (high-temperature catalytic combustion, persulfate, UV-persulfate) and CO2 detection (non-dispersive infrared, conductometry)**<br/>`toc_oxidation_method` |  | instrument | High-temperature combustion also oxidizes particles and refractory compounds; wet oxidation may underestimate them, so that two analyzers give different TOC values for a water loaded with particles or aromatic by-products. ISO 8245 and EPA 415.3 describe these principles and their limits. | R1, R2 |
| **Calculation mode (TC − IC difference or NPOC after acidification and purging)**<br/>`toc_measurement_mode` |  | acquisition | The TC − IC difference becomes imprecise when inorganic carbon dominates (carbonate waters, bicarbonate buffers); NPOC avoids this subtraction but loses volatile organic compounds purged with the CO2, which underestimates the TOC of solutions containing solvents or volatile intermediates. The mode must be given to interpret a degree of mineralization. | R2, R3 |
| **Calibration (potassium hydrogen phthalate for organic carbon, carbonates for inorganic carbon; range, number of levels)**<br/>`calibration` |  | calibration | Calibration is usually done with dried potassium hydrogen phthalate (stock solution at 1000 mg/L carbon, ISO 8245); the range must bracket the samples, since analyzers are not linear over several decades. It is the only setting expected by the current vocabulary, and it was missing in the only v2 measurement. | R1, R2 |
| **Preparation (0.45 µm filtration for DOC, removal of catalyst, acidification, dilution, storage)**<br/>`sample_preparation` |  | sample | In a photocatalytic test, the suspended catalyst must be removed (filtration or centrifugation): carbon, MOF or polymer particles counted as TOC distort the mineralization. DOC is defined on a 0.45 µm filtrate (ASTM D7573), and the filter itself can release carbon. Storage (acidification, cold, delay) avoids biodegradation before measurement. | R3, R1 |

### Recommended (4)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Analyzer (manufacturer, model)**<br/>`instrument_model` |  | instrument | The model sets the oxidation principle, range and injected volume; it is often enough to find the measurement mode when the paper does not describe it. Low values (< 1 mg/L) are particularly sensitive to the instrument's own blank. | R1, R2 |
| **Blank (ultrapure water, filter, reagents) and its value**<br/>`blank_reference` |  | calibration | At low levels, the blank of the dilution water, filters and persulfate is of the same order as the signal; it must be measured and subtracted. A 90% degree of mineralization on an initial solution at 5 mg/L TOC is only meaningful with a blank well below 0.5 mg/L. | R1, R2 |
| **Injected volume**<br/>`injection_volume` | µL | acquisition | The injected volume sets sensitivity and range; it also changes representativeness for samples containing particles. It is rarely specified. | R2 |
| **Number of injections per sample and accepted scatter**<br/>`replicates` |  | acquisition | Analyzers average several injections and reject outliers according to a scatter criterion; the number of injections and the tolerated deviation determine the uncertainty of a degree of mineralization, calculated as the difference of two measurements. | R2 |

<details>
<summary>What each source contributes (3)</summary>

- **R1**: Guide to TOC determination: oxidation principles, inorganic carbon, calibration with potassium hydrogen phthalate (stock solution of 2.125 g/L, i.e. 1000 mg/L of C). 1987 edition consulted (excerpt); a more recent edition and European standard EN 1484 probably exist: to be checked.
- **R2**: Method for determining TOC and DOC in water: oxidation modes, TC − IC and NPOC, KHP calibration, blanks and quality control. Full title given from the usual reference; only revision 1.1 was noted on the page consulted: to be checked.
- **R3**: High-temperature catalytic combustion and infrared detection; defines DOC on a 0.45 µm filtrate and discusses the loss of purgeable organics in NPOC mode. Full title reconstructed: to be checked.

</details>
