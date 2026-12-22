<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/solution_film_deposition.md">Français</a> · <a href="../../../es/grids/methods/solution_film_deposition.md">Español</a></p>

# Solution-based film deposition (spin coating, dip coating, doctor blade, drop casting, ink spraying)

`solution_film_deposition` · [Back to method grids](README.md)

> An ink is spread on a substrate (spin coating, dip coating, doctor blade, drop casting), then dried.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 14 essential, 14 recommended |
| **Sources** | 13, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Brinker C. J., Frye G. C., Hurd A. J., Ashley C. S., Fundamentals of sol-gel dip coating, Thin Solid Films 201(1), 97-108, 1991. | seminal article | [DOI](https://doi.org/10.1016/0040-6090(91)90158-T) | not yet |
| R2 | Brinker C. J., Dip Coating, chapitre 10 d'un ouvrage collectif sur le dépôt de films en solution, Springer, 2013. | review | [link](https://brinkerlab.unm.edu/assets/publications/2013-publications/dip-coating-brinkerdipcoating2013.pdf) | not yet |
| R3 | Emslie A. G., Bonner F. T., Peck L. G., Flow of a viscous liquid on a rotating disk, Journal of Applied Physics 29, 858-862, 1958. | seminal article | no link | not yet |
| R4 | Meyerhofer D., Characteristics of resist films produced by spinning, Journal of Applied Physics 49, 3993, 1978. | seminal article | [DOI](https://doi.org/10.1063/1.325357) | not yet |
| R5 | Bornside D. E., Macosko C. W., Scriven L. E., Spin coating: one-dimensional model, Journal of Applied Physics 66, 5185, 1989. | article on the effect of a parameter | [DOI](https://doi.org/10.1063/1.343754) | not yet |
| R6 | Tyona M. D., A theoritical study on spin coating technique, Advances in Materials Research 2(4), 195-208, 2013. | review | [DOI](https://doi.org/10.12989/amr.2013.2.4.195) | not yet |
| R7 | Faustini M., Louis B., Albouy P. A., Kuemmel M., Grosso D., Preparation of sol-gel films by dip-coating in extreme conditions, Journal of Physical Chemistry C 114(17), 7637-7645, 2010. | article on the effect of a parameter | no link | not yet |
| R8 | Bottein T., Loizillon J., Grosso D., Full investigation of angle dependence in dip-coating sol-gel films, Journal of Physical Chemistry B 121(25), 6220-6225, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acs.jpcb.7b04122) | not yet |
| R9 | Yada T., et al., Formation of a positive photoresist thin film by spin coating: influence of atmospheric humidity, Japanese Journal of Applied Physics 36(11R), 7041, 1997. | article on the effect of a parameter | [DOI](https://doi.org/10.1143/JJAP.36.7041) | not yet |
| R10 | Butt M. A., Thin-film coating methods: a successful marriage of high-quality and cost-effectiveness - a brief exploration, Coatings 12(8), 1115, 2022. | review | [DOI](https://doi.org/10.3390/coatings12081115) | not yet |
| R11 | Perednis D., Gauckler L. J., Thin film deposition using spray pyrolysis, Journal of Electroceramics 14, 2005. | review | no link | not yet |
| R12 | Mattox D. M., Handbook of Physical Vapor Deposition (PVD) Processing, 2nd edition, William Andrew (Elsevier), 2010. | reference book | [DOI](https://doi.org/10.1016/C2009-0-18800-1) | not yet |
| R13 | Yimsiri P., Mackley M. R., Spin and dip coating of light-emitting polymer solutions: matching experiment with modelling, Chemical Engineering Science, 2006. | article on the effect of a parameter | [link](https://www.sciencedirect.com/science/article/abs/pii/S0009250905009619) | not yet |

## Explanation

A solution, sol or suspension (ink) is spread on a substrate by spin coating, dip-withdrawal, blade coating, drop casting, spraying or printing; the liquid film thins by flow and solvent evaporation, then solidifies (drying, gelation, crystallization) and is generally consolidated by annealing. The final thickness results from a balance between viscous, centrifugal or gravity forces, capillarity and evaporation: it depends on the viscosity and concentration of the ink as much as on the instrument settings. Films range from a few nanometers to a few tens of micrometers (coated electrodes).

**What the grid covers.** Included: spin coating (static or dynamic, with antisolvent drip), dip coating, doctor blade or bar coating, drop casting on an electrode, spraying of an ink onto a substrate at moderate temperature without droplet decomposition, screen and inkjet printing, as well as ink preparation and the subsequent drying and annealing. The specific action (spin_coat, dip_coat, coat, drop_cast, spray) indicates which variant is used. Excluded: spraying of a precursor solution onto a hot substrate with pyrolytic decomposition (spray_pyrolysis); growth by chemical bath on an immersed substrate (chemical_bath_deposition); electrodeposition (electrochemical_synthesis); layer-by-layer assembly by alternate adsorption (self_assembly). The synthesis of the sol itself belongs to sol_gel; preparing an electrode solely for measurement belongs to device_fabrication, but the same grid applies.

**Usual steps**: `dissolve`, then `disperse`, then `mix`, then `filter`, then `wash`, then `spin_coat`, then `dip_coat`, then `coat`, then `drop_cast`, then `spray`, then `dry`, then `anneal`.

## Parameters

### Essential (14)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Concentration of the solution or ink (solids content)**<br/>`concentration` | mol/L, mg/mL or wt% | dissolve | All thickness laws (Meyerhofer in spin coating, Landau-Levich in dip coating) involve the fraction of solid remaining once the solvent has evaporated: at identical settings, the final thickness increases roughly in proportion to concentration. Concentration also changes viscosity, nucleation on drying and film continuity. It is often given for the stock solution and not for the ink actually deposited after dilution. | R4, R1, R13 |
| **Ink solvent or solvent mixture**<br/>`solvent` |  | dissolve | Solvent volatility sets the evaporation rate, which dominates the last stage of spin coating and controls thickness together with rotation speed; surface tension and wettability set spreading and dewetting. The solvent also influences crystallization on drying (morphology of perovskite films, organization of mesostructured films). A mixture must be given with its proportions. | R5, R4, R13 |
| **Ink composition: active material / binder / conductive additive ratio, ionomer**<br/>`mass_ratio` | mass ratio | mix | For coated or drop-cast electrodes, the proportion of binder (PVDF, Nafion, ethylcellulose) and conductive additive sets the adhesion, porosity and conductivity of the film, and hence the performance reported per mass of active material. The ink solvent and the ultrasonic dispersion time complete the recipe. These ratios are sometimes given only as masses, without solvent volume. | none |
| **Substrate: nature, size, surface condition**<br/>`substrate` |  | spin_coat | The wettability and surface energy of the substrate set the spreading and dewetting of the liquid film; its size and shape set uniformity (edge effect in spin coating, bead in dip coating). For an electrode, the nature of the support (glassy carbon, FTO, nickel foam, carbon paper) changes the measured response. | R10, R12 |
| **Substrate cleaning and activation (solvents, UV-ozone, plasma, polishing)**<br/>`substrate_cleaning` |  | wash | Solvent cleaning followed by UV-ozone or plasma treatment makes the surface hydrophilic and allows a continuous film; without it, aqueous inks dewet. For glassy carbon electrodes, alumina polishing sets the surface condition. Mattox's handbook recalls that the actual surface and its contamination govern the adhesion of any deposit. | R12 |
| **Deposited volume (drop, dispensed volume)**<br/>`volume` | µL | drop_cast | In drop casting, volume and concentration directly set the mass deposited on the electrode, which is then used to normalize currents and capacities; in spin coating, the dispensed volume has little effect on final thickness but must cover the substrate. It is stated in 4 of the 5 drop-casting steps of the v2 extractions. | none |
| **Areal loading of deposited material**<br/>`areal_density` | mg/cm² | drop_cast | The loading per unit area sets the thickness of deposited electrodes and the transport limitations: electrochemical performance per gram often drops as loading increases. It is the quantity that allows two electrodes to be compared; it is calculated from the volume, concentration and area, which the article must give. | none |
| **Rotation speed (spin coating), for each stage**<br/>`spin_speed` | rpm | spin_coat | In spin coating, the final thickness decreases roughly as the inverse square root of the angular velocity (models of Emslie-Bonner-Peck and then Meyerhofer with evaporation); 1000 to 6000 rpm are usual. Two-stage programs (slow spreading then fast thinning) must be given stage by stage. The speed is not stated in any of the spin coating steps of the v2 extractions, which makes it a gap to watch. | R3, R4, R6 |
| **Withdrawal speed (dip coating) or blade travel speed**<br/>`deposition_rate` | mm/min or mm/s | dip_coat | In dip coating, two regimes exist: at high speed, the draining regime where thickness increases as speed to the power 2/3 (Landau-Levich); at very low speed, the capillary regime dominated by evaporation where thickness decreases as speed increases, hence a minimum thickness between the two. The same solution therefore gives very thin or very thick films depending on speed. For the doctor blade, the travel speed plays a similar role. | R7, R2, R1 |
| **Doctor blade gap or coating bar number**<br/>`blade_gap` | µm | coat | The gap sets the wet film thickness (about half the gap for a Newtonian ink) and, with the solids content, the dry thickness and areal loading of an electrode. The doctor blade suits large areas and viscous inks. The 3 coating steps of the v2 extractions give no thickness, which makes this value a priority. | R10 |
| **Substrate temperature during spraying or coating**<br/>`temperature` | °C | spray | In ink spraying, the substrate temperature sets the drying rate of the droplets on impact: too cold, the drops coalesce and leave drying rings; too hot, they dry in flight and give a powdery deposit. The plate temperature is also a parameter of doctor blade coating (controlled crystallization). It must be distinguished from the temperature of a pyrolysis, which belongs to spray_pyrolysis. | R11, R10 |
| **Relative humidity during deposition**<br/>`humidity` | % | spin_coat | Ambient humidity changes evaporation and, for resins and sols, the chemistry of the forming film: resin films spun at high humidity are first thinner and then thicker than those formed at low humidity. For silica sols mesostructured by evaporation-induced self-assembly and for perovskites, it sets the organization or degradation of the film. It is rarely stated, which explains part of the non-reproducibility. | R9, R2 |
| **Number of successively deposited layers**<br/>`repetitions` | layers | spin_coat | Thick or dense films are obtained by successive depositions with intermediate drying or annealing; the number of layers sets the total thickness and the presence of internal interfaces. The repeated sequence (deposition, drying, annealing) must be given, not only the number. | R1, R6 |
| **Final annealing temperature**<br/>`temperature` | °C | anneal | Annealing removes organic residues, densifies and crystallizes the film; its temperature sets the phase, grain size and porosity, and the difference in expansion with the substrate limits the usable temperature (glass, FTO, polymer). It must be given with duration, ramp and atmosphere. | R1, R2 |

### Recommended (14)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Ink or sol viscosity**<br/>`ink_viscosity` | mPa·s | dissolve | Viscosity is the central fluid parameter of the Emslie-Bonner-Peck and Landau-Levich models: thickness increases with it in spin coating as in dip coating. For an aging sol, it changes over time between preparation and deposition. It is almost never measured in articles, although it would allow a recipe to be transferred to another concentration. | R3, R1, R6 |
| **Ink filtration (filter pore size)**<br/>`dimension` | µm | filter | Filtration (often 0.2 to 0.45 µm, PTFE) removes aggregates and dust that create comets and holes in spin-coated films. Its presence or absence changes the defect density, hence electrical measurements over large areas. | R6 |
| **Spin time for each stage**<br/>`duration` | s | spin_coat | A longer spin time thins the film until evaporation freezes its viscosity; beyond that, the thickness no longer changes. Duration matters mainly for low-volatility solvents (NMP, DMSO), where the film remains liquid for a long time. | R6, R5 |
| **Spin coater acceleration**<br/>`spin_acceleration` | rpm/s | spin_coat | Acceleration controls the initial spreading phase (spin-up): a slow ramp lets the solvent evaporate before thinning and gives thicker films, with more radial striations. It is rarely given but explains differences between laboratories at equal speed. | R5, R6 |
| **Ink deposition mode (static or dynamic) and antisolvent drip (timing, volume)**<br/>`addition_mode` |  | spin_coat | Depositing on a stationary or rotating substrate changes spreading and uniformity; for perovskite films, the timing and volume of the antisolvent drip during rotation trigger nucleation and set the morphology. These details, often hidden in the supplement, are decisive for reproducing an active layer. | none |
| **Immersion time before withdrawal**<br/>`duration` | s | dip_coat | Immersion time matters when species adsorb onto or react with the substrate (reactive sols, seed layers); it has no effect on an inert sol. It is missing from both dip-coating steps of the v2 extractions. | R1 |
| **Substrate withdrawal angle (dip coating)**<br/>`withdrawal_angle` | ° | dip_coat | Near-horizontal withdrawal widens the range of accessible thicknesses and removes evaporation-related disturbances; the Landau-Levich model modified by Tallmadge is valid only in an intermediate speed regime. The angle is implicitly 90° when not given. | R8 |
| **Nozzle-substrate distance (spraying)**<br/>`distance` | cm | spray | The nozzle distance sets the spot size, the time of flight and the evaporation of droplets before impact, hence film uniformity and roughness. It is often omitted, like the liquid flow rate. | R11 |
| **Sprayed liquid flow rate**<br/>`addition_rate` | mL/min | spray | The solution flow rate, with the carrier gas flow, sets droplet size and deposition rate; too high a flow wets the substrate and causes runs. It combines with the number of passes to give the deposited loading. | R11 |
| **Spray carrier gas: nature, pressure or flow rate**<br/>`gas_flow` | L/min or bar | spray | In pneumatic atomization, gas pressure or flow sets droplet size and velocity; an airbrush at 1 bar and an ultrasonic atomizer do not produce the same deposit with the same ink. | R11 |
| **Drying temperature between layers or after deposition**<br/>`temperature` | °C | dry | Drying (hot plate, oven) removes the solvent and starts sol condensation; capillary pressure during drying compacts the network and sets porosity, and too fast a drying cracks thick films. It must be given with its duration. | R1, R2 |
| **Annealing ramp rate**<br/>`heating_rate` | °C/min | anneal | Too fast a ramp makes the organics outgas abruptly and cracks or delaminates thick sol-gel films; a slow ramp lets the network consolidate. It is rarely given for films. | R2 |
| **Annealing atmosphere (air, N2, Ar, glovebox)**<br/>`atmosphere` |  | anneal | The atmosphere determines the oxidation of organics and cations, the oxygen stoichiometry and, for sensitive films (perovskites, conducting polymers), degradation by moisture and oxygen. It complements the annealing temperature. | R1 |
| **Thickness of the film obtained and measurement method**<br/>`thickness` | nm or µm | anneal | The measured thickness (profilometer, ellipsometry, cross-section SEM) is the direct check of the recipe and serves to calculate conductivity, absorption coefficient and loading; it is often missing when the film is only a measurement support. | R6 |

<details>
<summary>What each source contributes (13)</summary>

- **R1**: Reference article on sol-gel dip coating: simultaneous gravitational draining and evaporation, drying line, dependence of porosity and refractive index on precursor size, on the relative rates of condensation and evaporation, on capillary pressure and withdrawal speed; difference from spin coating (forced evaporation, less aging time).
- **R2**: Review chapter: chemistry of precursor solutions, draining (Landau-Levich) and capillary regimes, minimum thickness as a function of withdrawal speed, evaporation-induced self-assembly. The exact title of the book was not seen on the page consulted: to be completed.
- **R3**: First model of the thinning of a Newtonian liquid on a rotating disk (balance of centrifugal and viscous forces), basis of the spin coating thickness laws. DOI not displayed on the pages consulted.
- **R4**: Introduces solvent evaporation into the spin coating model and quantifies the dependence of thickness on rotation speed, viscosity and concentration.
- **R5**: Model accounting for variations of concentration, viscosity and diffusivity across the film thickness; shows the transition from flow thinning to evaporation thinning and the formation of a concentrated skin at the surface.
- **R6**: Open-access pedagogical review of the spin coating stages (deposition, acceleration, thinning, evaporation), the variables (speed, duration, acceleration, air flow, evaporation) and the defects (comets, striations, edge effects).
- **R7**: Establishes the capillary regime at very low withdrawal speed and the combination of the capillary and draining regimes, which makes it possible to cover a wide range of thicknesses with a single solution. Reference found in the chapters consulted; DOI not displayed.
- **R8**: Studies the effect of withdrawal angle (90° to 1°) and speed on thickness and homogeneity; the Landau-Levich model as modified by Tallmadge holds only for intermediate speeds.
- **R9**: Shows that ambient humidity changes the thickness of spin-coated films (thinner at the start at high humidity, thicker later because of weaker outflow).
- **R10**: Comparative review of solution deposition methods (dip, spin, roll, spray, doctor blade): variables that set the thickness (speed, angle, concentration, viscosity), size limits of spin coating, use of the doctor blade for large areas and viscous inks.
- **R11**: Review of spray deposition: role of substrate temperature, solution flow rate, nozzle-to-substrate distance and carrier gas in droplet drying and morphology. It deals with pyrolysis, but the effects described for droplet transport and impact apply to ink spraying; DOI and pages not displayed.
- **R12**: Chapters on real substrate surfaces, their modification, cleaning and adhesion, which apply to any film deposition; no equivalent reference specific to solution deposition was found in this search.
- **R13**: Measures the thickness of spin-coated films as a function of spin speed, solvent evaporation rate and polymer concentration, and compares it with models; speed and evaporation are the two dominant parameters.

</details>
