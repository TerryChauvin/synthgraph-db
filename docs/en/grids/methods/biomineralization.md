<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/biomineralization.md">Français</a> · <a href="../../../es/grids/methods/biomineralization.md">Español</a></p>

# Biomineralization and biomimetic mineralization

`biomineralization` · [Back to the method grids](README.md)

> A mineral forms under conditions close to those of living systems, with an organism or a molecule guiding it.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 8 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | T. Kokubo, H. Takadama, How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27(15), 2907–2915, 2006. | seminal article | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | not yet |
| R2 | ISO 23317:2025, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials, Organisation internationale de normalisation, 2025 (remplace ISO 23317:2014). | standard | [link](https://www.iso.org/standard/82119.html) | not yet |
| R3 | F. Baino, S. Yamaguchi, The use of simulated body fluid (SBF) for assessing materials bioactivity in the context of tissue engineering: review and challenges, Biomimetics 5(4), 57, 2020. | review | [DOI](https://doi.org/10.3390/biomimetics5040057) | not yet |
| R4 | P. Habibovic, F. Barrère, C. A. van Blitterswijk, K. de Groot, P. Layrolle, Biomimetic hydroxyapatite coating on metal implants, Journal of the American Ceramic Society 85(3), 517–522, 2002. | article on the effect of a parameter | [DOI](https://doi.org/10.1111/j.1151-2916.2002.tb00126.x) | not yet |
| R5 | M. J. Olszta, X. Cheng, S. S. Jee, R. Kumar, Y.-Y. Kim, M. J. Kaufman, E. P. Douglas, L. B. Gower, Bone structure and formation: a new perspective, Materials Science and Engineering R: Reports 58(3–5), 77–116, 2007. | review | [DOI](https://doi.org/10.1016/j.mser.2007.05.001) | not yet |
| R6 | S. V. Dorozhkin, Calcium orthophosphates (CaPO4): occurrence and properties, Progress in Biomaterials 5, 9–70, 2016 (en ligne 2015). | review | [DOI](https://doi.org/10.1007/s40204-015-0045-z) | not yet |

## Explanation

Formation of a mineral (apatite and other calcium phosphates, calcium carbonate, silica, iron oxides) under conditions close to physiological ones, either by a biological system (cells, bacteria, enzymes, proteins, collagen matrix) or by a metastable solution mimicking a biological fluid (simulated body fluid, SBF) on a substrate or template. Supersaturation is low and nucleation heterogeneous, guided by the surface chemistry of the substrate, by macromolecules or by amorphous precursors; the products are carbonated apatite layers, mineral-matrix composites and particles of controlled morphology. Range: 20–40 °C, pH 7–7.6, atmospheric pressure, durations from a few hours to several weeks.

**What the grid covers.** Included: biomimetic apatite coating by soaking in an SBF (single or concentrated), intra- and extrafibrillar mineralization of collagen (including the polymer-induced liquid-precursor process), precipitation of calcium carbonate induced by bacteria or enzymes (urease), mineralization in cells or hydrogels. Excluded: the bioactivity test by immersing an already made material in an SBF (measurement technique SBF_immersion, not a synthesis), precipitation of hydroxyapatite by a base at high pH (precipitation), the hydrothermal or sol-gel route, synthesis with a reducing plant extract (green_synthesis).

**Usual steps**: `polish`, then `etch`, then `functionalize`, then `dissolve`, then `adjust_ph`, then `add`, then `transfer`, then `age`, then `wash`, then `dry`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Mineralizing solution (SBF type or recipe, ionic concentrations, order of dissolution)**<br/>`mineralizing_solution` | mmol/L | dissolve | SBF recipes differ (Kokubo's "corrected" SBF, revised SBF, buffer-free solutions, culture media) in their Ca²⁺, HPO4²⁻, HCO3⁻ and Mg²⁺ concentrations, which changes the supersaturation with respect to apatite and the deposition rate; the order of dissolution of the salts and the pH adjustment at 36.5 °C prevent precipitation during preparation. Articles often write "SBF prepared according to Kokubo" without saying which version. | R1, R2, R3 |
| **Concentration factor of the solution (1×, 1.5×, 5×, 10× SBF)**<br/>`solution_concentration_factor` |  | dissolve | Rapid biomimetic coatings use solutions several times more concentrated than plasma to deposit a layer in hours rather than weeks: the deposited phase (apatite, octacalcium phosphate, amorphous phosphate), its crystallinity and adhesion change with this factor. Two-step processes chain a concentrated seeding solution and then a growth solution. | R4, R3 |
| **Buffer (Tris/HCl, HEPES, none) and concentration**<br/>`buffer` | mmol/L | adjust_ph | The buffer keeps the pH close to 7.4; Tris weakly complexes calcium and its pKa depends strongly on temperature, HEPES behaves differently, and an unbuffered solution drifts through CO2 loss. Changing the buffer changes the deposit. Often left implicit in the recipe. | R3, R1 |
| **pH of the solution (and temperature at which it is adjusted)**<br/>`ph` |  | adjust_ph | The supersaturation with respect to apatite rises very quickly with pH: a few tenths of a unit above 7.4 are enough to cause homogeneous precipitation in the solution instead of deposition on the substrate. The pH must be adjusted at the temperature of use (36.5 °C for SBF), which articles rarely specify. | R2, R3 |
| **Substrate or template (metal, bioactive glass, polymer, collagen, hydrogel, cells)**<br/>`substrate` |  | transfer | Heterogeneous nucleation depends on the surface groups (Ti–OH, Si–OH, carboxylates, phosphates) and on charge: without a suitable functional group, a metal or polymer does not become coated in a dilute solution. For an organic template (collagen fibrils), its nature, density and degree of crosslinking govern intrafibrillar mineralization. | R1, R5, R4 |
| **Substrate pretreatment (polishing, pickling, alkali and heat treatment, functionalization)**<br/>`substrate_cleaning` |  | etch | Treating titanium with concentrated NaOH and then heating it, or functionalizing with carboxyl or phosphate groups, creates the sites that trigger apatite nucleation; without this pretreatment, the same substrate stays bare in the same SBF. The concentrations, temperatures and durations of these treatments are to be recorded as a step in their own right. | R1, R4 |
| **Immersion or incubation temperature**<br/>`temperature` | °C | age | The solubility of calcium phosphates decreases as temperature rises, so supersaturation increases; SBF is defined at 36.5 °C, and immersion at 37 °C versus room temperature changes the deposition rate. Ovens and baths must be specified. | R2, R1 |
| **Ratio of solution volume to sample surface area**<br/>`solution_volume_to_area` | mL/mm² | transfer | A small amount of solution becomes depleted in ions and its pH drifts, especially in contact with materials that release ions; the standard and Kokubo's recommendations set the volume according to the surface area (Vs = Sa/10, Vs in mL and Sa in mm²). Porous or powdered materials, with large surface areas, fall outside the scope of this rule. The volume is often given, the surface area rarely. | R2, R1, R3 |
| **Immersion or incubation duration**<br/>`duration` | j | age | The layer goes through an induction period, nucleation and then growth that thickens it; a few hours in a concentrated solution, one to four weeks in single SBF. The phase and crystallinity change with duration (amorphous phosphate then apatite). Always given. | R1, R4 |
| **Solution renewal (frequency) or circulation**<br/>`solution_renewal` | h | age | Renewing the solution every 24 to 48 h compensates for calcium and phosphate depletion and pH drift; continuous circulation (dynamic regime) comes closer to in vivo conditions and changes the layer formed. Without this information, a two-week immersion is not reproducible. Often omitted. | R3, R1 |

### Recommended (8)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Control additive (polyaspartate, non-collagenous proteins, citrate, Mg²⁺) and concentration**<br/>`growth_modifier` |  | dissolve | An acidic polyelectrolyte (polyaspartate) stabilizes a liquid amorphous precursor that infiltrates the collagen fibrils before crystallizing: this is what enables intrafibrillar mineralization; Mg²⁺ and citrate inhibit or direct crystallization. Essential when present, with its molar mass and concentration. | R5, R6 |
| **Biological agent (bacterial strain, cell line, enzyme: nature, concentration, culture medium)**<br/>`biological_agent` |  | add | When mineralization is induced by an organism or an enzyme (ureolytic bacterium, osteoblasts, urease), the strain or line, the cell density or enzyme activity and the medium set the rate of ion production and the deposition site. Not applicable for SBF alone; essential for a biological route. | R6, R5 |
| **Hydrodynamic regime (static, stirred, under flow)**<br/>`stirring_speed` | rpm | age | Under static conditions, precipitates formed in the solution settle on the upper face of the sample and can be mistaken for a layer formed by surface nucleation; stirring or flow homogenizes the solution. The position of the sample (vertical, face down) and the regime must be noted. | R3 |
| **Vessel (polyethylene, polystyrene, glass) and closure**<br/>`reactor_type` |  | age | Glass releases silicate and offers nucleation sites that consume the ions of the solution; the recommendations call for closed plastic vessels, which also limit CO2 exchange with air. Rarely specified. | R1, R2 |
| **Incubation atmosphere (air, 5% CO2, closed flask)**<br/>`atmosphere` |  | age | The carbonate-bicarbonate system of the solution equilibrates with atmospheric CO2: an open flask loses CO2 and its pH rises, a 5% CO2 incubator stabilizes it. The atmosphere therefore governs the carbonation of the apatite and the pH drift. Often implicit. | R3 |
| **Monitoring of the solution (pH, Ca and P concentrations during immersion)**<br/>`solution_monitoring` |  | age | Monitoring the pH and the calcium and phosphate concentrations shows whether the solution has become depleted or has precipitated in the bulk, which distinguishes true surface growth from a deposit of precipitates. It is one of the checks recommended for interpreting a layer. | R3, R2 |
| **Rinsing after removal (deionized water, gentle)**<br/>`wash_solvent` |  | wash | A gentle rinse with deionized water removes the salts of the solution without tearing off a still weakly adherent layer; a vigorous rinse or one with ethanol changes the measured mass and thickness. Often mentioned without detail. | R2 |
| **Drying temperature**<br/>`temperature` | °C | dry | Hydrated calcium phosphates (octacalcium phosphate, brushite) and amorphous phosphate transform or dehydrate on hot drying; drying at room temperature or in a desiccator preserves the phase formed. Organic composites often require freeze-drying. | R6 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference article on SBF: composition, preparation, volume/surface ratio, correlation between apatite formation in vitro and bioactivity in vivo; basis for the mineralizing solution and the immersion conditions. Its predictive value is debated (Bohner et al.).
- **R2**: Standard for SBF preparation and the apatite-formation test on bulk materials; excludes porous and particulate materials. Only the catalog entries were seen.
- **R3**: Open-access review of SBF formulations and test parameters (formulation, circulation, renewal, geometry, buffer) and their effects; main source for the solution and regime parameters.
- **R4**: Two-step biomimetic coating (supersaturated seeding solution then growth solution) on porous titanium and tantalum; source for the concentration factor and the substrate. Copy in an institutional repository.
- **R5**: Review of collagen mineralization and of the polymer-induced liquid-precursor (PILP) process: role of the template and of polyanionic additives in intrafibrillar mineralization.
- **R6**: Open-access review of calcium phosphates (phases, solubilities, stability, biomineralization); source for the hydrated phases and additives.

</details>
