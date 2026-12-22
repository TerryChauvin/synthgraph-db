<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/mechanochemical.md">Français</a> · <a href="../../../es/grids/methods/mechanochemical.md">Español</a></p>

# Mechanochemistry (reactive milling, mechanosynthesis, liquid-assisted grinding)

`mechanochemical` · [Back to method grids](README.md)

> The impacts in a mill make the powders react, with little or no solvent.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 7 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Baláž P., Achimovičová M., Baláž M., Billik P., Cherkezova-Zheleva Z., Criado J. M., Delogu F., Dutková E., Gaffet E., Gotor F. J., Kumar R., Mitov I., Rojac T., Senna M., Streletskii A., Wieczorek-Ciurowa K., Hallmarks of mechanochemistry: from nanoparticles to technology, Chemical Society Reviews 42 (2013) 7571–7637. | review | [DOI](https://doi.org/10.1039/c3cs35468g) | not yet |
| R2 | Suryanarayana C., Mechanical alloying and milling, Progress in Materials Science 46 (2001) 1–184. | review | [DOI](https://doi.org/10.1016/S0079-6425(99)00010-9) | not yet |
| R3 | Burmeister C. F., Kwade A., Process engineering with planetary ball mills, Chemical Society Reviews 42 (2013) 7660–7667. | review | [DOI](https://doi.org/10.1039/c3cs35455e) | not yet |
| R4 | James S. L., Adams C. J., Bolm C., Braga D., Collier P., Friščić T., Grepioni F., Harris K. D. M., Hyett G., Jones W., Krebs A., Mack J., Maini L., Orpen A. G., Parkin I. P., Shearouse W. C., Steed J. W., Waddell D. C., Mechanochemistry: opportunities for new and cleaner synthesis, Chemical Society Reviews 41 (2012) 413–447. | review | [DOI](https://doi.org/10.1039/C1CS15171A) | not yet |
| R5 | Friščić T., Childs S. L., Rizvi S. A. A., Jones W., The role of solvent in mechanochemical and sonochemical cocrystal formation: a solubility-based approach for predicting cocrystallisation outcome, CrystEngComm 11 (2009) 418–426. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/B815174A) | not yet |
| R6 | Friščić T., New opportunities for materials synthesis using mechanochemistry, Journal of Materials Chemistry 20 (2010) 7599–7605. | review | [DOI](https://doi.org/10.1039/c0jm00872a) | not yet |

## Explanation

The mechanical energy of impact and shear in a mill (planetary, vibratory, attritor) or in a mortar fractures grains, creates defects and fresh surfaces and brings the reactants into intimate contact, which triggers a chemical reaction near room temperature (mechanosynthesis of oxides, sulfides, alloys, MOFs, cocrystals) or makes the mixture much more reactive for a subsequent anneal (mechanical activation). Milling can be dry, assisted by a small amount of liquid (LAG) or by ions and liquid (ILAG). The products are nanocrystalline or amorphous powders, often with a crystalline core and a disordered surface.

**What the grid covers.** Included: reactive milling, mechanosynthesis, mechanical alloying, mechanical activation before annealing, liquid-assisted grinding, metathesis syntheses in a salt matrix. Excluded or to be combined: a simple mixing of powders without reaction falls under physical_mixing (or under the mixing of a solid_state_reaction); size-reduction milling of an already formed product is a `ball_mill` step of another route; annealing after milling is described with thermal_treatment; exfoliation by milling falls under exfoliation.

**Usual steps**: `dry`, then `mix`, then `ball_mill`, then `grind`, then `collect`, then `wash`, then `calcine`.

## Parameters

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Solid reactants (nature, hydration state, polymorph) and stoichiometry**<br/>`precursor_identity` |  | mix | Mechanochemical reactions depend on the hardness, brittleness and reactivity of the reactants: a hydrate brings water that acts as a milling liquid, a hard oxide is activated less than a soft salt. Baláž et al. emphasize the role of the defects created in each reactant. The exact nature, including hydration state, and the quantities are indispensable. | R1, R4 |
| **Mill type and model (planetary, vibratory or mixer mill, attritor, manual or automatic mortar)**<br/>`mill_type` |  | ball_mill | The energy transferred by impact and its mode (impact or friction) differ greatly from one mill to another: a vibratory mill at 30 Hz and a planetary mill at 400 rpm are not interchangeable, and a milling time is meaningful only for a given device. Burmeister and Kwade show that the energy transferred depends on the geometry of the planetary mill. The exact model is often given; the type alone is not enough. | R3, R2 |
| **Rotation speed (rpm) or oscillation frequency (Hz)**<br/>`milling_speed` | rpm | ball_mill | Impact energy increases sharply with speed; beyond a critical speed, the balls stay stuck to the wall and efficiency drops. Speed also sets the heating of the jar. For a planetary mill, the ratio between the speed of the sun disc and that of the jars also matters. A frequently given parameter, sometimes without a clear unit (rpm of the disc or of the jars). | R3, R2 |
| **Effective milling time (excluding pauses) and total time**<br/>`duration` | h | ball_mill | The degree of conversion, amorphization and crystallite size evolve with milling time; beyond an optimum, contamination increases and some metastable phases decompose. Cycled protocols (for example 15 min of milling, 15 min of pause) should distinguish effective time from total time, which articles rarely do. | R2, R1 |
| **Ball-to-powder mass ratio (BPR)**<br/>`mass_ratio` | g/g | ball_mill | The ball-to-powder ratio sets the energy received per gram of powder: Suryanarayana reports widely scattered values from one laboratory to another, 10:1 being common in planetary mills; at a high ratio, the reaction is faster but so is contamination. It is given in less than half of the articles in actual practice (2 stated out of 12 `ball_mill` steps in the v2 audit). | R2, R3 |
| **Jar and ball material, ball diameter and number, jar volume**<br/>`milling_media` |  | ball_mill | The density of the ball material (steel, zirconia, tungsten carbide, agate) and the ball diameter set the energy of each impact; their number sets the impact frequency. The material also determines contamination: iron with steel, zirconium with zirconia, silicon with agate. These data are often incomplete (material given, diameter and number omitted). | R3, R2, R1 |
| **Atmosphere in the jar (air, argon in a glovebox, sealed jar)**<br/>`atmosphere` |  | ball_mill | The fresh surfaces created by milling are highly reactive: in air, metals oxidize and sulfides or hydrides degrade; moisture in the air hydrates some products. Suryanarayana describes atmospheric contamination as a major cause of discrepancies in mechanosynthesis. Whether the jar was loaded in a glovebox must be specified. | R2, R1 |
| **Liquid-assisted grinding: nature of the liquid and ratio η (µL of liquid per mg of solid)**<br/>`lag_liquid_ratio` | µL/mg | ball_mill | A small amount of liquid (η ≈ 0,1–1 µL/mg) strongly accelerates reactions and can change the product (polymorph, solvate, MOF topology); Friščić et al. defined η to make these conditions comparable and show the role of reactant solubility in the liquid. Above a few µL/mg, one moves into a slurry. The liquid and its volume are often given in drops. | R5, R4, R6 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Jar filling fraction (balls + powder / jar volume)**<br/>`jar_fill_fraction` | % | ball_mill | A jar that is too full limits the travel of the balls, one that is too empty wastes impacts against the wall; Burmeister and Kwade identify the filling fraction among the main parameters of planetary milling (often one third of the volume). It is deduced from the jar volume, the number of balls and the powder mass, which must therefore be given. | R3 |
| **Process control agent (stearic acid, ethanol, hexane) and amount**<br/>`process_control_agent` | wt% | ball_mill | For ductile powders (metals), a control agent limits cold welding between grains and onto the balls; its amount sets the fracture–welding balance, but it can introduce carbon or oxygen into the product. Suryanarayana describes it as a parameter in its own right. | R2 |
| **Milling program (cycle duration, pauses, reversal of rotation direction)**<br/>`milling_cycle` | min | ball_mill | Pauses limit the heating of the jar, which heats up markedly in continuous milling and can alter the reaction (dehydration, decomposition, recrystallization); reversing the direction homogenizes. The exact program is needed to reproduce the thermal history of the powder. | R3, R1 |
| **Jar temperature or cooling (cryomilling)**<br/>`temperature` | °C | ball_mill | The average jar temperature and the hot spots at ball contacts influence the kinetics and phase stability; cryomilling with liquid nitrogen favors amorphization and limits welding. Baláž et al. discuss these thermal effects. Rarely measured. | R1, R2 |
| **Powder mass per jar**<br/>`mass` | g | ball_mill | With the ball-to-powder ratio and the jar volume, the powder mass makes it possible to reconstruct the filling and the energy per gram; it also conditions scale-up. Often missing when only the BPR is given. | R3 |
| **Washing after milling (removal of a salt matrix or a by-product): solvent and number of washes**<br/>`wash_solvent` |  | wash | In metathesis syntheses (for example MCl2 + Na2S → MS + 2 NaCl), the salt formed separates the nanoparticles and must then be dissolved; the solvent and number of washes set the purity and can oxidize or agglomerate the product. For MOFs, washing removes unreacted ligand. | R1, R4 |
| **Contamination from ball and jar wear (measured Fe, Zr, W, Si)**<br/>`milling_contamination` | wt% | collect | Wear introduces impurities that can reach several percent after long millings in steel; they alter magnetic, catalytic or electrochemical properties. Burmeister and Kwade, and Baláž et al., treat it as a result to be measured; it is rarely quantified. | R3, R1, R2 |

## Results to record on the product

- Recovered mass and yield (losses from sticking to the walls) `yield` (%)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: In-depth review (822 references): mechanical activation, defects, phase transformations, nanoparticles with crystalline core and disordered surface, contamination, industrial aspects.
- **R2**: Reference monograph on mechanical alloying: mill types, process variables (speed, duration, BPR, medium, atmosphere, control agent, temperature), contamination. DOI taken from the bibliography of Do and Friščić (ACS Cent. Sci. 2017).
- **R3**: Process parameters of a planetary mill: ball properties, filling fraction, speed, energy transfer (DEM simulations), wear and contamination.
- **R4**: Critical review covering alloys, oxides, MOFs, cocrystals and organic synthesis by milling, definition of liquid-assisted grinding (LAG).
- **R5**: Introduces the parameter η (liquid volume per mass of solid) to describe liquid-assisted grinding and relates the outcome of the reaction to the solubility of the reactants. DOI taken from the bibliography of Do and Friščić (ACS Cent. Sci. 2017).
- **R6**: Presents liquid-assisted grinding (LAG) and ion- and liquid-assisted grinding (ILAG) for organic and metal–organic materials.

</details>
