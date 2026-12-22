<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/calculation.md">Français</a> · <a href="../../../es/grids/measurements/calculation.md">Español</a></p>

# Calculation and simulation: density functional theory (DFT), molecular dynamics, optical simulations

`calculation` · [Back to the measurement grids](README.md)

> Predicts a property from an atomic model (DFT, molecular dynamics, optics).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 5 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Lejaeghere K. et al., Reproducibility in density functional theory calculations of solids, Science 351 (2016) aad3000. | article on the effect of a parameter | [DOI](https://doi.org/10.1126/science.aad3000) | not yet |
| R2 | Bosoni E. et al., How to verify the precision of density-functional-theory implementations via reproducible and universal workflows, Nature Reviews Physics 6 (2024) 45–58. | review | [DOI](https://doi.org/10.1038/s42254-023-00655-3) | not yet |
| R3 | Monkhorst H. J., Pack J. D., Special points for Brillouin-zone integrations, Physical Review B 13 (1976) 5188–5192. | seminal article | [DOI](https://doi.org/10.1103/PhysRevB.13.5188) | not yet |
| R4 | Dudarev S. L., Botton G. A., Savrasov S. Y., Humphreys C. J., Sutton A. P., Electron-energy-loss spectra and the structural stability of nickel oxide: An LSDA+U study, Physical Review B 57 (1998) 1505–1509. | seminal article | [DOI](https://doi.org/10.1103/PhysRevB.57.1505) | not yet |
| R5 | Grimme S., Antony J., Ehrlich S., Krieg H., A consistent and accurate ab initio parametrization of density functional dispersion correction (DFT-D) for the 94 elements H-Pu, Journal of Chemical Physics 132 (2010) 154104. | seminal article | [DOI](https://doi.org/10.1063/1.3382344) | not yet |

## Explanation

A calculation-type route predicts properties (relaxed structure, adsorption, formation or reaction energies, barriers, band structure, density of states, spectra) from an atomistic model. In DFT, the result depends on the exchange-correlation functional and its corrections (dispersion, Hubbard U, hybrid), on the representation of electrons (plane waves and pseudopotentials, PAW, localized bases, all-electron), on numerical parameters (cutoff energy, k-point mesh, convergence criteria) and on the structural model (supercell, surface, vacuum). Lejaeghere et al. and Bosoni et al. showed that, with settings declared and converged, modern codes agree to experimental precision; without them, a calculation cannot be redone.

**What the grid covers.** Included: periodic and molecular DFT, DFT+U, hybrids, phonon and spectrum calculations, ab initio and classical molecular dynamics, Monte Carlo, optical simulations (FDTD, transfer matrices) and fits of physical models when they constitute a calculation route. Excluded: fits of experimental data with a model (kinetics_fit, isotherms), which remain measurement processing of the technique concerned; machine learning on databases outside the corpus.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Calculated value (energy, bond length, moment, optical property), to be specified by suffix** `calculated_value` |  | Value obtained from the converged total energy or electronic structure, with the functional and references declared. | R2, R1 |
| **Calculated adsorption energy** `calculated_value_adsorption_energy` | eV | Eads = E(surface + adsorbate) − E(surface) − E(reference adsorbate); sign and reference to be declared, with or without dispersion. | R5 |
| **Calculated band gap** `calculated_value_band_gap` | eV | Difference between the top of the valence band and the bottom of the conduction band on the band structure or density of states; strongly dependent on the functional (GGA, +U, hybrid). | R4 |
| **Formation energy (compound, defect, vacancy)** `calculated_value_formation_energy` | eV | Difference between the energy of the system and those of the references (elements, chemical potentials), with charge correction for charged defects. | R2 |
| **Calculated activation barrier** `calculated_value_reaction_barrier` | eV | Energy difference between the transition state (NEB, dimer) and the initial state. | R2 |

## Settings

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Calculation code and version (VASP, Quantum ESPRESSO, CASTEP, Gaussian, CP2K, LAMMPS, Lumerical…)**<br/>`software` |  | instrument | Codes differ in their potentials, bases and default settings; Lejaeghere et al. show that agreement between codes depends on the potentials used. The version matters when default values change. Missing in 9 v2 calculations out of 15. | R1, R2 |
| **Exchange-correlation functional (LDA, PBE, PBEsol, SCAN, HSE06, B3LYP) or force field**<br/>`functional_or_model` |  | acquisition | The functional sets the quality of the prediction: a GGA underestimates the band gap, often by several tenths of an eV to more than 1 eV, whereas a hybrid partly corrects it; adsorption energies and lattice parameters depend on it too. Stated in the 15 v2 calculations. | R1 |
| **Treatment of core electrons (pseudopotentials: library, valence electrons; PAW; all-electron)**<br/>`pseudopotential`<br/>*only if: DFT calculation with pseudopotentials* |  | instrument | The choice of pseudopotential is a first-order setting: old pseudopotential sets deviate from all-electron calculations far more than recent codes do from each other (Lejaeghere et al.). The number of valence electrons (semicore of transition metals) also changes the energies. | R1, R2 |
| **Basis (plane waves: cutoff energy; localized basis: basis set name) and convergence test**<br/>`basis_or_cutoff` | eV | acquisition | An insufficient cutoff energy gives unconverged energies and stresses, especially for cell relaxations (Pulay stress); the value alone is not enough, it must be stated that it was converged. Missing in 11 v2 calculations out of 15. | R2, R1 |
| **Brillouin zone sampling (Monkhorst-Pack or Γ-centered mesh, k-point density)**<br/>`kpoint_mesh`<br/>*only if: periodic calculation* |  | acquisition | Integration over the Brillouin zone with Monkhorst and Pack special points converges with mesh density; too coarse a mesh gives energy errors larger than the differences studied, particularly for metals. The mesh must be given for each cell (bulk, surface). | R3, R2 |
| **Convergence criteria (electronic energy, residual forces, stresses)**<br/>`convergence_criteria` | eV/Å | acquisition | A structure relaxed to 0.05 eV/Å and another to 0.01 eV/Å do not give the same surface geometries or the same adsorption energies to within 0.05 eV; the criteria are indispensable for reproduction. | R2 |
| **Spin polarization and initial magnetic order (ferro, antiferro), spin-orbit coupling**<br/>`spin_treatment` |  | acquisition | For transition metal compounds, magnetic order and spin polarization change the electronic structure and energies; spin-orbit coupling is indispensable for heavy elements (lead perovskites, tellurides). | R4 |
| **DFT+U: formulation (Dudarev, Liechtenstein), values of U (and J) per element and orbital, origin of the values**<br/>`hubbard_u`<br/>*only if: DFT+U calculation* | eV | acquisition | The value of U changes the band gap, moments and reaction energies of transition metal oxides; it is often chosen to reproduce an experimental datum. Without the formulation and value, the calculation cannot be redone and its energies cannot be compared with others. | R4 |
| **Dispersion correction (DFT-D2, D3, D3(BJ), TS, vdW-DF)**<br/>`dispersion_correction` |  | acquisition | Semi-local functionals do not describe van der Waals interactions; for molecular adsorption, layered solids and MOFs, the dispersion correction changes adsorption energies by several tenths of an eV (Grimme et al.). | R5 |
| **Structural model: cell or supercell, source of the initial structure, surface (plane, thickness, fixed layers), vacuum thickness, defects, doping level**<br/>`structural_model` |  | sample | The supercell size sets the defect concentration and the interactions between periodic images; slab and vacuum thickness determine surface and adsorption energies. An experimental 3% doping is often modeled at 12.5% for lack of a large cell: the difference must be stated. | R2 |
| **Energy reference states (gas-phase molecules, bulk phase, chemical potentials) and free energy corrections**<br/>`reference_states` |  | data processing | An adsorption or formation energy is an energy difference: changing the reference (calculated or corrected O2, H2O, bulk metal) shifts all values. Formation energies are reproducible only if the references are explicit (Bosoni et al. discuss their reuse). | R2 |
| **Molecular dynamics: ensemble, thermostat and barostat, time step, equilibration and production times, force field**<br/>`md_protocol`<br/>*only if: molecular dynamics* | fs; ps | acquisition | Average properties (diffusion, structure) converge only with sufficient duration; too long a time step makes the energy drift. For dynamics, these settings replace the basis and k-points. | R2 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Electronic occupation (smearing method: Gaussian, Methfessel-Paxton, Marzari-Vanderbilt, tetrahedra; width)**<br/>`smearing` | eV | acquisition | For metals, smearing speeds up k-point convergence but introduces an electronic entropy error; too large a width distorts energies and forces. | R2 |
| **Relaxation: positions only or positions and cell, constraints, algorithm; transition states (NEB, number of images)**<br/>`relaxation_scheme` |  | acquisition | A cell fixed at the experimental value and a cell relaxed with the functional give different energies; the transition state search method determines the barrier. | R2 |
| **Solvation and electrolyte (implicit, explicit) and potential correction (computational hydrogen electrode)**<br/>`solvation_model` |  | acquisition | The energies of intermediates in electrocatalysis depend on solvation and on the potential reference; free energy corrections (zero point, entropy) must be given. | R2 |
| **Optical simulation: input optical constants (n, k, sources), method (FDTD, transfer matrices), mesh, boundary conditions**<br/>`input_optical_constants` |  | acquisition | The result of an optical simulation depends entirely on the input optical constants, often taken from the literature for a neighboring material; their source must be cited. Seen off-grid in 1 v2 calculation. | R2 |
| **Availability of inputs and outputs (structures, input files, data repository)**<br/>`data_availability` |  | data processing | Bosoni et al. advocate reproducible workflows in which inputs are published; a deposited structure file and input file are enough to redo the calculation. | R2 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Compares 15 DFT codes and 40 potential or basis sets on the PBE equations of state of 71 elemental crystals: recent codes agree to experimental precision, old pseudopotentials do not; the choice of potential is a first-order setting.
- **R2**: Expert recommendation: 960 reference equations of state (Z = 1 to 96) calculated with two all-electron codes, verification protocols and reproducible workflows (AiiDA); sets what must be declared for a calculation to be redone.
- **R3**: Monkhorst-Pack k-point grids for Brillouin zone integration, used by most plane-wave codes.
- **R4**: Simplified DFT+U formulation (effective U = U − J) that corrects the localization of d electrons in NiO; the value of U changes band gap, moments and energies.
- **R5**: DFT-D3 dispersion correction: coefficients and cutoff radii per atom pair; reduces the error on non-covalent interactions by 15 to 40%; indispensable for adsorption and layered solids.

</details>
