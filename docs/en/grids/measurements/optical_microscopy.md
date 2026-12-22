<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/optical_microscopy.md">Français</a> · <a href="../../../es/grids/measurements/optical_microscopy.md">Español</a></p>

# Optical microscopy (bright field, dark field, polarized light, interference contrast, reflection or transmission)

`optical_microscopy` · [Back to the measurement grids](README.md)

> Shows the shape and size of objects of the order of a micrometer or larger, with light.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 6 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| O1 | Murphy D. B., Davidson M. W., Fundamentals of Light Microscopy and Electronic Imaging, 2e éd., Wiley-Blackwell, 2012. | reference book | [DOI](https://doi.org/10.1002/9781118382905) | not yet |
| O2 | ISO 13322-1:2014, Particle size analysis — Image analysis methods — Part 1: Static image analysis methods, 2e éd. | standard | [link](https://www.iso.org/standard/51257.html) | not yet |
| O3 | ASTM E112-24, Standard Test Methods for Determining Average Grain Size, ASTM International. | standard | [DOI](https://doi.org/10.1520/E0112-24) | not yet |
| O4 | Blake P., Hill E. W., Castro Neto A. H., Novoselov K. S., Jiang D., Yang R., Booth T. J., Geim A. K., Making graphene visible, Applied Physics Letters 91 (2007) 063124. | article on the effect of a parameter | [DOI](https://doi.org/10.1063/1.2768624) | not yet |
| O5 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/nmeth.2089) | not yet |
| O6 | Geim A. K., Novoselov K. S., The rise of graphene, Nature Materials 6 (2007) 183. | review | [link](https://arxiv.org/pdf/cond-mat/0702595) | not yet |

## Explanation

An objective forms a magnified image of the sample illuminated in transmission or reflection; contrast comes from absorption, reflection, birefringence (polarized light), scattering (dark field) or optical path differences (phase contrast, interference contrast). Lateral resolution is diffraction-limited to about 0.61 λ/NA, i.e. 0.2 to 0.3 µm at best in visible light. The technique is used to observe and measure objects of a few micrometers and more (crystals, grains, fibers, 2D flakes on a substrate), to identify birefringent or liquid-crystal phases and to estimate the number of layers of 2D flakes from their optical contrast.

**What the grid covers.** Included: upright or inverted optical microscopy, stereomicroscope, reflection observation of flakes on a substrate, observation between crossed polarizers, size measurement by image analysis, optical metallography. Excluded: fluorescence and confocal microscopy used for biological tests (biological_test), Raman or photoluminescence microscopy (Raman, PL), optical profilometry (profilometry).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Morphology (shape of crystals, grains, flakes; textures in polarized light)** `morphology` |  | Qualitative observation; limited to objects larger than the resolution (≈ 0.61 λ/NA); birefringent textures between crossed polarizers indicate orientational order. | O1 |
| **Size of micrometric objects or grains** `particle_size` | µm | Statistics of a descriptor measured on N objects after calibration on a stage micrometer (ISO 13322-1); mean grain size by intercepts or planimetry (ASTM E112). | O2, O3 |
| **Number of layers of 2D flakes estimated by optical contrast (proposed extension)** `thickness_layers` |  | Flake/substrate optical contrast compared with a Fresnel model or calibrated flakes, for a given SiO2 thickness and wavelength (Blake et al.); the vocabulary does not yet attach thickness_layers to optical microscopy. | O4 |
| **Aspect ratio of crystals, fibers or flakes (proposed extension)** `aspect_ratio` |  | Length / width measured object by object; not attached to this technique in the current vocabulary. | O2 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Observation mode: bright or dark field, transmission or reflection, crossed polarizers (with or without wave plate), phase contrast, differential interference contrast (DIC)**<br/>`illumination_mode` |  | acquisition | The mode changes what is seen: a birefringent phase or a liquid-crystal texture appears only between crossed polarizers, a transparent object is almost invisible in bright field and visible in phase contrast, a flake on a substrate is visible only in reflection by interference. A conclusion about phase or morphology is tied to the mode used. | O1, O4 |
| **Objective: magnification, numerical aperture, immersion (air, oil)**<br/>`objective` |  | instrument | The numerical aperture sets the resolution (≈ 0.61 λ/NA) and depth of field: a size of a few hundred nanometers measured with the × 10 objective is not resolved. For the optical contrast of 2D flakes, the numerical aperture also changes the mean angle of incidence and hence the calculated contrast. The objective magnification is often given, its aperture rarely. | O1, O4 |
| **Scale calibration on a stage micrometer (certified reticle) for each objective**<br/>`calibration` |  | calibration | Scale bars inserted by the software assume a calibration done with the same objective, adapter and camera; changing the adapter distorts all sizes. ASTM E112 and ISO 13322-1 make calibration on a stage micrometer a mandatory step. | O3, O2 |
| **Preparation: dispersion on a slide (medium, coverslip), deposition of flakes on a substrate, cutting, polishing and metallographic etching**<br/>`sample_preparation` |  | sample | For grains, polishing and chemical etching reveal the boundaries and condition the size measurement (ASTM E112); for particles, dispersion decides whether they are isolated or aggregated; for flakes, the substrate and its cleanliness condition their visibility. Stated in one of the 2 v2 measurements. | O3, O2 |
| **2D flakes: observation substrate and thickness of the dielectric layer (90 or 300 nm SiO2 on Si, other)**<br/>`substrate` |  | sample | The contrast of a graphene flake on SiO2/Si comes from interference in the oxide layer: Blake et al. show that it depends strongly on the SiO2 thickness and wavelength, with optima around 90 and 280–300 nm; Geim & Novoselov note that a monolayer can become invisible with 315 nm instead of 300 nm. The number of layers estimated by optical contrast is meaningless without this thickness. | O4, O6 |
| **Number of objects measured and of fields analyzed**<br/>`particles_counted`<br/>*only if: particle size measured on the images* |  | data processing | As for any image-based size analysis, precision depends on the number of objects: the note to ISO 13322 (2004 edition) indicates thousands of objects for a repeatable volume mean; ASTM E112 sets a minimum number of intercepts or grains per field and a number of fields. | O2, O3 |
| **Measurement method: manual, automatic thresholding, intercepts or planimetry (grains), software (ImageJ)**<br/>`size_analysis_method`<br/>*only if: particle size measured on the images* |  | data processing | The intercept method and Jeffries' planimetric method do not give the same quantity; ASTM E112 gives the conversions. For particles, the threshold sets the edge. The software and procedure allow the measurement to be redone. | O3, O5, O2 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Total magnification or field width and camera pixel size**<br/>`magnification` |  | acquisition | Total magnification (objective × tube × camera) is useful only when converted into pixel size on the sample; this is what bounds the precision of a size measurement on the image. ISO 13322-1 requires sufficient resolution to separate touching particles. | O2, O1 |
| **White light or monochromatic filter (wavelength, bandwidth), source**<br/>`illumination_wavelength` | nm | acquisition | The optical contrast of a thin flake varies with wavelength: a green or blue filter makes visible flakes that are invisible in white light on some oxides (Blake et al.). The wavelength also sets the resolution limit. | O4, O1 |
| **Camera: type, number of pixels, exposure and white balance settings**<br/>`detector` |  | instrument | An optical contrast measurement (flake/substrate intensity ratio) requires a linear camera response and a fixed exposure; compression and automatic white balance distort these ratios. For a simple morphological observation, the camera matters little. | O1, O4 |
| **Measured quantity: equivalent diameter, Feret, length and width, lateral flake size, ASTM grain size number**<br/>`size_descriptor` |  | data processing | Flakes and crystals are rarely isotropic; ISO 13322-1 defines the descriptors, ASTM E112 the grain size number. A size without a descriptor cannot be compared with a SEM or laser diffraction size. | O2, O3 |
| **2D flakes: optical contrast calculation (C = (I_substrat − I_feuillet)/I_substrat), color channel, calibration reference for the number of layers**<br/>`optical_contrast_method` |  | data processing | Blake et al. show that the measured contrast can serve as a quantitative tool for the number of layers, provided it is compared with a Fresnel model or with calibrated flakes (AFM, Raman) on the same substrate and in the same channel. A number of layers "estimated by contrast" without this reference is only an indication. | O4 |
| **Image acquisition and analysis software**<br/>`software` |  | data processing | Image analysis (thresholding, separation, measurement) depends on the software algorithms; ImageJ is the most cited and allows the macro used to be published. | O5 |

<details>
<summary>What each source contributes (6)</summary>

- **O1**: Reference book on optical microscopy: image formation, objectives and numerical aperture, resolution, contrast modes (dark field, phase, DIC, polarization), cameras and digital imaging.
- **O2**: Standard for size analysis by static image analysis (optical or electron): calibration, resolution, touching particles, complete pixel counting; the note to the 2004 edition gives the required numbers of particles (more than 6,000 for a volume mean, more than 61,000 for a D90, σg = 1.6).
- **O3**: Comparison, planimetric and intercept methods for grain size, calibration, preparation of micrographs, statistics and conversions; applicable to non-metallic materials of similar appearance.
- **O4**: Shows that the optical visibility of graphene depends strongly on SiO2 thickness and wavelength (optima around 90 and 300 nm), models the contrast with the Fresnel laws and uses it to count layers; free arXiv version.
- **O5**: Reference for the ImageJ software.
- **O6**: States that the discovery of graphene relied on its visibility in optical microscopy on a well-chosen SiO2 thickness, and that a 5% difference (315 nm instead of 300 nm) makes a monolayer invisible. Final pagination seen in bibliographies (Nat. Mater. 6, 183); DOI not recorded.

</details>
