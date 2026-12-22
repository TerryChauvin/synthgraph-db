<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/adsorption_test.md">Français</a> · <a href="../../../es/grids/measurements/adsorption_test.md">Español</a></p>

# Adsorption test in solution (batch or column): capacity, kinetics, isotherm, thermodynamics

`adsorption_test` · [Back to the measurement grids](README.md)

> Measures how much of a pollutant or molecule in solution a material retains.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 8 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Tran H. N. et al., Mistakes and inconsistencies regarding adsorption of contaminants from aqueous solutions: a critical review, Water Research 120 (2017) 88–116. | review | [DOI](https://doi.org/10.1016/j.watres.2017.04.014) | not yet |
| R2 | Foo K. Y., Hameed B. H., Insights into the modeling of adsorption isotherm systems, Chemical Engineering Journal 156 (2010) 2–10. | review | [DOI](https://doi.org/10.1016/j.cej.2009.09.013) | not yet |
| R3 | Lima E. C., Sher F., Guleria A., Saeb M. R., Anastopoulos I., Tran H. N., Hosseini-Bandegharaei A., Is one performing the treatment data of adsorption kinetics correctly?, Journal of Environmental Chemical Engineering 9 (2021) 104813. | article on the effect of a parameter | no link | not yet |
| R4 | Simonin J.-P., On the comparison of pseudo-first order and pseudo-second order rate laws in the modeling of adsorption kinetics, Chemical Engineering Journal 300 (2016) 254–263. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.cej.2016.04.079) | not yet |
| R5 | Lima E. C., Hosseini-Bandegharaei A., Moreno-Piraján J. C., Anastopoulos I., A critical review of the estimation of the thermodynamic parameters on adsorption equilibria, Journal of Molecular Liquids (2019). | review | [link](https://typeset.io/papers/a-critical-review-of-the-estimation-of-the-thermodynamic-1tahe0dfmy) | not yet |

## Explanation

A known mass of adsorbent is brought into contact with a volume of solution containing the solute (dye, metal ion, drug, organic pollutant) at fixed pH, temperature and agitation; after phase separation, the remaining concentration is measured. The capacity q = (C0 − C)·V/m is followed over time (kinetics) and as a function of the equilibrium concentration (isotherm), then fitted with models (pseudo-first and pseudo-second order, Langmuir, Freundlich…). The quantities depend on dose, volume/mass ratio, pH and ionic strength, and linearized models introduce well-documented biases.

**What the grid covers.** Included: batch and column adsorption of solutes in aqueous or organic phase, ion exchange measured by analysis, desorption and regeneration, point of zero charge by pH drift, loading of a bioactive molecule on a support. Excluded: adsorption of gases and vapors (vapor_adsorption_test, BET), photocatalytic degradation (catalytic_test, even though the dark equilibrium is measured there), release of a loaded molecule (release_test).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Equilibrium or maximum (Langmuir) adsorption capacity** `adsorption_capacity` | mg/g | qe = (C0 − Ce)·V/m; qmax from the Langmuir fit, valid if the plateau is reached experimentally. | R2, R1 |
| **Removal efficiency** `removal_efficiency` | % | 100·(C0 − Ce)/C0 under the stated conditions (dose, C0, volume). | R1 |
| **Kinetic constants (pseudo-first, pseudo-second order, intraparticle diffusion)** `kinetics_fit` | min⁻¹; g/(mg·min) | Non-linear fit of q(t); Simonin shows that choosing the model by the R² of linearized forms is biased. | R4, R3 |
| **Isotherm parameters (Langmuir KL, Freundlich KF and n, Sips, Temkin)** `adsorption_isotherm_fit` |  | Fit of qe(Ce) with the original forms of the models (Foo and Hameed) and a stated error function. | R2, R1 |
| **ΔG°, ΔH°, ΔS° of adsorption** `thermodynamic_parameter` | kJ/mol | Van 't Hoff on a dimensionless equilibrium constant, at three temperatures at least. | R5 |
| **Equilibrium time** `adsorption_equilibrium_time` | min | Time beyond which q no longer varies beyond the uncertainty, read from the kinetics. | R3 |
| **Ion exchange capacity** `ion_exchange_capacity` | meq/g | Amount of ion taken up (or of ion released) per gram under the stated conditions. | R1 |
| **pH of zero charge (pH drift method)** `point_of_zero_charge` |  | pH at which final pH = initial pH for a series of suspensions in a background electrolyte. | R1 |

## Settings

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Adsorbed solute (nature, purity, chemical form or salt used)**<br/>`adsorbate` |  | sample | Capacity depends on the molecule and its speciation (Cr(VI) as chromate or dichromate depending on pH, cationic or anionic dye); the salt form (nitrate, chloride) brings competing counter-ions. | R1 |
| **Test mode (batch, fixed-bed column) and vessel**<br/>`adsorption_mode` |  | instrument | In batch, an equilibrium is measured; in a column, a dynamic capacity up to breakthrough, which depends on flow rate and bed height. The two quantities are not interchangeable. | R1 |
| **Adsorbent mass or dose (g/L)**<br/>`adsorbent_dose` | g/L | sample | Capacity q decreases as the dose increases (less solute per gram), while removal efficiency increases: a 99% removal obtained with 5 g/L says nothing about capacity. Stated in 27 v2 measurements out of 31. | R1 |
| **Initial concentration (or range for the isotherm)**<br/>`initial_concentration` | mg/L | acquisition | Capacity increases with initial concentration up to saturation; the isotherm requires a range reaching the plateau, otherwise the Langmuir qmax is an extrapolation. Stated in 27 v2 measurements out of 31. | R2, R1 |
| **Solution volume**<br/>`solution_volume` | mL | acquisition | It enters directly into q = (C0 − Ce)·V/m; without it, a capacity cannot be recalculated from the published concentrations. Missing in 16 v2 measurements out of 31, it is the most often omitted cell of the technique. | R1 |
| **Contact time (equilibrium) and sampling times in kinetics**<br/>`contact_time` | min | acquisition | An isotherm measured before equilibrium underestimates capacities; the kinetics must cover the rise and the plateau with enough points for the fit to be meaningful (Lima et al. 2021). Stated in 26 v2 measurements out of 31. | R3, R4 |
| **Initial and final pH, adjustment reagents**<br/>`solution_ph` |  | acquisition | pH controls the surface charge of the adsorbent (relative to its point of zero charge) and the speciation of the solute; pH drifts during the test, hence the value of the final pH. Missing in 13 v2 measurements out of 31. | R1 |
| **Test temperature (thermostatted or room)**<br/>`temperature` | °C | acquisition | Adsorption depends on temperature, and thermodynamic quantities are calculated from isotherms at several temperatures; 'room temperature' without a value does not allow this calculation. Missing in 7 v2 measurements out of 31. | R5 |
| **Agitation (type, speed)**<br/>`agitation` | rpm | acquisition | The adsorption rate depends on external transfer through the boundary layer; weak agitation slows the kinetics and changes the fitted constants. Stated in 26 v2 measurements out of 31. | R1 |
| **Determination of the residual concentration (UV-visible at a given λ, ICP-OES, AAS, HPLC) and linear range**<br/>`concentration_assay` |  | data processing | The precision of q depends on that of C0 − Ce: when removal is low or total, the relative uncertainty explodes. A UV assay must stay within the linear range (dilution) and check that pH does not shift λmax. Stated in all v2 measurements. | R1 |
| **Fitting of kinetic and isotherm models: forms (non-linear or linearized), error function, selection criterion**<br/>`fitting`<br/>*only if: isotherm or kinetic model fitted* |  | data processing | Linearized forms distort errors and favor pseudo-second order (Simonin); Tran et al. point out erroneous model expressions in the literature. Non-linear fitting with a stated error function and criterion (adjusted R², χ², AIC) is recommended. | R4, R1, R2 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Ionic strength or added salt (nature, concentration)**<br/>`added_salt` | mol/L | acquisition | Ions in solution screen electrostatic interactions and compete; a capacity in pure water does not transfer to real water. Seen off-grid in 1 v2 measurement. | R1 |
| **Phase separation before analysis (filtration: membrane and pore size; centrifugation: speed, duration)**<br/>`phase_separation` |  | sample | A filter can adsorb the solute or let through fine adsorbent particles that scatter light in UV-visible; the separation method determines the measured concentration. | R1 |
| **Calibration of the assay (range, R², blank)**<br/>`calibration` |  | calibration | A calibration line in the same matrix (pH, salt) sets the accuracy of the residual concentrations. Seen off-grid in 1 v2 measurement. | R1 |
| **Control without adsorbent (losses on the vessel, filter, photolysis)**<br/>`blank_reference` |  | calibration | The solute can adsorb on glassware or the filter, or degrade under light; a control without adsorbent subtracts these losses. | R1 |
| **Calculation of thermodynamic quantities: equilibrium constant used (dimensionless) and conversion**<br/>`thermodynamic_calculation` |  | data processing | ΔG° = −RT ln K requires a dimensionless constant; using KL in L/mg or Kd in mL/g without conversion gives wrong values, a frequent error noted by Lima et al. (2019). | R5, R1 |
| **Column: flow rate, bed height and mass, diameter, feed concentration**<br/>`flow_rate`<br/>*only if: column (fixed bed) test* | mL/min | acquisition | The breakthrough curve and dynamic capacity depend on residence time and bed geometry; without them, a breakthrough time cannot be transferred. | R1 |
| **Desorption and regeneration (eluent, concentration, duration, number of cycles)**<br/>`regeneration_procedure` |  | acquisition | Reusability depends on the eluent (acid, base, solvent) and on the mass loss at each cycle. Seen off-grid in 4 v2 measurements. | R1 |
| **Number of replicates and error bars**<br/>`replicates` |  | acquisition | Capacities derived from small concentration differences are uncertain; replicates make it possible to judge the gap between adsorbents. Seen off-grid in 8 v2 measurements. | R1 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Critical review of common errors in solution adsorption tests: wrong forms of kinetic and isotherm models, linearizations, calculation of thermodynamic quantities, inconsistent experimental points, poorly measured specific surface area.
- **R2**: Highly cited review of isotherm models (Langmuir, Freundlich, Temkin, Dubinin-Radushkevich, Sips, etc.), their assumptions and error functions for non-linear fitting.
- **R3**: Recommendations for processing adsorption kinetic data (non-linear fitting, number of points, equilibrium time).
- **R4**: Shows that the usual comparison (R² of linearized forms) wrongly favors the pseudo-second-order model; proposes an unbiased analysis.
- **R5**: Critical review of the calculation of ΔG, ΔH and ΔS of adsorption by van 't Hoff: the equilibrium constant must be dimensionless; using KL in L/mg gives wrong values.

</details>
