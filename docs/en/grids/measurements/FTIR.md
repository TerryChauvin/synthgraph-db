<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/FTIR.md">Français</a> · <a href="../../../es/grids/measurements/FTIR.md">Español</a></p>

# Fourier-transform infrared spectroscopy (transmission, ATR, diffuse reflectance)

`FTIR` · [Back to the measurement grids](README.md)

> Detects chemical groups from their absorption in the infrared.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 4 essential, 9 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | ASTM E1252-98(2021), Standard Practice for General Techniques for Obtaining Infrared Spectra for Qualitative Analysis, ASTM International, 2021. | standard | [link](https://store.astm.org/e1252-98r21.html) | not yet |
| R2 | Shimadzu Corporation, Measurement Methods for Powder Samples (KBr Pellet, Nujol, Diffuse Reflection, ATR), page technique « FTIR Talk » consultée en 2026. | review | [link](https://www.ssi.shimadzu.com/service-support/technical-support/analysis-basics/ftirtalk/talk8.html) | not yet |
| R3 | Shimadzu Corporation, Q: How deep does the infrared light penetrate at the position of contact between the prism and sample during ATR measurements?, FAQ FTIR consultée en 2026. | review | [link](https://www.shimadzu.com/an/service-support/faq/ftir/2/index.html) | not yet |
| R4 | Chalmers J. M., Mid-Infrared Spectroscopy: Anomalies, Artifacts and Common Errors, dans Chalmers J. M., Griffiths P. R. (dir.), Handbook of Vibrational Spectroscopy, John Wiley & Sons, 2006. | reference book | [DOI](https://doi.org/10.1002/9780470027325.s3101) | not yet |
| R5 | Harrick N. J., Internal Reflection Spectroscopy, Interscience Publishers, New York, 1967. | seminal article | no link | not yet |
| R6 | Emeis C. A., Determination of integrated molar extinction coefficients for infrared absorption bands of pyridine adsorbed on solid acid catalysts, Journal of Catalysis 141 (1993) 347–354. | article on the effect of a parameter | [DOI](https://doi.org/10.1006/jcat.1993.1145) | not yet |

## Explanation

A Michelson interferometer modulates broadband infrared radiation; the Fourier transform of the interferogram gives the absorption spectrum of the sample, usually in the mid-infrared (4000–400 cm−1). The bands correspond to vibrational modes that change the dipole moment: organic functional groups, water and hydroxyls, carbonates and nitrates, metal–oxygen bonds below 1000 cm−1. Depending on the sampling method (alkali halide pellet, attenuated total reflection, diffuse reflectance), the intensity and sometimes the position of the bands change.

**What the grid covers.** Included: transmission (KBr or CsI pellet, film, liquid cell), ATR, DRIFTS, in situ infrared with a probe molecule (pyridine, CO), infrared microspectroscopy. Excluded: Raman (Raman grid), near-infrared and far-infrared beyond the instrument's range (to be treated as a variant), coupled thermogravimetric analysis (TGA grid for mass loss). Acidity by NH3 desorption belongs to TPD_TPR; acidity by adsorbed pyridine monitored by infrared belongs here.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Infrared band (position, assignment, intensity)** `ftir_band` | cm−1 | Position of the absorbance maximum (or transmittance minimum) read on the spectrum, then assigned by comparison with tables or references. Assumptions: no saturation (absorbance preferably below 0.7 to stay linear), no shift linked to ATR or index dispersion, no contribution from KBr or the atmosphere. Intensity is comparable only with identical preparation and mode. | R4, R1, R3 |
| **Amount and nature of acid sites (Brønsted, Lewis) by pyridine adsorption** `acidity` | µmol/g | Integrated area of the bands at 1545 and 1450 cm−1 after desorption at a given temperature, converted into an amount by the Beer-Lambert law with integrated molar extinction coefficients (Emeis 1993): q = A·S/(ε·m), where S is the pellet area and m its mass. Assumptions: coefficients transferable from one solid to another (debated), homogeneous self-supporting pellet. | R6 |

## Settings

### Essential (4)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Sampling mode (pellet transmission, ATR, DRIFTS, film, paraffin oil mull)**<br/>`ir_sampling_mode` |  | sample | Pellet transmission gives an absorbance spectrum proportional to the amount traversed; ATR enhances low-wavenumber bands, because the penetration depth increases with wavelength (from about 0.5 to 5 µm between 4000 and 400 cm−1 for a ZnSe crystal); diffuse reflectance enhances weak bands and requires a Kubelka-Munk transformation. Positions may also shift in ATR for a high-index sample. The mode is given in about 40% of v2 measurements, indirectly through the preparation. | R1, R3, R4 |
| **Preparation (sample/KBr ratio, mass, grinding, pressure and diameter of the pellet, drying; deposit on the ATR crystal)**<br/>`sample_preparation` |  | sample | In a pellet, the usual proportion is 0.1 to 1% sample in 200 to 250 mg of KBr; too concentrated, the strong bands saturate; poorly ground, scattering distorts the baseline (Christiansen effect). Hygroscopic KBr adds water bands at 3400 and 1630 cm−1 that merge with the material's hydroxyls, and ordinary-grade KBr contains nitrate (band near 1384 cm−1) often wrongly attributed to the sample. The preparation is given in 16 v2 measurements out of 42. | R2, R4, R1 |
| **ATR crystal (diamond, ZnSe, Ge), angle of incidence, number of reflections**<br/>`atr_crystal`<br/>*only if: ATR mode* |  | instrument | The index of the crystal and the angle set the penetration depth: a Ge crystal (n ≈ 4) probes about three times less deeply than a ZnSe crystal (n ≈ 2.4) at 45°, which changes intensities and makes the spectrum more surface-sensitive. Diamond cuts off part of the spectrum near 2000–2300 cm−1 and below about 200 cm−1. Essential when ATR mode is used; given in 1 v2 measurement out of 42. | R3, R5 |
| **Recorded wavenumber range**<br/>`wavenumber_range` | cm⁻¹ | acquisition | The metal–oxygen vibrations of oxides, ferrites and spinels fall between 400 and 700 cm−1; a spectrum cut off at 500 or 600 cm−1 (limit of some ATR accessories or windows) does not allow the absence of these bands to be concluded. CsI pellets make it possible to go down to about 250 cm−1. ASTM E1252 covers 4000 to 50 cm−1. The range is given in 12 v2 measurements out of 42. | R1, R2 |

### Recommended (9)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrometer (manufacturer, model) and sampling accessory**<br/>`instrument_model` |  | instrument | The beam splitter and detector set the useful range and sensitivity; the accessory (single- or multiple-reflection ATR, heated DRIFTS cell) sets the effective optical path. Two spectra of the same solid taken on two different accessories do not have the same relative intensities. The instrument model is often given, the accessory much less so. | R1, R2 |
| **Spectral resolution**<br/>`spectral_resolution` | cm⁻¹ | acquisition | The common resolution of 4 cm−1 is sufficient for the broad bands of solids; it does not separate two carbonyl or hydroxyl bands a few cm−1 apart, and it changes the apparent height of narrow bands. It is indispensable for comparing positions to within a few cm−1. Given in 3 v2 measurements (off-grid). | R1 |
| **Number of accumulated interferograms**<br/>`number_of_scans` |  | acquisition | The signal-to-noise ratio grows as the square root of the number of accumulations (typically 16 to 256); for weak bands (groups grafted at low loading, adsorbed pyridine), an insufficient number makes the band indistinguishable from noise. It is rarely given, although it determines the detection of weak bands. | R1 |
| **Detector (DTGS, cooled MCT)**<br/>`detector` |  | instrument | An MCT detector is more sensitive and faster than a DTGS, but its range often stops near 650 cm−1; the choice sets both the accessible low end and the noise. Given in 2 v2 measurements (off-grid). | R1 |
| **Background spectrum (pure KBr pellet, clean ATR crystal, empty cell under gas)**<br/>`blank_reference` |  | calibration | A background recorded on a pure KBr pellet corrects for scattering and water adsorbed by the salt; a background taken on the empty sample holder leaves these contributions in the sample spectrum. In ATR, a poorly cleaned crystal adds the bands of the previous sample. Rarely specified. | R2, R4 |
| **Spectrometer purge (dry air, N2) or cell atmosphere**<br/>`atmosphere` |  | acquisition | Water vapor (sharp lines near 3600–3900 and 1400–1900 cm−1) and atmospheric CO2 (doublet near 2350 cm−1) vary between background and sample and leave spurious bands sometimes attributed to the material (adsorbed CO2, water). A stable purge or a documented atmospheric correction avoids these artifacts. | R4, R1 |
| **In situ pretreatment of the sample (vacuum degassing, temperature, duration) before measurement or probe adsorption**<br/>`pretreatment` |  | sample | Surface hydroxyls, water and carbonates depend on the thermal treatment under vacuum preceding the measurement; a non-activated catalyst shows mostly water. For acidity, the amount of pyridine retained depends on the activation temperature and the desorption temperature. Essential when acidity or hydroxyls are quantified. | R6, R1 |
| **Adsorbed probe molecule (pyridine, CO, NH3): pressure, adsorption and desorption temperature**<br/>`probe_gas` |  | acquisition | Pyridine distinguishes Brønsted sites (pyridinium ion, band near 1545 cm−1) from Lewis sites (near 1450 cm−1); the calculated amount of sites depends on the chosen desorption temperature (site strength) and on the integrated extinction coefficients used. Essential when acidity is reported. | R6 |
| **Spectrum processing (ATR correction, Kubelka-Munk, baseline, subtraction, normalization, smoothing)**<br/>`spectral_processing` |  | data processing | ATR correction compensates the enhancement of low-wavenumber bands, the Kubelka-Munk transformation makes a DRIFTS spectrum comparable to a transmission spectrum, and a badly placed baseline creates or erases shoulders. These processing steps change the relative intensities compared between samples; they are almost never described. | R3, R4 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Standard practice for obtaining infrared spectra (4000–50 cm−1) of liquids, solids and vapors: alkali halide pellets, ATR, diffuse reflectance, gas cells, films, suspensions.
- **R2**: Manufacturer's note (not peer-reviewed): usual proportions of a pellet (0.1 to 1% in 200–250 mg of KBr), background on a pure KBr pellet, adsorbed water, CsI for low wavenumbers, Kubelka-Munk transformation in diffuse reflectance.
- **R3**: Manufacturer's note: table of calculated penetration depths (ZnSe and Ge, 45°, n = 1.5) from 4000 to 400 cm−1, dependence on wavenumber, angle and prism index.
- **R4**: Chapter of the reference handbook on artifacts: water in KBr pellets, nitrate contaminating KBr, angle effects in ATR, diffuse reflectance, linearity (absorbance at most 0.7 for quantitative work).
- **R5**: Founding book on internal reflection: evanescent wave, penetration depth and effective depth, role of index and angle.
- **R6**: Integrated extinction coefficients of the pyridine bands on Brønsted and Lewis sites, the basis for quantifying acidity by infrared.

</details>
