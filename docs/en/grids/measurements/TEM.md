<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/TEM.md">Français</a> · <a href="../../../es/grids/measurements/TEM.md">Español</a></p>

# Transmission electron microscopy (conventional TEM, high resolution, STEM) and size measurement by counting

`TEM` · [Back to the measurement grids](README.md)

> Shows the interior of particles, their atomic planes and their size by counting.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 8 recommended |
| **Sources** | 8, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| T1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | reference book | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | not yet |
| T2 | ISO 21363:2020, Nanotechnologies — Measurements of particle size and shape distributions by transmission electron microscopy, 1re éd. | standard | [link](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+21363-2020.pdf) | not yet |
| T3 | Rice S. B., Chan C., Brown S. C., Eschbach P., Han L., Ensor D. S., Stefaniak A. B., Bonevich J., Vladár A. E., Hight Walker A. R., Zheng J., Starnes C., Stromberg A., Ye J., Grulke E. A., Particle size distributions by transmission electron microscopy: an interlaboratory comparison case study, Metrologia 50 (2013) 663–678. | article on the effect of a parameter | [DOI](https://doi.org/10.1088/0026-1394/50/6/663) | not yet |
| T4 | Pyrz W. D., Buttrey D. J., Particle size determination using TEM: a discussion of image acquisition and analysis for the novice microscopist, Langmuir 24 (2008) 11350–11360. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la801367j) | not yet |
| T5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | review | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | not yet |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/nmeth.2089) | not yet |
| T7 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | standard | [link](https://www.iso.org/standard/51257.html) | not yet |
| T8 | De Temmerman P.-J., Mast J., Evaluation of a TEM based approach for size measurement of particulate (nano)materials, Materials 12 (2019) 2274. | article on the effect of a parameter | [DOI](https://doi.org/10.3390/ma12142274) | not yet |

## Explanation

An 80 to 300 kV electron beam passes through a thin sample (less than about 100 nm); the image is formed by amplitude contrast (thickness, mass, diffraction) in bright or dark field, by phase contrast in high resolution (HRTEM, lattice fringes), or, in scanning mode (STEM), by collecting electrons scattered at high angles (HAADF, Z contrast). TEM gives the morphology, the size and size distribution of nanoparticles by counting, local interplanar spacings, defects and, coupled with EDS or EELS, the local composition.

**What the grid covers.** Included: bright- and dark-field imaging, HRTEM and image Fourier transform, STEM (HAADF, ABF, BF), electron tomography, cryo-TEM of materials, measurement of size and shape distributions by image analysis. Excluded and handled separately: selected-area diffraction (SAED), X-ray microanalysis (EDS), scanning microscopy (SEM, including STEM-in-SEM when used only for surface imaging). EELS has no grid of its own; to be added if the corpus contains it.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Particle size** `particle_size` | nm | Statistic (mean or median) of a descriptor (area-equivalent diameter, Feret) measured on N particles; number-weighted. 2D projection of a 3D object; aggregated or touching particles must be separated or excluded. To be distinguished from crystallite size (XRD) and hydrodynamic size (DLS). | T2, T3, T7 |
| **Size dispersity** `size_dispersity` | nm; % | Standard deviation or coefficient of variation of the measured distribution, or shape parameter of the fitted lognormal law; its precision depends strongly on the number of particles counted. | T3, T7 |
| **Morphology (shape, facets, hollow, core-shell, aggregation)** `morphology` |  | Qualitative description or shape descriptors (aspect ratio, circularity); a 2D image does not distinguish a disc from a sphere without tilting or tomography. | T2, T1 |
| **Aspect ratio** `aspect_ratio` |  | Length / width (maximum / minimum Feret) measured particle by particle then averaged. | T2 |
| **Local interplanar spacing (HRTEM fringes, FFT)** `d_spacing` | nm | Mean distance between fringes measured on a profile of several periods, or inverse of the position of an FFT spot; requires calibration of the scale. | T1 |
| **Thickness or number of layers (sheets seen edge-on, shells)** `thickness_layers` | nm | Counting of fringes on folded sheet edges or measurement of a shell thickness on an intensity profile; subject to selection bias of the visible edges. | T1 |
| **Local crystallinity (visible fringes, domains, boundaries)** `crystallinity` |  | Observation of continuous lattice fringes (single crystal), domains (polycrystal) or absence of fringes (amorphous); qualitative and sensitive to irradiation damage. | T1, T5 |
| **Distance between particles in an assembly** `interparticle_spacing` | nm | Center-to-center or edge-to-edge distance measured on neighboring pairs; specify which. | T2 |
| **Observed pore diameter** `pore_diameter` | nm | Direct measurement on images of channels or pores; local sampling, to be compared with physisorption. | T1 |
| **Local lattice parameter** `lattice_parameter` | Å | Deduced from indexed fringe spacings; precision limited by scale calibration. | T1 |
| **Evidence of vacancies (HAADF contrast, enlarged spacings)** `oxygen_vacancy_evidence` |  | Interpretation of local STEM contrasts or fringe spacings; to be cross-checked with XPS, EPR or XAS. | T1 |
| **Number of objects per unit area** `areal_number_density` | µm⁻² | Counting of objects over a known calibrated image area; depends on preparation for a dispersed powder. | T2 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Accelerating voltage**<br/>`accelerating_voltage` | kV | instrument | It sets the wavelength, hence the limiting resolution and penetration, and the type of damage: above a threshold specific to each element atoms are displaced (case of light atoms such as the carbon of sheets), below it radiolysis of insulating and organic materials dominates (Egerton et al.). Stated in only 26 v2 measurements out of 52. | T1, T5 |
| **Imaging mode: bright field, dark field, HRTEM, STEM-HAADF, STEM-ABF, tomography**<br/>`imaging_mode` |  | acquisition | The contrast, and hence the apparent boundary of a particle, depends on the mode: in bright field a crystalline particle may appear smaller or larger according to its orientation in diffraction condition, whereas in HAADF contrast increases with atomic number and thickness. Pyrz & Buttrey show that the choice between bright and dark field changes the particle/background contrast and the measured size distribution. | T4, T1 |
| **Preparation: dispersion solvent, concentration, sonication (duration, power), deposition (drop, dipping), drying; or ultramicrotome section, ion milling, FIB**<br/>`sample_preparation` |  | sample | Dispersion decides whether isolated particles or aggregates formed on drying ('coffee-ring' effect) are observed, which changes the apparent morphology and the possibility of counting; sonication can break sheets or fibers. ISO 21363 and Rice et al. (2013) require a preparation that separates particles without size sorting. Stated in 14 v2 measurements out of 53. | T2, T3, T8 |
| **Magnification of the images used for measurement (or pixel size)**<br/>`magnification` |  | acquisition | Magnification sets the pixel size and hence the resolution of the size measurement: ISO 21363 and Pyrz & Buttrey require a minimum number of pixels per particle, otherwise thresholding rounds the boundary and biases small sizes; conversely, high magnification reduces the number of particles per image and the statistics. | T2, T4 |
| **Number of particles measured for the distribution**<br/>`particles_counted`<br/>*only if: particle size measured on the images* |  | data processing | The uncertainty on the mean decreases as 1/√N and that on percentiles much more slowly: the ISO 13322 record (2004 edition) indicates that for a lognormal distribution with geometric standard deviation 1.6, more than 6,000 particles are needed for a repeatable volume-mean diameter and more than 60,000 for a reliable D90. Papers usually count a few hundred particles at most, which suffices for a number mean but not for a precise width. Given in 3 v2 measurements out of 52. | T7, T2, T3 |
| **Measurement method: manual (diameter drawn by hand) or automatic (thresholding, segmentation, separation of touching particles), software (ImageJ/Fiji, ParticleSizer, DigitalMicrograph)**<br/>`size_analysis_method`<br/>*only if: particle size measured on the images* |  | data processing | The choice of threshold sets the position of the edge of a low-contrast particle; manual measurement depends on the operator, automatic measurement on the treatment of touching particles. Rice et al. and De Temmerman & Mast show that automated and documented procedures reduce between-laboratory scatter. Seen off-grid in 3 v2 measurements. | T3, T8, T6, T4 |
| **Size quantity measured: area-equivalent diameter, maximum or minimum Feret diameter, length and width, thickness**<br/>`size_descriptor`<br/>*only if: particle size measured on the images* |  | data processing | For non-spherical particles, descriptors differ widely (a rod has a maximum Feret equal to its length and a much smaller equivalent diameter); ISO 21363 distinguishes size and shape descriptors. A 'particle size' without a descriptor cannot be compared with a DLS, SAXS or BET size. | T2, T7 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Microscope (manufacturer and model), gun (LaB6, field emission), aberration corrector, camera or detectors**<br/>`instrument_model` |  | instrument | The model and gun set the point resolution and coherence: a claim of atomic column resolution or 0.1 nm spacings is credible only with a corrected or suitable instrument. The microscope name is usually given, which makes it a benchmark for judging the other omitted settings. | T1 |
| **Support grid: metal (Cu, Ni, Au, Mo), film (continuous carbon, holey or lacey carbon, ultrathin carbon, graphene, Si3N4), treatment (plasma, functionalization)**<br/>`support_grid` |  | sample | The support film adds an amorphous background noise that hinders measurement of the smallest particles and HRTEM; a copper grid prevents copper from being determined by EDS. The surface treatment of the grid changes drop spreading and aggregation on drying: Rice et al. use functionalized silicon grids to separate particles. | T3, T1 |
| **Calibration of magnification and pixel size: cross-grating replica, fringes of a known crystal, nanoparticle standard (RM 8012, 30 nm gold), calibration date**<br/>`calibration` |  | calibration | The nominal magnification of a TEM may deviate by several percent from the true value depending on lens excitation and sample height; ISO 21363 makes calibration a prerequisite step, and Rice et al. use the NIST RM 8012 reference material. Without calibration, a mean size to the nearest nanometer is not traceable. | T2, T3 |
| **Dose or current density, low-dose mode, exposure time, specimen holder cooling**<br/>`electron_dose` | e⁻/Å² | acquisition | The beam can cause particles to grow, coalesce, reduce or amorphize during observation (reducible oxides, halides, MOFs, noble metal nanoparticles): the measured size may be that of a product modified by the measurement. Egerton et al. describe these mechanisms and Pyrz & Buttrey recall that the choice of magnification also sets the dose. Almost never reported. | T5, T4 |
| **Number of images and grid regions analyzed, choice of fields (random or systematic)**<br/>`fields_of_view` |  | acquisition | A size distribution is representative only if the images cover several regions of the grid chosen without bias: small particles often concentrate at drop edges, large ones at the center. Rice et al. check homogeneity between images by analysis of variance; a paper counting 100 particles on a single image describes only one field. | T3, T2 |
| **Reported statistics: mean ± standard deviation, median, mode, parameters of a fitted law (lognormal, Gaussian), weighting (number)**<br/>`size_statistic_reported` |  | data processing | Nanoparticle distributions are generally asymmetric; Rice et al. find the lognormal law the best suited, with lower parameter uncertainties than the normal law. '5 ± 1 nm' may denote a standard deviation, a half-width or an uncertainty on the mean: the definition changes how the scatter is interpreted. | T3, T2 |
| **HRTEM: measurement of fringe spacings (profile over n fringes, Fourier transform of the image), calibration of the scale on a known distance**<br/>`lattice_fringe_measurement` |  | data processing | A fringe spacing measured over a single period is imprecise by about the pixel size; the average over ten fringes or the position of FFT spots is more reliable. As in SAED, the scale must be calibrated to assign a 0.35 nm spacing to anatase (101) rather than to another phase. Papers often give a three-figure value with no method. | T1 |
| **Specimen holder temperature (room, cryogenic) and environment (environmental TEM, liquid cell)**<br/>`measurement_temperature` | °C | acquisition | Cooling reduces radiolysis damage to sensitive materials; a liquid or gas cell changes the resolution and can cause beam-induced reactions. Seen off-grid in one v2 measurement. | T5 |

<details>
<summary>What each source contributes (8)</summary>

- **T1**: Reference manual: image formation (amplitude, phase, Z contrast), HRTEM, STEM, sample preparation, calibration, fringe interpretation.
- **T2**: Standard for measuring size and shape distributions by TEM: preparation, calibration conditions, image capture, number of particles to count, uniform background, size and shape descriptors, report; seven case studies.
- **T3**: Comparison of eight laboratories on NIST RM 8012 gold (30 nm) with automated capture and analysis: lognormal law preferred, distribution uncertainty, check of homogeneity between images; basis of ISO 21363.
- **T4**: Effect of imaging mode (bright or dark field), magnification and analysis method (manual or automatic) on resolution, contrast, number of particles, particle/background boundary, damage and the resulting size distribution.
- **T5**: Damage mechanisms (heating, charging, radiolysis, displacement, sputtering, contamination) and dose reduction strategies.
- **T6**: Reference for the ImageJ software, the most cited for size measurement on images.
- **T7**: General image analysis standard (optical or electron) for particle size: calibration, resolution, touching particles; the record of the 2004 edition indicates more than 6,000 particles for a repeatable volume-mean diameter (σg = 1.6) and more than 61,000 for a D90.
- **T8**: Validation of a standardized procedure (preparation, imaging, analysis with ParticleSizer) on certified reference materials; shows that preparation and acquisition dominate the uncertainty over image analysis.

</details>
