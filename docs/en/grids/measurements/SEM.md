<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/SEM.md">Français</a> · <a href="../../../es/grids/measurements/SEM.md">Español</a></p>

# Scanning electron microscopy (SEM, FEG-SEM, environmental SEM)

`SEM` · [Back to the measurement grids](README.md)

> Shows the shape and size of grains at the surface, with an electron beam.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 9 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| M1 | Goldstein J. I., Newbury D. E., Michael J. R., Ritchie N. W. M., Scott J. H. J., Joy D. C., Scanning Electron Microscopy and X-Ray Microanalysis, 4e éd., Springer, New York, 2018. | reference book | [DOI](https://doi.org/10.1007/978-1-4939-6676-9) | not yet |
| M2 | ISO 16700:2016, Microbeam analysis — Scanning electron microscopy — Guidelines for calibrating image magnification, 2e éd. | standard | [link](https://www.iso.org/standard/65375.html) | not yet |
| M3 | ISO 19749:2021, Nanotechnologies — Measurements of particle size and shape distributions by scanning electron microscopy, 1re éd. | standard | [link](https://www.iso.org/standard/66235.html) | not yet |
| M4 | NIST, SRM NIST Standard Reference Materials Catalog, NIST Special Publication 260-176, édition de January 2025 (RM 8820, étalon de grossissement pour MEB). | reference book | [link](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-176-2025.pdf) | not yet |
| M5 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | review | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | not yet |
| M6 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | standard | [link](https://www.iso.org/standard/51257.html) | not yet |
| M7 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | standard | [DOI](https://doi.org/10.1520/E0112-24) | not yet |
| M8 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/nmeth.2089) | not yet |
| M9 | ASTM E766, Standard Practice for Calibrating the Magnification of a Scanning Electron Microscope (version E766-14(2019)), ASTM International. | standard | [link](https://webstore.ansi.org/standards/iso/iso167002016) | not yet |

## Explanation

A focused electron beam (0.5 to 30 kV) scans the sample surface; the image is formed with secondary electrons (topography, very surface-sensitive), backscattered electrons (atomic number and orientation contrast) or transmitted electrons (STEM mode in the SEM). SEM gives the morphology, the size and size distribution of particles, grains or pores, the thickness of a film on a cross section and, coupled with an X-ray spectrometer, the local composition (EDS grid). Field-emission guns reach a resolution on the order of a nanometer.

**What the grid covers.** Included: secondary and backscattered electron imaging, under high vacuum, low vacuum or environmental mode, on powders, films, cross sections and fractures; size measurement by image analysis; observation of cross sections for thickness. Excluded: X-ray microanalysis (EDS), electron backscatter diffraction (EBSD, to be added if present), focused ion beam microscopy (FIB) used only to prepare foils (described in sample_preparation).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Morphology (shape, surface texture, aggregation, visible porosity)** `morphology` |  | Observation of secondary electron images; the appearance depends on voltage, detector and metal coating. | M1 |
| **Particle or grain size** `particle_size` | nm; µm | Statistics of a descriptor measured on N objects (equivalent diameter, Feret, mean intercept for grains according to ASTM E112); limited by gun resolution and metal coating for objects of a few tens of nanometers. | M3, M7 |
| **Size dispersity** `size_dispersity` | nm; % | Standard deviation or coefficient of variation of the measured distribution; depends on the number of objects and the sampling of fields. | M3 |
| **Aspect ratio of wires, rods or platelets** `aspect_ratio` |  | Length / diameter measured object by object; length is underestimated if the object is tilted or broken. | M3 |
| **Thickness of a film or layer** `thickness_layers` | nm; µm | Measured on a cross section viewed edge-on (without tilt) or corrected for tilt; several points for uniformity. | M1 |
| **Number of objects per unit area** `areal_number_density` | µm⁻² | Counting over a calibrated image area; specify the total area analyzed. | M3 |
| **Size of visible pores or macropores** `pore_diameter` | nm; µm | Direct measurement on surface or cross-section images; only sees pores open at the surface and above the resolution. | M1 |
| **Formation of an apatite layer (SBF test)** `apatite_formation` |  | Observation of globules or a covering layer after immersion; qualitative, to be confirmed by XRD or EDS (Ca/P ratio). | M1 |
| **Observed biological response (morphology of bacteria or cells, adhesion)** `biological` |  | Observation after fixation and drying of the cells; preparation (fixation, dehydration, critical-point drying) determines the appearance. | M1 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Accelerating voltage (or landing energy with beam deceleration)**<br/>`accelerating_voltage` | kV | acquisition | The voltage sets the interaction volume: at 20 kV electrons penetrate on the order of a micrometer and the image of small particles or thin films becomes blurred and transparent, whereas at 1–5 kV the outermost surface is seen with less charging on insulators. The same powder can thus look smooth or rough depending on the voltage (Goldstein et al.). Stated in only 10 v2 measurements out of 55. | M1, M5 |
| **Preparation: powder on carbon tape or dispersion deposited on silicon, fracture, polishing, cross section (cleavage, FIB, ion polishing), freeze-drying or critical-point drying of wet materials**<br/>`sample_preparation` |  | sample | A powder sprinkled on tape shows aggregates, a dilute dispersion deposited on a smooth substrate shows measurable isolated particles; an air-dried gel collapses whereas a critical-point-dried gel keeps its porosity. ISO 19749 makes preparation the primary source of deviation between measurements. Stated in 20 v2 measurements out of 57. | M3, M1 |
| **Metal coating: nature (Au, Au-Pd, Pt, C, Ir), method (sputtering, evaporation) and thickness or duration**<br/>`conductive_coating` | nm | sample | Insulators charge up and give distorted images without a conductive coating; but a 5 to 20 nm grainy gold coating adds its own texture and enlarges small particles by about twice its thickness, which biases sizes of the order of 10–50 nm. Carbon interferes less with EDS of heavy elements but masks the sample's carbon. Often omitted or stated without thickness. | M1 |
| **Magnification or field width and pixel size of the measured images**<br/>`magnification` |  | acquisition | Nominal magnification depends on the display format and cannot be compared between instruments; field width and pixel size are the useful quantities. ISO 19749 requires enough pixels per particle so that segmentation does not bias small sizes. Seen off-grid in 4 v2 measurements. | M3, M2 |
| **Number of particles, grains or pores measured**<br/>`particles_counted`<br/>*only if: particle size measured on the images* |  | data processing | As in TEM, the precision of the mean and especially of the width depends on the number of objects: the ISO 13322 record (2004 edition) indicates thousands of particles for repeatable volume-based means. Given in only one v2 measurement out of 55. | M6, M3 |
| **Measurement method: manual or automatic (thresholding, segmentation), software (ImageJ, Nano Measurer), intercept method for grains (ASTM E112)**<br/>`size_analysis_method`<br/>*only if: particle size measured on the images* |  | data processing | For a sintered ceramic, the mean grain size by linear intercept differs from the area-equivalent diameter by a geometric factor (ASTM E112 gives the conversions); for particles, the segmentation threshold sets the edge. The method must be given for a grain or particle size to be comparable. | M7, M8, M3 |
| **Quantity measured: area-equivalent diameter, maximum or minimum Feret, length and diameter of wires, mean intercept**<br/>`size_descriptor`<br/>*only if: particle size measured on the images* |  | data processing | For non-spherical objects or aggregates, the descriptors give very different values; ISO 19749 defines them and requires the one used to be declared. Papers write 'average size' without saying. | M3, M6 |

### Recommended (9)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Microscope (manufacturer, model) and gun (tungsten, LaB6, field emission)**<br/>`instrument_model` |  | instrument | A tungsten-filament SEM does not resolve 10 nm particles that a field-emission SEM does: the smallest measurable size depends on the gun and column. The model is generally stated and serves to judge the credibility of a reported size. | M1 |
| **Detector: secondary electrons (Everhart-Thornley, in-lens), backscattered electrons, transmitted electrons (STEM)**<br/>`detector` |  | acquisition | The detector chooses the contrast: topographic with secondaries, chemical with backscattered electrons (a heavy phase appears bright), with different resolutions. A particle boundary or a distinction between two phases can only be interpreted knowing the detector. Often visible in the image data bar but rarely written. | M1 |
| **Working distance**<br/>`working_distance` | mm | acquisition | A short distance improves resolution, a long one depth of field; it also determines the efficiency of in-lens detectors. It appears in the image data bar and is easy to transcribe. | M1 |
| **Probe current or spot size, aperture**<br/>`beam_current` | nA; pA | acquisition | The current sets the trade-off between image noise and probe diameter (resolution) and the dose received: a high current charges insulators and damages polymers and hybrid materials (Egerton et al.). | M1, M5 |
| **Vacuum mode: high vacuum, low vacuum, environmental (ESEM) with pressure and gas**<br/>`chamber_pressure` | Pa | acquisition | Low vacuum avoids coating insulators and allows hydrated samples to be observed, at the cost of resolution degraded by beam scattering in the gas; a hydrated sample observed under high vacuum shrinks or cracks. Seen off-grid in one v2 measurement. | M1 |
| **Magnification calibration (ISO 16700, ASTM E766) on a reference material (NIST RM 8820, certified gratings)**<br/>`calibration` |  | calibration | The scale of a SEM drifts with working distance, voltage and column state; ISO 16700 and ASTM E766 describe calibration on a reference material, and NIST RM 8820 covers magnifications from less than 10 to more than 100,000. Without calibration, a scale uncertainty of a few percent adds to every published size. | M2, M4, M9 |
| **Sample tilt (and projection correction applied to heights or thicknesses)**<br/>`tilt_angle` | ° | acquisition | A film thickness or nanowire height measured on a tilted image is foreshortened by a factor of sin or cos of the angle: without the angle and the correction, the value is wrong by several tens of percent at usual tilts (30–52°). | M1 |
| **Number of images and regions analyzed, choice of fields**<br/>`fields_of_view` |  | acquisition | A 'representative' image chosen by the author does not inform about homogeneity; ISO 19749 requires unbiased sampling of fields for a size distribution. Rarely stated. | M3 |
| **Reported statistics: mean ± standard deviation, median, fitted law, histogram**<br/>`size_statistic_reported` |  | data processing | The shape of the distribution (often lognormal) and the definition of the uncertainty change the reading of '120 ± 30 nm'; a histogram with the number of objects allows the width to be judged. | M3 |

<details>
<summary>What each source contributes (9)</summary>

- **M1**: Reference SEM textbook: electron-matter interactions and interaction volume, detectors, image formation and interpretation, preparation, coating, low vacuum, X-ray microanalysis.
- **M2**: Method for calibrating the magnification of SEM images with a reference material (preferably certified).
- **M3**: Standard for measuring size and shape distributions of nanoparticles by SEM: preparation, acquisition, image analysis, descriptors, report.
- **M4**: RM 8820 is used to calibrate the X and Y scales of SEMs, from less than 10 to more than 100,000 times, at low and high voltage, and to measure non-linearity.
- **M5**: Damage and artifacts under the SEM beam (charging, heating, hydrocarbon contamination) and ways to limit them.
- **M6**: Static image analysis for particle size, valid for optical and electron images: calibration, touching particles, number of particles (orders of magnitude cited in the record of the 2004 edition).
- **M7**: Comparison, planimetric (Jeffries) and intercept methods for mean grain size, with conversions between measurements; applicable to ceramics of similar structure.
- **M8**: Reference for the ImageJ software used to measure sizes.
- **M9**: American practice for SEM magnification calibration, equivalent to ISO 16700; title seen in the ANSI record, document not consulted.

</details>
