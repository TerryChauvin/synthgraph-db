<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/vapor_adsorption_test.md">Français</a> · <a href="../../../es/grids/measurements/vapor_adsorption_test.md">Español</a></p>

# Gas or vapor adsorption test (isotherm, column breakthrough, cycling) for an application

`vapor_adsorption_test` · [Back to the measurement grids](README.md)

> Measures how much of a gas or vapor a material retains, at equilibrium or in a column.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 5 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Thommes M., Kaneko K., Neimark A. V., Olivier J. P., Rodriguez-Reinoso F., Rouquerol J., Sing K. S. W., Physisorption of gases, with special reference to the evaluation of surface area and pore size distribution (IUPAC Technical Report), Pure and Applied Chemistry 87 (2015) 1051–1069. | recommendation | [link](https://www.posmat.cefetmg.br/wp-content/uploads/sites/120/2017/11/IUPAC_Recommendations_gas_sorption_2015.pdf) | not yet |
| R2 | Wilkins N. S., Rajendran A., Measurement of competitive CO2 and N2 adsorption on Zeolite 13X for post-combustion CO2 capture, Adsorption 25 (2019) 115–133. | article on the effect of a parameter | [DOI](https://doi.org/10.1007/s10450-018-00004-2) | not yet |
| R3 | Canivet J., Fateeva A., Guo Y., Coasne B., Farrusseng D., Water adsorption in MOFs: fundamentals and applications, Chemical Society Reviews 43 (2014) 5594–5617. | review | [DOI](https://doi.org/10.1039/C4CS00078A) | not yet |
| R4 | Nuhnen A., Janiak C., A practical guide to calculate the isosteric heat/enthalpy of adsorption via adsorption isotherms in metal–organic frameworks, MOFs, Dalton Transactions 49 (2020) 10295–10307. | review | [DOI](https://doi.org/10.1039/D0DT01784A) | not yet |

## Explanation

The amount of a gas (CO2, CH4, H2) or vapor (water, organic solvent) retained by a solid is measured at a temperature close to that of use, either at equilibrium as a function of pressure (volumetric or gravimetric isotherm, dynamic vapor sorption), under flow through a fixed bed (breakthrough curve), or over adsorption-desorption cycles. The results are capacities, selectivities, adsorption enthalpies, breakthrough times and capacity retentions; they depend on the activation of the solid, temperature, partial pressure and, in a bed, kinetics and hydrodynamics.

**What the grid covers.** Included: CO2, CH4, H2, N2 isotherms between ≈ 195 and 350 K for storage or separation, water and organic vapor sorption (gravimetric, DVS, volumetric), fixed-bed breakthrough curves of mixtures, temperature or pressure swing cycling. Excluded: the cryogenic isotherm used for texture (BET); adsorption of a solute in the liquid phase (adsorption_test); temperature-programmed chemisorption (TPD_TPR).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Adsorption capacity at a given pressure and temperature** `adsorption_capacity` | mmol/g | Amount adsorbed read on the isotherm, or integral of the breakthrough curve n = (F/m)·∫(1 − C/C0) dt minus the dead time; state excess or absolute, pure gas or mixture. | R2, R4 |
| **Breakthrough time** `breakthrough_time` | min | Time at which the outlet concentration reaches a threshold (often 5% of C0); depends on mass, flow rate and kinetics, hence its expression per gram of adsorbent. | R2 |
| **Isosteric enthalpy of adsorption (Qst)** `thermodynamic_parameter` | kJ/mol | Clausius-Clapeyron on two or three isotherms fitted at neighboring temperatures, or virial method, at constant amount adsorbed; do not extrapolate to zero coverage beyond the data. | R4 |
| **Capacity retention after n cycles** `retention_stability` | % | Capacity at cycle n relative to initial capacity, under declared regeneration conditions. | R3 |
| **Shape of the vapor isotherm (step, hysteresis, IUPAC classification)** `isotherm_type` |  | Qualitative reading: position of the water adsorption step in relative humidity (hydrophilicity), presence of hysteresis; informs on the filling mechanism. | R3, R1 |
| **Adsorption selectivity between two gases (IAST or capacity ratio)** `adsorption_selectivity` |  | Ratio (q1/q2)/(p1/p2) calculated by ideal adsorbed solution theory from fitted pure-gas isotherms, or measured in mixture breakthrough; state composition and pressure. | R2 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Adsorbed gas or vapor (and mixture composition for breakthrough)**<br/>`adsorbate` |  | instrument | Capacity and selectivity depend entirely on the molecule and, for a mixture, on the composition (CO2/N2 15/85 for flue gas, relative humidity of air); a pure CO2 capacity is not a capacity in a mixture. Stated in all 7 v2 measurements. | R2, R3 |
| **Isotherm or bed temperature**<br/>`measurement_temperature` | K | acquisition | Physical adsorption is exothermic: capacity decreases as temperature rises; two to three isotherms at neighboring temperatures are used to calculate the isosteric enthalpy. The bed temperature in breakthrough varies during adsorption (thermal front). Stated in all 7 v2 measurements. | R4, R2 |
| **Pressure or relative pressure (relative humidity) range and number of points**<br/>`pressure_range` | kPa | acquisition | A capacity is meaningful only at a given pressure (CO2 at 0.15 bar for flue gas, at 1 bar for screening); for water, the position of the adsorption step in relative humidity is the quantity of interest and must be covered by enough points. Stated in 6 of 7 v2 measurements. | R4, R3 |
| **Activation before measurement (temperature, duration, vacuum or purge gas)**<br/>`pretreatment` |  | sample | As for physisorption, residual water or solvent occupies sites and pores; for water itself, the initial state (dry or pre-humidified) changes the isotherm. MOFs may degrade on first contact with water: activation and initial state are inseparable from the measurement. Stated in all 7 v2 measurements. | R3, R1 |
| **Adsorbent mass (and, in a column, bed mass and height, column diameter)**<br/>`adsorbent_dose` | g | sample | In an isotherm, the mass is the basis of the capacity; in breakthrough, together with the flow rate it sets the breakthrough and residence times, and the bed geometry (height/diameter ratio, packing) controls axial dispersion. Missing in 5 of 7 v2 measurements, which prevents converting a breakthrough time into a capacity. | R2 |
| **Total flow rate and carrier gas in breakthrough or cycling**<br/>`carrier_gas_flow`<br/>*only if: dynamic measurement (breakthrough curve)* | mL/min | acquisition | The flow rate sets the superficial velocity and hence the shape of the front; too high a flow broadens the breakthrough through mass transfer limitation and brings the breakthrough time forward. The capacity derived from breakthrough assumes an exact material balance at that flow. Missing in 4 of 7 v2 measurements. | R2 |
| **Measurement principle (volumetric, gravimetric, DVS, fixed-bed breakthrough) and instrument**<br/>`measurement_mode` |  | instrument | Volumetry and gravimetry measure the excess amount and must correct for buoyancy or dead volume; breakthrough measures a dynamic capacity in a mixture, which differs from the equilibrium capacity if kinetics are slow. Wilkins and Rajendran show that breakthrough gives a reliable capacity for CO2 but not for N2 on zeolite 13X. | R2 |
| **Regeneration between cycles (temperature, vacuum, purge gas, duration) and number of cycles**<br/>`regeneration_procedure`<br/>*only if: adsorption and desorption cycles* |  | acquisition | Capacity retention after cycling depends on the severity of regeneration: incomplete desorption makes the apparent capacity drop, too hot a regeneration degrades the solid. The number of cycles and the regeneration condition must accompany any capacity retention. | R3, R2 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Equilibrium criterion for each point (mass or pressure stability, duration)**<br/>`equilibration_interval` | min | acquisition | Water sorption in micropores and structural changes (MOF breathing) are slow: too short a criterion underestimates capacity and creates false hysteresis. DVS instruments use a threshold of mass change per minute that must be declared. | R3 |
| **Excess or absolute amount, and buoyancy or skeletal volume correction**<br/>`excess_absolute_correction` |  | data processing | At high pressure (H2 or CH4 storage), the difference between excess and absolute amounts becomes large; the correction assumes a skeletal volume (He pycnometry) and an adsorbed phase density. A storage capacity without this information cannot be compared. | R4 |
| **Fitted isotherm model (single- or dual-site Langmuir, Toth, virial) and fitting method**<br/>`isotherm_fit_model` |  | data processing | IAST selectivity and isosteric enthalpy are calculated from fitted isotherms; the model and pressure range condition the result, and extrapolation beyond the measured range is to be avoided (Nuhnen and Janiak). | R4, R2 |
| **Detection and calculation mode (pressure sensor, microbalance, mass spectrometer or analyzer at column outlet)**<br/>`uptake_detection` |  | data processing | In breakthrough, the outlet concentration is monitored by mass spectrometry, chromatography or an infrared analyzer; the dead time of the setup and the detector calibration enter the material balance. Stated in all 7 v2 measurements. | R2 |
| **Setup blank (empty or inert-filled column, dead volume)**<br/>`blank_reference` |  | calibration | The breakthrough time of an empty bed or one filled with inert beads gives the dead time to subtract before calculating capacity; without it, capacity is overestimated, all the more as the adsorbent mass is small. | R2 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Current IUPAC recommendations: classification of isotherms (I to VI) and hysteresis loops (H1 to H5), choice of adsorptive (N2 at 77 K, Ar at 87 K, CO2 at 273 K), criteria for choosing the BET range for microporous solids, NLDFT/QSDFT methods, limits of the BJH method. Background reference of the BET grid.
- **R2**: Compares volumetric and gravimetric isotherms and column breakthrough curves (22 °C, 0.98 bar): breakthrough gives a reliable capacity for CO2 but not for N2; desorption from a saturated bed better estimates competitive adsorption.
- **R3**: Review of water adsorption in MOFs: water stability, mechanisms (continuous or stepwise filling, hysteresis, irreversibility), cycling and applications (heat pumps, proton conduction); more than 60 MOFs.
- **R4**: Calculation of the isosteric enthalpy of adsorption from two or three isotherms at neighboring temperatures (Clausius-Clapeyron on a dual-site fit, or virial method); do not extrapolate beyond the measured range.

</details>
