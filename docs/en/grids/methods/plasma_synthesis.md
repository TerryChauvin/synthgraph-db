<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/plasma_synthesis.md">Français</a> · <a href="../../../es/grids/methods/plasma_synthesis.md">Español</a></p>

# Plasma synthesis and treatment (cold plasma, discharge, arc, plasma-liquid)

`plasma_synthesis` · [Back to method grids](README.md)

> An ionized gas supplies the energy that decomposes the precursors or modifies the surface.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 7 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Kortshagen U. R., Sankaran R. M., Pereira R. N., et al., Nonthermal plasma synthesis of nanocrystals: fundamental principles, materials, and applications, Chemical Reviews 116(18), 11061-11127, 2016. | review | [DOI](https://doi.org/10.1021/acs.chemrev.6b00039) | not yet |
| R2 | Mariotti D., Sankaran R. M., Microplasmas for nanomaterials synthesis, Journal of Physics D: Applied Physics 43(32), 323001, 2010. | review | [DOI](https://doi.org/10.1088/0022-3727/43/32/323001) | not yet |
| R3 | Mariotti D., Sankaran R. M., Perspectives on atmospheric-pressure plasmas for nanofabrication, Journal of Physics D: Applied Physics 44(17), 174023, 2011. | review | [DOI](https://doi.org/10.1088/0022-3727/44/17/174023) | not yet |
| R4 | Bruggeman P. J., Kushner M. J., Locke B. R., Gardeniers J. G. E., Graham W. G., Graves D. B., et al., Plasma-liquid interactions: a review and roadmap, Plasma Sources Science and Technology 25, 053002, 2016. | review | [DOI](https://doi.org/10.1088/0963-0252/25/5/053002) | not yet |
| R5 | Yu F., Liu M., Ma C., Di L., Dai B., Zhang L., A review on the promising plasma-assisted preparation of electrocatalysts, Nanomaterials 9(10), 1436, 2019. | review | [DOI](https://doi.org/10.3390/nano9101436) | not yet |
| R6 | Xiao D., Ruan Q., Bao D.-L., Luo Y., Huang C., Tang S., Shen J., Cheng C., Chu P. K., Effects of ion energy and density on the plasma etching-induced surface area, edge electrical field, and multivacancies in MoSe2 nanosheets for enhancement of the hydrogen evolution reaction, Small 16(25), e2001470, 2020. | article on the effect of a parameter | [DOI](https://doi.org/10.1002/smll.202001470) | not yet |
| R7 | Corbella C., Portal S., Kundrapu M. N., Keidar M., Nanosynthesis by atmospheric arc discharges excited with pulsed-DC power: a review, Nanotechnology 33(34), 2022. | review | [DOI](https://doi.org/10.1088/1361-6528/ac6bad) | not yet |

## Explanation

A partially ionized gas, sustained by a DC, radiofrequency, microwave or pulsed electric field, supplies energetic electrons, ions, radicals and photons that dissociate precursors, nucleate particles in the gas phase, reduce metal ions in a liquid in contact with the plasma, or modify the surface of a solid (etching, vacancies, doping, grafting). In cold plasmas, the electrons are at a few eV while the gas remains close to ambient, and growing particles can be heated well above the gas temperature; in arcs and thermal plasmas, the whole medium is at several thousand kelvins. Typical products are ligand-free nanocrystals (Si, metals, nitrides), carbons (arc nanotubes and graphene), metal colloids and surface-doped or vacancy-rich catalysts.

**What the grid covers.** Included: gas-phase synthesis of nanoparticles in a cold or thermal plasma, arc discharge between electrodes (nanotubes, fullerenes, core-shells), microplasmas and plasmas in contact with or immersed in a liquid (solution plasma) to reduce salts, plasma surface treatments of an already formed solid (Ar etching, creation of oxygen vacancies, N or P doping, oxidation, H2 reduction, plasma-assisted exfoliation) by DBD, RF, microwave or jet. Excluded: PECVD that grows a film from gaseous precursors on a substrate (chemical_vapor_deposition); magnetron sputtering and cathodic arc used to deposit a film (physical_vapor_deposition); plasma-assisted ALD (atomic_layer_deposition); laser ablation in liquid (laser_ablation). A plasma treatment of a few minutes applied to a catalyst synthesized otherwise is a plasma_synthesis route attached as a branch or post-treatment step of the original route.

**Usual steps**: `dissolve`, then `transfer`, then `degas`, then `plasma_treat`, then `wash`, then `centrifuge`, then `dry`, then `collect`.

## Parameters

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Type of plasma source and coupling mode (DBD, capacitive or inductive RF, microwave, DC discharge, arc, microplasma, jet, solution plasma)**<br/>`plasma_source_type` |  | plasma_treat | The sources differ in electron density, electron temperature, gas temperature and the energy of the ions reaching the sample: a low-pressure RF plasma, an atmospheric-pressure dielectric barrier discharge and an arc produce neither the same species nor the same thermal effects. The word "plasma" alone does not allow a treatment to be reproduced; the discharge type, coupling and electrode geometry are needed. | R1, R2, R4 |
| **Plasma gas and composition (Ar, N2, H2, O2, NH3, mixtures)**<br/>`atmosphere` |  | plasma_treat | The gas sets the chemistry of the treatment: argon acts mainly by bombardment and physical etching (oxygen vacancies in Co3O4 by removal of lattice oxygen), nitrogen or ammonia dope with nitrogen, hydrogen reduces, oxygen oxidizes and grafts oxygenated groups. The same catalyst treated under Ar or under N2 gives two different materials. Mixtures must be given with their proportions. | R5, R6, R1 |
| **Working pressure**<br/>`pressure` | Pa or mbar | plasma_treat | The pressure sets the mean free path, the energy of the ions striking the surface and the discharge regime: at low pressure (a few Pa to a few hundred Pa), diffuse plasma and energetic ions; at atmospheric pressure, risks of instability and heating that microplasmas get around. A treatment recipe cannot be transferred from one regime to the other. | R2, R3, R1 |
| **Discharge power (set point and, if possible, absorbed power)**<br/>`power` | W | plasma_treat | The power sets the density of reactive species and the energy delivered to the surface: for MoSe2, a treatment at 20 W creates holes and vacancies favorable to the hydrogen evolution reaction, whereas higher powers damage the material. Power and duration are linked: a given surface state is obtained with a higher power and a shorter duration, or the reverse. The generator set power often differs from that absorbed by the plasma. | R6, R5, R1 |
| **Discharge voltage and current (arc, DC discharge, solution plasma)**<br/>`potential_current` | V and A | plasma_treat | For arcs and discharges in contact with a liquid, voltage and current set the electrode erosion, the plasma temperature and the flux of electrons that reduces metal ions at the plasma-liquid interface; they replace power as the set point. In pulsed arc, amplitude, frequency and duty cycle control the temperature and density of the plasma. | R7, R4, R2 |
| **Treatment or synthesis duration**<br/>`duration` | s or min | plasma_treat | The treatment duration sets the vacancy concentration, the doping level or the etching depth; beyond an optimum, the surface is too damaged, becomes amorphous or loses its activity. In plasma-liquid synthesis, the amount of particles increases with time. Short treatments (seconds to minutes) make this value critical. | R5, R6 |
| **Residence time of particles in the plasma zone (gas-phase synthesis)**<br/>`residence_time` | ms | plasma_treat | In flow reactors, the time spent by the particles in the discharge, set by the flow rate, the pressure and the length of the active zone, determines their size and crystallinity; the negative charge of the particles limits their agglomeration during this time. It is the most direct size-control variable in cold-plasma nanocrystal synthesis, rarely given explicitly. | R1, R3 |
| **Gaseous or vaporized precursor (SiH4, metallocenes, hydrocarbons) and its dilution**<br/>`precursor_identity` |  | plasma_treat | In gas-phase synthesis, the nature and partial pressure of the precursor set the nucleation and growth rates, the composition and the doping (the plasma facilitates dopant incorporation thanks to the chemical potential difference between gas phase and surface). The precursor is not applicable to a simple surface treatment. | R1 |
| **Electrodes: material, shape, gap, consumable electrode**<br/>`electrode_material` |  | plasma_treat | In arcs and solution plasmas, the electrodes erode and supply matter: a metal-doped graphite electrode produces nanotubes, a metal electrode releases particles or ions that contaminate or make up the product. The material, diameter and gap of the electrodes also set the stability of the discharge. | R7, R4 |
| **Liquid in contact with the plasma (water, ethanol, ionic liquid)**<br/>`solvent` |  | plasma_treat | At the plasma-liquid interface, solvated electrons, radicals (OH, H) and nitrogen species react with the solutes; the nature of the liquid sets the side reactions (formation of H2O2, acidification by NOx, decomposition of the organic solvent) that modify salt reduction and colloid stability. Not applicable to gas-phase treatments. | R4, R2 |
| **Concentration of the metal precursor and stabilizers in the liquid**<br/>`molar_concentration` | mmol/L | dissolve | In plasma-liquid electrochemistry, the concentration of metal salt (HAuCl4, AgNO3) and stabilizer (fructose, citrate) sets the reduction rate and particle size, as in a chemical reduction whose reducing agent would be the plasma electron flux. The pH and conductivity of the solution change the discharge itself. | R2, R4 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Gas flow rate**<br/>`gas_flow` | sccm or L/min | plasma_treat | The flow rate sets the renewal of species and, in gas-phase synthesis, the residence time of particles in the discharge; at atmospheric pressure, high flow rates stabilize the discharge but reduce the time available for nucleation. It is often omitted for surface treatments. | R1, R3 |
| **Excitation frequency (RF 13.56 MHz, microwave 2.45 GHz, kHz for DBD)**<br/>`frequency` | Hz | plasma_treat | The frequency sets the electron heating mode, the plasma density and the sheath formation in front of the sample, hence the ion energy; it also distinguishes DBD discharges (kHz) from RF and microwave sources. It is often implicit. | R1, R7 |
| **Pulsed regime: pulse frequency, duty cycle, pulse duration**<br/>`pulse_parameters` | kHz, % | plasma_treat | Modulating the discharge periodically varies the temperature and density of the plasma; it makes it possible to control particle growth and use power more efficiently, and changes the nature of the nanostructures produced by arc. At equal average power, a pulsed plasma and a continuous plasma do not give the same product. | R7 |
| **Sample position: distance to the electrode or nozzle, inside the discharge or downstream**<br/>`distance` | mm | plasma_treat | A sample placed in the glow receives ions and electrons; placed downstream (remote plasma), it receives mainly radicals with a sufficient lifetime. For a jet or a DBD, the distance to the nozzle or electrode sets the flux of species and the heating. It is often omitted. | R4, R3 |
| **Sample bias or ion energy**<br/>`substrate_bias` | V or eV | plasma_treat | The energy and density of the ions striking the surface set the etching and the creation of through-holes and vacancies: a study on MoSe2 relates these two simulated quantities to the catalytic activity obtained. Biasing the sample gives a control of the energy independent of the power. | R6 |
| **Sample or gas temperature during treatment**<br/>`temperature` | °C | plasma_treat | Even in cold plasma, the sample heats up through recombination and bombardment; growing particles can far exceed the gas temperature, which allows crystallization at a low apparent temperature. Distinguishing a plasma-induced modification from simple annealing requires knowing this temperature, which is almost never measured. | R1 |
| **Amount treated and arrangement (powder mass, bed thickness, electrode on support)**<br/>`mass` | mg | plasma_treat | The plasma treats only the exposed surface: a powder spread in a thin layer and a heaped powder do not receive the same dose, hence heterogeneous samples. Treatments on self-supported electrodes (foam, carbon cloth) are more uniform. The amount treated is rarely given. | R5 |

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Background review of nanocrystal synthesis in cold plasma: selective heating of particles above the gas temperature, particle charging limiting agglomeration, facilitated doping, reactors, materials produced; full author list to be taken from the article.
- **R2**: Review of microplasmas for nanomaterial synthesis, in the gas phase and in contact with liquids (direct reduction of aqueous metal salts to colloids); discharge characteristics and scale-up prospects.
- **R3**: Discusses the instabilities and heating of high-pressure plasmas, stabilization by microplasmas, gas-phase nucleation and coupling with water or ethanol; useful for pressure, flow rates and residence time.
- **R4**: Review and roadmap of plasma-liquid interactions: types of discharges in contact with or within the liquid, transport and reactions of species at the interface, applications including nanoparticle synthesis.
- **R5**: Open-access review of plasma preparation and modification of electrocatalysts: etching, oxygen vacancies (Co3O4 treated under Ar), N doping by N2 or N2/H2 plasma, metal deposition by solution plasma.
- **R6**: Relates the energy and density of plasma ions (power, 20 W optimum) to etching, multiple vacancies and the HER activity of MoSe2, with plasma simulation.
- **R7**: Review of atmospheric-pressure arc synthesis in pulsed regime (core-shells, dichalcogenides, nanotubes, graphene): role of frequency, duty cycle and amplitude, plasma composition and consumed power.

</details>
