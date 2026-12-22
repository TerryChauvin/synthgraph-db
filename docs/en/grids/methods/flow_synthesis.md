<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/flow_synthesis.md">Français</a> · <a href="../../../es/grids/methods/flow_synthesis.md">Español</a></p>

# Continuous synthesis (flow, milli- or microfluidic reactor)

`flow_synthesis` · [Back to method grids](README.md)

> The reagents are pumped continuously through a tube or a microchannel, and the product flows out constantly.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 13 essential, 7 recommended |
| **Sources** | 7, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Darr J. A., Zhang J., Makwana N. M., Weng X., Continuous Hydrothermal Synthesis of Inorganic Nanoparticles: Applications and Future Directions, Chemical Reviews 117, 11125–11238, 2017. | review | [DOI](https://doi.org/10.1021/acs.chemrev.6b00417) | not yet |
| R2 | Marre S., Jensen K. F., Synthesis of micro and nanostructures in microfluidic systems, Chemical Society Reviews 39, 1183–1202, 2010. | review | [DOI](https://doi.org/10.1039/b821324k) | not yet |
| R3 | Nightingale A. M., deMello J. C., Segmented Flow Reactors for Nanocrystal Synthesis, Advanced Materials 25, 1813–1821, 2013. | review | [DOI](https://doi.org/10.1002/adma.201203252) | not yet |
| R4 | Phillips T. W., Lignos I. G., Maceiczyk R. M., deMello A. J., deMello J. C., Nanocrystal synthesis in microfluidic reactors: where next?, Lab on a Chip 14, 3172–3180, 2014. | review | [DOI](https://doi.org/10.1039/C4LC00429A) | not yet |
| R5 | Sebastian Cabeza V., Kuhn S., Kulkarni A. A., Jensen K. F., Size-Controlled Flow Synthesis of Gold Nanoparticles Using a Segmented Flow Microfluidic Platform, Langmuir 28, 7007–7013, 2012. | article on the effect of a parameter | [DOI](https://doi.org/10.1021/la205131e) | not yet |
| R6 | Clark I., Dunne P. W., Gomes R. L., Lester E., Continuous hydrothermal synthesis of Ca2Al-NO3 layered double hydroxides: The impact of reactor temperature, pressure and NaOH concentration on crystal characteristics, Journal of Colloid and Interface Science 504, 492–499, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.jcis.2017.05.105) | not yet |
| R7 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | article on the effect of a parameter | [DOI](https://doi.org/10.3762/bjoc.9.244) | not yet |

## Explanation

Synthesis in which the reagent solutions are pumped continuously through a mixer and then a heated channel or tube (from a few tens of micrometers to a few millimeters in diameter), the product leaving continuously. Residence time replaces reaction duration, temperature is set per zone, and mixing by geometry and flow. Variants: single-phase laminar flow; gas-liquid or liquid-liquid segmented flow (droplets or slugs), which removes residence-time dispersion and fouling; continuous hydrothermal synthesis, where a salt solution meets sub- or supercritical water (up to 400 °C and 25 MPa) in a counter-current mixer. Products: colloidal nanocrystals, metal nanoparticles, oxides, layered double hydroxides, MOFs.

**What the grid covers.** Included: any reactor where the reagents flow and the product leaves continuously (chip, capillary, coiled tube, static mixer, continuous hydrothermal reactor, Taylor-Couette reactor), heated by bath, furnace, microwaves or induction. The route also carries, as a second method, the transposed chemical method (hot_injection, hydrothermal, chemical_reduction, coprecipitation). Excluded: continuous addition of a reagent into a closed reactor (addition_rate of a batch route); spray and aerosols (spray_pyrolysis); gas-phase deposition (chemical_vapor_deposition); flow catalysis tests (catalytic_test measurement, not synthesis).

**Usual steps**: `dissolve`, then `mix`, then `degas`, then `react`, then `heat`, then `cool`, then `collect`, then `centrifuge`, then `wash`, then `dry`.

## Parameters

### Essential (13)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Reactor type and flow regime (single-phase, gas-liquid or liquid-liquid segmented, counter-current continuous hydrothermal)**<br/>`reactor_type` |  | react | In single-phase laminar flow, the parabolic velocity profile gives a broad residence-time distribution, a major cause of polydispersity; segmented flow removes this dispersion and limits wall fouling. For gold, the size distribution in segmented flow depends mainly on the slip velocity between phases and on internal mixing within the slugs. The flow regime is therefore part of the recipe. | R3, R5, R4 |
| **Channel geometry (inner diameter, heated zone length) and material (PTFE, PFA, steel, glass, silicon)**<br/>`dimension` | mm | react | The diameter sets the rate of heat and mass transfer (a narrow channel reaches temperature in a few seconds) and, with the length, the reaction volume, hence the residence time. The material determines temperature and pressure resistance, wettability (indispensable for the segmented regime) and fouling by particle deposition on the walls. | R2, R3 |
| **Flow rate of each stream (reagents, hot water, segmentation phase)**<br/>`flow_rate` | mL/min | react | The flow rates set at once the residence time, the mixing ratio and the quality of mixing (Reynolds number, recirculation in the slugs); at equal volume, higher flow rates often narrow the size distribution. This is the basic datum of any continuous synthesis, often given without the reactor volume. | R2, R5, R1 |
| **Flow-rate ratio between streams (precursor/superheated water, aqueous phase/segmentation phase)**<br/>`volume_ratio` | v/v | mix | In continuous hydrothermal synthesis, the ratio of the cold salt stream to the supercritical water stream sets the mixing temperature and hence the hydrolysis rate; in segmented flow, the phase ratio sets the slug length and internal mixing. It must be given in addition to the absolute flow rates. | R1, R5 |
| **Mixer (T, Y, counter-current, static mixer, coaxial injection) and its dimensions**<br/>`mixer_type` |  | mix | Nucleation occurs at the mixing point: mixing that is slow relative to the reaction broadens the distribution and causes deposits. Mixing issues are central in continuous hydrothermal synthesis, where the mixer geometry (counter-current) was developed to avoid dead zones and clogging. | R1, R4 |
| **Segmentation phase (inert gas, fluorinated oil, silicone) and phase ratio**<br/>`segmentation_fluid`<br/>*only if: segmented flow (droplets or slugs)* |  | react | The nature of the segmentation fluid changes the size distribution obtained at equal residence time, because it modifies internal mixing and slip velocity; a reactive gas or a fluid that dissolves the ligands also changes the chemistry. Essential in the segmented regime, not applicable otherwise. | R5, R3 |
| **Mean residence time in the heated zone (and how it is calculated)**<br/>`residence_time` | s | react | Residence time plays the role of reaction duration: it is set by the flow rate at constant volume, from a few seconds to a few minutes, and sets the size. Calculated from the flow rate at room temperature, it is overestimated when the fluid expands on heating (the case of water near the critical point); the calculation method must be stated. | R2, R1, R4 |
| **Temperature of the reaction zone (and of preheating, and of the mixing point if different)**<br/>`temperature` | °C | react | As in batch, temperature sets the kinetics and the phase; for continuous Ca2Al-NO3 double hydroxides, the crystalline domain size varies with temperature (75 to 200 °C). In continuous hydrothermal synthesis, the mixing temperature, lower than that of the preheated water, is the one that counts. Where and how it is measured must be stated. | R6, R1 |
| **System pressure (back-pressure regulator)**<br/>`pressure` | MPa | react | The back-pressure regulator keeps the solvent liquid above its boiling point and sets the density of water in continuous hydrothermal synthesis (often around 24 MPa); for Ca2Al-NO3, the crystalline domain size increases then decreases between 50 and 200 bar at 200 °C. Without the pressure, the stated temperature may correspond to an unintended two-phase flow. | R6, R1 |
| **Nature of the precursors and pumped solutions (salts, complexes, ligands, solvent)**<br/>`precursor_identity` |  | dissolve | The precursor chemistry is transposed from the batch route but must tolerate pumping: a solution that precipitates or oxidizes in the syringe, or a precursor that reacts in the line before the mixer, clogs the reactor and changes the composition. Precursor chemistry and the products accessible in continuous mode are discussed in detail for continuous hydrothermal synthesis. | R1, R2 |
| **Concentration of the precursors in each stream and after mixing**<br/>`molar_concentration` | mol/L | mix | The concentration after mixing sets the supersaturation at the nucleation point; a high concentration increases output but also fouling. Articles often give the concentration of the feed solutions without that after mixing, which is deduced from the flow-rate ratio. | R1, R2 |
| **Base or acid concentration in the feed stream (NaOH, KOH, NH3)**<br/>`precipitant_concentration` | mol/L | mix | In continuous hydrothermal synthesis, the NaOH concentration changes the nucleation and growth rates; for Ca2Al-NO3, 0.5 to 1 M NaOH precipitates Ca(OH)2 as an impurity. It is to be given per stream and after mixing. | R6 |
| **Cooling at the outlet (heat exchanger, bath, cold dilution) and time to quench**<br/>`cooling` |  | cool | Growth continues as long as the fluid stays hot: quenching at the outlet of the heated zone defines the end of the residence time. In continuous hydrothermal synthesis, a heat exchanger cools the stream before the pressure regulator; its position and efficiency are part of the actual residence time. | R1, R2 |

### Recommended (7)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Residence-time distribution (measured or estimated) or axial dispersion**<br/>`residence_time_distribution` |  | react | In single-phase flow, the velocity difference between the center and the wall gives particles different thermal histories, hence a spread in properties; measuring it, or at least giving the regime (laminar, segmented), allows the width of the size distribution to be interpreted. | R4, R3 |
| **Heating mode of the reaction zone (oil bath, furnace, block, microwaves, induction) and temperature measurement**<br/>`heating_device` |  | heat | In a narrow channel, the fluid temperature quickly follows that of the wall, but microwave heating or an external sensor may give a value different from the actual fluid temperature, as shown by comparing infrared sensors with an internal probe in continuous flow. | R7, R2 |
| **Pumps (syringe, HPLC, peristaltic) and flow-rate stability**<br/>`pump_type` |  | react | Pulsations from a peristaltic pump or an undamped piston pump vary the mixing ratio and slug length; syringe pumps are stable but limit the production time. The pump type explains differences in size distribution. | R4 |
| **Degassing of the solutions and reservoir atmosphere**<br/>`degassing` |  | degas | Dissolved gases come out on heating and create bubbles that disturb single-phase flow; for air-sensitive precursors (semiconductor nanocrystals), the reservoirs are kept under inert gas. | R3 |
| **Time to reach steady state before collection (volume or duration discarded)**<br/>`equilibration_time` | min | collect | The first fractions come out before temperature, pressure and flow rates have stabilized; discarding them (often several reactor volumes) is necessary to obtain a representative product. Rarely specified. | R3 |
| **Operating time and output (mass per hour)**<br/>`production_rate` | g/h | collect | The benefit of continuous operation is stable production and scale-up; the operating time without clogging and the hourly output are the indicators to report, along with the yield. | R1 |
| **Purification of the collected product (centrifugation, dialysis, washing)**<br/>`wash_solvent` |  | wash | The product comes out diluted in the mother liquor; purification (centrifugation, dialysis, washing) determines the salt and ligand content as in batch. | none |

## Results to record on the product

- Yield (conversion of precursor into collected product) `yield` (%)

<details>
<summary>What each source contributes (7)</summary>

- **R1**: Reference review (serves as a handbook) on continuous hydrothermal synthesis: requirements of a continuous process, properties of supercritical water, mixing issues, precursor chemistry, equipment (rapid heating, high throughput, scale-up).
- **R2**: Critical review of microfluidic synthesis (polymerization, precipitation, sol-gel, thermolysis, multistep processes): control of size and shape, access to temperatures and pressures difficult to reach in batch.
- **R3**: Operation of segmented reactors: suppression of velocity dispersion (a major cause of polydispersity) and of fouling, application to nanocrystals and remaining challenges.
- **R4**: Open-access perspective article: residence-time distribution and property dispersion in single-phase flow, high-temperature gas-liquid segmented reactors, reagent addition by droplet fusion or direct injection.
- **R5**: In segmented flow, the size distribution of gold particles is governed by the slip velocity between fluids and internal mixing within the slugs rather than by the mere reduction of axial dispersion.
- **R6**: Separate effects of temperature (75–200 °C), pressure (50–200 bar) and NaOH concentration on the crystalline domain size and surface area of layered double hydroxides in continuous flow; Ca(OH)2 impurity at 0.5–1 M NaOH.
- **R7**: In microwave-heated continuous flow, the temperature read by an infrared sensor differs from that of an internal probe and must be calibrated; illustrates the importance of how temperature is measured in a continuous reactor.

</details>
