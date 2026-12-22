<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/polymerization.md">Français</a> · <a href="../../../es/grids/methods/polymerization.md">Español</a></p>

# Solution polymerization (in situ oxidative, radical, condensation)

`polymerization` · [Back to method grids](README.md)

> Monomers in solution react to form a polymer (polyaniline, polypyrrole, organic frameworks).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 10 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | J. Stejskal, R. G. Gilbert, Polyaniline. Preparation of a conducting polymer (IUPAC Technical Report), Pure and Applied Chemistry 74(5), 857–867, 2002. | recommendation | [DOI](https://doi.org/10.1351/pac200274050857) | not yet |
| R2 | I. Sapurina, J. Stejskal, The mechanism of the oxidative polymerization of aniline and the formation of supramolecular polyaniline structures, Polymer International 57, 1295–1325, 2008. | review | [DOI](https://doi.org/10.1002/pi.2476) | not yet |
| R3 | G. Odian, Principles of Polymerization, 4e édition, John Wiley & Sons, Hoboken (NJ), 2004. | reference book | [DOI](https://doi.org/10.1002/047147875X) | not yet |
| R4 | J. Stejskal, M. Trchová, Conducting polypyrrole nanotubes: a review, Chemical Papers, 2018. | review | [DOI](https://doi.org/10.1007/s11696-018-0394-x) | not yet |

## Explanation

Formation of a polymer or organic network from monomers in solution or dispersion, at ambient pressure: oxidative polymerization of conducting polymers (aniline, pyrrole, EDOT) by an oxidant (ammonium persulfate, FeCl3) in acidic medium, initiated radical polymerization (acrylamide, acrylates, styrene) or condensation polymerization. For conducting polymers, acidity, oxidant/monomer ratio and temperature set the chain structure, doping and conductivity; in situ polymerization in the presence of a support (oxide, carbon, graphene oxide) gives composites in which the polymer coats the support. Usual range: 0 to 80 °C.

**What the grid covers.** Included: chemical oxidative polymerization in solution or in situ on a support (polyaniline, polypyrrole, PEDOT), radical polymerization in solution or emulsion of networks and hydrogels, solution polycondensation. Excluded: electropolymerization on an electrode (electrochemical_synthesis), coordination polymers and MOFs (metal-ligand networks, filed under solvothermal, room_temperature_solution or self_assembly depending on heating; to be decided by the user), crystalline covalent organic frameworks in an autoclave (solvothermal), carbonization of a polymer (pyrolysis_carbonization), shaping of an already made polymer (solution_film_deposition, electrospinning), grafting of chains onto a surface (post_synthetic_modification).

**Usual steps**: `dissolve`, then `disperse`, then `degas`, then `add`, then `polymerize`, then `stir`, then `filter`, then `wash`, then `dry`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Monomer (nature, form: base or salt, for example aniline or aniline hydrochloride)**<br/>`monomer` |  | dissolve | The nature of the monomer sets the polymer, but its form also matters: the IUPAC reference protocol starts from aniline hydrochloride, not aniline, which sets the initial acidity. Substituents (methylated aniline, substituted pyrrole) change the oxidation potential and the conductivity. The monomer is always given, its form not always. | R1, R3 |
| **Monomer concentration**<br/>`molar_concentration` | mol/L | dissolve | The monomer concentration sets the polymerization rate, molar mass and morphology: in oxidative polymerization, a dilute solution favors nanofibers or nanotubes, a concentrated solution globular aggregates; the IUPAC protocol uses 0.2 mol/L of aniline hydrochloride. In radical polymerization, it also controls the exotherm. | R1, R2, R3 |
| **Solvent or medium (water, acidic solution, mixture, emulsion)**<br/>`solvent` |  | dissolve | The medium sets the solubility of the monomer and polymer (precipitation of the polymer during growth), the chain transfer rate in radical polymerization and, for conducting polymers, the acidity. A biphasic (interfacial) system or an emulsion gives morphologies different from those of a homogeneous solution. | R3, R2 |
| **Dopant acid or acidic medium (HCl, H2SO4, camphorsulfonic acid; concentration)**<br/>`dopant_acid` | mol/L | dissolve | For polyaniline, the acidity of the medium decides the mechanism: in a strongly acidic medium, para-coupled conducting polyaniline forms; in a weakly acidic or neutral medium, branched non-conducting oligomers; the acid also supplies the dopant counter-ion that sets conductivity and processability. The IUPAC report studied the effect of higher acidity on conductivity. | R1, R2 |
| **Oxidant or initiator (ammonium persulfate, FeCl3, AIBN, potassium persulfate) and its form**<br/>`initiator_or_oxidant` |  | add | The oxidant sets the potential of the medium and hence the oxidation state of the polymer: ammonium persulfate is the reference for polyaniline, FeCl3 for polypyrrole, with different conductivities and morphologies; in radical polymerization, the initiator and its decomposition temperature set the initiation rate. By-products (sulfate, Fe²⁺) remain in the product if it is poorly washed. | R1, R3, R4 |
| **Molar ratio oxidant (or initiator) / monomer**<br/>`molar_ratio_oxidant_monomer` | mol/mol | add | The oxidation stoichiometry requires about 1.25 persulfate per aniline (ratio of the IUPAC protocol) and about 2.3 FeCl3 per pyrrole; a deficiency leaves monomer and oligomers, an excess over-oxidizes the polymer (pernigraniline) and causes the conductivity to drop. In radical polymerization, the initiator/monomer ratio sets the molar mass. It can be calculated if both quantities are given. | R1, R2, R4 |
| **In situ polymerization: support (nature) and support / monomer mass ratio**<br/>`mass_ratio_support_monomer` | g/g | disperse | In a composite prepared by in situ polymerization, the support/monomer ratio sets the polymer content, the coating thickness and the share of free polymer formed away from the support; the surface of the support serves as a nucleation site for the polymer. Not applicable to a polymer alone. | R2, R4 |
| **Polymerization temperature**<br/>`temperature` | °C | polymerize | An oxidative polymerization at 0–5 °C gives longer chains, fewer defects and often a higher conductivity than at room temperature; the IUPAC report studied this effect. The reaction is exothermic: the temperature of the medium rises if it is not regulated. In radical polymerization, the temperature sets the decomposition of the initiator. | R1, R3 |
| **Polymerization time**<br/>`duration` | h | polymerize | The oxidative polymerization of aniline is almost complete within one to a few hours at room temperature, slower at 0 °C; protocols often leave it overnight, which can over-oxidize or degrade the polymer in contact with excess oxidant. The duration is generally given. | R1, R2 |
| **Washes (dilute acid, water, acetone, ethanol; number)**<br/>`wash_solvent` |  | wash | Washing with dilute acid removes the oxidant and its by-products while keeping the polyaniline doped; washing with water alone or with a base partially dedopes it and causes the conductivity to drop; acetone or ethanol remove oligomers. The choice of solvent therefore changes the product, not only its purity. | R1, R2 |

### Recommended (10)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Monomer purification and storage (distillation, storage cold and away from light)**<br/>`monomer_purification` |  | dissolve | Aniline and pyrrole oxidize in air and light to colored oligomers that act as seeds and modify kinetics and morphology; inhibitors added to vinyl monomers delay radical initiation. A recent distillation or a pass through a column is often mentioned, sometimes omitted. | R2, R3 |
| **Dispersion of the support before polymerization (duration, ultrasound)**<br/>`duration` | min | disperse | A poorly dispersed support (aggregates of nanotubes or sheets) is coated only on the surface of the aggregates; the duration and mode of dispersion (ultrasound, stirring) determine the homogeneity of the composite. Often given without sonication power. | R2 |
| **Soft template or additive (surfactant, dye such as methyl orange, stabilizing polymer)**<br/>`growth_modifier` |  | dissolve | A surfactant, stabilizing polymer or dye organizes growth: methyl orange guides the formation of highly conductive polypyrrole nanotubes, stabilizers give colloidal dispersions. Essential when present, with its concentration. | R4, R2 |
| **Crosslinking agent (nature, proportion)**<br/>`crosslinker` | mol % | add | For a radical network or hydrogel, the proportion of crosslinker (for example N,N'-methylenebisacrylamide) sets the crosslinking density, swelling and mechanical properties. Not applicable to linear conducting polymers; essential for networks. | R3 |
| **Order of addition (oxidant into monomer, or the reverse) and pre-adsorption of the monomer on the support**<br/>`addition_order` |  | add | In in situ polymerization, letting the monomer adsorb on the support before adding the oxidant favors coating rather than the formation of free particles; adding the monomer to the oxidant changes the initial potential and nucleation. Often implicit. | R2 |
| **Mode of oxidant addition (all at once, dropwise, rate)**<br/>`addition_mode` |  | add | Adding all at once produces simultaneous homogeneous nucleation, dropwise addition prolonged growth on the first seeds, with different morphologies (fibers, granules) and molar masses. The mode is often given without a rate. | R2 |
| **Stirring (stirred or static)**<br/>`stirring_speed` | rpm | polymerize | A static polymerization and a stirred polymerization do not give the same morphology: stirring favors granular aggregates, its absence one-dimensional nanostructures and films on the walls. It is necessary at least to know whether the medium was stirred. | R2 |
| **Atmosphere (air, N2, Ar; degassing of the medium)**<br/>`atmosphere` |  | degas | Oxygen inhibits radical polymerization (radical scavenging): degassing is then essential; for oxidative polymerization, air has little effect but may contribute to over-oxidation. Often omitted when the author works in air. | R3 |
| **Dedoping or redoping (ammonia, another acid; concentration, duration)**<br/>`post_doping_treatment` |  | wash | Ammonia treatment converts the conducting emeraldine salt into insulating emeraldine base; redoping with another acid changes the counter-ion, conductivity and solubility. When done, it is a step of the route with its own conditions. | R1 |
| **Drying temperature (and mode: vacuum, air, freeze-drying)**<br/>`temperature` | °C | dry | Conducting polymers lose part of their dopant and conductivity when dried hot, and the conductivity then drifts on storage, which the IUPAC report monitored; vacuum drying at moderate temperature limits these effects. Mode and temperature are to be recorded together. | R1 |

## Results to record on the product

- Yield (mass of polymer per mass of monomer) `yield` (%)

<details>
<summary>What each source contributes (4)</summary>

- **R1**: IUPAC technical report: standard protocol (aniline hydrochloride and ammonium persulfate in water at room temperature, yield above 90%) reproduced by several laboratories; effects of temperature, acidity and storage on conductivity. Background reference for conducting polymers.
- **R2**: Review of the mechanism of oxidative polymerization of aniline as a function of acidity and of the formation of morphologies (precipitates, colloids, films, nanotubes); source for acidity, concentration, stirring and in situ polymerization.
- **R3**: Reference handbook of polymer synthesis (radical, condensation, initiation, oxygen inhibition, crosslinking); source for non-conducting routes. DOI taken from library records.
- **R4**: Review of the oxidative polymerization of pyrrole into nanotubes guided by a dye (methyl orange); source for the oxidant, soft templates and polypyrrole morphology.

</details>
