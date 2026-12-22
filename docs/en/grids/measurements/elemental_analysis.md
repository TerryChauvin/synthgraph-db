<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/elemental_analysis.md">Français</a> · <a href="../../../es/grids/measurements/elemental_analysis.md">Español</a></p>

# Bulk elemental analysis (ICP-OES, ICP-MS, AAS, XRF, CHNS)

`elemental_analysis` · [Back to the measurement grids](README.md)

> Quantifies the elements in the whole sample, not just at the surface (ICP, AAS, XRF, CHNS).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 6 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | US EPA, SW-846 Test Method 3052: Microwave Assisted Acid Digestion of Siliceous and Organically Based Matrices, révision 0, December 1996. | standard | [link](https://www.epa.gov/sites/production/files/2015-12/documents/3052.pdf) | not yet |
| R2 | ISO 11885:2007, Water quality — Determination of selected elements by inductively coupled plasma optical emission spectrometry (ICP-OES), ISO, 2007. | standard | [link](https://www.boutique.afnor.org/en-gb/standard/nf-en-iso-11885/water-quality-determination-of-selected-elements-by-inductively-coupled-pla/fa133335/34100) | not yet |
| R3 | ISO 17294-2:2023, Water quality — Application of inductively coupled plasma mass spectrometry (ICP-MS) — Part 2: Determination of selected elements, ISO, 2023. | standard | [link](https://shop.standards.ie/en-ie/standards/iso-17294-2-2023-595578_saig_iso_iso_3329747) | not yet |
| R4 | Kuveke et al., An international study evaluating elemental analysis, ACS Central Science 8 (2022) 855–863. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acscentsci.2c00325) | not yet |
| R5 | ISO 12677:2011, Chemical analysis of refractory products by X-ray fluorescence (XRF) — Fused cast-bead method, ISO, 2011. | standard | [link](https://www.sis.se/en/produkter/glass-and-ceramics-industries/refractories/sseniso126772011/) | not yet |
| R6 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023. | standard | [link](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | not yet |
| R7 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommendation | [DOI](https://doi.org/10.1351/pac199567101699) | not yet |

## Explanation

Determination of the content of elements in the whole of a sample, not of its surface: by inductively coupled plasma optical emission or mass spectrometry (ICP-OES, ICP-MS) or atomic absorption (AAS) after dissolution, by X-ray fluorescence (XRF) on a fused bead or pellet, or by combustion and gas detection (CHNS/O analyzer). The concentrations measured in the solution or prepared solid are related to the sample mass through a chain of dilutions and a calibration. It is used to check stoichiometry, the loading of a metal on a support, the doping level, the organic composition of a hybrid and the concentrations released into solution.

**What the grid covers.** Included: ICP-OES, ICP-MS, flame and furnace AAS, laboratory XRF, CHNS/O analysis by combustion, determination of an element in a supernatant (leaching, release, adsorption) when the measurement is described. Excluded: EDS (microanalysis under a microscope, EDS grid), XPS (surface), volumetric titrations and colorimetric assays (UV_vis), thermal analysis (TGA), TOC (TOC_analysis grid).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Bulk elemental content or composition** `elemental_composition` | wt% or molar ratio | w = c·V·f/m (concentration read from the calibration × volume × dilutions / mass), then conversion into molar ratios to compare with the target formula. Assumptions: complete digestion, dry and homogeneous sample, matrix-matched calibration. For CHNS, the % C, H, N compared with calculated values; Kuveke et al. show that the usual tolerance of ±0.4% is often exceeded even for pure compounds. | R1, R2, R4 |
| **Concentration in a solution (leaching, release, supernatant)** `solution_concentration` | mg/L or µg/L | Direct reading from the calibration after dilution, with a declared limit of detection; a value below the limit of quantification must be reported as such and not as zero. | R3, R7 |
| **Purity or impurities** `purity` | wt% or ppm | Metallic impurity contents (ICP) or deviation of CHN % from theoretical values; agreement within ±0.4% is a usual criterion but not proof of purity according to Kuveke et al. | R4, R2 |
| **Loading of a molecule or grafted group estimated by elemental analysis** `bioactive_loading` | mmol/g | Difference in N, S or C content between bare and loaded support, divided by the number of atoms of the element per molecule. Assumptions: no other source of the element, samples dried in the same way. | R4 |
| **Average oxidation state by chemical titration** `oxidation_state` |  | Obtained by titration (iodometry, permanganate) or from the oxygen stoichiometry deduced from the composition; depends on the assumption of an exact cation composition. No method source identified in this batch (to be completed). |  |

## Settings

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Technique (ICP-OES, ICP-MS, AAS, XRF, CHNS) and instrument**<br/>`elemental_analysis_technique` |  | instrument | The techniques have neither the same detection limits (on the order of ng/L to µg/L in ICP-MS, much higher in ICP-OES and flame AAS, a few tenths of % in CHNS) nor the same interferences (spectral in ICP-OES, isobaric and polyatomic in ICP-MS, matrix effects in XRF). The vocabulary files all these techniques under elemental_analysis: the variant must be named, otherwise the stated accuracy cannot be assessed. | R2, R3, R5 |
| **Sample mass analyzed or digested**<br/>`sample_mass` | mg | sample | The content is calculated by w = c·V·f/m: without the mass, a solution concentration cannot be converted into wt%. Too small a mass (a few mg for CHNS) makes weighing and heterogeneity dominate the uncertainty; EPA 3052 limits the mass to 0.25–0.5 g to avoid overpressure in the vessels. Rarely given. | R1, R4 |
| **Drying or activation before weighing (temperature, duration, vacuum)**<br/>`pretreatment` |  | sample | Water and solvent retained in a porous or hygroscopic material (MOF, zeolite, hydroxide, carbon) distort all mass contents and the C/H/N ratios of a hybrid. Kuveke et al. show that inter-laboratory deviations on pure compounds often exceed ±0.4%: a poorly dried sample worsens them. Almost never specified. | R4 |
| **Dissolution (acids, H2O2, HF, alkaline fusion; microwave, temperature, duration; complete dissolution verified)**<br/>`digestion`<br/>*only if: solution analysis (ICP, AAS)* |  | sample | Incomplete digestion underestimates the elements of refractory phases: silica and silicates require HF (EPA 3052: nitric acid and about 3 mL of HF under microwaves), calcined alumina or zirconia resist aqua regia, support carbon may trap metals. Some elements are lost by volatilization (Hg, As, B, Si in HF medium). The digestion is given in only 4 of 17 v2 measurements. | R1, R2 |
| **Calibration (standards, range, matrix matching, standard additions, certified reference material)**<br/>`calibration` |  | calibration | The concentration is read from a calibration line: its range must bracket the samples, and standards without the acid or salt matrix of the digestion cause nebulization and ionization biases. Accuracy is checked on a certified reference material or by standard additions. The calibration is given in only 3 of 17 v2 measurements. | R2, R3, R7 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Final volume and dilution factors**<br/>`dilution_factor` | mL | sample | Digestion solutions are diluted to fit the calibration range and reduce the salt and acid load on the plasma; each dilution multiplies the uncertainty. Dilutions are part of the content calculation and are rarely given. | R2, R3 |
| **Emission line (ICP-OES, AAS) or isotope measured (ICP-MS), collision or reaction cell mode**<br/>`analytical_line_or_isotope` | nm or m/z | acquisition | Each element has several lines or isotopes, unequally exposed to interferences: in ICP-OES, an Fe line may overlap that of a dopant; in ICP-MS, ArO+ interferes with 56Fe and ArCl+ with 75As, hence the use of collision cells. ISO 11885 and ISO 17294-2 govern the choice and correction. Rarely given in materials papers. | R2, R3 |
| **Internal standard (Y, Sc, In, Rh…) added to all solutions**<br/>`internal_standard` |  | calibration | An element absent from the sample, added at constant concentration to standards, blanks and samples, corrects plasma drift and matrix effects; ISO 17294-2 describes its use in ICP-MS. It must be chosen close to the analyte in mass or excitation energy. | R3 |
| **Replicates (independent digestions, readings) and method blanks**<br/>`replicates` |  | acquisition | Repeated digestions reveal heterogeneity and losses; method blanks (acids, vessels) measure contamination, especially for Na, K, Ca, Zn, Fe at trace level. The limit of detection is calculated from these blanks (Currie). Given in 2 v2 measurements (off-grid). | R7, R6, R4 |
| **XRF preparation (fused bead: flux and ratio; pressed pellet; loss on ignition)**<br/>`sample_preparation` |  | sample | In XRF, the fused bead (ISO 12677) removes grain and mineralogical effects, at the cost of dilution; a pressed pellet is more sensitive but depends on grain size. The loss on ignition must be determined to close the composition to 100%. Essential when XRF is used. | R5 |
| **CHNS/O analysis: combustion temperature, additives (V2O5, WO3), organic standard, number of measurements**<br/>`combustion_conditions` | °C | acquisition | Inorganic materials rich in metals or carbides burn poorly and retain carbon or sulfur (carbonates, sulfates); a combustion additive and a standard close to the matrix limit these deviations. Kuveke et al. show that among 18 providers, results on pure compounds often fall outside ±0.4%, which sets a limit to the precision of deduced formulas. Essential for a formula derived from CHNS. | R4 |

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Total microwave digestion (HNO3 with HF, HCl or H2O2) of siliceous and organic matrices; mass limits and pressure precautions, glassware forbidden with HF.
- **R2**: Reference ICP-OES method (waters, transposed to digestates): choice of lines, spectral interferences, calibration. Title taken from the AFNOR record (NF EN ISO 11885); edition in force to be verified.
- **R3**: Validated ICP-MS method: settings, mass calibration, internal standard, interferences, sensitivity. Full title reconstructed from the distributor's record: to be verified.
- **R4**: Five pure organic compounds analyzed for CHN by 18 providers: scatter often outside the ±0.4% tolerance required by journals; several publishers have since dropped this criterion. Only the first author recorded.
- **R5**: XRF on fused beads of raw materials and refractory and technical ceramic products (0.01 to 99%): fusion with flux, calibration, inter-element corrections, loss on ignition; does not cover non-oxides.
- **R6**: Method validation: accuracy, precision, linearity, limits of detection and quantification.
- **R7**: IUPAC definitions of calibration, blank and limits of detection and quantification.

</details>
