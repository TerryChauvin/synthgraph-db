<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/coprecipitation.md">Français</a> · <a href="../../../es/grids/methods/coprecipitation.md">Español</a></p>

# Coprecipitation (several cations)

`coprecipitation` · [Back to the method grids](README.md)

> Several dissolved metals precipitate at the same time, giving a homogeneous mixture (ferrites, layered hydroxides).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 16 essential, 6 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | F. Cavani, F. Trifirò, A. Vaccari, Hydrotalcite-type anionic clays: preparation, properties and applications, Catalysis Today 11(2), 173–301, 1991. | review | [DOI](https://doi.org/10.1016/0920-5861(91)80068-k) | not yet |
| R2 | F. L. Theiss, G. A. Ayoko, R. L. Frost, Synthesis of layered double hydroxides containing Mg2+, Zn2+, Ca2+ and Al3+ layer cations by co-precipitation methods — A review, Applied Surface Science 383, 200–213, 2016. | review | [DOI](https://doi.org/10.1016/j.apsusc.2016.04.150) | not yet |
| R3 | M. V. Bukhtiyarova, A review on effect of synthesis conditions on the formation of layered double hydroxides, Journal of Solid State Chemistry, 2019 (en ligne 2018). | review | [DOI](https://doi.org/10.1016/j.jssc.2018.10.018) | not yet |
| R4 | R. Massart, Preparation of aqueous magnetic liquids in alkaline and acidic media, IEEE Transactions on Magnetics MAG-17(2), 1247–1248, 1981. | seminal article | no link | not yet |
| R5 | S. Laurent, D. Forge, M. Port, A. Roch, C. Robic, L. Vander Elst, R. N. Muller, Magnetic iron oxide nanoparticles: synthesis, stabilization, vectorization, physicochemical characterizations, and biological applications, Chemical Reviews 108(6), 2064–2110, 2008. | review | [DOI](https://doi.org/10.1021/cr068445e) | not yet |
| R6 | H.-C. Roth, S. P. Schwaminger, M. Schindler, F. E. Wagner, S. Berensmeier, Influencing factors in the CO-precipitation process of superparamagnetic iron oxide nano particles: a model based study, Journal of Magnetism and Magnetic Materials 377, 81–89, 2015. | article on the effect of a parameter | no link | not yet |
| R7 | S. P. Schwaminger, C. Syhr, S. Berensmeier, Controlled synthesis of magnetic iron oxide nanoparticles: magnetite or maghemite?, Crystals 10(3), 214, 2020. | article on the effect of a parameter | [DOI](https://doi.org/10.3390/cryst10030214) | not yet |

## Explanation

Simultaneous precipitation of several cations, dissolved together, by a base, a carbonate or an oxalate, to obtain a mixed phase homogeneous at the atomic scale: layered double hydroxides (LDH, hydrotalcites), spinel ferrites (Fe3O4, MFe2O4), precursors of mixed oxides or catalysts. Compositional homogeneity requires all the cations to precipitate in the same pH range, hence the central role of the addition mode (constant or increasing pH), the cation ratio and the atmosphere. Usual range: room temperature to 90 °C, atmospheric pressure, followed or not by aging and calcination.

**What the grid covers.** Included: coprecipitation at constant pH (simultaneous addition, low supersaturation) or at increasing pH (high supersaturation); Massart's method for magnetite and ferrofluids; coprecipitation of oxalates or carbonates as precursors of mixed oxides; homogeneous precipitation (urea) of LDH. Excluded: a single cation in the phase (precipitation), aging or crystallization in an autoclave above 100 °C (add hydrothermal as a second method), deposition on a preformed support (impregnation, or deposition-precipitation to be flagged), subsequent calcination (action calcine, method thermal_treatment), microemulsion synthesis (reverse_microemulsion).

**Usual steps**: `dissolve`, then `degas`, then `add`, then `adjust_ph`, then `stir`, then `age`, then `centrifuge`, then `filter`, then `wash`, then `dry`.

## Parameters

### Essential (16)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Metal salts (nature, counter-ion, hydration of each)**<br/>`precursor_identity` |  | dissolve | Each salt brings a counter-ion that can intercalate (nitrate, chloride in an LDH) or remain adsorbed, and a degree of hydration that sets the actual amount of cation weighed; for ferrites, the oxidation state of the iron salt (FeCl2·4H2O, FeSO4·7H2O, FeCl3·6H2O) directly governs the Fe²⁺/Fe³⁺ stoichiometry. An Fe²⁺ salt partly oxidized in storage distorts this ratio. Articles often omit the hydration or mix suppliers in a single sentence. | R1, R5 |
| **Molar ratio of the cations in solution (for example Mg/Al, Fe³⁺/Fe²⁺, Ni/Fe)**<br/>`molar_ratio_cations` | mol/mol | dissolve | The cation ratio sets the target composition and the charge density of the layers of an LDH (M²⁺/M³⁺ between 2 and 4 for a pure phase; outside it, separate hydroxides appear); for magnetite, an Fe³⁺/Fe²⁺ ratio of 2 is the stoichiometry, and departing from it changes size, magnetization and the share of maghemite. The ratio in the solid can differ from that of the solution if one cation precipitates poorly: it must be distinguished from the measured ratio (a result, by ICP or EDS). | R1, R2, R6 |
| **Total cation concentration**<br/>`molar_concentration` | mol/L | dissolve | The total salt concentration sets the supersaturation and, for iron oxides, the size and magnetization: a design of experiments showed that higher iron salt concentrations give larger particles and a higher saturation magnetization. For LDH, it controls the nucleation rate and platelet size. It is often given per salt rather than as a total. | R6, R3 |
| **Precipitating agent (NaOH, NH3, Na2CO3, NaOH/Na2CO3 mixture, urea, oxalate)**<br/>`precipitant_agent` |  | add | The base decides which anion is available and which pH can be reached: a NaOH/Na2CO3 mixture gives a carbonate LDH, ammonia complexes Ni, Co, Cu or Zn and can leave part of these cations in solution, which shifts the composition of the solid; urea releases the base slowly and gives better crystallized LDH. For ferrites, NaOH and NH4OH do not give the same size or surface area. | R1, R2, R5 |
| **Concentration of the precipitating-agent solution**<br/>`molar_concentration` | mol/L | add | It governs the supersaturation at the addition point and, at constant pH, the volume of base consumed; a highly concentrated base creates local zones of high pH where one cation precipitates before the other, hence segregated phases. For magnetite, the base concentration contributes to the hydroxide excess that directs towards magnetite rather than maghemite. | R2, R7 |
| **Base / cation molar ratio (for example OH⁻/Fe)**<br/>`molar_ratio_base_metal` | mol/mol | add | The amount of base relative to the cations sets the final pH when it is not regulated, and hence the completeness of precipitation; for iron oxides, a hyperstoichiometric hydroxide/iron ratio (noted 1.4:1 in the study cited) gives larger particles, and very alkaline conditions favor magnetite even without an inert atmosphere. It is the quantity to compare from one article to another. | R6, R7 |
| **Target interlayer anion and its source (LDH)**<br/>`interlayer_anion` |  | add | For an LDH, the charge-compensating anion (CO3²⁻, NO3⁻, Cl⁻, organic anion) is part of the formula: it sets the basal spacing, exchange capacity and thermal decomposition. It comes either from the precipitating agent (carbonate), from the metal salts, or from a salt added in excess; without stating it, one does not know which LDH was prepared. Not applicable to ferrites and mixed oxides. | R1, R2, R3 |
| **Coprecipitation mode (constant pH by simultaneous addition, increasing pH, reverse addition)**<br/>`addition_order` |  | add | At constant pH (simultaneous addition of cations and base into a regulated water heel), supersaturation stays low and the cations precipitate together: this is the usual route to well-crystallized LDH. At increasing pH (base into the salts), the cations precipitate successively according to their hydroxide pH and the phase can be heterogeneous; reverse addition (salts into the base) gives high supersaturation and small particles. The text often says only "added dropwise" without specifying which of the two receives the other. | R2, R3, R1 |
| **Addition rate (salts and base)**<br/>`addition_rate` | mL/min | add | At constant pH, the salt feed rate sets the nucleation rate and crystallite size; too fast, pH regulation can no longer keep up and local deviations separate the cations. For magnetite, rapid addition of base separates nucleation and growth better. A numerical rate is often missing; "dropwise" is recorded as the addition mode. | R2, R3 |
| **Coprecipitation pH (regulated set point or final)**<br/>`ph` |  | adjust_ph | The pH must be above the precipitation pH of the most soluble cation without redissolving an amphoteric hydroxide: about 9–10 for Mg-Al, 7–8 for Zn-Al, above 10 for magnetite. Outside this window, the composition of the solid departs from that of the solution or secondary phases appear. One needs to know whether it is regulated (pH-stat), final or initial. | R2, R3, R5 |
| **Coprecipitation temperature**<br/>`temperature` | °C | add | For ferrites, the reaction temperature (room temperature to 90 °C) acts on size and magnetization; for LDH, hot precipitation improves crystallinity but can favor secondary phases. It is among the significant factors in experimental-design models on magnetite. | R6, R3 |
| **Atmosphere (N2, Ar, air) during coprecipitation**<br/>`atmosphere` |  | degas | For ferrites containing Fe²⁺, oxygen oxidizes magnetite to maghemite or shifts the stoichiometry: an inert atmosphere is classic in Massart's method, even if very alkaline conditions limit oxidation. For LDH, an inert atmosphere prevents the entry of CO2 from the air and hence carbonate contamination. Articles often write "under nitrogen" without saying whether the solutions were degassed. | R4, R5, R7, R2 |
| **Duration of aging (ripening) in the mother liquor**<br/>`duration` | h | age | For LDH, crystallinity increases with aging time, and without aging the crystallite size distribution is broader; the amorphous oxides formed at the start transform into LDH by dissolution-reprecipitation. For magnetite, hot aging makes the particles grow. The duration is often given, the temperature less often. | R3, R2 |
| **Aging temperature**<br/>`temperature` | °C | age | Aging of LDH is often carried out between 60 and 100 °C in an open vessel: the temperature there controls the ripening rate and final platelet size. Above 100 °C in a sealed vessel, it is a hydrothermal treatment to be linked to the hydrothermal method and its grid. | R2, R3 |
| **Washing: solvent, number of washes and endpoint criterion (pH, conductivity)**<br/>`wash_endpoint` |  | wash | Sodium ions and excess anion remain adsorbed on the layers of an LDH or on the surface of ferrites; poorly removed, they distort the elemental analysis, the exchange capacity and the phase obtained after calcination (sodium-containing spinels, sintering). A measured criterion (neutral pH, conductivity) is better than a number of washes. For an LDH to be exchanged afterwards, washing must also avoid CO2. | R1, R2 |
| **Drying temperature**<br/>`temperature` | °C | dry | An LDH loses its interlayer water around 100–200 °C and may see its basal spacing contract; magnetite dried in hot air oxidizes at the surface to maghemite. Drying is therefore part of the definition of the product. The mode (oven, vacuum, freeze-drying) is to be noted along with the temperature. | R1, R7 |

### Recommended (6)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Purity and supplier of the reagents**<br/>`reagent_purity` | % | dissolve | A cationic impurity at a few tenths of a percent coprecipitates with the phase and becomes an unintended dopant; an aged iron(II) salt already contains iron(III). For LDH intended for anion exchange, traces of carbonate in commercial sodium hydroxide are enough to saturate the interlayer space. Purity and supplier are often grouped in the Materials section. | R1, R2 |
| **Solvent and water treatment (deionized, decarbonated, deoxygenated)**<br/>`solvent` |  | dissolve | For an LDH intended to intercalate an anion other than carbonate, the water must be decarbonated (boiled, purged with nitrogen) because carbonate has a much stronger affinity than nitrate or chloride for the interlayer space; for magnetite, deoxygenated water limits the oxidation of Fe²⁺. This water pretreatment is rarely made explicit. | R1, R2, R7 |
| **Stirring speed and mode**<br/>`stirring_speed` | rpm | stir | Coprecipitation requires rapid micromixing of the two streams so that all the cations see the same pH; weak stirring leaves gradients and domains enriched in one cation. Magnetite syntheses are reputed to be sensitive to stirring (batch-to-batch variability). Value often absent. | R5, R6 |
| **Surface agent or stabilizer added in situ (oleic acid, citrate, dextran, PEG)**<br/>`growth_modifier` |  | add | A ligand present during coprecipitation (citrate, oleic acid, polymer) limits the growth and aggregation of ferrites and stabilizes the ferrofluid; added afterwards, it changes only the dispersion. The time of addition and the quantity must be noted, because they change size and dispersibility. | R5, R4 |
| **Separation mode (centrifugation, filtration, magnetic decantation)**<br/>`separation_mode` |  | centrifuge | Magnetic decantation of ferrites retains only particles large or aggregated enough to respond to the magnet, and centrifugation at low acceleration loses the fines: the recovered population is not the whole population formed. Specify speed or acceleration, duration, or magnet strength. | R5 |
| **Drying mode**<br/>`drying_mode` |  | dry | Freeze-drying or vacuum drying at low temperature preserve the surface area of LDH and limit the oxidation of ferrites; oven drying in air favors hard aggregation and surface oxidation. Often absent from articles. | R1, R7 |

## Results to record on the product

- Yield `yield` (%)

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Reference review of layered double hydroxides (more than 5,000 citations): general formula, preparation by coprecipitation, role of the cation ratio and the interlayer anion. Background of the grid for LDH; no open-access handbook found for coprecipitation in general.
- **R2**: Tutorial review on the coprecipitation of Mg-Al, Zn-Al and Ca-Al LDHs: constant or variable pH, urea, hydrothermal treatment; used for the addition mode, pH, aging and washing.
- **R3**: Review devoted to the effect of synthesis conditions (supersaturation, pH, temperature, aging, anion) on LDH formation; source for the effects of concentration, temperature and aging. Volume and pages not seen.
- **R4**: Founding article on the coprecipitation of magnetite in alkaline medium and the preparation of ionic ferrofluids without organic stabilizer. Secondary sources disagree on the first page (1247 or 131); DOI not seen.
- **R5**: Reference review on magnetic iron oxides: coprecipitation, effect of the Fe³⁺/Fe²⁺ ratio, the base, pH, temperature and stabilizers added in situ.
- **R6**: Design of experiments on magnetite coprecipitation: salt concentration, temperature, OH/Fe ratio and Fe³⁺/Fe²⁺ ratio; sizes from 3 to 17 nm, effect of the concentration and of a hyperstoichiometric hydroxide/iron ratio (1.4:1) on size and magnetization. DOI not seen.
- **R7**: Links the proportion of magnetite and maghemite to the coprecipitation conditions; shows that in a strongly alkaline medium magnetite forms even without an inert atmosphere. Source for the atmosphere, the base and drying.

</details>
