<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/catalytic_test.md">Français</a> · <a href="../../../es/grids/measurements/catalytic_test.md">Español</a></p>

# Catalytic or photocatalytic test (liquid or gas phase, batch or continuous)

`catalytic_test` · [Back to the measurement grids](README.md)

> Measures the conversion and selectivity of a reaction, with or without light.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 17 essential, 8 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | review | [DOI](https://doi.org/10.1021/acscatal.6b00183) | not yet |
| R2 | Hoque M. A., Guzman M. I., Photocatalytic activity: experimental features to report in heterogeneous photocatalysis, Materials (2018). | review | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6213138/) | not yet |
| R3 | Boudart M., Turnover rates in heterogeneous catalysis, Chemical Reviews 95 (1995) 661–666. | review | [link](https://typeset.io/pdf/turnover-rates-in-heterogeneous-catalysis-1ibj8wwjqm.pdf) | not yet |
| R4 | Kisch H., Bahnemann D., Best practice in photocatalysis: comparing rates or apparent quantum yields?, Journal of Physical Chemistry Letters (2015). | review | no link | not yet |
| R5 | Madon R. J., Boudart M., Experimental criterion for the absence of artifacts in the measurement of rates of heterogeneous catalytic reactions, Industrial & Engineering Chemistry Fundamentals 21 (1982) 438–447. | seminal article | [DOI](https://doi.org/10.1021/i100008a022) | not yet |
| R6 | Buriak J. M., Kamat P. V., Schanze K. S., Best practices for reporting on heterogeneous photocatalysis, ACS Applied Materials & Interfaces 6 (2014) 11815–11816. | review | [DOI](https://doi.org/10.1021/am504389z) | not yet |
| R7 | ISO 10678:2010, determination of photocatalytic activity of surfaces in an aqueous medium by degradation of methylene blue (replaced by the 2024 edition). | standard | [link](https://www.iso.org/standard/46019.html) | not yet |

## Explanation

The material is brought into contact with one or more reactants in a reactor (stirred batch, flow-through fixed bed, photoreactor) under controlled temperature, pressure and, for photocatalysis, illumination; reactants and products are quantified over time or at the outlet. Conversion, selectivity, yield, rate, turnover frequency (TOF) and stability are derived from them. These quantities measure a property of the catalyst only if the test is run in the kinetic regime (without heat or mass transfer limitations), if blanks are run and if the mass balance is closed; in photocatalysis, the rate depends as much on the reactor and the lamp as on the material.

**What the grid covers.** Included: heterogeneous catalysis in gas or liquid phase, homogeneous or supported catalysis in batch, photocatalysis (pollutant degradation, H2 production, CO2 reduction), photo-Fenton and persulfate activation, recycling tests. Excluded: electrocatalysis in a cell (electrochemistry); adsorption without transformation (adsorption_test), which must nevertheless be measured in the dark before any photocatalysis; acidity characterization (TPD_TPR).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Conversion, selectivity, yield, production rate, TOF** `catalytic_performance` | % ; µmol/(g·h) ; s⁻¹ | Conversion = (n0 − n)/n0; selectivity = n(product)·νC/Σ; TOF = molar rate/number of sites (Boudart); state time, conversion and normalization basis. | R3, R1 |
| **Apparent rate constant and reaction order** `kinetics_fit` | min⁻¹ | Fit of ln(C0/C) = k·t (pseudo-first order, Langmuir-Hinshelwood at low concentration) or of an nth-order rate law; depends on the reactor, dosage and illumination. | R2 |
| **Apparent activation energy** `activation_energy` | kJ/mol | Arrhenius slope of ln k against 1/T in a verified kinetic regime. | R5 |
| **Apparent quantum yield** `apparent_quantum_yield` | % | Number of molecules converted (× number of electrons required) divided by the number of incident photons at the given wavelength, measured by actinometry or radiometry. | R4 |
| **Stability on recycling or in continuous operation** `retention_stability` | % | Activity at cycle n or after t hours relative to the initial activity, with leaching analysis. | R1 |
| **Activation parameters (ΔH‡, ΔS‡) or thermodynamic quantities of reaction** `thermodynamic_parameter` | kJ/mol | Eyring or van 't Hoff fit on constants measured at several temperatures. | R1 |

## Settings

### Essential (17)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Reactor (stirred batch, autoclave, fixed bed, photoreactor: geometry, material, window, distance to lamp)**<br/>`reactor_type` |  | instrument | In a fixed bed, conversion is measured as a function of contact time; in batch, as a change over time; in photocatalysis, the geometry (suspension depth, quartz or glass window, distance) sets the fraction of photons absorbed. Kisch and Bahnemann stress that a photocatalytic rate depends on the reactor and cannot be compared between laboratories. | R1, R4 |
| **Catalyst mass or loading (g/L in suspension, mg in fixed bed) and active phase content**<br/>`catalyst_mass` | g/L | sample | The overall rate is proportional to mass as long as the regime is kinetic; in photocatalysis, beyond an optimum loading, the suspension scatters light and the rate saturates. The active phase content is needed for per-site normalization. Stated in 31 of 37 v2 measurements. | R5, R2 |
| **Catalyst pretreatment or activation before the test (reduction, calcination, drying, conditioning)**<br/>`pretreatment` |  | sample | A supported metal catalyst not reduced before the test does not have the same active phase; an unwashed photocatalyst retains organic residues that also degrade. Seen off-grid in 10 v2 measurements. | R1 |
| **Initial substrate concentration or feed composition (partial pressures)**<br/>`reactant_concentration` | mg/L | acquisition | The rate depends on concentration (reaction order); a degradation of 95% in 60 min is meaningful only at a given initial concentration, and too low a concentration flatters the result. Stated in 31 of 37 v2 measurements. | R2, R1 |
| **Solvent or reaction medium (water, buffer, organic solvent) and additives**<br/>`reaction_solvent`<br/>*only if: liquid-phase reaction* |  | acquisition | The solvent changes the solubility of the reactants (O2, H2), competitive adsorption and selectivity; in photocatalytic H2 production, the sacrificial agent (methanol, triethanolamine) supplies the electrons and must be treated as a reactant. Seen off-grid in 4 v2 measurements. | R1 |
| **Oxidant or co-reactant (H2O2, persulfate, TBHP, O2): nature and amount**<br/>`oxidant`<br/>*only if: oxidation reaction* |  | acquisition | In catalytic oxidation or Fenton-type processes, the oxidant is a reactant and its amount limits the conversion; a test without oxidant (blank) shows what is due to the catalyst. Seen off-grid in 12 v2 measurements, it is the most frequent off-grid setting for this technique. | R1 |
| **Reaction volume (or flow rate and bed volume in continuous mode)**<br/>`reaction_volume` | mL | acquisition | Together with mass and concentration, it sets the amount of substrate per gram of catalyst and hence the specific rate; in photocatalysis, the illuminated volume and the total volume may differ. Stated in 29 of 37 v2 measurements. | R2 |
| **Reaction temperature (and its measurement in the medium or bed)**<br/>`reaction_temperature` | °C | acquisition | The rate follows an Arrhenius law; in photocatalysis, the lamp heats the medium by several degrees if the reactor is not thermostatted, which also accelerates the reaction in solution. Missing in 14 of 37 v2 measurements. | R1, R2 |
| **Total and partial pressures (gas, autoclave)**<br/>`reaction_pressure`<br/>*only if: gas-phase or pressurized reaction* | bar | acquisition | For hydrogenation, oxidation by O2 or a gas-phase reaction, pressure sets the concentration of the gaseous reactant and the rate; it is often missing when the gas is "bubbled". | R1 |
| **Fixed bed: feed flow rate and space velocity (GHSV, WHSV) or contact time**<br/>`space_velocity`<br/>*only if: flow reactor* | h⁻¹ | acquisition | In continuous operation, conversion depends on contact time; a conversion without a space velocity is not an activity. To compare intrinsic rates, one must work at low conversion (differential regime). | R1, R3 |
| **Test duration and sampling times**<br/>`reaction_time` | min | acquisition | Conversion and selectivity change over time (secondary products, deactivation); a value at a single time point allows neither a rate constant nor a comparison. Missing in 12 of 37 v2 measurements. | R2 |
| **Stirring (speed, type) in batch**<br/>`agitation` | rpm | acquisition | In suspension, insufficient stirring limits mass transfer to the particles and the measured rate becomes that of diffusion; this is checked by showing that the rate no longer changes with faster stirring. Seen off-grid in 8 v2 measurements. | R5, R1 |
| **Photocatalysis: lamp (type, electrical power), spectrum, filters (cut-off < 420 nm…), irradiance or photon flux at the sample**<br/>`light_intensity`<br/>*only if: photocatalytic test (under light)* | mW/cm² | instrument | The photocatalytic rate is proportional to the absorbed photon flux at low illumination; the electrical power of the lamp says nothing about the irradiance received. A test "under visible light" without a cut-off filter may be due to the UV from the lamp. Missing or incomplete in 19 of 37 v2 measurements; Hoque and Guzman and the editorial by Buriak et al. make it the first item to report. | R2, R6, R4 |
| **Photocatalysis: dark adsorption equilibration time before illumination and amount adsorbed**<br/>`dark_adsorption_time`<br/>*only if: photocatalytic test* | min | acquisition | An adsorbed dye disappears from solution without being degraded; without dark adsorption equilibrium, and without saying so, part of the "degradation" is adsorption. The ISO 10678 standard provides for this conditioning. | R7, R2 |
| **Control experiments: without catalyst, without light, support alone, without oxidant, reference catalyst**<br/>`control_experiments` |  | acquisition | Direct photolysis of a dye, thermal decomposition of H2O2 or the activity of the support may explain part of the conversion; Bligaard et al. also recommend a common reference catalyst (P25 in photocatalysis) to benchmark the results. | R1, R2, R6 |
| **Quantification (UV-visible and wavelength, HPLC, GC, TOC) and sample preparation (filtration, centrifugation)**<br/>`concentration_assay` |  | data processing | Monitoring a dye by absorbance measures only the disappearance of the chromophore, not mineralization; an intermediate absorbing at the same wavelength distorts the degradation rate. Filtering the sample removes the catalyst but may adsorb the substrate. Stated in 33 of 37 v2 measurements. | R2, R7 |
| **Definition and formula of the quantities (conversion, carbon-based selectivity, yield, TOF, production rate) and carbon balance**<br/>`performance_metric_definition` |  | data processing | Selectivity may be calculated on the basis of the detected products or of the converted reactant; without a carbon balance, a selectivity of 100% may hide undetected products or coke deposition. Boudart defines TOF per site and distinguishes the site time yield. | R3, R1 |

### Recommended (8)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Photocatalysis: measurement of the photon flux (actinometry, radiometer, power meter) for the apparent quantum yield**<br/>`photon_flux_measurement` |  | calibration | The apparent quantum yield (molecules converted per incident photon) makes tests carried out in different reactors comparable; it requires a photon flux measured at the test wavelength. | R4, R2 |
| **pH of the medium (initial, adjusted, final)**<br/>`solution_ph` |  | acquisition | pH changes the surface charge of the catalyst and the speciation of the substrate, hence adsorption and rate; it changes during a degradation. Seen off-grid in 3 v2 measurements. | R2 |
| **Verification of the kinetic regime (Madon-Boudart criterion, varying particle size or stirring, Weisz-Prater criterion)**<br/>`transport_limitation_test` |  | acquisition | A rate limited by mass or heat transfer is not a property of the catalyst; Madon and Boudart show that the per-site rate must remain the same for catalysts with different loadings. Rarely done in materials papers, it is indispensable for a TOF. | R5, R3 |
| **Photocatalysis: scavengers of reactive species (nature, concentration)**<br/>`radical_scavenger` | mM | acquisition | Scavengers (isopropanol for •OH, benzoquinone for O2•−, EDTA for holes) are used to identify the active species; their concentration and the absence of any effect of their own (light absorption, direct reaction) must be given. Seen off-grid in 2 v2 measurements. | R2 |
| **Internal standard and product calibration (GC, HPLC)**<br/>`internal_standard` |  | calibration | Conversion and selectivity derived from peak areas require calibrated response factors; an internal standard corrects injection variations. Seen off-grid in 4 v2 measurements. | R1 |
| **Site counting for TOF (chemisorption, dispersion, metal content by ICP, titration)**<br/>`active_site_quantification` | µmol/g | data processing | The TOF depends entirely on the assumed number of sites: referred to total metal, it underestimates the activity per surface site; referred to a measured dispersion, it comes closer to it. The counting method must be stated. | R3, R1 |
| **Recycling: catalyst recovery, washing, drying or recalcination between cycles, number of cycles, mass loss**<br/>`regeneration_procedure` |  | acquisition | A stable activity over five cycles is meaningful only if the recovered mass and the treatment between cycles are stated; leaching of the active phase (filtrate analysis, hot filtration test) distinguishes heterogeneous from homogeneous catalysis. | R1 |
| **Number of replicate tests and error bars**<br/>`replicates` |  | acquisition | Photocatalytic rates vary by several percent from one test to another (lamp position, aging); Hoque and Guzman count reproducibility among the four items to report. | R2 |

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Perspective on the fair comparison of catalysts (heterogeneous, molecular, electrocatalysis): measurements in the kinetic regime, per-site normalization, reference materials, documentation and data sharing.
- **R2**: List of items to report in photocatalysis: material characterization, activity evaluation (source, irradiance, geometry, controls), stability and reproducibility, mechanism; points out common inconsistencies in the literature.
- **R3**: Defines turnover frequency (TOF, s−1) relative to the number of sites and distinguishes it from the site time yield; stresses that site counting must be explicit.
- **R4**: Argues for comparing apparent quantum yields (molecules converted per incident photon) rather than rates, which depend on the reactor and the lamp.
- **R5**: Madon-Boudart criterion: the per-site rate must remain the same for catalysts with different active phase contents, otherwise heat or mass transfer limitations distort the measurement.
- **R6**: Journal editorial setting out what a heterogeneous photocatalysis paper must report (light source, control experiments, quantum yield) to be evaluated.
- **R7**: Standardized test for methylene blue degradation under UV: dark conditioning, fixed UV irradiance, absorbance monitoring; excludes visible-light activity.

</details>
