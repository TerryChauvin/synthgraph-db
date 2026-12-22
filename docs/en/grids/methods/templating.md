<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/templating.md">Français</a> · <a href="../../../es/grids/methods/templating.md">Español</a></p>

# Templated synthesis (soft and hard templates, nanocasting)

`templating` · [Back to method grids](README.md)

> The material forms around a template that is then removed to free the pores.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 16 essential, 7 recommended |
| **Sources** | 9, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Kresge C. T., Leonowicz M. E., Roth W. J., Vartuli J. C., Beck J. S., Ordered mesoporous molecular sieves synthesized by a liquid-crystal template mechanism, Nature 359 (1992) 710–712. | seminal article | [DOI](https://doi.org/10.1038/359710a0) | not yet |
| R2 | Zhao D., Feng J., Huo Q., Melosh N., Fredrickson G. H., Chmelka B. F., Stucky G. D., Triblock copolymer syntheses of mesoporous silica with periodic 50 to 300 angstrom pores, Science 279 (1998) 548–552. | seminal article | [DOI](https://doi.org/10.1126/science.279.5350.548) | not yet |
| R3 | Zhao D., Huo Q., Feng J., Chmelka B. F., Stucky G. D., Nonionic triblock and star diblock copolymer and oligomeric surfactant syntheses of highly ordered, hydrothermally stable, mesoporous silica structures, Journal of the American Chemical Society 120 (1998) 6024 et suivantes. | seminal article | [DOI](https://doi.org/10.1021/ja974025i) | not yet |
| R4 | Wan Y., Zhao D., On the controllable soft-templating approach to mesoporous silicates, Chemical Reviews 107 (2007) 2821–2860. | review | [DOI](https://doi.org/10.1021/cr068020s) | not yet |
| R5 | Lu A.-H., Schüth F., Nanocasting: a versatile strategy for creating nanostructured porous materials, Advanced Materials 18 (2006) 1793–1805. | review | [DOI](https://doi.org/10.1002/adma.200600148) | not yet |
| R6 | Deng X., Chen K., Tüysüz H., Protocol for the nanocasting method: preparation of ordered mesoporous metal oxides, Chemistry of Materials 29 (2017) 40–52. | review | [DOI](https://doi.org/10.1021/acs.chemmater.6b02645) | not yet |
| R7 | Kruk M., Jaroniec M., Ko C. H., Ryoo R., Characterization of the porous structure of SBA-15, Chemistry of Materials (2000). | article on the effect of a parameter | [DOI](https://doi.org/10.1021/cm000164e) | not yet |
| R8 | Kruk M., Cao L., Pore size tailoring in large-pore SBA-15 silica synthesized in the presence of hexane, Langmuir 23 (2007) 7247–7254. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la0702178) | not yet |
| R9 | Candela-Noguera V., Amorós P., Aznar E., Marcos M. D., Martínez-Máñez R., Systematic study of the implications of calcination and solvent extraction of the surfactant in MCM-41-type mesoporous silica nanoparticles, prépublication SSRN, 2024. | article on the effect of a parameter | [DOI](https://doi.org/10.2139/ssrn.4698918) | not yet |

## Explanation

The material is formed in or around a template that imposes the size, shape and arrangement of the pores, and the template is then removed. Soft template: micelles or liquid-crystal phases of surfactants (CTAB) or block copolymers (P123, F127), around which the inorganic precursor condenses by cooperative self-assembly (MCM-41, SBA-15, KIT-6, 2–30 nm). Hard template (nanocasting): a preformed rigid porous solid (mesoporous silica, carbon, colloidal crystal, anodic alumina) is filled with a precursor converted in place, then dissolved (HF, NaOH) or burned, to give an inverse replica (CMK-3 carbon, mesoporous Co3O4 or NiO).

**What the grid covers.** Included: syntheses of mesostructured silicas and oxides in dilute solution with template removed (cooperative precipitation, possibly followed by hydrothermal aging), nanocasting in a mesoporous silica or carbon, colloidal (polystyrene or silica spheres) and biological templates removed afterwards. Excluded or to be combined: mesostructuring by evaporation (EISA, films, aerosols) is described by self_assembly, to be combined with templating if the template is removed; the precursor chemistry (water/TEOS ratio, catalyst) belongs to sol_gel; aging in an autoclave also belongs to hydrothermal; a template that remains in the product (composite) is not templating; pyrolysis of a carbon precursor in the template also belongs to pyrolysis_carbonization. The synthesis of the hard template itself is a separate route (often `precursor_preparation` or a templating route of the article), to be cited.

**Usual steps**: `dissolve`, then `stir`, then `add`, then `age`, then `hydrothermal_treatment`, then `filter`, then `wash`, then `dry`, then `calcine`, then `solvent_extraction`, then `impregnate`, then `etch`.

## Parameters

### Essential (16)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Exact nature of the template (surfactant, copolymer with its EOxPOyEOx composition, hard template and its source)**<br/>`template_identity` |  | dissolve | The chain length of a surfactant or the block sizes of a copolymer set the micelle diameter and hence that of the pores: CTAB gives 2–4 nm pores (MCM-41), P123 (EO20PO70EO20) 5–10 nm (SBA-15), F127 cubic cages. For a hard template, the silica used (SBA-15 or KIT-6, pore size, connectivity) determines whether the replica is a network of rods or a coherent solid. Articles name the commercial template but rarely its batch or, for a hard template, its own recipe and textural properties. | R1, R2, R4, R6 |
| **Hard template: pore diameter and volume, surface area, symmetry (measured)**<br/>`template_textural_properties` | nm | impregnate | The replica is the inverse of the template: the wall thickness of the silica becomes the pore diameter of the product, and the connectivity between channels (micropores of SBA-15, bicontinuous network of KIT-6) decides whether the replica holds as a single block. Deng et al. show that the aging temperature of the template changes these features and hence the replica. The N2 isotherms are needed, or at least the diameter, pore volume and surface area of the template used. | R6, R5, R7 |
| **Inorganic or carbon precursor (TEOS, sodium silicate, metal nitrate, sucrose…)**<br/>`precursor_identity` |  | add | With a soft template, the hydrolysis rate of the precursor must be compatible with that of assembly: too fast a precursor precipitates without mesostructure. In nanocasting, the solubility and melting point of the salt (hydrated nitrates melting around 50–60 °C) determine the impregnation mode and filling degree, and its decomposition must take place in the pores. The exact salt, with its hydration, is indispensable. | R6, R5, R4 |
| **Template concentration in the synthesis medium**<br/>`mass_concentration` | wt% | dissolve | The surfactant concentration places the system in a region of the phase diagram (spherical micelles, cylinders, lamellar phase); cooperative self-assembly nevertheless often operates below the concentration needed for a true liquid-crystal phase, hence the importance of giving it with the total volume. For SBA-15, one typically works around 2–4 wt% of P123. | R4, R2 |
| **Template / inorganic precursor molar (or mass) ratio**<br/>`molar_ratio_template_precursor` | mol/mol | add | This ratio sets the curvature of the organic-inorganic interface and hence the mesophase: in the M41S family, increasing the surfactant/silica ratio goes from hexagonal (MCM-41) to cubic (MCM-48) and then lamellar. For P123/TEOS, small deviations modify the order and wall thickness. It is often the only ratio given by mass, without the molar masses needed for conversion. | R1, R4, R3 |
| **Acidity or basicity of the medium (HCl, NaOH, NH3 concentration; pH)**<br/>`ph` | mol/L | dissolve | The assembly pathway depends on the charge of the species: MCM-41 forms in basic medium by the S+I− electrostatic interaction, SBA-15 in strongly acidic medium (HCl ≈ 2 mol/L, below the isoelectric point of silica) by an (S0H+)(X−I+) pathway. In this range pH no longer has meaning and it is the acid molarity that counts; it controls the assembly rate and grain morphology. Giving "acidic conditions" is not enough. | R3, R2, R4 |
| **Temperature of the assembly step (before aging)**<br/>`temperature` | °C | stir | The solubility of EO-PO copolymers depends strongly on temperature: below ≈ 30 °C P123 remains poorly micellized and order degrades; at 35–40 °C SBA-15 is obtained. Kruk and Cao form SBA-15 at 15 °C in the presence of hexane, with smaller pores and constrictions. The assembly temperature, distinct from that of aging, must be given and controlled. | R3, R8, R2 |
| **Aging temperature (often hydrothermal)**<br/>`temperature` | °C | age | This is the main lever on the pore size and microporosity of SBA-15: on going from 35 to 130 °C, the PEO chains withdraw from the walls, the primary pores enlarge (≈ 5 to 10 nm and more) and the intrawall micropores disappear, which changes the connectivity useful for nanocasting. Above about 140 °C order degrades. Aging in a closed bottle or in an autoclave must be distinguished. | R7, R8, R2 |
| **Soft template removal method (calcination, solvent extraction, ozone, plasma…)**<br/>`template_removal_method` |  | calcine | Calcination removes all the template but condenses the silanols and contracts the lattice (often 10–25%), extraction with acidified solvent keeps more silanols and pore size but leaves residual template. Candela-Noguera et al. compare the two on MCM-41 nanoparticles and show differences in condensation, porosity and degradation rate. The method therefore determines surface area, pores and surface chemistry. | R9, R7, R3 |
| **Template removal calcination temperature**<br/>`temperature` | °C | calcine | It must be hot enough to burn the template without leaving carbon (≈ 500–550 °C for P123 and CTAB), but each additional degree further condenses the silica and reduces the lattice, surface area and silanols. For an oxide formed with a soft template (TiO2, Nb2O5), crystallization on calcination can destroy the mesostructure: the temperature is then a compromise to be given exactly. | R2, R9, R4 |
| **Heating ramp of the removal calcination**<br/>`heating_rate` | °C/min | calcine | Template combustion is exothermic; a fast ramp creates local runaway and abrupt gas release that can crack grains or collapse pores. Reference protocols (Deng et al.) use ≈ 1 °C/min. Articles often give temperature and duration but not the ramp. | R6 |
| **Template extraction: solvent, added acid, temperature, duration, number of cycles**<br/>`solvent` |  | solvent_extraction | When the template is extracted (ethanol/HCl at reflux, NH4NO3 in ethanol for CTAB), the solvent, the presence of an ion exchanger, the temperature and the number of cycles determine the removal degree, which may remain partial. These conditions are needed to reproduce a silanol-rich surface intended for grafting. | R9, R7 |
| **Nanocasting: impregnation mode (incipient wetness, two solvents, melt, evaporation, solid-liquid)**<br/>`infiltration_method` |  | impregnate | The filling mode decides whether the precursor enters the pores or crystallizes outside: incipient wetness impregnation by pore volume, two-solvent method (hexane then aqueous solution), melt infiltration of nitrates, slow evaporation of an ethanolic solution. Lu and Schüth and Deng et al. describe these routes and their effect on replica quality (isolated particles or continuous network). | R5, R6 |
| **Nanocasting: precursor loading (precursor mass per template mass, or fraction of pore volume filled)**<br/>`mass_ratio_precursor_template` | g/g | impregnate | Insufficient filling gives isolated nanowires or a replica that collapses after dissolution of the template; an excess lets the precursor crystallize outside the pores as large non-porous particles. The target filling degree (often 20 to 50% of the pore volume per cycle, after decomposition shrinkage) must be calculable from the published data. | R6, R5 |
| **Nanocasting: precursor conversion temperature in the pores**<br/>`temperature` | °C | calcine | Decomposition of the salt in the pores (often 300–550 °C) sets the crystallinity of the replica; too hot, it makes the oxide migrate and grow outside the channels, too cold it leaves a poorly crystallized oxide that collapses at the dissolution step. For carbon replicas (CMK-3), this step is a carbonization under inert gas (900 °C) described by pyrolysis_carbonization. | R6, R5 |
| **Hard template removal: etching agent (HF, NaOH, KOH) and concentration**<br/>`molar_concentration` | mol/L | etch | Dilute HF (2–10 wt%) dissolves silica quickly and cold but attacks some oxides and requires heavy precautions; hot 2 mol/L NaOH or KOH is safer but can leave silicates or attack amphoteric oxides. Deng et al. adjust the pH of the KOH solution to 12 for some oxides. The agent and its concentration determine the purity and stability of the replica. | R6, R5 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Duration of the assembly step under stirring**<br/>`duration` | h | stir | The mesostructure appears within a few minutes to a few hours, but condensation of the walls continues; too short a duration before aging gives poorly condensed walls that contract more on calcination. Reference protocols use 20–24 h for SBA-15. | R6, R3 |
| **Aging time**<br/>`duration` | h | age | Kruk and Cao show that pore size increases mainly on the first day and then continues for several days, the distribution broadening beyond one day. The duration therefore modulates the effect of temperature and must be given with it. | R8, R7 |
| **Swelling agent or cosolvent (TMB, hexane, butanol) and ratio to the template**<br/>`swelling_agent` | mol/mol | add | A hydrocarbon solubilized in the micelle core (1,3,5-trimethylbenzene, hexane) swells the micelles and enlarges the pores up to 15–30 nm, at the expense of order; butanol turns SBA-15 into KIT-6 (cubic Ia3d). The amount and timing of addition change the mesophase; these additives are sometimes mentioned without quantity. | R8, R2, R6 |
| **Washing of the as-made solid before template removal (solvent, volume)**<br/>`wash_solvent` |  | wash | Kruk et al. show that washing as-made SBA-15 with water or ethanol removes a substantial part of the copolymer and already causes shrinkage of the structure; the washing volume changes the surface area and pore distribution. This washing, often described in one sentence ("washed with water"), therefore acts on the final texture. | R7 |
| **Number of impregnation-decomposition cycles**<br/>`repetitions` |  | impregnate | The decomposition of a nitrate into oxide strongly reduces the volume; several cycles are needed to reach sufficient filling and a coherent replica. The number of cycles changes the density of the replica walls and the amount of oxide outside the pores. | R6 |
| **Hard template removal: number of treatments, duration and temperature**<br/>`repetitions` |  | etch | A single treatment often leaves a few percent of Si in the replica, which distorts the specific surface area and activity; two or three successive treatments are common. The number, duration and temperature of each treatment are needed. | R6 |
| **Measured residual template (carbon by TGA, Si by EDS or ICP)**<br/>`residual_template` | wt% | dry | The amount of template remaining after calcination, extraction or etching controls accessible porosity and composition; it is the only way to check that a reproduction has properly removed the template. Rarely quantified in articles. | R7, R9, R6 |

<details>
<summary>What each source contributes (9)</summary>

- **R1**: Founding article of ordered mesoporous silicas (MCM-41) and of the liquid-crystal templating mechanism; role of the surfactant and calcination.
- **R2**: Founding article of SBA-15: P123 copolymer in acidic medium, calcination at 500 °C, pores of 46 to 300 Å, role of a swelling agent (TMB).
- **R3**: Systematic study of nonionic templates: effect of copolymer composition, acidity and temperature on the mesophase (SBA-11, -12, -15, -16) and the (S0H+)(X−I+) assembly pathway.
- **R4**: Reference review on soft templating: mechanisms (cooperative self-assembly, true liquid crystal), control of the mesophase by template/silica ratio, acidity, temperature, additives, and template removal.
- **R5**: Reference review of nanocasting (silicas, carbons, non-siliceous solids): choice of hard template, filling modes, conversion and removal.
- **R6**: Complete and annotated protocol: synthesis of the MCM-41, SBA-15, KIT-6 templates, impregnation, conversion of Co3O4, silica removal (HF, NaOH, KOH at adjusted pH), factors affecting each step. Serves as a checklist for nanocasting.
- **R7**: Shows that the primary mesopore size and microporosity of SBA-15 depend on the synthesis and aging temperature, and that washing with water or ethanol removes part of the template and contracts the structure.
- **R8**: Effect of the swelling agent (hexane), assembly temperature (15 °C) and temperature (40–130 °C) and duration of the thermal treatment on pore size (9.5 to 15 nm) and shrinkage on calcination.
- **R9**: Compares calcination at 400–550 °C and extraction (HCl/ethanol, NH4NO3/ethanol) of CTAB: removal efficiency, silica condensation, mesoporosity, degradation. Preprint: to be replaced by the published version if one exists.

</details>
