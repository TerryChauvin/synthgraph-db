<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/EDS.md">Français</a> · <a href="../../../es/grids/measurements/EDS.md">Español</a></p>

# Energy-dispersive X-ray spectroscopy (EDS/EDX) in SEM and TEM

`EDS` · [Back to the measurement grids](README.md)

> Identifies and quantifies the elements of an area viewed in the electron microscope.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 10 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| D1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | reference book | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | not yet |
| D2 | ISO 22309:2011, Microbeam analysis — Quantitative analysis using energy-dispersive spectrometry (EDS) for elements with an atomic number of 11 (Na) or above, 2e éd. | standard | [link](https://www.iso.org/standard/57850.html) | not yet |
| D3 | Newbury D. E., Ritchie N. W. M., Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35 (2013). | article on the effect of a parameter | [DOI](https://doi.org/10.1002/sca.21041) | not yet |
| D4 | Cliff G., Lorimer G. W., The quantitative analysis of thin specimens, Journal of Microscopy 103 (1975) 203–207. | seminal article | no link | not yet |
| D6 | ISO 15632:2021, Microbeam analysis — Selected instrumental performance parameters for the specification and checking of energy-dispersive X-ray spectrometers. | standard | [link](https://webstore.ansi.org/standards/iso/iso167002016) | not yet |
| D7 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | review | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | not yet |

## Explanation

The electron beam of a SEM, TEM or STEM ionizes the inner shells of atoms; the characteristic X-rays emitted (K, L, M lines) are collected by a semiconductor detector (today mostly a silicon drift detector, SDD) that measures their energy. The lines identify the elements, and their intensities give, after correction, the composition (in weight or atomic percent) at a point, over an area, along a line or as a map. On a bulk sample in SEM, quantification goes through matrix corrections (ZAF, φ(ρz)); on a thin foil in TEM, through the Cliff-Lorimer ratio or the ζ method.

**What the grid covers.** Included: point, area, line and map EDS analyses in SEM and TEM/STEM, qualitative or quantitative, with or without standards. Excluded: wavelength-dispersive spectrometry (WDS, microprobe), EELS, X-ray fluorescence (XRF, filed under elemental_analysis) and XPS. The settings of the associated imaging belong to the SEM and TEM grids.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Local or average elemental composition (weight or atomic percent, atomic ratios, mapping)** `elemental_composition` | wt %; at % | Net line intensities (after subtraction of the bremsstrahlung background and deconvolution of overlaps) converted into concentrations by ZAF or φ(ρz) matrix corrections in SEM, or by k-factors (C_A/C_B = k_AB·I_A/I_B, Cliff-Lorimer) in TEM; quantitative for Z ≥ 11 on a flat, homogeneous surface, semi-quantitative for light elements and rough samples. A map informs about distribution, not about a precise content per pixel. | D2, D3, D4, D1 |
| **Absence of detectable foreign elements** `purity` |  | Absence of lines of other elements above the detection limit (on the order of 0.1 to 1 wt % depending on the element and counting time); the lines of the support (Cu from the grid, Si from the substrate, Au from the metal coating) must be explicitly excluded. | D2, D1 |

## Settings

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Accelerating voltage**<br/>`accelerating_voltage` | kV | acquisition | A line is excited efficiently only if the electron energy clearly exceeds its critical energy: at 5 kV the K lines of transition metals are not excited and L lines, often overlapping, must be used; at 20 kV the analyzed volume exceeds a micrometer and includes the substrate under a thin film or a small particle. Stated in 9 v2 measurements out of 31. | D1, D3 |
| **State of the analyzed sample: polished flat surface, pressed powder, isolated particles, film on a substrate, thin foil and its thickness**<br/>`specimen_geometry` |  | sample | Matrix corrections assume a flat, polished surface that is homogeneous over the whole interaction volume; on a rough powder, a particle smaller than this volume or a thin film, standard quantification is wrong and often gives aberrant totals and ratios. ISO 22309 and Newbury & Ritchie insist on this condition, which most materials chemistry papers ignore. | D2, D3 |
| **Conductive coating: nature and thickness (carbon, gold, platinum)**<br/>`conductive_coating`<br/>*only if: non-conductive sample* | nm | sample | The conductive layer absorbs part of the low-energy X-rays, adds its own lines (Au M, Pt M overlapping P K and Zr L) and rules out determining the coating element (carbon). The coating must be identical on standards and sample for a standards-based analysis. | D1, D2 |
| **Type and size of the analyzed region: point, area (dimensions), line, map (pixels, dwell time per pixel), number of regions**<br/>`analysis_area` | µm | acquisition | A point analysis on a chosen particle does not describe the average composition of a heterogeneous powder; a map shows the distribution but quantifies each pixel poorly. The published composition must state what it refers to and how many regions were averaged. | D2, D1 |
| **Quantification method: standardless or standards-based, ZAF or φ(ρz) correction, Cliff-Lorimer (calculated or measured k-factors), ζ method; normalization to 100%**<br/>`quantification_method`<br/>*only if: quantitative contents reported* |  | data processing | Newbury & Ritchie show that standards-based analysis with an SDD is markedly more accurate than standardless procedures, whose deviations are masked by normalization to 100%. In TEM, calculated k-factors (Cliff-Lorimer) are less accurate than measured ones. ISO 22309 describes both approaches and targets mass fractions down to 1%. The method is almost always omitted. | D3, D2, D4 |

### Recommended (10)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Detector: type (SDD, Si(Li)), active area, window (windowless, ultrathin polymer), number of detectors, energy resolution (Mn Kα)**<br/>`detector` |  | instrument | The window determines the detection of light elements (B, C, N, O); the energy resolution determines the separation of neighboring lines (S Kα and Mo Lα, Ti Kβ and V Kα); the active area determines the count rate and mapping time. ISO 15632 defines the performance parameters to be declared. Newbury & Ritchie show that the SDD has made good-quality quantitative analyses possible if the procedure is followed. | D6, D3 |
| **Take-off angle and detector–sample geometry, sample tilt**<br/>`takeoff_angle` | ° | instrument | X-ray absorption in the sample depends on the exit path, set by the take-off angle; it is a mandatory input of matrix corrections, and a rough or tilted surface makes it undetermined, hence large errors on low-energy lines (O K, Al K). Seen off-grid in one v2 measurement. | D1, D2 |
| **Working distance (SEM) at the column's analytical value**<br/>`working_distance` | mm | instrument | The take-off angle and the collection solid angle take their nominal values only at the analytical working distance specified by the manufacturer; elsewhere, intensities and therefore quantification change. Seen off-grid in one v2 measurement. | D1 |
| **Probe current and its stability**<br/>`beam_current` | nA | acquisition | The current determines the count rate and dead time; a standards-based analysis assumes an identical, measured current (Faraday cup) for standard and sample. A high current heats and causes mobile ions (Na, K, halogens) to migrate in glasses and hybrid materials, which falsifies their content (Egerton et al.). Seen off-grid in one v2 measurement. | D1, D7 |
| **Live time per spectrum or acquisition time of a map**<br/>`exposure_time` | s | acquisition | The detection limit and statistical uncertainty depend on the number of counts in each line: a spectrum of a few seconds does not allow a minor element to be determined, and a fast map shows only the major elements. ISO 22309 relates counting time to the target precision. | D2, D3 |
| **Dead time or input count rate**<br/>`dead_time` | % | acquisition | Too high a dead time multiplies pile-up peaks (sum of two photons) and degrades resolution, which creates spurious elements and distorts intensities; good practice recommends staying within the linear operating range of pulse processing described by ISO 15632. | D6, D1 |
| **Number of analyses averaged and scatter**<br/>`replicates` |  | acquisition | The scatter between regions informs about the actual homogeneity of the material; a single analysis does not distinguish heterogeneity from measurement uncertainty. | D2 |
| **Energy calibration (gain and zero on Cu, Co) and resolution check**<br/>`calibration` |  | calibration | An energy scale shifted by a few eV makes automatic identification assign a line to the wrong element; ISO 15632 describes how to check spectrometer performance. Automatic identification errors are frequent for neighboring L and M lines. | D6, D3 |
| **Lines used for each element (K, L, M), treatment of overlaps and elements excluded or fixed (O by stoichiometry, C)**<br/>`analyzed_lines` |  | data processing | The choice of line changes absorption and precision; oxygen is often calculated by stoichiometry rather than measured, which must be stated because it imposes a valence. ISO 22309 only covers elements of atomic number 11 or higher: published C, N, O, F contents are at best semi-quantitative. | D2, D3 |
| **Acquisition and quantification software (AZtec, Esprit, TEAM, DTSA-II) and version**<br/>`software` |  | data processing | Manufacturers' software implements different databases and corrections for standardless quantification; DTSA-II (NIST) can simulate a spectrum and check an analysis. Seen off-grid in one v2 measurement. | D3, D1 |

> Light-element contents (C, N, O, B, F) flagged as semi-quantitative (31, ISO 22309).

> Host SEM or TEM measurement: linked_measurement field of the EDS measurement (30).

<details>
<summary>What each source contributes (6)</summary>

- **D1**: Reference textbook on X-ray microanalysis in SEM: X-ray generation, detectors, line identification, artifacts (pile-up and escape peaks), matrix corrections, analysis of particles and rough surfaces, mapping.
- **D2**: Standard for quantitative EDS analysis in SEM or microprobe, with or without standards, down to 1 wt %, limited to elements from sodium upward.
- **D3**: Assessment of the accuracy of SEM EDS with an SDD detector: good accuracy of standards-based analysis, larger deviations for standardless procedures, necessary conditions (flat surface, voltage, lines). Pagination not noted on the page consulted.
- **D4**: Intensity-ratio and k-factor method for EDS quantification on thin foils in TEM. Seen cited in articles in Microscopy and Microanalysis and Microscopy (Oxford).
- **D6**: Performance parameters of an EDS spectrometer to be specified and checked (energy resolution, range, count rate). Title seen in an ANSI record; document not consulted.
- **D7**: Heating, charging, radiolysis and contamination under the beam, which change the analyzed composition (ion migration, carbon deposition).

</details>
