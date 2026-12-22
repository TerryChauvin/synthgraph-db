<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/physical_vapor_deposition.md">Français</a> · <a href="../../../es/grids/methods/physical_vapor_deposition.md">Español</a></p>

# Physical vapor deposition (sputtering, evaporation, pulsed laser ablation)

`physical_vapor_deposition` · [Back to method grids](README.md)

> A solid source is vaporized under vacuum and then condenses on the substrate (sputtering, evaporation, laser).

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 17 essential, 7 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Mattox D. M., Handbook of Physical Vapor Deposition (PVD) Processing, 2nd edition, William Andrew (Elsevier), 2010. | reference book | [DOI](https://doi.org/10.1016/C2009-0-18800-1) | not yet |
| R2 | Kelly P. J., Arnell R. D., Magnetron sputtering: a review of recent developments and applications, Vacuum 56, 159-172, 2000. | review | [link](http://staff.ustc.edu.cn/~fuzp/course/paper/Magnetron%20sputtering-a%20review%20of%20recent%20developments.pdf) | not yet |
| R3 | Anders A., A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films, 2010 (prépublication LBNL 2009). | review | [link](https://www.osti.gov/servlets/purl/974538) | not yet |
| R4 | Shepelin N. A., Tehrani Z. P., Ohannessian N., Schneider C. W., Pergolesi D., Lippert T., A practical guide to pulsed laser deposition, Chemical Society Reviews 52(7), 2294-2321, 2023. | review | [DOI](https://doi.org/10.1039/d2cs00938b) | not yet |
| R5 | Anders A., Energetic or not energetic: considerations for fabricating nanostructures by physical vapor deposition, Lawrence Berkeley National Laboratory, 2005. | article on the effect of a parameter | [link](https://eta-publications.lbl.gov/sites/default/files/view.pdf) | not yet |

## Explanation

A solid source (target or charge) is vaporized by physical means, with no chemical reaction of the precursor required: thermal evaporation by Joule heating or electron beam, sputtering by plasma ions (DC, RF, pulsed magnetron, HiPIMS), ablation by a pulsed laser (PLD). The vapor crosses a chamber under vacuum or low gas pressure and condenses on a substrate, possibly heated or biased; a reactive gas (O2, N2) makes it possible to form oxides or nitrides (reactive sputtering, PLD under O2). The energy of the arriving species (from 0,1 eV in evaporation to several tens of eV in ionized sputtering) and the reduced substrate temperature govern the film microstructure.

**What the grid covers.** Included: thermal and electron-beam evaporation (metal contacts, organic layers), DC, RF, pulsed, reactive and HiPIMS sputtering, pulsed laser ablation under vacuum or gas, cathodic arc deposition, glancing angle deposition (GLAD), and the post-deposition anneal that is part of the recipe. Excluded: CVD and PECVD, where the deposit comes from the reaction of a precursor gas (chemical_vapor_deposition); ALD (atomic_layer_deposition); laser ablation in a liquid to produce colloids (laser_ablation); powder synthesis in a bulk plasma or arc (plasma_synthesis). Deposition of electrodes or contacts for a device remains a PVD route attached to device_fabrication when it serves only for the measurement.

**Usual steps**: `wash`, then `etch`, then `vacuum_deposit`, then `anneal`, then `cool`.

## Parameters

### Essential (17)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **PVD technique and power supply (Joule or electron-beam evaporation, DC, RF, pulsed magnetron, HiPIMS, PLD, arc)**<br/>`pvd_technique` |  | vacuum_deposit | The techniques differ first in the energy of the condensing species: below 1 eV in evaporation, a few eV in sputtering, much more with strong ionization (HiPIMS, arc); this energy sets surface mobility, density, stresses and film texture. RF sputtering is necessary for an insulating target, pulsed DC sputtering limits arcing in reactive mode. The single word 'sputtering' is not enough. | R3, R5, R2 |
| **Target or source charge: composition, purity, form, density, supplier**<br/>`target_composition` |  | vacuum_deposit | The film composition follows that of the target, with deviations due to differing sputtering yields, scattering in the gas and, in PLD, loss of volatile elements (Li, Pb, Bi), which is compensated by an excess in the target. The density of the ceramic target and its purity (99,9 versus 99,999%) affect spitting and impurities. Articles often give the nature of the target without purity or size. | R4, R1 |
| **Substrate: nature, crystal orientation, size**<br/>`substrate` |  | vacuum_deposit | The lattice mismatch and substrate orientation (SrTiO3(001), c-plane sapphire, Si(100) with native oxide) set the growth mode (layer by layer, islands, mixed), epitaxy and film stresses; the chemical nature sets adhesion and interdiffusion during annealing. For a polycrystalline film, an amorphous or metallic substrate changes the texture. | R4, R1 |
| **Substrate cleaning and preparation (solvents, etching, in situ ion cleaning)**<br/>`substrate_cleaning` |  | wash | Surface contamination (hydrocarbons, adsorbed water, oxide) governs adhesion and nucleation: Mattox's handbook devotes entire chapters to the real substrate surface, cleaning and adhesion. In situ ion etching or a vacuum heat treatment before deposition is often decisive for epitaxial films. This step is frequently summarized as 'ultrasonically cleaned'. | R1 |
| **Base pressure before deposition**<br/>`base_pressure` | Pa or mbar | vacuum_deposit | The residual vacuum sets the flux of stray gases (H2O, O2, hydrocarbons) incorporated during deposition: at 10^-4 Pa, a monolayer of residual gas arrives in a few seconds, hence oxidation of reactive metals and less conductive films. In PLD, chambers typically work at base pressures between 10^-6 and 10^-9 mbar. It is often omitted even though the working pressure is given. | R1, R4 |
| **Working pressure during deposition (sputtering gas or background gas in PLD)**<br/>`pressure` | Pa or mbar | vacuum_deposit | The pressure sets the mean free path and therefore the thermalization of species between source and substrate: Thornton added argon pressure as a second axis of the structure zone diagram, low pressure giving dense films (zone T), high pressure porous columns (zone 1). In PLD, oxygen pressure controls plume expansion, the kinetic energy of the species, oxygen stoichiometry and the vacancy level. Usual values: 0,1 to 2 Pa in sputtering, 10^-3 to 0,5 mbar of O2 in PLD of oxides. | R3, R4, R2 |
| **Working gas composition (Ar, Ar/O2, Ar/N2, pure O2) and partial pressures**<br/>`atmosphere` |  | vacuum_deposit | In reactive sputtering, the reactive gas fraction switches the target from metallic mode (fast deposition, substoichiometric film) to poisoned mode (slow deposition, stoichiometric film), with a hysteresis that makes the result sensitive to the path followed. In PLD, the nature of the background gas (O2, N2O, Ar) changes the plume chemistry. Give the composition as partial pressures or as a flow rate ratio. | R2, R4 |
| **Power or power density on the target (sputtering), gun power (evaporation)**<br/>`power` | W or W/cm2 | vacuum_deposit | The power applied to the target sets the ion current, hence the deposition rate and, with the voltage, the energy of the sputtered atoms; referred to the target area (W/cm2), it becomes transferable between chambers. Too high a power cracks ceramic targets. The discharge voltage and current complete the information. | R2, R1 |
| **Frequency: pulses of the pulsed or HiPIMS power supply, laser repetition rate in PLD**<br/>`frequency` | Hz or kHz | vacuum_deposit | In PLD, the repetition rate (1 to 20 Hz) sets the relaxation time between two pulses and therefore surface diffusion: it changes the growth mode and crystallinity at equal temperature. In pulsed DC sputtering, frequency and duty cycle condition arc suppression in reactive mode; in HiPIMS, they set the peak power and ionization. The parameter is often omitted for sputtering. | R4, R2 |
| **PLD laser: type, wavelength, pulse duration**<br/>`irradiation` |  | vacuum_deposit | The wavelength (KrF 248 nm, ArF 193 nm, Nd:YAG 355 nm) sets the absorption depth in the target and the plume composition: in nanosecond ablation at 248 or 193 nm, the plume contains mainly atomic species, at 308 nm more clusters. The pulse duration (ns or fs) changes the ablation mechanism and the number of droplets. The laser type is almost always given, the pulse duration less often. | R4 |
| **Laser fluence on the target (and spot size)**<br/>`laser_fluence` | J/cm2 | vacuum_deposit | The fluence (typically 1 to 3 J/cm2 for oxides) sets the amount ablated per pulse, the kinetic energy of the species and the stoichiometric transfer: below the threshold, evaporation is selective; well above it, spitting increases. It depends on the energy per pulse and the spot area, the latter being the most often omitted information. The energy per pulse alone is not enough. | R4 |
| **Substrate temperature during deposition**<br/>`temperature` | °C | vacuum_deposit | The ratio of the substrate temperature to the melting temperature of the deposited material (homologous temperature) is the main axis of structure zone diagrams: below about 0,3 Tm, porous columnar growth dominated by shadowing; above it, surface then bulk diffusion and equiaxed grains. For epitaxy of oxides by PLD, 500 to 800 °C are usual. State whether the value is that of the heater or a measurement at the substrate (pyrometer, thermocouple), which often differ by 50 to 100 °C. | R3, R4, R2 |
| **Target–substrate distance**<br/>`distance` | cm | vacuum_deposit | Together with pressure, the distance sets the number of collisions undergone by the species (pressure × distance product), hence their energy on arrival; it also sets the deposition rate and thickness uniformity. In PLD, the position of the substrate relative to the plume length (4 to 8 cm) changes the stoichiometry. It is often missing from articles. | R3, R4 |
| **Deposition rate (measured with a quartz crystal microbalance or deduced from thickness)**<br/>`deposition_rate` | nm/s or Å/s | vacuum_deposit | The deposition rate sets the time adatoms have to diffuse before being buried and the rate of incorporation of residual gases; in evaporation of contact metals one aims for 0,1 to 1 Å/s, in sputtering a few nm/min. It also makes it possible to convert a duration into a thickness. It never appears in the 50 v2 extractions (0 stated out of 7 steps), which makes it a systematic gap. | R1, R3 |
| **Deposited thickness and measurement method**<br/>`thickness` | nm | vacuum_deposit | The properties of thin films (resistivity, band gap, stresses, magnetism) vary with thickness, and the microstructure evolves with it (zone diagrams as a function of net thickness). State whether the thickness is a microbalance set point (density and tooling factor) or a post-deposition measurement (profilometer, ellipsometry, X-ray reflectivity). For a multilayer stack, give the thickness of each layer. | R3, R1 |
| **Post-deposition annealing temperature**<br/>`temperature` | °C | anneal | Many films deposited at low temperature are amorphous or substoichiometric and crystallize only upon annealing; the annealing temperature sets the phase, grain size and interdiffusion with the substrate. It must be given with the duration and the ramp, which condition cracking due to differential expansion. | R1, R4 |
| **Post-deposition annealing atmosphere (O2, air, N2, forming gas, vacuum)**<br/>`atmosphere` |  | anneal | For oxides, annealing or cooling under high oxygen pressure fills oxygen vacancies, which change conductivity, magnetism or superconducting properties; under vacuum or reducing gas they are created deliberately. The annealing atmosphere must be given with its pressure. | R4 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Flow rates of working and reactive gases**<br/>`gas_flow` | sccm | vacuum_deposit | At a given pumping speed, the flow rates set the partial pressure of the reactive gases and the operating point on the hysteresis curve of reactive sputtering; two chambers at the same total pressure can have very different reactive gas flows. Flow rates are needed to reproduce an oxide or nitride stoichiometry. | R2 |
| **Substrate bias**<br/>`substrate_bias` | V | vacuum_deposit | A negative voltage applied to the substrate accelerates ions toward the growing film: the bombardment densifies the film, changes texture and residual stresses, and can cause resputtering. The ratio of ion flux to atom flux, set by the bias and the magnetron configuration (balanced or not), is one of the axes of extended structure diagrams. Often unspecified, which suggests a floating or grounded substrate. | R2, R3 |
| **Flux incidence angle and substrate rotation**<br/>`deposition_angle` | ° and rpm | vacuum_deposit | At oblique incidence, shadowing produces tilted columns and highly porous films (glancing angle deposition, sculptured structures); substrate rotation averages out thickness and composition gradients in co-deposition. Both are needed to reproduce uniformity or an intentional nanostructure. | R5 |
| **Target pre-sputtering (duration, conditions, shutter closed)**<br/>`target_presputtering` | min | vacuum_deposit | Pre-sputtering, with the shutter closed, removes the oxidized or contaminated layer from the target and brings the discharge to a stable state before opening onto the substrate; in reactive mode, it sets the initial poisoning state, hence the point of the hysteresis at which deposition occurs. It is often omitted, which makes the first nanometers of the film differ from the rest. | R2 |
| **Deposition time or number of laser pulses**<br/>`duration` | min or pulses | vacuum_deposit | The duration (or, in PLD, the number of pulses) together with the deposition rate gives the thickness; it also sets substrate heating by the plasma in long sputtering runs. It serves as a check when thickness is not measured. | R4 |
| **Mask and geometry (target size, mask aperture, deposited area)**<br/>`dimension` | mm | vacuum_deposit | The target size is needed to convert a power into a power density; the shadow mask aperture sets the active area of the electrodes and hence the current densities calculated later. Both are often absent. | R2 |
| **Cooling after deposition or annealing (rate, atmosphere)**<br/>`cooling` | °C/min | cool | Slow cooling under O2 (often under several hundred mbar in PLD) sets the final oxygen content of oxides; rapid cooling limits interdiffusion but can crack the film through differential expansion. It is rarely described beyond 'cooled to room temperature'. | R4 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: PVD reference handbook: real substrate surfaces and their modification, vacuum environment and residual vacuum, low-pressure plasma, evaporation, sputtering, arc, ion-assisted deposition, atomistic growth, adhesion and cleaning.
- **R2**: Highly cited review of magnetron sputtering: unbalanced magnetrons and ion-to-atom ratio, reactive sputtering and target poisoning, pulsed DC (frequency, reverse time) against arcs, structure zone models. DOI not displayed on the page consulted.
- **R3**: History and extension of structure zone diagrams (Movchan–Demchishin, Thornton, who adds argon pressure) with the generalized homologous temperature, normalized kinetic energy flux and net thickness; discusses the translation of primary parameters (pressure, distance, current) into growth parameters.
- **R4**: Practical guide to PLD: base pressure (10^-6 to 10^-9 mbar), effects of wavelength, fluence, repetition rate, pressure and nature of the background gas, substrate temperature and thermal contact on growth and stoichiometry. A 2026 correction (doi 10.1039/d6cs90021f) rectifies by a factor of 100 the mean free paths in figure 3.
- **R5**: Proposes classifying PVD processes by the energy of the film-forming species rather than by the vaporization mode; evaporation and high-pressure sputtering give porous columns, used with tilted and moving substrates for sculptured structures. Conference paper, no article with a DOI identified.

</details>
