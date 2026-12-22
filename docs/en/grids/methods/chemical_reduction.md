<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/chemical_reduction.md">Français</a> · <a href="../../../es/grids/methods/chemical_reduction.md">Español</a></p>

# Chemical reduction in solution (metal nanoparticles)

`chemical_reduction` · [Back to the method grids](README.md)

> A reducing agent turns a metal salt into metal nanoparticles, with a stabilizer that limits their size.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 13 recommended |
| **Sources** | 10, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | J. Turkevich, P. C. Stevenson, J. Hillier, A study of the nucleation and growth processes in the synthesis of colloidal gold, Discussions of the Faraday Society 11, 55–75, 1951. | seminal article | [DOI](https://doi.org/10.1039/DF9511100055) | not yet |
| R2 | G. Frens, Controlled nucleation for the regulation of the particle size in monodisperse gold suspensions, Nature Physical Science 241, 20–22, 1973. | seminal article | [DOI](https://doi.org/10.1038/physci241020a0) | not yet |
| R3 | M. Brust, M. Walker, D. Bethell, D. J. Schiffrin, R. Whyman, Synthesis of thiol-derivatised gold nanoparticles in a two-phase liquid–liquid system, Journal of the Chemical Society, Chemical Communications, 801–802, 1994. | seminal article | [DOI](https://doi.org/10.1039/C39940000801) | not yet |
| R4 | J. Kimling, M. Maier, B. Okenve, V. Kotaidis, H. Ballot, A. Plech, Turkevich method for gold nanoparticle synthesis revisited, The Journal of Physical Chemistry B 110(32), 15700–15707, 2006. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/jp061667w) | not yet |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | review | [DOI](https://doi.org/10.1002/anie.200802248) | not yet |
| R6 | F. Fiévet, S. Ammar-Merah, R. Brayner, F. Chau, M. Giraud, F. Mammeri, J. Peron, J.-Y. Piquemal, L. Sicard, G. Viau, The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | review | [DOI](https://doi.org/10.1039/C7CS00777A) | not yet |
| R7 | J. Polte, Fundamental growth principles of colloidal metal nanoparticles – a new perspective, CrystEngComm 17, 6809–6830, 2015. | review | [DOI](https://doi.org/10.1039/C5CE01014D) | not yet |
| R8 | N. G. Bastús, J. Comenge, V. Puntes, Kinetically controlled seeded growth synthesis of citrate-stabilized gold nanoparticles of up to 200 nm: size focusing versus Ostwald ripening, Langmuir 27(17), 11098–11105, 2011. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la201938u) | not yet |
| R9 | Y. Sun, Y. Xia, Shape-controlled synthesis of gold and silver nanoparticles, Science 298(5601), 2176, 2002. | article on the effect of a parameter | [DOI](https://doi.org/10.1126/science.1077229) | not yet |
| R10 | J. S. Correa et al., Are we facing a reproducibility crises in materials synthesis? A systematic review of Turkevich AuNP synthesis and CVD MoS2 growth, prépublication arXiv:2607.14849, 2026. | review | [link](https://arxiv.org/abs/2607.14849) | not yet |

## Explanation

Reduction of a metal salt or complex (Au, Ag, Pt, Pd, Cu, Ni, alloys) in solution by a chemical reducing agent (citrate, borohydride, ascorbate, hydrazine, polyol, amine) in the presence of a stabilizer that limits growth and aggregation. Size and shape result from the ratio between reduction rate and growth rate, from the selective adsorption of the stabilizer on certain facets and from the colloidal stability of the nuclei. Typical methods: Turkevich-Frens (citrate, boiling water), Brust-Schiffrin (NaBH4, biphasic water-toluene, thiol), polyol (hot ethylene glycol, PVP), seeded growth; from 0 °C to about 200 °C, atmospheric pressure.

**What the grid covers.** Included: reduction in aqueous, organic or biphasic phase, the polyol process in an open vessel, seeded growth and deposition of metal nanoparticles on a support by in situ reduction. Excluded: reducing agent of biological origin, plant or microorganism extract (green_synthesis), reduction in a sealed autoclave (solvothermal), thermal decomposition of carbonyls or organometallics (thermal_decomposition), hot injection of nanocrystals (hot_injection), reduction of graphene oxide alone (graphite_oxidation or post_synthetic_modification), reduction under gas at high temperature (thermal_treatment). Reduction under ultrasound is combined with sonochemical.

**Usual steps**: `dissolve`, then `heat`, then `add`, then `react`, then `cool`, then `centrifuge`, then `wash`, then `disperse`, then `store`.

## Parameters

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Metal precursor (HAuCl4·3H2O, AgNO3, H2PtCl6, K2PdCl4…)**<br/>`precursor_identity` |  | dissolve | The reduction potential and kinetics depend on the starting complex: AuCl4⁻ hydrolyzes to AuCl3(OH)⁻ and to less reactive species as the pH rises, palladium and platinum chlorides are reduced much more slowly than AgNO3. The counter-ion (Cl⁻, NO3⁻) adsorbs on certain facets and takes part in shape control (oxidative etching by Cl⁻/O2 in polyol). The hydration of HAuCl4 (hygroscopic) distorts the weighed mass if it is not given. | R5, R6 |
| **Concentration of the metal precursor**<br/>`molar_concentration` | mmol/L | dissolve | The metal concentration sets the number of nuclei and the amount available for growth: in the citrate method, classic protocols work at around 0.25 mmol/L of HAuCl4, and increasing it without changing the rest gives larger or polydisperse particles. In seeded growth, the precursor/seed ratio sets the final size. Often given as separate mass and volume. | R2, R4, R8 |
| **Solvent or phase system (water, polyol, water-toluene)**<br/>`solvent` |  | dissolve | The solvent can itself be the reducing agent (ethylene glycol, which oxidizes to glycolaldehyde when hot) and sets the maximum temperature; in Brust-Schiffrin, reduction takes place at the interface of a biphasic system and the particles end up in the organic phase. Water quality (ultrapure, resistivity) matters for gold and silver. The type of water is often omitted. | R3, R6 |
| **Reducing agent (nature)**<br/>`reducing_agent` |  | add | A strong reducing agent (NaBH4) gives rapid nucleation and small particles of 1–5 nm, a weak one (citrate, ascorbate at acidic pH, polyol) slower growth and sizes of 10 to 100 nm or controlled shapes. Citrate is at once reducing agent, stabilizer and pH buffer in the Turkevich method. The nature of the reducing agent is almost always given. | R1, R5, R7 |
| **Reducing agent / metal molar ratio**<br/>`molar_ratio_reducer_metal` | mol/mol | add | In the citrate method, varying the citrate/gold ratio is the historical lever for size control (about 15 to 150 nm), with more polydisperse particles at low ratios; a systematic study mapped this range from 9 to 120 nm. With NaBH4, an excess is needed because borohydride hydrolyzes in water. This ratio can be calculated if both quantities are given. | R2, R4 |
| **Stabilizer or shape-directing agent (citrate, PVP, thiol, CTAB, oleylamine)**<br/>`capping_agent` |  | add | The stabilizer prevents aggregation and, by selective adsorption on certain facets, directs the shape (PVP on the {100} facets of silver, CTAB for gold rods). It remains on the surface of the product and governs dispersibility, catalytic activity and toxicity. For a polymer, the molar mass is part of its identity. | R3, R5, R9 |
| **Stabilizer / metal molar ratio**<br/>`molar_ratio_capping_metal` | mol/mol | add | In the polyol process, the PVP/AgNO3 ratio decides between cubes, wires and multiply twinned particles; in Brust-Schiffrin, the thiol/gold ratio sets the size (more thiol, smaller particles). For a polymer, the ratio is expressed in repeat units, which must be specified. | R3, R9, R6 |
| **Order of addition (reducing agent into the hot salt, or the reverse)**<br/>`addition_order` |  | add | Adding the gold to boiling citrate (the so-called inverse method) instead of the citrate to the gold changes the pH seen by the gold at the moment of nucleation and, according to the studies using it, the size and polydispersity; likewise, in polyol, the order of addition of PVP and metal salt changes nucleation. The order is often implicit. | R4, R7 |
| **Addition mode (all at once, rapid, dropwise, syringe pump)**<br/>`addition_mode` |  | add | A rapid one-shot addition separates nucleation and growth and gives a narrow distribution; slow addition of the precursor (syringe pump in polyol) keeps the concentration low and favors anisotropic growth (wires, cubes). The mode is often qualitative ("rapidly"); a numerical flow rate is rare. | R5, R6 |
| **pH of the reduction medium**<br/>`ph` |  | react | The pH changes the speciation of gold (AuCl4⁻ reactive at acidic pH, less reactive hydroxylated complexes above pH 6–7), the reducing power of ascorbate and citrate, and the charge of the particles. In the citrate method, it is set by the amount of citrate and explains part of the effect of the citrate/gold ratio; in seeded growth, it is adjusted to avoid secondary nucleation. Rarely measured. | R8, R4, R7 |
| **Reduction temperature**<br/>`temperature` | °C | react | The temperature sets the reduction rate: the citrate method requires boiling (about 100 °C), the polyol process 140–200 °C, reduction with NaBH4 is often carried out at 0 °C or at room temperature. A few degrees less change the number of nuclei and the size. The measurement (in the liquid or hotplate set point) is rarely specified. | R1, R4, R6 |
| **Reaction duration after addition**<br/>`duration` | min | react | Reduction and growth continue after the color change; stopping too early leaves precursor, prolonged heating ripens or aggregates the particles and, in polyol, transforms multiply twinned nuclei. Articles sometimes give only the visual criterion ("until a wine-red color"), to be recorded as it stands. | R1, R6 |

### Recommended (13)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Glassware cleaning (aqua regia, piranha, rinsing)**<br/>`glassware_cleaning` |  | dissolve | Metallic or organic traces on the glassware act as heterogeneous seeds and change the size and polydispersity of gold and silver colloids; reference protocols wash with aqua regia and then ultrapure water. The batch-to-batch variability of the Turkevich method is partly attributed to these uncontrolled factors. Rarely described in articles. | R4, R10 |
| **Purity, supplier and lot of the reagents**<br/>`reagent_purity` | % | dissolve | Trace impurities change the shape: iodide or silver ions in the surfactant or traces of iron in ethylene glycol modify anisotropic growth; the PVP grade (molar mass) and the age of the ethylene glycol change the kinetics of the polyol process. The supplier is often given without the grade or the molar mass of the polymer. | R5, R6 |
| **Preparation of the reducing-agent solution (fresh, ice-cold, concentration, age)**<br/>`reducer_solution_preparation` |  | add | NaBH4 decomposes in water within a few minutes at room temperature; protocols require a fresh, ice-cold solution, otherwise the amount of active reducing agent is unknown. Ascorbate oxidizes in air, citrate in solution can be contaminated. This information is often present as an adjective ("freshly prepared, ice-cold") and must be recorded. | R3, R5 |
| **Phase-transfer agent (TOAB) and quantity**<br/>`phase_transfer_agent` |  | add | In the Brust-Schiffrin method, tetraoctylammonium bromide transfers AuCl4⁻ into toluene before reduction; its quantity and subsequent purification change the size and purity (it remains partly adsorbed). Not applicable to single-phase routes; essential for biphasic routes. | R3 |
| **Seeded growth: nature, quantity and age of the seeds**<br/>`seed_to_precursor_ratio` | mol/mol | add | In seeded growth, the precursor/seed ratio sets the final size and the age of the seed solution (minutes to hours) changes their reactivity; temperature, ratio and pH are adjusted to avoid secondary nucleation. Not applicable to one-step synthesis; essential in seeded growth. | R8, R5 |
| **Addition rate**<br/>`addition_rate` | mL/min | add | In the polyol process, the injection rate of the salt and stabilizer sets the instantaneous atom concentration and hence the growth mode; in seeded growth, it prevents secondary nucleation. Given only when a syringe pump is used. | R5, R8 |
| **Heating and preheating of the medium (ramp, preheating time of the polyol)**<br/>`heating_rate` | °C/min | heat | In the polyol process, the preheating time of the ethylene glycol before addition sets the amount of glycolaldehyde formed, hence the reducing power; the local temperature gradient and the heating mode (oil bath, hotplate, heating mantle) explain part of the variability of the citrate method. Almost never given. | R6, R4 |
| **Stirring speed**<br/>`stirring_speed` | rpm | react | The efficiency of mixing at the moment the reducing agent is added may or may not create local concentration gradients; it is cited among the causes of variability of the Turkevich method. In a biphasic system, stirring sets the exchange area between phases. Value often absent. | R4, R3 |
| **Atmosphere (air, N2, Ar) and exposure to light**<br/>`atmosphere` |  | react | Dissolved oxygen, together with chlorides, attacks twinned nuclei in the polyol process and changes the shape; metallic copper and nickel oxidize in air during synthesis and washing. Silver salts and colloids are photosensitive: working protected from light is sometimes required. Rarely specified when the reaction is run in air. | R5, R6 |
| **Stopping the reaction (air cooling, ice bath)**<br/>`cooling` |  | cool | Rapid cooling freezes size and shape, slow cooling prolongs growth and ripening; in polyol, quenching in a cold bath is used to stop anisotropic growth at a given stage. Often mentioned ("left to cool"), without a rate. | R6 |
| **Purification: centrifugation speed (or acceleration) and duration**<br/>`centrifuge_speed` | rpm | centrifuge | Centrifugation sorts by size and shape (it is in fact used to separate wires and particles in polyol) and removes excess stabilizer; too strong, it irreversibly aggregates poorly stabilized particles. Acceleration in g transfers better than speed in rpm, which depends on the rotor. | R6, R9 |
| **Solvent and number of washes**<br/>`wash_solvent` |  | wash | Washing removes the excess reducing agent and stabilizer (PVP, CTAB, TOAB), which change surface activity, toxicity and spectra; excessive washing destabilizes the colloid. For the polyol process, acetone or ethanol precipitate the PVP-coated particles. The number of washes is often missing. | R3, R6 |
| **Storage of the colloid (temperature, light, time before use)**<br/>`storage_conditions` |  | store | Silver and copper colloids oxidize and aggregate on storage, citrate-stabilized gold ones evolve slowly; storage at 4 °C in the dark and the age at the time of measurements govern the reported properties. Rarely given. | R7 |

## Results to record on the product

- Yield or conversion of the precursor, final concentration of the colloid `yield` (%)

<details>
<summary>What each source contributes (10)</summary>

- **R1**: Seminal article on the reduction of HAuCl4 by citrate in boiling water; study of nucleation and growth by electron microscopy.
- **R2**: Shows that the citrate/gold ratio governs the number of nuclei and hence the size of gold colloids; basis of the reducing agent/metal ratio parameter.
- **R3**: Biphasic water-toluene method (phase transfer, NaBH4, thiol) giving gold particles of 1–3 nm; source for the phase-transfer agent, the thiol/gold ratio and the solvent.
- **R4**: Maps the space of conditions for reduction by citrate and ascorbate (sizes from 9 to 120 nm); cited for the variability linked to temperature gradients and mixing efficiency.
- **R5**: Reference review on nucleation, growth and shape control of metal nanocrystals: precursor, reducing agent, stabilizer, kinetics, oxidative etching, impurities. Background of the grid.
- **R6**: Complete review of the polyol process by the team that created it: role of the reducing polyol, temperature, stabilizer, addition, oxygen and ions; source for the polyol-specific parameters.
- **R7**: Open-access review (CC BY) that explains the final size by the colloidal stability of the nuclei rather than by nucleation: justifies attention to pH, reducing agent and stabilizer.
- **R8**: Seeded growth up to 200 nm: temperature, precursor/seed ratio and pH are adjusted to prevent secondary nucleation. Source for seeded growth and pH.
- **R9**: Silver nanocubes by the polyol process (ethylene glycol, PVP); the PVP/AgNO3 molar ratio controls shape and size.
- **R10**: Systematic review of the reproducibility of the Turkevich method: few articles assess the reproducibility of the synthesis itself. Preprint not peer-reviewed; full author list not seen.

</details>
