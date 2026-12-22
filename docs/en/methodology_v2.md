<!-- langues --><p align="center"><b>English</b> · <a href="../methodologie_v2.md">Français</a> · <a href="../es/methodology_v2.md">Español</a></p>

# V2 methodology: grids, rules and a vocabulary

V2 addresses three shortcomings of V1: undefined essential parameters, unwritten rules and free-form names.

| When | What was done |
|---|---|
| October 2026 | Common vocabulary, tested on 50 publications (parts 1 to 5) |
| November – December 2026 | Grids of essential parameters by synthesis method (part 6) |
| November – December 2026 | Project rules and graph rules (part 7) |

It was not published as a database: it prepares V2.1, which adds the property measurement grids.

## 1. The problem of free-form names

In V1, the agent named methods, parameters and properties freely. Only 2% of methods and 15% of properties bore a common name. Comparing two routes required guessing which names meant the same thing.

## 2. What the vocabulary changes

| Change | How |
|---|---|
| **Controlled vocabulary** | The agent picks each name from a defined list. |
| **Extensible vocabulary** | If a name is missing, it first looks for an equivalent, then adds it with a definition. |
| **No catch-all names** | `other`, `misc` or `unknown` are rejected by the code. |
| **Result linked to its measurement** | Each property points to the technique and the settings that gave it. |
| **Literature kept apart** | The values that the article quotes from other work are separated from its own results. |

## 3. The vocabulary in figures

| | |
|---|---|
| Entries at the start | 324 |
| Additions by the agents | 153 |
| Entries after review and merging | 476 |
| Vocabulary names among actions, parameters, properties and techniques | 100 % |

## 4. Results on the same 50 publications

| | V1 (4 passes) | First V2 trial (extraction only) |
|---|---|---|
| Table cells picked up | 71,6 % | 95,6 % |
| Numbers with unit picked up, experimental section | 95,0 % | 98,5 % |
| Results | 3 278 | 5 568 |
| Measurement settings extracted | not provided for | 2 088 |
| Review findings, common scope (10 publications) | 84 | 42 |
| Tokens per publication (median) | 640 k | 233 k |

The cost is not comparable pass for pass: the V1 figure includes both reviews and the correction.

## 5. The six flaws found in the first trial, and what was done

| V2 flaw | Action taken |
|---|---|
| Grids too thin for everyday operations (dissolve, add, stir) | Reference grids by method and by operation |
| No place for controls and commercial samples | A route of type "reference", without steps |
| Common measurements copied onto each route | Measurements described once, at article level |
| No "not applicable" state | A third state for each cell |
| Catch-all settings in the starting vocabulary | Precise settings instead |
| Incomplete code checks | Checks on numbers and names completed |

## 6. The grids of essential parameters

For each of the 43 synthesis methods, a grid lists what a chemist must know to redo the operation: 863 parameters, 502 of them essential. Each parameter carries:

- a unique name and a unit;
- a level, essential or recommended;
- the step where it applies;
- the physical or chemical reason for its presence, with its sources.

Example: the autoclave fill fraction is essential in hydrothermal synthesis, because the pressure depends on it.

## 7. The rules

**Project rules.** An exact quote for every value, no invented value, one name = one quantity, a result is not a parameter.

**Graph rules.** 66 rules in 10 chapters: principles, nodes, edges, skeleton and grids, modules, branches, successive routes, multiple values, comparison, governance. They set, for example, that a step *consumes* inputs and *produces* a sample. The graph itself is still to be built on the full database.

Details: [rules of the database](rules.md).

Full report: [V2 evaluation](../../audits/v2/rapport.md). Next: [V2.1 methodology](methodology_v2_1.md).
