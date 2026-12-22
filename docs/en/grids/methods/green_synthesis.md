<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/green_synthesis.md">Français</a> · <a href="../../../es/grids/methods/green_synthesis.md">Español</a></p>

# Green synthesis with a biological extract

`green_synthesis` · [Back to method grids](README.md)

> An extract of a plant, alga or microorganism serves as reducing and stabilizing agent.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 13 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | S. Iravani, Green synthesis of metal nanoparticles using plants, Green Chemistry 13, 2638–2650, 2011. | review | [DOI](https://doi.org/10.1039/C1GC15386B) | not yet |
| R2 | A. K. Mittal, Y. Chisti, U. C. Banerjee, Synthesis of metallic nanoparticles using plant extracts, Biotechnology Advances 31(2), 346–356, 2013. | review | [DOI](https://doi.org/10.1016/j.biotechadv.2013.01.003) | not yet |
| R3 | S. Ahmed, M. Ahmad, B. L. Swami, S. Ikram, A review on plants extract mediated synthesis of silver nanoparticles for antimicrobial applications: a green expertise, Journal of Advanced Research 7(1), 17–28, 2016. | review | [DOI](https://doi.org/10.1016/j.jare.2015.02.007) | not yet |
| R4 | S. Drummer, T. Madzimbamuto, M. Chowdhury, Green synthesis of transition-metal nanoparticles and their oxides: a review, Materials 14(11), 2700, 2021. | review | [DOI](https://doi.org/10.3390/ma14112700) | not yet |
| R5 | Y. Xia, Y. Xiong, B. Lim, S. E. Skrabalak, Shape-controlled synthesis of metal nanocrystals: simple chemistry meets complex physics?, Angewandte Chemie International Edition 48(1), 60–103, 2009. | review | [DOI](https://doi.org/10.1002/anie.200802248) | not yet |

## Explanation

Synthesis of metal (Ag, Au, Pd, Cu) or oxide (ZnO, CuO, Fe3O4, NiO) nanoparticles in which a biological extract, most often an aqueous or alcoholic plant extract, more rarely a microorganism, alga or biomolecule, acts as reducing, complexing or stabilizing agent. The polyphenols, flavonoids, terpenoids, proteins and sugars in the extract reduce the cation or complex it before precipitation and remain adsorbed on the particles. Preparation of the extract is part of the synthesis: its composition, poorly defined and varying with species, organ, season and extraction, is the leading source of irreproducibility. Usual range: room temperature to 90 °C, atmospheric pressure.

**What the grid covers.** Included: preparation of the extract (collection, pretreatment, extraction, filtration, storage, assay) when described in the article, then reaction of the extract with the metal salt, separation and drying; syntheses using microorganisms or isolated biomolecules as reducing agent. Extract preparation may also be placed in a separate precursor_preparation route: the grid then applies to the pair. Excluded: synthetic chemical reducing agent (chemical_reduction), precipitation by a base alone even in the presence of a small amount of extract (precipitation or coprecipitation, to be decided by the user), carbonization of biomass (pyrolysis_carbonization), mineralization by living organisms (biomineralization), subsequent calcination (action calcine, method thermal_treatment).

**Usual steps**: `collect`, then `wash`, then `dry`, then `grind`, then `solvent_extraction`, then `filter`, then `store`, then `dissolve`, then `mix`, then `adjust_ph`, then `heat`, then `react`, then `centrifuge`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Biological source: species (full botanical name) or strain, organ used**<br/>`biological_source` |  | collect | The nature and content of reducing agents (polyphenols, flavonoids, terpenoids, proteins) vary from one species, variety and organ (leaf, bark, fruit, seed, peel) to another: two 'neem leaf' extracts from different cultivars do not reduce the same salt at the same rate. The vernacular name alone is not enough; the Latin name, the organ and, for a microorganism, the strain with its collection number are needed. | R1, R2, R4 |
| **Extraction solvent (water, ethanol, methanol, mixture)**<br/>`solvent` |  | solvent_extraction | The solvent selects the families extracted: water extracts sugars, proteins and water-soluble polyphenols; ethanol or methanol extract more flavonoids and terpenoids. It changes the reducing power of the extract and the organic corona of the particles. It is usually given. | R2, R4 |
| **Material/extraction solvent ratio**<br/>`solid_to_liquid_ratio` | g/mL | solvent_extraction | The ratio of material mass to solvent volume sets the extract concentration, hence the amount of reducing agent supplied per milliliter; without it, the extract volumes in the protocol have no chemical meaning. Usual values range from 1 to 20 g per 100 mL. Often given, but sometimes for fresh material without saying so. | R3, R4 |
| **Extraction temperature**<br/>`temperature` | °C | solvent_extraction | Boiling extracts more but degrades part of the polyphenols; maceration at room temperature gives a different extract. The extraction temperature therefore varies the reducing power of an extract of the same origin. Often given ('boiled for 10 min'), sometimes only by the word 'decoction'. | R4 |
| **Extraction duration**<br/>`duration` | min | solvent_extraction | Together with temperature, duration sets the degree of extraction and the degradation of the reducing molecules; a 10 min boiling extraction and a 24 h maceration are not interchangeable. It is present in most articles that describe the extraction. | R4 |
| **Metal salt (nature, hydration)**<br/>`precursor_identity` |  | dissolve | The salt sets the cation and its counter-ion; for oxides (ZnO from zinc acetate or nitrate), the counter-ion changes the hydrolysis rate and morphology. The hydrated form determines the actual amount weighed. Always given, often without hydration. | R4, R3 |
| **Metal salt concentration**<br/>`molar_concentration` | mmol/L | dissolve | The salt concentration (often 1 mmol/L for AgNO3) acts on particle size, shape and stability together with pH, temperature and extract amount. Too high a concentration relative to the amount of reducing agent leaves unreduced salt or gives aggregates. | R3, R4 |
| **Extract/metal solution volume ratio**<br/>`volume_ratio` | mL/mL | mix | This is the quantity authors vary most often: more extract brings more reducing and stabilizing agent, which speeds up reduction and generally decreases size, up to an excess that favors aggregation. Without the extract concentration (material/solvent ratio), this ratio remains relative. | R3, R4 |
| **pH of the reaction mixture**<br/>`ph` |  | adjust_ph | pH changes the protonation state of polyphenols (phenolates reduce much faster), the speciation of the cation and the surface charge: a basic pH speeds up reduction and gives smaller silver particles, and for oxides it is often the addition of base that causes precipitation. Reviews rank it among the major factors; it is often adjusted without a precise value or not measured. | R4, R3 |
| **Reaction temperature**<br/>`temperature` | °C | react | Temperature accelerates reduction and nucleation; at room temperature, formation of silver particles may take hours, at 60–90 °C a few minutes, with different sizes. It is cited with pH and concentration as a main factor of size and shape. | R4, R1 |
| **Reaction duration**<br/>`duration` | min | react | Reduction by extract is slow and gradual; duration sets conversion and ripening. Many articles follow the plasmon band by UV-visible and stop when it no longer grows: this criterion should be recorded with the duration. | R3 |

### Recommended (13)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Origin, harvest date, identification and voucher specimen**<br/>`source_collection` |  | collect | Plant composition varies with region and season, which limits the reproducibility of green syntheses; a place, a harvest date and a herbarium specimen or identification by a botanist make it possible to find comparable material again. Articles often indicate a local market or a campus without a date. | R2, R4 |
| **Pretreatment of the material (washing; drying: mode, temperature, duration; grinding, particle size)**<br/>`source_pretreatment` |  | dry | Sun, shade or oven drying degrades heat-sensitive polyphenols to a greater or lesser extent; grinding and particle size set the extraction surface. Fresh and dried material do not give the same extract at equal mass (water content). Pretreatment is often summarized as 'dried and ground'. | R4, R2 |
| **Extraction technique (decoction, maceration, Soxhlet, ultrasound, microwaves)**<br/>`extraction_technique` |  | solvent_extraction | The extraction mode (stirring, reflux, Soxhlet, ultrasound) changes the extraction yield and composition at equal temperature and duration; ultrasound- or microwave-assisted extractions are faster and less degrading. Often implicit in the text. | R4 |
| **Clarification of the extract (filter paper, membrane, centrifugation)**<br/>`extract_filtration` |  | filter | Plant debris or organic colloids left in the extract act as seeds, become incorporated into the product and distort analyses (FTIR, TGA). The type of filter (Whatman No. 1, 0.45 µm membrane) or centrifugation is generally given and should be recorded. | R3 |
| **Storage of the extract (temperature, time before use)**<br/>`extract_storage` |  | store | Polyphenols oxidize and the extract ferments at room temperature: an extract kept for a week at 4 °C no longer has the same reducing power as a fresh one. Articles often say 'kept in the refrigerator' without a duration. | R4 |
| **Characterization of the extract (total polyphenol content, dry matter, phytochemical screening)**<br/>`extract_standardization` | mg/mL | store | Without an assay, the amount of reducing agent supplied remains unknown and syntheses cannot be compared; a total polyphenol content (Folin-Ciocalteu), dry matter per milliliter or a chromatographic profile make the extract standardizable. Reviews stress this lack of characterization, which articles rarely address beyond a qualitative screening. | R4, R1 |
| **Order and mode of addition (extract into salt, or the reverse; dropwise)**<br/>`addition_order` |  | mix | Adding the extract dropwise to the salt maintains an excess of cation at the start, the reverse an excess of reducing agent; as in any reduction, this changes the number of nuclei. Often implicit. | R5 |
| **Reaction endpoint criterion (color change, plateau of the plasmon band)**<br/>`reaction_endpoint` |  | react | The color change (yellow-brown for silver, red for gold) and the plateau of the plasmon band serve as stopping criteria; they indicate when conversion is judged complete. Without a criterion or duration, the protocol cannot be stopped at the same stage. | R3, R1 |
| **Stirring during the reaction**<br/>`stirring_speed` | rpm | react | Stirring homogenizes the mixture of an often viscous, colored extract; some protocols leave it to stand in the dark, others stir, with different kinetics. The value is often missing. | R4 |
| **Light exposure (dark, sunlight, lamp)**<br/>`irradiation` |  | react | Reduction of silver by extracts is photo-assisted: exposure to sunlight speeds up the reaction, darkness slows it and avoids uncontrolled photoreduction. The words 'in the dark' or 'in sunlight' should be recorded. | R3 |
| **Separation: centrifugation speed (or acceleration) and duration**<br/>`centrifuge_speed` | rpm | centrifuge | Centrifugation recovers the particles and part of the organic matter of the extract; if too weak, it loses the fines, and organic debris sediments with the particles. The acceleration in g is more transferable than the speed. | R3 |
| **Solvent and number of washes**<br/>`wash_solvent` |  | wash | Washing determines the amount of organic matter from the extract that stays on the surface; yet this corona carries part of the reported antibacterial or antioxidant activity. Insufficient washing also distorts elemental analysis and the mass of nanoparticles tested. | R4 |
| **Drying temperature**<br/>`temperature` | °C | dry | Oven drying chars or partially degrades the organic corona above 100 °C and may aggregate the particles; freeze-drying preserves it. For oxides, subsequent calcination falls under the calcine action. | R4 |

## Results to record on the product

- Yield (product mass, salt conversion) `yield` (%)

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Highly cited critical review of the plants used and of the mechanisms of nanoparticle formation by plant extracts; background of the grid. No handbook devoted to green synthesis was found.
- **R2**: Review of reducing metabolites (alkaloids, phenols, terpenoids) and synthesis conditions; source for the biological source and extraction solvent.
- **R3**: Open-access review of silver syntheses with plant extracts: extract preparation, extract/salt ratios, UV-visible monitoring, separation. The excerpts consulted did not detail the effect of pH and temperature.
- **R4**: Open-access review of the green synthesis of transition metals and their oxides: effect of concentration, temperature, pH and calcination, variability of extracts.
- **R5**: General framework of reduction in solution (nucleation, growth, role of addition order and rate) applicable to biological reducing agents.

</details>
