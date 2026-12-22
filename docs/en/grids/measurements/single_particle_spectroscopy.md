<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/single_particle_spectroscopy.md">Français</a> · <a href="../../../es/grids/measurements/single_particle_spectroscopy.md">Español</a></p>

# Single-particle photoluminescence spectroscopy (photon correlation, heralded spectroscopy)

`single_particle_spectroscopy` · [Back to the measurement grids](README.md)

> Measures the light emitted by one particle at a time.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 5 recommended |
| **Sources** | 3, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Lubin G. et al., Resolving the controversy in biexciton binding energy of cesium lead halide perovskite nanocrystals through heralded single-particle spectroscopy, ACS Nano (2021). | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsnano.1c06624) | not yet |
| R2 | Nair G., Zhao J., Bawendi M. G., Biexciton quantum yield of single semiconductor nanocrystals from photon statistics, Nano Letters 11 (2011) 1136–1140. | seminal article | [DOI](https://doi.org/10.1021/nl104054t) | not yet |
| R3 | Nirmal M., Dabbousi B. O., Bawendi M. G., Macklin J. J., Trautman J. K., Harris T. D., Brus L. E., Fluorescence intermittency in single cadmium selenide nanocrystals, Nature 383 (1996) 802–804. | seminal article | [DOI](https://doi.org/10.1038/383802a0) | not yet |

## Explanation

Nanocrystals highly diluted in a matrix are observed one by one under a confocal or inverted microscope with high numerical aperture, under pulsed laser excitation; the emitted photons are counted by time-tagging single-photon detectors (avalanche photodiodes, SPAD arrays). The second-order correlation of arrival times g(2)(τ), measured in a Hanbury Brown and Twiss setup, proves that a single emitter is observed (antibunching, g(2)(0) < 0.5) and gives the ratio of the biexciton to exciton yields; so-called heralded spectroscopy isolates biexciton–exciton cascades and derives the biexciton binding energy particle by particle. Intensity traces reveal blinking.

**What the grid covers.** Included: spectra, decays and g(2) of nanocrystals, quantum dots, color centers or isolated molecules, at room temperature or cold; blinking traces; heralded spectroscopy with a SPAD array. Excluded: ensemble photoluminescence (PL grid), fluorescence microscopy for biological imaging, cathodoluminescence.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Biexciton binding energy** `biexciton_binding_energy` | meV | Difference between the emission energy of the exciton and that of the biexciton, read on the spectra of the first and second photons of the cascades isolated by heralded spectroscopy (positive for an attractive interaction). Assumptions: a single particle (filtered g(2) criterion), biexciton–exciton cascades correctly separated from trions and higher-order states (low ⟨N⟩). To be given per particle or as an average with dispersion and number of particles. | R1 |
| **Second-order correlation at zero delay g(2)(0), filtered or not** `photon_antibunching_g2` |  | Area of the central peak of the histogram of inter-photon delays divided by the mean area of the side peaks (pulsed excitation). Under weak excitation, g(2)(0) approaches the ratio of the biexciton to exciton quantum yields (Nair et al.); the time-filtered version rejects multiexcitons and serves as a single-particle criterion. | R2, R1 |
| **Emission energy of a particle** `PL_emission_peak` | eV | Fitted maximum of the spectrum of a particle; reflects its degree of confinement (size) and serves to correlate the other quantities particle by particle. | R1 |
| **Linewidth of a particle** `FWHM` | meV | Width of the fitted Lorentzian; homogeneous broadening and spectral diffusion during acquisition, without ensemble inhomogeneous broadening. Depends on temperature and acquisition time. | R1 |
| **Lifetime of a particle (exciton, biexciton)** `PL_lifetime` | ns | Fit of the photon–pulse delay histograms, possibly after selection by intensity (on states) or by photon order in the cascade. Resolution limited by the time response of the setup. | R1 |
| **Intensity trace and blinking** `PL_intensity` | counts/s | Intensity as a function of time in bins (10 ms to 1 s); Nirmal et al. showed that the emission of a single nanocrystal switches on and off intermittently, which an ensemble measurement does not see. The statistics (on-time fraction) depend on the bin width and threshold chosen. | R3 |

## Settings

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Excitation laser wavelength**<br/>`excitation_wavelength` | nm | acquisition | It sets the absorption cross-section, hence the relation between power and mean number of excitations, and the excess energy deposited (heating, photoionization). Always given in the 4 v2 measurements. | R1, R2 |
| **Pulsed laser repetition rate**<br/>`excitation_repetition_rate` | MHz | acquisition | The interval between pulses (200 ns at 5 MHz) must far exceed the exciton lifetime so that each cascade is attributed to one pulse; it also sets the window available for time filtering and the normalization of g(2) on the side peaks. | R1, R2 |
| **Excitation power (average, at the sample plane)**<br/>`laser_power` | µW | acquisition | At high power, higher-order multiexciton states appear and the particle degrades quickly; Nair et al. derive the biexciton yield from a measurement under weak excitation precisely to avoid bleaching. Power alone does not transfer from one setup to another: the mean number of excitations per pulse is also needed. | R2, R1 |
| **Mean number of excitations absorbed per particle and per pulse ⟨N⟩, and estimation method**<br/>`average_excitation_number` |  | acquisition | This is the quantity transferable between laboratories: g(2)(0) and the share of cascades depend on ⟨N⟩ through Poisson statistics. Lubin et al. keep it below 0.4 to limit degradation and excitation of higher-order states, and describe its estimation in the supplement. Rarely given outside specialized papers. | R1, R2 |
| **Single-photon detectors (avalanche photodiodes, SPAD array, efficiency, timing jitter)**<br/>`detector` |  | instrument | Detection efficiency depends on wavelength (twice as low at the CsPbI3 peak as at that of CsPbBr3 for the array of Lubin et al.), which changes the statistics accumulated per particle; timing jitter limits the resolution of decays and g(2); dead time and crosstalk between pixels create false coincidences. | R1 |
| **Time window for photon selection (relative to the pulse)**<br/>`time_gate` | ns | data processing | The filtered g(2)(0) (photons arriving from 1 to 30 ns after the pulse in Lubin et al.) rejects the fast emission of multiexcitons and serves as a single-particle criterion; the value obtained depends directly on the window bounds. Given in the 4 v2 measurements. | R1 |
| **Criterion used to accept a particle as single (threshold on g(2)(0) or filtered g(2)(0))**<br/>`single_particle_criterion` |  | data processing | Two neighboring particles in the spot mimic a biexciton; the threshold chosen on filtered g(2)(0) eliminates these aggregates, but too strict a threshold also sorts particles by their biexciton yield. The criterion therefore conditions the population described by the published statistics. | R1, R2 |
| **Number of particles measured and retained**<br/>`particles_counted` |  | acquisition | The quantities vary strongly from particle to particle (biexciton binding energy of 10 ± 6 meV for CsPbBr3, widely dispersed biexciton yield in Nair et al.): an average is meaningful only with the number of particles and the dispersion. The name exists in the vocabulary for size distributions; its definition should be broadened. | R1, R2 |
| **Dilution and deposition (polymer matrix, concentration, substrate, encapsulation)**<br/>`sample_preparation` |  | sample | The dilution must leave less than one particle per spot; the matrix (3% PMMA in toluene, spin-coated on a coverslip in Lubin et al.) protects to a greater or lesser extent against oxygen and humidity and changes blinking and stability. Given in 2 v2 measurements (off-grid). | R1, R3 |
| **Measurement temperature (room or cryogenic)**<br/>`measurement_temperature` | K | acquisition | At low temperature, the lines of a single particle narrow by several orders of magnitude and the fine structure appears; at room temperature, phonon broadening dominates and only a mean energy per particle is accessible, hence the value of heralded spectroscopy. A binding energy measured at 4 K and at 295 K cannot be compared directly. | R1 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Setup (microscope, objective, spectrometer, time-tagging electronics)**<br/>`instrument_model` |  | instrument | These setups are built in the laboratory: the combination of microscope, dichroic filters, spectrometer and electronics (time-to-digital converters) sets the collection efficiency, spectral resolution and time response (about 180 ps full width at half maximum in the setup of Lubin et al.). Its detailed description is the only way to reproduce the measurement. | R1 |
| **Objective (magnification, numerical aperture, immersion)**<br/>`objective_numerical_aperture` |  | instrument | The numerical aperture sets the fraction of photons collected and the size of the excitation spot, hence the mean number of excitations per pulse at a given power and the acquisition time needed before photodegradation. Reference measurements use an immersion objective of aperture 1.3–1.4. | R1 |
| **Acquisition time per particle**<br/>`exposure_time` | min | acquisition | The precision of g(2) and of the heralded spectra grows with the number of pairs detected, hence with duration (5 min per particle in Lubin et al.), but unstable particles degrade before the end; the lost particles bias the sample toward the most stable ones. | R1 |
| **Spectral resolution (dispersion per pixel, slit width)**<br/>`spectral_resolution` | nm | instrument | About 1.5 nm per pixel in the SPAD array of Lubin et al.: the biexciton binding energy (a few meV) is obtained by fitting two spectra, and its precision depends on resolution and number of photons. Given in 2 v2 measurements (off-grid). | R1 |
| **Fitting of heralded spectra and normalization of g(2) (line shape, area of side peaks)**<br/>`fitting` |  | data processing | The binding energy is the difference between the maxima of the fitted biexciton and exciton spectra (Lorentzians in Lubin et al.); g(2)(0) is calculated by normalizing the central peak by the side peaks. These choices change the values by a few meV and a few hundredths. Stated in 2 v2 measurements (off-grid). | R1, R2 |

<details>
<summary>What each source contributes (3)</summary>

- **R1**: Corpus paper (PMC8717625) that describes in detail the setup (inverted microscope, ×100 1.3 NA objective, 470 nm laser at 5 MHz, 512-pixel SPAD array, response of about 180 ps), the filtered g(2)(0) criterion (1–30 ns), ⟨N⟩ < 0.4, the preparation in PMMA and the extraction of the binding energy. Only the first author was recorded: list to be completed. No handbook of single-particle spectroscopy found; this paper and R2 serve as method references.
- **R2**: Relates the amplitude of the central g(2) peak under weak excitation to the ratio of biexciton to exciton yields; shows the large dispersion of this ratio from particle to particle.
- **R3**: Discovery of the blinking of single nanocrystals under continuous excitation (characteristic time of about 0.5 s), invisible in ensemble measurements.

</details>
