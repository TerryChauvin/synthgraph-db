<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/PL.md">Français</a> · <a href="../../../es/grids/measurements/PL.md">Español</a></p>

# Photoluminescence (steady-state spectra, excitation, time-resolved decays, quantum yield)

`PL` · [Back to the measurement grids](README.md)

> Measures the light re-emitted after excitation: color, lifetime, quantum yield.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 13 recommended |
| **Sources** | 8, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Lakowicz J. R., Principles of Fluorescence Spectroscopy, 3e édition, Springer, 2006. | reference book | [DOI](https://doi.org/10.1007/978-0-387-46312-4) | not yet |
| R2 | Brouwer A. M., Standards for photoluminescence quantum yield measurements in solution (IUPAC Technical Report), Pure and Applied Chemistry 83 (2011) 2213–2228. | recommendation | [DOI](https://doi.org/10.1351/PAC-REP-10-09-31) | not yet |
| R3 | Würth C., Grabolle M., Pauli J., Spieles M., Resch-Genger U., Relative and absolute determination of fluorescence quantum yields of transparent samples, Nature Protocols 8 (2013) 1535–1550. | review | [DOI](https://doi.org/10.1038/nprot.2013.087) | not yet |
| R4 | de Mello J. C., Wittmann H. F., Friend R. H., An improved experimental determination of external photoluminescence quantum efficiency, Advanced Materials 9 (1997) 230–232. | seminal article | [DOI](https://doi.org/10.1002/adma.19970090308) | not yet |
| R5 | Sillen A., Engelborghs Y., The correct use of « average » fluorescence parameters, Photochemistry and Photobiology 67 (1998) 475–486. | article on the effect of a parameter | [link](https://lirias.kuleuven.be/54753) | not yet |
| R6 | Nair G., Zhao J., Bawendi M. G., Biexciton quantum yield of single semiconductor nanocrystals from photon statistics, Nano Letters 11 (2011) 1136–1140. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nl104054t) | not yet |
| R7 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommendation | [DOI](https://doi.org/10.1351/pac199567101699) | not yet |
| R8 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 June 2024). | standard | [link](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | not yet |

## Explanation

The sample is excited by light with energy above its band gap or its absorption transition; the re-emitted light is recorded as a function of wavelength (emission spectrum), of excitation wavelength at fixed emission (excitation spectrum), or of time after a pulse (decay, lifetime). The quantum yield is the ratio of photons emitted to photons absorbed, measured relative to a standard or absolutely in an integrating sphere. Photoluminescence is used to characterize emitters (nanocrystals, carbon dots, doped phosphors, perovskites), defects and carrier recombination, and to build sensing probes based on fluorescence quenching or enhancement.

**What the grid covers.** Included: PL of solutions, films and powders, PLE, decays by time-correlated single-photon counting (TCSPC) or streak camera, relative and absolute quantum yield, temperature-dependent PL, fluorescence-based sensing assays (the PL measurement and its calibration). Excluded: single-particle spectroscopy (single_particle_spectroscopy grid), electroluminescence and device tests (device_test), transient absorption, Raman.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Emission maximum** `PL_emission_peak` | nm | Reading of the maximum of the corrected spectrum at a given excitation. Assumptions: spectrum corrected for the instrument response, no inner-filter effect (low absorbance), excitation stated for emitters whose emission depends on excitation. | R1, R3 |
| **Maximum of the excitation spectrum** `PL_excitation_peak` | nm | Intensity at fixed emission as a function of excitation wavelength, corrected for lamp intensity; it should resemble the absorption spectrum if a single emitter is involved. | R1 |
| **Photoluminescence intensity (absolute or relative)** `PL_intensity` | arbitrary or relative unit | Intensity at the maximum or integrated; comparable only with the same instrument, slits, excitation, concentration and geometry. A rise or fall in intensity between samples is not a quantum yield. | R1, R3 |
| **Emission full width at half maximum** `FWHM` | nm or meV | Read from the corrected spectrum; broadened by the emission slit and, for an ensemble, by polydispersity (inhomogeneous broadening). The nm → meV conversion depends on the wavelength. | R1 |
| **Photoluminescence quantum yield** `quantum_yield` | % | Relative: Φ = Φref·(F/Fref)·(Aref/A)·(n²/nref²), with F the corrected integrated emission, A the absorbance at excitation (low), n the solvent refractive index. Absolute (integrating sphere): photons emitted divided by photons absorbed, obtained from three measurements (empty sphere, sample out of the beam, sample in the beam) according to de Mello et al. Assumptions: reliable standard (Brouwer), corrected spectra, negligible reabsorption. | R2, R3, R4 |
| **Photoluminescence lifetime** `PL_lifetime` | ns | Fit of the decay (after reconvolution with the instrument response) with a sum of exponentials I(t) = Σai·exp(−t/τi); report each τi with its amplitude and the definition of the average (amplitude or intensity). Assumption: low-excitation regime, no pile-up or fold-over. | R5, R1 |
| **Radiative and non-radiative decay rate constants** `recombination_rate` | s−1 | kr = Φ/τ and knr = (1 − Φ)/τ, assuming a single emitting state; for a multiexponential decay, the amplitude-weighted average lifetime is the appropriate one according to Sillen and Engelborghs. Derived from two measurements: their assumptions add up. | R5, R1 |
| **Fluorescence quenching by an analyte (F/F0, Stern-Volmer constant)** `fluorescence_quenching` | L/mol | F0/F = 1 + KSV[Q] for simple dynamic or static quenching; comparing F0/F and τ0/τ distinguishes dynamic quenching (both vary) from static quenching (the lifetime does not change). An inner-filter effect of the analyte (absorption at excitation or emission) mimics quenching and must be corrected. | R1 |
| **Limit of detection of a fluorescent probe** `limit_of_detection` | mol/L | 3σ/S or 3.3σ/S, with σ the standard deviation of the blank (number of replicates given) or of the residuals and S the slope in the linear range (Currie; ICH Q2(R2)). | R7, R8 |
| **Limit of quantification** `limit_of_quantification` | mol/L | 10σ/S or a signal-to-noise ratio of 10; same assumptions as the limit of detection. | R8, R7 |
| **Linear range of the response** `linear_range` | mol/L | Range over which F0/F (or F) varies linearly with concentration; to be justified by the residuals and bounded by the concentrations actually measured. | R8 |
| **Sensitivity (calibration slope)** `analytical_sensitivity` | L/mol | Slope of the response as a function of concentration in the linear range. | R8, R7 |
| **Recovery in real samples** `analytical_recovery` | % | Concentration found over concentration added in a spiked matrix (water, serum, pharmaceutical formulation), with the number of replicates and the relative standard deviation. | R8 |
| **Tolerance to interfering species** `interference_tolerance` | molar ratio | Maximum concentration of a coexisting species that changes the signal by less than a threshold given by the author; the threshold must be specified. | R8 |
| **CIE chromaticity coordinates, color temperature** `emission_color_metrics` |  | Calculated from the corrected emission spectrum and the CIE 1931 color-matching functions; an uncorrected or truncated spectrum gives wrong coordinates. CIE standard not consulted in this batch (to be completed). | R3 |
| **Emission stability (photostability, storage, cycles)** `retention_stability` | % | Intensity (or yield) after irradiation, storage or cycles relative to the initial value, with the same instrument and settings; specify the dose or duration. | R1 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Excitation wavelength**<br/>`excitation_wavelength` | nm | acquisition | For carbon dots and many heterogeneous emitters, the emission maximum depends on the excitation wavelength; for doped phosphors, the excitation selects the excited center; the quantum yield refers to a given excitation. Without it, neither the spectrum nor the yield can be reproduced. It is given in 45 of 67 v2 measurements. | R1, R3 |
| **Spectral correction of emission (and excitation) for the instrument response**<br/>`emission_correction` |  | calibration | An uncorrected spectrum is distorted by the response of the monochromator and detector: shifted maximum, underestimated red emission. Calculating a relative quantum yield assumes corrected spectra of sample and standard; Würth et al. and Brouwer's IUPAC report place this correction among the first sources of error. It is almost never mentioned. | R3, R2, R1 |
| **Sample form (solution, dispersion, film, powder) and preparation**<br/>`sample_preparation` |  | sample | The same substance emits differently in dilute solution, as a film or as a powder (aggregation, concentration quenching, reabsorption, scattering). For a solid, the measurement is front-face and a relative yield against a standard in solution is meaningless: an integrating sphere is required. The form is given in 12 v2 measurements (off-grid). | R3, R4 |
| **Sample concentration or absorbance at the excitation wavelength**<br/>`concentration`<br/>*only if: sample in solution or dispersion* | mg/mL or absorbance | sample | Above an absorbance of about 0.1 in a 1 cm cuvette, the inner-filter effect (absorption of the excitation at entry, reabsorption of the emission) makes the intensity non-proportional to concentration and shifts the maximum toward the red. Relative-yield protocols require dilute solutions with comparable absorbances for sample and standard. Given in 10 v2 measurements (off-grid). | R3, R2, R1 |
| **Solvent or medium (with refractive index for relative yield)**<br/>`dispersant`<br/>*only if: sample in solution or dispersion* |  | sample | The solvent changes the position (solvatochromism), intensity and lifetime; in the relative-yield calculation, the ratio of the squared refractive indices of sample and standard enters directly (a factor (1.50/1.33)² ≈ 1.26 between toluene and water). Often implicit. | R3, R2 |
| **Quantum-yield method (relative to a standard or absolute in an integrating sphere)**<br/>`quantum_yield_method`<br/>*only if: quantum yield reported* |  | calibration | The relative method compares the integrated emission of the sample and of a standard of known yield, at given absorbance and excitation; the absolute method (de Mello et al.) counts in a sphere the absorbed excitation photons and the emitted photons, and suits solids, films and scattering samples. Würth et al. estimate that an uncertainty of 5 to 10% is achievable with a careful protocol; without a protocol, the deviation can be far larger. Method given in 4 v2 measurements (off-grid). | R3, R4, R2 |
| **Quantum-yield standard (nature, solvent, yield value adopted)**<br/>`quantum_yield_standard`<br/>*only if: quantum yield reported* |  | calibration | The relative yield is proportional to the yield assigned to the standard; Brouwer's IUPAC report retains only three well-established standards and notes that many common standards have uncertain values (quinine sulfate depending on the acid, rhodamine 6G, fluorescein depending on pH). The standard must absorb and emit in the same region as the sample. Essential when the relative method is used. | R2, R3 |
| **Decay measurement technique (TCSPC, streak camera, pulsed-lamp decay)**<br/>`lifetime_technique`<br/>*only if: luminescence lifetime measured* |  | instrument | The time resolution and accessible window depend on the technique: TCSPC resolves decays from a few tens of ps to a few µs, a pulsed flash lamp serves for the ms lifetimes of lanthanides. A lifetime close to the instrument response is reliable only after deconvolution. Rarely specified outside spectroscopy papers. | R1 |
| **Emission wavelength (or band) monitored for the decay**<br/>`detection_wavelength`<br/>*only if: excitation spectrum or lifetime measured* | nm | acquisition | In a polydisperse ensemble or a material with several emitting centers, the lifetime varies across the emission band; a decay measured at the maximum, on the red side or integrated over the whole emission does not give the same value. Often omitted. | R1 |
| **Decay fitting (number of exponentials, range, χ², definition of the average lifetime)**<br/>`fitting`<br/>*only if: lifetime or spectral deconvolution reported* |  | data processing | Most materials give multiexponential decays; the “average” lifetime can be weighted by amplitudes (Σaiτi/Σai) or by intensities (Σaiτi²/Σaiτi), which often differ by a factor of 2 or more. Sillen and Engelborghs show which one to use depending on the intended calculation (radiative constant, quenching). An average lifetime without its definition is not comparable. | R5, R1 |

### Recommended (13)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Spectrofluorometer or setup (manufacturer, model, detector, monochromators)**<br/>`instrument_model` |  | instrument | The spectral response of the detector and gratings varies strongly, especially beyond 700 nm where many photomultipliers lose sensitivity; without correction, the shape and maximum of a red or near-infrared emission change from one instrument to another. Lakowicz devotes a chapter to instrumentation and these corrections. The model is often given, the detector rarely. | R1, R3 |
| **Excitation source (Xe lamp, CW or pulsed laser, LED) and filters**<br/>`excitation_source` |  | instrument | A monochromator-filtered Xe lamp and a laser do not excite with the same power density: under laser, nanocrystals and perovskites can enter the multiexcitonic regime or undergo photoactivation or photodegradation. Cut-off filters prevent the grating's second order or laser scatter from being taken for emission. Stated in 5 v2 measurements (off-grid). | R1 |
| **Excitation power or power density (fluence per pulse)**<br/>`laser_power` | mW/cm² or µJ/cm² | acquisition | Emission intensity, shape and dynamics depend on the excitation density as soon as several carriers coexist (Auger recombination, bimolecular recombination, defect saturation); a decay measured at high fluence is faster than at low fluence. Essential under pulsed laser excitation; rarely given. | R1, R6 |
| **Recorded emission (or excitation) range**<br/>`wavelength_range` | nm | acquisition | Quantum yield and chromaticity coordinates are integrated over the whole emission; a spectrum cut off early (filter, detector limit) underestimates broad emission or defect tails. Given in only 7 of 67 v2 measurements. | R2, R3 |
| **Excitation and emission slit widths (bandpasses)**<br/>`spectral_resolution` | nm | acquisition | The slits set both the measured intensity and the apparent linewidth: comparing intensities between samples only makes sense with identical slits, and the FWHM of a narrow line (lanthanides, perovskites) is broadened by a wide slit. Rarely given. | R1 |
| **Degassing or atmosphere (O2 removed, argon, air)**<br/>`atmosphere` |  | sample | Dissolved oxygen quenches triplet states and long-lived emissions (phosphorescence, metal complexes, some defects): yield and lifetime can change by an order of magnitude between an aerated and a degassed solution. Lakowicz treats oxygen as the typical collisional quencher. | R1 |
| **Measurement temperature**<br/>`measurement_temperature` | K | acquisition | Thermal quenching lowers yield and lifetime as temperature rises, and lines narrow at low temperature; phosphors and perovskites are particularly sensitive. Without indication, room temperature is assumed; given in 14 of 67 v2 measurements. | R1 |
| **Repetition rate of the excitation pulses**<br/>`excitation_repetition_rate` | MHz | acquisition | The interval between pulses must exceed several times the longest lifetime, otherwise residual emission accumulates and the slow component is poorly measured (decay fold-over). In TCSPC, the count rate must remain low compared with the repetition rate to avoid the pile-up effect that shortens decays. | R1 |
| **Instrument response (width, how it was measured) and deconvolution**<br/>`instrument_response_function` | ps | calibration | The instrument response, measured on a scattering solution, is convolved with the decay; without reconvolution, a short component comparable in duration to the response is overestimated. It sets the smallest lifetime that can be published. | R1 |
| **pH of the medium (probes and sensing assays)**<br/>`solution_ph` |  | sample | Protonation of the surface groups of carbon dots and dyes changes the emission intensity and position, and complexation of an analyzed ion depends on pH; a probe calibrated at one pH does not apply at another. Stated in 3 v2 measurements (off-grid). | R1 |
| **Incubation time between analyte addition and measurement**<br/>`contact_time` | min | acquisition | Quenching or enhancement by an analyte can take several minutes to establish (diffusion, complexation, aggregation); a calibration line measured after a different delay does not apply. Stated in 3 v2 measurements (off-grid). | R1 |
| **Analyte concentrations tested for calibration**<br/>`concentration_range` | mol/L | calibration | The tested range bounds the linear range and the claimed limit of detection: a limit of detection extrapolated far below the smallest measured concentration is not demonstrated. Stated in 8 v2 measurements (off-grid). | R7, R8 |
| **Number of replicates (blanks and standards)**<br/>`replicates` |  | calibration | A 3σ/S limit of detection requires the standard deviation of the blank or residuals over a stated number of measurements; without it, the value can be arbitrarily low. Currie stresses the central role of the blank. | R7, R8 |

<details>
<summary>What each source contributes (8)</summary>

- **R1**: Reference textbook: instrumentation, spectral correction, solvent effects, lifetimes (TCSPC, deconvolution), quenching (Stern-Volmer, oxygen), quantum yield. Serves as background for the whole grid.
- **R2**: IUPAC technical report: sources of error in quantum-yield measurements, requirements for a standard, three well-established standards, six verified ones, and many commonly used standards whose values are uncertain.
- **R3**: Detailed protocol for relative (spectrofluorometer) and absolute (calibrated sphere) measurements, sources of uncertainty, eight candidate standards from 350 to 950 nm; an uncertainty of 5 to 10% is achievable.
- **R4**: Integrating-sphere method with spectrally resolved detection, suited to thin films, small Stokes shifts and scattering samples.
- **R5**: Distinguishes intensity-weighted and amplitude-weighted average lifetimes, and states which to use for quenching, energy transfer and the radiative constant.
- **R6**: Shows that multiexciton emission of nanocrystals has its own yield (biexciton), hence the dependence of measurements on excitation density.
- **R7**: IUPAC definitions of limits of detection and quantification and of the role of the blank.
- **R8**: Validation of an analytical method: linearity, range, accuracy (recovery), precision, specificity, limits of detection and quantification.

</details>
