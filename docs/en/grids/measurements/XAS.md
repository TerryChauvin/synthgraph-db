<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/XAS.md">Français</a> · <a href="../../../es/grids/measurements/XAS.md">Español</a></p>

# X-ray absorption spectroscopy (XANES and EXAFS)

`XAS` · [Back to the measurement grids](README.md)

> Gives the oxidation state and neighbors of a chosen element, most often at a synchrotron.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 8 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Newville M., Fundamentals of XAFS, Reviews in Mineralogy and Geochemistry 78 (2014) 33–74. | review | [DOI](https://doi.org/10.2138/rmg.2014.78.2) | not yet |
| R2 | Calvin S., XAFS for Everyone, CRC Press, 2013. | reference book | [link](https://www.crcpress.com/9781439878637) | not yet |
| R3 | Ravel B., Newville M., ATHENA, ARTEMIS, HEPHAESTUS: data analysis for X-ray absorption spectroscopy using IFEFFIT, Journal of Synchrotron Radiation 12 (2005) 537–541. | seminal article | [DOI](https://doi.org/10.1107/S0909049505012719) | not yet |
| R4 | International XAFS Society, Report of the International XAFS Society Standards and Criteria Committee, adopté le 25 July 2000. | recommendation | [link](https://docs.xrayabsorption.org/StandardsCriteria_Reports/StandardsCriteria_2000.pdf) | not yet |
| R5 | International XAFS Society Standards and Criteria Committee, Error Reporting Recommendations: A Report, adopté le 26 July 2000. | recommendation | [link](https://docs.xrayabsorption.org/StandardsCriteria_Reports/SC00_error_reporting.pdf) | not yet |
| R6 | Kraft S., Stümpel J., Becker P., Kuetgens U., High resolution x-ray absorption spectroscopy with absolute energy calibration for the determination of absorption edge energies, Review of Scientific Instruments 67 (1996) 681–687. | article on the effect of a parameter | [DOI](https://doi.org/10.1063/1.1146657) | not yet |

## Explanation

The absorption coefficient μ(E) of an element is measured by scanning the X-ray photon energy (most often synchrotron radiation) around and above an absorption edge (K, L3…). The edge region (XANES, a few tens of eV) informs about oxidation state and coordination geometry; the oscillations beyond it (EXAFS, up to several hundred eV) give, by fitting to calculated scattering paths, the number of neighbors, the distances and the disorder around the absorbing atom. The measurement averages over all atoms of the probed element, crystalline or not.

**What the grid covers.** Included: XANES and EXAFS in transmission, fluorescence or electron yield, in situ and operando measurements, laboratory spectra. Excluded: XPS (photoemission, surface), total scattering and PDF (total_scattering_pdf grid), XMCD and RIXS (to be treated as variants if they appear). Bulk composition is measured by elemental_analysis, not by the edge step.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Feature of a XANES or EXAFS spectrum (pre-edge, white line, coordination number, distance, σ²)** `xas_feature` | eV, Å, dimensionless | XANES: position and area of the pre-edge, position and height of the white line after normalization. EXAFS: N, R, σ² and ΔE0 obtained by fitting χ(k) with the EXAFS equation on calculated paths (FEFF). Assumptions: relevant structural model, S0² transferable from the reference, harmonic vibrations; N and σ² correlated, typical uncertainties of 10 to 20% on N. A distance read directly on the Fourier transform is not an interatomic distance (phase shift). | R1, R3, R5 |
| **Mean oxidation state of the absorbing element** `oxidation_state` |  | Interpolation of the edge position (E0 defined consistently) between references of known states, or linear combination of reference spectra. Assumptions: linear relation between edge position and oxidation state at comparable geometry (coordination changes also shift the edge), common energy calibration. Gives an average over all atoms of the element. | R2, R1, R6 |
| **Evidence of oxygen vacancies around the metal** `oxygen_vacancy_evidence` |  | Decrease of the fitted metal–oxygen coordination number or change in pre-edge shape. Strong assumption: N is correlated with σ² and S0², and a decrease of N may reflect disorder or particle size (surface atoms) rather than vacancies; to be checked against another piece of evidence. | R1, R5 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Element and edge measured (K, L3, L2…)**<br/>`edge` |  | acquisition | The edge sets the energy, penetration depth and nature of the transitions: a 3d metal K edge probes p states (quadrupolar and dipolar pre-edge depending on centrosymmetry), an L3 edge directly probes d states. Spectra of two edges of the same element cannot be compared. The edge is always given in the v2 sample (5 measurements out of 5). | R1, R2 |
| **Beamline, ring and source (bending magnet, undulator), or laboratory source**<br/>`beamline` |  | instrument | The beamline sets the flux, energy resolution, beam size and available detectors; it is the shortest way to describe the instrument when the rest is missing. Two different beamlines give slightly different spectral shapes for the same reference foil, hence the value of naming it. It is given in 4 v2 measurements out of 5. | R4, R1 |
| **Detection mode (transmission, fluorescence with detector type, total electron yield)**<br/>`xas_detection_mode` |  | acquisition | Transmission suits concentrated samples of suitable thickness; fluorescence suits dilute elements, but suffers from self-absorption on concentrated samples, which damps the EXAFS oscillations and the white line; electron yield probes only a few nanometers of surface. The same material can thus give different coordination numbers depending on the mode. The mode is often given, but not the detector or the self-absorption correction. | R1, R2 |
| **Preparation (pellet diluted in BN or cellulose, mass, thickness or target edge step, uniformity, in situ cell)**<br/>`sample_preparation` |  | sample | In transmission, an edge step Δμt close to 1 and a total absorption μt below about 4 are needed, over a uniform thickness without holes; grains that are too coarse or an inhomogeneous pellet distort the EXAFS amplitude (thickness effect). Newville gives the order of magnitude of the useful thickness (7 µm for Fe metal, 10 to 25 µm for many oxides). Preparation is described in only 3 v2 measurements out of 5. | R1, R2 |
| **Energy calibration (reference foil measured simultaneously, assigned energy, criterion: first inflection point)**<br/>`calibration_reference` | eV | calibration | The edge position serves to deduce the oxidation state, with shifts of 1 to 3 eV per unit of charge: a monochromator drift of a few tenths of an eV is enough to distort the conclusion. The usual practice is to measure a metal foil at the same time and set its first inflection point to a tabulated value; the tabulated values themselves vary (Kraft et al. find for example 7110.75 eV for the Fe foil, different from old tables). The reference and the value adopted must therefore be given; calibration is cited as an off-grid setting in 6 v2 measurements. | R6, R3, R1 |
| **Energy and k ranges (maximum usable k)**<br/>`scan_range` | eV or Å−1 | acquisition | The k range sets the distance resolution (ΔR ≈ π/2Δk) and the number of adjustable parameters (Nidp ≈ 2ΔkΔR/π): two close distances can only be separated with a sufficient maximum k (12–14 Å−1). A spectrum stopping at 10 Å−1 does not allow the same conclusions. The range is often given only for the Fourier transform, not for the acquisition. | R1, R5 |
| **Normalization (pre-edge and post-edge ranges, polynomial order, definition of E0)**<br/>`xas_normalization` | eV | data processing | The white line height, pre-edge intensity and fractions obtained by linear combination depend on the pre-edge and post-edge lines chosen; E0 (first inflection point, half the edge step, or maximum of the derivative) changes by 1 to 2 eV with the definition. An edge position given without its definition cannot be compared with another. These choices are almost always omitted. | R1, R3 |
| **Fourier transform (k range, k^n weighting, window and dk, fitted R range)**<br/>`ft_window`<br/>*only if: EXAFS analysis* | Å−1, Å | data processing | The shape and position of the \|χ(R)\| peaks depend on the weighting (k1, k2, k3) and on the window; distances read on the transform are shifted by 0.3 to 0.5 Å by the phase and are not interatomic distances. The fitted range sets the number of independent points. The IXAS recommendations ask for these ranges to be reported; they are often missing. | R5, R1 |
| **EXAFS fit (structural model and FEFF paths, S0² and its source, free and constrained parameters, Nidp, R factor, reduced χ²) or XANES linear combination**<br/>`fitting`<br/>*only if: EXAFS analysis or linear combination* |  | data processing | Coordination numbers depend on S0² (fixed on a reference or fitted) and are correlated with σ²; distances depend on ΔE0. A fit with more free parameters than independent points is meaningless, hence the IXAS request to report the R factor, reduced χ² and uncertainties. The fit is mentioned in 11 v2 rows, but rarely with its constraints. | R5, R3, R1 |
| **Reference compounds (oxides, salts, metal foil) measured under the same conditions**<br/>`reference_compounds`<br/>*only if: comparison with reference compounds* |  | calibration | The oxidation state is deduced by placing the sample edge between those of references of known state, and linear combinations require references for all species present; a missing reference, or one measured on another beamline, distorts the fractions. The choice of references is rarely justified in materials papers. | R2, R1 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Monochromator (crystal and reflection, for example Si(111) or Si(311))**<br/>`monochromator` |  | instrument | The crystal reflection sets the energy resolution: Si(311) resolves pre-edges better than Si(111), at the cost of flux. Pre-edge intensities and widths, used to judge site symmetry and oxidation state, depend on this resolution, as Kraft et al. show with a four-reflection monochromator. It is rarely given, the beamline serving as an implicit indication. | R6, R1 |
| **Harmonic rejection (mirrors, detuning of the second crystal)**<br/>`harmonic_rejection` |  | instrument | Harmonics (often the third with Si(111)) pass through the sample without being absorbed at the edge: they reduce the apparent amplitude of the EXAFS oscillations and the white line height, leading to underestimated coordination numbers. Newville lists it among the systematic errors that degrade EXAFS. Rarely reported outside specialist papers. | R1 |
| **Measurement temperature**<br/>`measurement_temperature` | K | acquisition | Thermal disorder increases the Debye-Waller factor σ² and damps the oscillations at high k; a measurement at 10–80 K reveals distant shells no longer seen at room temperature. Since σ² and the coordination number are strongly correlated in the fit, comparing two samples measured at different temperatures can suggest a change in coordination. | R1, R2 |
| **Atmosphere or in situ conditions during measurement (air, gas, potential, cell)**<br/>`atmosphere` |  | sample | A reduced catalyst or a lithiated electrode oxidizes in air within minutes, and the intense beam of an undulator can reduce some ions (photoreduction). The measured oxidation state is that of the material only together with its measurement conditions; in situ measurements must give the gas, temperature and cell. | R1, R4 |
| **Sampling step (pre-edge, XANES, EXAFS) and counting time**<br/>`scan_step` | eV | acquisition | A step of 0.2 to 0.5 eV is needed in the XANES to describe pre-edges; a coarser step smooths out details. In the EXAFS, sampling is usually constant in k (about 0.05 Å−1) and counting time increases with k to compensate for damping. These choices set the noise at high k, hence the reliability of distant shells. | R1 |
| **Number of spectra averaged and check of their reproducibility**<br/>`number_of_scans` |  | acquisition | Averaging several scans reduces statistical noise, and comparing successive scans reveals a drift or a photoreduction under the beam. ATHENA provides alignment and merging with point-by-point standard deviation for this purpose. The number of scans is rarely given. | R3, R1 |
| **Extraction of χ(k) (algorithm, Rbkg, k-weighting, spline range)**<br/>`exafs_background_removal` | Å | data processing | The subtracted atomic background (AUTOBK spline with an Rbkg radius typically about 1 Å) determines what remains at low R: too large an Rbkg eats into the first shell, too small a one leaves spurious peaks. The choice is described by Ravel and Newville for ATHENA; it determines the amplitude of the first shell. | R3, R1 |
| **Processing and calculation software (ATHENA, ARTEMIS, Larch, FEFF version)**<br/>`software` |  | data processing | Normalization and background algorithms and theoretical paths change from one software or FEFF version to another; Ravel and Newville insist on full publication of analysis parameters so that a third party can redo it. The software is often cited, the FEFF version rarely. | R3 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference chapter (accessible author preprint): principle, EXAFS equation, measurement modes, sample preparation in transmission (Δμt ≈ 1, μt < 4), systematic errors, analysis. Serves as background for the whole grid.
- **R2**: Complete XANES and EXAFS manual (preparation, modes, references, fitting, case studies); second edition in 2024.
- **R3**: Reference software for calibration, alignment, merging, normalization, background extraction and fitting on FEFF paths; argues for full publication of analysis parameters.
- **R4**: Recommendations of the learned society on beamlines, data analysis and reporting of XAFS measurements.
- **R5**: Common terminology and methods for estimating and reporting uncertainties of EXAFS fits (independent points, R factor, reduced χ²).
- **R6**: Absolute energy calibration and re-measurement of the edge energies of metal foils; shows deviations from tabulated values and the effect of monochromator resolution.

</details>
