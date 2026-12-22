<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/profilometry.md">Français</a> · <a href="../../../es/grids/measurements/profilometry.md">Español</a></p>

# Surface profilometry (stylus, optical interferometric or confocal): roughness and film thickness from a step

`profilometry` · [Back to the measurement grids](README.md)

> Measures the roughness of a surface or the thickness of a film from a step.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 7 recommended |
| **Sources** | 8, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| F1 | Leach R. K., The Measurement of Surface Texture using Stylus Instruments, Measurement Good Practice Guide No. 37, issue 2, National Physical Laboratory, Teddington (1re édition 2001). | reference book | [link](https://eprintspublications.npl.co.uk/2041/1/mgpg37.pdf) | not yet |
| F2 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997, ISO 13565-2 et -3). | standard | [link](https://www.iso.org/standard/72226.html) | not yet |
| F3 | ISO 21920-3:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 3: Specification operators (replaces ISO 4288). | standard | [link](https://www.ptb.de/cms/en/ptb/fachabteilungen/abt5/fb-51/ag-514/ag-514-rauheitskenngroessen/rauheitsmesstechniknormen515.html) | not yet |
| F4 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | standard | [link](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | not yet |
| F5 | ISO 25178-601:2025, Geometrical product specifications (GPS) — Surface texture: Areal — Part 601: Design and characteristics of contact (stylus) instruments, 2e éd. (remplace ISO 3274:1996). | standard | [link](https://www.iso.org/standard/79673.html) | not yet |
| F6 | ISO 5436-1:2000, Geometrical Product Specifications (GPS) — Surface texture: Profile method; Measurement standards — Part 1: Material measures. | standard | [link](https://www.iso.org/committee/54924/x/catalogue/p/0/u/0/w/1/d/0) | not yet |
| F7 | ISO 12179, Geometrical product specifications (GPS) — Surface texture: Profile method — Calibration of contact (stylus) instruments (édition 2021 retirée, remplacée par l'édition 2026). | standard | [link](https://www.iso.org/standard/72758.html) | not yet |
| F8 | Palová K., Kelemenová T., Kelemen M., Measuring procedures for evaluating the surface roughness of machined parts, Applied Sciences 13(16) (2023) 9385. | article on the effect of a parameter | [DOI](https://doi.org/10.3390/app13169385) | not yet |

## Explanation

A stylus profilometer moves a diamond tip of micrometer radius over the surface under a low force and records its vertical displacement, with nanometer vertical resolution over lengths of a few millimeters; an optical profilometer (white light interferometry, confocal microscopy or focus variation) reconstructs a height map without contact. Roughness is derived according to standardized parameters (Ra, Rq, Rz for profiles; Sa, Sq, Sz for areas) after separating form, waviness and roughness by filtering, and film thickness from the height of a step between film and substrate.

**What the grid covers.** Included: stylus contact profilometry (2D profile or areal by adjacent scans), white light optical interferometry, confocal microscopy and focus variation used for topography; roughness and step height. Excluded: atomic force microscopy (AFM), ellipsometry and reflectometry for film thickness, curvature measurement for stresses. The vocabulary currently files optical and stylus profilometry under a single name with the setting method; the grid keeps this choice.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Surface roughness** `roughness` | nm; µm | Standardized parameter calculated on the filtered profile or surface: Ra (arithmetic mean of deviations), Rq (root mean square), Rz (maximum height) according to ISO 21920-2, or Sa, Sq, Sz according to ISO 25178-2; depends on the λs/λc cut-offs, the evaluation length and the tip radius or objective. | F2, F4, F3 |
| **Film thickness by step height (proposed extension)** `thickness_layers` | nm; µm | Difference between the mean levels on either side of a film/substrate step, measured outside the transition zone on several steps; the vocabulary does not yet attach thickness_layers to profilometry. | F6, F1 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Principle: stylus (contact), coherence scanning interferometry (CSI), confocal, focus variation, laser**<br/>`profilometer_principle` |  | instrument | The principles do not measure the same surface: the stylus mechanically filters out valleys narrower than its tip, optical methods are distorted by transparent materials or materials of heterogeneous reflectivity (transparent thin films, metal/oxide interfaces) and by steep slopes. The same surface gives different roughness values depending on the method. Stated in both v2 measurements. | F1, F5 |
| **Stylus: tip radius and cone angle**<br/>`stylus_tip_radius`<br/>*only if: stylus profilometer* | µm | instrument | The tip acts as a mechanical filter: a 2 µm radius (a common value, used for example by Palová et al.) does not penetrate narrower valleys and underestimates the roughness of fine surfaces. Profile standards associate a tip radius with each filter combination (λs, λc); without a radius, a stylus roughness cannot be compared with another. | F1, F5, F8 |
| **Optical profilometer: objective (magnification, numerical aperture), interferometry mode**<br/>`objective`<br/>*only if: optical profilometer* |  | instrument | The numerical aperture sets the lateral resolution and the maximum measurable slope; the magnification sets the field and pixel size. Like the tip radius for the stylus, the objective sets the smallest roughness wavelength seen. | F4 |
| **Evaluation length (profile) or measured area, number of profiles**<br/>`scan_size` | mm ; µm | acquisition | Profile standards set the evaluation length as a multiple of the cut-off length (five sampling lengths by default); a roughness measured over 100 µm and over 4 mm does not cover the same wavelengths. An area or several parallel profiles give a more representative average than a single profile. | F3, F1 |
| **Filtering: cut-off lengths λs and λc (profile) or S and L operators / nesting indices (areal), Gaussian filter, form removal**<br/>`filter_cutoff`<br/>*only if: roughness reported* | mm ; µm | data processing | Roughness is by definition the part of the profile between the λs and λc cut-offs; changing λc changes Ra on the same surface, which Palová et al. show on non-periodic profiles. ISO 21920-3 (which replaces ISO 4288) sets the rules for choosing cut-offs and ISO 25178-2 the S-L filtered surfaces. Materials chemistry papers almost never give them. | F3, F2, F4, F8 |
| **Reported parameter: Ra, Rq, Rz (profile); Sa, Sq, Sz (areal)**<br/>`roughness_parameter`<br/>*only if: roughness reported* | nm; µm | data processing | The parameters are not interchangeable: Rz, a peak-to-valley height, is several times larger than Ra for the same surface. ISO 21920-2 (profile, replaces ISO 4287) and ISO 25178-2 (areal) give the definitions; "roughness = 50 nm" without a parameter cannot be interpreted. | F2, F4 |
| **Film thickness: creation of the step (masking during deposition, scratch, etching, peeled tape) and number of steps measured**<br/>`step_height_preparation`<br/>*only if: thickness measured on a step* |  | sample | A scalpel scratch may cut into the substrate or leave ridges, a mask may create an edge thickened by shadowing: the step height depends on how it was prepared. The height must be evaluated on both sides of the step, excluding the transition zone, as for the step height standards of ISO 5436-1. | F6, F1 |

### Recommended (7)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Instrument (manufacturer and model)**<br/>`instrument_model` |  | instrument | The model sets the vertical resolution, the measuring range and the default filtering options of the software; it allows the nominal characteristics described by ISO 25178-601 for stylus instruments to be found. | F5 |
| **Stylus: contact force**<br/>`stylus_force` | mg ; mN | acquisition | Too high a force scratches or indents soft films (polymers, porous layers, hydrogels), which distorts step height and roughness and may damage the sample; the NPL good practice guide describes this effect and tip wear. | F1 |
| **Stylus traverse or scan speed**<br/>`scan_speed` | µm/s | acquisition | With a stylus, too high a speed makes the tip jump off asperities; a study of roughness measurement procedures on machined parts finds a significant effect of scan speed on Ra, Rz, Sa and Sz. | F8, F1 |
| **Lateral sampling interval (points per profile, profile spacing)**<br/>`sampling_interval` | µm | acquisition | The interval must be small compared with the λs cut-off for filtering to be correct; the same study shows that point spacing affects all profile and areal parameters. | F8, F3 |
| **Removal of form and tilt (line, polynomial, plane), masking, interpolation of unmeasured points**<br/>`image_processing` |  | data processing | Form removal precedes filtering and changes the roughness; a substrate curvature that is not removed appears as waviness. In optical profilometry, unmeasured points (steep slopes, low reflectivity) are often interpolated, which smooths the surface. | F4, F1 |
| **Vertical and lateral calibration on step height and roughness standards (ISO 5436-1), verification according to ISO 12179**<br/>`calibration` |  | calibration | The vertical amplification of the sensor and the lateral linearity are calibrated on material step height and roughness standards (ISO 5436-1); ISO 12179 describes the calibration of stylus instruments. A film thickness of 50 nm is traceable only with a height standard of the same order. | F6, F7 |
| **Analysis software (manufacturer's software, MountainsMap, Gwyddion)**<br/>`software` |  | data processing | The default filtering settings differ from one software package to another; ISO 5436-2 provides software measurement standards to verify parameter calculations. Stated in both v2 measurements. | F1, F2 |

<details>
<summary>What each source contributes (8)</summary>

- **F1**: Good practice guide of the UK national laboratory: stylus instruments (ISO 3274), tips and forces, filters and cut-offs, profile parameters (ISO 4287), standards (ISO 5436-1) and error sources. Accessible background reference; it does not cover optical methods. Date of issue 2 not recorded.
- **F2**: Definitions of profile roughness parameters (Ra, Rq, Rz…), which replace those of ISO 4287 still cited by most papers.
- **F3**: Rules for choosing specification operators (cut-off lengths, evaluation length); title and replacement seen on the PTB roughness standards page.
- **F4**: Areal parameters (Sa, Sq, Sz…) and S-L and S-F filtered surfaces for 3D topography measurements (optical or stylus).
- **F5**: Design and metrological characteristics of stylus instruments, also applicable to profile measurements.
- **F6**: Material measurement standards (step height, roughness) and their evaluation method, to which film thickness measurement by step is reduced.
- **F7**: Calibration and adjustment of the metrological characteristics of stylus instruments using standards.
- **F8**: Stylus study (2 µm, 60° tip) on a roughness standard showing the significant effect of scan speed and point spacing on Ra, Rz, Sa and Sz, the effect of cut-off choice and the minimum number of measurements; applies ISO 21920-3.

</details>
