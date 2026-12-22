<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/chromatography_ms.md">Français</a> · <a href="../../../es/grids/measurements/chromatography_ms.md">Español</a></p>

# Chromatography and mass spectrometry (GC, HPLC, LC-MS/MS, GC-MS, size-exclusion chromatography)

`chromatography_ms` · [Back to the measurement grids](README.md)

> Separates, then identifies and quantifies the molecules of a mixture (GC, HPLC, mass).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 8 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Commission européenne, SANTE/11312/2021 v2, Analytical quality control and method validation procedures for pesticide residues analysis in food and feed, en vigueur au 1er January 2024. | standard | [link](https://food.ec.europa.eu/document/download/d4786faf-c574-4222-a5c6-45086b3920b8_en) | not yet |
| R2 | Matuszewski B. K., Constanzer M. L., Chavez-Eng C. M., Strategies for the assessment of matrix effect in quantitative bioanalytical methods based on HPLC−MS/MS, Analytical Chemistry 75 (2003) 3019–3030. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ac020361s) | not yet |
| R3 | ISO 16014-1:2019, Plastics — Determination of average molecular weight and molecular weight distribution of polymers using size-exclusion chromatography — Part 1: General principles, ISO, 2019. | standard | [link](https://committee.iso.org/standard/74995.html) | not yet |
| R4 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 June 2024). | standard | [link](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | not yet |
| R5 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommendation | [DOI](https://doi.org/10.1351/pac199567101699) | not yet |

## Explanation

The components of a mixture are separated by their partitioning between a stationary phase (column) and a mobile phase (carrier gas in GC, solvent in HPLC), then detected (flame ionization, thermal conductivity, UV, refractive index, mass spectrometry). The retention time and, in mass spectrometry, the observed ions identify the compounds; the peak area, related to a calibration, gives their amount. In size-exclusion chromatography, separation is by hydrodynamic size and yields the molar mass distribution of a polymer.

**What the grid covers.** Included: quantification of the products of a catalytic or photocatalytic test, of pesticide residues and drugs released by a carrier, of ligands or monomers; GC, GC-MS, HPLC-UV, LC-MS/MS in MRM, ion chromatography, SEC/GPC. Excluded: running the catalytic or release test itself (catalytic_test, release_test grids), which refer here for the analysis; mass spectrometry without separation for elemental analysis (ICP-MS, elemental_analysis grid); TOC (TOC_analysis grid).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Residual concentration of an analyte in a matrix** `residue_concentration` | mg/kg | Peak area converted by matrix-matched or internal-standard calibration, relative to the mass of matrix extracted, possibly corrected for recovery. Assumptions: recovery and matrix effect assessed (SANTE), identification confirmed. | R1, R2 |
| **Dissipation half-life of a residue** `dissipation_half_life` | days | First-order kinetic fit C = C0·exp(−kt) to concentrations measured over time, t1/2 = ln 2/k. Assumes first order; a biphasic fit may be necessary. No specific method source identified in this batch (to be completed). |  |
| **Recovery** `analytical_recovery` | % | Amount found over amount added to a spiked blank matrix, at several levels; the SANTE guideline defines it as apparent recovery (relative bias = recovery − 100%). | R1, R2 |
| **Limit of quantification** `limit_of_quantification` | mg/kg or µg/L | Lowest validated level with acceptable recovery and precision (SANTE approach), or 10σ/S (ICH Q2(R2)); state the approach. | R1, R4 |
| **Limit of detection** `limit_of_detection` | mg/kg or µg/L | Signal-to-noise ratio of 3 or 3.3σ/S; to be distinguished from the limit of quantification. | R4, R5 |
| **Linear range** `linear_range` | µg/L | Calibration range over which the response is linear (random residuals), in solvent or in matrix depending on the calibration. | R4 |
| **Sensitivity (calibration slope)** `analytical_sensitivity` |  | Slope of the area–concentration line; comparing slopes in solvent and in matrix measures the matrix effect. | R2, R4 |
| **Tolerance to interferents** `interference_tolerance` |  | Absence of interfering signal at the retention time and transitions of the analyte in matrix blanks (specificity). | R1, R4 |
| **Average molar masses (Mn, Mw) and dispersity of a polymer** `molecular_weight` | g/mol | Calculated from the elution distribution and a calibration curve established with narrow standards (relative masses, as polystyrene equivalents for example) or by light scattering (absolute masses), according to ISO 16014. In conventional calibration, it is assumed that, at equal mass, the hydrodynamic volume is the same as that of the standard. | R3 |
| **Purity or selectivity (area percentage)** `purity` | % | Area percentage of a peak; equals a mass purity only if response factors are equal or corrected. | R1 |
| **Concentration of a compound in solution (product, residual reactant, released molecule)** `solution_concentration` | mmol/L | Read from the calibration (external or internal); used to calculate conversions, yields and selectivities in catalytic tests. | R1, R4 |
| **Amount of molecule loaded on a carrier** `bioactive_loading` | mg/g | Quantification of the molecule extracted from the carrier or remaining in the supernatant, relative to the carrier mass; assumes complete extraction or a closed mass balance. | R1 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Type of separation and instrument (GC, HPLC/UHPLC, ion chromatography, SEC) and coupling**<br/>`chromatography_type` |  | instrument | The type of separation determines what can be quantified (volatiles in GC, polar or thermolabile compounds in HPLC, ions in ion chromatography, molar masses in SEC) and the concentration ranges. The vocabulary files all these variants under a single technique: the variant must be named. | R1, R3 |
| **Column (stationary phase, length, internal diameter, particle size or film thickness, guard column)**<br/>`column` |  | instrument | The stationary phase and dimensions set the selectivity and efficiency: two compounds coeluting on a C18 column separate on another phase. Retention times transfer only to an identical column. Given in 5 of 6 v2 measurements. | R1, R2 |
| **Mobile phase (solvents, proportions, additives, pH) or carrier gas**<br/>`mobile_phase`<br/>*only if: liquid chromatography* |  | acquisition | In HPLC, the composition and pH of the mobile phase change the retention of ionizable compounds and the efficiency of electrospray ionization; additives (formic acid, ammonium acetate) condition the sensitivity in LC-MS. In GC, the carrier gas (He, H2, N2) sets the optimal efficiency. Given in 3 v2 measurements (off-grid). | R1, R2 |
| **Carrier gas (He, H2, N2) and its purity**<br/>`carrier_gas`<br/>*only if: gas chromatography* |  | acquisition | In HPLC, the composition and pH of the mobile phase change the retention of ionizable compounds and the efficiency of electrospray ionization; additives (formic acid, ammonium acetate) condition the sensitivity in LC-MS. In GC, the carrier gas (He, H2, N2) sets the optimal efficiency. Given in 3 v2 measurements (off-grid). | R1, R2 |
| **Elution program (solvent gradient or oven temperature program)**<br/>`elution_program` |  | acquisition | The mobile phase gradient in HPLC and the oven temperature ramp in GC determine retention times and resolution; without them, identification by retention time and isomer separation cannot be reproduced. Rarely detailed in materials papers. | R1 |
| **Detector (FID, TCD, UV at λ, refractive index, light scattering, mass spectrometer and analyzer)**<br/>`detector` |  | instrument | The response depends on the detector and the compound: an FID responds roughly to the number of carbons, UV only to chromophores, a TCD is needed for H2, CO, O2. Quantifying from areas assumes detector-specific response factors. Given in 5 of 6 v2 measurements. | R1, R3 |
| **Ionization source and polarity (ESI+, ESI−, APCI, 70 eV electron impact)**<br/>`ionization_mode`<br/>*only if: mass spectrometric detection* |  | acquisition | In mass spectrometry, the source and polarity determine which compounds are seen and in what form (molecular ion, adducts, fragments); electrospray ionization is very sensitive to the matrix effects studied by Matuszewski et al. Essential whenever there is coupling to mass spectrometry. Given in 1 v2 measurement (off-grid). | R2, R1 |
| **Transitions monitored in MRM (precursor ion, product ion, collision energy; quantification and confirmation)**<br/>`mrm_transitions`<br/>*only if: MS/MS in MRM mode* | m/z | acquisition | In LC-MS/MS, selectivity relies on the chosen transitions and on the ratio of quantifier to qualifier ions; the SANTE guideline makes it an identification criterion for residues. Essential for any MRM quantification. | R1 |
| **Preparation (sampling, filtration, QuEChERS-type extraction, clean-up, dilution, storage)**<br/>`sample_preparation` |  | sample | In a catalytic test, the catalyst must be removed and the reaction stopped at sampling; in residue analysis, extraction and clean-up set the recovery and matrix effect. Poor preparation gives biased concentrations despite perfect calibration. Given in 4 v2 measurements (off-grid). | R1, R2 |
| **Calibration (external standards in solvent or matrix, range, number of levels, response factors; molar mass standards in SEC)**<br/>`calibration` |  | calibration | The concentration is read from the calibration: a calibration in pure solvent applied to a matrix extract ignores the matrix effect, which the SANTE guideline requires to be assessed and compensated (matrix-matched calibration). In SEC, molar masses are relative to the standards (most often polystyrene) unless light scattering detection is used (ISO 16014). Given in 7 of 10 v2 rows. | R1, R3, R4 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Mobile phase or carrier gas flow rate**<br/>`flow_rate` | mL/min | acquisition | The flow rate sets the retention times and, in LC-MS, the desolvation efficiency of the source. Given in 2 v2 measurements (off-grid). | R1 |
| **Column temperature (HPLC, SEC) or injector and detector temperature (GC)**<br/>`measurement_temperature` | °C | acquisition | Retention varies with column temperature in HPLC, and SEC is run at controlled temperature (sometimes high for polyolefins); in GC, too low an injector temperature condenses heavy compounds. Given in 2 v2 measurements (off-grid). | R3, R1 |
| **Injected volume and injection mode (split, splitless in GC)**<br/>`injection_volume` | µL | acquisition | The injected volume and split ratio in GC set the amount reaching the detector, hence sensitivity and linearity; too large a volume distorts the peaks. Given in 1 v2 measurement (off-grid). | R1 |
| **Source conditions (drying gas and temperatures, capillary voltage, collision gas)**<br/>`ms_source_conditions` |  | acquisition | The electrospray response depends on these settings, which vary between instruments; they are mainly useful to reproduce a method on the same model. Given in 2 v2 measurements (off-grid). | R2 |
| **Internal standard (nature, amount, isotope-labeled standard)**<br/>`internal_standard` |  | calibration | An internal standard corrects injection and preparation variations; in LC-MS, an isotope-labeled analog also compensates for the matrix effect. In GC of catalytic products, it allows areas to be converted into amounts independently of the injected volume. | R2, R1 |
| **Matrix effect assessment (post-extraction addition, comparison of slopes)**<br/>`matrix_effect_assessment` | % | calibration | In electrospray, coextractives suppress or enhance analyte ionization; Matuszewski et al. propose comparing solutions spiked before and after extraction with neat standards to separate extraction recovery from matrix effect. Without this assessment, a residue concentration may be biased by several tens of percent. | R2, R1 |
| **Identification criteria (retention time window, ion ratio, library spectrum)**<br/>`identification_criteria` |  | data processing | Assigning a peak to a compound relies on agreement of the retention time with a standard and, in mass spectrometry, on the ions and their ratios; the SANTE guideline sets these criteria for residues. For unknown degradation products, a simple GC-MS library match is only a hypothesis. | R1 |
| **Replicates (injections, independent preparations)**<br/>`replicates` |  | acquisition | Precision (relative standard deviation) and detection limits are calculated from declared replicates; the SANTE guideline and ICH Q2(R2) make them validation elements. Rarely given in materials papers. | R1, R4 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: European guideline for validation and quality control of residue analysis by chromatography: calibration, matrix effect, apparent recovery, identification criteria (retention time, ions), limits of quantification. No chromatography handbook consulted in this batch.
- **R2**: Reference method to separate extraction recovery from matrix effect (spiking before and after extraction, neat standards); notions of absolute and relative matrix effect.
- **R3**: Principles of SEC: instrumentation, calibration with polymer standards or light scattering detection (part 5), calculation of average molar masses and distributions, test report. Full title reconstructed from the standards bodies' records: to be verified.
- **R4**: Validation: specificity, linearity, accuracy, precision, limits of detection and quantification.
- **R5**: IUPAC definitions of the limits of detection and quantification.

</details>
