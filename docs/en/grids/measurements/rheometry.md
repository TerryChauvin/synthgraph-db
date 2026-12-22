<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/rheometry.md">Français</a> · <a href="../../../es/grids/measurements/rheometry.md">Español</a></p>

# Rotational and oscillatory rheometry (viscosity, viscoelastic moduli, yield stress)

`rheometry` · [Back to the measurement grids](README.md)

> Measures the viscosity and elasticity of a suspension, a gel or a paste.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 5 recommended |
| **Sources** | 2, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Mezger T. G., The Rheology Handbook: for users of rotational and oscillatory rheometers, 5e édition, Vincentz Network, 2020. | reference book | [DOI](https://doi.org/10.1515/9783748603702) | not yet |
| R2 | Ewoldt R. H., Johnston M. T., Caretta L. M., Experimental challenges of shear rheology: how to avoid bad data, in Spagnolie S. (dir.), Complex Fluids in Biological Systems, Springer, 2015. | review | [DOI](https://doi.org/10.1007/978-1-4939-2065-5_6) | not yet |

## Explanation

A rheometer imposes a shear rate (or a stress) on the sample placed in a known geometry (cone-plate, plate-plate, concentric cylinders) and measures the torque (or the speed). In steady flow, the viscosity is obtained as a function of shear rate; in oscillation, the storage modulus G′ and loss modulus G″ as a function of amplitude and frequency, hence the linear viscoelastic region, the gel or liquid character and the yield stress. The measurements are sensitive to wall slip, evaporation, shear history and the torque and inertia limits of the instrument.

**What the grid covers.** Included: flow curves, amplitude and frequency sweeps, creep and recovery, thixotropy, monitoring of gelation over time or temperature, printing inks, nanosheet suspensions, hydrogels. Excluded: mechanical tests on solids (mechanical_test), capillary viscosity of a polymer solution for molar mass (chromatography_ms or a dedicated measurement).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Viscosity (at a given shear rate, at zero shear)** `viscosity` | Pa·s | η = τ/γ̇ at steady state; zero-shear viscosity by extrapolation of a model (Cross, Carreau). | R1 |
| **Storage modulus G′ and loss modulus G″ (and tan δ)** `viscoelastic_modulus` | Pa | Oscillatory response in the linear region, at declared frequency and amplitude; gel if G′ > G″ and weakly frequency-dependent. | R1 |
| **Yield stress** `yield_stress` | Pa | Herschel-Bulkley fit of the flow curve, end of the linear region or G′ = G″ crossover in an amplitude sweep; state the method. | R1 |

## Settings

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Type of test (steady flow, amplitude sweep, frequency sweep, creep, temperature ramp, thixotropy)**<br/>`rheology_test_mode` |  | acquisition | Each test gives a different quantity: steady-flow viscosity and complex oscillatory viscosity coincide only for some fluids (Cox-Merz rule); a modulus G′ is meaningful only in the linear region identified by an amplitude sweep. | R1 |
| **Measuring geometry (cone-plate: diameter, angle; plate-plate: diameter, gap; Couette) and surface finish**<br/>`specimen_geometry` | mm | instrument | The geometry sets the shear field (homogeneous in cone-plate, variable in plate-plate) and the volume; too small a gap relative to particle or aggregate size distorts the measurement, and smooth surfaces favor wall slip of suspensions and gels. Stated in the v2 measurement. | R2, R1 |
| **Range swept (shear rates, frequencies, amplitudes) and number of points**<br/>`scan_range` | s⁻¹ ; rad/s | acquisition | At low speeds, the measured torque may fall below the resolution of the instrument and create a false shear thinning; at high speeds, inertia, instabilities and sample ejection create a false shear thickening (Ewoldt et al.). The range must stay within the limits of the instrument. Stated in the v2 measurement. | R2 |
| **Strain or stress amplitude of oscillatory tests and identified linear region**<br/>`strain_amplitude`<br/>*only if: oscillatory measurement* | % | acquisition | Beyond the linear viscoelastic region, G′ and G″ depend on amplitude and the gel structure is destroyed; the frequency sweep must be run at an amplitude chosen within this region. | R1 |
| **Measurement temperature and control (Peltier, bath)**<br/>`measurement_temperature` | °C | acquisition | The viscosity of liquids drops by a few percent per degree; thermosensitive gelation (gelatin, poloxamers) occurs over a few degrees. Stated in the v2 measurement. | R1 |
| **Concentration or volume fraction of the sample (and medium)**<br/>`mass_concentration` | wt% | sample | The viscosity of a suspension rises very steeply as the packing fraction is approached; that of a nanosheet dispersion also depends on their size and exfoliation. Stated in the v2 measurement. | R1 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Loading and shear history (pre-shear, rest time, loading)**<br/>`preshear_protocol` | s | sample | Thixotropic materials keep the memory of loading; a pre-shear followed by a fixed rest erases this history and makes tests repeatable. | R1, R2 |
| **Limiting evaporation (solvent trap, sealing oil, cover)**<br/>`evaporation_control` |  | acquisition | Evaporation at the edge of the geometry forms a skin that increases the torque and distorts G′ over time, especially in plate-plate and long tests; Ewoldt et al. list it among common artifacts. | R2 |
| **Measurement time per point (integration time, steady-state criterion)**<br/>`equilibration_interval` | s | acquisition | In flow, a point read before steady state underestimates or overestimates the viscosity of a structured fluid; at low frequency, several cycles are needed. | R2 |
| **Rheometer (stress- or strain-controlled type, minimum torque, inertia)**<br/>`instrument_model` |  | instrument | The low-torque limits and inertia of the instrument define the valid measurement window; Ewoldt et al. propose plotting these limits on the curves to spot data outside the window. | R2 |
| **Fitted model (power law, Herschel-Bulkley, Cross, Carreau) and fitting range**<br/>`fitting` |  | data processing | Flow index, consistency and yield stress depend on the model and range; a yield stress from a Herschel-Bulkley fit and one from the G′ = G″ crossover are not the same quantity. | R1 |

<details>
<summary>What each source contributes (2)</summary>

- **R1**: Reference handbook of rotational and oscillatory tests: measuring geometries, amplitude and frequency sweeps, linear viscoelastic region, creep and relaxation, guide to choosing tests.
- **R2**: Shows how instrument resolution at low speed and non-ideal flows at high speed make shear-thinning or shear-thickening behavior appear falsely; limits of torque, inertia, slip and evaporation.

</details>
