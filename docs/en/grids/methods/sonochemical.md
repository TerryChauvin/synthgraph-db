<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/sonochemical.md">Français</a> · <a href="../../../es/grids/methods/sonochemical.md">Español</a></p>

# Sonochemical synthesis

`sonochemical` · [Back to the method grids](README.md)

> Powerful ultrasound creates bubbles that implode and trigger the reaction.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 10 essential, 10 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | K. S. Suslick, Sonochemistry, Science 247(4949), 1439–1445, 1990. | seminal article | [DOI](https://doi.org/10.1126/science.247.4949.1439) | not yet |
| R2 | J. H. Bang, K. S. Suslick, Applications of ultrasound to the synthesis of nanostructured materials, Advanced Materials 22(10), 1039–1059, 2010. | review | [DOI](https://doi.org/10.1002/adma.200904093) | not yet |
| R3 | T. J. Mason, J. P. Lorimer, D. M. Bates, Quantifying sonochemistry: casting some light on a 'black art', Ultrasonics 30(1), 40–42, 1992. | article on the effect of a parameter | no link | not yet |
| R4 | S. Koda, T. Kimura, T. Kondo, H. Mitome, A standard method to calibrate sonochemical efficiency of an individual reaction system, Ultrasonics Sonochemistry 10(3), 2003. | recommendation | [DOI](https://doi.org/10.1016/S1350-4177(03)00084-1) | not yet |
| R5 | M. Plattes, C. Köhler, T. Gallé, Disequilibrium calorimetry for determination of ultrasonic power in sonochemistry, MethodsX, 2017. | article on the effect of a parameter | [DOI](https://doi.org/10.1016/j.mex.2017.08.003) | not yet |

## Explanation

Synthesis in solution under power ultrasound (about 20 kHz to 1 MHz): acoustic cavitation, that is, the growth and then implosion of bubbles, creates transient hot spots of several thousand kelvins and hundreds of bars, radicals (H·, OH· in water), micro-jets and shock waves. These effects reduce or oxidize salts, decompose volatile precursors, speed up hydrolysis and precipitation and disperse particles. Products: metals, oxides, sulfides, amorphous or nanocrystalline carbides, composites; the bulk temperature of the liquid generally stays between 0 and 80 °C.

**What the grid covers.** Included: syntheses in which sonication drives the reaction or precipitation (horn or probe, high-power bath, plate reactor), including sonochemical reduction of salts and decomposition of carbonyls. Excluded: sonication for simple dispersion, mixing or washing within another route (sonicate action of that route, not this method), exfoliation of layered materials by ultrasound (exfoliation), ultrasonic spraying followed by pyrolysis (spray_pyrolysis), electrochemistry under ultrasound (electrochemical_synthesis with sonochemical as second method). If ultrasound accompanies a precipitation or a reduction, carry both methods and apply both grids.

**Usual steps**: `dissolve`, then `degas`, then `add`, then `sonicate`, then `age`, then `centrifuge`, then `wash`, then `dry`.

## Parameters

### Essential (10)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Precursors (nature, hydration, purity)**<br/>`precursor_identity` |  | dissolve | Sonochemistry distinguishes volatile precursors, which enter the bubble and decompose there in the gas phase (metal carbonyls, giving amorphous products), from non-volatile salts, which react at the interface or in solution with radicals: the precursor therefore determines the reaction site and the product. The precursor is almost always given. | R1, R2 |
| **Precursor concentration**<br/>`molar_concentration` | mol/L | dissolve | Concentration sets the amount of precursor available per bubble and the nucleation rate; a concentrated solute also changes surface tension and viscosity, hence cavitation. It is combined with power per unit volume to compare two protocols. | R2 |
| **Solvent (nature, vapor pressure, viscosity)**<br/>`solvent` |  | dissolve | A solvent with high vapor pressure fills the bubble with vapor, which cushions the implosion and lowers the hot-spot temperature; low-volatility solvents (decane, oils) give more extreme conditions. Water produces H· and OH·, alcohols secondary reducing radicals. The solvent is generally given, its condition (degassed or not) rarely. | R1, R2, R3 |
| **Dissolved or sweep gas (Ar, N2, air, H2) and pretreatment**<br/>`atmosphere` |  | degas | The dissolved gas enters the bubble: a monatomic gas with low thermal conductivity (argon) gives a hotter hot spot than air or nitrogen, and oxygen oxidizes the products or scavenges radicals. Bubbling before and during sonication is therefore part of the recipe. It is often omitted when the author works in air. | R1, R3 |
| **Ultrasonic device (immersed horn or probe, bath, reactor), model**<br/>`ultrasound_device` |  | sonicate | An immersed horn concentrates high intensity near its tip, whereas a bath spreads low and uneven power depending on the position of the vessel: at equal nominal power, the power actually transmitted differs by an order of magnitude. The model and type are often given, the position of the vessel in a bath almost never. | R3, R2 |
| **Ultrasonic frequency**<br/>`frequency` | kHz | sonicate | The frequency sets the resonance size of the bubbles and the sonochemical yield: the efficiency measured by iodide dosimetry depends on frequency but little on cell geometry and instrument. Horns operate around 20 kHz, plate reactors from 200 kHz to 1 MHz. Frequency is often missing for baths. | R4, R1 |
| **Transmitted acoustic power (measured by calorimetry) or intensity**<br/>`acoustic_power` | W | sonicate | The displayed electrical power or an amplitude percentage does not tell what energy reaches the liquid; calorimetry (initial temperature rise of the liquid, P = m·cp·dT/dt) gives the acoustic power, to be related to the volume (W/mL) or the emitting surface (W/cm²). Comparative measurements of three sonicators at 20 kHz showed large differences, and calorimetry itself underestimates the power if the probe cools. Almost never measured in articles. | R3, R5, R4 |
| **Volume of sonicated liquid**<br/>`volume` | mL | sonicate | Power per unit volume, not power alone, governs cavitation density and heating: doubling the volume at equal power halves the energy received per milliliter. The volume can often be deduced from the quantities but is not always given. | R3, R5 |
| **Liquid temperature during sonication (control, cooling bath)**<br/>`temperature` | °C | sonicate | The bulk temperature changes the vapor pressure of the solvent and therefore the intensity of the implosions: a colder liquid gives more violent cavitation, hence the use of ice baths or circulating cells. Without control, a sonicated liquid heats up by several tens of degrees within a few minutes, which also changes precipitation rates. Often given only as a starting temperature. | R1, R3 |
| **Sonication time**<br/>`duration` | min | sonicate | Duration sets the total energy delivered and the amount of radicals produced; beyond conversion, prolonged sonication fragments or aggregates particles and erodes the probe (titanium contamination). The duration is almost always given (stated in 28 sonicate steps out of 30 in v2). | R2 |

### Recommended (10)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Nominal power or set amplitude**<br/>`power` | W | sonicate | Failing a calorimetric measurement, the nominal power or amplitude (in % or µm) together with the instrument model allows the setting to be reproduced on the same instrument. It is not, however, transferable from one device to another. Stated in about one case in six for the sonicate action in the v2 extractions. | R3 |
| **Probe tip diameter**<br/>`probe_tip_diameter` | mm | sonicate | The probe diameter sets the emitting surface, hence the intensity (W/cm²) for a given power, and the volume of liquid effectively treated; the same power on a 3 mm or a 13 mm probe does not produce the same cavitation. Often omitted. | R3, R2 |
| **Vessel: shape, volume, material, immersion depth of the probe**<br/>`vessel_geometry` |  | sonicate | The acoustic field depends on the shape and volume of the vessel and on the immersion depth of the probe (standing waves, reflections); in a bath, the position of the vessel changes the power received. Iodide dosimetry is precisely used to calibrate each setup. Rarely described. | R4, R3 |
| **Pulsed mode (on and off times, duty cycle)**<br/>`pulse_parameters` | s/s | sonicate | Pulsed mode limits heating and probe erosion but reduces the energy delivered in proportion to the duty cycle; a 30 min sonication in 5 s/5 s cycles provides only half the energy of a continuous sonication. Often indicated without the effective total time. | R2 |
| **Additives (surfactant, polymer, radical-scavenging alcohol, auxiliary reductant)**<br/>`growth_modifier` |  | add | Alcohols and surfactants added to water accumulate at the bubble interface and convert OH· radicals into reducing radicals, which speeds up metal reduction; polymers stabilize the particles formed. Their nature and concentration are essential when they are present. | R2 |
| **pH of the solution**<br/>`ph` |  | dissolve | When sonication accompanies hydrolysis or oxide precipitation, pH sets speciation and solubility as in a conventional precipitation; it also changes during sonication of water (formation of H2O2, and of HNO3 under air). Often omitted. | R2 |
| **Calibration of the setup (iodide dosimetry, Fricke dosimetry, or calorimetry)**<br/>`sonochemical_efficiency` | mol/J | sonicate | Potassium iodide dosimetry (0.1 mol/L) related to calorimetric energy gives a sonochemical efficiency that allows different setups to be compared; this is the calibration method proposed as a standard. Synthesis articles almost never give it. | R4, R5 |
| **Separation: centrifugation speed and time**<br/>`centrifuge_speed` | rpm | centrifuge | Sonochemical products are often very small particles or amorphous solids that are hard to sediment; centrifugation speed and time decide the fraction recovered. Often missing. | R2 |
| **Solvent and number of washes**<br/>`wash_solvent` |  | wash | Washing removes the decomposition by-products of the solvent and precursors (organics, H2O2) adsorbed on high-surface-area particles. The number of washes is rarely given. | R2 |
| **Drying temperature**<br/>`temperature` | °C | dry | Sonochemical products are often amorphous or poorly crystallized: hot drying can crystallize or oxidize them, so that the reported phase depends on the drying. To be noted together with the drying mode. | R1 |

## Results to record on the product

- Yield `yield` (%)

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Founding review of sonochemistry: cavitation, hot spots, role of solvent, dissolved gas and bulk temperature. Basis of the grid; no open-access handbook found.
- **R2**: Review of nanomaterial synthesis by sonochemistry (volatile or non-volatile precursors, additives, amorphous products); author's copy online, the publisher's version is paywalled.
- **R3**: Compares the power actually transmitted by three sonicators at 20 kHz and the effect of power, dissolved gas, temperature and solvent: basis of the calorimetric measurement of power. DOI not seen.
- **R4**: Calibration method proposed as a standard (0.1 mol/L KI dosimetry related to calorimetric energy); the efficiency depends on frequency but little on the cell and instrument. This is not an ISO standard: the type "standard" denotes a method recommendation, to be confirmed by the user.
- **R5**: Shows that conventional calorimetry underestimates ultrasonic power (5.71 W versus 4.20 W) and proposes a more reproducible method; justifies distinguishing nominal power from measured power.

</details>
