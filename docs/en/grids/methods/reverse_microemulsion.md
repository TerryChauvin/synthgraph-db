<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/reverse_microemulsion.md">Français</a> · <a href="../../../es/grids/methods/reverse_microemulsion.md">Español</a></p>

# Reverse microemulsion synthesis (reverse micelles)

`reverse_microemulsion` · [Back to method grids](README.md)

> The reaction takes place in nanometric water droplets dispersed in an oil.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 7 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Pileni M.-P., The role of soft colloidal templates in controlling the size and shape of inorganic nanocrystals, Nature Materials 2, 145–150, 2003. | review | [DOI](https://doi.org/10.1038/nmat817) | not yet |
| R2 | Eastoe J., Hollamby M. J., Hudson L., Recent advances in nanoparticle synthesis with reversed micelles, Advances in Colloid and Interface Science 128–130, 5–15, 2006. | review | [DOI](https://doi.org/10.1016/j.cis.2006.11.009) | not yet |
| R3 | Ganguli A. K., Ganguly A., Vaidya S., Microemulsion-based synthesis of nanocrystalline materials, Chemical Society Reviews 39, 474–485, 2010. | review | [DOI](https://doi.org/10.1039/b814613f) | not yet |
| R4 | Malik M. A., Wani M. Y., Hashim M. A., Microemulsion method: A novel route to synthesize organic and inorganic nanomaterials, Arabian Journal of Chemistry, 2010 (en ligne). | review | [DOI](https://doi.org/10.1016/j.arabjc.2010.09.027) | not yet |
| R5 | Arriagada F. J., Osseo-Asare K., Synthesis of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: Effects of the Water/Surfactant Molar Ratio and Ammonia Concentration, Journal of Colloid and Interface Science 211, 210–220, 1999. | article on the effect of a parameter | [DOI](https://doi.org/10.1006/jcis.1998.5985) | not yet |
| R6 | Osseo-Asare K., Arriagada F. J., Growth Kinetics of Nanosize Silica in a Nonionic Water-in-Oil Microemulsion: A Reverse Micellar Pseudophase Reaction Model, Journal of Colloid and Interface Science 218, 68–76, 1999. | article on the effect of a parameter | [DOI](https://doi.org/10.1006/jcis.1999.6232) | not yet |
| R7 | Lin C.-H., Chang J.-H., Yeh Y.-Q., Wu S.-H., Liu Y.-H., Mou C.-Y., Formation of hollow silica nanospheres by reverse microemulsion, Nanoscale 7, 9614–9626, 2015. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/c5nr01395j) | not yet |
| R8 | Kembuan C., Saleh M., Rühle B., Resch-Genger U., Graf C., Coating of upconversion nanoparticles with silica nanoshells of 5–250 nm thickness, Beilstein Journal of Nanotechnology 10, 2410–2421, 2019. | article on the effect of a parameter | [DOI](https://doi.org/10.3762/bjnano.10.231) | not yet |
| R9 | Finnie K. S., Bartlett J. R., Barbé C. J. A., Kong L., Formation of silica nanoparticles in microemulsions, Langmuir 23, 3017–3024, 2007. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la0624283) | not yet |

## Explanation

Synthesis of nanoparticles in the nanometer-sized water droplets of a thermodynamically stable water-in-oil microemulsion, made of an oil phase (cyclohexane, n-heptane, isooctane), a surfactant (AOT, CTAB, Triton X-100, Igepal CO-520) and often a cosurfactant (medium-chain alcohol). The aqueous reagents are brought in by two mixed microemulsions or by direct addition; exchanges between droplets through collisions make the reagents react, and the droplet size, set mainly by the water/surfactant molar ratio (w0 or R), partly controls the particle size. The same medium is used to deposit a silica shell by ammonia-catalyzed hydrolysis of TEOS. Conditions: room temperature to 80 °C, atmospheric pressure.

**What the grid covers.** Included: water-in-oil microemulsions and reverse micelles (including water in supercritical CO2), precipitation, reduction or hydrolysis in the droplets, coating of cores with silica or polymer in the same medium. Excluded: direct oil-in-water microemulsion and kinetically stable emulsions (macroemulsions, polymerization miniemulsions: polymerization), surfactant templating in aqueous phase for mesoporous silicas (templating), Stöber coating in a homogeneous alcoholic medium (sol_gel). A subsequent calcination to remove the surfactant or crystallize belongs to thermal_treatment.

**Usual steps**: `dissolve`, then `mix`, then `disperse`, then `add`, then `stir`, then `react`, then `age`, then `centrifuge`, then `wash`, then `dry`, then `collect`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Surfactant (nature, molar mass or degree of ethoxylation, supplier)**<br/>`surfactant` |  | mix | The nature of the surfactant sets the rigidity of the interfacial film, hence the exchange rate between droplets that governs growth; it is one of the five dominant size parameters identified in reviews (with solvent, concentrations, ionic additives and w0). For ethoxylates (Igepal, Triton), the degree of ethoxylation and the supplier change the region where the microemulsion exists. | R2, R3, R1 |
| **Cosurfactant (n-hexanol, n-butanol, pentanol): nature and ratio to the surfactant**<br/>`cosurfactant`<br/>*only if: four-component microemulsion* | mol/mol | mix | With ionic surfactants such as CTAB, the cosurfactant is needed to form the microemulsion; it softens the film, accelerates exchange between droplets and changes particle size and shape. Its amount is sometimes omitted although it shifts the phase boundaries. | R3, R4 |
| **Continuous oil phase (cyclohexane, n-heptane, isooctane, decane)**<br/>`solvent` |  | mix | The chain length of the oil changes its penetration into the surfactant film and the droplet size; for hollow silica spheres, changing the alkane, its molar volume or adding a cosolvent is enough to tune the size. The solvent is generally given. | R7, R2 |
| **Water/surfactant molar ratio w0 (or R), counting the water of the added aqueous solutions**<br/>`water_to_surfactant_ratio` | mol/mol | mix | w0 sets the droplet radius and the state of the water (bound or free, transition around w0 ≈ 1 for NP-5); particle size depends on it, but not always monotonically: for silica, it decreases with R at low ammonia and goes through a minimum at high ammonia concentration. Each addition of aqueous solution increases w0 and can create empty micelles that nucleate coreless particles during coating. Many articles give volumes without the ratio. | R5, R1, R8 |
| **Surfactant concentration in the oil**<br/>`surfactant_concentration` | wt% | mix | At constant w0, it sets the number of droplets, hence the number of seeds and, for coating, the micelle/core ratio to be kept constant to avoid coreless particles. There is a minimum concentration (about 1.1 wt% for NP-5/cyclohexane) below which the aqueous phase is not solubilized. | R5, R8 |
| **Reagent concentration in the dispersed aqueous phase**<br/>`molar_concentration` | mol/L | dissolve | The salt concentration in the droplets determines the number of ions per droplet and hence, depending on the mechanism, the final size; several studies show that silver particle size varies as much with reagent concentration as with w0. Added salts also change the stability of the microemulsion. | R4, R2 |
| **Precipitating, reducing or catalyzing agent (NH3, NaOH, NaBH4, hydrazine): nature and concentration in the aqueous phase**<br/>`precipitant_concentration` | wt% | add | For silica, the ammonia concentration in the aqueous pseudo-phase narrows the region of existence of the microemulsion and changes the dependence of size on R; too concentrated an ammonia solution accelerates TEOS hydrolysis and produces coreless silica particles. In acidic (pH 1) or basic (pH 11) medium, the kinetics and porosity of the silica differ completely. | R5, R8, R9 |
| **Molar ratios (water/TEOS h, reagents to each other, shell precursor/cores)**<br/>`molar_ratio` |  | add | The water/TEOS ratio controls the relative rates of hydrolysis and condensation, hence particle size and shell thickness; the amount of TEOS per core sets the target thickness (from 5 to several tens of nanometers by successive additions). | R6, R8, R4 |
| **Way of bringing reagents into contact (mixing of two microemulsions, addition of an aqueous solution or neat reagent to a microemulsion, successive additions)**<br/>`addition_mode` |  | add | Mixing two microemulsions of the same w0 or directly adding a reagent does not give the same sizes or polydispersities, because the distribution of reagents among droplets and the effective w0 differ. For thick shells, stepwise additions while adjusting the surfactant and oil volumes keep the micelle/particle ratio. | R1, R8, R4 |
| **Reaction temperature**<br/>`temperature` | °C | react | The region of existence of a nonionic-surfactant microemulsion depends strongly on temperature; a few degrees can turn it into a cloudy emulsion or cause phase separation. Temperature also changes the exchange rate between droplets and hydrolysis. It is often described as "room temperature" without a value. | R3, R2 |
| **Reaction or aging time**<br/>`duration` | h | age | Silica growth in microemulsion is slow: under typical conditions, the final size is reached only after several days, and the growth rate decreases as R increases. A duration of 24 h versus 72 h gives different sizes. | R6, R5 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Order of addition (cores, surfactant, ammonia solution, TEOS; or microemulsion A into B)**<br/>`addition_order` |  | add | For coating hydrophobic nanoparticles, the surfactant must first exchange the surface ligands before the ammonia solution and TEOS are added; reversing the order leaves uncoated or aggregated cores. | R8 |
| **Coating: concentration and size of the cores dispersed in the oil**<br/>`core_particle_concentration` | g/L | disperse | The ratio of the number of cores to the number of micelles decides whether silica grows on the cores or nucleates in empty micelles; for 24 nm cores at 3 g/L with an ammonia solution/Igepal mass ratio of 1:9.5, less than 1% of coreless particles are formed. | R8 |
| **Stirring during the reaction**<br/>`stirring_speed` | rpm | stir | Stirring homogenizes the microemulsion after each addition; too vigorous stirring can entrain air or destabilize systems close to a phase boundary. Rarely quantified (2 steps out of 6 in the v2 extractions). | none |
| **Breaking the microemulsion to recover the particles (acetone, ethanol, methanol: nature and volume)**<br/>`destabilizing_agent` | mL | add | Adding a polar solvent breaks the microemulsion and precipitates the particles; it determines particle aggregation and the amount of surfactant carried along, which remains on the surface if washing is insufficient. | R8, R4 |
| **Separation (centrifugation: speed, duration)**<br/>`centrifuge_speed` | rpm | centrifuge | Particles of a few tens of nanometers require high accelerations; insufficient centrifugation loses the fine fraction and changes the size distribution. | none |
| **Washes (solvents, number of cycles) to remove surfactant and oil**<br/>`wash_solvent` |  | wash | Residual surfactant modifies surface charge, dispersibility and toxicity, and leaves carbon on burning if the product is calcined; successive washes with ethanol and water are the main control. Washing solvents are stated in half of the v2 routes, the number of cycles too. | R4 |
| **Drying (mode and temperature) or storage in suspension**<br/>`drying_mode` |  | dry | Dried silica or oxide nanoparticles aggregate irreversibly; many protocols keep them in suspension in ethanol or water, which must be stated in order to interpret size measurements. | none |

## Results to record on the product

- Yield and product concentration per volume of microemulsion `yield` (%)

<details>
<summary>What each source contributes (9)</summary>

- **R1**: Reference review on reverse micelles as nanoreactors: size control parameters (w0, adsorption of salts and molecules, preparation mode) and limits of shape control.
- **R2**: Review: growth depends on exchanges between micelles; five dominant size parameters (type of solvent, surfactant and cosurfactant, reagent concentration, ionic additives, w0). Also covers water-in-supercritical-CO2 microemulsions.
- **R3**: Tutorial review on the structure and dynamics of microemulsions and the factors (components, w0, temperature) that control size and shape; serves as a handbook.
- **R4**: Open-access review: formation mechanisms (nucleation, exchange, growth), role of w0 and reagent concentration (silver example), cosurfactants, water/TEOS ratio for Pd/SiO2.
- **R5**: NP-5/cyclohexane/ammonia solution system: region of existence reduced by ammonia, minimum surfactant concentration (about 1.1 wt%), bound/free water transition around R ≈ 1, silica size (30–70 nm) depending on R and ammonia with a minimum at high concentration.
- **R6**: Growth kinetics: final size reached after several days ([TEOS] 0.024 M, h = 7.8), first-order growth rate decreasing with R; pseudo-phase model.
- **R7**: Igepal CA-520: four-stage growth followed by in situ SAXS; size is tuned by the alkane (chain length, molar volume), the cosolvent and the surfactant ratio.
- **R8**: Reverse microemulsion coating (Igepal CO-520, cyclohexane, ammonia solution): ammonia solution/surfactant ratio, core concentration (3 g/L) and stepwise additions to avoid coreless particles; too concentrated an ammonia solution accelerates TEOS hydrolysis. Composition tables per step.
- **R9**: TMOS in microemulsion at pH 1.05 and 10.85: microporous spheres of about 5 nm (510 m2/g) in acidic medium versus dense ones of about 11 nm in basic medium; effect of the aqueous phase pH on hydrolysis and porosity.

</details>
