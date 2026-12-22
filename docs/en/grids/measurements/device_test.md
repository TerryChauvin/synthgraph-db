<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/device_test.md">Français</a> · <a href="../../../es/grids/measurements/device_test.md">Español</a></p>

# Test of a complete device (photovoltaic cell, light-emitting diode, photodetector, sensor, full battery)

`device_test` · [Back to the measurement grids](README.md)

> Measures the performance of a complete device: solar cell, diode, sensor, battery.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 11 essential, 4 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| R1 | Christians J. A., Manser J. S., Kamat P. V., Best practices in perovskite solar cell efficiency measurements. Avoiding the error of making bad cells look good, Journal of Physical Chemistry Letters 6 (2015) 852–857. | review | [DOI](https://doi.org/10.1021/acs.jpclett.5b00289) | not yet |
| R2 | IEC 60904-3:2019 (éd. 4.0), Photovoltaic devices — Part 3: Measurement principles for terrestrial photovoltaic (PV) solar devices with reference spectral irradiance data. | standard | [link](https://knowledge.bsigroup.com/products/photovoltaic-devices-measurement-principles-for-terrestrial-photovoltaic-pv-solar-devices-with-reference-spectral-irradiance-data) | not yet |
| R3 | Khenkin M. V. et al., Consensus statement for stability assessment and reporting for perovskite photovoltaics based on ISOS procedures, Nature Energy 5 (2020) 35–49. | recommendation | [DOI](https://doi.org/10.1038/s41560-019-0529-5) | not yet |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | article on the effect of a parameter | [DOI](https://doi.org/10.1149/2.0691614jes) | not yet |
| R5 | Anaya M., Rand B. P., Holmes R. J., Credgington D., Bolink H. J., Friend R. H., Wang J., Greenham N. C., Stranks S. D., Best practices for measuring emerging light-emitting diode technologies, Nature Photonics 13 (2019) 818–821. | review | [DOI](https://doi.org/10.1038/s41566-019-0543-y) | not yet |

## Explanation

The material is integrated into a device (solar cell, LED, photodetector, gas or humidity sensor, full battery) whose performance is measured under standardized or declared conditions: current-voltage characteristic under AM1.5G illumination, external quantum efficiency, luminance and emission spectrum, response and response time to a stimulus, capacity and energy of a full cell, stability over time. Performance depends on the whole architecture, on the active area actually measured, on source calibration, scan protocol and environment, and is compared over a sufficient number of devices.

**What the grid covers.** Included: photovoltaic cells (perovskite, organic, dye-sensitized, silicon, chalcogenide), LEDs (OLED, QLED, PeLED) and LED color-converting phosphors, photodetectors, resistive gas or humidity sensors, transistors, full batteries and assembled supercapacitors, thermoelectric devices. Excluded: the electrode alone in a half-cell (electrochemistry), the resistivity of a film (electrical_measurement), the photoluminescence of the material (PL), the membrane in filtration (membrane_filtration).

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Photovoltaic power conversion efficiency** `PCE` | % | PCE = Jsc·Voc·FF/Pin under AM1.5G at 100 mW/cm², on the mask area; state the scan direction or give the stabilized value. | R2, R1 |
| **Open-circuit voltage** `Voc` | V | Voltage at zero current on the J-V curve under illumination. | R1 |
| **Short-circuit current density** `Jsc` | mA/cm² | Current at zero voltage relative to the mask area; to be checked against the EQE integral. | R1 |
| **Fill factor** `fill_factor` | % | FF = Pmax/(Jsc·Voc). | R1 |
| **External quantum efficiency (cell) or emission EQE (LED)** `IPCE_EQE` | % | Cell: electrons collected per incident photon as a function of λ; LED: photons emitted per injected electron, with the declared collection geometry. | R1, R5 |
| **CIE coordinates, color temperature, luminance, luminous efficacy** `emission_color_metrics` | cd/m² ; lm/W | Calculated from the spectrum measured with a spectroradiometer and the color matching functions; luminance measured in the declared geometry. | R5 |
| **Photocurrent, responsivity, detectivity** `photocurrent` | A ; A/W | Current under illumination minus dark current, relative to the optical power incident on the active area at the declared voltage. |  |
| **Light-to-dark current ratio** `photocurrent_on_off_ratio` |  | Ilight/Idark at declared voltage and illumination. |  |
| **Rise and decay times** `photoresponse_time` | ms | Time between 10 and 90% (or 90 and 10%) of the signal when the light is switched; depends on the load resistance and the oscilloscope. |  |
| **Sensor response, response and recovery times, limit of detection** `sensor_response` | % ; s | Response = Ra/Rg (reducing gas, n-type) or ΔR/R0 at a given concentration; time to 90% of the change. |  |
| **Device stability (T80, capacity retention of a full cell)** `retention_stability` | h ; % | Time after which performance falls to 80% of its initial value (or after burn-in) according to the declared ISOS protocol. | R3, R4 |

## Settings

### Essential (11)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Complete device architecture (layer stack, materials, thicknesses, electrodes; n-i-p or p-i-n; N/P of a full battery)**<br/>`device_architecture` |  | sample | The performance of a device is that of the stack: the same absorber material gives different efficiencies depending on the transport layers and electrodes. For a full battery, the negative/positive capacity ratio (N/P) and the amount of electrolyte set the cycling behavior. Stated in 5 of 6 v2 measurements. | R1, R4 |
| **Device active area and aperture mask (mask area)**<br/>`active_area` | cm² | sample | Without a mask, light scattered at the edges increases the photocurrent and apparent efficiency of a small cell; Christians et al. recommend a mask of known area smaller than the electrode. The current density depends directly on the area used. Missing in all 6 v2 measurements: it is the most often omitted cell of the technique. | R1 |
| **Illumination: spectrum (AM1.5G), irradiance (100 mW/cm²), simulator class, filter; wavelength and power for a photodetector**<br/>`illumination`<br/>*only if: photoactive device* | mW/cm² | instrument | The conversion efficiency is defined under the AM1.5G reference spectrum at 1,000 W/m² (IEC 60904-3); an off-class simulator or a poorly set irradiance directly changes Jsc and the efficiency. For a photodetector, the responsivity is meaningful only at a given wavelength and optical power. Stated in 5 of 6 v2 measurements. | R2, R1 |
| **Illumination calibration (certified reference cell, KG5 filter) and spectral mismatch correction**<br/>`calibration` |  | calibration | Setting the irradiance with a reference cell whose spectral response differs from that of the device introduces a spectral mismatch error; comparing Jsc with the integral of the EQE over the AM1.5G spectrum serves as a check. | R2, R1 |
| **Current-voltage scan: direction (forward, reverse), rate or step and delay, range, preconditioning (light, voltage)**<br/>`jv_scan_protocol`<br/>*only if: device characterized by J-V curve (solar cell, diode)* |  | acquisition | Perovskite cells show hysteresis: the efficiency changes with scan direction and rate and with preconditioning; Christians et al. ask for both directions and the rate to be published so as not to "make a bad cell look good". | R1 |
| **LED: emission collection (integrating sphere or goniometer, Lambertian assumption), spectroradiometer, luminance meter**<br/>`emission_collection_geometry`<br/>*only if: light-emitting device* |  | instrument | The external quantum efficiency of an LED calculated from forward luminance assumes Lambertian emission; if the emission is not Lambertian, the error can be large. Anaya et al. recommend an integrating sphere or an angular measurement. | R5 |
| **Sensor: analyte, concentration range, carrier gas, flow rate, operating temperature, humidity, exposure and recovery times, definition of the response**<br/>`analyte_exposure_protocol`<br/>*only if: sensor* |  | acquisition | The response of a resistive gas sensor depends on operating temperature, humidity and flow rate; the definition of the response (Ra/Rg, ΔR/R) and of the response times (90% of the signal) must be explicit to compare two sensors. | none |
| **Full battery or assembled supercapacitor: rates, cut-off voltages, formation cycles, temperature**<br/>`cycling_protocol`<br/>*only if: cycled device (battery, supercapacitor)* |  | acquisition | As in a half-cell, the capacity and retention of a full cell depend on rate, cut-off voltages and formation; Long et al. standardize these protocols for full cells. | R4 |
| **Measurement environment (glove box, air, relative humidity, temperature) and encapsulation**<br/>`atmosphere` |  | acquisition | Perovskite and organic devices degrade with humidity and oxygen; a measurement in a glove box and a measurement in air of an unencapsulated device do not give the same performance or stability. Replaces the catch-all setting measurement_conditions, stated in all 6 v2 measurements. | R3 |
| **Stability protocol (ISOS-D, ISOS-L, ISOS-T…; illumination, temperature, load, duration, T80 criterion)**<br/>`stability_protocol` | h | acquisition | The consensus statement by Khenkin et al. defines aging protocols and the information to publish (conditions, encapsulation, electrical state); "1,000 h stability" without a protocol cannot be compared. | R3 |
| **Number of devices measured and statistics (mean, standard deviation, histogram), in addition to the best one**<br/>`replicates` |  | acquisition | The best device is not representative; Christians et al. ask for the distribution of performance over a batch of devices. Seen off-grid in 1 v2 measurement. | R1, R3 |

### Recommended (4)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Stabilized power output (maximum power point tracking or current at fixed voltage) and duration**<br/>`stabilized_output_measurement` | s | acquisition | Tracking at the maximum power point for a few minutes gives an efficiency unaffected by hysteresis; it is recommended for any cell with hysteresis. | R1 |
| **External quantum efficiency: setup (monochromator, bias light, modulation), spectral range, photodiode calibration**<br/>`eqe_measurement` |  | acquisition | The EQE integrated over the AM1.5G spectrum must match Jsc within a few percent; a discrepancy signals an irradiance or area problem. | R1, R2 |
| **Applied bias or gate voltage (photodetector, transistor, sensor)**<br/>`applied_potential` | V | acquisition | The photocurrent, on/off ratio and responsivity of a photodetector increase with the applied voltage; a value without a voltage cannot be compared. | none |
| **Device temperature during measurement**<br/>`measurement_temperature` | °C | acquisition | The open-circuit voltage of a cell decreases as temperature rises; under a simulator, a non-thermostatted cell heats up. The reference standard sets 25 °C. | R2 |

<details>
<summary>What each source contributes (5)</summary>

- **R1**: Viewpoint on measurement errors for perovskite cells: J-V hysteresis with scan direction and rate, aperture mask, maximum power point tracking, statistics over several cells.
- **R2**: Terrestrial reference spectrum (AM1.5G) and principles of power measurement of photovoltaic devices; also used to classify solar simulators (IEC 60904-9).
- **R3**: Consensus statement (59 authors) based on the ISOS protocols: aging conditions (dark, light, heat, cycling), quantities to report (T80, conditions, encapsulation) to compare stabilities.
- **R4**: Standardizes coin cell assembly and cycling protocols (formation, rates, number of cells); shows that coin cell reproducibility requires fixed assembly parameters and statistics over several cells.
- **R5**: Recommendations for measuring organic, quantum dot and perovskite LEDs in a reliable and comparable way (external quantum efficiency, luminance, spectrum, lifetime).

</details>
