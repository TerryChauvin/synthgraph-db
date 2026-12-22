<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/precipitation.md">Français</a> · <a href="../../../es/grids/methods/precipitation.md">Español</a></p>

# Precipitation (a single cation)

`precipitation` · [Back to method grids](README.md)

> A salt of a single metal turns into an insoluble solid when a base or another precipitating agent is added.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 12 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | J.-P. Jolivet, M. Henry, J. Livage (trad. E. Bescher), Metal Oxide Chemistry and Synthesis: From Solution to Solid State, John Wiley & Sons, 2000 (ISBN 978-0-471-97056-9). | reference book | [link](https://wiley-vch.de/en/areas-interest/natural-sciences/metal-oxide-chemistry-and-synthesis-978-0-471-97056-9) | not yet |
| R2 | E. Matijević, Preparation and properties of uniform size colloids, Chemistry of Materials 5(4), 412–426, 1993. | review | [link](https://www.osti.gov/scitech/biblio/6266306) | not yet |
| R3 | T. Sugimoto, Preparation of monodispersed colloidal particles, Advances in Colloid and Interface Science 28, 65–108, 1987. | review | [DOI](https://doi.org/10.1016/0001-8686(87)80009-x) | not yet |
| R4 | V. K. LaMer, R. H. Dinegar, Theory, production and mechanism of formation of monodispersed hydrosols, Journal of the American Chemical Society 72, 4847–4854, 1950. | seminal article | no link | not yet |
| R5 | C. B. Whitehead, S. Özkar, R. G. Finke, LaMer's 1950 model of particle formation: a review and critical analysis of its classical nucleation and fluctuation theory basis, of competing models and mechanisms for phase-changes and particle formation, and then of its application to silver halide, semiconductor, metal, and metal-oxide nanoparticles, Materials Advances 2(1), 186–235, 2021. | review | [DOI](https://doi.org/10.1039/d0ma00439a) | not yet |

## Explanation

Formation of a sparingly soluble solid (hydroxide, hydrous oxide, oxide, carbonate, oxalate, phosphate, sulfide) from a solution of a single metal cation, by creating supersaturation through addition of a precipitating agent, pH variation, slow generation of the precipitant in solution (urea hydrolysis, hot forced hydrolysis) or addition of an antisolvent. Size, shape and phase result from the competition between nucleation, growth, aggregation and ripening (LaMer model and its criticisms). The usual range runs from room temperature to about 100 °C, at atmospheric pressure, in an open vessel; the products are powders, often calcined afterwards to obtain the oxide.

**What the grid covers.** Included: direct or reverse precipitation by a base, carbonate, oxalate, phosphate or sulfide; homogeneous precipitation (urea, hexamethylenetetramine) and forced hydrolysis in an open vessel; antisolvent precipitation of a molecular or ionic solid. Excluded: several cations in the target phase (coprecipitation; a dopant of a few % stays here if the authors do not speak of coprecipitation, point to be decided), reduction to metal (chemical_reduction), hydrolysis-condensation of alkoxides with gel (sol_gel), heating in a closed autoclave above 100 °C (hydrothermal), growth on an immersed substrate (chemical_bath_deposition), reagent or solvent of biological origin (green_synthesis). The subsequent calcination belongs to the calcine action (thermal_treatment method) and its own grid.

**Usual steps**: `dissolve`, then `add`, then `adjust_ph`, then `stir`, then `age`, then `centrifuge`, then `filter`, then `wash`, then `dry`.

## Parameters

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Metal salt (nature, counter-ion, hydration)**<br/>`precursor_identity` |  | dissolve | The counter-ion (chloride, nitrate, sulfate, acetate) complexes the cation in solution to a greater or lesser extent and adsorbs onto or is incorporated into the precipitate: it changes the hydrolysis rate, the phase (akaganeite β-FeOOH in chloride medium versus goethite or hematite in nitrate medium) and the particle shape. The hydration state (FeCl3·6H2O versus anhydrous FeCl3) sets the actual amount of cation weighed. Articles often give the name of the salt without its hydration, which makes the molar concentration uncertain. | R1, R2 |
| **Metal cation concentration**<br/>`molar_concentration` | mol/L | dissolve | The cation concentration, together with that of the precipitant, sets the supersaturation reached on mixing: high supersaturation favors abundant nucleation and small particles, low supersaturation slow growth and larger or more regular crystals. Preparations of monodisperse colloids often work below 10⁻² mol/L, powder preparations between 0.1 and 1 mol/L. Articles often give a mass without the volume, or the reverse. | R2, R3, R4 |
| **Solvent (water, water-alcohol mixture, antisolvent)**<br/>`solvent` |  | dissolve | The dielectric constant and solvation of the solvent change the solubility of the precipitate, hence the supersaturation, as well as the hydrolysis rate and the particle surface charge: adding ethanol to water lowers solubility and often reduces size. For antisolvent precipitation, the nature and proportion of the antisolvent are the main parameter. The type of water (distilled, deionized, resistivity) is rarely specified although residual ions affect aggregation. | R1, R2 |
| **Precipitating agent (nature)**<br/>`precipitant_agent` |  | add | The precipitant decides which solid forms: a strong base (NaOH, KOH) gives a hydroxide or hydrous oxide; ammonia can complex the cation (Cu, Zn, Ni, Co) and redissolve part of the precipitate; a carbonate, oxalate or phosphate gives the corresponding salt, with a different thermal decomposition; urea or hexamethylenetetramine release the base slowly on heating (homogeneous precipitation) and give more uniform particles. The cation of the precipitant (Na⁺, K⁺, NH₄⁺) can remain in the solid if it is poorly washed. | R1, R2 |
| **Concentration of the precipitating-agent solution**<br/>`molar_concentration` | mol/L | add | The concentration of the precipitant controls the local supersaturation at the point of addition: a drop of 5 mol/L NaOH creates a much stronger supersaturation peak than a drop at 0.1 mol/L, hence local nucleation and smaller or aggregated particles. For urea, the initial concentration together with the temperature sets the rate of base release. It is often missing when the author writes "NaOH was added until pH 10". | R2, R3 |
| **Precipitant / cation molar ratio (for example OH/M)**<br/>`molar_ratio` | mol/mol | add | The precipitant-to-cation ratio tells whether precipitation is partial, stoichiometric or in excess: a base deficiency leaves basic salts (hydroxychlorides, hydroxynitrates) instead of the hydroxide, an excess can redissolve an amphoteric hydroxide (Zn, Al) as zincate or aluminate. It is the quantity that allows protocols written in different concentrations to be compared; it can be calculated if both quantities are given, which is not always the case. | R1 |
| **Order of addition (direct: precipitant into salt; reverse: salt into precipitant)**<br/>`addition_order` |  | add | In direct precipitation, the pH rises gradually and the solid passes through ranges where basic salts or intermediate phases form; in reverse precipitation, the cation arrives in an already basic medium, supersaturation remains high and the particles are smaller and more homogeneous. Two protocols with the same quantities but reverse order can give different phases. The order is often implicit in the sentence and must be read carefully. | R1, R3 |
| **Mode of addition (dropwise, all at once, syringe pump, burette)**<br/>`addition_mode` |  | add | Adding all at once produces a single burst of nucleation (separation of nucleation and growth in the LaMer sense); dropwise addition prolongs nucleation and generally broadens the size distribution, but limits local supersaturation. The mode of addition is the setting most often stated alone, without a numerical rate. | R4, R5, R3 |
| **Precipitation pH (set point or final)**<br/>`ph` |  | adjust_ph | The pH sets the speciation of the cation (hydroxo, oxo complexes), the solubility of the solid, the surface charge relative to the point of zero charge (hence aggregation) and often the phase obtained (for example Cu(OH)2 or CuO, goethite or ferrihydrite). It is necessary to know whether it is a maintained set point, the final pH or the initial pH, and at what temperature it was measured; articles often give it without saying whether the electrode was calibrated or when it was read. | R1, R2 |
| **Precipitation temperature**<br/>`temperature` | °C | add | Temperature changes the solubility, the rates of hydrolysis and condensation and the stable phase: at room temperature, many cations give amorphous hydroxides or oxyhydroxides, whereas above 60–80 °C in situ dehydration can give the oxide directly (ZnO, CuO). In homogeneous precipitation with urea, the temperature (often 80–95 °C) controls the rate of base release. "Room temperature" without a value is common and leaves a spread of 15 to 30 °C. | R1, R2 |
| **Aging (ripening) time of the precipitate in its mother liquor**<br/>`duration` | h | age | During aging, small particles dissolve to the benefit of large ones (Ostwald ripening), metastable phases (amorphous, ferrihydrite) transform by dissolution-reprecipitation and crystallinity increases. One hour or twenty-four hours of aging can give different sizes and phases. Articles often say "left to stand overnight", which must be recorded as such. | R3, R5 |
| **Drying temperature**<br/>`temperature` | °C | dry | Drying is not neutral for a hydroxide: Cu(OH)2 dehydrates to CuO from 60–80 °C, some oxyhydroxides lose their structural water around 100–150 °C, and rapid drying causes hard agglomeration. The mode (oven, vacuum, freeze-drying) and duration complete the information; the temperature is most often given, the mode least often. | R1 |

### Recommended (12)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Purity and supplier of the reagents**<br/>`reagent_purity` | % | dissolve | At low concentration, impurities (other cations, silicate from the glass, dust) act as heterogeneous seeds or growth inhibitors and modify the size distribution, as work on monodisperse colloids has shown by filtering solutions before precipitation. Hygroscopic salts (nitrates, iron chlorides) change titer on storage. Purity and supplier are often given as a block in the Materials section; they must be attached to each reagent. | R2, R3 |
| **Reaction volume (batch scale)**<br/>`volume` | mL | dissolve | With the concentration, the volume gives the amount of substance and the batch scale; and mixing time increases with volume, so that a protocol transferred from 50 mL to 1 L at the same addition rate does not give the same size distribution. It also allows a yield to be calculated. Articles that give masses and concentrations sometimes omit the total volume after addition of the precipitant. | R2 |
| **Precipitant addition rate**<br/>`addition_rate` | mL/min | add | The rate sets the speed at which supersaturation is generated and hence the ratio between nucleation and growth; at high rate and weak stirring, local pH gradients create particles of different sizes. It is quantified only when a syringe pump or a pump is used; "dropwise" remains qualitative (one drop is about 0.05 mL). | R3, R5 |
| **Stirring speed and mode during addition**<br/>`stirring_speed` | rpm | stir | Stirring controls micromixing at the point of addition: weak, it leaves zones of high supersaturation and heterogeneous nucleation in the reactor; strong, it homogenizes but can favor aggregation by collisions. The type of stirrer (magnetic bar, paddle) matters as much as the speed. Articles write "under vigorous stirring" without a value in more than half of cases. | R2, R3 |
| **Atmosphere above the solution**<br/>`atmosphere` |  | stir | For an oxidizable cation (Fe²⁺, Mn²⁺, Co²⁺), dissolved oxygen changes the oxidation state and hence the phase; for a basic hydroxide, CO2 from the air introduces carbonates. A nitrogen or argon purge is then an essential parameter; for an air-stable cation it is only recommended. Articles almost always omit it when working in air. | R1 |
| **Growth additive (surfactant, polymer, complexing agent) and its amount**<br/>`growth_modifier` |  | dissolve | A surfactant (CTAB, SDS), polymer (PVP, PEG) or complexing agent (citrate, EDTA) adsorbs onto certain faces or complexes the cation, slows growth, directs the shape and stabilizes against aggregation. When present, its nature and concentration become essential to reproduce the morphology. It is sometimes added without mass or concentration. | R2, R3 |
| **Ionic strength or background electrolyte**<br/>`ionic_strength` | mol/L | dissolve | Ionic strength screens the electrical double layer of particles: above about 0.1 mol/L of salt, electrostatic repulsion becomes weak and primary nanoparticles aggregate, which changes the apparent size and porosity of the powder. It often results from the counter-ions brought by the reagents, rarely from a deliberately added salt; it can be calculated if all quantities are given. | R2, R3 |
| **Aging temperature**<br/>`temperature` | °C | age | The rate of ripening and phase transformation increases strongly with temperature: aging at 60–90 °C accomplishes in a few hours what aging at room temperature does in several days. It is often identical to the precipitation temperature but must be confirmed, because many protocols let the mixture cool before standing. | R3 |
| **Solid separation method (centrifugation, filtration, decantation)**<br/>`separation_mode` |  | centrifuge | The separation method selects part of the population: gentle centrifugation or filtration on a given membrane loses the finest particles, which changes the mean size and yield. For centrifugation, the speed (or better the acceleration in g), duration and rotor are useful; for filtration, the filter cut-off. | R2 |
| **Washing solvent**<br/>`wash_solvent` |  | wash | Washing with water removes soluble salts (NaNO3, NaCl, NH4Cl) that would otherwise melt, decompose or dope the solid on calcination; a final wash with ethanol or acetone reduces hard agglomeration on drying by lowering capillary tension. The solvent is almost always given, the volume and number of washes less often. | R1 |
| **Washing end criterion (number of washes, neutral pH, conductivity, ion test)**<br/>`wash_endpoint` |  | wash | A fixed number of washes does not guarantee the same purity from one batch to another; a measured criterion (neutral pH of the filtrate, conductivity below a threshold, no silver nitrate precipitate for chlorides) does. Residual ions change crystallization on calcination and the specific surface area. Articles rarely give this criterion. | R1 |
| **Drying mode (air oven, vacuum, freeze-drying, open air)**<br/>`drying_mode` |  | dry | Freeze-drying or vacuum drying at low temperature limits capillary bridges between particles and keeps a high specific surface area, whereas drying in an air oven gives compact aggregates; in air, an oxidizable cation may also oxidize during drying. The mode is missing from nearly half of the drying steps in the v2 extractions. | R1 |

## Results to record on the product

- Yield (mass obtained or cation-based yield) `yield` (%)

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Reference book on the condensation and precipitation of cations in aqueous solution (speciation, hydrolysis, role of the counter-ion and pH, oxide and hydroxide phases, surface chemistry). Background of the grid for the precursor, precipitant, pH, temperature and washing. The table of contents was seen, not the text. A more recent edition by the same author exists from Oxford University Press (Metal Oxide Nanostructures Chemistry), not consulted.
- **R2**: Reference review on the preparation of uniform colloids by precipitation in homogeneous solution: role of concentration, counter-ion, impurities, ionic strength and homogeneous precipitation. The DOI did not appear on the pages consulted.
- **R3**: Classic review on size distribution control: nucleation-growth separation, inhibition of coagulation, growth modes, ripening (Gibbs-Thomson effect). Source for addition, stirring, aging and ionic strength.
- **R4**: Founding article of the model of burst nucleation followed by diffusion-controlled growth, the usual framework for relating supersaturation, addition mode and size distribution. Reference seen only through the reviews that analyze it; DOI not seen.
- **R5**: Open-access critical analysis of the LaMer model across 164 articles citing it, including metal oxides: shows that instantaneous nucleation and diffusion growth are rarely demonstrated, which justifies recording precisely the addition mode and aging rather than assuming a mechanism.

</details>
