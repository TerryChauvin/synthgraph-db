<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/methodes/room_temperature_crystallization.md">Français</a> · <a href="../../../es/grids/methods/room_temperature_crystallization.md">Español</a></p>

# Room-temperature solution crystallization (MOFs, COFs, coordination polymers)

`room_temperature_crystallization` · [Back to method grids](README.md)

> A crystalline framework (MOF, COF) forms simply by mixing the solutions, at 40 °C at most.

| Grid record | |
|---|---|
| **Status** | ⚪ To be written |
| **Validated by** | no one so far |
| **Written by** | starting list created on 2026-12-14, without verified text or sources |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 8 essential, 2 recommended |
| **Sources** | none |

## Explanation

Crystallization of a coordination or covalent network by simply mixing the precursors in solution, at a temperature of at most 40 °C, without a closed vessel (ZIF-8 or HKUST-1 at room temperature, interfacial COF).

**What the grid covers.** Included: direct mixing, slow diffusion, liquid-liquid interface, with or without modulator. Excluded: autoclave synthesis (solvothermal), reflux heating (solution_reflux), surfactant self-assembly (self_assembly).

**Usual steps**: `dissolve`, then `mix`, then `add`, then `age`, then `stir`.

## Parameters

### Essential (8)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Metal salt and hydration state**<br/>`metal_precursor` |  | dissolve | To be written and sourced (grid created by the v2.1 decision). | none |
| **Organic linker**<br/>`linker` |  | dissolve | To be written and sourced (grid created by the v2.1 decision). | none |
| **Metal / linker molar ratio**<br/>`metal_linker_ratio` | mol/mol | mix | To be written and sourced (grid created by the v2.1 decision). | none |
| **Modulator (monocarboxylic acid, base) and amount**<br/>`modulator` | equivalents | add | To be written and sourced (grid created by the v2.1 decision). | none |
| **Solvent or mixture**<br/>`solvent` |  | dissolve | To be written and sourced (grid created by the v2.1 decision). | none |
| **Precursor concentration**<br/>`molar_concentration` | mol/L | mix | To be written and sourced (grid created by the v2.1 decision). | none |
| **Crystallization temperature**<br/>`temperature` | °C | age | To be written and sourced (grid created by the v2.1 decision). | none |
| **Crystallization time**<br/>`duration` | h | age | To be written and sourced (grid created by the v2.1 decision). | none |

### Recommended (2)

Recorded only if the article gives them.

| Parameter | Unit | Step | Why it matters | Sources |
|---|---|---|---|---|
| **Order of addition of the solutions**<br/>`addition_order` |  | add | To be written and sourced (grid created by the v2.1 decision). | none |
| **Stirring during crystallization**<br/>`stirring_speed` | rpm | stir | To be written and sourced (grid created by the v2.1 decision). | none |
