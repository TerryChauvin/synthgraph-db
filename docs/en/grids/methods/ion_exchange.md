<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/ion_exchange.md">Français</a> · <a href="../../../es/grids/methods/ion_exchange.md">Español</a></p>

# Ion exchange (zeolites, clays, layered solids, nanocrystals; in solution or solid state)

`ion_exchange` · [Back to method grids](README.md)

> The mobile ions of a solid (zeolite, clay, nanocrystal) are replaced by others.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 15 essential, 7 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Townsend R. P., Coker E. N., chapter on ion exchange in zeolites, in van Bekkum H., Flanigen E. M., Jacobs P. A., Jansen J. C. (eds.), Introduction to Zeolite Science and Practice, Studies in Surface Science and Catalysis 137, 467-524, Elsevier, 2001. | reference book | no link | not yet |
| R2 | Karge H. G., Solid-state ion exchange in zeolites, dans Handbook of Heterogeneous Catalysis, Wiley-VCH, 2008. | reference book | [DOI](https://doi.org/10.1002/9783527610044.hetcat0023) | not yet |
| R3 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | review | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | not yet |
| R4 | Son D. H., Hughes S. M., Yin Y., Alivisatos A. P., Cation exchange reactions in ionic nanocrystals, Science 306(5698), 1009-1012, 2004. | seminal article | [DOI](https://doi.org/10.1126/science.1103755) | not yet |
| R5 | Beberwyck B. J., Surendranath Y., Alivisatos A. P., Cation exchange: a versatile tool for nanomaterials synthesis, Journal of Physical Chemistry C 117(39), 2013. | review | [DOI](https://doi.org/10.1021/jp405989z) | not yet |

## Explanation

The mobile ions of a solid (charge-compensating cations of a zeolite or clay, interlayer cations or anions of a layered solid, lattice cations of an ionic nanocrystal) are replaced by other ions supplied by a solution or, in the solid state, by a salt mixed in and heated. The framework or anion sublattice is preserved, which allows the composition to be tuned (H, Na, Cu, Ag, Zn form of a zeolite; Cu2-xS or PbS nanocrystals obtained from CdS) without resynthesizing the material. The degree of exchange depends on the equilibrium (exchange isotherm, selectivity), the diffusion kinetics in the pores or lattice, and the number of cycles.

**What the grid covers.** Included: exchange in aqueous or organic solution in zeolites, zeotypes, clays and layered double hydroxides; ammonium exchange followed by calcination to obtain the protonic form; solid-state exchange by mixing with a salt and heating; cation (or anion) exchange in colloidal nanocrystals, total or partial. Excluded: impregnation, where the precursor stays entirely on the support without washing (impregnation); metal or ligand exchange in a MOF, classed under post_synthetic_modification; dealumination or desilication by acid, base or steam (post_synthetic_modification); intercalation followed by exfoliation (exfoliation). Synthesis of the parent material belongs to its own route (hydrothermal, hot_injection…).

**Usual steps**: `disperse`, then `ion_exchange_step`, then `filter`, then `centrifuge`, then `wash`, then `dry`, then `grind`, then `heat`, then `calcine`, then `collect`.

## Parameters

### Essential (15)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Parent material: framework or layer type, Si/Al ratio, starting cationic form, supplier or synthesis route**<br/>`parent_material` |  | ion_exchange_step | The exchange capacity of a zeolite is set by its aluminum content (one site per framework Al): a zeolite with a low Si/Al ratio exchanges more; the window size limits which cations can enter. The starting form (Na, NH4, H) changes selectivity and equilibrium. For a nanocrystal, composition, size and shape set the kinetics and the preservation of morphology. | R1, R3, R4 |
| **Salt supplying the incoming ion (nitrate, chloride, acetate, sulfate, NH4NO3) and its purity**<br/>`exchange_salt` |  | ion_exchange_step | The counter-ion of the salt changes the solution pH, complex formation and hence the species actually exchanged (Cu2+ or [Cu(OH)]+ depending on acetate or nitrate); residual chlorides may remain in the solid. For solid-state exchange, melting or decomposition of the salt governs diffusion to the sites. | R2, R3 |
| **Concentration of the exchange solution**<br/>`molar_concentration` | mol/L | ion_exchange_step | The exchange isotherm relates the exchanged fraction in the solid to the fraction of the incoming ion in solution; for exchanges between ions of different charges, the total concentration also shifts the equilibrium (dilution effect on selectivity). Dilute solutions (0.01 to 0.1 mol/L) are used for transition metals to limit hydrolysis, concentrated solutions (1 mol/L) for ammonium. | R1, R3 |
| **Solution volume / solid mass ratio**<br/>`liquid_solid_ratio` | mL/g | ion_exchange_step | Together with the concentration, this ratio sets the number of equivalents of incoming ion per exchange site, hence the degree of exchange reached at equilibrium; a low ratio with a concentrated solution and a high ratio with a dilute one are not equivalent. It allows the excess of ions, rarely given directly, to be recalculated. | R1 |
| **Exchange temperature**<br/>`temperature` | °C | ion_exchange_step | Temperature accelerates the diffusion of hydrated cations in narrow pores and may help them shed their hydration sphere to reach sites in the small cages; it also modifies the exchange equilibrium. Exchanges at 60 to 80 °C are common for ammonium. It is stated in only one exchange step out of two in the v2 extractions. | R1, R3 |
| **Duration of each exchange**<br/>`duration` | h | ion_exchange_step | Exchange is limited by diffusion in the solid; the duration must be long enough to approach equilibrium, from a few minutes for nanocrystals (much faster than bulk solids) to several hours for small-pore zeolites. Too short a time gives partial, heterogeneous exchange. | R1, R4 |
| **Number of exchange cycles with fresh solution**<br/>`repetitions` | cycles | ion_exchange_step | A single contact stops at the isotherm equilibrium; several cycles with renewed solution (often 2 to 3, with washing in between) push the exchange toward saturation, in particular to remove the last Na+ from poorly accessible sites. This number is missing from both exchange steps in the v2 extractions. | R1, R3 |
| **pH of the exchange solution**<br/>`ph` | dimensionless | ion_exchange_step | At low pH, protons compete with the cations and may dealuminate the framework; at high pH, transition cations hydrolyze and precipitate as surface hydroxides instead of exchanging, which gives surface oxides rather than isolated cations. The slow exchange with hydronium ions in aqueous solution also distorts measured isotherms. | R3, R1 |
| **Calcination temperature (deammoniation to the H form, activation of the cations)**<br/>`temperature` | °C | calcine | Calcination of the ammonium form releases NH3 and leaves protonic acid sites; if too high or in the presence of water vapor, it partially dealuminates the framework and creates extra-framework aluminum. For metal-exchanged zeolites, it sets the position and oxidation state of the cations. | R3, R1 |
| **Salt / parent material ratio (solid-state exchange)**<br/>`mass_ratio` | mass or molar ratio | grind | In solid-state exchange, the salt (chloride, oxide) is intimately mixed with the solid in H or NH4 form; the amount of salt per site sets the degree of exchange, which can reach 100% in a single step whereas it is hard to achieve in solution. The excess remains in the solid if not washed. | R2 |
| **Temperature and duration of heating in solid-state exchange**<br/>`temperature` | °C | heat | Heating the mixture above the melting or decomposition temperature of the salt allows the ions to diffuse to the sites and HCl or NH3 to leave; temperature, duration and gas sweep set the degree of exchange and the formation of oxide aggregates instead of isolated cations. | R2 |
| **Atmosphere of solid-state exchange (vacuum, inert gas, flow)**<br/>`atmosphere` |  | heat | Sweeping or vacuum removes the gaseous products (HCl, NH3, H2O) and shifts the equilibrium toward exchange; in humid air, the cations hydrolyze and form oxides. The atmosphere also sets the oxidation state of the introduced cation (Cu+ versus Cu2+). | R2 |
| **Exchange solvent (water, methanol, toluene, mixtures) for nanocrystals**<br/>`solvent` |  | ion_exchange_step | For colloidal nanocrystals, solvation of the incoming and outgoing cations sets the thermodynamics of the exchange: methanol strongly solvates Cd2+ and makes its replacement by Ag+ or Cu+ favorable, the reverse requires another solvent or a ligand. The solvent must also keep the nanocrystals dispersed. | R5, R4 |
| **Added ligand or complexing agent (phosphines, amines, fatty acids) and its amount**<br/>`coordinating_agent` | mmol | ion_exchange_step | A selective complexing agent (trioctylphosphine for Cu+, for example) strongly binds the outgoing or incoming ion and can reverse the favorable direction of the exchange; it is the main lever for reaching compositions otherwise inaccessible. Residual surface ligands of the nanocrystals also influence the rate. | R5 |
| **Molar ratio of incoming ion / outgoing ion of the nanocrystal**<br/>`molar_ratio` | dimensionless | ion_exchange_step | For nanocrystals, the amount of incoming ion controls the extent of reaction stoichiometrically: a deficiency of incoming ion gives partial exchange and heterostructures (core-shell, segments), an excess complete exchange. Stoichiometric control is what makes doped or multicomponent nanocrystals attainable. | R5, R4 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Exchange capacity of the parent material (CEC or theoretical capacity)**<br/>`exchange_capacity` | meq/g | ion_exchange_step | The exchange capacity is the reference for expressing a degree of exchange and for calculating the excess of cations supplied by the solution; differences between published isotherms for the same system come largely from different assumed capacities. It is rarely measured and often taken from a supplier data sheet. | R1, R3 |
| **Stirring during exchange**<br/>`stirring_speed` | rpm | ion_exchange_step | Stirring reduces external mass-transfer resistance and keeps the solid in suspension; it matters mainly for short exchanges. It is often only qualified. | R3 |
| **Washing after exchange (solvent, number of washes, check for absence of salt)**<br/>`wash_solvent` |  | wash | Washing removes the excess salt, which would otherwise precipitate as oxide on drying and be wrongly counted as exchanged cation; over-prolonged washing with water may cause partial reverse exchange by protons (hydrolysis). The number of washes and the stopping criterion (chloride test, conductivity) must be given. | R3, R1 |
| **Drying temperature after exchange**<br/>`temperature` | °C | dry | Drying partially dehydrates the cations, which then migrate to other sites; high-temperature drying of a poorly washed solid precipitates residual salts. It goes with the description of the washing. | R1 |
| **Calcination atmosphere (dry air, flow, water vapor)**<br/>`atmosphere` |  | calcine | The water vapor released by deammoniation in a deep bed ('self-steaming' conditions) dealuminates more than treatment in a dry air flow as a thin layer; the atmosphere therefore sets the final acidity. | R3 |
| **Calcination heating rate**<br/>`heating_rate` | °C/min | calcine | A slow ramp removes ammonia and water gradually and limits local dealumination; it is rarely given. | R3 |
| **Atmosphere of exchange in organic solution (inert gas, glovebox)**<br/>`atmosphere` |  | ion_exchange_step | Incoming cations of low oxidation state (Cu+, Sn2+) and chalcogenide nanocrystals oxidize in air; exchange is often done under inert gas. It is not relevant for aqueous exchange of zeolites, which the article may simply state. | R5 |

## Results to record on the product

- Measured degree of exchange (fraction of sites or cations replaced, assay method) `exchange_degree` (%)

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Reference chapter on ion exchange in zeolites (isotherms, selectivity, capacity, kinetics), cited as the method reference in a review consulted (npj Materials Sustainability 2024). The exact chapter title and volume title are to be confirmed: only the authors, editors, volume 137 and pages 467-524 were seen.
- **R2**: Reference chapter on solid-state exchange: mixing of the salt and the zeolite in H or NH4 form, heating, complete incorporation of the cations in one step, cases of Co, Ni, Cu, Zn; dependence of the capacity on the SiO2/Al2O3 ratio.
- **R3**: Recent review: alkali then ammonium exchange and calcination to obtain the protonic form, post-synthesis modifications (exchange, desilication, functionalization, calcination, steam treatment), exchange affinities, problem of slow exchange with H3O+ in isotherm measurements. Intermediate co-authors to be completed.
- **R4**: Founding article on cation exchange in nanocrystals: complete and reversible exchange, much faster than in bulk solids, critical size below which the shape evolves and above which the anion sublattice and shape are preserved.
- **R5**: Review of the thermodynamic and kinetic bases of cation exchange in colloidal nanocrystals: role of selective coordination of ions in solution, preservation of morphology, stoichiometric control of the extent, metastable phases, doping and heterostructures.

</details>
