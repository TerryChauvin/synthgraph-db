# Contrôle automatique des grilles (14/12/2026)

86 grilles (41 méthodes, 45 mesures), 1 538 paramètres/réglages, 556 références. Script : contrôle en lecture seule (sources citées, références orphelines, unités par nom).

```
{'methodes': 41, 'refs': 556, 'params': 1538, 'sans_source': 22, 'mesures': 45}
noms à unités divergentes: 75
  addition_rate {'g/min', 'mL/h', 'mL/min'}
  adsorbent_dose {'g/L', 'g'}
  agitation {'rpm', 'rpm ; m/s'}
  antisolvent {'v/v', 'mL'}
  areal_density {'mg/cm²', 'mg/cm2'}
  atmosphere {None, '% HR'}
  base_pressure {'Pa ou Torr', 'Pa ou mbar'}
  beam_current {'nA ; pA', 'nA'}
  blank_reference {None, 'mg/L'}
  calculation_constant {'nm²', None}
  calibration {None, 'mg/L'}
  calibration_reference {None, 'ppm', 'eV'}
  capping_agent {None, 'mol/mol'}
  centrifuge_speed {'tr/min', 'rpm', 'g ou tr/min', 'g'}
  chamber_pressure {'mbar', 'Pa'}
  concentration {'% massique', 'g/L ; % vol', 'µmol/L ou mmol/L', 'mmol/L', '% massique ou g/mL', 'mg/mL', '% en masse', 'mol/L, mg/mL ou % massique', 'mg/mL ou mol/L', 'mol/L', 'mol/kg', 'mg/mL ou absorbance'}
  concentration_range {'mol/L', 'µg/mL'}
  cooling {None, '°C/min', '°C/min ou °C/s'}
  deposition_rate {'Å/cycle', 'mm/s', 'mm/min ou mm/s', 'nm/s ou Å/s', 'nm/min ou µm/h'}
  detector {None, 'mm² ; eV'}
  dimension {'mm ou gauge', 'µm', 'mm', 'kDa'}
  dispersant {None, 'mg/mL'}
  distance {'mm', 'cm'}
  duration {'h', 'min', 'jour', 's', 'min ou impulsions', 's ou min'}
  equilibration_interval {'min', 's'}
  exposure_time {'min', 'h', 's'}
  field_range {'kOe ou T', 'G ou mT'}
  frequency {'Hz', 'Hz ou kHz', 'kHz', 'GHz', 'MHz'}
  frequency_range {'GHz', 'Hz'}
  gas_flow {'mL/min', 'sccm ou L/min', 'sccm', 'L/min ou bar', 'L/min'}
  instrument_standard {None, 'cm−1', 'eV'}
  internal_standard {None, 'mg'}
  irradiation {None, 'nm, fs/ps/ns', 'nm, mJ/cm2, min', 'nm, ns'}
  laser_power {'mW/cm² ou µJ/cm²', 'µW', 'mW'}
  light_source {'mW/cm²', None}
  mass {'mg', 'mg ou mg/L', 'g', 'g ou m2'}
  mass_ratio {'% massique', 'rapport massique', 'rapport massique ou molaire', 'g/g'}
  measurement_temperature {'°C ; %HR', '°C', 'K'}
  molar_ratio {None, 'sans unité', 'équivalents', 'mol/mol'}
  ph {None, 'sans unité', 'mol/L'}
  potential_current {'V et A', 'V ou mA/cm²', 'V ou mA', 'kV'}
  power {'W, s', 'W ou %', 'W', 'W ou W/cm2'}
  precipitant_agent {None, 'mol/L'}
  precursor_identity {None, '% ou sccm'}
  pressure {'MPa', 'Pa ou mbar', 'kPa', 'bar', 'Pa ou Torr'}
  pressure_range {'p/p0', 'MPa', 'kPa'}
  pretreatment {None, '°C, h'}
  pulse_parameters {'ms', 's/s', 'kHz, %'}
  radiation {'keV ; Å', 'Å', 'Å ; keV'}
  reaction_time {'min', 'jours'}
  repetitions {None, 'cycles', 'couches'}
  residence_time {'ms', 's'}
  roughness_parameter {'nm', 'nm ; µm'}
  sample_container {None, 'mm'}
  sample_mass {'mg', 'g'}
  sample_preparation {'% massique', None, 'mg'}
  sample_to_detector_distance {'m', 'mm'}
  scan_range {'nm⁻¹ ; Å⁻¹', 'eV ou Å−1', 'Å⁻¹', 's⁻¹ ; rad/s', '° 2θ ; Å', 'eV', '° 2θ'}
  scan_size {'µm', 'mm ; µm'}
  scan_step {'° 2θ', 'eV', 'nm'}
  solvent {None, 'mol/mol'}
  specimen_geometry {None, 'mm²', 'mm'}
  spectral_processing {None, 'Hz'}
  spectral_resolution {'cm−1', 'nm'}
  stirring_speed {'tr/min', 'rpm'}
  substrate {None, 'nm'}
  substrate_bias {'V ou eV', 'V'}
  tested_material_dose {'mg', 'µg'}
  thickness {'nm ou µm', 'nm'}
  thickness_used {'µm', 'mm ; cm²', 'nm'}
  volume {'µL', 'mL', 'mL et mm'}
  volume_ratio {'mL/mL', 'v/v', 'mL/mL ou mL/g'}
  water_content {'% massique', 'mol/mol'}
  xray_tube_voltage_current {'kV, mA ou W', 'kV ; mA'}
  yield {'% massique', '%', 'g', 'g/h'}
chemical_activation: réf R5 sans DOI ni URL
chemical_activation: réf R6 sans DOI ni URL
coprecipitation: réf R4 sans DOI ni URL
coprecipitation: réf R6 sans DOI ni URL
electrochemical_synthesis: réf R5 sans DOI ni URL
electrospinning: réf R5 sans DOI ni URL
electrospinning: réf R5 jamais citée
exfoliation: réf R1 sans DOI ni URL
ion_exchange: réf R1 sans DOI ni URL
laser_ablation: réf R5 sans DOI ni URL
post_synthetic_modification: réf R6 sans DOI ni URL
precipitation: réf R4 sans DOI ni URL
sol_gel: réf R10 sans DOI ni URL
solid_state_reaction: réf R1 sans DOI ni URL
solution_film_deposition: réf R3 sans DOI ni URL
solution_film_deposition: réf R7 sans DOI ni URL
solution_film_deposition: réf R11 sans DOI ni URL
solution_reflux: réf R3 sans DOI ni URL
sonochemical: réf R3 sans DOI ni URL
spray_pyrolysis: réf R5 sans DOI ni URL
thermal_treatment: réf R1 sans DOI ni URL
BET: réf R7 sans DOI ni URL
BET: réf R8 jamais citée
BET: réf R9 jamais citée
EDS: réf D4 sans DOI ni URL
FTIR: réf R5 sans DOI ni URL
NMR: réf R5 sans DOI ni URL
SAXS: réf S1 sans DOI ni URL
SAXS: réf S2 sans DOI ni URL
SAXS: réf S2 jamais citée
TGA: réf R4 sans DOI ni URL
UV_vis: réf R4 sans DOI ni URL
UV_vis: réf R9 jamais citée
XPS: réf R7 sans DOI ni URL
XPS: réf R8 sans DOI ni URL
XPS: réf R9 sans DOI ni URL
XPS: réf R10 sans DOI ni URL
XRD: réf R1 sans DOI ni URL
adsorption_test: réf R3 sans DOI ni URL
catalytic_test: réf R4 sans DOI ni URL
chromatography_ms: réf R5 jamais citée
electrical_measurement: réf R2 sans DOI ni URL
neutron_diffraction: réf N2 sans DOI ni URL 
... 43 anomalies
```

## Paramètres sans aucune référence citée (22)
```
deep_eutectic_solvent_synthesis cooling recommande
flow_synthesis wash_solvent recommande
hydrothermal centrifuge_speed recommande
hydrothermal repetitions recommande
hydrothermal drying_mode recommande
hydrothermal temperature recommande
hydrothermal yield recommande
microwave_assisted centrifuge_speed recommande
microwave_assisted wash_solvent recommande
microwave_assisted drying_mode recommande
microwave_assisted yield recommande
reverse_microemulsion stirring_speed recommande
reverse_microemulsion centrifuge_speed recommande
reverse_microemulsion drying_mode recommande
solution_film_deposition mass_ratio essentiel
solution_film_deposition volume essentiel
solution_film_deposition areal_density essentiel
solution_film_deposition addition_mode recommande
solution_reflux stirring_speed recommande
solution_reflux cooling recommande
device_test analyte_exposure_protocol essentiel
device_test applied_potential recommande
```
