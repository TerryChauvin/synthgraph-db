<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/electrochemistry.md">Français</a> · <a href="../../../es/grids/measurements/electrochemistry.md">Español</a></p>

# Electrochemical measurements on electrodes: voltammetry, galvanostatic charge-discharge, polarization, electrocatalysis, sensors

`electrochemistry` · [Back to the measurement grids](README.md)

> Measures the performance of an electrode: capacity, cycling, electrocatalysis, sensing.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 19 essential, 4 recommended |
| **Sources** | 8, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Elgrishi N., Rountree K. J., McCarthy B. D., Rountree E. S., Eisenhart T. T., Dempsey J. L., A practical beginner's guide to cyclic voltammetry, Journal of Chemical Education 95 (2018) 197–206. | review | [DOI](https://doi.org/10.1021/acs.jchemed.7b00361) | not yet |
| R2 | Wei C., Rao R. R., Peng J., Huang B., Stephens I. E. L., Risch M., Xu Z. J., Shao-Horn Y., Recommended practices and benchmark activity for hydrogen and oxygen electrocatalysis in water splitting and fuel cells, Advanced Materials 31 (2019) 1806296. | review | [DOI](https://doi.org/10.1002/adma.201806296) | not yet |
| R3 | Stoller M. D., Ruoff R. S., Best practice methods for determining an electrode material's performance for ultracapacitors, Energy & Environmental Science 3 (2010) 1294–1301. | review | [DOI](https://doi.org/10.1039/C0EE00074D) | not yet |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | article on the effect of a parameter | [DOI](https://doi.org/10.1149/2.0691614jes) | not yet |
| R5 | Gogotsi Y., Penner R. M., Energy storage in nanomaterials – capacitive, pseudocapacitive, or battery-like?, ACS Nano 12 (2018) 2081–2083. | review | [DOI](https://doi.org/10.1021/acsnano.8b01914) | not yet |
| R6 | Lazanas A. Ch., Prodromidis M. I., Electrochemical impedance spectroscopy — a tutorial, ACS Measurement Science Au 3 (2023) 162–193. | review | [DOI](https://doi.org/10.1021/acsmeasuresciau.2c00070) | not yet |
| R7 | Zheng W., iR compensation for electrocatalysis studies: considerations and recommendations, ACS Energy Letters 8 (2023) 1952–1958. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsenergylett.3c00366) | not yet |
| R8 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | review | [DOI](https://doi.org/10.1021/acscatal.6b00183) | not yet |

## Explanation

The electrode containing the material (working electrode) is polarized in an electrolyte, in a three-electrode setup (reference and counter electrode) or a two-electrode full cell, and one measures the current as a function of potential (cyclic or linear sweep voltammetry, polarization), the potential as a function of time at imposed current (galvanostatic charge-discharge, chronopotentiometry) or the current at imposed potential (chronoamperometry). Capacities, specific capacitances, coulombic efficiencies, overpotentials, Tafel slopes, numbers of electrons transferred or sensor sensitivities are derived. All these quantities depend on electrode preparation (mass, formulation, support), the electrolyte, the potential scale and the corrections applied (ohmic drop, capacitive current).

**What the grid covers.** Included: CV, LSV, differential pulse voltammetry, GCD, cycling of batteries and supercapacitors in a half-cell or laboratory full cell, electrocatalysis (HER, OER, ORR, CO2RR) on a static or rotating electrode (RDE, RRDE), Mott-Schottky, electrochemical sensors, impedance on an electrode in a liquid electrolyte (Rs, Rct). Excluded: impedance of a solid electrolyte pellet between blocking contacts (impedance_spectroscopy), resistivity of a film or pellet (electrical_measurement), testing of a complete finished device (solar cell, LED, commercial battery: device_test), electrosynthesis (electrochemical_synthesis).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Specific capacity of a battery electrode** `specific_capacity` | mAh/g | Charge passed during a galvanostatic half-cycle Q = I·t relative to the active material mass, at the stated cycle and rate. | R4, R5 |
| **Specific capacitance (capacitive behavior)** `specific_capacitance` | F/g | GCD: C = I·Δt/(m·ΔV) excluding the IR drop; CV: C = ∫I dV/(2·m·v·ΔV); state electrode or cell (factor of 4 in a symmetric cell). | R3, R5 |
| **Coulombic efficiency** `coulombic_efficiency` | % | Ratio of discharge charge to charge charge (or the reverse for an anode) in the same cycle. | R4 |
| **Capacity or activity retention after n cycles or t hours** `retention_stability` | % | Capacity or current at cycle n relative to the initial value (or to the maximum, to be specified), under the declared protocol. | R4, R2 |
| **Overpotential at a given current density and Tafel slope** `overpotential_tafel` | mV ; mV/dec | η = E(RHE) − E° at a given j (often 10 mA/cm²) after iR correction; Tafel slope = dη/dlog j in a kinetic region without transport limitation. | R2, R7 |
| **Characteristic potential (redox peaks, plateau, onset potential)** `voltage_window_potential` | V | Read on the CV or galvanostatic curve, with the reference scale; the onset potential depends on the chosen current threshold. | R1 |
| **Resistances derived from electrode impedance (Rs, Rct)** `impedance_resistance` | Ω | Fit of an equivalent circuit (Randles with constant phase element) to the spectrum measured at a given potential. | R6 |
| **Number of electrons transferred (ORR)** `electron_transfer_number` |  | Koutecky-Levich slope (1/j vs ω^−1/2) or ratio of disk and ring currents in RRDE n = 4·Id/(Id + Ir/N) with collection efficiency N. | R2 |
| **Proportion of peroxide formed (RRDE)** `peroxide_yield` | % | %HO2− = 200·(Ir/N)/(Id + Ir/N) at the stated potential. | R2 |
| **Limiting current density (RDE)** `limiting_current_density` | mA/cm² | Plateau of the LSV at a given potential and rotation rate, relative to the geometric area. | R2 |
| **Double-layer capacitance (Cdl)** `double_layer_capacitance` | mF/cm² | Slope of (ja − jc)/2 against scan rate in a non-faradaic region. | R2 |
| **Flat-band potential (Mott-Schottky)** `band_edge_potential` | V | Intercept of 1/C² versus potential with the potential axis, at fixed frequency; assumes an ideal junction. |  |
| **Faradaic efficiency, mass or specific activity** `catalytic_performance` | % ; A/g | Charge converted into the quantified product relative to the total charge; current at a given potential relative to mass or ECSA. | R2, R8 |
| **Sensitivity, limit of detection and linear range of a sensor** `analytical_sensitivity` | µA/(µM·cm²) | Slope of the calibration line of current versus concentration; LOD = 3σ(blank)/slope. |  |
| **Apparent diffusion coefficient (Randles-Sevcik, GITT)** `diffusion_coefficient` | cm²/s | Slope of peak current versus v^1/2 (Randles-Sevcik) or analysis of GITT transients; assumes a known area and concentration. | R1 |

## Settings

### Essential (19)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Technique (CV, LSV, GCD, chronoamperometry, chronopotentiometry, DPV, EIS, RDE/RRDE, Mott-Schottky) and potentiostat**<br/>`electrochemical_technique` |  | acquisition | The same quantity (capacitance, activity) takes different values depending on whether it comes from a CV or a GCD, from an LSV or a steady-state measurement; the technique therefore sets the definition of the result. The potentiostat model indicates the current precision and the ohmic compensation available. | R1, R2 |
| **Setup: two or three electrodes, cell type (beaker, H-cell, CR2032 coin cell, Swagelok cell), separator, electrolyte volume**<br/>`cell_configuration` |  | instrument | With three electrodes, a single electrode is measured and the potential window is that of this electrode; with two electrodes (symmetric supercapacitor, coin cell), capacity and voltage refer to the whole cell. Stoller and Ruoff show that three-electrode measurements overestimate the capacitance of a supercapacitor material; Long et al. standardize coin cell assembly (separator, electrolyte volume, pressure) to make cycling reproducible. | R3, R4 |
| **Electrode formulation: active material / conductive additive / binder ratio, nature of binder and solvent, ink (Nafion), drying, calendering, thickness**<br/>`electrode_formulation`<br/>*only if: electrode with deposited active material* |  | sample | The conductive carbon and binder add their own capacitance or mask that of the material; an 80/10/10 ratio and a 60/30/10 ratio do not give the same specific capacity. The thickness and porosity of the electrode control ionic transport, and hence rate capability. For electrocatalysis, catalyst loading, Nafion and ink drying change film homogeneity and apparent activity (Wei et al.). | R3, R2, R4 |
| **Support or current collector of the working electrode (glassy carbon, nickel foam, carbon paper, Cu or Al foil, FTO)**<br/>`current_collector` |  | sample | Nickel foam is itself active for OER in alkaline medium, and its large surface area increases the capacitive current; polished glassy carbon is inert. The support can therefore contribute to the current attributed to the material; this must be stated and, ideally, the bare support measured. | R2 |
| **Active material mass (mg) or areal loading (mg/cm²) of the working electrode**<br/>`active_mass_loading`<br/>*only if: electrode with deposited active material* | mg/cm² | sample | All specific quantities (F/g, mAh/g, A/g) refer to this mass; a very lightly loaded electrode (< 1 mg/cm²) gives flattering specific capacitances that are not found in a realistic electrode (Stoller and Ruoff). Stated in 33 of 40 v2 measurements, but often without saying whether the mass includes the carbon and binder. | R3, R5 |
| **Geometric area of the working electrode**<br/>`active_area` | cm² | sample | Electrocatalytic current densities (mA/cm²) and overpotentials at 10 mA/cm² are referred to the geometric area; on a foam or carbon paper, the real surface is much larger, hence the value of also giving the ECSA. Without an area, a current density cannot be converted into a current. | R2 |
| **Electrolyte: nature, concentration, pH, solvent and additives, purity**<br/>`electrolyte` |  | instrument | pH shifts thermodynamic potentials (−0.059 V per pH unit at 25 °C vs NHE); iron impurities in KOH change the OER activity of nickel oxides; in batteries, the salt, solvents and additives (FEC, VC) determine the interphase and cycling stability. Stated in 38 of 40 v2 measurements. | R2, R1 |
| **Electrolyte saturation or bubbling gas (O2, N2, Ar, CO2) and duration**<br/>`purge_gas` |  | acquisition | In ORR, O2-saturated electrolyte gives the faradaic current and the measurement under N2 or Ar gives the capacitive background to subtract; in HER and OER, a non-deaerated electrolyte adds O2 reduction. The gas sets the concentration of dissolved reactant. | R2 |
| **Reference electrode (Ag/AgCl, SCE, Hg/HgO, Li/Li+, RHE) and its filling solution**<br/>`reference_electrode` |  | instrument | A potential is meaningful only relative to a reference; Hg/HgO suits alkaline media, Ag/AgCl acidic or neutral media, Li/Li+ lithium half-cells, where the counter electrode also serves as reference. Stated in all 40 v2 measurements. | R1, R2 |
| **Potential scale conversion (to RHE or NHE): equation, value of the reference and calibration**<br/>`reference_conversion`<br/>*only if: potentials converted to another reference (RHE…)* | V | data processing | Electrocatalytic overpotentials are given vs RHE: E(RHE) = E(réf) + E°(réf) + 0.059 pH; an inaccurate E°(réf) value or pH shifts all overpotentials. Wei et al. recommend calibrating the reference against a reversible hydrogen electrode in the electrolyte used rather than applying a tabulated value. | R2 |
| **Counter electrode (Pt wire or mesh, graphite rod, Li metal) and separation if any**<br/>`counter_electrode` |  | instrument | A platinum counter electrode may dissolve and redeposit on the working electrode during HER or long cycling, which distorts the activity of a noble-metal-free catalyst; Wei et al. recommend graphite or a separate compartment. Stated in all 40 v2 measurements. | R2 |
| **Potential window or cut-off voltages**<br/>`potential_window` | V | acquisition | The capacity of an electrode increases with the width of the window, which may include parasitic reactions (gas evolution, electrolyte decomposition); in batteries, cut-off voltages set the accessible capacity and degradation. Missing in 19 of 40 v2 measurements. | R5, R4 |
| **Potential scan rate**<br/>`scan_rate`<br/>*only if: voltammetry* | mV/s | acquisition | In CV, the capacitive current grows with scan rate and the diffusion current with its square root; the capacitance derived from a CV decreases as the rate increases. In electrocatalysis, too fast an LSV adds capacitive current to the polarization curve. Missing in 30 of 40 v2 measurements, it is the most often omitted cell. | R1, R2 |
| **Charge-discharge current density or C-rate (and its basis: per g of active material, per cm²)**<br/>`current_density`<br/>*only if: galvanostatic measurement* | A/g | acquisition | Capacity falls as current increases (rate capability); a capacity without a current cannot be interpreted. The C-rate depends on the capacity taken as reference (theoretical or measured), which must be stated. Missing in 24 of 40 v2 measurements. | R3, R4 |
| **Cycling or stability protocol: formation cycles, number of cycles, rest, successive rates, chronopotentiometry duration**<br/>`cycling_protocol`<br/>*only if: cycling or stability test* |  | acquisition | Capacity retention depends on the number and rate of formation cycles and on the cut-off voltages; an electrocatalyst stability of 10 h at 10 mA/cm² is not comparable to 1,000 accelerated CV cycles. Long et al. show that a fixed protocol and defined formation cycles are indispensable to compare coin cells. | R4, R2 |
| **Rotation rate of the rotating electrode (RDE, RRDE)**<br/>`rotation_rate`<br/>*only if: rotating electrode (RDE, RRDE)* | rpm | acquisition | The diffusion-limited current varies as the square root of the rotation rate (Levich); Koutecky-Levich analysis and the number of electrons require several rates. Seen off-grid in 5 v2 measurements. | R2 |
| **Ohmic drop correction: uncompensated resistance (method: EIS, current interrupt), percentage compensated, online or a posteriori**<br/>`ir_compensation` | % | data processing | At 10–100 mA/cm², an uncompensated resistance of a few ohms shifts the potential by tens of mV: the published overpotential and Tafel slope depend on the correction. Zheng (2023) recommends stating how Ru is measured and what fraction is compensated; 100% online compensation can make the potentiostat oscillate. | R7, R2 |
| **Formula and calculation basis of capacity or specific capacitance (CV or GCD, mass of one or both electrodes, exclusion of IR drop, F/g or mAh/g)**<br/>`capacity_calculation_basis`<br/>*only if: capacity or capacitance reported* |  | data processing | A specific capacitance derived from a GCD by C = I·Δt/(m·ΔV) changes by a factor of 4 depending on whether it refers to one electrode or to the symmetric cell; Gogotsi and Penner recall that a capacitance in F/g is meaningful only for a capacitive response (V linear in t) and that a battery-type material is described in mAh/g. The formula must be explicit. | R5, R3 |
| **Normalization of electrocatalytic activity (geometric area, mass, ECSA by Cdl, BET) and ECSA method (non-faradaic range, scan rates, reference specific capacitance)**<br/>`activity_normalization`<br/>*only if: electrocatalytic activity reported* |  | data processing | The same curve ranks catalysts differently depending on the normalization; ECSA by double-layer capacitance assumes a reference specific capacitance per cm² of real surface, rarely justified for the material studied. Wei et al. ask for the normalization and surface estimation method to be declared. | R2, R8 |

### Recommended (4)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Imposed potential (chronoamperometry, impedance, electrolysis) and its scale**<br/>`applied_potential` | V | acquisition | A stability or faradaic efficiency is meaningful only at the given potential; an electrode impedance depends on the DC potential at which it is measured. Seen off-grid in 5 v2 measurements. | R2, R6 |
| **Background current correction (subtraction of capacitive current, of the measurement under N2, averaging of forward and backward scans)**<br/>`background_correction` |  | data processing | In ORR and OER, the capacitive current of the layer and support adds to the faradaic current; Wei et al. recommend subtracting the curve under inert gas or averaging the scans to obtain the intrinsic activity. | R2 |
| **Cell temperature**<br/>`measurement_temperature` | °C | acquisition | Electrolyte conductivity, kinetics and equilibrium potentials depend on temperature; battery cycling at 25 or at 45 °C gives different degradation. Seen off-grid in 14 v2 measurements, it is the most frequent off-grid setting. | R4 |
| **Number of electrodes or cells measured and dispersion**<br/>`replicates` |  | acquisition | Long et al. show that the scatter between nominally identical coin cells is large and requires several cells and statistics; a single cell does not allow one to claim that a dopant improves retention by a few percent. | R4 |

<details>
<summary>What each source contributes (8)</summary>

- **R1**: Guide to cyclic voltammetry: role of scan rate, supporting electrolyte, reference and its calibration, ohmic drop, and reading of voltammograms.
- **R2**: Protocols for HER, HOR, OER and ORR: cell design, reference and counter electrodes, working electrode preparation, ohmic and capacitive current correction, surface area estimation, benchmark specific and mass activities.
- **R3**: Methods for measuring supercapacitors: two-electrode setup in preference to three, electrode mass and thickness comparable to a real device; a very thin or very lightly loaded electrode overestimates capacitance.
- **R4**: Standardizes coin cell assembly and cycling protocols (formation, rates, number of cells); shows that coin cell reproducibility requires fixed assembly parameters and statistics over several cells.
- **R5**: Editorial recalling that a capacitance in F/g is meaningful only for capacitive behavior; a battery-type material is described in mAh/g; shape criteria for voltammograms and galvanostatic curves.
- **R6**: Comprehensive tutorial: linearity and signal amplitude, stationarity, validation of spectra (Kramers-Kronig), equivalent circuits and constant phase elements, examples in energy and sensors.
- **R7**: Recommendations on measuring uncompensated resistance and choosing the compensation (online or a posteriori, percentage): a poorly declared correction changes the reported overpotential.
- **R8**: Perspective on the fair comparison of catalysts (heterogeneous, molecular, electrocatalysis): measurements in the kinetic regime, per-site normalization, reference materials, documentation and data sharing.

</details>
