<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/density_porosimetry.md">Français</a> · <a href="../../../es/grids/measurements/density_porosimetry.md">Español</a></p>

# Density and porosity: gas pycnometry, Archimedes method, mercury porosimetry, geometric density

`density_porosimetry` · [Back to the measurement grids](README.md)

> Measures density and large pores (helium, Archimedes, mercury).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 7 recommended |
| **Sources** | 3, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | ISO 15901-1:2016, Evaluation of pore size distribution and porosity of solid materials by mercury porosimetry and gas adsorption — Part 1: Mercury porosimetry, 2nd edition, 2016. | standard | [link](https://www.iso.org/standard/56005.html) | not yet |
| R2 | ISO 12154:2014, Determination of density by volumetric displacement — Skeleton density by gas pycnometry, 1re édition, 2014. | standard | [link](https://www.iso.org/standard/54731.html) | not yet |
| R3 | ASTM B962-23, Standard Test Methods for Density of Compacted or Sintered Powder Metallurgy (PM) Products Using Archimedes' Principle, ASTM International, 2023. | standard | [link](https://store.astm.org/b0962-23.html) | not yet |

## Explanation

Several complementary measurements give the densities of a solid depending on the volume considered: helium pycnometry measures the skeletal volume (closed pores included), the Archimedes method in a liquid gives the bulk density of a part and its open porosity, mercury porosimetry forces non-wetting mercury into the pores under increasing pressure and gives the pore entrance size distribution (≈ 4 nm to several hundred µm) through the Washburn equation, as well as the bulk density. The ratio of these densities to the theoretical density gives the relative density and porosity.

**What the grid covers.** Included: gas pycnometry (He, N2), Archimedes method (water, ethanol, xylene, with or without impregnation), geometric density (mass/measured volume), tapped or bulk density of a powder, mercury porosimetry (intrusion-extrusion). Excluded: gas physisorption (BET), which covers micro- and mesopores; porosity imaging (SEM, tomography). The relative density of a sintered ceramic belongs here; the theoretical crystallographic density is computed data (theoretical_density).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Density (skeletal, apparent, bulk, tapped) or relative density** `density` | g/cm³ | Mass divided by the measured volume: skeletal volume (He pycnometry), apparent volume (Archimedes: ρ = m_sec·ρ_liq/(m_sat − m_imm)), envelope volume (geometric or low-pressure mercury). Relative density = ρ/ρ_théorique; state which one. | R2, R3, R1 |
| **Total, open or closed porosity** `porosity` | % | Total: 1 − ρ_apparente/ρ_théorique; open (Archimedes): (m_sat − m_sec)/(m_sat − m_imm); or intruded mercury volume relative to the apparent volume. Closed porosity is the difference between total and open. | R3, R1 |
| **Intruded pore volume (Hg porosimetry)** `pore_volume_total` | cm³/g | Volume of mercury intruded between the filling pressure and the maximum pressure, per gram; excludes pores smaller than the accessible diameter and may include the interparticle voids of a powder. | R1 |
| **Pore entrance diameter (mode or median of the Hg distribution)** `pore_diameter` | µm | Washburn equation d = −4γ cos θ / p applied to the intrusion curve; entrance (throat) diameter, not cavity diameter, hence the intrusion-extrusion hysteresis. | R1 |

## Settings

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Measurement method (He pycnometry, Archimedes, geometric, Hg porosimetry, tapped density)**<br/>`density_principle` |  | acquisition | Each method measures a different volume: skeletal (pycnometry), apparent including closed and open pores depending on impregnation (Archimedes), envelope (geometric, low-pressure mercury). A "density" without a method cannot be converted into porosity. The only v2 measurement of this technique does state the method. | R1, R2, R3 |
| **Measurement fluid (helium, nitrogen, water, ethanol, mercury) and its purity**<br/>`probe_fluid` |  | instrument | Helium penetrates the finest pores and gives the skeletal volume; nitrogen or a liquid do not penetrate ultramicropores and give a lower density. In the Archimedes method, a wetting liquid of low surface tension (ethanol, xylene) fills open porosity better than water; its density must be known at the measurement temperature. | R2, R3 |
| **Preparation: drying or degassing, form (powder, pellet, sintered part), surface condition**<br/>`sample_preparation` |  | sample | Adsorbed water or residual solvent distort the mass and, in pycnometry, degas during the measurement, making the volume drift. For Archimedes, the part must be dry, weighed, then saturated and weighed immersed; for mercury, the sample is degassed under vacuum before filling. The ISO 12154 standard devotes a section to pretreatment. | R2, R1 |
| **Hg porosimetry: pressure range (low filling pressure, maximum pressure) and number of points**<br/>`pressure_range`<br/>*only if: mercury porosimetry* | MPa | acquisition | The maximum pressure sets the smallest accessible diameter (≈ 4 nm at 400 MPa); the initial filling pressure sets the largest pore measured and the bulk density. Under high pressure, some materials compress, crack or collapse, opening closed pores: for this reason the ISO 15901-1 standard describes the method as comparative. | R1 |
| **Hg porosimetry: contact angle and surface tension of mercury used in the Washburn equation**<br/>`mercury_contact_angle_surface_tension`<br/>*only if: mercury porosimetry* | ° | data processing | The pore entrance diameter is calculated by d = −4γ cos θ / p; the usual values (γ = 0.480–0.485 N/m, θ = 130–141°) change the calculated diameter by more than 10% from one set to another. Without them, a mercury distribution cannot be compared with another. | R1 |
| **Theoretical density taken as reference (and its source: unit cell, mixture, data sheet)**<br/>`theoretical_density` | g/cm³ | data processing | Relative density and total porosity are calculated against the theoretical density; for a solid solution, a composite or a doped material, the chosen value (calculated from the refined cell, rule of mixtures, data sheet) changes the result by several percent. Seen off-grid in the v2 measurement. | R1 |

### Recommended (7)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Impregnation or sealing of open pores before immersion (Archimedes)**<br/>`pore_sealing` |  | sample | In a part with open porosity, water enters the surface pores and the immersed mass overestimates the solid volume; the ASTM B962 standard prescribes impregnating with oil or sealing the pores, or weighing the saturated, wiped part, to separate open and closed porosity. | R3 |
| **Measurement temperature**<br/>`measurement_temperature` | °C | acquisition | The density of the immersion liquid (water: 0.9982 g/cm³ at 20 °C, 0.9970 at 25 °C) and the gas volume in pycnometry depend on temperature; an error of a few degrees changes the third decimal of the density, which matters for a relative density of 98 versus 99%. Seen off-grid in the v2 measurement. | R2, R3 |
| **Pycnometry: number of purges and cycles, filling pressure, equilibrium criterion**<br/>`pycnometer_cycles` |  | acquisition | The measurement repeats expansion cycles until the volume is stable; a fine or microporous powder that retains moisture gives a volume that drifts over the cycles. The number of cycles and the stopping criterion tell whether the value has stabilized. | R2 |
| **Calibration of the cell volume (calibration spheres) and of the balance**<br/>`calibration` |  | calibration | Pycnometry measures a difference of volumes: calibrating the cell volume and the reference volume with a sphere of certified volume conditions the accuracy. The ISO 12154 standard provides a calibration procedure. | R2 |
| **Hg porosimetry: equilibration time per pressure step**<br/>`equilibration_interval` | s | acquisition | Intrusion into ink-bottle pores or a narrow network is slow; too short a step shifts intrusion toward high pressures and therefore toward small diameters. | R1 |
| **Hg porosimetry: correction for sample compressibility and cell blank**<br/>`compressibility_correction` |  | data processing | At high pressure, compression of the mercury, the cell and the sample itself appears as false intrusion into small pores; the cell blank and, if possible, a compressibility correction are necessary (ISO 15901-1). | R1 |
| **Number of measurements or parts measured**<br/>`replicates` |  | acquisition | The density of a sintered ceramic varies from part to part; an average over several parts with a standard deviation is needed to compare two sintering conditions. | R3 |

<details>
<summary>What each source contributes (3)</summary>

- **R1**: Standard for mercury porosimetry (Ritter and Drake method): maximum pressure ≈ 400 MPa, i.e. ≈ 4 nm, comparative nature of the measurement (compression, breakage or amalgamation of the sample), definitions of bulk and skeletal densities and porosity. Parts 2 and 3 deal with meso- and micropores by gas adsorption.
- **R2**: Standard for gas pycnometry: pretreatment and weighing of the sample, measurement of skeletal volume, calibration, interferences (annex).
- **R3**: Archimedes method for parts with open porosity: impregnation or sealing of surface pores before immersion, otherwise water penetrates and distorts the volume.

</details>
