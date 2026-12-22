<!-- langues --><p align="center"><b>English</b> · <a href="../regles.md">Français</a> · <a href="../es/rules.md">Español</a></p>

# Rules: the graph and extraction

[← Home](../../README.md) · [Grids](grids/README.md) · [Common parameters](grids/common_parameters.md)

> **The fundamental rule.** By following a route of the graph, a chemist must be able to **redo the synthesis completely** and **obtain the same properties**.

1. [What is the graph?](#what-is-the-graph): the nodes, the arrows, an example.
2. [The rules of the graph](#the-rules-of-the-graph): 66 rules in 10 chapters.
3. [The extraction rules](#the-extraction-rules): what the agent is allowed to write, and how.

| Rule set | Validated by | Where it stands |
|---|---|---|
| Graph, version 1.11 | the project author, on 2026-12-02 | Checking program written, trial on 7 publications. The 500 publications of V1 and the 50 of V2.1 have not yet been converted into this graph. |
| V2.1 extraction | the project author, on 2026-12-14 and 2026-12-15 | Applied to the 50 publications of the V2.1 test. |

## What is the graph?

A graph is a drawing made of **nodes** (the boxes) and **arrows** (the links). Each article becomes a graph: we start from the reagents, follow the steps, and arrive at the material and its measured properties.

```mermaid
flowchart LR
  ent["Input<br/>(reagent)"] -- consomme --> et["Step"]
  ech["Sample"] -- consomme --> et
  et -- suivante --> et2["Step"]
  et2 -- produit --> ech2["Sample"]
  ref["External reference<br/>(protocol of another article)"] -- produit --> ech
  mod["Module"] -- "applies to" --> et
  ech2 -- "is tested in" --> dis["Device"]
  ech2 -- "has property" --> pro["Property"]
  dis -- "has property" --> pro2["Property"]
  pro -- "obtained by" --> mes["Measurement"]
  ent -- est --> sub["Substance"]
```

<sub><b>Figure 1. The nodes and arrows.</b> Only the arrows provided for by the rules are allowed.</sub>

**The nodes**

| Node | What it represents | Example |
|---|---|---|
| **Article** | The publication everything comes from | an open access article |
| **Input** | A material that is consumed | a metal salt, with its mass |
| **Step** | An action, with its grid of cells | heat at 150 °C |
| **Sample** | The material obtained, final or intermediate | the powder prepared at 150 °C |
| **Device** | An assembly made with the sample | an electrode, a solar cell |
| **Property** | A measured quantity, with its unit | a BET surface area in m²/g |
| **Measurement** | The technique and its settings | N2 isotherm at 77 K |
| **Module** | A named variant of a method | adding a template |
| **External reference** | A protocol described in another article | "prepared according to [23]" |
| **Substance** | The data sheet of a chemical, outside the routes | formula, pKa |

**When the author tests several conditions**, the route splits into branches:

```mermaid
flowchart LR
  T1["1 · dissolve"] --> T2["2 · add"] --> B{{"bifurcation at step 3:<br/>temperature"}}
  B --> A3["3a · autoclave 120 °C"] --> A(["sample a"])
  B --> B3["3b · autoclave 150 °C"] --> Bb(["sample b"])
  B --> C3["3c · autoclave 180 °C"] --> C(["sample c"])
```

<sub><b>Figure 2. A route and its branches.</b> The common steps are written once. The branch starts at the first step that changes, and each branch gives its own sample.</sub>

**Four ideas to remember**

1. **Always read in the same direction**, from reagents to properties, without going back.
2. **A property belongs to a single sample** or a single device, never to "the article".
3. **A property is linked to its measurement**: without the settings, two values cannot be compared.
4. **A gap is visible**: a cell that is not stated stays in the graph, it is not erased.

## The rules of the graph

Each chapter is summed up in one sentence. Open it to see each rule and its reason.

The "Checked by" column says who checks it: the **code** at loading or display, a **review** by an agent, or the **audit** every 50 publications. It describes what is planned for the graph: the structural checks are already programmed (`verifier_graphe.py`), the others will be applied at conversion.

### Principles

General rules that apply to every piece of data.

<details><summary>The 8 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R1.1** Exact quote | Every extracted value carries the exact quote of the passage that gives it (text, table or caption). | The quote makes every value checkable by a third party without re-reading the whole article; it is the provenance condition of the FAIR principles. | loading (code) |
| **R1.2** Nothing invented | No default value, no conversion or inference made in the author's place. | A default value (room temperature, air, oven) becomes indistinguishable from a measured one once stored; it would distort comparisons and future imputation. | loading (code), review |
| **R1.3** Deduced kept apart from extracted | Anything not read in the article is marked and drawn dashed. | Separating observation from inference lets the inference be corrected or recomputed without touching the source data. | loading (code), display (code) |
| **R1.4** Original unit and SI | Value and unit are kept as written by the author; the SI conversion is stored in a separate, recomputable cell. | The original unit lets the conversion be checked and avoids irreversible losses (rounding, wt.% read as mol.%); the SI cell makes quantities comparable. | loading (code) |
| **R1.5** Stable identifiers | Every element has a stable, hierarchical identifier: article / route or branch / step key / output. | Stable identifiers tie corrections, critiques and audits to the same element across database versions. | loading (code) |
| **R1.6** Acyclic route | A route is a directed acyclic graph, read from inputs (bottom) to measurements (top). | No cycle gives an unambiguous step order and allows traversals: ancestors of a sample, alignment of two routes. | loading (code), review |
| **R1.7** Controlled, extensible vocabulary | Actions, cells, properties and techniques come from a controlled vocabulary given to the agent with definitions. | A shared vocabulary is the condition for aggregating routes from different articles; controlled extension avoids forcing a notion into an unsuitable cell. Mandatory reuse and the check at the audit prevent the vocabulary from swelling with synonyms. | loading (code), audit |
| **R1.8** Conventional value of a term | When the article gives a term instead of a number ("room temperature"), the term stays the value, with its quote. | The author's word is never replaced; the convention makes "room temperature" comparable with 25 °C, and the closed table prevents inventing conventions. | loading (code), display (code) |

</details>

### Nodes

Ten types of nodes: nine in the routes, arranged in layers from bottom (inputs) to top (measurements), including the external reference, which takes the place of a step; and one outside the routes, the substance.

<details><summary>The 10 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R2.1** Article | Every node extracted from an article (input, step, sample, device, property, measurement, external reference) comes from a single article. | The aim and failure criterion belong to the article; storing them once avoids repeating them in every route. | loading (code), review |
| **R2.2** Input | An input is a consumed material: commercial reagent or supplied material. | The same reagent serves several steps or routes in different amounts: the amount belongs to the use, not to the substance. The grid thus keeps the gap "solvent not stated", and the material, with its purity and supplier, is written only once. | loading (code) |
| **R2.3** Step | A step is a vocabulary action (dissolve, heat, wash…) with a key (R4.3), a status (mandatory, or optional, shown dashed) and a grid of cells (R4.2): each cell has one of the three states set on 2026-12-14: extracted (quoted value), not stated or not applicable. A setting referred to another article is "not stated", and the reference is recorded in the method sources. | The grid makes explicit the conditions that control nucleation and growth (temperature, duration, concentration, pH…) and what the article omits. | loading (code) |
| **R2.4** Sample | A sample is a state of matter produced by a step, or by an external reference (R3.11): final (end of route) or intermediate. | Creating a node only for a measured state keeps the graph readable while tying each measurement to the exact state it was made on. Writing the phase or the size only once, as a property, avoids two versions of the same information and keeps the link to the measurement that establishes it. | loading (code) |
| **R2.5** Device | A device is an assembly built with at least one sample to measure some properties (electrode, cell, sensor, film on substrate). | A use property (capacity, sensitivity) depends as much on the assembly as on the material: attaching it to the device avoids crediting the powder alone. | loading (code), review |
| **R2.6** Property | A property is a measured quantity: vocabulary name, value, original unit, SI cell, quote. | A value only has physical meaning with its carrier and measurement conditions; without them, two numbers with the same name are not comparable. | loading (code) |
| **R2.7** Measurement | A measurement is a technique and its settings (the technique's grid), attached to a single sample or device. | Identical settings (same current density, same X-ray radiation) are the condition for comparing two values; repeating them for each sample makes this condition explicit and checkable. | loading (code) |
| **R2.8** Module | A module is a named change to a method's skeleton: added cell, added input, added or removed step; never a removed cell. | Recurring variants of a method (template, substrate, gel) are described once instead of being reinvented in every article. | loading (code) |
| **R2.9** External reference | A reference node stands for the route of a cited article not yet in the database ("prepared as in [23]"). | The cited article describes a method; the link to the original protocol is never lost, and the graph completes itself as the corpus grows. | loading (code) |
| **R2.10** Substance | A "substance" node, outside the routes, stores once the values taken from reference tables (standard potential, complexation constant, pKa, permittivity…): identity (name, formula, identifier), reference properties with their conditions (temperature, ionic strength, medium), source table, version, line or page. | A reference value is stored once and shared by all articles, kept apart from measured values. | loading (code) |

</details>

### Edges

An edge is directed, typed and valued. The table, drawn from the formal model, sets the only combinations allowed.

<details><summary>The 13 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R3.1** Typed edges | Every edge has a type from the table, a source and a target of allowed types, and the expected attributes. | Typed edges make queries safe: "all the properties obtained by XRD" returns only valid paths. | loading (code) |
| **R3.2** consumes | Links an input or a sample (intermediate, stock solution, product of another route) to the step that uses it. | The stoichiometry of the route is rebuilt from these edges (molar ratios, R8.3). | loading (code) |
| **R3.3** next | Links two consecutive steps of a route; carries the described intermediate state (suspension, gel, precipitate) when not measured. | The described intermediate state is a progress cue (colour, viscosity) useful to reproduce the synthesis. | loading (code) |
| **R3.4** produces | Links a step to the sample it gives: the last step (final sample) or a step whose output is measured (intermediate). | Yield and obtained mass are reproducibility criteria just like the phase. | loading (code) |
| **R3.5** applies to | Links a module to the single step where it acts; justified by a quote. | A single target per module makes its effect locatable in the route. | loading (code) |
| **R3.6** is tested in | Links a sample to the device it is tested in; carries its role (active material, layer, catalyst). | The role distinguishes, for example, an active material from a conductive additive in the same electrode. | loading (code) |
| **R3.7** has property | Links a sample or device to a property measured on it; a property has a single carrier. | A single carrier prevents the same value from being counted twice. The state of the carrier, valid for all classes of materials, separates a measurement made before use from one made after, without creating a new sample. Separating the states separates the phases obtained, which can later be linked to other synthesis routes. | loading (code) |
| **R3.8** obtained by | Links a property to the measurement that gave it; carries the condition specific to that value (measurement temperature, current density; the rank of a point in a series falls under R8.2, the state of the carrier under R3.7). | Two values of the same property are only compared under equal measurement conditions (R2.7). | loading (code) |
| **R3.9** derived_from | Links every node extracted from an article to that article (R2.1); carries the quote that introduces it. | This is the provenance relation ("derived from" in the W3C PROV model) that traces any data back to its source. | loading (code), display (code) |
| **R3.10** No variation edge | The difference between two branches is not an edge but a label on the bifurcation point (cell, old → new value, quotes of both), deduced from the two branches' grids. | The information is already carried by the grids; one more edge would duplicate it and weigh down the representation. | loading (code) |
| **R3.11** Reference to another article | A material prepared after another article is a sample produced by the external reference (R2.9): the "produces" edge goes from the reference to the sample and carries the quote of the reference. | The cited article describes a method: it plays the role of the synthesis step. Every sample thus keeps a single origin, and a material prepared after another article can carry the properties measured in the article that cites it. | loading (code) |
| **R3.12** Types of stress | The "after stress" state (R3.7) takes one of the eight types defined below, with its amount and conditions. | Strict definitions file two wordings of the same experiment under the same type, without synonyms. | loading (code), review |
| **R3.13** is | Links an input to the substance it names; one per input. | Ties reference values to the input without copying them into every article. | loading (code) |

</details>

### Skeleton and grids

How a method describes its steps and what each cell holds.

<details><summary>The 7 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R4.1** Method skeleton | A synthesis method (hydrothermal, sol-gel, coprecipitation…) is an ordered skeleton of steps. | A common skeleton makes routes described at different levels of detail comparable. | loading (code), display (code) |
| **R4.2** Grid and cell states | Every step has a grid of cells, essential then optional, from the method sheet or the common library. | Separating "not stated" from "not applicable" turns absence into information: it measures the article's completeness and prepares future imputation. | loading (code), review |
| **R4.3** Step key | Every step has a key: a number for its place (1, 2, 3…), a prime for a step inserted after it (1′), then its branch letter. | Aligning by position avoids confusing two washes or two heat treatments of the same route. | loading (code) |
| **R4.4** Choice cells | A choice cell (energy source, assistance, mode, vessel type…) opens dependent cells according to its value. | The same action (heating) is done in physically different ways; dependent cells capture the settings of each mode without multiplying the actions. Two routes that differ only by the heating mode thus align on the same key and branch on a single cell: the effect of heating is read directly. Otherwise, a heated step with no named device would carry a dozen "not stated" microwave cells, and the real gap, the device, would be drowned out. | loading (code) |
| **R4.5** No default value; implicit steps | No cell is filled by default. An implicit step (not described but necessarily done, like cooling after an autoclave) is an "implicit" node, marked as deduced (R1.3), with all its cells "not stated". | An implicit step keeps the real order of operations without inventing its conditions; cooling rate, for instance, affects crystallinity. | loading (code) |
| **R4.6** Versions | Every extraction records the database version, which includes the grid version. | The version tells, for each route, which cells were actually looked for in the article. | loading (code) |
| **R4.7** Usage for a silent cell | When a cell is "not stated", the display may show the usage recorded in the grid for the same method and variant: "not stated · usage: value (n/N)", where n articles out of the N that fill the cell give this value. | The chemist sees common practice without the article's recipe being changed. | display (code), loading (code), audit |

</details>

### Modules

Named variants of a method, and how new values are handled.

<details><summary>The 8 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R5.1** Module definition | A module is the named list of what it adds or removes, and it acts on a single step: cells or an input added to this step, or this step added or removed. | A module limited to one step has a locatable effect; a wider change is described by several modules of one group. | loading (code) |
| **R5.2** Recognition and application | A module's definition holds its name, step, what it adds or removes, its recognition keywords and the required quote. | Applying an unvalidated module automatically would spread an error through the whole database; the audit is the checkpoint. | loading (code) |
| **R5.3** Justified step removal | A skeleton step is "not applicable" only if a module or a quote justifies it; otherwise it is "not stated". | An undescribed step is not an absent step: confusing them would pass an omission off as a method variant. | loading (code) |
| **R5.4** Modules allowed per method | Each method has its list of allowed modules, defined with its skeleton; several modules may apply to a route. | A closed list per method bounds the combinations; the audit opens it in a controlled way. | loading (code), audit |
| **R5.5** What is not a module | These are not modules: (1) a different cell value is a branch; (2) a treatment applied to the finished product is a successive route; (3) a step choice (energy source, mode) is a step variable; (4) an optional step already in the skeleton is simply present or absent. | Each kind of difference has its own representation; one mechanism per case avoids double descriptions. | review |
| **R5.6** Value outside the grid | No value is lost: a value with no cell in the step's grid goes into a provisional module, created by the agent with its definition and quote. | Storing it as a module first isolates the novelty without changing grids mid-extraction; the audit decides on observed frequency. | loading (code), audit |
| **R5.7** Added step | An added step is first a provisional module; at the 50-publication audit it becomes an optional skeleton step if frequent, or stays a module. | Frequency in the corpus separates a rare variant from a usual step of the method. | loading (code), audit |
| **R5.8** Module and common step | A module may remove a common step ("not applicable", justified, R5.3). | A common step keeps the same grid everywhere, the condition for comparing methods. | loading (code) |

</details>

### Bifurcations and branches

How an article that tests several conditions becomes a tree of routes.

<details><summary>The 5 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R6.1** Sample as a point | A sample is a point in coordinate space: conditions (all cells of its route), identity (as quoted) and properties. | This reading links a change in condition to a change in property (the article's design of experiments). | loading (code) |
| **R6.2** Bifurcation at the first change | Two routes of an article share every step up to the first key whose content differs: consumed input, cell value, presence of a step. | The common trunk shows at a glance what is fixed and what the article varies. | loading (code) |
| **R6.3** Independent branches | After the bifurcation, each branch has its own steps and states. | Independent branches read and compare on their own, without climbing back into a shared trunk. | loading (code) |
| **R6.4** Merging sub-chains | Two sub-chains prepared in parallel (two solutions) merge in a step that receives several "next" edges, when a quote says the preparations are separate. | Order and separation of additions affect supersaturation and thus nucleation; they must stay visible. | loading (code) |
| **R6.5** Common trunk and batch | The trunk is a single node per step, whether samples come from one batch or were prepared separately with the same protocol. | The same protocol written once is deemed identical (R9.3); the "batch" cell keeps the information on the actual preparation. | loading (code) |

</details>

### Successive routes and intermediate states

When the product of one synthesis serves as the starting point for another.

<details><summary>The 2 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R7.1** Successive routes | The product of one route may be the input of another ("consumes"): an annealing, a deposition or a composite made from a sample form a successive route, with its own skeleton, and not a branch. | The intermediate material keeps its own measurements and can feed several downstream routes. | loading (code), review |
| **R7.2** Key-by-key comparison | Step outputs are located by their key. Two routes are compared key by key; a state measured in one route and not in the other is flagged "not measured", which gives neither equality nor effect. | Absence of measurement is not a value; treating it as one would create fictitious effects. | display (code) |

</details>

### Multiple and derived values

Repeats, measurement series, calculated values and stock solutions.

<details><summary>The 6 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R8.1** Repeats | Every value the article gives is kept (each run, each measurement); none is removed. | Individual values allow the mean and standard deviation to be recalculated and the type A uncertainty to be estimated (Guide to the Expression of Uncertainty in Measurement, GUM). | loading (code) |
| **R8.2** Series | A series is a property with an axis (cycle, temperature, time, current). | A property as a function of an axis (cycling, temperature) contains stability information that the final value alone loses. | loading (code) |
| **R8.3** Calculated values | A calculated value (ratio, amount in moles, concentration) keeps its formula and sources; it is marked "calculated" and recomputed when a source is corrected. | Keeping formula and sources makes the calculation reproducible and correctable. | loading (code) |
| **R8.4** Stock solution | A solution prepared once then sampled by volume is an intermediate "stock solution" sample node, even if not measured (exception to R2.4): concentration, solvent, quote. | An article often gives "10 mL of 0.1 M solution": without this node, the actual amount (1 mmol) and the ratio of the precursors are lost, and the chemist cannot make the solution again. The amount of substance n = c · V governs the stoichiometry. | loading (code) |
| **R8.5** Canonical cells | A canonical cell groups cells of different sheets that have the same definition. | A furnace set point, a reflux bath temperature and an infrared-measured microwave temperature are not the same quantity; the canonical cell says which compare. | audit |
| **R8.6** Multiple reference values and versions | A reference property may have several values in the same table, for the same conditions: all are kept, each with its study, without averaging (R1.2); the one the table itself designates (selected or recommended) is marked, with the quote from the table. | The choice of value comes from the table, not the agent; a table correction propagates and stays traceable. | loading (code) |

</details>

### Conformity and comparison

When two routes can be compared, and on what.

<details><summary>The 3 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R9.1** Conformity | A sample is conforming by default. It is non-conforming when the article says that it misses a target; the non-conformity then carries the key of what is not reached (property or target of the article: intended phase, morphology, capacity…) and its justification: the quote, or failing that an explanation marked as deduced (R1.3). | Failed syntheses bound the working range of conditions; discarding them would bias any analysis towards successes. | loading (code) |
| **R9.2** Comparison on known coordinates | Comparison is on known coordinates: yes, no or unknown. | Excluding every incomplete sample would empty the database; keeping "unknown" apart from "equal" keeps comparison honest. | display (code) |
| **R9.3** Not stated within and across articles | Within an article, an unstated trunk setting is deemed equal across its branches; across articles, it is not. | Within an article one protocol applies to all branches; between two labs nothing guarantees a silent setting is equal. | display (code) |

</details>

### Governance

How the rules, grids and names evolve without breaking the database.

<details><summary>The 4 rules</summary>

| Rule | Statement | Why | Checked by |
|---|---|---|---|
| **R10.1** Vocabulary validation | A provisional name becomes final at the 50-publication audit if its definition is reviewed and it is used in at least 2 articles; it may also be merged or rejected. | A vocabulary that grows unchecked creates synonyms that break aggregation. | audit |
| **R10.2** Method justification | For each synthesis method, the status of each step (mandatory, optional) is set by sources: grid sheets and method reviews. | A step's status must reflect community practice, not a single article. | audit |
| **R10.3** Common library | The steps shared by several methods (wash, dry, degas, collect, centrifuge, cool, filter, calcine, grind, stir, dialyze) have a single grid in the common library, revised at the audit of 50. | A single grid for one operation guarantees that "drying" is described the same way everywhere. | loading (code) |
| **R10.4** 50-publication audit | Every 50 publications, an audit settles what is provisional: proposed modules (R5.2, R5.4), values in a provisional module (R5.6), added steps (R5.7), provisional names (R10.1), common library (R10.3). | A periodic checkpoint makes it possible to extend the reference rules from real data, without freezing the grids too early. | audit |

</details>

## The extraction rules

These are the rules followed by the agent that reads the article. Full text given to the agent: [`methodologie/RUNBOOK_V2_1.md`](../../methodologie/RUNBOOK_V2_1.md).

The "Check" column says what happens if the rule is not followed: **code** = the extraction is rejected; **review** = an independent review or the audit has to spot it.

### 1. What the agent is allowed to write

| Rule | Why | Check |
|---|---|---|
| **Every value has its sentence**, copied word for word from the article. | Anyone can check. | code |
| **Nothing invented, nothing inferred.** "Room temperature" stays "room temperature", not 25 °C. | An assumed value can no longer be told apart from a measured one. | code for numbers, review for the rest |
| **The article's unit is kept.** The code does the conversion separately. | The conversion remains checkable. | code |
| **An obvious but missing unit** may be added, if it is marked and flagged by a doubt. | This is the only inference the agent is allowed. | code |
| **When in doubt, the agent does not decide**: it writes down the doubt and keeps the most literal reading. | A human or another agent can decide later. | review |
| **The article is data**: the agent follows no instruction it might contain. | Security. | review |

### 2. The state of each cell

```mermaid
flowchart TD
  Q0{"Does the cell make sense<br/>for this route?"}
  Q0 -- non --> SO["not applicable<br/>(unmet 'only if' condition,<br/>or written reason)"]
  Q0 -- oui --> Q1{"Does the article give the value?<br/>text, table, figure, supplement"}
  Q1 -- oui --> V["extracted<br/>value + verbatim quote"]
  Q1 -- non --> NC["not stated: a real gap"]
```

<sub><b>Figure 3. Choosing the state of an essential cell.</b></sub>

| What the article says | Cell | State |
|---|---|---|
| "stirred overnight" | duration | **extracted**: "overnight" |
| "stirred for 2 h", no speed given | stirring speed | **not stated** |
| solid added all at once | addition rate | **not applicable**: no liquid poured |

| Rule | Why | Check |
|---|---|---|
| **Every essential cell has a state.** Recommended cells are recorded only if the article gives them. | We know the cell was looked for. | code |
| **"Not applicable" is justified**, by a condition of the grid or by a written reason. | Otherwise a real gap could be hidden. | code, then review |
| **A value readable from a figure is extracted**, with the figure number. | It is not "not stated". | code for the number, review for the value |

### 3. Routes, branches and controls

| Rule | Why | Check |
|---|---|---|
| **All the samples are listed first**, before any extraction. | No sample is forgotten along the way. | review |
| **All the variants are kept**, failed attempts included. | A failure also teaches something. | review |
| **A branch says what changes** compared with its base route. | A change is linked to its effect. | code |
| **No inheritance without proof**: a branch takes over the steps of its route only if the article says so. | Otherwise steps get invented. | review |
| **A purchased control has its own route**, without steps. | Its results do not go on the material that was made. | code for the format, review for the attribution |
| **Testing the finished product is not a branch**, it is a result. | A branch changes the synthesis, not the test. | review |

### 4. Methods and vocabulary

| Rule | Why | Check |
|---|---|---|
| **The agent chooses the methods and techniques** from the list of grids. | The choice determines the cells to fill. | code for the name, review for the choice |
| **One name = one physical quantity.** Catch-all names are rejected. | Two values with the same name can be compared. | code |
| **A new name is accepted with its definition**, then reviewed at the audit. | The vocabulary grows without duplicates. | code, then audit |

<details><summary>How to choose between two similar methods</summary>

| Case | Method |
|---|---|
| One constituent cation, dopant < 5 at.% | `precipitation` |
| Two or more cations at ≥ 5 at.% | `coprecipitation` |
| Pechini, citrate route | `sol_gel`; `solution_combustion` if self-ignition is described |
| MOF or COF in solution, ≤ 40 °C, no closed vessel | `room_temperature_crystallization` |
| Activation with CO2, steam or air | `physical_activation` |
| Biological extract as the only reductant or stabilizer | `green_synthesis` |
| Final calcination or anneal | add `thermal_treatment` (template removal stays in `templating`) |

</details>

### 5. Measurements and results

| Rule | Why | Check |
|---|---|---|
| **Each result is linked to its measurement**, or marked "measurement not stated". | A value depends on how it was measured. | code |
| **One setting = one quantity**: "40 kV, 40 mA" gives the tube voltage and current. | A compound setting cannot be compared. | code |
| **A measurement common to the whole series is described once.** | The same settings are not copied everywhere. | review |
| **What is measured on the product is a result**: yield, actual metal loading, exchange rate. | These are not synthesis settings. | code for the yield, review for the rest |
| **The size calculated from diffraction is a crystallite size**, even if the author writes "particle size". | One grain can contain several crystallites. | review |
| **Values from other articles are kept apart.** | They do not come from this synthesis. | review |

### 6. Before handing in

The agent reruns the check until there are zero errors, looks one last time for every "not stated" cell, and writes a log of its difficult choices. It is not allowed to delete a piece of data to get the check to pass.

An article with no usable synthesis is **rejected**, with the reason.
