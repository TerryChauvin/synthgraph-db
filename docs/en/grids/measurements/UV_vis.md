<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/UV_vis.md">Français</a> · <a href="../../../es/grids/measurements/UV_vis.md">Español</a></p>

# UV-visible spectroscopy (solution absorption, film transmission, powder diffuse reflectance)

`UV_vis` · [Back to the measurement grids](README.md)

> Measures absorbed or reflected light, and allows the band gap to be estimated.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 8 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Tauc J., Grigorovici R., Vancu A., Optical properties and electronic structure of amorphous germanium, physica status solidi (b) 15 (1966) 627–637. | seminal article | [DOI](https://doi.org/10.1002/pssb.19660150224) | not yet |
| R2 | Zanatta A. R., Revisiting the optical bandgap of semiconductors and the proposal of a unified methodology to its determination, Scientific Reports 9 (2019) 11225. | review | [DOI](https://doi.org/10.1038/s41598-019-47670-y) | not yet |
| R3 | Makuła P., Pacia M., Macyk W., How to correctly determine the band gap energy of modified semiconductor photocatalysts based on UV–Vis spectra, Journal of Physical Chemistry Letters 9 (2018) 6814–6817. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.jpclett.8b02892) | not yet |
| R4 | Kubelka P., Munk F., Ein Beitrag zur Optik der Farbanstriche, Zeitschrift für technische Physik 12 (1931) 593–601. | seminal article | no link | not yet |
| R5 | Escobedo-Morales A. et al., Automated method for the determination of the band gap energy of pure and mixed powder samples using diffuse reflectance spectroscopy, Heliyon 5 (2019) e01505. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.heliyon.2019.e01505) | not yet |
| R6 | Viezbicke B. D., Patel S., Davis B. E., Birnie D. P., Evaluation of the Tauc method for optical absorption edge determination: ZnO thin films as a model system, physica status solidi (b) 252 (2015) 1700–1710. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/pssb.201552007) | not yet |
| R7 | ASTM E275-08(2022), Standard Practice for Describing and Measuring Performance of Ultraviolet and Visible Spectrophotometers, ASTM International, 2022. | standard | [link](https://store.astm.org/e0275-08r22.html) | not yet |
| R8 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 June 2024, Agence européenne des médicaments). | standard | [link](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | not yet |
| R9 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommendation | [DOI](https://doi.org/10.1351/pac199567101699) | not yet |

## Explanation

The fraction of light transmitted or reflected by the sample is measured between about 200 and 800 nm (often up to 2500 nm), giving the absorbance, the absorption coefficient or a remission function. The bands inform about electronic transitions (band edge of a semiconductor, plasmon of a metal nanoparticle, d-d transitions, charge transfer, molecular chromophores); in solution, the Beer-Lambert law relates absorbance to concentration. The optical band gap is obtained from the absorption edge by the Tauc method, on transmission data or diffuse reflectance data transformed by Kubelka-Munk.

**What the grid covers.** Included: absorption of solutions and colloidal dispersions, transmission and reflection of films, diffuse reflectance of powders with an integrating sphere, colorimetric assays and concentration monitoring (degradation, adsorption, release) when the measurement itself is described. Excluded: photoluminescence (PL grid), ellipsometry (to be treated as a variant), measurement of the photocatalytic activity itself (catalytic_test grid, which refers here for the assay).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Optical band gap** `band_gap` | eV | Intercept on the energy axis of the line fitted to the linear part of (αhν)^(1/n) or (F(R)hν)^(1/n) versus hν (Tauc 1966). Assumptions: parabolic bands, known transition type, F(R) proportional to α (constant scattering, thick layer), a single absorbing phase or suitable baseline (Makuła et al., Escobedo-Morales et al.). Zanatta proposes a sigmoid fit of the absorption spectrum, less sensitive to the choice of range. | R1, R3, R5, R2 |
| **Absorption maximum or edge** `absorption_peak` | nm | Direct reading of the maximum (plasmon, exciton, chromophore) or of the inflection point of the edge. Assumptions: absorbance within the instrument's linear range, no instrumental step at lamp or detector changeover, medium specified. | R7 |
| **Transmittance or reflectance** `transmittance_reflectance` | % | Ratio of the transmitted (or reflected) signal to the reference signal (blank, reflectance standard), at one wavelength or averaged over a range (for example visible). The value depends on the geometry (total or specular) and on the standard. | R7, R4 |
| **Urbach energy** `urbach_energy` | meV | Inverse of the slope of ln(α) versus hν in the sub-gap tail: α = α0 exp(hν/Eu). Assumption of an exponential tail of density of states; requires absolute α (known thickness) and a range free of discrete defect absorption. Zanatta also relates edge broadening to disorder. | R2, R6 |
| **Refractive index of a film** `refractive_index` |  | Obtained from the interference fringes of the transmission spectrum of a film of uniform thickness on a transparent substrate, or from the combination of transmission and reflection. Assumptions: homogeneous, non-scattering film, known thickness. No method source was recorded in this batch (to be completed). |  |
| **Optical conductivity** `optical_conductivity` | s−1 | Calculated from the absorption coefficient and the refractive index (σ = αnc/4π in Gaussian units). Depends on two quantities that are themselves derived; meaningful only with absolute α. No method source recorded in this batch (to be completed). |  |
| **Concentration determined in solution (dye, ion, released molecule)** `solution_concentration` | mg/L or mol/L | Absorbance at the maximum converted by a calibration line (Beer-Lambert law A = εlc) established on standards in the same matrix. Assumptions: linearity over the range, no spectral interference from the material (remaining particles, degradation products absorbing at the same wavelength). | R8, R7 |
| **Limit of detection of a spectrophotometric assay** `limit_of_detection` | mol/L | Usually 3.3σ/S, where σ is the standard deviation of the blank or of the regression residuals and S the slope of the calibration, or a signal-to-noise ratio of 3; Currie (IUPAC) defines the quantities and the role of the blank. The number of blank replicates must be given. | R9, R8 |
| **Limit of quantification** `limit_of_quantification` | mol/L | Usually 10σ/S or a signal-to-noise ratio of 10 (ICH Q2(R2)); same calculation and same assumptions as the limit of detection. | R8, R9 |
| **Linear range of the calibration** `linear_range` | mol/L | Concentration range over which the response remains linear, judged from the residuals and not from R² alone; bounded at the top by absorbance saturation. | R8 |
| **Sensitivity (calibration slope)** `analytical_sensitivity` | L/mol | Slope of the absorbance–concentration line, equal to εl if the Beer-Lambert law applies. | R8, R9 |
| **Recovery of an assay** `analytical_recovery` | % | Amount found over amount added in a spiked matrix, in %. Measures accuracy in the real matrix; to be given with the spiking level and the number of replicates. | R8 |
| **Tolerance to interfering species** `interference_tolerance` | molar ratio | Maximum concentration of a coexisting species that changes the response by less than a threshold set by the author (often ±5%); the threshold must be specified. | R8 |
| **Amount of molecule loaded on a support, by analysis of the supernatant** `bioactive_loading` | mg/g | Difference between the initial amount and the amount remaining in the supernatant, determined by absorbance, referred to the mass of support. Assumptions: no loss by adsorption on glassware or degradation, complete separation of the solid before measurement. | R8 |
| **Stability (absorbance or plasmon band over time)** `retention_stability` | % | Ratio of the absorbance or band position after a time or treatment to the initial value; same cuvette, same dilution, same blank. | R7 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Measurement mode (absorbance in a cuvette, total transmission, specular reflection, diffuse reflectance with a sphere)**<br/>`uv_vis_measurement_mode` |  | acquisition | A powder is properly measured only in diffuse reflectance: an 'absorbance' spectrum of a suspension mixes absorption and scattering, which shifts and broadens the edge. A film is measured in transmission (and reflection) to obtain the absorption coefficient. The conversion to a band gap (Tauc on α, or on the Kubelka-Munk function) depends on this mode; it is rarely stated clearly. | R3, R4, R6 |
| **Preparation (solution or dispersion, film on a substrate, powder packed or diluted in BaSO4)**<br/>`sample_preparation` |  | sample | In diffuse reflectance, Kubelka-Munk theory assumes a layer of infinite thickness and a constant scattering coefficient; too thin a layer or an undiluted, strongly absorbing powder falls outside this framework. For a film, the substrate (glass, quartz, FTO) absorbs below 300–350 nm and masks the edge of wide-band-gap oxides. The preparation is given in 19 v2 measurements out of 45. | R5, R4 |
| **Reflectance standard (BaSO4, Spectralon, MgO) for diffuse reflectance**<br/>`reflectance_standard`<br/>*only if: diffuse reflectance* |  | calibration | The reflectance of a powder is measured relative to a blank assumed to reflect 100%; an aged or UV-absorbing blank (damp BaSO4, carbonated MgO) distorts the reflectance precisely where the edge of oxides lies. The same standard often serves as diluent, which changes the remission function. It is given in a minority of papers. | R4, R5 |
| **Optical path (cuvette) or film thickness**<br/>`optical_path_length`<br/>*only if: transmission measurement of a solution or dispersion* | cm or nm | sample | The absorption coefficient of a film is calculated as α = 2.303·A/d: without the thickness d, the Tauc plot has no absolute scale and the published absorption coefficient is not reproducible. In solution, the path (usually 1 cm) enters the Beer-Lambert law and any extinction coefficient. Given in 4 v2 measurements (off-grid). | R6, R2 |
| **Concentration of the measured sample (solution, dispersion) or proportion in the diluent**<br/>`concentration`<br/>*only if: transmission measurement of a solution or dispersion* | mg/mL or mol/L | sample | The Beer-Lambert law is linear only over a limited absorbance range (typically 0.1 to 1); beyond it, the instrument's stray light flattens the bands and shifts the maxima. For a dispersion, the concentration sets the share of scattering. In an assay, it also determines the calibration range. Given in 1 v2 measurement (off-grid). | R7, R8 |
| **Band gap extraction method (Tauc on α or on F(R), exponent and transition type, other method)**<br/>`band_gap_method`<br/>*only if: band gap reported* |  | data processing | The Tauc method plots (αhν)^(1/n) versus hν with n = 1/2 for a direct allowed transition and n = 2 for an indirect one: choosing the wrong exponent changes the band gap by several tenths of an eV. For powders, α is replaced by the Kubelka-Munk function F(R) = (1 − R)²/2R, assuming a constant scattering coefficient. Makuła et al. show that a modified photocatalyst (sensitized, doped, composite) requires the absorption of the added phase to be treated before extrapolation. The method is given in 17 v2 measurements out of 45, the transition type more rarely. | R1, R2, R5, R3 |
| **Energy range of the extrapolated line and treatment of the Urbach tail**<br/>`tauc_fit_range`<br/>*only if: band gap reported* | eV | data processing | The extrapolated value depends on the linear segment chosen: Viezbicke et al., refitting more than a hundred published Tauc plots for ZnO, find a scatter that narrows only for curves with a sharp edge, and propose a fit quality criterion. A sub-gap absorption tail (defects, disorder) or a second phase calls for a baseline, as Escobedo-Morales et al. show for powder mixtures. This range is almost never given. | R6, R5, R2 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrophotometer (manufacturer, model, single or double beam) and accessory (integrating sphere)**<br/>`instrument_model` |  | instrument | Spectrophotometers change lamp (deuterium/halogen, around 320–350 nm) and detector (photomultiplier/InGaAs or PbS, around 800–860 nm) during a scan: steps or false bands appear at these wavelengths and are sometimes interpreted. The integrating sphere (diameter, coating) sets the quality of diffuse reflectance measurements. ASTM E275 describes how to check spectrophotometer performance. | R7, R4 |
| **Blank or baseline (solvent, bare substrate, precursor solution)**<br/>`blank_reference` |  | calibration | In solution, the blank removes the absorption of the solvent and cuvette; for a film, measuring the bare substrate isolates the layer. A poorly chosen blank (water for a dispersion in a buffer, solution without the chromogen for an assay) offsets the whole calibration curve. Stated in 1 v2 measurement (off-grid). | R7 |
| **Scanned wavelength range**<br/>`wavelength_range` | nm | acquisition | The range must include the whole absorption edge and a transparent reference region beyond it; a scan stopping at 200 nm for an aqueous solution or at 300 nm because of the substrate does not allow the Tauc line to be placed correctly. Given in 17 v2 measurements out of 45. | R2, R6 |
| **Step and scan speed**<br/>`scan_step` | nm | acquisition | A 1 nm step is enough for an absorption edge; too fast a scan with a long time constant shifts narrow bands (plasmon, nanocrystal excitons) in the scan direction. Given in 4 v2 measurements (off-grid). | R7 |
| **Slit width (spectral bandwidth)**<br/>`spectral_resolution` | nm | instrument | A wide slit increases the signal but broadens narrow bands and rounds the absorption edge, which shifts the apparent band gap to lower energies. It matters mostly for nanocrystal excitons and narrow plasmon bands. | R7 |
| **Solvent or dispersion medium**<br/>`dispersant` |  | sample | The position of a plasmon band depends on the index of the medium, that of a charge-transfer band or a dye on polarity and pH; the solvent also sets the lower transparency limit (water near 190 nm, toluene near 285 nm). Comparing maxima between papers requires the same medium. | R7 |
| **Measurement temperature**<br/>`measurement_temperature` | °C | acquisition | The band gap of semiconductors decreases as temperature rises, and chemical equilibria monitored by colorimetry depend on temperature. It is given in 4 v2 measurements (off-grid), mostly for assays. | R6 |
| **Software or fitting procedure**<br/>`software` |  | data processing | Automatic procedures (GapExtractor, Zanatta's sigmoid fit) reduce the arbitrariness in choosing the line; citing them allows the calculation to be redone. Given in 1 v2 measurement (off-grid). | R5, R2 |

<details>
<summary>What each source contributes (9)</summary>

- **R1**: Founding article of the so-called Tauc plot for extracting an optical band gap from the absorption edge.
- **R2**: Critique of α² and α^1/2 extrapolations and proposal of a sigmoid (Boltzmann) fit applicable to direct, indirect and amorphous gaps; relates edge width to disorder.
- **R3**: Shows the error made by extrapolating the Tauc plot of a modified photocatalyst without accounting for the added absorption; procedure with a baseline.
- **R4**: Two-constant theory (absorption, scattering) of the reflection of a scattering layer, the origin of the function F(R) = (1 − R)²/2R used for powders.
- **R5**: Shows that simple Tauc extrapolation is unsuitable for samples with several absorbing phases; proposes a baseline and an algorithm (GapExtractor) tested on ZnO-Al2O3, ZnO-CoO and ZnO-CdO. Only the first author was recorded: full list to be completed.
- **R6**: Refitting of many published Tauc plots for ZnO: scatter of gaps according to the line range and the edge shape, fit quality criterion.
- **R7**: Description of spectrophotometric performance requirements and verification of an instrument's suitability for a given method; aimed mainly at dispersive transmission spectrophotometers, not diffuse reflectance, and is not a rigorous intercomparison test.
- **R8**: Guideline for validation of an analytical method: specificity, linearity and range, accuracy, precision, limits of detection and quantification.
- **R9**: IUPAC definitions of detection and quantification capabilities, calibration and the role of the blank.

</details>
