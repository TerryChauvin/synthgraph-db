<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/Raman.md">Français</a> · <a href="../../../es/grids/measurements/Raman.md">Español</a></p>

# Raman spectroscopy (micro-Raman)

`Raman` · [Back to the measurement grids](README.md)

> Detects bond vibrations with a laser: phases, carbon defects, strain.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 4 essential, 11 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Ferrari A. C., Robertson J., Interpretation of Raman spectra of disordered and amorphous carbon, Physical Review B 61 (2000) 14095–14107. | seminal article | [DOI](https://doi.org/10.1103/PhysRevB.61.14095) | not yet |
| R2 | Ferrari A. C., Robertson J., Resonant Raman spectroscopy of disordered, amorphous, and diamondlike carbon, Physical Review B 64 (2001) 075414. | article on the effect of a parameter | [DOI](https://doi.org/10.1103/PhysRevB.64.075414) | not yet |
| R3 | Cançado L. G., Jorio A., Martins Ferreira E. H., Stavale F., Achete C. A., Capaz R. B., Moutinho M. V. O., Lombardo A., Kulmala T. S., Ferrari A. C., Quantifying defects in graphene via Raman spectroscopy at different excitation energies, Nano Letters 11 (2011) 3190–3196. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nl201432g) | not yet |
| R4 | Pimenta M. A., Dresselhaus G., Dresselhaus M. S., Cançado L. G., Jorio A., Saito R., Studying disorder in graphite-based systems by Raman spectroscopy, Physical Chemistry Chemical Physics 9 (2007) 1276–1291. | review | [DOI](https://doi.org/10.1039/b613962k) | not yet |
| R5 | ASTM E1840-96(2022), Standard Guide for Raman Shift Standards for Spectrometer Calibration, ASTM International, 2022. | standard | [DOI](https://doi.org/10.1520/E1840-96R22) | not yet |
| R6 | ASTM E2911-23, Standard Guide for Relative Intensity Correction of Raman Spectrometers, ASTM International, 2023. | standard | [link](https://store.astm.org/e2911-23.html) | not yet |
| R7 | Alim K. A., Fonoberov V. A., Shamsa M., Balandin A. A., Micro-Raman investigation of optical phonons in ZnO nanocrystals, Journal of Applied Physics 97 (2005) 124313. | article on the effect of a parameter | [DOI](https://doi.org/10.1063/1.1944222) | not yet |

## Explanation

A monochromatic laser excites the sample; a small fraction of the scattered light has lost (Stokes) or gained (anti-Stokes) the energy of a vibrational mode that changes the polarizability. The spectrum, in Raman shift (cm−1), identifies phases (fingerprint of oxide polymorphs), informs on the order of carbons (D and G bands), the number of layers of a 2D material, strain and doping. The measurement is usually made under a microscope, on a spot of about a micrometer, which makes it local and sensitive to laser heating.

**What the grid covers.** Included: dispersive Raman under a microscope, Fourier-transform Raman (1064 nm), resonance Raman, Raman mapping, temperature-dependent Raman. Excluded: surface-enhanced Raman scattering (SERS) when used as an analyte detection assay (to be treated as an assay), photoluminescence recorded on a Raman spectrometer (PL grid), infrared (FTIR grid).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Raman band (position, assignment)** `raman_band` | cm−1 | Position of the maximum or fitted center, relative to the calibrated axis; assignment by comparison with reference spectra of the phase. Assumptions: calibrated axis, no shift due to laser heating (checked at several powers), no substrate strain. | R5, R7 |
| **Intensity ratio of the D and G bands of carbons** `raman_ID_IG` |  | Ratio of the heights or areas of the D (around 1350 cm−1) and G (around 1580–1600 cm−1) bands after deconvolution. For nanocrystalline graphite, the crystallite size La follows from an empirical relation inversely proportional to the ratio, with a wavelength-dependent constant; for graphene, the inter-defect distance LD also depends on E_L (Cançado et al. 2011). In highly disordered carbons, the relation reverses (Ferrari and Robertson amorphization trajectory): the same ratio corresponds to two levels of disorder. | R1, R3, R4 |
| **Full width at half maximum of a Raman band** `FWHM` | cm−1 | Width of the fitted component, broadened by the instrument resolution. It serves as an indicator of disorder (G width) or size (confinement); symmetric broadening may come from heating, asymmetric broadening from confinement or electron-phonon coupling. | R1, R7 |
| **Phase identified by its Raman fingerprint** `phase` |  | Presence of the characteristic bands of a polymorph (anatase, rutile; MoS2 phases; carbonates) compared with reference spectra. Local (1 µm spot) and sensitive to poorly crystallized phases that diffraction does not see; laser heating can create the observed phase. | R7, R4 |
| **Degree of order or crystallinity derived from Raman** `crystallinity` |  | Qualitative or semi-quantitative: G width and position, ID/IG ratio, presence of the 2D band for carbons. Assumes an order model suited to the regime (nanocrystalline or amorphous) according to Ferrari and Robertson. | R1, R2 |
| **Number of layers of a 2D material** `thickness_layers` | layers | Shape and width of the 2D band, I2D/IG ratio for graphene; separation between two modes for dichalcogenides. Assumptions: same wavelength as the calibration, controlled substrate and doping effects; Pimenta et al. summarize monolayer/multilayer identification. | R4 |

## Settings

### Essential (4)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Excitation laser wavelength**<br/>`excitation_wavelength` | nm | acquisition | In carbons, the D-band position and the ID/IG ratio depend on the laser energy (the ratio varies as E_L^−4 for a given defect density according to Cançado et al.); in semiconductors, excitation close to the band gap makes the scattering resonant and changes relative intensities and heating. Visible excitation of a luminescent material can drown the spectrum in fluorescence. Given in 7 of 9 v2 measurements. | R2, R3, R7 |
| **Laser power on the sample (after filters) and power density**<br/>`laser_power` | mW | acquisition | Nanometric powders and oxides conduct heat poorly: a 1 µm spot and a few mW can heat them by several hundred degrees. Alim et al. attribute to local heating, not phonon confinement, red shifts of up to 14 cm−1 on ZnO nanocrystals; heating can also transform a phase (anatase to rutile, oxidation of a sulfide). The reference authors on graphene work below 1 mW to avoid it. Power is given in only 3 of 9 v2 measurements. | R7, R3 |
| **Wavenumber calibration (silicon at 520.7 cm−1, lamp lines, ASTM E1840 standards)**<br/>`instrument_standard` |  | calibration | Articles interpret shifts of a few cm−1 (strain, doping, size, substitution); without a recent calibration of the wavenumber axis, an instrument drift of the same magnitude is indistinguishable from the effect. ASTM E1840 provides reference shifts of pure compounds, useful when the exact laser wavelength is uncertain. Almost never reported. | R5 |
| **Band deconvolution (number of bands, Lorentzian, Gaussian or BWF shapes, heights or areas)**<br/>`fitting`<br/>*only if: deconvolution or intensity ratio (ID/IG…) reported* |  | data processing | The ID/IG ratio can be a height or an area ratio, and the 1000–1700 cm−1 region of disordered carbons is deconvoluted into two to five bands depending on the authors; these choices change the value markedly, so two published ratios can only be compared with the same method. Ferrari and Robertson define the parameters to extract (positions, widths, intensity ratio) and their link with structure. The fit is rarely described. | R1, R4 |

### Recommended (11)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrometer (manufacturer, model), grating and detector**<br/>`instrument_model` |  | instrument | The grating (lines per mm) and focal length set the dispersion and resolution; the detector sets the spectral response, hence relative intensities that differ between instruments, which ASTM E2911 proposes to correct. The model is almost always given, the grating rarely. | R6 |
| **Objective (magnification, numerical aperture) and spot size**<br/>`objective_magnification` |  | instrument | The objective sets the spot size (about 1 µm with a ×100) and therefore the power density at equal power, as well as the probed volume; a long-working-distance ×50 spreads the power over a larger area. Without it, power alone does not allow heating to be estimated. Given in 2 v2 measurements (off-grid). | R3, R7 |
| **Spectral intensity response correction (NIST SRM 224x standards, calibrated lamp)**<br/>`intensity_axis_correction` |  | calibration | Optics transmission and detector efficiency vary with wavelength: two instruments give different intensity ratios for the same sample. ASTM E2911 describes the correction with NIST luminescent glasses. It matters when ratios of distant bands (ID/IG and I2D/IG) are compared between laboratories. | R6 |
| **Spectral resolution (grating, slit)**<br/>`spectral_resolution` | cm⁻¹ | instrument | A resolution of 1 to 4 cm−1 is enough for most bands of solids; a coarser resolution broadens narrow bands, which distorts the FWHM values used as indicators of order or size, and prevents separating D' from G in carbons. | R4, R3 |
| **Recorded Raman shift range**<br/>`wavenumber_range` | cm⁻¹ | acquisition | Lattice modes of oxides and chalcogenides are often below 200 cm−1, accessible only with suitable rejection filters; the 2D band of carbons (around 2700 cm−1), indispensable for counting layers, is outside a window centered on 1000–1800 cm−1. The range tells what the absence of a band means. | R4 |
| **Acquisition time per spectrum**<br/>`exposure_time` | s | acquisition | The exposure time sets the collected signal, but also the dose received: a photosensitive or fragile material (MOF, polymer, graphene oxide) can evolve during acquisition. It is given in 3 v2 measurements (off-grid). | R7 |
| **Number of accumulations per spectrum**<br/>`number_of_scans` |  | acquisition | Accumulation improves the signal-to-noise ratio and allows cosmic rays to be removed by comparing acquisitions; it also multiplies the dose. Together with exposure time, it governs the detection of weak bands (D' and D3 in carbons, minor phases). | R4 |
| **Number of points or areas measured (mapping)**<br/>`replicates` |  | acquisition | The 1 µm spot sees only a tiny part of a powder or film: an ID/IG ratio or a minor phase varies from point to point. A single spectrum presented as representative says nothing about the dispersion; the mean and standard deviation over several points, or a map, do. Rarely given. | R4 |
| **Preparation (pressed powder, deposit on slide or substrate, transferred film, encapsulation)**<br/>`sample_preparation` |  | sample | The substrate (Si/SiO2, glass, metal) adds its bands and modulates the intensities of 2D materials through interference; a compacted powder removes heat better than a loose one. For air-sensitive materials, encapsulation prevents photo-induced oxidation. | R3, R7 |
| **Measurement temperature (ambient or heating/cooling stage)**<br/>`measurement_temperature` | K | acquisition | Band positions and widths vary with temperature (anharmonicity); a temperature-dependent measurement also serves to calibrate laser heating. The anti-Stokes/Stokes ratio gives the actual local temperature, often higher than the set point. | R7 |
| **Processing (fluorescence background subtraction, cosmic-ray removal, normalization)**<br/>`spectral_processing` |  | data processing | The fluorescence background, often large for doped carbons and organic materials, is subtracted with a polynomial or a baseline whose choice changes band areas and ratios. Normalization (to G, to the strongest band) governs intensity comparisons between samples. | R4, R2 |

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Three-stage model linking the positions, intensities and widths of the D and G bands to the order of carbons; reference for the interpretation of ID/IG.
- **R2**: Band dispersion with excitation wavelength (785 to 229 nm): shows that the D position and ID/IG ratio depend on the laser.
- **R3**: Relation between ID/IG, defect density and laser energy; measurements at about 1 mW to avoid heating, spot of about 1 µm with a ×100.
- **R4**: Review of the D, D' and G' (2D) bands, of the empirical relation between crystallite size and intensity ratio, and of monolayer/multilayer identification. No open-access Raman handbook found for materials in general.
- **R5**: Reference Raman shifts of pure compounds (averages of seven laboratories) for calibrating the wavenumber axis.
- **R6**: Spectral intensity response correction with NIST SRM 2241 to 2246 standards or a calibrated source, and validation of the correction.
- **R7**: Shows that even a low-power UV laser strongly heats ZnO nanocrystals (shifts of up to 14 cm−1) and that these shifts do not come from confinement; non-resonant excitation does not cause notable heating.

</details>
