<!-- langues --><p align="center"><b>English</b> · <a href="../../../grilles/A_TRANCHER.md">Français</a> · <a href="../../es/grids/decisions.md">Español</a></p>

# Points for the user to settle

**All settled on 2026-12-14** by the user, in two rounds, using the decision artifact (36 grouped points, diagram, arguments for and against). Decisions applied to the grids by `grilles/appliquer_v2_1.py` (report: `grilles/journaux/v2_1_application.md`) and to the v2.1 format (`load.py`, `consignes/RUNBOOK_V2_1.md`). Codes T1 to T8 refer to the cross-cutting decisions in `audits/v2/decisions_v2_1.md`.

Questions raised while drafting the grids. Each point gives the agent's proposal; the decision is recorded here, then applied to the JSON grids.

## Batch 3 (sol-gel, templates, solid-state and thermal routes)

1. **Pechini and citrate route**: filed under `sol_gel`. Proposed boundary: `solution_combustion` if the resin ignites by itself, `sol_gel` if it is decomposed gradually. — **Decision (2026-12-14):** sol_gel; solution_combustion only if the article describes self-ignition.
2. **Room-temperature MOF/COF crystallization**: the vocabulary files it under `self_assembly`, but that grid does not cover it. Proposal: a dedicated method (the name `room_temperature_solution` was withdrawn as too vague). — **Decision (2026-12-14):** new method room_temperature_crystallization (solution, T ≤ 40 °C, no sealed vessel); skeleton grid to be written.
3. **Physical activation (CO2, steam)**: filed under `chemical_activation`, or a separate `physical_activation` method? — **Decision (2026-12-14):** separate physical_activation method; skeleton grid to be written.
4. **Final calcination**: not repeated in each method, described by `thermal_treatment`, which is added on; only `templating` keeps the template-removal calcination. — **Decision (2026-12-14):** final calcination and annealing described by thermal_treatment; the only exception is template removal in templating (T4).
5. **New action `reduce`** (reduction under a reducing gas); definition of `solvent_extraction` widened to the extraction of a template. — **Decision (2026-12-14):** reduce action created (chemical or under gas); solvent_extraction widened to template removal (T2).
6. **`yield`**: a property of the product, not a step parameter (to be harmonized across grids). — **Decision (2026-12-14):** yield is a result of the product, removed from the step grids and filed as an expected result (T3).
7. **`jar_fill_fraction`** for the milling jar, distinct from `fill_fraction` (autoclave). — **Decision (2026-12-14):** jar_fill_fraction distinct from fill_fraction.

## Batch 1 (liquid routes in sealed vessels and colloidal routes)

