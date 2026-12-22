<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/XPS.md">Français</a> · <a href="../../../es/grids/measurements/XPS.md">Español</a></p>

# X-ray photoelectron spectroscopy (XPS, ESCA)

`XPS` · [Back to the measurement grids](README.md)

> Gives the elements and their oxidation state in the first few nanometers of the surface.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 11 recommended |
| **Sources** | 11, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Baer D. R., Artyushkova K., Brundle C. R. et al., Practical guides for x-ray photoelectron spectroscopy: First steps in planning, conducting, and reporting XPS measurements, Journal of Vacuum Science & Technology A 37 (2019) 031401. | review | [link](https://mmrc.caltech.edu/XPS%20Info/XPS%20practical%20guide.pdf) | not yet |
| R2 | Major G. H., Fairley N., Sherwood P. M. A., Linford M. R., Terry J., Fernandez V., Artyushkova K., Practical guide for curve fitting in x-ray photoelectron spectroscopy, Journal of Vacuum Science & Technology A 38 (2020) 061203. | review | [DOI](https://doi.org/10.1116/6.0000377) | not yet |
| R3 | Shard A. G., Practical guides for x-ray photoelectron spectroscopy: Quantitative XPS, Journal of Vacuum Science & Technology A 38 (2020) 041201. | review | [DOI](https://doi.org/10.1116/1.5141395) | not yet |
| R4 | Greczynski G., Hultman L., X-ray photoelectron spectroscopy: Towards reliable binding energy referencing, Progress in Materials Science 107 (2020) 100591. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.pmatsci.2019.100591) | not yet |
| R5 | Greczynski G., Hultman L., A step-by-step guide to perform x-ray photoelectron spectroscopy, Journal of Applied Physics 132 (2022) 011101. | review | [DOI](https://doi.org/10.1063/5.0086359) | not yet |
| R6 | ISO 15472:2010, Surface chemical analysis — X-ray photoelectron spectrometers — Calibration of energy scales, ISO, 2010 (confirmée en 2020). | standard | [link](https://www.iso.org/standard/55796.html) | not yet |
| R7 | ISO 19318 and ASTM E1523 (charge control and binding-energy referencing in XPS), cited in Table II of Baer et al. 2019. | standard | no link | not yet |
| R8 | ISO 18118:2015, Surface chemical analysis — Auger electron spectroscopy and X-ray photoelectron spectroscopy — Guide to the use of experimentally determined relative sensitivity factors for the quantitative analysis of homogeneous materials, ISO, 2015. | standard | no link | not yet |
| R9 | ISO 19830:2015, Surface chemical analysis — X-ray photoelectron spectroscopy — Minimum reporting requirements for peak fitting in X-ray photoelectron spectroscopy, ISO, 2015. | standard | no link | not yet |
| R10 | ISO 20903:2019, Surface chemical analysis — X-ray photoelectron spectroscopy — Methods used to determine peak intensities and information required when reporting results, ISO, 2019. | standard | no link | not yet |
| R11 | Shirley D. A., High-resolution X-ray photoemission spectrum of the valence bands of gold, Physical Review B 5 (1972) 4709–4714. | seminal article | [DOI](https://doi.org/10.1103/PhysRevB.5.4709) | not yet |

## Explanation

Monochromatic X-rays (most often Al Kα 1486.6 eV, Mg Kα 1253.6 eV) eject photoelectrons from core levels; their kinetic energy, measured by a hemispherical analyzer under ultra-high vacuum, gives the binding energy through EB = hν − EK − φ. The peak positions identify the elements and, through small chemical shifts (0.1 to a few eV), their environment and oxidation state; peak areas corrected with sensitivity factors give the composition. The probing depth is a few nanometers (3 times the inelastic mean free path), so the result describes the surface, not the bulk.

**What the grid covers.** Included: laboratory and synchrotron XPS, survey and high-resolution spectra, valence band, Auger parameter, depth profiles by ion sputtering, angle-resolved XPS. Excluded: electron-beam Auger spectroscopy (AES), UPS (UV photoemission, work function), HAXPES beyond laboratory sources (to be treated as a variant if the photon energy changes), EDS and XRF, which give a bulk composition (EDS and elemental_analysis grids). An oxidation state deduced by XANES belongs to XAS.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Binding energy of a core level or component** `xps_binding_energy` | eV | Position of the peak maximum or of the center of the fitted component, after calibration on the chosen reference (EB = hν − EK − φ, then a shift so that the reference takes its value). Assumption: the reference is itself at a known energy and does not move with the material, which Greczynski and Hultman dispute for adventitious carbon. To be reported with the reference and its value. | R4, R5 |
| **Surface atomic composition** `elemental_composition` | at % | Peak areas after background subtraction, divided by the sensitivity factors and normalized to 100%: Xi = (Ii/Si)/Σ(Ij/Sj). Assumption of a material homogeneous over the probing depth (a few nm); for a shell, a layer or supported particles, the apparent composition is not the true one and requires a layer model. Hydrogen is not detected. | R3, R8 |
| **Share of a component (species, oxidation state) in a core level** `xps_species_fraction` | % | Ratio of the area of a component to the total area of the fitted level. Assumptions: all components have the same sensitivity factor and the same attenuation, and the fitting model (shapes, constraints, satellites, multiplets) is correct. For Ce, Ni, Co, Mn, Fe, multiplets and satellites make the decomposition highly model-dependent. | R2, R9 |
| **Surface oxidation state of an element** `oxidation_state` |  | Deduced from the chemical shift relative to measured or tabulated references, from multiplet splitting (Mn 3s), from shake-up satellites (Cu2+, Ni2+) or from the Auger parameter (Cu, Zn, Ag). Assumption: reliable energy calibration and no reduction under the beam; valid for the surface only. | R5, R2, R4 |
| **Full width at half maximum of a component** `FWHM` | eV | Read on the fitted component; it combines the natural width of the level, the width of the X-ray line and the analyzer resolution (pass energy), plus broadening by charging. It is comparable only at equal source and pass energy. | R2 |
| **O 1s component assigned to oxygen vacancies** `oxygen_vacancy_evidence` | % | Often taken from the share of an O 1s component near 531–532 eV. A debated assignment: the same region contains surface hydroxyls and carbonates and oxygen bound to adventitious carbon; the value is meaningful only with the fitting model and independent evidence (EPR, XAS). | R2, R4 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **X-ray source (anode, monochromated or not)**<br/>`xray_source` |  | instrument | A monochromated Al Kα source has a line width of about 0.3 eV versus 0.7 to 0.9 eV for non-monochromated Al or Mg Kα, which in addition add Kα3,4 satellites and bremsstrahlung; the width of fitted components depends directly on it. Changing anode shifts the Auger peaks on the binding energy scale, which creates or removes overlaps (for example an Auger line of one element on a core level of another). Papers often write 'Al Kα' without saying whether the source is monochromated. | R2, R1 |
| **Analyzer pass energy (survey and high resolution)**<br/>`pass_energy` | eV | acquisition | The pass energy sets the analyzer resolution: typically 100 to 200 eV for a survey (sensitivity) and 10 to 50 eV for high-resolution spectra (peak width). The full width at half maximum imposed on components, and hence the number of components that can be separated, depends on it; so do relative intensities, because transmission varies with pass energy. It appears in only a minority of papers (1 measurement out of 21 in the v2 sample). | R2, R3 |
| **Charge neutralization (flood gun, low-energy Ar+ ions, settings)**<br/>`charge_compensation` |  | acquisition | On an insulator or a poorly contacted semiconductor, photoelectron emission charges the surface positively: peaks shift by a few eV and broaden, and differential charging can create false components. The neutralization mode and mounting (sample insulated or grounded) determine peak position and shape, and hence the assignment of chemical states. ISO 19318 and ASTM E1523 ask for it to be described; it is almost always absent from papers. | R7, R2, R5 |
| **Binding energy calibration reference (C 1s of adventitious carbon and value, Au 4f, Fermi level, internal peak)**<br/>`calibration_reference` | eV | calibration | All binding energies of an insulating sample are relative to a reference chosen by the author; calibration on the C–C/C–H component of adventitious carbon is the most common, with values from 284.6 to 285.0 eV depending on the laboratory. Greczynski and Hultman show that this position depends on the substrate (up to 1.44 eV difference over a series of nitrides), so that a shift of a few tenths of an eV attributed to a change of oxidation state may be only a calibration artifact. Without the reference value, two papers cannot be compared; it is given in only 3 v2 measurements out of 21. | R4, R5, R7 |
| **Preparation and transfer (powder pressed into indium or carbon tape, film, air exposure, inert transfer)**<br/>`sample_preparation` |  | sample | XPS only sees the first few nanometers: a carbon tape adds C and O, air exposure oxidizes a metal or a sulfide and hydroxylates an oxide, washing leaves traces of surfactant or salts. A reactive powder analyzed after transfer through air does not describe the material as synthesized. Baer et al.'s table of standards devotes a family of standards (ISO 20579) to sample preparation and handling; preparation is given in about a quarter of v2 measurements. | R1, R5 |
| **Subtracted background (Shirley, Tougaard, linear) and limits**<br/>`background_subtraction`<br/>*only if: peak deconvolution or quantification* |  | data processing | The inelastic background under a peak is modeled by a step function (Shirley), by a loss cross section (Tougaard) or by a straight line; the choice and limits change the area by 10 to 30% for the broad peaks of transition metals and hence the composition and component shares. ISO 20903 describes intensity measurement methods and what must be reported. The background type is given in a minority of papers, its limits almost never. | R10, R11, R2 |
| **Fitting model (line shape, width constraints, splitting and ratio of spin-orbit doublets, number of components)**<br/>`fitting`<br/>*only if: peak deconvolution* |  | data processing | Decomposing a core level into components is, according to Major et al., the foremost source of errors: unsuitable line shapes (symmetric for a metal that requires an asymmetric shape), widths left free from one component to another, doublets without area ratio (2:1 for p3/2:p1/2, 3:2 for d) or splitting constraints, components added without chemical justification. Species fractions (Ce3+/Ce4+, Ov, Mn3+/Mn4+) depend entirely on these choices; ISO 19830 sets the minimum to be reported. The fit is described in 1 v2 measurement out of 21. | R2, R9 |
| **Relative sensitivity factors used for quantification (source: Scofield, manufacturer library, standards) and transmission correction**<br/>`relative_sensitivity_factors`<br/>*only if: quantitative surface composition reported* |  | calibration | The atomic composition is calculated as Xi = (Ii/Si)/Σ(Ij/Sj): the factors Si depend on the cross section, mean free path and instrument transmission. Shard shows a difference of about 25% between two published sets of factors for the same F/C ratio, and ISO 18118 governs the use of experimentally determined factors. A surface content in at % without its source of factors cannot be reproduced to better than a few tens of relative percent; papers almost always omit it. | R3, R8 |

### Recommended (11)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrometer (manufacturer, model, analyzer type)**<br/>`instrument_model` |  | instrument | The analyzer transmission function, X-ray spot size and neutralization system differ from one model to another; they change relative intensities (and hence the sensitivity factors to use) and the peak shape on insulators. Shard recalls that sensitivity factors can only be transferred between instruments of the same transmission or with calibrated intensity. The model is almost always given, but rarely the analyzer mode (fixed transmission or fixed retard ratio). | R3, R1 |
| **Source power (voltage, current or power in W) and spot size**<br/>`xray_tube_voltage_current` | kV, mA or W | acquisition | The power sets the photon flux and hence the signal-to-noise ratio, but also heating and irradiation damage: reduction of Cu2+, Ce4+, Fe3+ or nitrates, degradation of organic ligands during acquisition. Without the power and total exposure time, it cannot be known whether a reduced component is intrinsic or induced by the measurement. It is rarely given beyond the manufacturer's nominal value. | R1, R5 |
| **Analyzed area (spot or slit size, micro-area mode)**<br/>`analysis_area` | µm | acquisition | On a heterogeneous powder, a patterned film or an electrode, the measured composition depends on the probed area (a few hundred µm to a few mm). ISO and ASTM standards on analyzed area exist for this reason (table II of Baer et al.). Papers almost never give it, which prevents judging how representative a surface content is. | R1 |
| **Recorded regions (survey, core levels, Auger lines, valence band)**<br/>`scan_range` | eV | acquisition | The list of recorded regions tells what could be concluded: without the Auger line (for example Cu LMM), Cu0 and Cu+ cannot be distinguished from Cu 2p alone, and the Auger parameter cannot be calculated. The full survey (0 to 1200–1350 eV with Al Kα) is needed to detect contaminants (Na, Cl, Si, F) that distort the composition. Papers often show a single region without saying which were measured. | R5, R1 |
| **Energy step and dwell time per point**<br/>`scan_step` | eV | acquisition | A step of 0.05 to 0.1 eV is needed in high resolution to describe a component 1 eV wide; a step of 0.5 to 1 eV is only suitable for the survey. With the number of scans, it sets the noise, which determines the uncertainty on areas and the number of defensible components. It is almost always omitted. | R2 |
| **Number of scans accumulated per region**<br/>`number_of_scans` |  | acquisition | Accumulation improves the signal-to-noise ratio as the square root of the number of scans, but lengthens X-ray exposure; comparing the first and last scan is the simple way to detect beam-induced reduction. Without this number, the noise of a published spectrum does not allow one to know whether a small component is real. | R2, R1 |
| **Calibration of the instrument energy scale (Au 4f7/2, Ag 3d5/2, Cu 2p3/2 according to ISO 15472) and date**<br/>`instrument_standard` |  | calibration | Calibration on an internal reference only corrects an offset; a scale that is non-linear or has drifted since the last check distorts the separation between distant peaks. ISO 15472 describes calibration on clean metals (Au, Ag, Cu) sputter-cleaned in situ, with a verification schedule and a 95% uncertainty. Papers almost never mention it; it matters mostly when energies are compared to better than 0.2 eV. | R6, R2 |
| **Ion sputtering or depth profiling (ion, energy, duration, rastered area)**<br/>`ion_sputtering` | keV, s | sample | Ar+ sputtering at 0.5–3 keV removes contamination but preferentially reduces some oxides (TiO2, CeO2, Cu or Mo oxides) and changes surface stoichiometry; a reduced state observed after sputtering may be created by the sputtering. Depth profiles depend on the energy and rastered area. When used, it must be described; it is often mentioned without its settings. | R1, R5 |
| **Emission (take-off) angle of photoelectrons relative to the surface**<br/>`takeoff_angle` | ° | acquisition | The probing depth varies as the sine of the take-off angle: at 90° (normal incidence to the analyzer) about 3λ is probed, at 15° a fraction of that thickness. For a thin layer, a shell or surface segregation, the apparent composition depends strongly on it. The name exists in the vocabulary for EDS; its definition should be extended to XPS. | R3, R5 |
| **Analysis chamber pressure**<br/>`chamber_pressure` | mbar | instrument | Analysis is usually done at 10−8 to 10−10 mbar; a higher pressure (outgassing of a porous powder, near-ambient-pressure XPS) leads to adsorption of residual gases and can modify the surface during measurement. For a porous or hydrated material, it also reflects the vacuum drying undergone by the sample, which can dehydrate or reduce the surface. | R5 |
| **Processing software (and version)**<br/>`software` |  | data processing | Software packages (CasaXPS, Avantage, manufacturer software) do not implement the Shirley background or line shapes in the same way, and their sensitivity factor libraries differ; the same spectrum gives different areas and compositions. The software name helps reproduce the fit. | R2, R3 |

<details>
<summary>What each source contributes (11)</summary>

- **R1**: Reference guide of the AVS series: planning, conducting and reporting an XPS measurement; table II of ISO and ASTM standards by topic (calibration, charging, analyzed area, preparation, intensities, reporting). Serves as background for the whole grid. No open-access handbook found; this guide stands in for one.
- **R2**: Good fitting practice: line shapes, widths, doublets, background, charge correction, scale calibration; frequent errors in the literature.
- **R3**: Quantification: relative sensitivity factors, transmission, inelastic background, difference of about 25% between sets of factors; refers to ISO 18118, 19830 and 20903.
- **R4**: Critical review of calibration on adventitious carbon: arbitrary use, scatter of published energies, dependence on the substrate; proposes a calibration that takes the work function into account.
- **R5**: Tutorial on the complete chain: calibration, charging and referencing, probing depth, fitting, quantification, nanoparticles; links acquisition settings and interpretation.
- **R6**: Method for calibrating the binding energy scale with Al or Mg Kα, verification schedule, linearity and 95% uncertainty.
- **R7**: Standards on charge neutralization and charge correction. Exact title and edition not recorded (standards seen only in the table of Baer et al.): to be completed.
- **R8**: Use of relative sensitivity factors for quantification of homogeneous materials (title recorded in Shard 2020).
- **R9**: Minimum list of what must be reported from a fit (title recorded in Shard 2020).
- **R10**: Intensity measurement methods (background, area) and information to report (title recorded in Shard 2020).
- **R11**: Article introducing the step background (Shirley background) still used for most fits.

</details>
