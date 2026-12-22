<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/post_synthetic_modification.md">Français</a> · <a href="../../../es/grids/methods/post_synthetic_modification.md">Español</a></p>

# Post-synthetic modification (MOFs, zeolites, silicas, surfaces: grafting, functionalization, ligand or metal exchange)

`post_synthetic_modification` · [Back to method grids](README.md)

> The chemistry of a porous material (MOF, silica) is modified after its synthesis, without breaking its framework.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 6 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Cohen S. M., Postsynthetic methods for the functionalization of metal-organic frameworks, Chemical Reviews 112(2), 970-1000, 2012. | review | [DOI](https://doi.org/10.1021/cr200179u) | not yet |
| R2 | Tanabe K. K., Cohen S. M., Postsynthetic modification of metal-organic frameworks - a progress report, Chemical Society Reviews 40, 498-519, 2011. | review | [DOI](https://doi.org/10.1039/C0CS00031K) | not yet |
| R3 | Kim M., Cahill J. F., Fei H., Prather K. A., Cohen S. M., Postsynthetic ligand and cation exchange in robust metal-organic frameworks, Journal of the American Chemical Society 134(43), 18082-18088, 2012. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ja3079219) | not yet |
| R4 | Kim M., Cahill J. F., Su Y., Prather K. A., Cohen S. M., Postsynthetic ligand exchange as a route to functionalization of 'inert' metal-organic frameworks, Chemical Science 3(1), 126-130, 2012. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/c1sc00394a) | not yet |
| R5 | Fei H., Cahill J. F., Prather K. A., Cohen S. M., Tandem postsynthetic metal ion and ligand exchange in zeolitic imidazolate frameworks, Inorganic Chemistry 52(7), 4011-4016, 2013. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ic400048g) | not yet |
| R6 | Brozek C. K., Dincă M., Cation exchange at the secondary building units of metal-organic frameworks, Chemical Society Reviews, 2014. | review | no link | not yet |
| R7 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | review | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | not yet |

## Explanation

An already synthesized and usually activated material is reacted, most often as a suspension in a solvent, with a reagent that modifies its chemistry while keeping its framework: covalent reaction on a ligand group (amine of a MOF with an anhydride or isocyanate), coordination of a molecule to an open metal site, exchange of ligands or of node cations (MOF, ZIF), grafting of organosilanes onto a silica, dealumination or desilication of a zeolite. The extent of reaction, the retention of crystallinity and porosity, and the removal of unconsumed reagents define the product. For MOFs, this route gives access to materials that cannot be prepared directly (titanium UiO-66, manganese ZIF).

**What the grid covers.** Included: covalent and dative PSM of MOFs and COFs, post-synthetic ligand exchange (including solvent-assisted, SALE), metal exchange at the nodes, solution functionalization of nodes, grafting of silanes or amines onto silicas and oxides, surface ligand exchange of nanoparticles, dealumination and desilication of zeolites by acid, base or steam, liquid-phase post-synthetic doping. Excluded: exchange of the charge-compensating cations of a zeolite or clay (ion_exchange); impregnation of an active phase onto a support (impregnation); ALD deposition in a MOF (atomic_layer_deposition); purely thermal treatments (thermal_treatment) or plasma treatments (plasma_synthesis); carbonization of a MOF (pyrolysis_carbonization). Activation of a MOF without chemical modification belongs to an activate step of the synthesis route.

**Usual steps**: `activate`, then `disperse`, then `functionalize`, then `ion_exchange_step`, then `react`, then `filter`, then `centrifuge`, then `wash`, then `dry`, then `collect`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Parent material: identity, batch, crystal size, defects, state (solvated or activated)**<br/>`parent_material` |  | functionalize | The extent of a PSM depends on the access of the reagent to the interior of the crystals (crystal and window size) and on the density of reactive groups or defects (missing linkers of UiO-66); the same recipe applied to 100 nm or 10 µm crystals gives a homogeneous modification or one limited to the surface. The parent batch must be characterized before modification so that the changes can be attributed to the PSM. | R1, R2 |
| **Preparation of the parent before modification: solvent exchange, thermal or vacuum activation**<br/>`parent_activation` |  | activate | Exchanging the synthesis solvent (DMF) for a volatile solvent and then activating frees the pores and, for dative PSM, the open metal sites; a parent still filled with DMF or coordinated water reacts little or poorly. The activation conditions (temperature, vacuum, duration) must be compatible with the stability of the framework. | R1, R2 |
| **Modifying reagent: nature (anhydride, isocyanate, silane, new ligand, metal salt, acid or base), purity, additives (base, coupling catalyst)**<br/>`modifying_reagent` |  | functionalize | The reagent defines the new function and the reaction involved; its size must be compatible with the windows of the parent, otherwise only the surface is modified. Additives (triethylamine, coupling agents) can attack the framework. For dealumination or desilication, the acid or base and its concentration set the extent of extraction. | R1, R2, R7 |
| **Amount of reagent per reactive site (equivalents per functional group, per ligand or per metal)**<br/>`molar_ratio` | equivalents | functionalize | The extent of covalent PSM and the degree of ligand or metal exchange depend on the excess of reagent per site; a moderate excess gives partial modification and mixed materials, a large excess a more complete conversion. Articles often give a mass of reagent without relating it to the number of sites, which prevents recalculation. | R1, R3 |
| **Modification solvent**<br/>`solvent` |  | functionalize | The solvent determines the stability of the framework during the reaction, the solubility of the reagent and, for ligand exchange in UiO-66, whether exchange occurs at all: it has been shown to depend on the solvent. For silane grafting, an anhydrous solvent (dry toluene) avoids polycondensation in the liquid phase; in water, the silane forms multilayers. The solvent of metal exchange at the nodes also sets the solvation of the cations. | R4, R6, R1 |
| **Modification temperature**<br/>`temperature` | °C | functionalize | Temperature accelerates reaction and diffusion, but can degrade the framework or cause dissolution-recrystallization instead of exchange; ligand or metal exchange in so-called inert MOFs is often carried out at moderate temperature, from room temperature to below 100 °C, and the kinetic inertness of the ions (Cr(III)) can prevent it. It is missing from all the functionalization steps of the v2 extractions. | R3, R5, R1 |
| **Modification duration**<br/>`duration` | h | functionalize | The extent of reaction increases with duration up to a plateau set by the accessibility of the sites; ligand or metal exchange may take days. Too long a duration in an aggressive solvent initiates degradation. The duration allows published conversion rates to be compared. | R3, R5 |
| **Metal salt for node exchange (nature, counter-ion, concentration)**<br/>`metal_salt` | mol/L | ion_exchange_step | In metal exchange at the secondary building units of a MOF, the nature of the salt, the concentration and the solvent set the thermodynamics and degree of exchange; some inert ions do not exchange, others change oxidation state. This exchange makes it possible to introduce metals inaccessible by direct synthesis, such as Ti(IV) in UiO-66 or Mn(II) in ZIFs. | R6, R3, R5 |
| **Washing after modification (solvents, number of washes, Soxhlet extraction)**<br/>`wash_solvent` |  | wash | Unconsumed reagent, displaced ligands and by-products remain in the pores if not extracted; they distort the measured conversion rate, specific surface area and performance. The number of washes and the solvent must be given, and a check (NMR after digestion, absence of the reagent) is desirable. | R1, R2 |
| **Activation temperature after modification**<br/>`temperature` | °C | activate | Grafted groups are often less thermally stable than the framework; the final activation temperature must remove the solvent without decomposing the introduced function or collapsing the porosity. It determines the measured specific surface area and adsorption capacity. | R2, R1 |

