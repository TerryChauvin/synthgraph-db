<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/SAED.md">Français</a> · <a href="../../../es/grids/measurements/SAED.md">Español</a></p>

# Selected-area electron diffraction (TEM)

`SAED` · [Back to the measurement grids](README.md)

> Gives the diffraction pattern of a small area chosen in the electron microscope.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 4 essential, 5 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| E1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | reference book | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | not yet |
| E2 | ISO 25498:2025, Microbeam analysis — Analytical electron microscopy — Selected area electron diffraction analysis using a transmission electron microscope (replaces ISO 25498:2018 and 2010). | standard | [link](https://standards.iteh.ai/catalog/standards/iso/ca4713de-bc0e-4451-be7c-dc83428e3511/iso-25498-2025) | not yet |
| E3 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | review | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | not yet |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/nmeth.2089) | not yet |

## Explanation

In a transmission electron microscope, an aperture placed in the image plane of the objective selects a region of the sample (on the order of 0.1 to a few micrometers), whose diffraction pattern is recorded in the focal plane. Because the electron wavelength (2.51 pm at 200 kV) is very short, the Bragg angles are small and the pattern is a planar section of reciprocal space: spots for a single crystal oriented along a zone axis, rings for a polycrystal, diffuse halos for an amorphous solid. d spacings are obtained from the camera relation R·d = λL, after calibration of the constant λL.

**What the grid covers.** Included: selected-area diffraction on dispersed powders, cross sections and thin foils, in spot or ring mode, indexing and d measurement. Convergent or nanometric beam variants (CBED, NBED, precession) and the Fourier transform of high-resolution images do not belong to this grid: the FFT of an HRTEM image is handled in the TEM grid. 3D electron diffraction for structure solution is not covered.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Interplanar spacing** `d_spacing` | Å; nm | d = λL / R, where R is the distance between the spot (or ring) and the center, preferably measured as half the distance between symmetric spots; λL is the calibrated camera constant. Accuracy on the order of one percent at best. | E2, E1 |
| **Phase identified by indexing** `phase` |  | Matching of the d spacings and angles between spots (or of the sequence of rings) with a reference structure; poorly discriminating between similar phases without calibration, to be cross-checked with X-ray diffraction. | E2, E1 |
| **Single-crystal, polycrystalline or amorphous character of the selected area** `crystallinity` |  | Discrete spots (single crystal), continuous or spotty rings (polycrystal, more or less textured), diffuse halos (amorphous); applies to the selected area and can be altered by irradiation. | E1, E3 |
| **Estimated lattice parameters** `lattice_parameter` | Å | Calculated from several indexed d spacings; uncertainty much larger than that of an X-ray diffraction refinement. | E2 |
| **Superstructure spots assigned to vacancy ordering** `oxygen_vacancy_evidence` |  | Additional reflections (superstructure) interpreted as vacancy ordering; to be distinguished from double diffraction and from forbidden reflections made visible by thickness. | E1 |

## Settings

### Essential (4)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Accelerating voltage**<br/>`accelerating_voltage` | kV | instrument | The voltage sets the relativistic wavelength of the electrons and therefore, with the camera length, the conversion of ring radii into d spacings; it also determines irradiation damage (atom displacement above a voltage threshold, stronger radiolysis at low voltage for insulating or organic materials). Usual values 80 to 300 kV. | E1, E3 |
| **Nominal camera length (or camera constant λL)**<br/>`camera_length` | cm | acquisition | The d spacing is calculated as d = λL/R: without a calibrated camera length, distances measured on a pattern are not absolute and indexing cannot distinguish two phases with similar cells. The nominal length displayed by the microscope depends on lens excitation and sample height; ISO 25498 describes the calibration of the diffraction constant. | E2, E1 |
| **Calibration of the camera constant on a standard (evaporated polycrystalline gold or aluminum, TlCl) or on a known phase of the sample**<br/>`calibration` |  | calibration | Calibration on a polycrystalline film with known rings, under the same optical conditions and at the same height as the sample, reduces the uncertainty on d to about one percent; without it, it can reach several percent, too much to separate polymorphs. ISO 25498 makes it a step of the method. Papers write 'SAED pattern indexed to' without saying how the scale was established. | E2, E1 |
| **Reference card or structure used for indexing (PDF, CIF)**<br/>`reference_pattern`<br/>*only if: rings or spots indexed* |  | data processing | Indexing consists in matching the measured distances and angles to a structure: without the reference, a reader cannot check whether neighboring phases (anatase and rutile, spinels) were ruled out. Since SAED is less accurate than X-ray diffraction, the assignment must be consistent with the latter. | E2, E1 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Area selection aperture: diameter (or size of the selected area referred to the sample)**<br/>`selected_area_aperture` | µm | acquisition | The size of the selected area determines what the pattern represents: a single crystal, a few grains or an aggregate of many nanoparticles (rings). A 'single-crystalline' or 'polycrystalline' conclusion holds only for that area; the selection error due to spherical aberration limits the smallest area truly selected. | E1, E2 |
| **Zone axis and tilt (spot pattern of a single crystal)**<br/>`zone_axis` |  | acquisition | A spot pattern can be indexed unambiguously only if the zone axis is identified and, often, confirmed by a second axis obtained by tilting; a single section of reciprocal space may be compatible with several phases. The zone axis also informs about the growth direction of nanowires or the orientation of facets. | E1, E2 |
| **Preparation: powder dispersion on a grid (solvent, sonication), thin foil (ion milling, FIB, ultramicrotomy), support**<br/>`sample_preparation` |  | sample | The thickness and the support (amorphous carbon film) add diffuse scattering; a ground powder or ion milling can amorphize or transform the surface. The same conditions as for TEM imaging apply; they are given in 14 v2 TEM measurements out of 53. | E1 |
| **Dose or electron current density, low-dose mode, specimen holder temperature (cryo)**<br/>`electron_dose` | e⁻/Å² | acquisition | MOFs, COFs, hybrid perovskites, zeolites and polymers amorphize under the beam within seconds or minutes: an 'amorphous' pattern can result from the measurement itself. Egerton et al. describe radiolysis, heating, charging and atom displacement, and mitigation strategies (low dose, cooling). Almost never reported. | E3 |
| **Pattern measurement: ring radii or distances between symmetric spots, integrated radial profile, software (ImageJ, CrysTBox, ProcessDiffraction, DigitalMicrograph)**<br/>`pattern_measurement_method` |  | data processing | The center of the pattern, saturated by the transmitted beam, is hard to locate: ISO 25498 recommends measuring the distance between two symmetric spots hkl and −h−k−l rather than a radius. Radial integration of a ring pattern gives a profile comparable to an X-ray pattern. The method determines the precision of the published d values. | E2, T6 |

<details>
<summary>What each source contributes (4)</summary>

- **E1**: Reference manual of transmission electron microscopy: formation and indexing of diffraction patterns, area selection aperture, camera constant, zone axes, double diffraction.
- **E2**: Standard of the method: acquisition of patterns, indexing, calibration of the diffraction constant, measurement of distances between symmetric spots rather than from the saturated center.
- **E3**: Highly cited review of irradiation damage (heating, charging, radiolysis, displacement, sputtering, contamination) and strategies to reduce it; justifies the dose setting.
- **T6**: Reference for the ImageJ software, used to measure patterns and images.

</details>
