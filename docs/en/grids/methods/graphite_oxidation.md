<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/graphite_oxidation.md">Français</a> · <a href="../../../es/grids/methods/graphite_oxidation.md">Español</a></p>

# Oxidation of graphite to graphene oxide (Hummers and variants), and optional reduction

`graphite_oxidation` · [Back to method grids](README.md)

> A strong oxidant in acidic medium turns graphite into graphene oxide (Hummers and variants).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 19 essential, 7 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | W. S. Hummers Jr., R. E. Offeman, Preparation of graphitic oxide, Journal of the American Chemical Society 80(6), 1339, 1958. | seminal article | [DOI](https://doi.org/10.1021/ja01539a017) | not yet |
| R2 | D. C. Marcano et al., Improved synthesis of graphene oxide, ACS Nano 4(8), 4806–4814, 2010. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nn1006368) | not yet |
| R3 | D. R. Dreyer, S. Park, C. W. Bielawski, R. S. Ruoff, The chemistry of graphene oxide, Chemical Society Reviews 39(1), 228–240, 2010. | review | [DOI](https://doi.org/10.1039/B917103G) | not yet |
| R4 | A. M. Dimiev, J. M. Tour, Mechanism of graphene oxide formation, ACS Nano 8, 3060–3068, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nn500606a) | not yet |
| R5 | S. Pei, H.-M. Cheng, The reduction of graphene oxide, Carbon 50, 3210–3228, 2012. | review | [DOI](https://doi.org/10.1016/j.carbon.2011.11.010) | not yet |
| R6 | S. Stankovich, D. A. Dikin, R. D. Piner, K. A. Kohlhaas, A. Kleinhammes, Y. Jia, Y. Wu, S. T. Nguyen, R. S. Ruoff, Synthesis of graphene-based nanosheets via chemical reduction of exfoliated graphite oxide, Carbon 45, 1558–1565, 2007. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.carbon.2007.02.034) | not yet |

## Explanation

Chemical oxidation of graphite in concentrated acid medium by a strong oxidant, most often KMnO4 in H2SO4 (Hummers method, with NaNO3, or the Tour variant with H3PO4 and no NaNO3), more rarely KClO3 in HNO3 (Brodie, Staudenmaier). The graphite passes through a sulfate intercalation compound, then through a 'pristine' graphite oxide whose diffusion-controlled formation is the slow step, and then becomes graphene oxide on contact with water; it is then purified by washing and dialysis and exfoliated into sheets by ultrasound. The product bears epoxide, hydroxyl, carbonyl and carboxyl groups (C/O ratio of about 2); it is often then reduced chemically or thermally to reduced graphene oxide.

**What the grid covers.** Included: all variants of graphite oxidation in acid medium (Hummers, modified Hummers, Tour, Brodie, Staudenmaier), any pre-oxidation, purification, exfoliation into graphene oxide, and reduction of this oxide when it is part of the same route (chemical reducing agent in solution or thermal reduction). Excluded: exfoliation of graphite without oxidation (exfoliation), graphene by CVD (chemical_vapor_deposition), hydrothermal reduction in an autoclave (add hydrothermal as a second method with its grid), purchased graphene oxide (commercial_material), subsequent functionalization of graphene oxide (post_synthetic_modification).

**Usual steps**: `mix`, then `add`, then `stir`, then `react`, then `quench`, then `wash`, then `centrifuge`, then `dialyze`, then `sonicate`, then `dry`, then `reduce`.

## Parameters

