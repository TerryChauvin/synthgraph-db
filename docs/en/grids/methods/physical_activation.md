<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/physical_activation.md">Français</a> · <a href="../../../es/grids/methods/physical_activation.md">Español</a></p>

# Physical activation (CO2, steam)

`physical_activation` · [Back to method grids](README.md)

> CO2 or steam etches pores into a carbon at high temperature, without any chemical agent.

| Grid record | |
|---|---|
| **Status** | ⚪ To be written |
| **Validated by** | no one so far |
| **Written by** | starting list created on 2026-12-14, without verified text or sources |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 5 essential, 2 recommended |
| **Sources** | none |

## Explanation

Development of the porosity of a carbon by partial gasification under an oxidizing gas (CO2, steam, air) at high temperature, without a chemical agent.

**What the grid covers.** Included: activation with CO2, steam or air, and the physical step of a combined activation. Excluded: activation with KOH, ZnCl2, H3PO4 (chemical_activation) and carbonization alone (pyrolysis_carbonization).

**Usual steps**: `activate`, then `heat`.

## Parameters

### Essential (5)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Oxidizing gas (CO2, H2O, air) and purity**<br/>`activating_gas` |  | activate | To be written and sourced (grid created by the v2.1 decision). | none |
| **Gas flow rate**<br/>`gas_flow` | mL/min | activate | To be written and sourced (grid created by the v2.1 decision). | none |
| **Activation temperature**<br/>`temperature` | °C | activate | To be written and sourced (grid created by the v2.1 decision). | none |
| **Activation time**<br/>`duration` | h | activate | To be written and sourced (grid created by the v2.1 decision). | none |
| **Heating rate**<br/>`heating_rate` | °C/min | activate | To be written and sourced (grid created by the v2.1 decision). | none |

### Recommended (2)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Inert atmosphere during heating and cooling**<br/>`purge_atmosphere` |  | heat | To be written and sourced (grid created by the v2.1 decision). | none |
| **Mass of precursor treated**<br/>`sample_mass` | g | activate | To be written and sourced (grid created by the v2.1 decision). | none |

## Results to record on the product

- Burn-off `burn_off` (wt %)