### Recommended (6)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Reagent concentration in the modification solution**<br/>`molar_concentration` | mol/L | functionalize | The concentration sets the reaction rate and the driving force for diffusion into the pores; for ligand exchange, a concentrated solution of the new ligand shifts the equilibrium. For acid or base treatments of zeolites, the concentration sets the amount of aluminum or silicon extracted from the framework. | R4, R7 |
| **Solution volume / solid mass ratio**<br/>`liquid_solid_ratio` | mL/g | functionalize | The liquid/solid ratio, together with the concentration, sets the number of equivalents actually available and the amount of matter extracted in acid or base treatments of zeolites; it is needed for scaling up or down. | R7 |
| **Modification atmosphere (air, inert gas, anhydrous conditions)**<br/>`atmosphere` |  | functionalize | Incoming cations of low oxidation state (Cu+, Sn2+) and chalcogenide nanocrystals oxidize in air; exchange is often done under inert gas. It is not relevant for aqueous exchange of zeolites, which the article may simply state. | R1 |
| **Agitation during modification (static, magnetic stirring, rotation) and speed**<br/>`stirring_speed` | rpm | functionalize | Magnetic stirring grinds the crystals and can reduce their size or crystallinity; many MOF PSM protocols are carried out without stirring. Exchange can also occur between two solids brought into contact, without a solution of free ligand. The mode of contact must be given. | R3 |
| **Number of modification cycles with fresh solution**<br/>`repetitions` | cycles | functionalize | For ligand or metal exchange and some functionalizations, renewing the solution shifts the equilibrium and increases the degree of modification; several successive exchanges (metal then ligand) make it possible to modify both constituents of a ZIF. | R5 |
| **Activation conditions after modification (vacuum, gas flow, duration)**<br/>`atmosphere` |  | activate | Activation under dynamic vacuum or gas flow, and its duration, set the amount of residual solvent; incomplete activation underestimates surface area and capacity. To be given with the temperature. | R2 |

## Results to record on the product

- Measured degree of modification (fraction of converted or exchanged ligands, metal ratio) and method `conversion_degree` (%)

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Background review of post-synthetic methods on MOFs: covalent and dative modifications, exchanges, reaction conditions and characterization of the extent of reaction.
- **R2**: Tutorial review of MOF PSM: definition (heterogeneous modification of the framework), effects on gas adsorption, catalysis, bioactivity and robustness.
- **R3**: Shows ligand and metal exchange in so-called inert MOFs (MIL-53, MIL-68, ZIF, UiO-66, including the Ti(IV) analog), between solids in contact, the absence of exchange with MIL-101(Cr) attributed to the inertness of Cr(III), and experiments ruling out dissolution-recrystallization.
- **R4**: Shows that ligand exchange in UiO-66 depends on the solvent and gives access to functionalized MOFs that are difficult to prepare solvothermally.
- **R5**: Exchange of Mn(II) in ZIF-71 and ZIF-8 at room temperature, then successive exchange of metal and ligand; composition characterized by EDX, single-particle mass spectrometry, XRF and BET surface area.
- **R6**: Review of cation exchange at MOF nodes (thermodynamics, role of the solvent, oxidation state changes). Reference taken from an OSTI list; DOI and pages not displayed.
- **R7**: Lists the post-synthetic modifications of zeolites (desilication, surface functionalization, steaming, calcination, ion exchange); background reference for the zeolite part, without a detailed desilication protocol.

</details>
