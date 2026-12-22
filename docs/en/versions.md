<!-- langues --><p align="center"><b>English</b> · <a href="../versions.md">Français</a> · <a href="../es/versions.md">Español</a></p>

# The versions in detail

[← Home](../../README.md)

| | V1 | V2 | V2.1 |
|---|---|---|---|
| **Checked quote for every value** | yes | yes | yes |
| **[Common vocabulary](grids/common_parameters.md)** | no | yes | yes |
| **[Grids of essential synthesis parameters](grids/methods/README.md)** | no | **created** | yes |
| **[Project rules and graph rules](rules.md)** | not written | **created** | yes |
| **[Property measurement grids](grids/measurements/README.md)** | no | no | **added** |

## V1: prove every value

**The initial problem.** Recipes existed only as prose, and a value extracted by an AI is worth nothing without proof.

**What it brings**
- a quote checked by the code for every value;
- base routes and their variants, hence the effect of each variation tested;
- two independent reviews, then a correction, on 500 publications.

**Annotated example.** The sentence in the article: "*This was followed by the slow addition of 3.0 g of KMnO₄ to the reaction mixture with continuous stirring.*" <sub>(graphene oxide, PMC5238663)</sub>

| What V1 records | Annotation |
|---|---|
| `addition_rate` = slow | **①** The value is kept with the exact sentence. |
| not stated: `duration`, `temperature` | **②** Gaps are recorded, but according to a short, general list. |
| *(nothing on stirring)* | **③** "Continuous stirring" is lost: no cell asked for it. |

**What it showed.** The methods were too generic and their essential parameters were defined nowhere: for 28.6% of them, the agent had written nothing, neither a value nor "not stated".

**To go further**: [V1 methodology](methodology_v1.md) · [limits and warnings](limits.md)

## V2: define what to look for, and the rules

**The initial problem.** Without a list of essential parameters or written rules, each extraction depended on the agent's judgement.

**What it brings**

**1. [Grids of essential parameters](grids/methods/README.md).** One grid for each of the [43 synthesis methods](grids/methods/README.md): 863 parameters, 502 of them essential, each justified. Those without a source are marked.

| A cell of the "hydrothermal" grid | Annotation |
|---|---|
| `fill_fraction`, in % | **①** A single name for a physical quantity, with its unit. |
| level: essential | **②** Without it, the synthesis cannot be redone. |
| "The pressure in a closed vessel depends on the filling" | **③** The reason is written down, with its sources. |

**2. [Fundamental rules for the project](rules.md#the-extraction-rules).** An exact quote for every value; no invented value; one name = one quantity; what is measured on the product is a result, not a parameter.

**3. [Clear rules for the graph](rules.md#the-rules-of-the-graph).** 66 rules say what a node, a link and a branch are, and how two routes are compared.

| A piece of the graph | Annotation |
|---|---|
| nodes: article, input, step, sample | **①** Each thing has a single node type. |
| links: *consumes*, *next*, *produces* | **②** A step consumes inputs and produces a sample: the recipe reads in order. |

**4. [A common vocabulary](grids/common_parameters.md).** It had 476 defined names after the first trial; the agent may add one, with its definition. The page gives the 159 parameters present in several grids, and in which ones; the full list is in [`vocabulaire/`](../../vocabulaire/vocabulaire.json).

**What it showed.** The first trial on 50 publications picks up 95.6% of table cells, against 71.6% in V1. It also showed that a vocabulary is not enough: this is what led to the grids.

**To go further**: [V2 methodology](methodology_v2.md) · [project and graph rules](rules.md) · [synthesis grids](grids/README.md) · [report on the first trial](../../audits/v2/rapport.md)

## V2.1: knowing how each property was measured

**The initial problem.** A surface area of 800 m²/g can only be compared with another if we know how it was measured. Yet **each laboratory has its own equipment and its own method**: the same powder can give two different values in two laboratories. Without the measurement settings, we do not know whether the difference comes from the material or from the measurement.

**What it brings**
- a grid for each of the [45 measurement techniques](grids/measurements/README.md): 662 settings, 366 of them essential;
- 275 properties linked to the techniques that give them;
- three states for each cell: extracted, not stated or not applicable.

**Annotated example.** The BET surface area of the Zn-MOF in the example on the home page.

| What V2.1 records | Annotation |
|---|---|
| `BET_surface_area` = 800 m²/g | **①** The property is linked to the measurement that gives it. |
| `adsorbate` = N2, ASAP 2460 instrument | **②** The settings stated by the article. |
| not stated: `degassing`, `measurement_temperature`, `bet_pressure_range` | **③** The article does not say how the sample was degassed: comparison calls for caution. |
| not applicable: `dft_kernel` | **④** This setting does not concern a BET calculation. |

And the sentence about KMnO₄ now also gives the stirring (`stirring_speed` = continuous stirring) and the oxidant/graphite ratio, because the grid asks for them.

**What it showed.** On 50 publications, 375 essential synthesis parameters are found, against 194 in V1, and no requested cell stays empty. Still to be settled: the "not applicable" entries whose reason is written freely (28%), and some series of points in figures, read less well than in the first trial.

**To go further**: [V2.1 methodology](methodology_v2_1.md) · [measurement grids](grids/measurements/README.md) · [report on the test](../v2_1/rapport_test_v2_1.md)
