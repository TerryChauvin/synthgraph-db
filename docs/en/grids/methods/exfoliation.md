<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/exfoliation.md">Français</a> · <a href="../../../es/grids/methods/exfoliation.md">Español</a></p>

# Exfoliation of layered materials (liquid, mechanical, electrochemical, by intercalation)

`exfoliation` · [Back to method grids](README.md)

> A layered crystal (graphite, MoS2) is separated into very thin sheets.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 17 essential, 5 recommended |
| **Sources** | 10, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Nicolosi V., Chhowalla M., Kanatzidis M. G., Strano M. S., Coleman J. N., Liquid exfoliation of layered materials, Science 340, 1226419, 2013. | review | no link | not yet |
| R2 | Hernandez Y., Nicolosi V., Lotya M., Blighe F. M., Sun Z., De S., et al., Coleman J. N., High-yield production of graphene by liquid-phase exfoliation of graphite, Nature Nanotechnology 3(9), 563-568, 2008. | seminal article | [DOI](https://doi.org/10.1038/nnano.2008.215) | not yet |
| R3 | Coleman J. N., et al., Two-dimensional nanosheets produced by liquid exfoliation of layered materials, Science 331(6017), 568-571, 2011. | seminal article | [DOI](https://doi.org/10.1126/science.1194975) | not yet |
| R4 | Backes C., Szydłowska B. M., Harvey A., Yuan S., Vega-Mayoral V., Davies B. R., et al., Coleman J. N., Production of highly monolayer enriched dispersions of liquid-exfoliated nanosheets by liquid cascade centrifugation, ACS Nano 10(1), 1589-1601, 2016. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/acsnano.5b07228) | not yet |
| R5 | Paton K. R., Varrla E., Backes C., Smith R. J., Khan U., O'Neill A., et al., Coleman J. N., Scalable production of large quantities of defect-free few-layer graphene by shear exfoliation in liquids, Nature Materials 13(6), 624-630, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/nmat3944) | not yet |
| R6 | Novoselov K. S., Geim A. K., Morozov S. V., Jiang D., Zhang Y., Dubonos S. V., Grigorieva I. V., Firsov A. A., Electric field effect in atomically thin carbon films, Science 306(5696), 666-669, 2004. | seminal article | [DOI](https://doi.org/10.1126/science.1102896) | not yet |
| R7 | Eda G., Yamaguchi H., Voiry D., Fujita T., Chen M., Chhowalla M., Photoluminescence from chemically exfoliated MoS2, Nano Letters 11(12), 5111-5116, 2011. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/nl201874w) | not yet |
| R8 | Parvez K., Wu Z.-S., Li R., Liu X., Graf R., Feng X., Müllen K., Exfoliation of graphite into graphene in aqueous solutions of inorganic salts, Journal of the American Chemical Society 136(16), 6083-6091, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/ja5017156) | not yet |
| R9 | Backes C., Smith R. J., McEvoy N., et al., Coleman J. N., Edge and confinement effects allow in situ measurement of size and thickness of liquid-exfoliated nanosheets, Nature Communications 5, 4576, 2014. | article on the effect of a parameter | [DOI](https://doi.org/10.1038/ncomms5576) | not yet |
| R10 | Paredes J. I., Villar-Rodil S., Biomolecule-assisted exfoliation and dispersion of graphene and other two-dimensional materials: a review of recent progress and applications, Nanoscale 8(34), 15389-15413, 2016. | review | [DOI](https://doi.org/10.1039/c6nr02039a) | not yet |

## Explanation

A layered crystal (graphite, MoS2, WS2, h-BN, MXenes, clays, layered oxides, layered MOFs or COFs) is separated into sheets of one to a few layers by overcoming interlayer interactions: by shear or cavitation in a liquid whose surface energy is close to that of the material (liquid-phase exfoliation), by adhesive-tape cleavage (mechanical exfoliation), or by inserting ions or molecules between the layers followed by dispersion (chemical or electrochemical intercalation). The resulting dispersions are polydisperse in thickness and lateral size and are almost always sorted by centrifugation. The method gives sheets free of basal-plane defects (liquid route) or functionalized or metastable-phase sheets (intercalation routes, 1T-MoS2).

**What the grid covers.** Included: liquid-phase exfoliation by ultrasound (bath or probe) or by shear (rotor mixer), in a solvent or in water with surfactant, polymer or biomolecule; sorting by cascade centrifugation; mechanical exfoliation with adhesive tape; intercalation with n-butyllithium or other ions followed by dispersion in water; anodic or cathodic electrochemical exfoliation; delamination of MXenes after etching. Excluded: oxidation of graphite to graphite oxide (graphite_oxidation), even if exfoliation of the oxide follows, unless the article describes exfoliation as a distinct step; etching of the MAX phase into MXene is covered by an etch step of its own route; CVD growth of sheets (chemical_vapor_deposition); thermal exfoliation by thermal shock of an oxide (thermal_treatment); plasma exfoliation (plasma_synthesis).

**Usual steps**: `disperse`, then `intercalate`, then `exfoliate`, then `sonicate`, then `centrifuge`, then `wash`, then `filter`, then `dry`, then `anneal`, then `collect`.

## Parameters

### Essential (17)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Starting layered material: nature, origin (natural, synthetic), supplier, crystallite size, pretreatment**<br/>`layered_precursor` |  | disperse | The lateral size of the starting crystallites bounds that of the sheets, and their crystallinity, purity and any pretreatment (expanded graphite, annealing) change the exfoliation yield. Two MoS2 powders from different suppliers do not give the same dispersions. Articles often cite the material without particle size or grade. | R1, R2, R5 |
| **Initial concentration of layered material in the liquid**<br/>`mass_concentration` | mg/mL | disperse | The initial concentration (often 5 to 100 mg/mL) sets, together with the energy input, the concentration of sheets obtained and the yield; if too low, little material is exfoliated; if too high, the particles shield one another. In shear exfoliation, the production rate increases with the initial concentration according to an established scaling law. Not to be confused with the final concentration of the dispersion, which is a result. | R5, R2 |
| **Exfoliation liquid (NMP, DMF, IPA, water, water-alcohol mixtures)**<br/>`solvent` |  | disperse | Liquid exfoliation works when the surface energy of the solvent (or its Hansen solubility parameters) is close to that of the material, which cancels the energy cost of separating the layers: NMP for graphene, solvents with a Hildebrand parameter near 21 MPa^1/2 for MoO3. Water-alcohol mixtures (10 to 30% IPA or tert-butanol) can replace toxic solvents. Residual adsorbed solvent is hard to remove and modifies the measured properties. | R2, R3, R1 |
| **Surfactant, polymer or stabilizing biomolecule: nature and concentration**<br/>`dispersant` |  | disperse | In aqueous media, a surfactant (sodium cholate, SDS), a polymer or a biomolecule (proteins, DNA, polysaccharides) adsorbs on the sheets and stabilizes them by electrostatic or steric repulsion; its nature and concentration set the sheet concentration reached, and part of it remains on the product. Biomolecules are increasingly used for biomedical applications. | R10, R1 |
| **Ultrasound device: bath or probe, frequency, probe diameter, pulsed mode**<br/>`sonicator_type` |  | sonicate | A probe concentrates energy into a small volume and exfoliates much faster than a bath, but breaks the sheets more and may release titanium; in a bath, the energy depends on the position of the vial and the water level. Pulsed mode (on-off cycles) limits heating. The single word 'sonication' is not enough. | R1, R2 |
| **Ultrasound power or amplitude**<br/>`power` | W or % | sonicate | The power sets the intensity of cavitation, hence the exfoliation rate and the lateral fragmentation of the sheets: more power gives more exfoliated material but smaller sheets. A percentage amplitude only has meaning with the instrument model; the delivered (calorimetric) power is the transferable datum. It is missing from 25 of the 30 sonication steps in the v2 extractions. | R1, R2 |
| **Sonication or shear duration**<br/>`duration` | h | sonicate | The concentration of exfoliated sheets increases with duration, while their lateral size decreases by fragmentation: duration therefore sets the trade-off between yield and size. Durations from 1 to several tens of hours are common. | R1, R2, R4 |
| **Shear: rotor speed, rotor diameter, shear rate**<br/>`shear_rate` | rpm, mm, s^-1 | exfoliate | In shear exfoliation, sheets separate only above a local shear rate of about 10^4 s^-1, which depends on the rotor speed and diameter; production follows scaling laws in speed, duration, concentration and volume, which allows going from the laboratory to hundreds of liters. A speed without a diameter does not give the shear. | R5 |
| **Centrifugal acceleration (in g) of each sorting step**<br/>`centrifuge_rcf` | g | centrifuge | Centrifugation sets the size and thickness of the sheets retained: in a cascade with increasing speeds, each fraction collected between two speeds has a distinct mean size and thickness, up to dispersions enriched to 75% in WS2 monolayers. A speed in rpm without the rotor does not allow the acceleration in g to be calculated. The parameter is stated in about half of the centrifugations in the v2 extractions. | R4, R9 |
| **Duration of each centrifugation**<br/>`duration` | min | centrifuge | Together with the acceleration, the duration sets the sedimentation cut-off size; two protocols at the same speed but with different durations do not retain the same sheets. The centrifuge temperature also plays a part through the solvent viscosity. | R4 |
| **Fraction retained (supernatant, pellet between two speeds, proportion collected)**<br/>`fraction_collected` |  | centrifuge | Depending on whether one keeps the supernatant of a single centrifugation, the redispersed pellet or the fraction between two speeds, one obtains sheets of different sizes and thicknesses. Articles often write 'the supernatant was collected' without saying what proportion of the volume. Without this information, size-dependent properties (photoluminescence, edge activity) are not reproducible. | R4, R9 |
| **Intercalating agent: nature (n-butyllithium, alkylammonium salts, ions), concentration, ratio to the material**<br/>`intercalant` | mol/L or molar ratio | intercalate | Lithium intercalation transfers electrons to the sheet and switches MoS2 from the semiconducting 2H phase to the metallic 1T phase; the amount of lithium inserted sets this conversion fraction and the monolayer yield. n-Butyllithium is pyrophoric and requires a strictly inert atmosphere. The concentration and ratio to the material are often given, the amount actually inserted rarely. | R7 |
| **Intercalation duration**<br/>`duration` | h | intercalate | Lithium insertion into MoS2 is slow (often one to several days at room or moderate temperature); incomplete intercalation leaves multilayers, while prolonged or hot intercalation may decompose the material into Li2S and metal. | R7 |
| **Atmosphere for intercalation and exfoliation (glovebox, Ar)**<br/>`atmosphere` |  | intercalate | Organolithium reagents and intercalated compounds react violently with water and oxygen; the inert atmosphere is a condition for safety as much as for reproducibility. MXene or black phosphorus sheets also oxidize in air and in aerated water. | R7 |
| **Electrochemical exfoliation electrolyte: nature and concentration**<br/>`electrolyte_composition` | mol/L | exfoliate | In anodic exfoliation of graphite, the electrolyte anions (sulfate from 0.1 mol/L (NH4)2SO4, Na2SO4, K2SO4) intercalate, then gas evolution peels off the layers; the nature of the anion sets the yield, size and degree of oxidation of the sheets. In cathodic exfoliation, organic cations or lithium play this role. | R8 |
| **Applied voltage or current (and sequence, e.g. pre-soaking at low voltage)**<br/>`potential_current` | V or mA | exfoliate | The voltage (often +10 V in anodic mode, after a low-voltage step to wet the electrode) sets the intercalation rate and the oxidation of the sheets: if too high, it produces oxidized, defective sheets; the polarity chooses the mechanism (anions or cations). The geometry (electrode spacing, platinum counter electrode) completes the set point. | R8 |
| **Substrate for mechanical exfoliation (e.g. Si with 285 or 90 nm of SiO2) and tape used**<br/>`substrate` |  | exfoliate | In adhesive-tape cleavage, the deposition substrate and oxide thickness set the optical contrast used to spot monolayers, and adhesion to the substrate sets the size of the transferred sheets; the type of tape leaves more or less glue residue. These sheets of very high quality but in very small quantity are used to measure intrinsic properties. | R6 |

### Recommended (5)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Volume of liquid processed**<br/>`volume` | mL | disperse | At equal probe power, the energy delivered per unit volume decreases as the volume increases; in shear exfoliation, the volume enters the production scaling law (from a few hundred mL to hundreds of liters). It allows the power to be related to the volume. | R5 |
| **Temperature of the dispersion during sonication (cooling bath)**<br/>`temperature` | °C | sonicate | Sonication heats the dispersion strongly; cavitation is less effective when hot and solvents such as NMP degrade, leaving residues on the sheets. An ice bath or cooling circulation must be stated. | R1 |
| **Intercalation temperature**<br/>`temperature` | °C | intercalate | Temperature accelerates insertion but favors decomposition; it must be given with the duration for the degree of intercalation to be reproducible. | R7 |
| **Annealing after exfoliation (phase restoration, removal of solvent or surfactant)**<br/>`temperature` | °C | anneal | MoS2 sheets exfoliated with lithium are mostly in the metallic 1T phase; mild annealing gradually restores the semiconducting 2H phase, and above 300 °C the band-gap photoluminescence reappears. Annealing also removes adsorbed solvent or surfactant. The phase of the sheets measured therefore depends on this annealing. | R7 |
| **Washing of the sheets (removal of lithium, surfactant or electrolyte)**<br/>`wash_solvent` |  | wash | Residues of lithium, salts, surfactant or high-boiling solvent remain on the sheets and distort electrical, catalytic and biological measurements; the number of washing cycles or dialysis must be given. | R7, R8 |

## Results to record on the product

- Exfoliation yield (mass of dispersed sheets / mass of starting material) and monolayer fraction `yield` (wt%)

<details>
<summary>What each source contributes (10)</summary>

- **R1**: Background review of liquid-phase exfoliation (sonication, shear, intercalation, ion exchange) for graphene, dichalcogenides, boron nitride and oxides. Reference seen in reference lists (Science 340, 1226419); DOI not displayed on the pages consulted.
- **R2**: Founding article: exfoliation of graphite into monolayers in solvents whose surface energy is close to that of graphene (NMP), dispersions of about 0.01 mg/mL, monolayer yield of about 1 wt%.
- **R3**: Extends solvent exfoliation to MoS2, WS2, MoSe2, MoTe2, TaSe2, NbSe2, NiTe2, BN and Bi2Te3, which can be deposited as films or in composites.
- **R4**: Establishes cascade centrifugation to sort sheets by size and thickness and enrich WS2 dispersions up to 75% monolayers; spectroscopic metrics of size and thickness.
- **R5**: Shows that exfoliation with a high-shear mixer starts above a local shear rate of about 10^4 s^-1 and establishes production scaling laws up to hundreds of liters; applicable to BN and MoS2.
- **R6**: Founding article on obtaining few-layer graphite films by mechanical cleavage and characterizing them electrically (free access after registration with the publisher).
- **R7**: Shows that exfoliation by lithium intercalation produces a metastable metallic phase and that mild annealing restores the semiconducting phase, with photoluminescence returning above 300 °C.
- **R8**: Rapid electrochemical exfoliation of graphite in aqueous solutions of inorganic salts ((NH4)2SO4, Na2SO4, K2SO4); effect of the electrolyte and voltage on sheet yield and quality.
- **R9**: Relates the extinction spectrum of an MoS2 dispersion to the concentration, mean lateral size and mean thickness of the sheets: makes it possible to check the effect of centrifugation sorting.
- **R10**: Review of additives (surfactants, biomolecules) that aid exfoliation and colloidal stabilization of 2D materials in aqueous media, and of their effects on applications.

</details>
