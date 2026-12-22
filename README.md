<!-- langues --><p align="center"><b>English</b> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a></p>

# SynthGraph

### Toward an atlas of materials synthesis routes

> **Data.** The `synthese.db` SQLite database is attached to the [V1.0](https://github.com/TerryChauvin/synthgraph-db/releases/tag/V1.0) release. This repository holds the JSON extractions, critiques, decision logs, audit reports, article texts (`corpus/`, under each article's own licence) and the code. Since that release, the notation of exponents (`10^n`) has been corrected in `donnees/extractions/` and `corpus/`. Each program is explained in [ARCHITECTURE.md](ARCHITECTURE.md) (in French).

## Goal

Connect, for each published material, **the precursors, the synthesis method, its parameters and the resulting properties**, in a single graph drawn from the scientific literature. Every value points word for word to the sentence of the article that gives it.

> **Fundamental rule**
>
> By following a route of the graph, a chemist must be able to **fully repeat the synthesis** and **obtain the same properties** as in the article.

The grids, the rules and the audits all serve this goal. When the article does not give enough information to reach it, the graph shows exactly what is missing.

```mermaid
flowchart LR
  classDef lit fill:#fbfaf6,stroke:#9a9a94,stroke-dasharray:5 4,color:#555
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  subgraph LIT["SCIENTIFIC LITERATURE: everything comes from here"]
    direction LR
  P1["zinc nitrate"]:::pre
  P2["titanium isopropoxide"]:::pre
  P3["2-methylimidazole"]:::pre
  P4["SbCl3 + L-cysteine"]:::pre
  M1["hydrothermal<br/>T, time, filling"]:::proc
  M2["sol-gel<br/>pH, molar ratio"]:::proc
  M3["room-temperature crystallization<br/>metal/ligand ratio"]:::proc
  M4["calcination<br/>T, ramp, atmosphere"]:::proc
  ZnO(["ZnO"]):::mat
  TiO2(["TiO2"]):::mat
  ZIF(["ZIF-8"]):::mat
  Sb(["Sb2S3"]):::mat
  G{{"band gap"}}:::prop
  B{{"BET surface area"}}:::prop
  PH{{"phase"}}:::prop
  C{{"capacity"}}:::prop
  P1 --> M1 & M3
  P2 --> M2
  P3 --> M3
  P4 --> M1
  M1 --> ZnO & Sb
  M2 --> M4 --> TiO2
  M3 --> ZIF
  ZnO --- G & PH
  TiO2 --- G & B & PH
  ZIF --- B
  Sb --- PH & C
  end
  class LIT lit
```

<sub><b>Figure 1. The web of the atlas.</b> Gray: precursors; orange: methods and parameters; blue: materials; purple: properties. Illustrative diagram.</sub>

## Why

There is no open database that links the complete recipe, the variants tested and the properties obtained. Some recipes remain industrial secrets; the others are scattered across thousands of articles, in prose, with missing parameters. Gathering them, with proof for every value, opens several uses:

- **Inverse design**: start from the target properties (band gap, surface area, capacity) and trace back to the routes and conditions that produced them.
- **Plan a synthesis**: suggest starting conditions for a new material from similar materials. This is what models trained on recipes extracted from the literature do ([Kononova et al., 2019](https://doi.org/10.1038/s41597-019-0224-1); [Kim et al., 2020](https://doi.org/10.1021/acs.jcim.9b00995)), up to the autonomous laboratories that draw their first recipes from them ([Szymanski et al., 2023](https://doi.org/10.1038/s41586-023-06734-w)).
- **Less energy-intensive routes**: for the same material, compare temperature, time, solvents and atmosphere, and find the most economical route that still gives the desired result.
- **Know which parameters matter**: link each variation tested by the authors to its effect on the properties.
- **See what articles do not say**: every missing parameter is flagged, which measures the reproducibility of the literature and shows what to ask, impute or test.

## The rules of the project

To respect the fundamental rule, every piece of data rests on a quote. In the current format (V2.1), it always has one of these states:

| State | What it means | How it is checked |
|---|---|---|
| **Stated** | The value is in the article, with the exact sentence that gives it. | The code finds the sentence word for word in the text, and the number in the sentence. |
| **Read from a figure** | The value is read from a chart; the figure is named ("Fig. 3b"). | Figure name mandatory; the fidelity review rereads it. |
| **Not stated** | The grid expects this parameter and the article does not give it. The gap is flagged, not filled. | Every grid cell must be extracted, not stated or not applicable. |
| **Not applicable** | The question does not arise at this step: for example, the concentration of toluene added pure. Nothing is missing in the article. | Reason given, or condition provided for in the grid. |
| **Off-grid** | The value is in the article, but the grid does not provide for it. It is kept, with its sentence. Example: graphite stirred at 300 rpm, in a dispersion step where the speed is not asked for. | Quote checked like the others. A new name must be defined. |
| **Deduced, flagged** | Only an obvious unit missing from the text ("calcined at 550 for 2 h"). | Marked `unit_inferred`, with an open doubt. |

No value is invented or calculated in place of the author. Conversions to SI units are stored in a separate column, and interpretations (mechanism, limits) are annotations kept apart from the extracted data.

## Progress

```mermaid
flowchart LR
  V1["<b>V1</b> · Oct. 2026<br/>checked extraction<br/>of 500 publications"] --> V2["<b>V2</b> · Oct.–Dec. 2026<br/>grids of essential parameters,<br/>rules of the project and the graph"]
  V2 --> V3["<b>V2.1</b> · Dec. 2026<br/>addition of the grids<br/>for property measurements"]
  V3 --> N["<b>next</b><br/>complete database in V2.1,<br/>graph"]
```

<sub><b>Figure 2. The versions.</b></sub>

| Version | What it does | Problem solved | State |
|---|---|---|---|
| **V1** | AI agents extract each synthesis route; two independent critics reread; the code checks every quote word for word. | Recipes existed only in prose, with no verifiable value: each value now carries its quote. | Published (500 publications, version V1.0) |
| **V2** | A grid of essential parameters for each synthesis method (43), a common vocabulary, written rules for the project and for the graph. | Methods remained generic, essential parameters undefined and names free (16,577 property names): two routes could not be compared. | Vocabulary tested on 50 publications; grids and rules written afterwards |
| **V2.1** | A grid of settings for each measurement technique (45), on top of the synthesis grids; each cell is extracted, not stated or not applicable. | A property was given without its measurement conditions: two values with the same name were not comparable. | Synthesis and measurement grids tested together on 50 publications |
| **Next** | Apply V2.1 to the 500 publications, then build the graph from the validated rules. | — | To come |

Each version with its annotated examples: [the versions in detail](docs/en/versions.md).

## Contents of the latest version

<!-- Bloc à régénérer à chaque version publiée (programmes/analyses/chiffres_accueil.py). -->

**The published version is V1.0.** Download it here: [`synthgraph-db`](https://github.com/TerryChauvin/synthgraph-db).

| V1.0 database | |
|---|---|
| Publications | 500 |
| Synthesis routes, variants included | 5 338 |
| Different materials | 2 387 |
| Quotes checked word for word | 95 053 |

V2.1 is being tested on 50 publications and is not published yet. Its figures are compared with those of V1 in [quality measurement](docs/en/quality.md).

## Use the database

1. Download `synthese.db` from the [published version](https://github.com/TerryChauvin/synthgraph-db/releases).
2. Open it with an SQLite reader, for example DB Browser for SQLite, or with Python.
3. Follow the [chemist's guide](docs/en/chemist_guide.md): read the sheet of a synthesis, compare two variants, find what the article does not say.

## The database at a glance

What was studied in the publications of the published version (V1, 500 publications).

<table>
<tr><td width="50%"><img src="docs/img/readme/carte_familles_en.svg" width="100%"></td><td width="50%"><img src="docs/img/readme/carte_methodes_en.svg" width="100%"></td></tr>
<tr><td><img src="docs/img/readme/carte_proprietes_en.svg" width="100%"></td><td><img src="docs/img/readme/carte_limites_en.svg" width="100%"></td></tr>
</table>

<sub><b>Figure 3. What was studied.</b> 500 publications, V1.</sub>

## Extraction quality

- **No untraceable quote**: the code refuses any sentence absent from the article (95,053 quotes checked).
- **0.14% of wrong values** at full rereading in V1 (16 out of 11,285), all corrected. This rereading was done by AI agents.
- **Blind re-extraction** (V1, 20 publications): a second agent, without seeing the database, confirms 91.5% of the parameters and 83.6% of the results.
- **Still to be measured**: blind re-extraction in V2.1, and agreement with a chemist.

<p align="center"><img src="docs/img/readme/carte_versions_en.svg" width="100%"></p>

<sub><b>Figure 4. The three versions compared.</b> "Numbers recovered": share of the numbers in the article that are found in the extraction. Some are off topic (a commercial sample, for example): 100% is not expected.</sub>

All the measurements and their limits: [quality measurement](docs/en/quality.md).

## Example: a zinc MOF by sonication

A real V2.1 route ([Heliyon, 2020](https://doi.org/10.1016/j.heliyon.2020.e03231)): each step carries its parameters, stated or marked "not stated" when the article does not give them, and each property points to the measurement that gives it.

```mermaid
flowchart TB
  classDef pre fill:#f3f3f0,color:#1a1a1a,stroke:#9a9a94
  classDef proc fill:#e8a33d,color:#1a1a1a,stroke:#e8a33d
  classDef mat fill:#1f6f8b,color:#fff,stroke:#1f6f8b
  classDef prop fill:#7a3e9d,color:#fff,stroke:#7a3e9d
  R1["zinc nitrate<br/>0.12 mmol"]:::pre
  R2["2,6-pyridine-<br/>dicarboxylic acid 0.12 mmol"]:::pre
  R3["SDS 0.077 mmol<br/>+ hexane 8 mL"]:::pre
  S1["<b>dissolve</b><br/>solvent: water, 21 mL<br/>stirring: ?"]:::proc
  S2["<b>add</b>"]:::proc
  S3["<b>stir</b><br/>temperature: 85 °C<br/>time: 1 h<br/>speed: ?"]:::proc
  S4["<b>sonicate</b><br/>power: 175 W<br/>temperature: 40 °C<br/>time: 21 min<br/>frequency: ?"]:::proc
  S5["<b>age</b><br/>time: 30 min<br/>temperature: ?"]:::proc
  S6["<b>centrifuge</b><br/>speed: ?<br/>time: ?"]:::proc
  S7["<b>wash</b><br/>with: DMF<br/>volume: ?<br/>number of washes: ?"]:::proc
  M(["Zn-MOF"]):::mat
  P1{{"BET 800 m²/g<br/>pores 3.4 nm"}}:::prop
  P2{{"crystallites 41 nm (XRD)<br/>particles 97 nm (SEM)"}}:::prop
  P3{{"decomposition 218 °C (TGA)"}}:::prop
  P4{{"S. aureus zone 17 mm<br/>E. coli 8.6 mm"}}:::prop
  R1 & R2 --> S1 --> S2
  R3 --> S2
  S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> M
  M --- P1 & P2 & P3 & P4
```

<sub><b>Figure 5. A real route, the Zn-MOF.</b> One orange box = a single action, with its parameters. "?" = not stated in the article (main cells only). Values extracted in V2.1 (PMC6994313).</sub>

## Methodology of the latest version (V2.1)

```mermaid
flowchart TD
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef etat fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  A["Open access article<br/>text, tables, figures, supplementary files"]:::fich --> B(["The agent reads the whole article,<br/>chooses methods and techniques,<br/>writes a first draft"]):::agent
  B --> C["A program outputs the grids<br/>for these methods and techniques"]:::prog
  C --> D(["The agent fills in the grids"]):::agent
  D --> P1["Essential parameters<br/>every cell must be filled"]:::agent
  D --> P2["Recommended parameters<br/>recorded if the article gives them"]:::agent
  D --> P3["Off-grid<br/>kept if the article gives it"]:::agent
  P1 --> S1["extracted<br/>value + quote"]:::etat
  P1 --> S2["not stated<br/>the article does not say"]:::etat
  P1 --> S3["not applicable<br/>the question does not arise<br/>for this synthesis"]:::etat
  P2 --> S1
  P3 --> S1
  S1 & S2 & S3 --> E["Check by the code<br/>missing quote or empty cell: refused"]:::prog
  E --> F(["Fidelity review,<br/>then correction"]):::agent
  F --> G[("Database")]:::fich
  G -- "every 50 publications" --> H1["Audit: the code checks the whole batch"]:::prog
  H1 --> H2(["Audit: agents reread random values,<br/>write the report and the proposals"]):::agent
  H2 -- "anomaly: back to the article" --> F
  H2 --> H3{{"The human decides"}}:::hum
  H3 --> I["Next 50 publications"]:::fich
```

<sub><b>Figure 6. The path of an article in V2.1.</b> Yellow: AI agent; blue: program; gray: article and database; green: state of a cell; purple: human decision. The audit is detailed [below](#the-audit-every-50-publications).</sub>

V2.1 brings together the grids and rules of V2 and the measurement grids. What each part solves:

| | What it is | What it solves |
|---|---|---|
| **Grids**<br/>[method grids](docs/en/grids/methods/README.md)<br/>[measurement grids](docs/en/grids/measurements/README.md) | For each of the [43 synthesis methods](docs/en/grids/methods/README.md) and [45 measurement techniques](docs/en/grids/measurements/README.md), the list of parameters needed to repeat the operation. Each parameter has a unit, a level (essential or recommended), a justification and sources. | "Hydrothermal" did not say what to look for: we now know what a chemist must find in the article. |
| **One sheet per article** | The agent names the methods and techniques of the article; a script gives it only the relevant grids. | The agent does not read all [88 grids](docs/en/grids/README.md), and the code flags any cell left empty. |
| **[Written rules](docs/en/rules.md)** | One name = one physical quantity; no default value; what is measured on the product is a result; each result is linked to its measurement. | Two routes from two articles can be compared cell by cell. |
| **A state for every cell** | Extracted (with its quote), not stated or not applicable. | "The article does not say it" is distinguished from "the agent did not look for it". |
| **Measured checking** | The code refuses any untraceable quote; an independent critic rereads; the corrector handles each finding; an audit checks each batch of 50 publications. | We know how much the correction changes: 14.8% of the elements, of which 3.8% excluding additions. |

The grids were written by agents, checked by script, then settled by the author in 36 decisions.

Full methodology: [V2.1 methodology](docs/en/methodology_v2_1.md) · detailed rules: [rules of the database](docs/en/rules.md).

## Where the articles come from

The 500 publications come from **Europe PMC**: original articles, in full text and open access (Creative Commons licenses), searched by family of materials.

The Europe PMC database, the choice of articles and their licenses: [sources and selection](docs/en/sources.md).

## The audit every 50 publications

**Definition.** The critics reread one article at a time. The audit checks **a batch of 50 publications already in the database**, then asks the question of the fundamental rule: *with what the graph contains, can a chemist repeat these syntheses and obtain the same properties?*

It produces three things:

1. **A report**: the anomalies found, the values reread, what was corrected.
2. **Proposals**: rules to add or change, exceptions, changes in the grids or the vocabulary. The human accepts or refuses them.
3. **[The history of decisions](docs/en/decisions.md)**: what the human decided, when and why.

The full diagram, the percentages reread and the role of the human: [the audit in detail](docs/en/audit.md).

## The pipeline

This pipeline is that of **V1**, which produced the 500 published publications. V2.1 keeps the same steps, but changes what the agent fills in: grids, vocabulary, state of each cell.

Black: orchestrator, which launches everything. Blue: program. Yellow: AI agent. Gray: file. Green: what the step does.

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  classDef note fill:#c9ebd0,color:#123d1e,stroke:#c9ebd0
  classDef grp fill:#fafaf7,color:#1a1a1a,stroke:#c9c9c2
  O["Orchestrator<br/>Opus"]:::orch
  P["1 · Preparation"]:::prog
  E(["2 · Extraction"]):::agent
  L["3 · Loading"]:::prog
  F(["4a · Fidelity"]):::agent
  S(["4b · Science"]):::agent
  X["5 · Decision"]:::orch
  R(["6 · Correction"]):::agent
  K["7 · Closing"]:::prog
  A["8 · Audit"]:::prog
  O --> P --> E --> L
  L --> F & S
  F & S --> X --> R --> K
  K -->|every 50| A
```

<sub><b>Figure 7. Overview of the pipeline.</b></sub>

Each step explained, program by program: [the pipeline in detail](docs/en/pipeline.md).

## Structure of the project

Starting from the **articles**, the project separates five things: the **instructions** (what the agent must do), the **context** (what it must know), the **programs** (what the code checks), the **data** (what is produced) and the **checks** (what is verified).

```mermaid
flowchart LR
  classDef orch fill:#1a1a1a,color:#fff,stroke:#1a1a1a
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  C["Instructions<br/>RUNBOOK, CRITIQUE,<br/>PLAUSIBILITE, PROMPT_*"]:::fich --> A
  X["Context<br/>grilles/, vocabulaire/,<br/>consignes/references/"]:::fich --> A
  T["Articles<br/>corpus/"]:::fich --> A
  O["Orchestrator<br/>CLAUDE.md"]:::orch --> A(["Agents"]):::agent
  A --> J["Data<br/>donnees/: extractions,<br/>reviews, logs"]:::fich
  J --> P["Programs<br/>load.py, audit.py…"]:::prog
  P --> B[("synthese.db")]:::fich
  P --> U["Checks<br/>audits/"]:::fich
```

<sub><b>Figure 8. The parts of the project.</b> Black: orchestrator; yellow: AI agents; blue: programs; gray: files.</sub>

The contents of each folder and what each agent receives: [the structure in detail](docs/en/structure.md).

## Limits

- **Open access articles only**: the database does not represent the whole literature.
- **Supplementary files often missing**: a "not stated" parameter may be in a supplementary file that we could not read.
- **Values read from figures**: approximate, and marked as such.
- **Errors in the articles kept**: they are annotated, not corrected.
- **Nothing has yet been repeated in the laboratory** from the graph.

Full list: [limits and warnings](docs/en/limits.md).

## Going further

| I want to… | Page |
|---|---|
| Repeat a synthesis with the database | [Chemist's guide](docs/en/chemist_guide.md) |
| Know what to watch out for | [Limits and warnings](docs/en/limits.md) |
| Know whether the values are reliable | [Quality measurement](docs/en/quality.md) |
| Know what must be recorded to repeat a synthesis | [Method grids](docs/en/grids/methods/README.md) |
| Know what must be recorded to repeat a measurement | [Measurement grids](docs/en/grids/measurements/README.md) |
| See the parameters shared by several grids | [Common parameters](docs/en/grids/common_parameters.md) |
| Know how a grid is built and validated | [Grids home](docs/en/grids/README.md) · [decisions on the grids](docs/en/grids/decisions.md) |
| Know what the author decided, and why | [History of decisions](docs/en/decisions.md) |
| Print or share this page | [PDF of the README](docs/pdf/synthgraph_en.pdf) |
| Understand the graph and the extraction rules | [Rules of the graph and of the extraction](docs/en/rules.md) |
| Understand each version | [The versions in detail](docs/en/versions.md) |
| Read the full methodology | [V1](docs/en/methodology_v1.md) · [V2](docs/en/methodology_v2.md) · [V2.1](docs/en/methodology_v2_1.md) |
| Know how a batch is checked | [The audit in detail](docs/en/audit.md) |
| Know which program does what | [The pipeline in detail](docs/en/pipeline.md) |
| Know where the articles come from | [Sources and selection](docs/en/sources.md) |
| Find a file | [The structure in detail](docs/en/structure.md) |

<details>
<summary><b>The 43 method grids</b></summary>

| Family | Grids |
|---|---|
| In solution, at ambient pressure | [Precipitation](docs/en/grids/methods/precipitation.md) · [Coprecipitation](docs/en/grids/methods/coprecipitation.md) · [Chemical reduction in solution](docs/en/grids/methods/chemical_reduction.md) · [Green synthesis with a biological extract](docs/en/grids/methods/green_synthesis.md) · [Reflux synthesis in solution](docs/en/grids/methods/solution_reflux.md) · [Sonochemical synthesis](docs/en/grids/methods/sonochemical.md) · [Sol-gel process](docs/en/grids/methods/sol_gel.md) · [Template synthesis](docs/en/grids/methods/templating.md) · [Self-assembly](docs/en/grids/methods/self_assembly.md) · [Solution polymerization](docs/en/grids/methods/polymerization.md) · [Biomineralization and biomimetic mineralization](docs/en/grids/methods/biomineralization.md) · [Oxidation of graphite to graphene oxide](docs/en/grids/methods/graphite_oxidation.md) · [Room-temperature crystallization from solution](docs/en/grids/methods/room_temperature_crystallization.md) |
| In a closed, assisted or continuous reactor | [Hydrothermal synthesis](docs/en/grids/methods/hydrothermal.md) · [Solvothermal synthesis](docs/en/grids/methods/solvothermal.md) · [Microwave-assisted synthesis in solution](docs/en/grids/methods/microwave_assisted.md) · [Synthesis in a deep eutectic solvent](docs/en/grids/methods/deep_eutectic_solvent_synthesis.md) · [Continuous flow synthesis](docs/en/grids/methods/flow_synthesis.md) |
| Colloidal nanocrystals | [Hot injection](docs/en/grids/methods/hot_injection.md) · [Heat-up](docs/en/grids/methods/heat_up.md) · [Thermal decomposition of precursors](docs/en/grids/methods/thermal_decomposition.md) · [Reverse microemulsion synthesis](docs/en/grids/methods/reverse_microemulsion.md) |
| Solid-state and thermal routes | [Solid-state reaction](docs/en/grids/methods/solid_state_reaction.md) · [Mechanochemistry](docs/en/grids/methods/mechanochemical.md) · [Solution combustion synthesis](docs/en/grids/methods/solution_combustion.md) · [Pyrolysis and carbonization](docs/en/grids/methods/pyrolysis_carbonization.md) · [Chemical activation](docs/en/grids/methods/chemical_activation.md) · [Physical activation](docs/en/grids/methods/physical_activation.md) · [Thermal treatment](docs/en/grids/methods/thermal_treatment.md) |
| Films, deposits and fibers | [Film deposition from solution](docs/en/grids/methods/solution_film_deposition.md) · [Chemical bath deposition](docs/en/grids/methods/chemical_bath_deposition.md) · [Electrochemical synthesis](docs/en/grids/methods/electrochemical_synthesis.md) · [Electrospinning](docs/en/grids/methods/electrospinning.md) · [Atomic layer deposition](docs/en/grids/methods/atomic_layer_deposition.md) · [Chemical vapor deposition](docs/en/grids/methods/chemical_vapor_deposition.md) · [Physical vapor deposition](docs/en/grids/methods/physical_vapor_deposition.md) · [Spray pyrolysis](docs/en/grids/methods/spray_pyrolysis.md) |
| Physical routes | [Laser ablation in liquid](docs/en/grids/methods/laser_ablation.md) · [Plasma synthesis and treatment](docs/en/grids/methods/plasma_synthesis.md) · [Exfoliation of layered materials](docs/en/grids/methods/exfoliation.md) |
| Modifying an already formed solid | [Impregnation and deposition-precipitation on a support](docs/en/grids/methods/impregnation.md) · [Ion exchange](docs/en/grids/methods/ion_exchange.md) · [Post-synthetic modification](docs/en/grids/methods/post_synthetic_modification.md) |

</details>

<details>
<summary><b>The 45 measurement grids</b></summary>

| Family | Grids |
|---|---|
| Structure and diffraction | [X-ray diffraction on powder and film](docs/en/grids/measurements/XRD.md) · [Neutron powder diffraction](docs/en/grids/measurements/neutron_diffraction.md) · [Total scattering and pair distribution function](docs/en/grids/measurements/total_scattering_pdf.md) · [Small-angle X-ray scattering](docs/en/grids/measurements/SAXS.md) · [Selected area electron diffraction](docs/en/grids/measurements/SAED.md) |
| Microscopy and surface | [Scanning electron microscopy](docs/en/grids/measurements/SEM.md) · [Transmission electron microscopy](docs/en/grids/measurements/TEM.md) · [Atomic force microscopy](docs/en/grids/measurements/AFM.md) · [Optical microscopy](docs/en/grids/measurements/optical_microscopy.md) · [Surface profilometry](docs/en/grids/measurements/profilometry.md) |
| Composition | [Energy-dispersive X-ray spectroscopy](docs/en/grids/measurements/EDS.md) · [X-ray photoelectron spectroscopy](docs/en/grids/measurements/XPS.md) · [Bulk elemental analysis](docs/en/grids/measurements/elemental_analysis.md) · [Total or dissolved organic carbon analysis](docs/en/grids/measurements/TOC_analysis.md) · [Chromatography and mass spectrometry](docs/en/grids/measurements/chromatography_ms.md) |
| Bonding and chemical environment | [Fourier transform infrared spectroscopy](docs/en/grids/measurements/FTIR.md) · [Raman spectroscopy](docs/en/grids/measurements/Raman.md) · [Solution and solid-state nuclear magnetic resonance](docs/en/grids/measurements/NMR.md) · [Electron paramagnetic resonance](docs/en/grids/measurements/EPR.md) · [X-ray absorption spectroscopy](docs/en/grids/measurements/XAS.md) |
| Texture, colloids and surface reactivity | [Gas physisorption](docs/en/grids/measurements/BET.md) · [Density and porosity](docs/en/grids/measurements/density_porosimetry.md) · [Dynamic light scattering](docs/en/grids/measurements/DLS_zeta.md) · [Contact angle](docs/en/grids/measurements/contact_angle.md) · [Temperature-programmed desorption, reduction and oxidation](docs/en/grids/measurements/TPD_TPR.md) |
| Thermal and mechanical | [Thermal analysis](docs/en/grids/measurements/thermal_analysis.md) · [Mechanical tests](docs/en/grids/measurements/mechanical_test.md) · [Rotational and oscillatory rheometry](docs/en/grids/measurements/rheometry.md) |
| Optics | [UV-visible spectroscopy](docs/en/grids/measurements/UV_vis.md) · [Photoluminescence](docs/en/grids/measurements/PL.md) · [Single-particle photoluminescence spectroscopy](docs/en/grids/measurements/single_particle_spectroscopy.md) |
| Electrical, electrochemical and magnetic | [Direct-current electrical measurements](docs/en/grids/measurements/electrical_measurement.md) · [Impedance spectroscopy of a solid between two contacts](docs/en/grids/measurements/impedance_spectroscopy.md) · [Electrochemical measurements of electrodes](docs/en/grids/measurements/electrochemistry.md) · [Magnetometry](docs/en/grids/measurements/magnetometry.md) · [Microwave measurement with a vector network analyzer](docs/en/grids/measurements/microwave_vna.md) |
| Application tests | [Adsorption test in solution](docs/en/grids/measurements/adsorption_test.md) · [Gas or vapor adsorption test](docs/en/grids/measurements/vapor_adsorption_test.md) · [Catalytic or photocatalytic test](docs/en/grids/measurements/catalytic_test.md) · [Membrane filtration or permeation test](docs/en/grids/measurements/membrane_filtration.md) · [In vitro release test of a loaded molecule](docs/en/grids/measurements/release_test.md) · [Bioactivity test by immersion in simulated body fluid](docs/en/grids/measurements/SBF_immersion.md) · [In vitro biological tests](docs/en/grids/measurements/biological_test.md) · [Test of a complete device](docs/en/grids/measurements/device_test.md) |
| Computation | [Calculation and simulation](docs/en/grids/measurements/calculation.md) |

</details>

## Cite and licenses

Citation: [`CITATION.cff`](CITATION.cff). Code under the MIT license, data under CC BY 4.0. The source articles are open access under Creative Commons licenses.
