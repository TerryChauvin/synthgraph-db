<!-- langues --><p align="center"><b>English</b> · <a href="../audit.md">Français</a> · <a href="../es/audit.md">Español</a></p>

# The audit every 50 publications

[← Home](../../README.md)

**Definition.** The critics reread one article at a time. The audit checks **a batch of 50 publications already in the database**, then asks the question of the fundamental rule: *with what the graph contains, can a chemist repeat these syntheses and obtain the same properties?*

It produces three things:

1. **A report**: the anomalies found, the values reread, what was corrected.
2. **Proposals**: rules to add or change, exceptions, changes in the grids or the vocabulary. The human accepts or refuses them.
3. **[The history of decisions](decisions.md)**: what the human decided, when and why.

```mermaid
flowchart TB
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  L["Batch of 50 publications in the database"]:::fich --> A["1 · The code checks the whole batch<br/>quotes, impossible values, chemistry, consistency"]:::prog
  A --> B(["2 · The agents reread a sample<br/>and correct by going back to the article"]):::agent
  B --> D1["Report<br/>anomalies, reread values, corrections"]:::fich
  B --> D2["Proposals<br/>rules, exceptions, grids, vocabulary"]:::fich
  D1 & D2 --> H{{"3 · The human decides, with one question:<br/>does this help a chemist to redo the synthesis<br/>and obtain the same properties?"}}:::hum
  H -- "accepts or rejects" --> J["Decision history<br/>date, choice, reason"]:::fich
  J --> G["Rules and grids updated<br/>if the proposal is accepted"]:::prog
  H -- "error to correct" --> B
  G --> N["Next 50 publications"]:::fich
  J -. "reread before proposing" .-> B
```

<sub><b>Figure 1. Auditing a batch, with the human in the loop.</b> Blue: program; yellow: AI agent; purple: human decision; grey: data and report.</sub>

## What the audit may propose

| Proposal | When | Example |
|---|---|---|
| **New rule** | The same error recurs in several articles. | A "without X" variant inherits no condition that the article does not justify *(V1, batch 3)*. |
| **Exception** | A rule does not suit a real case. | For a bioprocess, only the material's route is kept *(V1, batch 2, decided by the author)*. |
| **Check to adjust** | The code reports an error that is not one. | Recognise "1.73 × 10−4" and the typographic minus sign *(V1, batch 2)*. |
| **Grid to complete** | An off-grid value recurs often. | Add the volume or the drying mode where they are missing *(V2.1, to be examined)*. |
| **Name to settle** | An agent has created a name. | Keep it if it is well defined and used in at least 2 articles, merge it or reject it *(V2.1, rule R10.1)*. |

Each proposal gives the finding, the articles concerned, the change requested and what will have to be redone in the database. If no new rule is useful, the report says so: this was the case in the last five batches of V1.

## The decision history

The human's decisions are in a separate file: **[the decision history](decisions.md)**. Each line gives the question, the choice, the reason and the effect, **even for a rejection**. The agent will have to reread it before each audit, so as not to ask again a question already settled.

## What the audit checks, point by point

| Check | Question asked | Who | Share checked in V1 | Planned in V2.1 | If it fails |
|---|---|---|---|---|---|
| **Quotes** | Is the quoted sentence in the article, with its value? | Code | 100 % | 100 % | Blocking |
| **Impossible values** | pH outside 0 to 14? | Code | 100 % | 100 % | Blocking |
| **Suspicious values** | Water at 170 °C without an autoclave? A step longer than 30 days? | Code | 100 % | 100 % | Warning |
| **Chemistry** | Does each element of the product come from a reagent? | Code | 100 % | 100 % | Warning |
| **Consistency** | Has a doubt been left open? Are two variants identical? | Code | 100 % | 100 % | Blocking or warning |
| **Full rereading** | Are all the values of the publication correct? | Agents | 19% of publications | 20 % | Correction |
| **Random values** | Does the quote support the value, for this step and this route? | Agents | 1.6% of parameters, 0% of results | **5% of all values**, results included | Correction |
| **Human rereading** | Same question, facing the article | Human | 0 % | **1% of all values** | Correction |
| **Stoichiometry** | Do the amounts give the target formula? | Agents | 4% of base routes | 5 % | Correction or annotation |

<sub>A percentage keeps the same level of rigour when a batch contains more values. A V2.1 batch has about 7,300 values (reagents, parameters, variations, results): 5% of them is 365, 1% is 73. If none of the 365 is wrong, the error rate of the batch is below about 0.8% (95% confidence).</sub>

A **blocking** anomaly stops the batch until it is corrected. A **warning** is checked in the article: either the extraction is corrected, or the article really says so, and the warning is accepted with an explanation. An error in the article is never "repaired": it is kept as it is and annotated.

**V1 summary**: 10 audits, 0 blocking anomalies left, 421 warnings accepted with their reason. None of the randomly drawn values was wrong; the full rereadings found 16 out of 11,285, all corrected. The V1 random draw covered parameters only: it left out the results, and therefore the properties.


## The human in the loop

| | What happened in V1 | What is planned in V2.1 |
|---|---|---|
| **Report** | `audit.py` lists the anomalies; the orchestrator writes the report. | The same, plus the gaps that prevent a synthesis from being redone. |
| **Proposals** | The orchestrator added most of the rules to its instructions by itself. | It proposes them; **only the human validates them**. |
| **Rereading of values** | Done by AI agents. | The human also rereads 1% of the batch's values, facing the article. |
| **[Decisions](decisions.md)** | Noted in several places. | Gathered in a single history, reread before each audit. |
| **Next batch** | Launched by the human, sometimes several batches in a row. | Waits for the human's decision. |

**Limits**

| Version | What is not yet guaranteed |
|---|---|
| **V1** | No value has been systematically checked by a chemist. Essential parameters never looked for are not reported. |
| **V2.1** | Tested on 50 publications, without a batch audit. Reviews on 15 publications only: 4 wrong values found. It picks up fewer of the numbers in tables than V2 (87% against 96%). No grid has yet been validated one by one, and the grid sources have not been checked against Crossref. |
| **Both** | No synthesis has been redone in the laboratory from the graph. The fundamental rule is an objective checked on paper, not yet proven at the bench. |

**Reports**

| Version | Reports | State |
|---|---|---|
| **V1** | [10 audits of 50 publications](../../audits) | Done |
| **V2.1** | [Test on 50 publications](../v2_1/rapport_test_v2_1.md) | Done: it is a test, not an audit |
| **V2.1** | 10 audits of 50 publications, in `audits/v2_1/`: report, proposals and decisions for each batch | **Planned**, from the first batch of the V2.1 database |