8. **Reagents**: `precursor_identity` and `reagent_purity` as grid cells, or mandatory fields of each reagent (orchestrator's proposal: reagent fields, as is done today for `amount`, `purity`, `supplier`)? — **Decision (2026-12-14):** reagent fields (identity, amount, purity, supplier), each with its quote.
9. **Duplicates to merge**: `mineralizer_concentration` / `base_concentration` / `precipitant_concentration`; `structure_directing_agent` / `template_or_additive`; `flow_rate` and `degassing`, already measurement settings, reused as step parameters? — **Decision (2026-12-14):** base_concentration merged into precipitant_concentration; mineralizer_concentration kept (hydrothermal); template_or_additive merged into structure_directing_agent; flow_rate and degassing reused (T6).
10. **Conditionally essential parameters** (e.g., `segmentation_fluid` in segmented flow, `cosurfactant`): add an "applicable if" attribute? Ties in with the "not applicable" state planned for v2.1. — **Decision (2026-12-14):** applicable_if attribute and a third state, not_applicable (T1).
11. **`thermal_decomposition`**: one grid with two regimes (solution / solid, flagged in the labels) or two grids? — **Decision (2026-12-14):** one grid, essential parameter decomposition_regime (solution / solid), regime-specific cells through applicable_if.
12. **ICTAC recommendations** (sample mass, gas flow rate, container) transposed from thermal analysis to materials preparation: to be validated. — **Decision (2026-12-14):** accepted as recommended (not essential), source marked source_transposee.
13. Only handbook found in the batch: Byrappa and Yoshimura (hydrothermal, paywalled). No dedicated background source for `solution_reflux`. — **Decision (2026-12-14):** noted; parameters without a source marked sans_source (T8).

## Batch 2 (solution routes at ambient pressure)

14. **`yield`** (same question as 6): batch 1 made it a grid cell, batch 2 did not; to be harmonized (proposal: a field of the route, not a step cell). — **Decision (2026-12-14):** same as 6 (T3).
15. **Action `reduce`** (same as 5, also proposed by this batch for graphene oxide): should it be created? — **Decision (2026-12-14):** same as 5 (T2).
16. **Borderline cases**: does a dopant at a few % fall under `precipitation` or `coprecipitation`? Does a precipitation by a base with a little plant extract fall under `green_synthesis`? Where should SILAR and electrophoretic deposition go (no grid today)? Coordination polymers and MOFs excluded from `polymerization`: to be confirmed. — **Decision (2026-12-14):** dopant < 5 at.% of the cations → precipitation (reagent with the dopant role); ≥ 2 cations above 5% → coprecipitation; green_synthesis if the extract is the only reducing or stabilizing agent; SILAR (1 article) and electrophoretic deposition (3) filed under solution_film_deposition; MOFs excluded from polymerization.
17. **Calcination and annealing** excluded from these grids, left to `thermal_treatment` (same as 4). — **Decision (2026-12-14):** same as 4 (T4).
18. **Reference types**: Koda 2003 (KI dosimetry in sonochemistry) and the IUPAC report on polyaniline counted as `norme`. — **Decision (2026-12-14):** types recommandation and note_technique added; 37 "standards" reclassified.
19. Three statements removed for lack of a source (optimal ultrasonic frequency, 2.5 nm/V pore spacing of anodic alumina, better monodispersity from reverse addition of citrate). No open-access handbook for green synthesis, sonochemistry, graphite oxidation or coprecipitation. — **Decision (2026-12-14):** noted (T8).

## Batch 4 (films, physical routes and transformations)

20. **Methods with very different variants** (PVD, solution deposition, exfoliation, ion exchange): sub-grids per variant, or one grid with "applicable if" parameters (same question as 10)? — **Decision (2026-12-14):** one grid per method, applicable_if parameters (T1).
21. **Reactor names**: `reactor_type` (CVD, ALD), `vessel_type`, `furnace_type`, `flow_reactor_type`: one name or several? — **Decision (2026-12-14):** a single reactor_type (vessel_type, furnace_type, flow_reactor_type merged); vessel material in vessel_material.
22. **Liquid/solid ratio**: `volume_ratio` (impregnation, solution volume / pore volume) and `liquid_solid_ratio` (mL/g): one name or two? — **Decision (2026-12-14):** two names: pore_volume_ratio (dimensionless, impregnation) and liquid_solid_ratio (mL/g).
23. **Control measurements in the grids** (growth per cycle in ALD, `actual_metal_loading`, `exchange_degree`, `conversion_degree`, `yield`): keep them as recommended parameters or move them to the results? — **Decision (2026-12-14):** control measurements moved to expected results (T3).
24. **Action `reduce`**: definition covering chemical reduction and reduction under gas (ties in with 5 and 15). New actions proposed: `laser_ablate`, `plasma_treat`, `intercalate`. — **Decision (2026-12-14):** reduce, intercalate, plasma_treat created; no laser_ablate (method laser_ablation, step irradiate).
25. Parameters with no source found: 4 electrode-ink parameters (`solution_film_deposition`), exchange capacity of clays, silane grafting. Townsend & Coker chapter (ion exchange in zeolites): title to be confirmed. — **Decision (2026-12-14):** noted (T8).

## Reference check by the orchestrator (2026-11-03)

299 references in the 41 method grids. Spot check of 8 references drawn at random (seed 11): all plausible (titles, authors, journals, years consistent); two without a DOI or little known confirmed by web search: Guo, Arafune, Teramae, Langmuir 29 (2013) 4404, DOI 10.1021/la400323f; Mimani and Patil, Materials Physics and Mechanics 4 (2001) 134 (full text in open access on ipme.ru). Full verification against Crossref from the PC (`grilles/verifier_dois.py`).

## Measurements, batch A (structure and microscopy)

26. **Size from XRD**: every Scherrer size filed as `crystallite_size`, and `particle_size` removed from the properties measurable by XRD (instruction to the extractors). — **Decision (2026-12-14):** every size derived from XRD (Scherrer, Williamson-Hall) filed as crystallite_size; particle_size removed from XRD; the quote keeps the author's wording.
27. **Extensions of the property → technique link**: `magnetic` in neutron diffraction, `crystallite_size` in PDF, `pore_diameter` in SAXS, `thickness_layers` and `aspect_ratio` in optical microscopy, `thickness_layers` in profilometry. — **Decision (2026-12-14):** all 6 extensions accepted.
28. **PDF fit**: create a `pdf_fit` property rather than filing Rw under `rietveld_fit`? — **Decision (2026-12-14):** no pdf_fit (2 articles out of 500): rietveld_fit becomes structure_fit, and the technique distinguishes PDF from Rietveld.
29. **Techniques without a grid**: XRR, EELS, EBSD, SANS, GISAXS, to be created if the corpus contains any. — **Decision (2026-12-14):** grid only if present in the corpus (EELS 4 articles, EBSD 2, SANS 1, XRR and GISAXS 0): none created for now.
30. **`host_microscope` (EDS)**: essential setting, or a link to the associated SEM/TEM measurement? — **Decision (2026-12-14):** host_microscope removed; linked_measurement field from the EDS measurement to the SEM/TEM measurement.
31. **Light elements in EDS** (C, N, O, outside ISO 22309): flag the contents as "semi-quantitative" at extraction? — **Decision (2026-12-14):** yes, automatic semi_quantitative marker for C, N, O, B, F in EDS.
32. Sources to be confirmed: year of Kisi & Howard (2008 or 2012); thresholds of 6,000 / 61,000 particles (ISO 13322, 2004 or 2014 edition); page numbers of Newbury & Ritchie 2013 and Beaucage 2004. — **Decision (2026-12-14):** added to the verification from the PC.

## Measurements, batch B (spectroscopies, composition, magnetism)

33. **Vocabulary names reused outside their definition**: `takeoff_angle` in XPS, `particles_counted` for single particles, `internal_standard` in NMR and ICP, `calibration_reference` (XAS, g in EPR, NMR), `magnification` for the Raman objective, `light_source` for PL excitation, `mobile_phase` and `flow_rate` for the carrier gas in GC: widen the definitions or create dedicated names? — **Decision (2026-12-14):** a name is reused only for the same quantity and the same unit; objective_magnification (Raman), excitation_source (PL), carrier_gas (GC), molecular_cross_section (BET), scherrer_constant (XRD) (T5).
34. **Duplicates between batches A and B**: `analysis_area` (EDS, XPS), `background_subtraction` (SAXS, XPS): a single name each. — **Decision (2026-12-14):** a single name each (T5).
35. **Missing properties**: g factor and spin concentration (EPR), total organic carbon; magnetization: suffixes `magnetic_Ms`, `magnetic_Hc`, `magnetic_TB` or separate properties? — **Decision (2026-12-14):** g_factor, spin_concentration, total_organic_carbon; saturation_magnetization, remanent_magnetization, coercivity, blocking_temperature (no suffixes).
36. **Reference type "technical note"** for manufacturers' notes (Shimadzu, Quantum Design), currently typed `revue` or `norme`. — **Decision (2026-12-14):** type note_technique (with 18).
37. Properties without a method source: `refractive_index`, `optical_conductivity` (UV-vis), `conductivity` and `hopping_attempt_frequency` (NMR), `dissipation_half_life`, `oxidation_state` by titration. Incomplete references (first authors only, reconstructed standard titles) listed in `donnees/journaux/lotB_mesures.md`. IUPAC recommendations (Kon 1989, Harris 2001 and 2008) cited from their abstracts, full texts not reachable from the cloud. — **Decision (2026-12-14):** noted (T8).
38. Incident: a script from the batch B agent renumbered the references of the 11 batch A grids; restored by the agent, checked by the orchestrator (identical to commit fc260cd9). — **Decision (2026-12-14):** nothing to decide.

## Measurements, batch C (texture, thermal, surface, transport, functional tests, calculation)

39. **Conditionally essential settings** (electrode rotation speed, Hall field, Hubbard U, light in photocatalysis, dialysis cut-off, N/P ratio): same question as 10, 20 and batch B. — **Decision (2026-12-14):** same as 10 (T1).
40. **Catch-all settings replaced**: `measurement_conditions` of `device_test` replaced by precise settings; `method` replaced by dedicated names for electrochemistry, mechanical testing and rheology (kept only where the vocabulary expects it). To be validated. — **Decision (2026-12-14):** accepted; method and analysis_method replaced by precise names (concentration_assay, probe_configuration, density_principle…); load.py rejects a setting value that mixes several units.
41. **Names reused outside their technique**: `active_area` (electrode area), `adsorbate` (solute), `carrier_gas_flow` (TGA gas), `calculation_constant` (molecular area σm), `flow_rate` (adsorption column): generalize or create dedicated names? — **Decision (2026-12-14):** rule T5: generalize if the quantity is the same, otherwise a dedicated name.
42. **Boundaries between techniques**: electrode impedance in a liquid electrolyte in `electrochemistry`, `impedance_spectroscopy` reserved for solids between contacts; CO2 isotherm at 273 K in `BET` (porosity) or `vapor_adsorption_test` (capacity); DTA and DSC filed under `TGA`. — **Decision (2026-12-14):** liquid electrolyte → electrochemistry, solid between contacts → impedance_spectroscopy; CO2 at 273 K according to what the article derives from it (micropores → BET, capacity or selectivity → vapor_adsorption_test); TGA renamed thermal_analysis (TGA, DTA, DSC).
43. **Reflection loss (`microwave_vna`)** defined as a property of a metal-backed layer of given thickness and filler loading, not of the powder. — **Decision (2026-12-14):** accepted; thickness and filler loading essential.
44. 8 new properties: `adsorption_selectivity`, `reducibility`, `surface_energy`, `sliding_angle`, `viscoelastic_modulus`, `yield_stress`, `apparent_quantum_yield`, `sensor_response`. Settings left without a source: gas sensors and photodetectors (`device_test`), limit of detection and Mott-Schottky (`electrochemistry`). The "in the vocabulary" test by prefix can be wrong (`yield_stress` taken for a derivative of `yield`): to be checked at integration. — **Decision (2026-12-14):** 8 properties accepted; the exact name and its synonyms take precedence over the precision suffix: `yield_stress`, now in the vocabulary, is no longer taken for a derivative of `yield`.
45. Checked by the orchestrator: ISO 23317:2025 exists (4th edition, June 2025, iso.org/standard/82119). — **Decision (2026-12-14):** nothing to decide.
