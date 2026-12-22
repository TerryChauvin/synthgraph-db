<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/AFM.md">Français</a> · <a href="../../../es/grids/measurements/AFM.md">Español</a></p>

# Atomic force microscopy (topography, sheet thickness, roughness)

`AFM` · [Back to measurement grids](README.md)

> A tip follows the surface and measures its roughness or the thickness of sheets.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 7 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| A1 | ISO 11952:2019, Surface chemical analysis — Scanning-probe microscopy — Determination of geometric quantities using SPM: Calibration of measuring systems, 2e éd. | standard | [link](https://www.iso.org/standard/67552.html) | not yet |
| A2 | Villarrubia J. S., Algorithms for scanned probe microscope image simulation, surface reconstruction, and tip estimation, Journal of Research of the National Institute of Standards and Technology 102 (1997) 425–454. | seminal article | [DOI](https://doi.org/10.6028/jres.102.030) | not yet |
| A3 | Nečas D., Klapetek P., Gwyddion: an open-source software for SPM data analysis, Central European Journal of Physics 10 (2012) 181–188. | article on the effect of a parameter | [DOI](https://doi.org/10.2478/s11534-011-0096-2) | not yet |
| A4 | Nemes-Incze P., Osváth Z., Kamarás K., Biró L. P., Anomalies in thickness measurements of graphene and few layer graphite crystals by tapping mode atomic force microscopy, Carbon 46 (2008) 1435–1442. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.carbon.2008.06.022) | not yet |
| A5 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | standard | [link](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | not yet |
| A6 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997). | standard | [link](https://www.iso.org/standard/72226.html) | not yet |

## Explanation

A nanometer-radius tip, carried by a microcantilever, scans the surface; the deflection, or the change in oscillation amplitude and phase of the cantilever, kept constant by a feedback loop that moves the tip in z, gives a height map with sub-nanometer vertical resolution. From it one obtains the thickness of sheets and films (step), the height and shape of nanoparticles, and surface roughness. The contact, intermittent contact (tapping) and non-contact modes differ in the applied force; derived modes measure mechanical, electrical or magnetic properties.

**What the grid covers.** Included: topographic imaging in contact, intermittent contact or pulsed force (PeakForce) mode, in air, liquid or controlled atmosphere; measurements of 2D sheet thickness, particle height and roughness. Excluded: quantitative mechanical measurements (modulus, adhesion, AFM nanoindentation, to be attached to mechanical_test), electrical and magnetic modes (KPFM, c-AFM, MFM) which would require their own settings, and scanning tunneling microscopy.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Surface roughness** `roughness` | nm | Arithmetic (Ra, Sa) or root-mean-square (Rq, Sq) mean of height deviations from the reference surface after leveling and filtering (ISO 21920-2 for profiles, ISO 25178-2 for surfaces); depends on scan area size, pixel size and tip. | A5, A6, A3 |
| **Thickness of a sheet or film, number of layers** `thickness_layers` | nm | Step height between substrate and sheet (profile or height histogram), divided by the thickness of one layer for the number of layers; the apparent thickness of the first sheet is biased by tapping parameters and adsorbates (Nemes-Incze et al.). | A4, A1 |
| **Nanoparticle height (reliable dimension) or lateral size (broadened by the tip)** `particle_size` | nm | The maximum height above the substrate is the reliable measurement; the lateral width is the dilation of the object by the tip and must be corrected or avoided. | A2 |
| **Surface morphology** `morphology` |  | Qualitative reading of the height map; shapes rounded by tip convolution. | A2 |
| **Dispersion of heights or thicknesses** `size_dispersity` | nm | Standard deviation of the heights measured on N objects; specify N. | A3 |
| **Sheet lateral dimension / thickness ratio** `aspect_ratio` |  | Ratio of a lateral size (corrected, or of large sheets for which broadening is negligible) to the thickness. | A2 |
| **Number of objects per unit area** `areal_number_density` | µm⁻² | Counting over the scanned area; specify the total area. | A3 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Mode: contact, intermittent contact (tapping), non-contact, pulsed force (PeakForce)**<br/>`afm_mode` |  | acquisition | The mode sets the force exerted and the contrast mechanism: in contact, a lateral force can move nanoparticles or tear sheets; in tapping, the apparent height depends on attractive and repulsive forces, so that Nemes-Incze et al. measure on the same graphene sheet apparent thicknesses that vary with the mode parameters. Stated in 2 v2 measurements out of 4. | A4, A1 |
| **Probe: material (Si, Si3N4, coated), nominal tip radius, cantilever spring constant and resonance frequency, commercial reference**<br/>`probe` | nm; N/m; kHz | instrument | The image is the dilation of the surface by the shape of the tip: an object narrower than the tip appears broadened by its radius, so that lateral widths of nanoparticles are overestimated while their heights remain correct (Villarrubia 1997). The cantilever stiffness sets the force and the choice of mode (soft cantilever for contact, stiff for tapping). Almost never stated, although the commercial reference would suffice. | A2, A1 |
| **Scanned area size**<br/>`scan_size` | µm | acquisition | Roughness depends on the observation scale: on a self-affine surface, Rq or Sq grow with the area size up to a correlation length; two roughness values measured over 1 × 1 µm² and 10 × 10 µm² cannot be compared. Surface texture standards tie every parameter to a scale (filters and evaluation area). Often visible on the image, rarely associated with the published value. | A5, A6 |
| **Preparation: substrate (cleaved mica, silicon, SiO2/Si, glass) and its roughness, deposition (drop, spin coating, dipping), rinsing, drying**<br/>`sample_preparation` |  | sample | The substrate must be much smoother than the objects measured: 1 nm sheets are measured on mica or silicon, not on glass. A layer of water or solvent and surfactant residues trapped under a sheet adds apparent thickness; Nemes-Incze et al. discuss these effects for graphene on SiO2. Seen off-grid in 2 v2 measurements. | A4, A1 |
| **Image processing: plane or polynomial subtraction, line alignment (flatten), filters, object exclusion masks**<br/>`image_processing` |  | data processing | Image leveling directly modifies heights and roughness: a plane or polynomial fit without a mask on an image containing a sheet or particle creates artificial troughs and changes the step height; low-pass filtering reduces roughness. Gwyddion and surface texture standards describe these operations, which articles summarize as "images were flattened". | A3, A5 |
| **Height or thickness measurement: line profile (number of profiles), height histogram (distance between substrate and object peaks), average over several objects**<br/>`height_measurement_method`<br/>*only if: height or thickness reported* |  | data processing | A single profile across a sheet edge gives a value sensitive to noise and folds; the distance between the height histogram peaks of substrate and sheet is more robust. The number of layers deduced from an AFM thickness must account for the offset of the first sheet, which Nemes-Incze et al. recommend checking against another method. | A4, A3 |
| **Reported roughness parameter (Ra, Rq profile; Sa, Sq areal; Rz, Sz) with area and filtering**<br/>`roughness_parameter`<br/>*only if: roughness reported* | nm | data processing | Ra and Rq differ (Rq ≈ 1.25 Ra for a Gaussian surface) and the value depends on area and filters; ISO 25178-2 defines areal parameters (Sa, Sq) and ISO 21920-2, which replaces ISO 4287, profile parameters. "RMS roughness" without area or processing is not reproducible. | A5, A6 |

### Recommended (7)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Feedback set point: free amplitude and amplitude ratio (tapping), normal force (contact), gains**<br/>`setpoint` | nm; nN | acquisition | Nemes-Incze et al. show that poorly chosen free amplitude and amplitude set point are the main cause of erroneous apparent thicknesses of graphene sheets in tapping, because they tip the interaction between attractive and repulsive regimes differently on the sheet and on the substrate. Too high a force in contact crushes soft materials. | A4 |
| **Number of points per line and of lines (pixel size)**<br/>`image_resolution` | pixels | acquisition | Pixel size, the ratio of scan size to number of points, bounds the smallest roughness wavelength and the lateral accuracy; 256 points over 10 µm give 40 nm pixels, larger than many measured particles. | A5, A3 |
| **Scan rate (lines per second)**<br/>`line_scan_rate` | Hz | acquisition | Too fast a scan prevents the feedback from following steps and rounds or clips edges, which underestimates step heights and roughness; trace and retrace images then differ. | A2, A4 |
| **Measurement medium: air (relative humidity), liquid, inert atmosphere**<br/>`relative_humidity` | % | acquisition | In air, a water meniscus between tip and surface adds a capillary force that depends on humidity and modifies apparent heights in tapping; hygroscopic materials or hydrogels change volume. Measuring in liquid removes the meniscus but changes the state of the sample. | A4 |
| **Calibration of the x, y, z axes on certified gratings and step heights (ISO 11952), date**<br/>`calibration` |  | calibration | Piezoelectric scanners exhibit nonlinearity, hysteresis and creep; ISO 11952 describes the characterization and calibration of the axes to make geometric measurements traceable to the meter. A sheet thickness of 0.7 nm is meaningful only if the z axis is calibrated to better than a few percent. | A1 |
| **Tip effect correction (blind reconstruction, erosion) or not**<br/>`tip_deconvolution` |  | data processing | Lateral dimensions of objects comparable in size to the tip radius are overestimated; Villarrubia describes the algorithms for tip reconstruction and image erosion. Without correction, an AFM lateral size of nanoparticles is not comparable with a TEM size: only the height is. | A2 |
| **Processing software (Gwyddion, NanoScope Analysis, SPIP, WSxM)**<br/>`software` |  | data processing | Software packages do not apply the same default processing (order of leveling, parameter definitions); Gwyddion, which is free, documents its algorithms. | A3 |

<details>
<summary>What each source contributes (6)</summary>

- **A1**: Characterization and calibration of the scanning axes of scanning probe microscopes for traceable geometric measurements, uncertainty model and report.
- **A2**: Geometric treatment of the tip-surface interaction: image simulation by dilation, surface reconstruction by erosion, blind tip estimation; practical recommendations. Accessible background reference for tip artifacts.
- **A3**: Reference free software for processing scanning probe images (leveling, height statistics, roughness, grains); documents the algorithms applied.
- **A4**: Shows that the apparent thickness of graphene sheets measured in tapping depends on the free amplitude and set point, and recommends checking the number of layers against another method; open-access arXiv version.
- **A5**: Definitions of areal texture parameters (Sa, Sq, Sz…) and filtered surfaces (S-L, S-F); mentions AFM as a possible measurement method.
- **A6**: Definitions of profile roughness parameters (Ra, Rq, Rz…); replaces ISO 4287, still cited by most articles.

</details>
