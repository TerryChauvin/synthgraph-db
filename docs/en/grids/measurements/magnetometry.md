<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/magnetometry.md">Français</a> · <a href="../../../es/grids/measurements/magnetometry.md">Español</a></p>

# Magnetometry (VSM, SQUID): magnetization loops, ZFC/FC curves, susceptibility

`magnetometry` · [Back to the measurement grids](README.md)

> Measures magnetization as a function of applied field and temperature.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 6 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Foner S., Versatile and sensitive vibrating-sample magnetometer, Review of Scientific Instruments 30 (1959) 548–557. | seminal article | [DOI](https://doi.org/10.1063/1.1716679) | not yet |
| R2 | Bedanta S., Kleemann W., Supermagnetism, Journal of Physics D: Applied Physics 42 (2009) 013001. | review | [DOI](https://doi.org/10.1088/0022-3727/42/1/013001) | not yet |
| R3 | Sawicki M., Stefanowicz W., Ney A., Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26 (2011) 064006. | article on the effect of a parameter | [DOI](https://doi.org/10.1088/0268-1242/26/6/064006) | not yet |
| R4 | Cullity B. D., Graham C. D., Introduction to Magnetic Materials, 2nd edition, IEEE Press et Wiley, Hoboken, 2009. | reference book | [link](https://libcat.library.tamu.edu/Record/in00002747771) | not yet |
| R5 | Quantum Design, Application Note 1500-012 (SQUID VSM, champs rémanents de la bobine supraconductrice), 2010. | technical note | [link](https://qdusa.com/siteDocs/appNotes/1500-012.pdf) | not yet |
| R6 | Goldfarb R. B., Fickett F. R., Units for Magnetic Properties, NBS Special Publication 696, National Bureau of Standards, 1985. | recommendation | [DOI](https://doi.org/10.6028/NBS.SP.696) | not yet |

## Explanation

The overall magnetic moment of a sample is measured as a function of applied field (M(H) hysteresis loop) and temperature (M(T), zero-field-cooled and field-cooled curves, ZFC/FC), with a vibrating sample magnetometer (VSM, Foner 1959) or a SQUID (extraction measurement or SQUID-VSM). The moment, normalized by mass or volume, gives the saturation magnetization, remanent magnetization, coercive field, blocking temperature of superparamagnetic nanoparticles, ordering temperatures and susceptibility. The measured signal is the sum of everything in the sample holder: the quality of the result depends as much on the subtraction of spurious contributions as on the instrument.

**What the grid covers.** Included: VSM, SQUID (DC, RSO, VSM), alternating gradient magnetometer, M(H), M(T), ZFC/FC, AC susceptibility and thermoremanence measurements. Excluded: EPR (EPR grid), Mössbauer spectroscopy, magnetic circular dichroism (XMCD, a variant of XAS), microwave absorption measurements (microwave_vna grid), qualitative magnetic separation with a magnet (property without measurement).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Saturation magnetization Ms** `saturation_magnetization` | emu/g | Ms: magnetization at the maximum field or extrapolated by M as a function of 1/H (law of approach), to be given with the field and the normalization basis. Mr and Hc: intersections of the loop with the axes, after background subtraction and remanent field correction. TB: maximum of the ZFC curve (or maximum of the derivative of ZFC − FC), depends on field and rate; related to anisotropy by KV ≈ 25 kB·TB in a non-interacting Néel–Brown model (Bedanta and Kleemann). Paramagnetic susceptibility: Curie–Weiss fit χ = C/(T − θ), hence the effective moment. The suffix specifies the quantity (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Remanent magnetization Mr** `remanent_magnetization` | emu/g | Ms: magnetization at the maximum field or extrapolated by M as a function of 1/H (law of approach), to be given with the field and the normalization basis. Mr and Hc: intersections of the loop with the axes, after background subtraction and remanent field correction. TB: maximum of the ZFC curve (or maximum of the derivative of ZFC − FC), depends on field and rate; related to anisotropy by KV ≈ 25 kB·TB in a non-interacting Néel–Brown model (Bedanta and Kleemann). Paramagnetic susceptibility: Curie–Weiss fit χ = C/(T − θ), hence the effective moment. The suffix specifies the quantity (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Coercive field Hc** `coercivity` | Oe | Ms: magnetization at the maximum field or extrapolated by M as a function of 1/H (law of approach), to be given with the field and the normalization basis. Mr and Hc: intersections of the loop with the axes, after background subtraction and remanent field correction. TB: maximum of the ZFC curve (or maximum of the derivative of ZFC − FC), depends on field and rate; related to anisotropy by KV ≈ 25 kB·TB in a non-interacting Néel–Brown model (Bedanta and Kleemann). Paramagnetic susceptibility: Curie–Weiss fit χ = C/(T − θ), hence the effective moment. The suffix specifies the quantity (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Blocking temperature TB** `blocking_temperature` | K | Ms: magnetization at the maximum field or extrapolated by M as a function of 1/H (law of approach), to be given with the field and the normalization basis. Mr and Hc: intersections of the loop with the axes, after background subtraction and remanent field correction. TB: maximum of the ZFC curve (or maximum of the derivative of ZFC − FC), depends on field and rate; related to anisotropy by KV ≈ 25 kB·TB in a non-interacting Néel–Brown model (Bedanta and Kleemann). Paramagnetic susceptibility: Curie–Weiss fit χ = C/(T − θ), hence the effective moment. The suffix specifies the quantity (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |

## Settings

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Magnetometer type and model (VSM, SQUID-VSM, DC or RSO SQUID, AGM)**<br/>`magnetometer_type` |  | instrument | Sensitivity ranges from about 10−6 emu for an electromagnet VSM to 10−8 emu for a SQUID; the maximum field ranges from 1–2 T (electromagnet) to 7–14 T (superconducting coil); artifacts differ (remanent field of superconducting coils, sample size effect). Sawicki et al. describe the artifacts specific to commercial SQUID magnetometers. The type is often given, and so is the model. | R1, R4, R3 |
| **Maximum applied field and loop range**<br/>`field_range` | kOe or T | acquisition | A "saturation" magnetization read at the maximum field of an electromagnet (1–2 T) underestimates the saturation of nanoparticles, whose magnetization approaches saturation slowly because of disordered surface spins; the maximum field is needed to judge whether saturation is reached, or M must be extrapolated as a function of 1/H. Given in 4 of 5 v2 measurements. | R3, R2 |
| **Loop measurement temperature (and range for M(T))**<br/>`measurement_temperature` | K | acquisition | The same nanoparticle sample is superparamagnetic (no coercivity) above its blocking temperature and ferromagnetic below; saturation magnetization and coercivity change strongly between 5 K and 300 K. Always given in the v2 measurements (5 of 5), sometimes only implicitly "at room temperature". | R2, R3 |
| **ZFC/FC protocol (cooling field, measuring field, temperature range and rate, prior demagnetization of the coil)**<br/>`zfc_fc_protocol`<br/>*only if: ZFC/FC curves measured* | Oe, K/min | acquisition | The blocking temperature read on the ZFC curve depends on the measuring field (it decreases as the field increases) and on the sweep rate; a residual field of the coil during "zero-field" cooling makes the ZFC curve partly FC. Bedanta and Kleemann describe these measurements to distinguish superparamagnetism from collective states. Essential as soon as ZFC/FC curves are published. | R2, R5 |
| **Sample mass (or volume) and normalization quantity (total mass, magnetic phase mass, metal mass)**<br/>`sample_mass` | mg | sample | The magnetization in emu/g is calculated by dividing the moment by a mass: that of the whole sample (with ligands, silica or polymer coating, support) or that of the magnetic phase alone. A "low" magnetization of a coated particle may be only a dilution effect; without the normalization basis, comparisons are impossible. Rarely made explicit. | R3, R1 |
| **Subtraction of the sample holder, substrate and diamagnetic or paramagnetic contributions**<br/>`sample_holder_background` | emu | data processing | For a weakly magnetic sample (doped oxide, "ferromagnetism" of non-magnetic materials, thin film on a substrate), the signal of the sample holder, the diamagnetic substrate and ferrous contamination (tweezers, spatula, glue) may dominate; Sawicki et al. detail these artifacts and their corrections. A diamagnetic slope subtracted by hand may also create an artificial saturation. Almost never described. | R3 |

### Recommended (6)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Field sweep rate or mode (continuous, stepped, oscillation to zero)**<br/>`field_sweep_rate` | Oe/s | acquisition | For particles close to blocking, the coercive field depends on the measuring time (thermally activated relaxation); the way the fields are approached also changes the remanent field of the superconducting coil (1 Oe after reset to zero, 2.5 Oe after oscillating down from several teslas according to Quantum Design note 1500-012). Rarely given. | R5, R2 |
| **Packaging (powder compacted in a capsule, immobilized in resin or paraffin, frozen dispersion, film and orientation relative to the field)**<br/>`sample_preparation` |  | sample | A mobile powder reorients in the field and distorts the loop; a liquid dispersion above its melting point relaxes by particle rotation (Brownian relaxation); a film does not have the same in-plane and out-of-plane coercivity. Sawicki et al. also show the effect of the shape and position of the sample relative to the coils. Given in 1 v2 measurement (off-grid). | R3, R2 |
| **Correction of the coil remanent field (paramagnetic standard Pd or Gd2O3, demagnetization)**<br/>`remanent_field_correction` | Oe | calibration | The field displayed by a superconducting coil magnetometer is calculated from the current: after exposure to a high field, the actual field differs by a few Oe to several tens of Oe, which distorts low coercivities and may even invert a loop. Quantum Design documents these remanent fields and their correction. Essential for coercivities of a few tens of Oe. | R5, R3 |
| **Moment calibration (Ni, Pd, YIG standard) and date**<br/>`calibration` |  | calibration | The measured moment depends on the detection geometry: calibration on a standard of the same shape and position as the sample sets the absolute accuracy (a few %); a sample of different shape requires a correction factor (Sawicki et al.). Stated in 1 v2 measurement (off-grid). | R3, R1 |
| **Demagnetizing field correction (shape factor)**<br/>`demagnetization_correction` |  | data processing | The internal field of a magnetized sample is H − N·M; for a film measured perpendicularly or a strongly magnetic material, not correcting changes the initial susceptibility and the loop shape. Cullity and Graham treat this factor in detail. Rarely needed for dilute powders, but to be specified for films and bulk samples. | R4 |
| **System of units and conversions (emu/g, A·m²/kg, Oe, T)**<br/>`unit_system` |  | data processing | Papers mix CGS and SI units (1 emu/g = 1 A·m²/kg; 1 Oe ≈ 79.6 A/m; μ0H in T) and sometimes confuse field and induction; NBS note SP 696 by Goldfarb and Fickett gives the reference conversions. A misread unit distorts a value by a factor of 4π or 1000. | R6 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Founding paper on the vibrating sample magnetometer: principle, sensitivity, measurements as a function of field, temperature and orientation.
- **R2**: Review of the magnetism of nanoparticle assemblies: superparamagnetism (Néel–Brown model), superspin glasses, superferromagnetism; ZFC/FC measurements, relaxation and interaction effects.
- **R3**: Artifacts of commercial SQUID magnetometers, related to the instrument and to the user: sample size and position (correction factors), substrate, ferrous contamination, background subtraction. Open-access arXiv preprint.
- **R4**: Reference textbook: quantities and units, measurements (VSM, SQUID, AGM), demagnetizing field, anisotropy, hysteresis loops, superparamagnetism. Background for the whole grid.
- **R5**: Manufacturer's note (not peer-reviewed): typical remanent fields (about 1 Oe after reset to zero, 2.5 Oe after oscillating down from several teslas), effect on ZFC and low-field measurements. Exact title not recorded.
- **R6**: CGS–SI conversion table of magnetic quantities, conventions B = μ0(H + M).

</details>
