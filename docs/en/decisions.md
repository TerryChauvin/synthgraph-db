<!-- langues --><p align="center"><b>English</b> · <a href="../../audits/DECISIONS.md">Français</a> · <a href="../es/decisions.md">Español</a></p>

# Decision history

[← Home](../../README.md) · [The audit in detail](audit.md) · [Rules](rules.md) · [Grids](grids/README.md)

This file keeps **what the project author has decided**, with the date, the reason and the effect. It serves two purposes:

- **a reader** can know why a rule exists;
- **an agent** reads it before each audit: it does not ask again a question already settled and does not apply a rejected rule.

> **What is here.** The decisions that change the database or its rules, taken from the project documents. Purely organisational decisions (schedules, number of agents) are not here. They come from the files of the repository, all branches included, and from the question pages where the author answered. Each part gives its full list.

## How to add a decision

1. The audit or an agent asks a question, with its recommendation.
2. The author chooses. **A rejection is recorded just like an approval.**
3. A line is added at the bottom of the relevant table. If two decisions contradict each other, **the more recent one prevails**.

| Field | Content |
|---|---|
| **Date** | Day of the decision |
| **Question** | What had to be settled |
| **Decision** | The author's choice |
| **Reason** | Why, if known |
| **Effect** | The rule, grid or file modified |

## The project and the database (V1)

| Date | Question | Decision | Effect |
|---|---|---|---|
| 2026-10-12 | Is the target 500 routes or 500 publications? | 500 publications, audited in batches of 50. | 10 batches |
| 2026-10-13 | Should all the cultures of an article that produces an enzyme be extracted? | No: only the route reused for the material is kept. | 'Bioprocess' exception in `consignes/RUNBOOK.md` |
| 2026-10-14 | How to keep a trace of the agents' choices? | Each agent writes a short log of its non-obvious choices. | Folder `donnees/journaux/` |
| 2026-10-28 | What to do with a setting absent from the article? | It is always marked: the gap is information. | 'Not stated' state |
| 2026-10-28 | Can an agent create a name? | Yes, if it does not already exist in the list and if the agent writes its definition. Duplicates are merged at the 50-publication audit. | Common vocabulary, `vocab.py` |
| 2026-10-28 | Should reference values, statistics, literature and calculations be kept? | Yes, each in its place. | `comparisons` table, calculation routes |

## The graph (V2)

**Overall validation: 2026-11-24** (version 1.0, 52 rules ticked and 6 commented), completed by 11 series of questions up to version 1.11, on 2026-12-02. The code (D29, D46…) is that of the question page.

| Date | Code | Question | Decision | Effect |
|---|---|---|---|---|
| Nov 5 | | Which graph model? | A recipe in layers: precursors at the bottom, the material, then properties and measurements at the top. | Model 'C' |
| Nov 5 | | Does a sample tested in two devices count twice? | No: a single sample, one device per test. | 'Device' node |
| Nov 6 | | When is a synthesis a failure? | Only if the authors say so. The agent's opinion is not enough. | 'Conforming' by default |
| Nov 19 | | Can a value stay outside the grid? | No: the grid is extended if needed. | Cell added |
| Nov 20 | | Where do two variants separate? | At the first change; everything after it exists in each branch. | Bifurcation rules |
| Nov 20 | | What is a module? | The list of what it adds or removes: inputs, settings, steps. | Module rules |
| Nov 21 | | Can we keep only the mean of several values? | No: all the values in the text are kept. | Rules R8 |
| Nov 27 | D5 | When does a provisional name become final? | Definition reviewed and at least 2 articles. | R10.1 |
| Nov 27 | D6 | Who sets the status of a step? | The sources, method by method; the articles serve as a check. | R10.2 |
| Nov 30 | D3 | What is recorded for a failure? | The target material, the one obtained and the reason if the article gives it. | R9.1 |
| Nov 30 | D13a | What to do if the state of the measured material is not written? | 'As prepared', marked 'inferred'. | R3.7 |
| Nov 30 | D20 | Can the reason for a failure be proposed by the agent? | Yes, if it is missing, and marked 'inferred'. | R9.1 |
| Nov 30 | D27 | Is a value read from a figure accepted? | Yes, flagged. | R1.1 |
| Nov 30 | D29 | How to represent a material prepared following another article? | The cited article takes the place of a step. **Proposal reversed by the author.** | R2.9, R3.11 |
| Dec 1 | D35 | What becomes of an unwritten variant? | 'Not stated', never a default value. | R4.4 |
| Dec 1 | D36 | What is 'room temperature' worth? | The word is kept; ≈ 25 °C (20–30 °C) is stored separately, marked 'inferred'. | R1.8 |
| Dec 1 | D39 | Are microwaves and ultrasound separate steps? | No: a setting of the step, which opens its own cells. | R4.4 |
| Dec 1 | D40 | One or two pilot trials? | Just one, on 7 publications, with 95% correct values required. | Pilot trial |
| Dec 1 | D43 | What identifies a sample? | Its name or composition. Phase, shape and size are measured properties. | R2.4 |
| Dec 2 | D45 | Is a solvent or a gas a setting or an input? | An input, linked to the step, with its purpose. | R2.2 |
| Dec 2 | D46 | Washing by centrifugation: one step or two? | Two: wash, then centrifuge. **Recommendation not followed** (a single step). | R1.6 |
| Dec 2 | D49 | Heating mode not written: how many gaps? | Just one: the heating mode itself. | R4.4 |

