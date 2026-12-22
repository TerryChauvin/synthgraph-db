<!-- langues --><p align="center"><b>English</b> · <a href="../qualite.md">Français</a> · <a href="../es/quality.md">Español</a></p>

# Quality measurement

[← Home](../../README.md)

Three questions: are the values correct (blind re-extraction: a lone agent, without seeing the database)? Was the right thing looked for (essential parameters of the grids)? Does the chemistry hold up (scientific review)?

<table>
<tr><td width="50%"><img src="../img/readme/carte_aveugle2_en.svg" width="100%"></td><td width="50%"><img src="../img/readme/carte_essentiels2_en.svg" width="100%"></td></tr>
<tr><td><img src="../img/readme/carte_science_en.svg" width="100%"></td><td>

**Wrong or invented values**

- Quote not found in the article: **rejected at loading** (95,053 quotes checked).
- Wrong values found on full rereading: **16 out of 11,285** (V1, 0.14%).
- "Wrong" findings of the review, before correction, on the same 15 publications: **1 in V1, 4 in V2.1**; on the 10 publications reviewed in V2: **2 in V1, 2 in V2**. These numbers are too small to separate the versions.
- Hallucination rate alone, and blind re-extraction in V2.1: **still to be measured**.

</td></tr>
</table>

<sub><b>Figure 1. Pipeline quality.</b> Measured on V1 unless stated otherwise.</sub>

## How quality evolved between versions

V2.1 **looks for more parameters, and finds more**. Its grids define 502 essential parameters for 43 methods. V1 had no list per method; to check it after the fact, a short list of 119 parameters for 20 method families had been written.

## The three versions on the same 50 publications

To compare the three versions, here are the same counts on **the same 50 publications**:

| On the same 50 publications | V1 | V2 (trial) | V2.1 (test) |
|---|---|---|---|
| Synthesis routes, variants included | 407 | 414 | 442 |
| of which variants | 277 | 286 | 274 |
| Quotes | 8 779 | 13 488 | 12 391 |
| Synthesis parameters | 1 211 | 1 350 | 1 736 |
| Results | 3 278 | 5 568 | 4 550 |
| Tokens per publication, extraction only | 166 k | 237 k | 210 k |

<sub>V1: after the reviews and correction; V2 and V2.1: extraction only. Tokens: median over the 44 publications measured in all three versions.</sub>

<p align="center"><img src="../img/readme/carte_versions_en.svg" width="100%"></p>

<sub><b>Figure 2. The three versions compared.</b> "Numbers picked up": share of the numbers in the article that appear in the extraction. Some are off topic (commercial sample, for example): 100% is not expected.</sub>

- **What V2.1 improves**: the essential parameters, found almost twice as often as in V1.
- **What V2 had already solved**: a common vocabulary, and each result linked to its measurement.
- **Where V2.1 falls behind V2**: table results and series read from figures. Half of this drop comes from 4 publications. To be fixed before moving on to the 500.

On the same 50 publications, the V2.1 grids ask for 567 essential cells:

| | V1 | V2 | V2.1 |
|---|---|---|---|
| Essential parameters found | 194 | 245 | **375** |
| Cells never looked for | 314 | 261 | **0** |

<p align="center"><img src="../img/readme/carte_evolution_en.svg" width="70%"></p>

<sub><b>Figure 3. Essential parameters found, by version.</b> One cell = one publication × one essential parameter. "Never looked for": the version did not ask for this parameter, so the agent wrote nothing. V2 is the first October trial, before the reference grids. V1: after correction; V2 and V2.1: extraction only. V1 and V2 named things differently: the names were matched up, and their totals may be slightly underestimated.</sub>
