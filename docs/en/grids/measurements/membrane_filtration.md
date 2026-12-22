<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/membrane_filtration.md">Français</a> · <a href="../../../es/grids/measurements/membrane_filtration.md">Español</a></p>

# Membrane filtration or permeation test (flux, permeance, rejection, fouling)

`membrane_filtration` · [Back to the measurement grids](README.md)

> Measures the flux and rejection of a membrane.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 9 essential, 3 recommended |
| **Sources** | 2, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Koros W. J., Ma Y. H., Shimidzu T., Terminology for membranes and membrane processes (IUPAC Recommendations 1996), Pure and Applied Chemistry 68 (1996) 1479–1489. | recommendation | [DOI](https://doi.org/10.1351/pac199668071479) | not yet |
| R2 | Tiraferri A., Malaguti M., Mohamed M., Giagnorio M., Aschmoneit F., Standardizing practices and flux predictions in membrane science via simplified equations and membrane characterization, npj Clean Water 6 (2023) 58. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/s41545-023-00270-w) | not yet |

## Explanation

A membrane of known area is placed in a cell (stirred dead-end or crossflow) and fed with pure water or a solution under a given transmembrane pressure; the permeate flow rate (flux, then permeance referred to pressure) and the solute concentration in the feed and permeate (rejection) are measured. Performance depends on prior compaction, concentration polarization at the surface (stirring or crossflow velocity), feed composition and temperature.

**What the grid covers.** Included: ultrafiltration, nanofiltration, reverse and forward osmosis, microfiltration, oil-water separation, gas permeation through dense membranes if the corpus contains any (same notions of permeance and selectivity), fouling and cleaning tests. Excluded: adsorption on a membrane without flow (adsorption_test); structural characterization of the membrane (SEM, contact_angle, BET).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Pure water or solution flux and permeance** `water_flux` | L/(m²·h) ; L/(m²·h·bar) | J = V/(A·Δt); permeance = J/ΔP (or J/(ΔP − Δπ)) after compaction, at the declared temperature. | R1, R2 |
| **Solute rejection or removal rate** `removal_rate` | % | R = 100·(1 − Cp/Cf) (observed rejection); state the definition of Cf and the hydrodynamics. | R1 |
| **Flux recovery ratio and flux stability over time** `retention_stability` | % | Pure water flux after fouling and cleaning relative to the initial flux; or flux at t relative to the initial flux. | R2 |

## Settings

### Essential (9)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Filtration cell and mode (stirred dead-end, crossflow; manufacturer, volume)**<br/>`device_architecture` |  | instrument | In dead-end mode, concentration polarization and fouling build up and the flux declines over time; in crossflow, the flow velocity limits them. The dead volume of the cell and solute adsorption distort rejection in dead-end mode (Tiraferri et al.). Stated in both v2 measurements. | R2, R1 |
| **Active membrane area**<br/>`active_area` | cm² | sample | Flux is the flow rate divided by the area; the area actually exposed (seal included) may differ from the coupon area. Stated in both v2 measurements. | R1 |
| **Conditioning and compaction (wetting, pre-compaction pressure and duration until stable flux)**<br/>`pretreatment` |  | acquisition | A polymer membrane compresses under pressure during the first hours and its flux drops; a measurement without pre-compaction overestimates permeance. Prior wetting (ethanol, water) opens the pores of hydrophobic membranes. Stated in both v2 measurements. | R2 |
| **Transmembrane pressure**<br/>`operating_pressure` | bar | acquisition | Water flux is proportional to the effective pressure (minus the osmotic pressure for a salt solution); Tiraferri et al. recommend publishing the permeance (flux/pressure) rather than the raw flux. Missing in both v2 measurements, although a flux without a pressure is not comparable. | R2, R1 |
| **Feed composition (solute, concentration, pH, background salts, real or synthetic water)**<br/>`feed_solution` |  | acquisition | The rejection of a salt depends on its valence and concentration (Donnan exclusion), that of an organic molecule on its size and charge; a rejection measured with a single salt does not transfer to a mixture. Stated in both v2 measurements. | R2 |
| **Feed-side hydrodynamics: stirring speed (dead-end) or crossflow velocity and recirculation flow rate**<br/>`agitation` | rpm ; m/s | acquisition | Concentration polarization increases the concentration at the surface and lowers the observed rejection as well as the flux; it is controlled by stirring or crossflow velocity, which must therefore be declared. | R2, R1 |
| **Feed temperature**<br/>`temperature` | °C | acquisition | The viscosity of water varies by ≈ 2% per degree around 25 °C, and the flux with it; permeances are often normalized to 25 °C. | R2 |
| **Quantification in feed and permeate (conductometry, UV-visible, TOC, HPLC)**<br/>`concentration_assay` |  | data processing | Rejection is calculated from two concentrations; the assay method and its limit of quantification bound the measurable rejection (a rejection of 99.9% requires accurate quantification at low concentrations). Stated in both v2 measurements. | R1 |
| **Definition of the quantities: flux, permeance, observed or real rejection, reference feed concentration (initial, average)**<br/>`rejection_definition` |  | data processing | The observed rejection 1 − Cp/Cf differs from the real rejection corrected for polarization; in dead-end mode, Cf changes during the test. Koros et al. give the IUPAC terminology; the definition must accompany each value. | R1, R2 |

### Recommended (3)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Permeate collection: duration or volume, recovery ratio, time after stabilization**<br/>`permeate_sampling` |  | acquisition | At the start of filtration, solute adsorption on the membrane gives transiently high rejections; a high recovery ratio in dead-end mode concentrates the feed and lowers rejection. | R2 |
| **Fouling test: foulant and concentration, duration, cleaning, cycles, calculation of the flux recovery ratio**<br/>`fouling_protocol` |  | acquisition | The flux recovery ratio depends on the foulant (BSA, humic acid, oil), the duration and the cleaning; without a protocol, two "antifouling" values cannot be compared. | R2 |
| **Number of membrane coupons tested**<br/>`replicates` |  | acquisition | Laboratory membranes vary from coupon to coupon (defects, thickness); an average over several coupons gives the real uncertainty. | R2 |

<details>
<summary>What each source contributes (2)</summary>

- **R1**: IUPAC membrane terminology: flux, permeance, permeability, rejection, separation factor, concentration polarization; basis of the grid's definitions.
- **R2**: Argues for reporting permeance rather than raw flux and observed rejection, proposes simplified equations for flux and salt permeability and refers to the open Open Membrane Database for comparable data.

</details>