### Essential (19)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Starting graphite (natural flake, synthetic, expanded; supplier, purity)**<br/>`graphite_source` |  | mix | The crystallinity, defects and morphology of the graphite change the rate of oxidant intercalation and the degree of oxidation reached: natural and synthetic graphites from different suppliers, oxidized in the same way, give different C/O ratios. Articles often give the supplier without the type or product reference. | R4, R3 |
| **Graphite flake size (mesh, µm)**<br/>`graphite_particle_size` | µm | mix | Oxidation proceeds from the flake edges toward the center by diffusion: larger flakes oxidize more slowly and less homogeneously, and the size of the graphene oxide sheets obtained depends partly on this (the literature is not unanimous on the relationship). The size is often given in mesh, to be recorded as is. | R4, R2 |
| **Acid medium (concentrated H2SO4, H2SO4/H3PO4 mixture and proportion, HNO3) and volume per gram of graphite**<br/>`acid_medium` | mL/g | mix | Concentrated sulfuric acid forms the intercalation compound and dissolves the oxidant; the 9:1 H2SO4/H3PO4 mixture of the Tour variant gives a more hydrophilic and more oxidized oxide, with fewer hole defects. The acid volume per gram of graphite sets the viscosity and homogeneity of the medium. Proportions are generally given, the acid concentration not always. | R1, R2, R4 |
| **Sodium nitrate (presence and mass per gram of graphite)**<br/>`sodium_nitrate_ratio` | g/g | add | The NaNO3 of the original method produces nitric acid in situ, which helps intercalation, but releases toxic gases (NO2, N2O4) and leaves ions behind; nitrate-free variants compensate with more KMnO4 or with H3PO4. Its presence or absence distinguishes two families of protocols and must be explicit. | R1, R2 |
| **Oxidant (nature) and oxidant/graphite mass ratio**<br/>`oxidant_to_graphite_ratio` | g/g | add | The amount of KMnO4 (3 mass equivalents in the original method, 6 in the Tour variant) sets the degree of oxidation up to a plateau: beyond about 4 equivalents, the C/O ratio no longer changes much. Less oxidant leaves a partially oxidized oxide and non-exfoliable graphite. The ratio can be calculated if the masses are given. | R1, R2, R4 |
| **Addition of the oxidant (in portions, total addition time)**<br/>`addition_rate` | g/min | add | KMnO4 in concentrated H2SO4 forms Mn2O7, explosive in contact with organic matter or above about 55 °C: the oxidant is added slowly, in small portions, to contain the exotherm. Too fast an addition is dangerous and also changes the local degree of oxidation. The mode ('slowly', 'in portions') is often given, the total duration less often. | R1, R3 |
| **Temperature during oxidant addition (ice bath, limit)**<br/>`temperature` | °C | add | The original method keeps the mixture below 20 °C during addition, for safety and to control intercalation; exceeding it accelerates oxidation uncontrollably. The ice bath is often mentioned, the temperature limit more rarely. | R1 |
| **Oxidation temperature**<br/>`temperature` | °C | react | The oxidation proper takes place at about 35 °C (Hummers) or 50 °C (Tour); since the slow step is controlled by diffusion of the oxidant into the galleries, temperature governs the degree of oxidation reached in a given time and the amount of defects. Often given. | R1, R2, R4 |
| **Oxidation duration**<br/>`duration` | h | react | Conversion of the intercalation compound into graphite oxide progresses with time (30 min in the original method, 12 h in the Tour variant); too short a time leaves a graphitic core, a longer time increases oxidation and fragmentation of the sheets. Almost always given. | R1, R2, R4 |
| **Dilution with water (volume, addition rate, temperature reached, holding)**<br/>`dilution_procedure` | mL | add | Adding water to concentrated acid is very exothermic (the original method rises to about 98 °C and holds for 15 min); this is the step where the 'pristine' graphite oxide hydrolyzes into graphene oxide (hydrolysis of covalent sulfates) and where inter-sheet order is lost. Pouring water onto the acid or the acid onto ice gives different thermal paths. The volume is often given, the temperature rarely. | R1, R4, R2 |
| **Quenching of the oxidation with H2O2 (concentration, volume)**<br/>`quenching_agent` | mL | quench | Hydrogen peroxide reduces the permanganate and residual MnO2 to soluble Mn²⁺ (color turns bright yellow); without this step or with too little H2O2, manganese oxides remain in the product and distort analyses and properties. The volume and concentration (30%, 3%) are often given. | R1, R2 |
| **Washing (dilute HCl, water, ethanol; number)**<br/>`wash_solvent` |  | wash | A wash with dilute HCl (5–10%) removes metal ions, notably manganese, which water alone removes poorly because graphene oxide swells and gels; washing with water then removes the acid. Residual manganese and sulfur change the reported electrochemical and catalytic properties. | R2, R3 |
| **Criterion for end of purification (supernatant pH, conductivity, absence of sulfate), dialysis duration**<br/>`wash_endpoint` |  | dialyze | Purification to a near-neutral pH or by dialysis over several days removes acid and salts; a poorly washed oxide stays acidic, aggregates and contains sulfates that decompose on heating. The criterion (supernatant pH, barium chloride test) is more transferable than a number of washes. | R3, R2 |
| **Exfoliation: sonication power (and type)**<br/>`power` | W | sonicate | Sonication separates the sheets of graphite oxide but fragments them: the lateral size of the sheets decreases with the energy delivered. Bath or probe, power and volume change the energy received by an order of magnitude; power is missing from most sonication steps. | R3, R6 |
| **Exfoliation: sonication duration**<br/>`duration` | min | sonicate | Together with power, duration sets the degree of exfoliation and the sheet size; incomplete exfoliation leaves multilayer particles, prolonged sonication reduces the sheets to submicron fragments. Almost always given. | R6, R3 |
| **Reduction: reducing agent (hydrazine, NaBH4, ascorbic acid, HI) or thermal reduction**<br/>`reducing_agent` |  | reduce | The reducing agent determines which oxygen groups are removed, the final C/O ratio, the incorporation of heteroatoms (nitrogen with hydrazine) and the conductivity; thermal reduction under inert gas acts differently (release of CO and CO2, exfoliation). Not applicable if the route stops at graphene oxide. | R5, R6 |
| **Reduction: reducing agent/graphene oxide ratio**<br/>`mass_ratio_reducer_go` | g/g | reduce | The amount of reducing agent per mass of oxide sets the degree of reduction reached in a given time; a shortfall leaves a partially reduced oxide, an excess may introduce impurities. This ratio can be calculated if the dispersion concentration and the amount of reducing agent are given. | R6, R5 |
| **Reduction: temperature**<br/>`temperature` | °C | reduce | Reduction with hydrazine is carried out at about 80–100 °C, thermal reduction from 200 to more than 1000 °C: temperature sets the final C/O ratio and the restoration of the sp² network. For thermal reduction, the atmosphere and ramp should also be recorded. | R5, R6 |
| **Reduction: duration**<br/>`duration` | h | reduce | For a given reducing agent and temperature, duration sets the degree of reduction reached: reduction with hydrazine at 100 °C takes about a day to reach a high C/O ratio, and stopping earlier leaves an intermediate, less conductive material. Often given, sometimes only through a visual criterion (black precipitate). | R6, R5 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Pre-oxidation or pretreatment of the graphite (K2S2O8/P2O5, thermal expansion)**<br/>`graphite_pretreatment` |  | mix | A prior pre-oxidation or expansion opens the galleries and eases intercalation, giving a more completely oxidized oxide with less residual graphite. When performed, its reagents, temperature and duration should be recorded as a step of its own. | R3, R4 |
| **Stirring of the reaction slurry**<br/>`stirring_speed` | rpm | react | The mixture becomes a thick paste in which the oxidant diffuses poorly; effective mechanical or magnetic stirring homogenizes the oxidation and avoids hot spots. The speed is rarely given; the stirrer (mechanical, magnetic) at least sometimes is. | R2 |
| **Molecular weight cut-off of the dialysis membrane**<br/>`dimension`<br/>*only if: purification by dialysis* | kDa | dialyze | The membrane cut-off decides which small oxidized fragments (oxidation debris) are removed with the salts; this adsorbed debris modifies optical properties and subsequent reduction. Often given when dialysis is used. | R3 |
| **Centrifugation to remove non-exfoliated particles (speed, duration)**<br/>`centrifuge_speed` | rpm | centrifuge | Gentle centrifugation after exfoliation removes non-exfoliated graphite oxide and residual graphite; it therefore selects the population of sheets retained. To be distinguished from the stronger washing centrifugations. | R3 |
| **Concentration of the graphene oxide dispersion**<br/>`mass_concentration` | mg/mL | sonicate | The dispersion concentration determines exfoliation, colloidal stability and the subsequent reduction (faster aggregation in concentrated dispersion); it is measured by weighing a dry extract. It also allows dispersion volumes to be converted into oxide masses. | R6 |
| **Drying of the graphene oxide (freeze-drying, vacuum, oven) and temperature**<br/>`drying_mode` |  | dry | Graphene oxide is thermally unstable (loss of oxygen groups from 150–200 °C) and restacks on drying: freeze-drying gives a redispersible powder, oven drying a compact, less dispersible film, and excessive heating partially reduces it. Mode and temperature should be recorded together. | R3, R5 |
| **Reduction: pH of the dispersion (addition of ammonia)**<br/>`ph` |  | reduce | In chemical reduction, the sheets lose their charged groups and aggregate; a basic pH (ammonia) maintains electrostatic repulsion and gives a stable dispersion of reduced oxide. The pH also changes the kinetics of some reducing agents. | R5 |

## Results to record on the product

- Yield (mass of graphene oxide per mass of graphite) `yield` (%)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Original method: graphite, NaNO3 and KMnO4 in concentrated H2SO4, addition under cooling, oxidation at about 35 °C, dilution, quenching with H2O2. Basis of the oxidation parameters.
- **R2**: Variant without NaNO3, with 6 equivalents of KMnO4 and a 9:1 H2SO4/H3PO4 mixture: more hydrophilic oxidized material, no toxic gases. Only the first author was seen on the pages consulted (article from J. M. Tour's group).
- **R3**: Reference critical review: Brodie, Staudenmaier and Hummers methods, safety of Mn2O7, structure, purification and reduction of graphene oxide. Background of the grid; no open-access handbook found.
- **R4**: Three stages: intercalation compound, pristine graphite oxide (diffusion-controlled slow step), hydrolysis on contact with water; justifies the flake size, duration, temperature and dilution step.
- **R5**: Review of techniques and mechanisms for the reduction of graphene oxide (chemical, thermal, others); source for the reduction parameters.
- **R6**: Exfoliation of graphite oxide by ultrasound and reduction with hydrazine hydrate; source for the exfoliation and the reducing agent/oxide ratio. Author's copy online.

</details>