Postponed by the author: the calculation of effects between samples and the materials families.

**Full list**: `graphe/DECISIONS.md`, branch `graphe`.

## The synthesis grids (V2)

| Date | Code | Question | Decision | Effect |
|---|---|---|---|---|
| Oct 28 | | How far to go in the grids? | As complete as possible, for synthesis and measurement. | One grid per method and per technique |
| Nov 16 | A2 | What level of accuracy to require? | At least 95%, otherwise we correct and measure again. | Threshold for the trials |
| Nov 16 | A3 | Who settles the chemistry points? | The sources, with a double opinion from agents; a report for a human if the doubt is significant. The author decides on the structure. | 63 chemistry points |
| Nov 16 | 97 | Where to file SBA-15 and MCM-41? | Sol-gel with template. **Recommendation not followed** (precipitation). | Sol-gel and template grids |
| Nov 16 | 103 | A hydrolysed alkoxide: sol-gel or precipitation? | Sol-gel, unless three readable clues show a precipitation. | Boundary between the two grids |
| Nov 16 | 108 | Can an agent propose a variant? | Yes, justified by the article; the author accepts, merges or rejects it at the 50-publication audit. | Instructions for the agents |
| Nov 21 | A5 | In what order to work? | The graph, then the grids, then the extraction agents. | Order of the work |
| Nov 28 | G3a | Are the precursor and the variant essential? | Yes, by default: they say what we are talking about. | Cell level |
| Nov 28 | G14 | Which source alone proves that a parameter is essential? | Only a standard or a recommendation from an official body. | Scale of evidence |
| Nov 28 | G15 | Where to record purity and supplier? | On each reagent, not in the grid. | Reagent fields |
| Nov 30 | G1 | When is a parameter essential? | With an authoritative source, or two independent pieces of evidence. | Scale of evidence A to F |
| Nov 30 | G6 | What to do if almost all articles do the same without saying so? | The recipe keeps 'not stated'; the common practice is displayed next to it. | 'Usage' field |

**Full list**: `grilles/REGLES.md` and `grilles/A_TRANCHER.md`, branch `grilles`.

## The measurement grids and the format (V2.1)

**36 points validated on 2026-12-14**, in two rounds: 27 straight away, 9 after revision.

