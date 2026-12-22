<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/elemental_analysis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/elemental_analysis.md">Español</a></p>

# Analyse élémentaire de volume (ICP-OES, ICP-MS, AAS, XRF, CHNS)

`elemental_analysis` · [Retour aux grilles de mesure](README.md)

> Dose les éléments dans tout l'échantillon, et pas seulement en surface (ICP, AAS, XRF, CHNS).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 6 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | US EPA, SW-846 Test Method 3052: Microwave Assisted Acid Digestion of Siliceous and Organically Based Matrices, révision 0, décembre 1996. | norme | [lien](https://www.epa.gov/sites/production/files/2015-12/documents/3052.pdf) | pas encore |
| R2 | ISO 11885:2007, Water quality — Determination of selected elements by inductively coupled plasma optical emission spectrometry (ICP-OES), ISO, 2007. | norme | [lien](https://www.boutique.afnor.org/en-gb/standard/nf-en-iso-11885/water-quality-determination-of-selected-elements-by-inductively-coupled-pla/fa133335/34100) | pas encore |
| R3 | ISO 17294-2:2023, Water quality — Application of inductively coupled plasma mass spectrometry (ICP-MS) — Part 2: Determination of selected elements, ISO, 2023. | norme | [lien](https://shop.standards.ie/en-ie/standards/iso-17294-2-2023-595578_saig_iso_iso_3329747) | pas encore |
| R4 | Kuveke et coll., An international study evaluating elemental analysis, ACS Central Science 8 (2022) 855–863. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acscentsci.2c00325) | pas encore |
| R5 | ISO 12677:2011, Chemical analysis of refractory products by X-ray fluorescence (XRF) — Fused cast-bead method, ISO, 2011. | norme | [lien](https://www.sis.se/en/produkter/glass-and-ceramics-industries/refractories/sseniso126772011/) | pas encore |
| R6 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023. | norme | [lien](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | pas encore |
| R7 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommandation | [DOI](https://doi.org/10.1351/pac199567101699) | pas encore |

## Explication

Détermination de la teneur d'éléments dans l'ensemble d'un échantillon, et non de sa surface : par spectrométrie d'émission optique ou de masse à plasma induit (ICP-OES, ICP-MS) ou par absorption atomique (AAS) après mise en solution, par fluorescence X (XRF) sur perle fondue ou pastille, ou par combustion et détection des gaz (analyseur CHNS/O). Les concentrations mesurées dans la solution ou le solide préparé sont rapportées à la masse d'échantillon par une chaîne de dilutions et un étalonnage. Elle sert à vérifier la stœchiométrie, la charge d'un métal sur un support, le taux de dopage, la composition organique d'un hybride et les concentrations relarguées en solution.

**Ce que la grille couvre.** Inclus : ICP-OES, ICP-MS, AAS flamme et four, XRF de laboratoire, analyse CHNS/O par combustion, dosage d'un élément dans un surnageant (lixiviation, relargage, adsorption) quand la mesure est décrite. Exclus : EDS (microanalyse sous microscope, grille EDS), XPS (surface), titrages volumétriques et dosages colorimétriques (UV_vis), analyse thermique (TGA), TOC (grille TOC_analysis).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Teneur ou composition élémentaire de volume** `elemental_composition` | % massique ou rapport molaire | w = c·V·f/m (concentration lue sur l'étalonnage × volume × dilutions / masse), puis conversion en rapports molaires pour comparer à la formule visée. Hypothèses : digestion complète, échantillon sec et homogène, étalonnage adapté à la matrice. Pour un CHNS, les % de C, H, N comparés aux valeurs calculées ; Kuveke et coll. montrent que la tolérance usuelle de ±0,4 % est souvent dépassée même pour des composés purs. | R1, R2, R4 |
| **Concentration dans une solution (lixiviation, relargage, surnageant)** `solution_concentration` | mg/L ou µg/L | Lecture directe sur l'étalonnage après dilution, avec limite de détection déclarée ; une valeur sous la limite de quantification doit être rapportée comme telle et non comme zéro. | R3, R7 |
| **Pureté ou impuretés** `purity` | % massique ou ppm | Teneurs en impuretés métalliques (ICP) ou écart des % CHN aux valeurs théoriques ; une concordance à ±0,4 % est un critère usuel mais non une preuve de pureté selon Kuveke et coll. | R4, R2 |
| **Charge d'une molécule ou d'un groupe greffé estimée par analyse élémentaire** `bioactive_loading` | mmol/g | Différence de teneur en N, S ou C entre support nu et support chargé, divisée par le nombre d'atomes de l'élément par molécule. Hypothèses : aucune autre source de l'élément, échantillons séchés de la même façon. | R4 |
| **État d'oxydation moyen par dosage chimique** `oxidation_state` |  | Obtenu par titrage (iodométrie, permanganate) ou par la stœchiométrie en oxygène déduite de la composition ; dépend de l'hypothèse de composition cationique exacte. Aucune source de méthode relevée dans ce lot (à compléter). |  |

## Réglages

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Technique (ICP-OES, ICP-MS, AAS, XRF, CHNS) et appareil**<br/>`elemental_analysis_technique` |  | instrument | Les techniques n'ont ni les mêmes limites de détection (de l'ordre du ng/L au µg/L en ICP-MS, nettement plus haut en ICP-OES et AAS flamme, quelques dixièmes de % en CHNS) ni les mêmes interférences (spectrales en ICP-OES, isobariques et polyatomiques en ICP-MS, effets de matrice en XRF). Le vocabulaire range toutes ces techniques sous elemental_analysis : la variante doit être nommée, faute de quoi la justesse annoncée ne s'évalue pas. | R2, R3, R5 |
| **Masse d'échantillon analysée ou digérée**<br/>`sample_mass` | mg | échantillon | La teneur se calcule par w = c·V·f/m : sans la masse, une concentration en solution ne se convertit pas en % massique. Une masse trop faible (quelques mg pour un CHNS) rend la pesée et l'hétérogénéité dominantes dans l'incertitude ; EPA 3052 limite la masse à 0,25–0,5 g pour éviter la surpression des récipients. Rarement donnée. | R1, R4 |
| **Séchage ou activation avant pesée (température, durée, vide)**<br/>`pretreatment` |  | échantillon | L'eau et le solvant retenus dans un matériau poreux ou hygroscopique (MOF, zéolithe, hydroxyde, carbone) faussent toutes les teneurs massiques et les rapports C/H/N d'un hybride. Kuveke et coll. montrent que les écarts entre laboratoires sur des composés purs dépassent souvent ±0,4 % : un échantillon mal séché les aggrave. Presque jamais précisé. | R4 |
| **Mise en solution (acides, H2O2, HF, fusion alcaline ; micro-ondes, température, durée ; dissolution complète vérifiée)**<br/>`digestion`<br/>*seulement si : analyse en solution (ICP, AAS)* |  | échantillon | Une digestion incomplète sous-estime les éléments des phases réfractaires : silice et silicates demandent HF (EPA 3052 : acide nitrique et environ 3 mL de HF en micro-ondes), alumine ou zircone calcinées résistent à l'eau régale, le carbone d'un support peut piéger des métaux. Certains éléments se perdent par volatilisation (Hg, As, B, Si en milieu HF). La digestion n'est donnée que dans 4 mesures v2 sur 17. | R1, R2 |
| **Étalonnage (étalons, plage, adaptation de matrice, ajouts dosés, matériau de référence certifié)**<br/>`calibration` |  | étalonnage | La concentration est lue sur une droite d'étalonnage : sa plage doit encadrer les échantillons, et des étalons sans la matrice acide ou saline de la digestion entraînent des biais de nébulisation et d'ionisation. La justesse se vérifie sur un matériau de référence certifié ou par ajouts dosés. L'étalonnage n'est donné que dans 3 mesures v2 sur 17. | R2, R3, R7 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Volume final et facteurs de dilution**<br/>`dilution_factor` | mL | échantillon | Les solutions de digestion sont diluées pour entrer dans la plage d'étalonnage et réduire la charge en sels et en acides du plasma ; chaque dilution multiplie l'incertitude. Les dilutions font partie du calcul de la teneur et sont rarement données. | R2, R3 |
| **Raie d'émission (ICP-OES, AAS) ou isotope mesuré (ICP-MS), mode de cellule de collision ou de réaction**<br/>`analytical_line_or_isotope` | nm ou m/z | acquisition | Chaque élément a plusieurs raies ou isotopes, inégalement exposés aux interférences : en ICP-OES, une raie de Fe peut chevaucher celle d'un dopant ; en ICP-MS, ArO+ interfère avec 56Fe et ArCl+ avec 75As, d'où l'usage de cellules de collision. ISO 11885 et ISO 17294-2 encadrent le choix et la correction. Rarement donné dans les articles de matériaux. | R2, R3 |
| **Étalon interne (Y, Sc, In, Rh…) ajouté à toutes les solutions**<br/>`internal_standard` |  | étalonnage | Un élément absent de l'échantillon, ajouté à concentration constante dans les étalons, les blancs et les échantillons, corrige la dérive du plasma et les effets de matrice ; ISO 17294-2 décrit son usage en ICP-MS. Il doit être choisi proche de l'analyte en masse ou en énergie d'excitation. | R3 |
| **Répétitions (digestions indépendantes, lectures) et blancs de méthode**<br/>`replicates` |  | acquisition | Des digestions répétées révèlent l'hétérogénéité et les pertes ; des blancs de méthode (acides, récipients) mesurent la contamination, surtout pour Na, K, Ca, Zn, Fe à l'état de traces. La limite de détection se calcule sur ces blancs (Currie). Donnée dans 2 mesures v2 (hors grille). | R7, R6, R4 |
| **Préparation XRF (perle fondue : fondant et rapport ; pastille pressée ; perte au feu)**<br/>`sample_preparation` |  | échantillon | En XRF, la perle fondue (ISO 12677) supprime les effets de grain et de minéralogie, au prix d'une dilution ; une pastille pressée est plus sensible mais dépend de la taille des grains. La perte au feu doit être déterminée pour boucler la composition à 100 %. Essentiel quand la XRF est utilisée. | R5 |
| **Analyse CHNS/O : température de combustion, ajouts (V2O5, WO3), étalon organique, nombre de mesures**<br/>`combustion_conditions` | °C | acquisition | Les matériaux inorganiques riches en métaux ou en carbures brûlent mal et retiennent du carbone ou du soufre (carbonates, sulfates) ; un additif de combustion et un étalon proche de la matrice limitent ces écarts. Kuveke et coll. montrent qu'entre 18 prestataires, les résultats sur des composés purs sortent souvent de ±0,4 %, ce qui fixe une limite à la précision des formules déduites. Essentiel pour une formule tirée d'un CHNS. | R4 |

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Digestion micro-ondes totale (HNO3 avec HF, HCl ou H2O2) des matrices siliceuses et organiques ; limites de masse et précautions de pression, verrerie interdite avec HF.
- **R2** : Méthode ICP-OES de référence (eaux, transposée aux digestats) : choix des raies, interférences spectrales, étalonnage. Titre relevé d'après la fiche AFNOR (NF EN ISO 11885) ; édition en vigueur à vérifier.
- **R3** : Méthode ICP-MS validée : réglages, étalonnage en masse, étalon interne, interférences, sensibilité. Titre complet reconstitué d'après la fiche du distributeur : à vérifier.
- **R4** : Cinq composés organiques purs analysés en CHN par 18 prestataires : dispersion souvent hors de la tolérance de ±0,4 % exigée par les revues ; plusieurs éditeurs ont depuis abandonné ce critère. Seul le premier auteur relevé.
- **R5** : XRF sur perle fondue des matières premières et produits réfractaires et céramiques techniques (0,01 à 99 %) : fusion avec fondant, étalonnage, corrections interéléments, perte au feu ; ne couvre pas les non-oxydes.
- **R6** : Validation d'une méthode : justesse, fidélité, linéarité, limites de détection et de quantification.
- **R7** : Définitions IUPAC de l'étalonnage, du blanc et des limites de détection et de quantification.

</details>
