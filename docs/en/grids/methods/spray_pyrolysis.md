<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/spray_pyrolysis.md">Français</a> · <a href="../../../es/grids/methods/spray_pyrolysis.md">Español</a></p>

# Spray pyrolysis (furnace, hot substrate, flame)

`spray_pyrolysis` · [Back to method grids](README.md)

> Solution droplets pass through a furnace or a flame, or onto a hot substrate, and become a solid.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 12 essential, 5 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Messing G. L., Zhang S.-C., Jayanthi G. V., Ceramic powder synthesis by spray pyrolysis, Journal of the American Ceramic Society 76 (1993) 2707–2726. | review | [DOI](https://doi.org/10.1111/j.1151-2916.1993.tb04007.x) | not yet |
| R2 | Teoh W. Y., Amal R., Mädler L., Flame spray pyrolysis: an enabling technology for nanoparticles design and fabrication, Nanoscale 2 (2010) 1324–1347. | review | [DOI](https://doi.org/10.1039/c0nr00017e) | not yet |
| R3 | Perednis D., Gauckler L. J., Thin film deposition using spray pyrolysis, Journal of Electroceramics 14 (2005) 103–111. | review | [link](https://www.ovid.com/journals/jelec/abstract/00124137-200514020-00002~thin-film-deposition-using-spray-pyrolysis) | not yet |
| R4 | Jossen R., Pratsinis S. E., Stark W. J., Mädler L., Criteria for flame-spray synthesis of hollow, shell-like, or inhomogeneous oxides, Journal of the American Ceramic Society 88 (2005) 1388–1393. | article on the effect of a parameter | [DOI](https://doi.org/10.1111/j.1551-2916.2005.00249.x) | not yet |
| R5 | Mueller R., Mädler L., Pratsinis S. E., Nanoparticle synthesis at high production rates by flame spray pyrolysis, Chemical Engineering Science 58 (2003) 1969–1976. | article on the effect of a parameter | no link | not yet |

## Explanation

A precursor solution is atomized into droplets (ultrasonic nebulizer, two-fluid nozzle, electrospray) that are carried by a gas into a tube furnace, sprayed onto a heated substrate, or burned in a flame. Each droplet evaporates, the solute precipitates, decomposes and densifies into a particle (one droplet gives one particle in classical pyrolysis) or vaporizes and renucleates into nanoparticles (flame pyrolysis). Spherical powders from 10 nm to a few micrometers, dense, hollow or porous, or thin films and coatings are obtained, continuously and within a few seconds of residence.

**What the grid covers.** Included: aerosol pyrolysis in a furnace (powders), spray deposition onto a hot substrate (films), flame spray pyrolysis (FSP) and flame-assisted pyrolysis, salt-assisted pyrolysis. Excluded or to be combined: low-temperature spray drying without decomposition does not belong here; cold spraying of an ink belongs to solution_film_deposition; annealing of powders or films after deposition is described with thermal_treatment; volume combustion of a nitrate-fuel solution belongs to solution_combustion.

**Usual steps**: `dissolve`, then `mix`, then `spray`, then `collect`, then `anneal`, then `calcine`.

## Parameters

### Essential (12)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Precursors (nitrates, chlorides, acetates, alkoxides, organometallics) and additives**<br/>`precursor_identity` |  | dissolve | The solubility, melting point and decomposition temperature of the precursor decide whether the droplet dries into a dense particle or a hollow crust: a sparingly soluble salt precipitates early at the surface and gives hollow spheres. In flame, Jossen et al. establish criteria: precursors and solvents of low enthalpy or low boiling point favor hollow or inhomogeneous particles. The exact chemical form and additives (urea, citric acid, salts) are indispensable. | R1, R4, R2 |
| **Solution concentration**<br/>`molar_concentration` | mol/L | dissolve | In classical pyrolysis, each droplet gives one particle: the final diameter varies as the cube root of the concentration multiplied by the droplet diameter. Messing et al. show that a concentration close to critical supersaturation, with slow drying, gives dense particles. In flame, concentration controls nanoparticle size through coalescence. | R1, R2 |
| **Solvent (water, ethanol, xylene, 2-ethylhexanoic acid) and proportions**<br/>`solvent` |  | dissolve | In a furnace, the solvent sets the evaporation rate of the droplet and hence the morphology; in flame, it is also a fuel: its combustion enthalpy and boiling point compared with those of the precursor decide between homogeneous gas-phase conversion (uniform nanoparticles) and in-droplet conversion (large hollow particles). Jossen et al. give the criteria. | R4, R2 |
| **Atomizer (ultrasonic and its frequency, two-fluid nozzle, electrospray) and droplet diameter**<br/>`atomizer_type` |  | spray | The atomizer sets droplet size and dispersity, hence those of the particles: an ultrasonic nebulizer at 1.7 MHz gives droplets of a few micrometers, a two-fluid nozzle larger and more dispersed droplets. Messing et al. identify atomization as the main factor of the size distribution. The type and frequency are often given, the droplet diameter rarely. | R1, R3 |
| **Solution flow rate**<br/>`addition_rate` | mL/min | spray | In flame, the liquid flow rate and that of the dispersion gas set the flame height and temperature and the residence time at high temperature, hence particle size (a few nanometers to a few tens). For films, the flow rate controls substrate cooling by the droplets and the deposition rate. | R2, R3, R5 |
| **Carrier gas (air, N2, Ar, O2, reducing mixture)**<br/>`atmosphere` |  | spray | The carrier gas sets the decomposition atmosphere: air or O2 for oxides, N2/H2 for metals or reduced phases. It changes the oxidation state and the residual carbon from organic precursors. | R1 |
| **Carrier gas flow rate**<br/>`gas_flow` | L/min | spray | With the reactor volume, the flow rate sets the residence time of droplets in the hot zone (a few seconds in a furnace) and hence the extent of decomposition and crystallinity; it also affects droplet concentration and their coalescence. | R1, R3 |
| **Flame pyrolysis: dispersion O2 flow rate and pressure drop at the nozzle**<br/>`dispersion_gas_flow` | L/min | spray | In FSP, the dispersion gas atomizes the liquid and feeds combustion; its flow rate and the pressure drop at the nozzle set droplet size, flame height and residence time. Teoh et al. and Mueller et al. show that the ratio of liquid to gas flow rates is a main lever of particle size and surface area. | R2, R5 |
| **Furnace (zones) or reactor temperature**<br/>`temperature` | °C | spray | The furnace wall temperature sets the drying, decomposition and densification of particles during their brief residence; several zones at different temperatures separate slow drying from decomposition. Messing et al. show that too fast a drying gives hollow or burst particles. The set point of each zone is needed. | R1, R3 |
| **Film deposition: substrate surface temperature**<br/>`temperature` | °C | spray | Perednis and Gauckler call it the most critical parameter of spray deposition: it decides whether droplets spread and decompose on the substrate (dense film) or dry before impact (powdery film), and controls roughness, cracking and crystallinity. The displayed temperature of the hot plate often exceeds that of the surface; which one must be specified. | R3 |
| **Film deposition: nozzle-substrate distance**<br/>`distance` | cm | spray | The distance sets the time of flight, hence the state of the droplet on impact (liquid, dry, already decomposed) and the area covered; it interacts with substrate temperature and flow rate. It is often given, but not always. | R3 |
| **Film deposition: substrate and its preparation**<br/>`substrate` |  | spray | The thermal conductivity and nature of the substrate (glass, FTO, silicon, steel) control surface temperature and adhesion; a poorly cleaned substrate gives a discontinuous film. The substrate also sets the possible crystalline orientation. | R3 |

### Recommended (5)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Flame pyrolysis: pilot flame (CH4 and O2 flow rates), sheath gas**<br/>`pilot_flame` | L/min | spray | The pilot flame ignites and stabilizes the jet; the sheath gas controls air entrainment and cooling. These flow rates modify the thermal profile of the flame and must be given to reproduce particle size. | R2 |
| **Residence time in the hot zone (calculated or measured)**<br/>`residence_time` | s | spray | The residence time, which can be calculated from the flow rate, temperature and reactor geometry, determines crystallinity and phase purity at the outlet; reporting it makes different setups comparable. Rarely given. | R1 |
| **Reactor dimensions (tube diameter and length, heated length)**<br/>`dimension` | mm | spray | The tube geometry and heated length, with the flow rate, set the residence time and thermal gradients; without them, a temperature and a flow rate cannot be transferred from one setup to another. | R1 |
| **Film deposition: number of spray passes or cycles and pause between cycles**<br/>`repetitions` |  | spray | Intermittent spraying lets the substrate return to temperature between two passes; the number of passes sets the thickness. Continuous spraying cools the substrate and changes the microstructure. Total duration and pauses are often omitted. | R3 |
| **Powder collection (filter, electrostatic precipitator, cyclone) and fraction recovered**<br/>`collection_method` |  | collect | The collector selects part of the distribution: a cyclone loses the finest particles, a filter retains them all; the analyzed powder is therefore not necessarily representative of the whole aerosol. The collection method and collection yield are to be given. | R1, R2 |

## Results to record on the product

- Collection yield or production rate `yield` (g/h)

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Reference review of aerosol pyrolysis for powders: process parameters (atomization, concentration, temperature, residence time), formation of dense or hollow particles depending on supersaturation and drying. Serves as background for the grid.
- **R2**: Reference review of flame pyrolysis: reactor design, chemistry of precursors and solvents, flow rates, products (mixed oxides, metals, core-shell).
- **R3**: Review of the effects of spray parameters on film quality: substrate surface temperature is the most critical parameter (roughness, cracking, crystallinity). DOI not recorded on the page consulted.
- **R4**: Criteria (combustion enthalpy, boiling and decomposition points of precursor and solvent) that decide between homogeneous nanoparticles and hollow or inhomogeneous particles in flame. DOI taken from the bibliography of an open-access article (Teoh, Materials 2013).
- **R5**: Effect of liquid and dispersion gas flow rates and concentration on particle size and surface area at high production rate. Reference taken from the bibliography of an open-access article (PMC3568747); DOI not recorded.

</details>
