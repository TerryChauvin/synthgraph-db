<!-- langues --><p align="center"><b>English</b> · <a href="../../../grilles/README.md">Français</a> · <a href="../../es/grids/README.md">Español</a></p>

# The grids

A grid tells the agent **what to look for** in a paper, and tells the chemist **what they need to know** to redo the work. There are two families.

See also: [the parameters shared by several grids](common_parameters.md) · [the author's decisions](decisions.md) · [the graph and extraction rules](../rules.md) · [back to the project home page](../../../README.md)

| | [Method grids](methods/README.md) | [Measurement grids](measurements/README.md) |
|---|---|---|
| Question | How was the material made? | How were its properties measured? |
| Number | 43 synthesis methods | 45 measurement techniques |
| Essential cells | 502 parameters | 366 settings |
| Distinct sources | 279 | 227 |
| Validated | 0 out of 43 | 0 out of 45 |

## How to read a grid

1. **The record**, at the top: status, who validated it, who wrote it.
2. **The sources**, right after, with their links.
3. **The explanation**: the principle, and what the grid does or does not cover.
4. **The parameters or settings**: the essential ones, then the recommended ones, each with its rationale and sources.

## How a grid is validated

| Status | What it means |
|---|---|
| ⚪ To be written | Starting list, without full explanation or sources |
| 🟡 To be validated | Written and sourced by an agent, not yet reread by a human |
| 🟠 To be revised | Reread, with corrections requested |
| 🟢 Validated | Reread and accepted; the reviewer's name is written in the record |

## How a grid is built

| Rule | Why |
|---|---|
| One grid per method found in the corpus; never a grid without use. | An empty grid helps no extractor and bloats the vocabulary. |
| Each parameter has a label, a canonical unit, a level (essential or recommended), a step, a 2-to-6-sentence justification and sources. | The chemist must know why a parameter is asked for, not just that it is. |
| Essential = without it, the synthesis cannot be repeated or gives another product. | This definition of reproducibility is the test. |
| No statement without a source; a parameter with no source says so (`source: aucune`). | An approximate source would suggest evidence that does not exist. |
| Distinct source types: article, review, book, standard, recommendation, technical note. | A manufacturer's note does not weigh as much as an ISO standard. |
| The DOIs must be checked against Crossref (not done yet); an invented source means the grid has to be redone. | Agents can produce plausible but false references. |
| Points an agent cannot settle alone are listed and decided by the author. | Boundaries between methods are choices, not facts. |

### The names

| Rule | Why |
|---|---|
| **One name = one physical meaning**: same quantity, same unit. `concentration` becomes `molar_concentration` and `mass_concentration`. | Two values with the same name must compare without a doubtful conversion. |
| The extractor copies the article's unit; code converts to SI in a separate field. | A conversion by the agent (rpm to × g) would need missing data: it would invent. |
| Generic names refused (`other`, `method`, `measurement_conditions`). | A catch-all hides several quantities in one field. |
| A new name is accepted with its definition, then reviewed and merged at audit. | The vocabulary grows without creating synonyms. |
