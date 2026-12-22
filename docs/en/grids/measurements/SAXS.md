<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/SAXS.md">Français</a> · <a href="../../../es/grids/measurements/SAXS.md">Español</a></p>

# Small-angle X-ray scattering (SAXS, USAXS)

`SAXS` · [Back to the measurement grids](README.md)

> Measures sizes and organizations from about 1 to 100 nm throughout the sample.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 6 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| S1 | Glatter O., Kratky O. (eds.), Small Angle X-ray Scattering, Academic Press, London and New York, 1982. | reference book | no link | not yet |
| S2 | Guinier A., Fournet G., Small-Angle Scattering of X-rays, John Wiley and Sons, New York, 1955. | seminal article | no link | not yet |
| S3 | Pauw B. R., Everything SAXS: small-angle scattering pattern collection and correction, Journal of Physics: Condensed Matter 25 (2013) 383201. | review | [DOI](https://doi.org/10.1088/0953-8984/25/38/383201) | not yet |
| S4 | ISO 17867:2020, Particle size analysis — Small angle X-ray scattering (SAXS), 2e éd., ISO/TC 24/SC 4. | standard | [link](https://www.iso.org/standard/69213.html) | not yet |
| S5 | Allen A. J., Zhang F., Kline R. J., Guthrie W. F., Ilavsky J., NIST Standard Reference Material 3600: Absolute Intensity Calibration Standard for Small-Angle X-ray Scattering, Journal of Applied Crystallography 50 (2017) 462–474. | recommendation | [DOI](https://doi.org/10.1107/S1600576717001972) | not yet |
| S6 | Pauw B. R., Kästner C., Thünemann A. F., Nanoparticle size distribution quantification: results of a small-angle X-ray scattering inter-laboratory comparison, Journal of Applied Crystallography 50 (2017) 1280–1288. | article on the effect of a parameter | [DOI](https://doi.org/10.1107/S160057671701010X) | not yet |
| S7 | Bressler I., Pauw B. R., Thünemann A. F., McSAS: software for the retrieval of model parameter distributions from scattering patterns, Journal of Applied Crystallography 48 (2015) 962–969. | article on the effect of a parameter | [DOI](https://doi.org/10.1107/S1600576715007347) | not yet |
| S8 | Beaucage G., Kammler H. K., Pratsinis S. E., Particle size distributions from small-angle scattering using global scattering functions, Journal of Applied Crystallography (2004). | article on the effect of a parameter | [link](https://journals.iucr.org/paper?ks5024) | not yet |
| S9 | Zhang F., Ilavsky J., Long G., Quintana J., Allen A., Jemian P., Glassy carbon as an absolute intensity calibration standard for small-angle scattering, Metallurgical and Materials Transactions A 41 (2010) 1151–1158. | article on the effect of a parameter | [link](https://usaxs.xray.aps.anl.gov/documentation/glassy-carbon-standard) | not yet |

## Explanation

The intensity scattered at very small angles (2θ from a few hundredths of a degree to a few degrees) is measured in transmission; it arises from electron density fluctuations on a scale of about 1 to 100 nm: suspended particles, pores, precipitates, mesophases. The intensity I(q), q = 4π sin θ / λ, is analyzed with Guinier's law (radius of gyration), Porod's law (interface), form-factor and structure-factor models, the indirect Fourier transform or Monte Carlo methods, which give size, shape, size distribution, specific surface area and organization. On an absolute scale, it also gives the volume fraction or concentration.

**What the grid covers.** Included: laboratory or synchrotron SAXS and USAXS, in transmission, on dispersions, powders, gels, films or bulk materials, including measurement of mesophase Bragg peaks (mesoporous silicas, superlattices) when analyzed as an organization. Excluded: diffraction of mesophases interpreted only from the position of a low-angle reflection on a powder diffractometer (XRD), wide-angle scattering (WAXS, handled in XRD), small-angle neutron scattering (SANS, to be added if present in the corpus, similar grid with isotopic contrast), grazing-incidence scattering (GISAXS), which requires additional incidence-angle settings.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Size of the scattering objects (radius of gyration, mean radius or diameter)** `particle_size` | nm | Radius of gyration from Guinier's law I(q) = I0 exp(−q²Rg²/3) at low q (for a homogeneous sphere R = √(5/3)·Rg); or mean radius from a fitted form-factor model; specify the weighting (number, volume) and the model. Range about 1–100 nm according to ISO 17867. | S2, S4, S6 |
| **Width of the size distribution** `size_dispersity` | nm; % | Standard deviation or shape parameter of the fitted distribution law (lognormal), or free-form distribution by Monte Carlo; Beaucage polydispersity index from the Guinier and Porod constants. | S7, S8, S6 |
| **Shape of the objects (sphere, rod, sheet, core-shell, fractal)** `morphology` |  | Slope of the log I – log q curve (q⁻¹ rods, q⁻² sheets or Gaussian chains, q⁻⁴ sharp Porod interfaces, fractional slopes of fractal aggregates) and choice of the best-fitting form factor; not unique without independent information (microscopy). | S1, S3 |
| **Correlation distance between objects or period of an organization** `interparticle_spacing` | nm | Position q* of a correlation or Bragg peak: d = 2π/q*; the ratio of peak positions (1 : √3 : 2 for a hexagonal phase) identifies the mesophase symmetry. | S1 |
| **Thickness of sheets or shells** `thickness_layers` | nm | Fit of a disc, lamella or core-shell form factor; depends on the assumed contrast between layers. | S1, S7 |
| **Pore size (porous materials) — proposed extension** `pore_diameter` | nm | Same analysis as for particles, with the pores acting as scattering objects; the vocabulary does not yet link pore_diameter to SAXS. | S1, S5 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Radiation: anode (Cu Kα, Mo Kα) or synchrotron energy, wavelength**<br/>`radiation` | Å; keV | instrument | The wavelength converts angle into q and determines sample absorption, hence the optimal thickness and transmission; an energy close to an absorption edge of an element in the sample creates fluorescence and distorts the background. Not stated in the 2 v2 measurements of the current grid. | S3, S1 |
| **Collimation and instrument: pinhole, slit (Kratky) with desmearing, Bonse-Hart (USAXS), beam size; instrument model or beamline**<br/>`collimation` |  | instrument | Slit collimation 'smears' the I(q) curve and requires desmearing before any model fitting; a smeared curve analyzed as a pinhole curve gives wrong sizes. Collimation also sets the q resolution and the minimum accessible q, hence the largest measurable size. Pauw (2013) makes it the first step in describing a measurement. | S3, S5 |
| **Sample–detector distance (and number of combined configurations)**<br/>`sample_to_detector_distance` | m | instrument | With the wavelength, the distance sets the measured q range: a long distance gives access to low q (large objects), a short one to high q (small objects, Porod interface). Many studies combine two or three distances; how the curves were merged must then be stated. | S3, S4 |
| **q range actually used**<br/>`scan_range` | nm⁻¹; Å⁻¹ | acquisition | The largest measurable dimension is on the order of π/qmin: a size distribution fitted beyond this limit is extrapolated, not measured. ISO 17867 limits the method to mean sizes of 1 to 100 nm in dilute dispersion. Not stated in the 2 v2 measurements of the current grid. | S4, S3 |
| **Calibration of the q scale on a standard (silver behenate, collagen, silicon)**<br/>`instrument_standard` |  | calibration | Silver behenate, with its long lamellar period and many harmonics, is the usual standard for the low-angle q scale; Allen et al. (2017) use it to calibrate their configurations before certifying SRM 3600. A q-scale error of a few percent carries directly into all sizes. | S5, S3 |
| **Sample holder: capillary (glass, quartz, polyimide) and diameter, windowed cell, free-standing film; sample thickness**<br/>`sample_container` |  | sample | The thickness traversed sets the transmission (optimal near 1/e for a homogeneous sample) and enters the absolute normalization; the empty container scatters itself and must be measured in order to be subtracted. A capillary whose diameter varies from one measurement to another distorts solvent subtraction. | S3 |
| **Concentration or volume fraction of the measured sample**<br/>`concentration`<br/>*only if: dispersed sample* | g/L; vol % | sample | Shape and size-distribution analyses assume non-interacting particles: above a few percent by volume, a structure factor appears (correlation peak, drop at low q) and the size extracted from a simple form factor is biased. ISO 17867 explicitly restricts the method to dilute dispersions. Seen off-grid for PL and DLS, almost never given for SAXS. | S4, S3 |
| **Background subtraction: empty container, solvent, incoherent flat background; corrections applied (mask, polarization, solid angle)**<br/>`background_subtraction` |  | data processing | At small sizes and low concentrations, the object's signal is only a fraction of that of the solvent: a poor subtraction creates a slope or plateau at high q that distorts Porod's law and the size. Pauw (2013) details all the corrections and their uncertainty propagation; papers often stop at 'background subtracted'. | S3 |
| **Analysis method: Guinier (q·Rg range), Porod, form factor (sphere, cylinder, core-shell) and distribution law (lognormal, Gaussian), structure factor, indirect Fourier transform, Monte Carlo (McSAS), Beaucage unified function**<br/>`analysis_model` |  | data processing | The extracted size depends on the model: Guinier gives only a radius of gyration and holds only for q·Rg < about 1.3, a sphere model with a lognormal distribution gives mean radius and width, the Monte Carlo method a distribution with no imposed shape. The interlaboratory comparison of Pauw et al. (2017) shows that the choice of evaluation method slightly affects results, while the instrument does not; ISO 17867 requires the method to be stated. | S4, S6, S7, S8 |
| **Weighting of the reported size distribution (number, volume, intensity)**<br/>`size_weighting`<br/>*only if: size reported* |  | data processing | The scattering of a particle grows as the square of its volume: a volume- or intensity-weighted mean is larger than a number mean (Pauw et al. 2017: Rn = 2.76 nm, Rv = 3.20 nm for the same sample). Comparing a SAXS size with a TEM size (number-weighted) without saying so introduces a systematic deviation. | S6, S7 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Absolute intensity scaling (cm⁻¹ sr⁻¹): NIST SRM 3600 glassy carbon, water, or no calibration**<br/>`absolute_intensity_calibration` | cm⁻¹ | calibration | Only an intensity in absolute units gives the volume fraction or particle concentration and the specific surface area through the Porod constant; SRM 3600 glassy carbon is certified for q from 0.008 to 0.25 Å⁻¹, water serves as the primary standard. The interlaboratory comparison of Pauw et al. (2017) shows that concentration is accessible only with this scaling. | S5, S6, S9 |
| **Dispersion medium (solvent, buffer, matrix) and preparation (dilution, filtration, sonication)**<br/>`dispersant` |  | sample | The electron density contrast between object and medium sets the scattered intensity; a change of solvent changes this contrast and the state of aggregation. The solvent alone must be measured in the same container so that it can be subtracted. | S3, S1 |
| **Acquisition time (per frame, number of frames)**<br/>`exposure_time` | s | acquisition | Statistics at high q, where the intensity decreases as q⁻⁴, limit the determination of the interface (Porod) and background; too long an exposure at a synchrotron can damage organic or biological samples. To be given with the number of averaged frames. | S3 |
| **Measurement of sample and blank transmission (diode, semi-transparent beamstop)**<br/>`transmission_measurement` |  | acquisition | Subtraction of solvent and container is correct only if each curve is normalized by its own transmission; it is also a term of the absolute scaling. Pauw (2013) lists it among the indispensable corrections. | S3, S5 |
| **Measurement temperature**<br/>`measurement_temperature` | °C | acquisition | Micelles, gels, liquid crystals and polymer-stabilized dispersions change size or organization with temperature; an in situ measurement (growth, gelation) is meaningful only with the temperature profile. | S1 |
| **Reduction and analysis software (pyFAI, DAWN, Irena, SasView, SASfit, McSAS, GIFT)**<br/>`software` |  | data processing | Software packages implement different models and constraints (smoothing and positivity for the indirect transform, positivity alone for McSAS); naming them allows the analysis to be redone. | S6, S7 |

<details>
<summary>What each source contributes (9)</summary>

- **S1**: Reference book of the technique: theory, instrumentation, collimation and desmearing, interpretation (Guinier, Porod, indirect transform). Seen cited in Allen et al. (2017) and Pauw et al. (2017); not consulted directly.
- **S2**: Founding book (Guinier's law, radius of gyration). Seen cited in Allen et al. (2017) and in 'Small-angle scattering for beginners' (J. Appl. Cryst. 2021).
- **S3**: Open-access review of all the data collection and correction steps (transmission, background, container, calibration, uncertainties) with a checklist of what must be measured; main methodological basis of the grid.
- **S4**: Standard for measuring the mean size of 1 to 100 nm particles in dilute dispersion; describes Guinier, model fitting, Monte Carlo, indirect Fourier transform and expectation maximization, and requires the evaluation method to be declared.
- **S5**: Certification of the glassy carbon absolute intensity standard (q from 0.008 to 0.25 Å⁻¹), q calibration with silver behenate, empty-beam subtraction.
- **S6**: First SAXS interlaboratory comparison on silver nanoparticles: consistent results between instruments, slight dependence on the evaluation method (GIFT, SASfit, McSAS), deviation between number- and volume-weighted radii, concentration accessible through the absolute scale.
- **S7**: Monte Carlo method giving a size distribution with no imposed shape, with uncertainties; discusses the weighting of distributions.
- **S8**: Unified function (Guinier + Porod) and polydispersity index PDI = B·Rg⁴/(1.62·G) for aerosol powders; comparison with BET size. Volume and pages not recorded.
- **S9**: Use of glassy carbon as a secondary absolute intensity standard and method of conversion into differential cross section; cited by the APS USAXS beamline page (article listed as open access).

</details>
