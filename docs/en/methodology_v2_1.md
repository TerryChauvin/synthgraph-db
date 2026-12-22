<!-- langues --><p align="center"><b>English</b> · <a href="../methodologie_v2_1.md">Français</a> · <a href="../es/methodology_v2_1.md">Español</a></p>

# V2.1 methodology: reference grids for synthesis and measurement

<p><a href="../../README.md">← Back to v1</a> · Working version of 2026-12-16, to be validated</p>

This page follows on from the [v1 methodology](../../README.md). It explains **why** the database needs grids, **how** the synthesis and measurement grids were built and structured, **what problems** their construction brought to light, and **how** each was solved. Only the structuring decisions, those that set a rule, are presented; each has a 'More details' box giving the reasoning.

> **Status.** The grids are 'proposed': reread and arbitrated by the project author, not yet by outside experts. The v2.1 format has been tested on 50 publications (section 7). The files cited are those of [PR 29](https://github.com/TerryChauvin/synthgraph-db/pull/29) (grids, vocabulary v3, `load.py` format 4) and its follow-up (`methodologie/RUNBOOK_V2_1.md`).

## Contents

1. [Where we start from: what v1 showed](#1-where-we-start-from-what-v1-showed)
2. [A first trial: v2 and the controlled vocabulary](#2-a-first-trial-v2-and-the-controlled-vocabulary)
3. [What a grid is](#3-what-a-grid-is)
4. [How the grids were built](#4-how-the-grids-were-built)
5. [The problems found and their solutions](#5-the-problems-found-and-their-solutions)
6. [The v2.1 extraction: how a grid is filled in](#6-the-v21-extraction-how-a-grid-is-filled-in)
7. [How we check that it works](#7-how-we-check-that-it-works)
8. [What remains open](#8-what-remains-open)
9. [Where to find each piece](#9-where-to-find-each-piece)

---

## 1. Where we start from: what v1 showed

v1 extracted 500 open access publications, with a verbatim quote behind every value and two independent reviews per article. It is **faithful**: what it contains, the article says. But the v1 audit (section 8 of the [v1 methodology](methodology_v1.md)) showed that it is not **complete in a verifiable way**:

| Finding on v1 | Consequence for a chemist |
|---|---|
| The checklist is defined by step type, not by method. Two routes of the same method share only 39% of their parameters. | Impossible to compare two hydrothermal syntheses on the same criteria. |
| Cooling, gas flow, repeats, power and autoclave fill fraction are **never looked for**. | A parameter absent from the database does not say whether the article omits it or nobody looked for it. |
| 67% of composition measurements, 65% of XPS and 52% of BET have neither measurement conditions nor an attached result. | A specific surface area value without degassing or pressure range cannot be compared. |
| Free vocabulary: 682 parameter names, 16,577 property names, cleaned up after the fact. | Searching for 'all band gaps' depends on regular expressions. |

Hence the guiding idea for what follows: **for each synthesis method and each measurement technique, a strict grid of what must be known to redo the operation.** Each cell of the grid is then either filled with its quote, declared absent from the article, or declared not applicable. A gap becomes a piece of data.

## 2. A first trial: v2 and the controlled vocabulary

Before the grids were built, a v2 tested the second half of the idea: a **controlled vocabulary** applied from extraction onwards (the agent picks a name from the list, or proposes one with its definition). Test on 50 publications already extracted in v1, in October 2026 ([report](../../audits/v2/rapport.md)):

| | v1 (4 passes) | v2 (1 pass) |
|---|---|---|
| Table cells picked up | 71,6 % | 95,6 % |
| Names in the vocabulary (properties) | 15 % | 100 % |
| Fidelity review findings (10 publications) | 84 | 42 |
| Tokens per publication (median) | 640 k | 233 k |

v2 was more complete, just as accurate and three times cheaper. But it revealed **six design flaws** that became the specification for v2.1: grids for everyday actions too thin, no place for commercial controls, measurements copied onto each sample, no 'not applicable' state, catch-all settings (`measurement_conditions`), numerical checks too strict or too lax. The first flaw, the most serious, called for real grids.

## 3. What a grid is

There are two families of grids, connected by the properties.

```mermaid
flowchart LR
  subgraph S["Synthesis method grid (43)"]
    M["Method<br/>e.g. hydrothermal"] --> ET["Typical steps<br/>dissolve, mix, autoclave treatment, cool, wash, dry"]
    ET --> P["Parameters<br/>essential / recommended"]
  end
  subgraph Me["Measurement technique grid (45)"]
    T["Technique<br/>e.g. XRD"] --> R["Settings<br/>essential / recommended"]
    T --> PR["Properties the technique produces<br/>phase, crystallite size, lattice parameter"]
  end
  P -- "makes" --> E(("Sample"))
  E -- "is measured by" --> T
  PR -- "value carried by" --> E
```

Each parameter or setting of a grid carries:

| Field | Role | Example (hydrothermal, `fill_fraction`) |
|---|---|---|
| `nom` | name from the controlled vocabulary, a single physical meaning | `fill_fraction` |
| `libelle`, `unite` | what is read, in which canonical unit | Autoclave fill fraction, % |
| `niveau` | `essentiel` (without it, the synthesis cannot be redone or the product changes) or `recommande` | essential |
| `etape` | typical step to which it belongs | `hydrothermal_treatment` |
| `justification` | 2 to 6 sentences: why it matters, in which direction it acts, orders of magnitude, what articles omit | autogenous pressure, state of the fluid, safety |
| `sources` | references of the grid (handbook, review, founding article, standard) | Byrappa and Yoshimura, *Handbook of Hydrothermal Technology* |
| `applicable_if` | condition that makes the cell not applicable if it is not met (section 5.2) | — |

The full grids can be read one by one in [`grilles/`](grids/README.md) (Markdown pages and JSON sources).

| | Synthesis methods | Measurement techniques |
|---|---|---|
| Grids | 43 (including 2 created by the decisions, to be written) | 45 |
| Parameters or settings | 863, of which 502 essential | 662, of which 366 essential |
| Linked properties | — | 275 |
| Background references | 298 | 256 |
| Conditional cells (`applicable_if`) | 9 | 104 |

Example, XRD: 23 settings including 14 essential ones (radiation, geometry, sample preparation, angular range, step, counting time, instrumental standard, reference card, profile fitting, phase quantification method, size calculation method…).

## 4. How the grids were built

```mermaid
flowchart TD
  A["List of methods and techniques<br/>of the v1 corpus (500 publications)"] --> B["Drafting by Opus agents<br/>common instructions, one grid per file"]
  B --> C["Automatic check<br/>sources cited, units by name, duplicates"]
  C --> D["Source verification<br/>DOI against Crossref"]
  D --> E["45 points to decide<br/>+ 6 flaws of v2"]
  E --> F["Author's decisions<br/>2 rounds, 36 points, all validated"]
  F --> G["Applied by script<br/>grids, vocabulary v3, load.py format 4"]
  G --> H["Extraction test on 50 publications"]
```

1. **Start from the corpus.** The methods and techniques to cover are those that v1 met in the 500 publications: no grid without a use.
2. **Draft with a single set of instructions** ([`grilles/CONSIGNE.md`](../../grilles/CONSIGNE.md)). Seven Opus agents (≈ 3.1 M tokens) wrote one grid per method or technique: definition, scope and boundary with neighbouring methods, typical steps, justified parameters, references. Rule of the instructions: **no statement without a source**, and a source marked 'to be checked' until its DOI has been verified.
3. **Check by script** ([`v2_1/controle_grilles.md`](../v2_1/controle_grilles.md)): 1,538 cells and 556 references read. The check found 75 names that carried different units from one grid to another, 22 parameters without a source, 6 references never cited.
4. **Verify the sources.** The DOIs cited by the agents are checked against Crossref (on the v1 reviews: 2 DOIs corrected, 1 invented source detected and its review redone). For the grids, the verification is run from the author's computer (`grilles/verifier_dois.py`), because Crossref cannot be reached from the cloud.
5. **Gather the disagreements.** The agents noted 45 points they could not settle alone (duplicate names, boundaries between methods, missing actions) in [`grilles/A_TRANCHER.md`](grids/decisions.md), to which the 6 flaws of v2 are added.
6. **Decide.** Each point was presented with a diagram and its arguments for and against, then validated or sent back 'to be revised' by the author. Two rounds were enough (2026-12-14): 27 points validated in the first round, the remaining 9 revised and then validated in the second.
7. **Apply without an agent.** The decisions are applied by script to the grids (`grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py`), to the vocabulary (version 3, 968 entries) and to the checks (`load.py`, format 4). The 50 existing v2 extractions must still load afterwards, apart from renamings: this is the non-regression test.

<details>
<summary><b>More details: why agents draft, and why that is not enough</b></summary>

Writing 88 justified and sourced grids by hand would take months. An agent that has read the handbooks and founding articles produces an argued first version in a few minutes. The risk is known: a plausible but invented source, a justification that says more than the source. Hence three safeguards: the instructions require a source per parameter and a 'to be checked' marker; a script checks consistency across grids (which an isolated agent does not see); and no grid becomes 'validated' without human rereading. Rereading by outside specialists, from PDF sheets by family, is the next step (section 8).

</details>

## 5. The problems found and their solutions

Three principles sum up the decisions; the sections below detail them.

> 1. **One name = one physical meaning**: same quantity, same unit.
> 2. **One grid per method when the operation is the same**; differences are handled by conditional cells, not by sub-grids.
> 3. **What is measured on the product goes into the results**, never into the synthesis parameters.

### 5.1 One name for different quantities

**Problem.** The automatic check found 75 names with divergent units. Most are spellings of the same quantity (`rpm` and `tr/min`), but some names covered several quantities: `concentration` (molar, mass, %), `centrifuge_speed` (× g and rpm), `deposition_rate` (Å/cycle and nm/s), `atmosphere` (gas and relative humidity). Conversely, `magnification` denoted both a microscope objective (× 50) and an SEM (× 50,000).

**Solution.** A name is reused only if the quantity and the unit are the same; otherwise it has its own name. `concentration` becomes `molar_concentration` and `mass_concentration`; `centrifuge_speed` (rpm) and `centrifuge_rcf` (× g); `growth_per_cycle` (ALD) and `deposition_rate`; `relative_humidity` leaves `atmosphere`; `objective_magnification` is distinguished from SEM magnification. Conversely, identical settings across techniques are merged (`flow_rate`, `internal_standard`, `calibration_reference`, `active_area`). Each name has a canonical unit; the extractor copies the article's unit and `load.py` converts.

<details>
<summary><b>More details: why the extractor does not convert by itself</b></summary>

The v1 rule 'the quote prevails' is kept: the stored value is the one in the quote. If the agent converted 1,400 rpm into × g, it would need the rotor radius, which the article almost never gives: it would be inventing. The conversion is therefore done by the code, only when it is unambiguous, in a separate column. If the article does not write the unit but it is beyond doubt ('calcined at 550 for 2 h'), the agent adds it with `unit_inferred: true` and a doubt; if it is ambiguous, the value stays without a unit, with a doubt.

</details>

### 5.2 'Not stated' and 'not applicable' were confused

**Problem.** A method grid must cover variants: a segmented-flow synthesis has cells that continuous flow does not; an XRD without a size calculation has no Scherrer constant. Two answers were possible: multiply the sub-grids (PVD, exfoliation, solution deposition…), which duplicated about 70% of the cells; or keep one grid and mark some cells as conditional. Without a 'not applicable' state, an irrelevant cell appeared as a gap in the article.

**Solution.** A single grid per method or technique, with an `applicable_if` attribute on the conditional cells (e.g. `scherrer_constant` only if a crystallite size is reported), and **three states** for each essential cell:

```mermaid
flowchart TD
  Q0{"Does the cell make sense<br/>for this route or this measurement?"}
  Q0 -- "no (condition not met,<br/>or written reason)" --> SO["not applicable<br/>not_applicable"]
  Q0 -- oui --> Q1{"Does the article give the value<br/>(text, table, figure, supplement)?"}
  Q1 -- oui --> V["extracted<br/>value + verbatim quote"]
  Q1 -- non --> NC["not stated<br/>not_stated: a real gap"]
```

The conditional cells of the measurement grids were written one by one (104 conditions). On the v2 extractions reread in format 4, 54% of the missing measurement settings become plain 'not applicable': they were not gaps.

<details>
<summary><b>More details: why distinguishing the two is essential</b></summary>

The gaps ('not stated') are the subject of later studies: which information articles omit most, and whether it can be reconstructed from neighbouring articles or references. A 'not applicable' counted as a gap would distort these statistics and encourage imputing a value that has no meaning. The question put to the agent is single and decidable: 'could the article have given this information for this route?'. An unmet `applicable_if` condition is declared by the cell name alone; any other 'not applicable' requires a reason of at least 15 characters, checked by `load.py`.

</details>

### 5.3 Results filed as parameters

**Problem.** Several grids listed yield, actual metal loading, exchange rate or ALD growth per cycle as step parameters.

**Solution.** These are measurements on the product, not settings chosen by the chemist: they become **results**. The grid may cite them as an 'expected result' to guide the extractor.

<details>
<summary><b>More details: the effect on the variation → result link</b></summary>

The database is meant to link a synthesis variation (temperature, duration, molar ratio) to an effect on the product. If yield is a parameter, a branch that differs only by its yield appears as a 'variation': the database would confuse cause and effect.

</details>

### 5.4 The same steps copied into thirty grids

**Problem.** Calcination, annealing, washing and drying appeared in almost all the method grids, with cells that diverged from one grid to another.

**Solution.** Final calcination and annealing are described **only** by the `thermal_treatment` grid, added to the route as a second method (sole exception: template removal, which stays in `templating`). The cells of the common steps (wash, dry, centrifuge, stir, add) are carried by the **action**, once only, and enriched (stirring speed, addition rate, number of washes, washing solvent); v2 lacked these cells.

### 5.5 Blurred boundaries between methods and between techniques

**Problem.** Two extractors facing the same article had to choose the same grid. Yet several cases were undecidable: Pechini (sol-gel or combustion?), MOFs crystallized at room temperature (assembly?), light doping (precipitation or coprecipitation?), plant extracts, electrolyte impedance, CO2 isotherm at 273 K, DTA/DSC filed under 'TGA'.

**Solution.** Each boundary is set by a **criterion observable in the text**:

| Case | Grid | Criterion |
|---|---|---|
| One constituent cation, dopant < 5 at.% | `precipitation` | fraction computed from the extracted amounts |
| Two or more cations at ≥ 5 at.% | `coprecipitation` | same |
| Pechini, citrate route | `sol_gel`, or `solution_combustion` if the article describes self-ignition | word 'combustion', 'flame', 'auto-ignition' |
| MOF or COF in solution, ≤ 40 °C, no closed vessel | `room_temperature_crystallization` (created) | temperature and vessel |
| Activation with CO2, steam or air | `physical_activation` (created) | gaseous oxidizing agent |
| Biological extract as the only reductant or stabilizer | `green_synthesis` | otherwise the method of the actual reagent |
| CO2 isotherm at 273 K | `BET` if the aim is porosity, `vapor_adsorption_test` if it is capacity | aim stated by the article |
| TGA, DTA, DSC | `thermal_analysis` (formerly `TGA`, renamed) | — |

<details>
<summary><b>More details: why numerical criteria rather than judgement</b></summary>

A judgement criterion ('the main method') gives different results from one agent to another and from one rereading to another, which makes comparisons between routes unreliable. A threshold (5 at.%, 40 °C) or a word in the text can be checked. New grids are created only if the corpus contains such cases: no empty grid.

</details>

### 5.6 Controls, common measurements and catch-all settings

**Problems (flaws 2, 3 and 5 of v2).** A commercial control (TiO2 P25, Pt/C) had no place and its results ended up on the synthesized material. A measurement described once in the 'Characterization' section was copied onto each sample. Catch-all settings (`measurement_conditions`) filed '40 kV, 40 mA, 0.02°, 10–80°' in a single cell.

**Solutions.**
- A `kind: reference` route for controls: supplier, reference, purity, without steps, with its own measurements and results.
- Article-level measurements (`article_measurements`) described once; a route measured differently gets a measurement that only gives what changes (`overrides`).
- **One setting = one quantity**; generic names are rejected by `load.py`, as is a value that lists quantities with different units.
- Each result points to the measurement that produced it (`measured_by`): the result → measurement link was missing in v1.

### 5.7 Reagents

**Problem.** In v2, a reagent carried a single quote: purity and supplier, often given elsewhere ('all chemicals were purchased from Sigma-Aldrich'), were lost.

**Solution.** Identity, amount, purity and supplier are **fields of the reagent**, each with its own quote, and not grid cells. A general sentence applies to all the reagents it covers.

### 5.8 Honesty of the sources

**Problem.** 22 parameters without any reference (4 of them essential), 37 book references without a DOI or URL, and 'standards' that were in fact recommendations from manufacturers or learned societies.

**Solution.** A parameter without a source says so (`source: aucune`, visible on the grid's page) instead of being given an approximate one. The reference types are specified: article, review, book, standard, recommendation (e.g. IUPAC), technical note (manufacturer). A recommendation transposed from another field (ICTAC for thermal analysis) stays at the 'recommended' level, not 'essential'.

<details>
<summary><b>Other, more specific decisions</b></summary>

- A size derived from XRD (Scherrer, Williamson-Hall) = `crystallite_size`, even if the author writes 'particle size': a frequent physical error, and distinguishing it adds information.
- Magnetic and EPR properties named individually (`saturation_magnetization`, `coercivity`, `g_factor`…) instead of suffixes, which broke searching.
- EDS: light elements (C, N, O, B, F) automatically marked as semi-quantitative (ISO 22309); an EDS is linked to its SEM or TEM measurement instead of copying its settings.
- New actions `reduce`, `intercalate`, `plasma_treat`, requested independently by several grids; no `laser_ablate` action, which would duplicate the `laser_ablation` method.
- A setting readable from a figure is extracted (with the figure number); it is never 'not stated'.
- A single `reactor_type` (controlled values) and a separate `vessel_material`.
- The fill fraction of a milling jar (`jar_fill_fraction`) is distinct from that of an autoclave (`fill_fraction`): opposite physical effects.

The full text of the decisions proposed and then validated, with their justifications, is in [`v2_1/decisions_proposees.md`](../v2_1/decisions_proposees.md).

</details>

## 6. The v2.1 extraction: how a grid is filled in

The grids are too long to be given in full to each agent (88 grids). The validated procedure (instructions [`methodologie/RUNBOOK_V2_1.md`](../../methodologie/RUNBOOK_V2_1.md)) has the agent choose the grids after reading, then gives it only the relevant cells:

```mermaid
sequenceDiagram
  participant A as Agent d'extraction
  participant F as grille_fiche.py
  participant L as load.py check
  A->>A: lit l'article en entier, inventaire des échantillons
  A->>F: index court des 43 méthodes et 45 techniques
  A->>A: choisit méthodes et techniques, écrit un brouillon<br/>(ce que dit l'article, sans chercher à remplir)
  A->>F: fiche de grille pour SES méthodes et techniques
  F-->>A: cases essentielles, définitions, conditions
  A->>L: contrôle
  L-->>A: cases manquantes, une par une
  A->>A: chaque case : extraite, non citée ou sans objet
  A->>L: jusqu'à 0 erreur
```

<details>
<summary><b>More details: why a draft before the grid</b></summary>

Giving the grid before reading encourages 'filling in cells': the agent looks for a value for each line and risks forcing one. Writing down first what the article says, then comparing the draft with the grid, keeps fidelity to the text and makes the grid a tool for checking completeness. `load.py` additionally warns if a strong word in the experimental sections (autoclave, calcined, XPS, BET…) has no chosen grid.

</details>

## 7. How we check that it works

The test takes up **the 50 publications of v2** (drawn by materials family), to compare v1, v2 and v2.1 on the same articles:

1. v2.1 extraction of the 50 publications (Sonnet, `high` effort, 3 agents in parallel).
2. Independent fidelity review on 15 of them, then correction.
3. **Correction rate**: difference between the extracted version and the corrected version, broken down by type (value, quote, attachment, cell state). It is the quality measure of the first pass.

**Results (15–2026-12-16, [full report](../v2_1/rapport_test_v2_1.md)).**

| | v1 (4 passes) | v2 | v2.1 |
|---|---|---|---|
| Extractions with no error at the check | 500/500 | 50/50 | 50/50 |
| Wrong values per publication (fidelity review) | 0.07 (1 over the same 15 publications) | 0.2 (10 publications) | 0.27 (4 over 15) |
| Synthesis parameters extracted (50 publications) | — | 1 350 | 1 736 |
| 'Not applicable' cells declared | — | 0 | 1 288 |
| Tokens per publication, extraction (median) | 640 k | 233 k | 206 k |

- **The format holds.** The 4 wrong values found in 15 publications are not miscopied numbers: two method sources misclassified, an excitation wavelength taken for an absorption peak, a sentence in the article contradicted by its own figure.
- **The grids are filled in.** Each cell has a state. 'Not stated' cells remain the majority because articles do not give these settings: that is exactly the gap the grids are meant to show. The reviews found only 11 cells wrongly marked 'not stated' out of several hundred reread.
- **Correction rate: 14.8%** of the elements changed by the corrector (4,562 checked), mostly additions (501). The real corrections, modifications and removals, amount to 3.8%, mostly reattachments of results to the right route or the right measurement.
- **Cost**: 0.54 M tokens per publication with review and correction, against 0.64 M for v1 without the scientific review.

<details>
<summary><b>More details: what the test brought up</b></summary>

1. **Too many 'not applicable' with a free-text reason** (28%, target < 10%): three measurement grids too broad (`biological_test`, `electrochemistry`, `calculation`) and method cells placed on steps where they make no sense. Fix: additional 'applicable if' conditions, method cells attached to a single step.
2. **Fewer series read from figures** in 4 publications (506 of the 1,018 results fewer compared with v2). Fix: an explicit rule to read point by point a figure whose series is written nowhere else.
3. **Gaps in the format**: no conditions field on a result (dose, pH, regime); common compound settings (degassing temperature + time) hampered by 'one setting = one quantity'; no place for method validation results; `overrides` not transitive.
4. **Check to add** in `load.py`: a 'not stated' cell when the same quantity is extracted elsewhere in the route.

What works: the per-article grid sheet (the agent reads ≈ 14 KB instead of 106 KB of vocabulary), article-level common measurements, the 'keyword without a grid' warning, and doubts that already flagged most of the reviews' findings.

</details>

## 8. What remains open

- **Outside validation.** The grids are 'proposed'. PDF sheets by family are ready for rereading by specialists of each method and technique.
- **Sources of the grids.** The DOIs of the 554 references still have to be checked against Crossref from the author's computer.
- **Fixes arising from the test** (section 7) before extending to the 500 publications: additional conditions on the grids that are too broad, reading of figures, check of 'not stated' against extracted value; then a decision on the gaps in the format (a `conditions` field on results first).
- **The graph.** The target structure of the database is one graph per publication (inputs, steps, samples, measurements, properties, linked by typed edges), prepared on a separate branch; it will be plugged into the v2.1 format once the latter is frozen.

## 9. Where to find each piece

| Piece | Path |
|---|---|
| Grids (readable pages and JSON) | [`grilles/README.md`](grids/README.md), `grilles/methodes/`, `grilles/mesures/` |
| Instructions for drafting the grids | [`grilles/CONSIGNE.md`](../../grilles/CONSIGNE.md) |
| Points to decide and decisions | [`grilles/A_TRANCHER.md`](grids/decisions.md), [`v2_1/decisions_proposees.md`](../v2_1/decisions_proposees.md) |
| Automatic check of the grids | [`v2_1/controle_grilles.md`](../v2_1/controle_grilles.md) |
| Application of the decisions | `grilles/appliquer_v2_1.py`, `grilles/conditions_v2_1.py` |
| Controlled vocabulary (version 3) | `vocabulaire/vocabulaire.json`, `vocab.py` |
| v2.1 extraction instructions | [`methodologie/RUNBOOK_V2_1.md`](../../methodologie/RUNBOOK_V2_1.md) |
| Format 4 checks | `load.py` |
| Test of v2.1 | [`v2_1/rapport_test_v2_1.md`](../v2_1/rapport_test_v2_1.md) |
| Evaluation of v2 | [`audits/v2/rapport.md`](../../audits/v2/rapport.md) |
| v1 methodology | [`README.fr.md`](../../README.md) |
