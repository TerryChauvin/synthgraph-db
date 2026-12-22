<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/NMR.md">Français</a> · <a href="../../../es/grids/measurements/NMR.md">Español</a></p>

# Nuclear magnetic resonance in solution and in the solid state (MAS, relaxation, diffusion)

`NMR` · [Back to the measurement grids](README.md)

> Describes the environment of nuclei such as 1H, 13C or 29Si, in solution or in a solid.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 9 essential, 7 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Harris R. K., Becker E. D., Cabral de Menezes S., Goodfellow R., Granger P., NMR nomenclature. Nuclear spin properties and conventions for chemical shifts (IUPAC Recommendations 2001), Pure and Applied Chemistry 73 (2001) 1795–1818. | recommendation | [link](https://publications.iupac.org/ci/2002/2403/pac_harris.html) | not yet |
| R2 | Harris R. K. et al., Further conventions for NMR shielding and chemical shifts (IUPAC Recommendations 2008), Pure and Applied Chemistry 80 (2008) 59. | recommendation | [link](https://publications.iupac.org/pac/80/1/0059/index.html) | not yet |
| R3 | Duer M. J., Introduction to Solid-State NMR Spectroscopy, Blackwell, Oxford, 2004. | reference book | [link](https://search.worldcat.org/oclc/53178681) | not yet |
| R4 | Morcombe C. R., Zilm K. W., Chemical shift referencing in MAS solid state NMR, Journal of Magnetic Resonance 162 (2003) 479–486. | article on the effect of a parameter | [link](https://scholarhub.vn/publication/Chemical-shift-referencing-in-MAS-solid-state-NMR/848bd873-ffd5-4bfd-99c4-aa39cdafd844) | not yet |
| R5 | Bharti S. K., Roy R., Quantitative 1H NMR spectroscopy, TrAC Trends in Analytical Chemistry 35 (2012) 5–26. | review | no link | not yet |
| R6 | Price W. S., Pulsed-field gradient nuclear magnetic resonance as a tool for studying translational diffusion: Part 1. Basic theory, Concepts in Magnetic Resonance 9 (1997) 299–336 ; Part 2. Experimental aspects, Concepts in Magnetic Resonance 10 (1998) 197–237. | review | [DOI](https://doi.org/10.1002/(sici)1099-0534(1997)9:5<299::aid-cmr2>3.0.co;2-u) | not yet |

## Explanation

Nuclei with non-zero spin (1H, 13C, 29Si, 27Al, 31P, 7Li, 19F…) placed in a strong magnetic field absorb radio frequency at their Larmor frequency, modulated by their electronic environment (chemical shift) and their couplings. In solution, anisotropic interactions are averaged by molecular motion and the lines are narrow; in solids, magic-angle spinning (MAS) and decoupling or cross-polarization sequences are needed. NMR identifies and quantifies environments (ligands of a MOF after digestion, Qn sites of a silica, tetrahedral and octahedral Al in a zeolite), and measures dynamics and transport (relaxation, pulsed-field-gradient diffusion).

**What the grid covers.** Included: 1D and 2D solution NMR, quantitative NMR (qNMR) with an internal standard, MAS solid-state NMR (direct excitation, cross polarization, quadrupolar nuclei), relaxometry, pulsed-field-gradient (PFG) NMR for diffusion, variable-temperature NMR. Excluded: EPR (EPR grid), MRI, low-field pore relaxometry when used as porosimetry (to be treated as a variant).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **NMR signal (chemical shift, integral, linewidth)** `nmr_signal` | ppm | Shift δ = (ν − νref)/νref × 10⁶ relative to the declared reference (IUPAC unified scale); the relative integral measures the proportion of nuclei if the acquisition is quantitative (direct excitation, delay ≥ 5 T1, no Overhauser effect). For quadrupolar nuclei, the position of the maximum is not the isotropic shift. | R1, R5, R3 |
| **Diffusion coefficient (PFG or relaxation)** `diffusion_coefficient` | m²/s | Fit of the echo attenuation by ln(I/I0) = −γ²g²δ²(Δ − δ/3)D (Stejskal–Tanner), assuming free, isotropic diffusion during Δ; in a solid or porous medium, D depends on Δ. Calibrated gradients and controlled temperature. | R6 |
| **Activation energy of motion (diffusion, ionic hopping)** `activation_energy` | eV or kJ/mol | Slope of an Arrhenius plot of D, linewidth or relaxation rate against 1/T. Assumes a single mechanism over the temperature range; temperatures must be calibrated. | R6 |
| **Ionic conductivity estimated from D** `conductivity` | S/cm | Nernst–Einstein relation σ = Nq²D/(kT), which assumes independent ions (Haven ratio equal to 1) and a known carrier concentration N; the value is an estimate to be checked against impedance. No method-specific source identified in this batch (to be completed). |  |
| **Attempt frequency of ionic hopping** `hopping_attempt_frequency` | s−1 | Pre-exponential factor from fitting the spin-lattice relaxation rate as a function of temperature with a Bloembergen–Purcell–Pound type model, τc = τ0·exp(Ea/kT). The model assumptions (motion spectrum, dimensionality) must be specified. No method-specific source identified in this batch (to be completed). |  |

## Settings

### Essential (9)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Observed nucleus**<br/>`nucleus` |  | acquisition | The nucleus defines the information and the shift scale; for quadrupolar nuclei (27Al, 23Na, 11B, 17O), the apparent line shape and position depend on the field, which makes the nucleus inseparable from the frequency. Always given in the v2 sample (23 measurements out of 23). | R1, R3 |
| **Spectrometer field (1H frequency) or observed-nucleus frequency**<br/>`spectrometer_frequency` | MHz | instrument | Resolution in ppm increases with the field; for quadrupolar nuclei, the second-order induced shift varies as the inverse square of the field, so the position of a 27Al peak differs between 400 and 800 MHz. Relaxation times also depend on the field, which matters for activation energies derived from T1. Given in 18 of 23 v2 measurements. | R3, R1 |
| **Deuterated solvent (and concentration) or rotor (diameter, material) for solids**<br/>`solvent_or_rotor` |  | sample | In solution, the chemical shift depends on the solvent, concentration and pH (D2O/NaOD to digest a MOF); residual non-deuterated solvent and water can mask signals. In the solid state, the rotor diameter sets the maximum spinning rate and the sample amount, hence the sensitivity. Given in 17 of 23 v2 measurements. | R2, R3 |
| **Magic-angle spinning rate**<br/>`mas_spinning_rate`<br/>*only if: solid-state NMR with magic-angle spinning* | kHz | acquisition | Spinning averages chemical-shift anisotropy and dipolar couplings; if too slow, it leaves spinning sidebands that can be mistaken for sites; it also heats the sample by friction, which offsets variable-temperature measurements. Duer describes the spinning regimes and cross polarization under MAS. Essential in the solid state; often buried in the rotor description. | R3 |
| **Chemical-shift reference (TMS, DSS, adamantane, secondary reference) and mode (internal, external, Ξ)**<br/>`calibration_reference` | ppm | calibration | IUPAC recommends a unified scale referred to the 1H signal of TMS, other nuclei being referenced through the frequency ratio Ξ; reference offsets between TMS and DSS or between secondary solid-state references reach several tenths of a ppm. Morcombe and Zilm show that external referencing of MAS spectra (adamantane) is reproducible to ±0.03 ppm if done correctly. Given in 12 v2 measurements (off-grid). | R1, R2, R4 |
| **Pulse sequence (direct excitation, cross polarization and contact time, echo, PFG) and pulse angle**<br/>`pulse_sequence` |  | acquisition | In cross polarization, the intensity of each site depends on its proximity to protons and on the contact time: a 29Si or 13C cross-polarization spectrum is not quantitative, whereas direct excitation with a sufficient delay is. A Q3/Q4 distribution or a grafted-group content can only be understood knowing the sequence. Given in 16 v2 measurements (off-grid). | R3, R5 |
| **Recycle delay between acquisitions (and measured or estimated T1)**<br/>`recycle_delay` | s | acquisition | For a quantitative result, the delay must be about five times the longest T1 (magnetization recovered to more than 99%); a short delay underestimates slowly relaxing sites, which is common in 29Si, where T1 reaches hundreds of seconds. Bharti and Roy detail these conditions for quantitative 1H NMR. The delay is rarely given although it governs every site proportion. | R5, R3 |
| **Sample temperature (calibrated)**<br/>`measurement_temperature` | K | acquisition | Shifts, linewidths, relaxation times and diffusion coefficients depend on temperature; activation energies derived from a temperature series require a calibrated actual temperature (MAS spinning heats the sample above the set point). Price lists temperature control among the practical difficulties of PFG. Given in 4 v2 measurements (off-grid). | R6, R3 |
| **Diffusion time Δ and gradient duration δ (PFG)**<br/>`diffusion_time`<br/>*only if: diffusion NMR (DOSY, PFG)* | ms | acquisition | In the Stejskal–Tanner equation, the attenuation depends on γ²g²δ²(Δ − δ/3)D; in a porous or granular medium, the apparent coefficient varies with Δ (restricted diffusion, exchange between grains), so a value without Δ is not transferable. Essential in PFG; stated in 2 v2 measurements (off-grid). | R6 |

### Recommended (7)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Heteronuclear decoupling (type, power)**<br/>`decoupling` | kHz | acquisition | Without proton decoupling, the 13C or 29Si lines of a solid are broadened by dipolar couplings; decoupling during the recycle delay in solution introduces a nuclear Overhauser effect that makes 13C integrals non-quantitative. Rarely specified. | R3, R5 |
| **Number of accumulated scans**<br/>`number_of_scans` |  | acquisition | The signal-to-noise ratio grows as the square root of the number of acquisitions; for low-abundance (29Si, natural 13C) or dilute nuclei, it governs the detection of minor sites and the uncertainty of integrals. | R5 |
| **Maximum gradient strength and its calibration**<br/>`gradient_strength` | T/m | calibration | The diffusion coefficient is calculated from g²: a 5% calibration error on g gives 10% on D. Price devotes part of the second article to gradient calibration and eddy currents. | R6 |
| **Internal quantification standard (nature, mass, purity)**<br/>`internal_standard` |  | calibration | In quantitative NMR (ligand content of a digested MOF, ratio of mixed ligands, reaction yield), the amount is deduced from the ratio of integrals to that of a weighed standard; its purity and its own relaxation delay matter as much as those of the analyte. The name exists in the vocabulary for chromatography; its definition needs broadening. | R5 |
| **Preparation (digestion of the solid, mass, drying, rotor filling, atmosphere)**<br/>`sample_preparation` |  | sample | A MOF or hybrid is often dissolved in a deuterated acid or base before solution NMR: the digestion conditions must not degrade the ligand. In the solid state, adsorbed water changes shifts (27Al, 1H) and mobility; a poorly filled rotor spins badly. Rarely described. | R3, R5 |
| **Processing (exponential line broadening, zero filling, phase, baseline)**<br/>`spectral_processing` |  | data processing | A line broadening of a few tens of Hz improves the noise but merges close lines; a poorly corrected baseline changes integrals by several percent, which matters for quantitative analyses. Rarely described. | R5 |
| **Line deconvolution or fitting of relaxation and diffusion curves**<br/>`fitting` |  | data processing | Site proportions (Qn, Al(IV)/Al(VI)) come from a deconvolution in which the number of components, the line shapes and, for quadrupolar nuclei, the line-shape model govern the result; diffusion coefficients and T1 values come from mono- or multiexponential fits. Without the model, the values cannot be reproduced. | R3, R6 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: IUPAC recommendations: unified chemical-shift scale referred to the 1H of TMS through the ratio Ξ, definition of δ, spin data of the isotopes. Reprinted in Solid State NMR 22 (2002) 458–483, DOI 10.1006/snmr.2002.0063.
- **R2**: First IUPAC recommendations for referencing and reporting chemical shifts in solids (MAS), co-written with Zilm. Full author list and end pages not recorded.
- **R3**: Solid-state NMR textbook: magic-angle spinning, cross polarization, decoupling, quadrupolar nuclei. Background for the solid-state part of the grid.
- **R4**: Calibrates adamantane as an external reference for solid-state 13C, links the TMS and DSS scales, shows that external referencing is reproducible to ±0.03 ppm with susceptibility corrections.
- **R5**: Review of quantitative NMR: recycle delay and T1, pulse angle, internal and external standards, processing and integration. The general conditions (delay ≥ 5 T1) apply to other nuclei.
- **R6**: Theory of echo attenuation by diffusion (Stejskal–Tanner) and practical aspects: eddy currents, gradient calibration, internal gradients, temperature control. The DOI is that of part 1.

</details>
