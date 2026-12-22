<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/impregnation.md">Français</a> · <a href="../../../es/grids/methods/impregnation.md">Español</a></p>

# Impregnation and deposition-precipitation on a support (supported catalysts)

`impregnation` · [Back to method grids](README.md)

> A porous support takes up a metal solution, then is dried and treated to anchor the active phase.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 17 essential, 8 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115(14), 6687-6718, 2015. | review | [DOI](https://doi.org/10.1021/cr500486u) | not yet |
| R2 | de Jong K. P. (éd.), Synthesis of Solid Catalysts, Wiley-VCH, 2009. | reference book | [DOI](https://doi.org/10.1002/9783527626854) | not yet |
| R3 | Jiao L., Regalbuto J. R., The synthesis of highly dispersed noble and base metals on silica via strong electrostatic adsorption: I. Amorphous silica, Journal of Catalysis 260(2), 329-341, 2008. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.jcat.2008.09.022) | not yet |
| R4 | Zhu X., Cho H.-R., Pasupong M., Regalbuto J. R., Charge-enhanced dry impregnation: a simple way to improve the preparation of supported metal catalysts, ACS Catalysis 3, 625-630, 2013. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/cs3008347) | not yet |
| R5 | van Dillen A. J., Terörde R. J. A. M., Lensveld D. J., Geus J. W., de Jong K. P., Synthesis of supported catalysts by impregnation and drying using aqueous chelated metal complexes, Journal of Catalysis 216, 2003. | review | [link](https://www.sciencedirect.com/science/article/abs/pii/S0021951702001306) | not yet |
| R6 | Regalbuto J. R., The many applications of electrostatic adsorption for the preparation of supported metal nanoparticles, Chemical Reviews, 2026. | review | [DOI](https://doi.org/10.1021/acs.chemrev.5c01067) | not yet |

## Explanation

A metal precursor solution is brought into contact with a porous support (alumina, silica, titania, carbon, zeolite, oxides): either at a volume equal to the pore volume (incipient wetness impregnation, or dry impregnation), or in excess solution (wet impregnation; strong electrostatic adsorption when the pH is set relative to the point of zero charge), or with controlled precipitation on the support surface by gradually raising the pH (deposition-precipitation, for example by urea hydrolysis at 80 °C). The solid is then dried, calcined and often reduced under hydrogen. Dispersion, particle size and distribution within the grain depend on the precursor-support interaction and on redistribution during drying.

**What the grid covers.** Included: incipient wetness impregnation, wet impregnation, co-impregnation and successive impregnation, strong electrostatic adsorption (SEA) and charge-enhanced dry impregnation (CEDI), deposition-precipitation with sodium hydroxide or urea, impregnation with chelated complexes, as well as the drying, calcination and reduction that form the active phase. Excluded: ion exchange in a zeolite or clay, where the precursor replaces charge-compensating cations and the excess is washed away (ion_exchange); coprecipitation of support and active phase together (coprecipitation); deposition of preformed particles (colloids) on a support, to be described in the colloid synthesis route with a mix step; ALD on powder (atomic_layer_deposition); impregnation of a template with a precursor to form a replica material (templating).

**Usual steps**: `dry`, then `dissolve`, then `adjust_ph`, then `impregnate`, then `age`, then `filter`, then `wash`, then `calcine`, then `reduce`, then `collect`.

## Parameters

### Essential (17)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Support: nature, supplier, specific surface area, form (powder, extrudate, beads), particle size**<br/>`substrate` |  | impregnate | The specific surface area, surface chemistry (hydroxyl density, point of zero charge: about 8 for alumina, 6 for titania, 2 to 4 for silica), porosity and shape of the support set the interaction with the precursor and the metal dispersion; in a millimeter-sized support grain, pore diffusion creates egg-shell or uniform profiles. A generic name ('γ-Al2O3') without supplier or surface area is not enough to reproduce. | R1, R2 |
| **Pore volume of the support (measured, or volume of water absorbed at incipient wetness)**<br/>`support_pore_volume` | mL/g | impregnate | In incipient wetness impregnation, the solution volume equals the pore volume of the support, and the solution concentration is calculated to reach the target loading: without the pore volume, neither the concentration nor the loading can be recalculated. It is often measured by water absorption until surface moisture appears, and rarely reported. | R1, R2 |
| **Metal precursor: salt or complex (nitrate, chloride, ammine, acetylacetonate, chelate), purity**<br/>`precursor_identity` |  | dissolve | The charge of the complex (anionic such as [PtCl6]2- or cationic such as [Pt(NH3)4]2+) decides whether it adsorbs on a protonated or deprotonated surface; the ligands set decomposition on calcination and sometimes leave residues (chlorides that poison or sinter gold). Chelated complexes (citrate, EDTA) increase viscosity on drying and limit redistribution, which improves uniformity and dispersion. | R3, R5, R1 |
| **Nominal metal loading (metal mass / catalyst or support mass)**<br/>`mass_ratio` | wt% | impregnate | The loading sets, together with the support surface area, the particle density and size after heat treatment; beyond the adsorption capacity of the support, excess precursor precipitates on drying as large particles. State whether the percentage is relative to the support or to the final catalyst, which articles often leave ambiguous. | R1, R3 |
| **Concentration of the impregnation solution**<br/>`molar_concentration` | mol/L | impregnate | At incipient wetness, the concentration is dictated by the target loading and the pore volume; in wet impregnation and electrostatic adsorption, it sets the amount adsorbed according to the adsorption isotherm and the ionic strength, which itself screens the electrostatic interaction. Too high a concentration reduces adsorption and favors precipitation on drying. | R1, R3 |
| **Solution volume / pore volume ratio (dry or wet impregnation), or liquid/solid ratio**<br/>`pore_volume_ratio` | dimensionless | impregnate | This ratio distinguishes incipient wetness impregnation (ratio 1) from excess wet impregnation; in the latter case, the support surface per volume of solution (often expressed in m2/L) sets the final pH and the amount adsorbed. Articles often write 'impregnated' without saying which of the two methods is used. | R1, R3, R4 |
| **Initial and final pH of the suspension, relative to the point of zero charge of the support**<br/>`ph` | dimensionless | adjust_ph | Below the point of zero charge the surface is protonated and positive, above it it is deprotonated and negative: an anionic precursor adsorbs strongly at low pH, a cationic precursor at high pH, which after reduction gives narrowly distributed particles smaller than 2 nm. Without adjustment, the pH of a wet impregnation drifts toward the point of zero charge, where no interaction retains the precursor. The pH also changes the hydrolysis of transition metals, which may precipitate as hydroxides. | R3, R6, R1 |
| **Impregnation order of the metals (co-impregnation or successive impregnations with intermediate treatments)**<br/>`addition_order` |  | impregnate | For a bimetallic or promoted catalyst, simultaneous and successive impregnation (with drying or calcination in between) give different degrees of alloying and contact; the selectivity of deposition on a composite support also depends on the order. State the treatments between two impregnations. | R6, R1 |
| **Precipitating agent for deposition-precipitation (urea, NaOH, NH3) and its concentration**<br/>`precipitant_agent` |  | impregnate | In deposition-precipitation, urea hydrolyzes slowly at 80 °C and raises the pH homogeneously throughout the suspension, which deposits all the metal present in solution (up to 8 wt% gold on TiO2 as 2 to 3 nm particles); sodium hydroxide, at a pH fixed around 8, deposits only part of the gold (at most about 3%). The choice of agent therefore changes the loading and the deposition mechanism. | R1 |
| **Temperature of impregnation or deposition-precipitation**<br/>`temperature` | °C | impregnate | For deposition-precipitation with urea, the temperature (often 80 to 90 °C) sets the hydrolysis rate and hence the pH rise; for impregnation, it acts on solubility and adsorption. At room temperature urea does not react: the temperature is then a method parameter, not a detail. | R1 |
| **Deposition-precipitation duration**<br/>`duration` | h | impregnate | In deposition-precipitation with urea, the duration sets the final pH reached and the fraction of metal deposited, and it influences the size of the gold particles after calcination (fragmentation of the precipitate as the pH rises). It must be given with the temperature. | R1 |
| **Drying temperature**<br/>`temperature` | °C | dry | During drying, the solution migrates by capillarity toward the outside of the grains and the precursor precipitates where the solvent evaporates: fast drying at high temperature gives egg-shell distributions and aggregates, slow drying or a viscous solution (chelates) limits this redistribution. Drying is the most underestimated step in impregnated catalysts. | R1, R5 |
| **Drying mode (static oven, vacuum, gas flow, freeze-drying, rotary evaporator)**<br/>`drying_mode` |  | dry | The drying mode sets the evaporation rate and whether there is an outward capillary flow; freeze-drying eliminates capillary migration, and drying under gas flow accelerates evaporation homogeneously. Two identical catalysts dried differently may have very different particle sizes and distributions. | R1 |
| **Calcination temperature**<br/>`temperature` | °C | calcine | Calcination decomposes the precursor into oxide and sets its interaction with the support: too low, decomposition is incomplete; too high, sintering and formation of poorly reducible mixed phases (cobalt or nickel aluminates). Nitrates decompose with release of NOx and water, which may favor agglomeration. | R1, R2 |
| **Calcination atmosphere (static air, air flow, N2, NO/N2) and flow rate**<br/>`atmosphere` |  | calcine | Decomposition of nitrates in static air locally concentrates water and NOx and favors large crystallites, whereas a gas flow removes them; atmospheres such as dilute NO have been used to obtain better dispersed oxides. It is stated in less than a third of the calcinations in the v2 extractions. | R1 |
| **Gas reduction temperature**<br/>`temperature` | °C | reduce | Reduction under hydrogen turns the oxide or precursor into metal; its temperature sets the degree of reduction (phases strongly interacting with the support reduce at higher temperature) and the particle size through sintering. It is often specified, but not always distinguished from an in situ reduction just before the catalytic test. | R1, R3 |
| **Reducing gas: composition (pure H2, x% H2/Ar), flow rate**<br/>`atmosphere` |  | reduce | The hydrogen partial pressure and removal of the water formed set the reduction kinetics and hydrothermal sintering: reduction under pure H2 at high flow and under dilute H2 in a static bed do not give the same particles. The flow rate relative to the catalyst mass is the transferable datum. | R1, R2 |

### Recommended (8)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Support pretreatment (drying, calcination, acid washing) before impregnation**<br/>`support_pretreatment` |  | dry | Prior drying or calcination of the support sets the amount of adsorbed water (which distorts the impregnation volume) and the density of surface hydroxyls (which sets the adsorption sites); an acid wash of carbons changes their point of zero charge. This pretreatment is rarely described. | R1, R6 |
| **Contacting mode (dropwise onto stirred powder, immersion, spraying)**<br/>`addition_mode` |  | impregnate | At incipient wetness, dropwise addition while kneading the powder distributes the solution uniformly; fast addition saturates some grains and leaves others dry. For extrudates, immersion and spraying do not give the same radial profiles. | R2 |
| **Contact or maturation time before drying**<br/>`duration` | h | age | The contact time gives the precursor time to diffuse into the pores and reach adsorption equilibrium; immediate drying freezes in a non-uniform profile. In electrostatic adsorption, one hour is often enough to reach equilibrium. | R1, R3 |
| **Washing after deposition (solvent, number of cycles, chloride check)**<br/>`wash_solvent` |  | wash | In wet impregnation and deposition-precipitation, washing removes the non-adsorbed precursor and counter-ions; for gold, residual chlorides favor sintering and decrease activity. Excessive washing may also desorb part of the metal. In incipient wetness impregnation there is normally no washing, which should be said. | R1, R4 |
| **Drying duration**<br/>`duration` | h | dry | The duration ensures removal of free water before calcination; a still-wet solid calcined quickly undergoes hydrolysis and steam sintering. It goes with the drying temperature. | R1 |
| **Calcination heating rate**<br/>`heating_rate` | °C/min | calcine | A slow ramp lets the precursor decompose gradually and release the gases, with less redistribution and sintering; a fast ramp may melt hydrated nitrates within the pores. It is stated in about half of the calcinations in the v2 extractions. | R1 |
| **Reduction duration**<br/>`duration` | h | reduce | The dwell time completes the reduction of difficult phases and makes particles grow by sintering; it goes with the temperature and ramp. | R1 |
| **Reduction heating rate**<br/>`heating_rate` | °C/min | reduce | A slow ramp limits the partial pressure of water formed locally, which accelerates sintering; it is rarely given although it changes the final particle size. | R1 |

## Results to record on the product

- Measured actual metal loading (ICP, XRF) and deposition yield `actual_metal_loading` (wt%)

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Background review of preparation methods for supported catalysts: deposition-precipitation (gold: urea versus NaOH), incipient wetness and wet impregnation, point of zero charge of supports, adsorption, effects of drying and calcination on particle distribution and size (open-access repository version in Utrecht).
- **R2**: Reference book on the preparation of solid catalysts (supports, impregnation, drying, heat treatments); DOI taken from a reference list consulted, detailed content not consulted.
- **R3**: Compares strong electrostatic adsorption and incipient wetness impregnation for Pd, Cu, Co, Ru and Ni on silica: strong interaction at the right pH and high dispersion after reduction; recalls that the pH of an unadjusted wet impregnation drifts toward the point of zero charge.
- **R4**: Shows that adjusting the pH of the incipient wetness impregnation solution induces the electrostatic interaction and strongly improves dispersion compared with conventional dry impregnation.
- **R5**: Review of impregnation with chelated complexes: the sharp rise in viscosity on drying prevents redistribution of the solution and gives a dispersed, uniformly distributed active phase. DOI not displayed on the page consulted.
- **R6**: Review of 50 years of electrostatic adsorption: principle (protonation and deprotonation of hydroxyls around the point of zero charge), particles smaller than 2 nm, single-atom and bimetallic catalysts, selective deposition on composite supports, extension to incipient wetness impregnation and shaped supports, limitations and troubleshooting. DOI taken from the page address.

</details>
