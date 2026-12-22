<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/chemical_activation.md">Français</a> · <a href="../../../es/grids/methods/chemical_activation.md">Español</a></p>

# Chemical (KOH, NaOH, K2CO3, ZnCl2, H3PO4) and physical (CO2, steam) activation of carbons

`chemical_activation` · [Back to the method grids](README.md)

> An agent such as KOH or ZnCl2 etches pores into a carbon during heating.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 5 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Marsh H., Rodríguez-Reinoso F., Activated Carbon, Elsevier, 2006. | reference book | [DOI](https://doi.org/10.1016/B978-0-08-044463-5.X5013-4) | not yet |
| R2 | Wang J., Kaskel S., KOH activation of carbon-based materials for energy storage, Journal of Materials Chemistry 22 (2012) 23710–23725. | review | [DOI](https://doi.org/10.1039/c2jm34066f) | not yet |
| R3 | Lillo-Ródenas M. A., Cazorla-Amorós D., Linares-Solano A., Understanding chemical reactions between carbons and NaOH and KOH: an insight into the chemical activation mechanism, Carbon 41 (2003) 267–275. | seminal article | [DOI](https://doi.org/10.1016/S0008-6223(02)00279-8) | not yet |
| R4 | Lillo-Ródenas M. A., Juan-Juan J., Cazorla-Amorós D., Linares-Solano A., About reactions occurring during chemical activation with hydroxides, Carbon 42 (2004) 1371–1375. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.carbon.2004.01.008) | not yet |
| R5 | Molina-Sabio M., Rodríguez-Reinoso F., Role of chemical activation in the development of carbon porosity, Colloids and Surfaces A 241 (2004) 15–25. | review | no link | not yet |
| R6 | Prauchner M. J., Rodríguez-Reinoso F., Chemical versus physical activation of coconut shell: a comparative study, Microporous and Mesoporous Materials 152 (2012). | article on the effect of a parameter | no link | not yet |

## Explanation

A carbon precursor (raw biomass, already carbonized char, polymer, nanotubes, graphene) is mixed or impregnated with an activating agent and then heated under inert gas: alkali hydroxides and carbonates (KOH, NaOH, K2CO3, 600–900 °C) gasify the carbon, forming carbonates and alkali metal that intercalates; ZnCl2 and H3PO4 (400–600 °C) dehydrate the biomass and lock in a porous skeleton. After washing, activated carbons of 1000 to more than 3000 m²/g are obtained, mostly microporous. Physical activation partially gasifies a char with CO2 or steam (800–950 °C); it is included here because it addresses the same question (creating porosity by controlled consumption of carbon).

**What the grid covers.** Included: one-step activation (raw precursor + agent) or two-step activation (carbonization then activation), solid mixing or impregnation from solution, physical activation with CO2 or steam, combined activation. Excluded or to be added on: prior carbonization falls under pyrolysis_carbonization (to be added on); MOF activation in the sense of "removing solvent from the pores" is not chemical activation (step `activate` of a MOF route); surface oxidation with HNO3 falls under post_synthetic_modification. Proposal to be settled: the vocabulary does not know `physical_activation`; it is filed here rather than creating a separate method.

**Usual steps**: `pyrolyze`, then `impregnate`, then `mix`, then `grind`, then `dry`, then `activate`, then `cool`, then `wash`, then `etch`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Carbon precursor and its state (raw, char carbonized at what temperature, nanocarbon)**<br/>`precursor_identity` |  | impregnate | The same agent does not produce the same porosity on a raw biomass, on an already carbonized char or on a highly ordered carbon: Lillo-Ródenas et al. and the studies on nanotubes show that the structural organization of the precursor governs its reactivity towards KOH and NaOH. For two-step activation, the prior carbonization temperature is indispensable (it is another route of the article, to be cited). | R3, R2, R4 |
| **Activating agent (KOH, NaOH, K2CO3, ZnCl2, H3PO4, CO2, steam) and its form (solid, solution, gas)**<br/>`activating_agent` |  | impregnate | The mechanisms differ: KOH and NaOH gasify the carbon and intercalate the alkali metal (mostly microporous porosity, surface areas up to ≈ 3000 m²/g); ZnCl2 and H3PO4 act by dehydration and crosslinking at lower temperature and give more mesopores; CO2 and steam gasify slowly. Molina-Sabio and Rodríguez-Reinoso compare these agents on the same precursor. | R5, R1, R2 |
| **Impregnation ratio (mass of agent / mass of precursor)**<br/>`mass_ratio_agent_precursor` | g/g | impregnate | This is the main lever on porosity: for KOH, ratios from 1 to 6 increase surface area and micropore volume, then widen the pores and cause the yield to drop; for H3PO4 and ZnCl2, the ratio sets the proportion of mesopores. Lillo-Ródenas et al. place this ratio at the top of the variables. It must be given on a clear basis (anhydrous agent, dry or carbonized precursor). | R4, R5, R2 |
| **Contacting mode (physical mixing of solids, impregnation from solution: concentration, duration, temperature)**<br/>`mixing_method` |  | impregnate | A physical mixture of KOH pellets and char, impregnation from solution followed by evaporation, or impregnation of biomass with H3PO4 for hours at 85 °C do not bring the agent into the same contact with the carbon; Lillo-Ródenas et al. identify the mixing mode as a major variable for porosity. Impregnation concentration and duration are often omitted. | R4, R5 |
| **Activation temperature**<br/>`temperature` | °C | activate | For KOH, the reactions producing K2CO3 and then metallic potassium follow one another between ≈ 400 and 800 °C; above 700 °C, potassium intercalates and widens the pores. Each agent has its window (H3PO4 around 400–500 °C, ZnCl2 500–700 °C, CO2 and steam 800–950 °C). A few tens of degrees change the pore distribution and the yield. | R3, R2, R1 |
| **Duration of the activation dwell**<br/>`duration` | h | activate | The duration sets the extent of gasification: for physical activation, porosity follows the degree of carbon consumption (burn-off), which increases with time; for KOH, durations of 1 to 3 h are usual and longer durations widen the pores. The v2 audit saw no `activate` step described, a sign that the action is underused by extractors. | R1, R2 |
| **Atmosphere (N2, Ar; CO2 or steam and their partial pressure for physical activation)**<br/>`atmosphere` |  | activate | In chemical activation, the inert gas removes the H2, CO and H2O produced and protects against oxidation; in physical activation, the nature and partial pressure of the oxidant (pure CO2, steam in N2) set the gasification rate. The atmosphere thus determines both the mechanism and the safety. | R1, R6 |
| **Boat or crucible (nickel, silver, stainless steel, alumina, quartz) and furnace tube**<br/>`crucible_material` |  | activate | Molten KOH and NaOH attack alumina, silica and quartz: the boat corrodes, contaminates the carbon with Al or Si, and the furnace tube is damaged; nickel, silver or steel are used. The metallic potassium formed reacts violently with water and air during unloading: the crucible material and the precautions are reproducibility and safety data, rarely provided. | R2 |
| **Physical activation: degree of carbon consumption (burn-off)**<br/>`burn_off` | % | activate | In CO2 or steam activation, porosity is a function of burn-off: at low burn-off, the micropores open; beyond about 50%, they widen and the walls are consumed. Marsh and Rodríguez-Reinoso use it as the reference variable; it is the parameter that makes activations carried out at different temperatures and durations comparable. | R1, R6 |
| **Acid washing after activation (HCl or other: concentration, volume, duration, temperature)**<br/>`molar_concentration` | mol/L | etch | Residues (K2CO3, K2O, ZnO, polyphosphates) block the pores, add inert mass and distort the specific surface area; acid washing (often 1–2 mol/L HCl) dissolves them. Insufficient washing leaves several percent of ash. The conditions of this washing are often summarized as "washed with HCl and water". | R2, R1 |

### Recommended (5)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Drying of the impregnated mixture before activation**<br/>`temperature` | °C | dry | Residual water makes the KOH-carbon mixture foam at the start of heating and throws the charge out; incomplete drying also changes the initial reaction. The drying temperature and duration are rarely given. | R2 |
| **Heating ramp up to activation**<br/>`heating_rate` | °C/min | activate | The ramp governs the melting of the agent (KOH melts around 360 °C) and its distribution before the gasification reactions, as well as the decomposition of raw biomass in one-step activation. Often omitted or reduced to "5 °C/min" without an intermediate dwell. | R2, R4 |
| **Gas flow rate (inert or oxidizing)**<br/>`gas_flow` | mL/min | activate | In physical activation, the oxidant flow rate governs the gasification rate and homogeneity within the bed; in chemical activation, it removes potassium vapors and hydrogen. For physical activation, this flow rate is in practice essential. | R1, R6 |
| **Cooling under inert gas and unloading**<br/>`cooling` |  | cool | KOH-activated carbons contain metallic or intercalated potassium and can be pyrophoric; unloading hot in air burns part of the carbon and oxidizes the surface. Cooling under inert gas and passivating before opening is a precaution to be described. | R2 |
| **Washing endpoint criterion (filtrate pH, conductivity, absence of chloride)**<br/>`ph` |  | wash | Washing with water to neutral pH removes the acid and salts; an explicit criterion makes the final state reproducible, particularly for electrochemical uses sensitive to impurities. Often given qualitatively. | R2 |

## Results to record on the product

- Activation yield (mass of activated carbon / mass of precursor or char) `yield` (%)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference book: chapters on thermal or physical activation (CO2, steam, gasification kinetics) and chemical activation, characterization of porosity. DOI taken from the bibliography of an article (d-nb.info); it designates a chapter of the book, to be verified.
- **R2**: Review of KOH activation: mechanisms, effects of ratio, temperature and precursor on porosity and surface chemistry, implementation processes.
- **R3**: Reference article on the mechanism of hydroxide activation (reactions with carbon, role of temperature). DOI taken from the bibliography of open-access articles.
- **R4**: Recalls the influence of the agent/char ratio, the mixing mode and the nature of the precursor on the porosity of hydroxide-activated carbons.
- **R5**: Compares chemical activating agents (ZnCl2, H3PO4, KOH) and the effect of the impregnation ratio on pore distribution. Reference taken from the bibliography of an article; DOI not recorded.
- **R6**: Compares, on coconut shell, physical activation with CO2 and chemical activation with H3PO4 or ZnCl2: lower mass losses and a higher proportion of mesopores in chemical activation. Pages and DOI not recorded.

</details>