| Code | Question | Decision | Reason |
|---|---|---|---|
| T1 | What to do with a cell that makes no sense here? | A third state, 'not applicable', and a condition written in the grid. A cell is therefore extracted, not stated or not applicable, nothing else. | A 'not stated' is a real gap, a 'not applicable' is not. |
| T2 | Which actions are missing? | Reduce, intercalate, plasma treat. | Some steps had no name. |
| T3 | Is yield a parameter? | No, a result. | It is measured on the product. |
| T4 | Where to describe the final calcination? | In 'thermal treatment', except template removal. | Avoids copying the same cells. |
| T5, T6 | When to reuse a name? | Same quantity and same unit only. | Otherwise two values with the same name cannot be compared. |
| T7 | Who converts the units? | The code. The agent keeps the article's unit. | Avoids conversion errors. |
| T8 | What to do with a parameter without a source? | Keep it, marked 'no source'. | The grid remains honest. |
| 1 | Where to file the citrate (Pechini) route? | Sol-gel, unless self-ignition is described. | A criterion readable in the article. |
| 2 | And a MOF crystallized at room temperature? | New method, at 40 °C at most, without a closed vessel. | Self-assembly does not have the right cells. |
| 3 | And physical activation? | A separate method. | Parameters different from chemical activation. |
| 7 | Filling of a jar and of an autoclave: same name? | No, two names. | Different physical effects. |
| 8, C6 | How to quote a reagent? | One quote for each field: identity, amount, purity, supplier. | Purity was getting lost. |
| 11 | One or two grids for thermal decomposition? | One, with a 'solution' or 'solid' regime. | The same chemical operation. |
| 12 | Do thermal analysis recommendations apply to synthesis? | As 'recommended', not essential. | They come from a neighbouring field. |
| 16 | Doping: precipitation or coprecipitation? | Precipitation below 5 at.% of dopant. | A numerical criterion. |
| 18, 36 | Is a manufacturer's note a standard? | No: two source types added. | Do not overrate a source. |
| 21 | How many names for the reactor? | Just one, `reactor_type`, for the reactor, the vessel and the furnace. The material is separate. | The same question for the chemist. |
| 22 | Liquid/solid ratio: one or two names? | Two. | Different units. |
| 26 | Is a size derived from X-rays a particle size? | No, a crystallite size. | A frequent confusion. |
| 27, 35, 44 | Which properties to add? | Six property-technique links, detailed magnetization and 8 new properties. | They had no name of their own. |
| 28 | How to record the quality of a structure refinement? | A single name; the technique makes the difference. | A rare case. |
| 29 | A grid for every existing technique? | Only if the articles really use it. | No grid without a use. |
| 30 | How to record the microscope of an EDS analysis? | A link to the SEM or TEM measurement. | Avoids copying the settings. |
| 31 | Are light elements reliable in EDS? | Marked 'semi-quantitative'. | A known limit of the technique. |
| 40 | Keep a catch-all 'measurement conditions' cell? | No: one setting, one quantity. | A vague cell cannot be compared. |
| 42 | Where to file TGA, DTA and DSC? | In a single 'thermal analysis'. | The name 'TGA' was misleading. |
| 43 | What is needed for a reflection loss? | The thickness and the filler loading, essential. | Without them, the value is meaningless. |
| C1 | Do the common steps have enough cells? | No: they take the validated grids. | They were too thin. |
| C2 | Where to file a purchased control? | In a 'reference' route, without steps. | It had no place. |
| C3 | A measurement common to several samples? | Written once, at article level. | Avoids copies. |
| R1 | Is a setting read from a figure accepted? | Yes, with the figure number. | It is in the article. |
| R2 | And if the unit is missing? | Added only if it is obvious, flagged, with an open doubt. | The agent fills in nothing else. |

The other points confirm a rule already mentioned or only ask for a check.

**Full list**: [`grilles/A_TRANCHER.md`](grids/decisions.md) and [`audits/v2/decisions_v2_1.md`](../../audits/v2/decisions_v2_1.md).

## The extraction method (V2.1)

**9 points validated on 2026-12-15.** Two were revised after a comment from the author:

| Code | Author's comment | Decision |
|---|---|---|
| M1 | 'How to choose which grid to give the agent?' | The agent reads the article, picks methods and techniques from a short index, then a program gives it only the useful grids. |
| T1 | 'I would like to determine the % of correction made by the corrector.' | 15 publications of the test are reviewed and corrected; the share of modified values is measured. Result: 14.8%, of which 3.8% excluding additions. |

The other seven set the conditions of the grids, the classification rules, the agent's procedure, the cells to fill, their three states and the test plan.

## The audit and the home page

| Date | Question | Decision | Effect |
|---|---|---|---|
| 2026-12-22 | What is the purpose of the database? | **Fundamental rule**: by following a route of the graph, a chemist must be able to redo the synthesis completely and obtain the same properties. | First rule of the project, criterion of the audit |
| 2026-12-22 | What does the 50-publication audit produce? | A report, proposals for rules or exceptions, and this history. | [The audit in detail](audit.md) |
| 2026-12-22 | How many values to reread? | A percentage of the extracted values, not a fixed number. | Percentages still to be confirmed |
| 2026-12-22 | What to do when two decisions contradict each other? | The more recent one prevails. Exceptionally, the older one is deleted from this file. | A single name for the furnace, three states per cell |
| 2026-12-22 | Where to keep the decisions? | In a separate file, not in the audit page. | This file |

## Decisions taken but not yet applied

| Decision | What remains to be done |
|---|---|
| Microwave = a setting of the 'heat' step (D39, 01/12) | The microwave grid still has its own step: attach it to 'heat' |
| Scale of evidence A to F (G1, 30/11) | Carry it over to the V2.1 grids |

## Questions still open

| Question | Proposal | State |
|---|---|---|
| What share of the values to reread at each audit? | 5% by agents, 1% by the author | To be confirmed |
| Should we say 'non applicable' instead of 'sans objet'? | Yes | To be confirmed |
| Should the pH and cooling be requested for the whole route? | Yes, in the methods where they are essential | To be confirmed |
