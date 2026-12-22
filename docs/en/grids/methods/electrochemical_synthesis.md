<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/electrochemical_synthesis.md">Français</a> · <a href="../../../es/grids/methods/electrochemical_synthesis.md">Español</a></p>

# Electrochemical synthesis (electrodeposition, anodization, electrosynthesis)

`electrochemical_synthesis` · [Back to method grids](README.md)

> A current or a potential makes the material grow on an electrode (electrodeposition, anodization).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 13 recommended |
| **Sources** | 6, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | M. Paunovic, M. Schlesinger, Fundamentals of Electrochemical Deposition, 2nd edition, John Wiley & Sons, 2006 (ISBN 978-0-471-71221-3). | reference book | [link](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0471712213,descCd-authorInfo.html) | not yet |
| R2 | G. H. A. Therese, P. V. Kamath, Electrochemical synthesis of metal oxides and hydroxides, Chemistry of Materials 12(5), 1195–1204, 2000. | review | [DOI](https://doi.org/10.1021/cm990447a) | not yet |
| R3 | I. Gurrappa, L. Binder, Electrodeposition of nanostructured coatings and their characterization — a review, Science and Technology of Advanced Materials 9(4), 043001, 2008. | review | [DOI](https://doi.org/10.1088/1468-6996/9/4/043001) | not yet |
| R4 | P. Roy, S. Berger, P. Schmuki, TiO2 nanotubes: synthesis and applications, Angewandte Chemie International Edition, 2011. | review | [link](https://www.sigmaaldrich.com/CZ/en/tech-docs/paper/473880) | not yet |
| R5 | H. Masuda, K. Fukuda, Ordered metal nanohole arrays made by a two-step replication of honeycomb structures of anodic alumina, Science 268, 1466, 1995. | seminal article | no link | not yet |
| R6 | J. Heinze, B. A. Frontana-Uribe, S. Ludwigs, Electrochemistry of conducting polymers — persistent models and new concepts, Chemical Reviews 110(8), 4724–4771, 2010. | review | [DOI](https://doi.org/10.1021/cr900226k) | not yet |

## Explanation

Formation of a material by electron transfer at an electrode under an imposed potential or current: cathodic reduction of cations to metal or alloy (electrodeposition), precipitation of a hydroxide or oxide by electrochemical generation of base at the cathode (reduction of nitrates, water or O2), anodic oxidation of a metal into a compact or porous oxide (anodization of aluminum or titanium), anodic deposition of oxides, electropolymerization. The amount formed follows Faraday's law to within the efficiency; the morphology depends on overpotential, current density, mass transport and bath chemistry. Usual range: 0–90 °C, atmospheric pressure, aqueous, organic or ionic-liquid electrolytes.

**What the grid covers.** Included: potentiostatic, galvanostatic, pulsed or cyclic-voltammetry electrodeposition; electrogeneration of base; one- or two-step anodization; electropolymerization (pyrrole, aniline, EDOT) on an electrode; electrosynthesis in solution (particles formed by anodic dissolution). Excluded: electroless deposition by chemical reduction (chemical_reduction or chemical_bath_deposition), electrophoretic deposition of preformed particles (to be flagged, see log), activation or cycling of an already formed electrode before measurement (action electrochemical_conditioning), oxidative chemical polymerization (polymerization), subsequent annealing (action anneal, method thermal_treatment), fabrication of the test electrode (device_fabrication).

**Usual steps**: `polish`, then `etch`, then `wash`, then `dissolve`, then `degas`, then `electrodeposit`, then `dry`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Cell configuration (2 or 3 electrodes, separate compartment or not, volume)**<br/>`cell_configuration` |  | electrodeposit | In a three-electrode setup, the potential of the working electrode is known; in a two-electrode setup (anodization, galvanostatic electrodeposition), only the total voltage is, and it includes the ohmic drop and the counter-electrode potential. A separate compartment prevents counter-electrode products (O2, Cl2, protons) from contaminating the deposit. Articles often omit the number of electrodes in anodization. | R1, R2 |
| **Working electrode or substrate (nature, crystalline state, thickness)**<br/>`substrate` |  | electrodeposit | The nature of the substrate sets nucleation (nucleation overpotential, epitaxy, adhesion) and, in anodization, it is the metal itself that is converted: the purity of the aluminum or titanium (99.99% versus an alloy) changes the pore order and the oxide composition. The substrate is almost always named, its purity less often. | R1, R5, R4 |
| **Exposed geometric area of the working electrode**<br/>`electrode_area` | cm² | electrodeposit | Without the area, an imposed current cannot be converted into current density, which is the quantity that governs morphology, and a deposited mass cannot be converted into areal loading. The masked part (tape, resin) must be excluded. Often missing when the author gives a current in mA. | R1, R3 |
| **Surface preparation (polishing, degreasing, pickling, electropolishing, activation)**<br/>`substrate_cleaning` |  | polish | A native oxide layer or organic contamination blocks nucleation and gives a non-adherent deposit or islands; in aluminum anodization, prior electropolishing determines pore order. The steps (SiC paper, diamond paste, acetone, dilute HCl, electropolishing in HClO4/ethanol) are often given, but without durations or concentrations. | R1, R5 |
| **Reference electrode (nature, filling solution, bridge)**<br/>`reference_electrode` |  | electrodeposit | An imposed potential only has meaning relative to its reference (SCE, Ag/AgCl in 3 mol/L or saturated KCl, RHE); two Ag/AgCl references with different filling solutions differ by several tens of millivolts, enough to change the composition of an alloy or the phase of an oxide. Not applicable in two-electrode galvanostatic mode. | R1, R2 |
| **Bath composition (salts, concentrations, supporting electrolyte, complexing agents)**<br/>`electrolyte_composition` | mol/L | dissolve | The concentration of electroactive ions sets the diffusion-limited current and the deposition rate; complexing agents (citrate, ammonia, cyanide) bring the deposition potentials of two metals closer together and make alloys possible; the supporting electrolyte provides conductivity. For electrogeneration of base, the nitrate concentration controls the rate of OH⁻ production. Concentrations are generally given, the supporting electrolyte less often. | R1, R2, R3 |
| **Bath pH**<br/>`ph` |  | dissolve | The pH sets the speciation of the cations, the competition from hydrogen evolution (hence the faradaic efficiency) and, near the cathode, the precipitation of hydroxides included in a metal deposit; in electrogeneration of base, it is the local rise in pH that forms the hydroxide. The pH drifts during a long unbuffered deposition; often only its initial value is given. | R1, R2 |
| **Bath temperature**<br/>`temperature` | °C | electrodeposit | Temperature accelerates diffusion and transfer kinetics and changes conductivity and solubility; in aluminum anodization, a higher temperature accelerates oxide dissolution and widens the pores, hence work at 0–10 °C for ordered films. Often given as 'room temperature'. | R1, R5 |
| **Control mode (potentiostatic, galvanostatic, pulsed, cyclic voltammetry, constant voltage)**<br/>`electrical_control_mode` |  | electrodeposit | At imposed potential, the current decreases as the deposit changes the surface; at imposed current, the potential drifts and may reach the reduction of other species; in pulsed current, the off times let the diffusion layer recover and favor fine grains. The mode therefore changes composition and microstructure at equal charge. It can generally be deduced from the text. | R1, R3 |
| **Imposed potential, voltage, current or current density (with the reference)**<br/>`potential_current` | V or mA/cm² | electrodeposit | The overpotential or current density sets the balance between nucleation and growth (high overpotential: many nuclei, fine grains; low: large crystals) and the composition of alloys and oxides; in anodization, the voltage sets the interpore distance of alumina, which is roughly proportional to it, or the diameter of TiO2 nanotubes. The value is almost always given, the reference less often. | R1, R3, R4, R5 |
| **Deposition or anodization duration (or number of cycles)**<br/>`duration` | min | electrodeposit | The duration sets, together with the current, the charge passed and hence the thickness or mass of the deposit; in anodization, it sets the length of the pores or tubes until growth and chemical dissolution reach equilibrium. Almost always given. | R1, R4 |

### Recommended (13)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Counter electrode (nature, area)**<br/>`counter_electrode` |  | electrodeposit | A soluble counter electrode (anode of the metal being deposited) maintains the bath concentration, whereas an inert one (Pt, graphite) produces O2 or Cl2 there and acidifies the solution; too small a counter electrode limits the current and distorts the potential distribution. The term exists as a measurement setting in the vocabulary, not as a synthesis parameter. | R1 |
| **Bath additives (brightener, leveler, surfactant, fluoride, water in an organic medium)**<br/>`bath_additive` |  | dissolve | Organic additives (saccharin, thiourea) adsorb and refine the grain of metal deposits down to the nanoscale; in titanium anodization, the fluoride and water content of an ethylene glycol electrolyte determines the formation of nanotubes, their diameter and their length. Essential when present; the water content is often omitted. | R3, R4 |
| **Pulse parameters (on and off times, duty cycle, peak current)**<br/>`pulse_parameters` | ms | electrodeposit | In pulsed electrodeposition, the on time sets the peak current density and nucleation, and the off time the relaxation of the diffusion layer; the duty cycle determines the average current density. The grain size of nanocrystalline deposits depends on it. Not applicable in direct current. | R3 |
| **Scan rate or voltage ramp rate (deposition by voltammetry, anodization ramp)**<br/>`potential_sweep_rate` | mV/s | electrodeposit | For deposition by cyclic voltammetry or electropolymerization, the scan rate and number of cycles set the amount deposited and its structure; in anodization, a voltage ramp at start-up avoids dielectric breakdown and disordered growth. Often given for voltammetry, rarely for anodization. | R6, R4 |
| **Charge passed per unit area**<br/>`charge_density` | C/cm² | electrodeposit | The areal charge, read on the coulometer or integrated from the chronoamperogram, is the most direct measure of the amount deposited in potentiostatic mode, where the current varies; with Faraday's law and the faradaic efficiency, it gives the mass and thickness. Rarely given, even though some authors stop deposition at a fixed charge. | R1 |
| **Hydrodynamics (stirring, rotating electrode, circulation) or quiescent bath**<br/>`stirring_speed` | rpm | electrodeposit | Stirring thins the diffusion layer and raises the limiting current, which changes the morphology (dendrites in the pure diffusion regime, compact deposits under stirring) and the composition of alloys; it removes the hydrogen bubbles that create pits. A quiescent bath is often implied without being stated. | R1 |
| **Bath deaeration (N2, Ar) or working in air**<br/>`atmosphere` |  | degas | Dissolved oxygen is reduced at the cathode in competition with deposition, raises the local pH and oxidizes non-noble metals; in electrogeneration of base, its reduction can on the contrary serve as a source of OH⁻. Degassing (duration, gas) is rarely stated. | R2, R1 |
| **Distance between electrodes**<br/>`distance` | cm | electrodeposit | The distance sets the resistance of the electrolyte between electrodes, hence the ohmic drop in a two-electrode setup and the uniformity of the deposit; in constant-voltage anodization, it changes the voltage actually seen by the interface. Often missing. | R1 |
| **Two-step anodization: removal of the first layer (solution, temperature, duration)**<br/>`first_layer_removal` |  | etch | In two-step anodization, the first alumina layer is dissolved (for example in a hot H3PO4/CrO3 mixture) to leave an ordered imprint that guides the second anodization: this is what gives regular hexagonal pore arrays. Not applicable in a single step; essential for reproducing an ordered array. | R5 |
| **Faradaic efficiency or measured deposited mass**<br/>`faradaic_efficiency` | % | electrodeposit | The faradaic efficiency (weighed mass over mass calculated by Faraday's law) tells what share of the charge went into deposition and what share into hydrogen evolution or side reactions; without it, the charge does not give the thickness. It is rarely measured. | R1, R2 |
| **Rinsing after deposition**<br/>`wash_solvent` |  | wash | Immediate rinsing with deionized water removes the electrolyte that would otherwise crystallize or attack the deposit on drying; fragile hydroxide or polymer films may detach under vigorous rinsing. Often mentioned without detail. | R2 |
| **Drying temperature of the deposit**<br/>`temperature` | °C | dry | Electrodeposited hydroxides lose water and amorphous oxides may crystallize on drying; drying under nitrogen limits oxidation of metal deposits. Subsequent annealing at a higher temperature falls under the anneal action. | R2 |
| **Deposited mass per unit area (or thickness)**<br/>`areal_density` | mg/cm² | electrodeposit | The areal mass (weighed before and after) or the measured thickness characterizes the product and is used to normalize performance (specific capacity, catalytic activity); it is indispensable for transferring a deposit to another surface area. Often given in the electrochemistry section rather than in the synthesis. | R1 |

<details>
<summary>What each source contributes (6)</summary>

- **R1**: Reference book on electrodeposition: cell and electrodes, nucleation and growth kinetics, mass transport, Faraday's law, additives, alloys. Background of the grid; content not consulted beyond the bibliographic records.
- **R2**: Review of the electrosynthesis of oxides and hydroxides: electrogeneration of base, anodic oxidation, alternating-current synthesis. Source for pH, bath and atmosphere.
- **R3**: Open-access review of nanostructured deposits: role of current density, pulsed current and additives on grain size.
- **R4**: Review of the anodization of titanium into TiO2 nanotubes (fluoride electrolyte, voltage, duration); source for anodization parameters. DOI, volume and pages not seen.
- **R5**: Founding article on two-step anodization of aluminum giving ordered pore arrays; source for removal of the first layer. DOI not seen.
- **R6**: Review of the electrochemistry of conducting polymers, including electropolymerization; source for the scan rate and number of cycles. Only the bibliographic record was seen.

</details>
