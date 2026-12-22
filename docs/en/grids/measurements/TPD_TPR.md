<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/TPD_TPR.md">Français</a> · <a href="../../../es/grids/measurements/TPD_TPR.md">Español</a></p>

# Temperature-programmed desorption, reduction and oxidation (NH3, CO2 TPD; H2-TPR; TPO)

`TPD_TPR` · [Back to the measurement grids](README.md)

> Follows the gases released or consumed during heating: acidity, basicity, reducibility.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 2 recommended |
| **Sources** | 4, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Monti D. A. M., Baiker A., Temperature-programmed reduction. Parametric sensitivity and estimation of kinetic parameters, Journal of Catalysis 83 (1983) 323–335. | seminal article | [DOI](https://doi.org/10.1016/0021-9517(83)90058-1) | not yet |
| R2 | Katada N., Niwa M., Analysis of acidic properties of zeolitic and non-zeolitic solid acid catalysts using temperature-programmed desorption of ammonia, Catalysis Surveys from Asia 8 (2004) 161–170. | review | [DOI](https://doi.org/10.1023/B:CATS.0000038534.37849.16) | not yet |
| R3 | Malet P., Caballero A., The selection of experimental conditions in temperature-programmed reduction experiments, Journal of the Chemical Society, Faraday Transactions 1, 84 (1988) 2369–2375. | article on the effect of a parameter | [DOI](https://doi.org/10.1039/F19888402369) | not yet |
| R4 | Niwa M., Katada N., New method for the temperature-programmed desorption (TPD) of ammonia experiment for characterization of zeolite acidity: a review, The Chemical Record (2013). | review | [DOI](https://doi.org/10.1002/tcr.201300009) | not yet |

## Explanation

The sample, placed in a microreactor swept by a gas, is heated at a constant rate; a detector (thermal conductivity detector or mass spectrometer) follows the desorption of a previously adsorbed probe molecule (NH3 or pyridine for acidity, CO2 for basicity), the consumption of hydrogen by oxide reduction (TPR) or that of oxygen (TPO). The peak position informs about site strength or reducibility, their area about the number of sites or the amount of reduced species, once the detector is calibrated. The profiles depend strongly on heating rate, mass and flow rate.

**What the grid covers.** Included: TPD of NH3, pyridine, CO2, H2; TPR with H2 or CO; TPO; pulse chemisorption associated with the same instrument (metal dispersion). Excluded: TGA; infrared spectroscopy of adsorbed pyridine (FTIR), which distinguishes Brønsted and Lewis; catalytic testing (catalytic_test).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Amount and strength of acid (or basic) sites** `acidity` | mmol/g | Area of the NH3 (or CO2) desorption peak converted by calibration, referred to mass; strength is read from the peak temperature or calculated as a desorption enthalpy (Niwa-Katada method). | R2, R4 |
| **Reduction temperature and hydrogen consumption (TPR)** `reducibility` | °C; mmol H2/g | Temperature of the TPR peak maxima and area converted into H2 consumed; the H2/metal ratio gives the degree of reduction expected from an assumed stoichiometry. | R1, R3 |
| **Activation energy of desorption or reduction** `activation_energy` | kJ/mol | Shift of the peak temperature with heating rate (Kissinger method or equivalent), under conditions free of transport limitation. | R1, R3 |

## Settings

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Probe or reactive gas and its concentration (NH3, CO2, 5–10% H2/Ar…)**<br/>`probe_gas` |  | instrument | The probe defines what is measured (total acidity for NH3, basicity for CO2, reducibility for H2); in TPR, the H2 concentration sets the sensitivity and, with the flow rate, the peak shape (Monti and Baiker). Stated in the only v2 measurement. | R1, R2 |
| **Pretreatment (temperature, duration, gas) before adsorption or reduction**<br/>`pretreatment` |  | sample | An uncalcined or hydrated catalyst releases water that is confused with NH3 desorption and masks sites; in TPR, a prior oxidation fixes the initial state. Missing in the only v2 measurement, yet it is what makes two profiles comparable. | R2, R3 |
| **Probe adsorption: temperature, duration or number of pulses, purge of physisorbed species (temperature, duration, steam treatment)**<br/>`adsorption_conditions` |  | acquisition | NH3 adsorbed at too low a temperature or poorly purged adds a peak of physisorbed or weakly bound NH3 near 100–200 °C, which inflates the 'weak' acidity. Katada and Niwa propose a steam purge to remove it. The adsorption and purge conditions set the boundary between weak sites and physisorption. | R2, R4 |
| **Heating rate**<br/>`heating_rate` | °C/min | acquisition | Peak temperatures increase with heating rate; too high a rate merges successive reduction steps. Malet and Caballero show that rate, mass and flow rate must satisfy a common criterion to avoid distorted profiles; several rates allow an activation energy to be extracted (Kissinger). Missing in the only v2 measurement. | R3, R1 |
| **Sample mass**<br/>`sample_mass` | mg | sample | With the flow rate and H2 concentration, the mass sets the characteristic number of Monti and Baiker: too much reducible material locally depletes hydrogen and broadens peaks, too little gives a weak signal. The mass is also the basis for the amount of sites in µmol/g. | R1, R3 |
| **Carrier gas and total flow rate**<br/>`carrier_gas_flow` | mL/min | acquisition | The flow rate controls residence time and readsorption: at low flow, NH3 readsorbs in the pores and TPD peaks shift to high temperatures; in TPR, it enters the Monti and Baiker criterion. | R1, R2 |
| **Detector (thermal conductivity detector, mass spectrometer, monitored masses) and water trap**<br/>`detector` |  | instrument | The thermal conductivity detector responds to any change in thermal conductivity: water formed in TPR or desorbed in TPD must be trapped, otherwise it adds to the signal; the mass spectrometer identifies the species (NH3 m/z 16/17, H2O 18). Seen off-grid in the only v2 measurement. | R4, R3 |
| **Calibration of the detector response (gas loop, reduction of reference CuO or Ag2O)**<br/>`calibration` |  | calibration | Converting peak area into µmol of H2 consumed or NH3 desorbed requires calibration with pulses of known volume or by reduction of an oxide of known stoichiometry. Without it, only peak positions are usable. | R1 |

### Recommended (2)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Temperature range of the program**<br/>`temperature_range` | °C | acquisition | A program stopped too early truncates the reduction peaks of bulk species or the desorption peaks of strong sites; above the calcination temperature, the sample transforms during the measurement. | R3 |
| **Decomposition of profiles into peaks (number, shape, baseline)**<br/>`peak_deconvolution` |  | data processing | The distribution of sites into weak, medium and strong depends on the number of Gaussians fitted and on the temperature bounds chosen; these choices must be given for the amounts per class to be reproducible. | R2 |

<details>
<summary>What each source contributes (4)</summary>

- **R1**: Reference article on TPR: sensitivity of the profile to heating rate, amount of reducible species, flow rate and H2 concentration; proposes a characteristic number for choosing these conditions.
- **R2**: Review of NH3 TPD: role of physical adsorption and readsorption, steam treatment to remove weakly held NH3, calculation of the amount and strength of acid sites.
- **R3**: Shows that a poor choice of heating rate, mass and H2 flow distorts TPR profiles and merges reduction steps; proposes a criterion linking these three quantities.
- **R4**: IRMS-TPD method (coupled infrared and mass spectrometry) that distinguishes Brønsted and Lewis sites; shows the limits of simple NH3 TPD.

</details>
