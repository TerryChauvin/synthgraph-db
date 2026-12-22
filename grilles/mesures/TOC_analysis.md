<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/TOC_analysis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/TOC_analysis.md">Español</a></p>

# Analyse du carbone organique total ou dissous (COT, COD)

`TOC_analysis` · [Retour aux grilles de mesure](README.md)

> Mesure le carbone organique total d'une eau, par exemple pour suivre une dépollution.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 4 essentiels, 4 recommandés |
| **Sources** | 3, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | ISO 8245:1987, Water quality — Guidelines for the determination of total organic carbon (TOC), 1re édition, ISO, 1987. | norme | [lien](https://cdn.standards.iteh.ai/samples/15348/f4f2174a39fe4bff8521446f3c7ed881/ISO-8245-1987.pdf) | pas encore |
| R2 | US EPA, Method 415.3, Determination of Total Organic Carbon and Specific UV Absorbance at 254 nm in Source Water and Drinking Water, révision 1.1. | norme | [lien](https://webarchive.library.unt.edu/web/20090508195131/http:/www.epa.gov/nerlcwww/m_415_3Rev1_1.pdf) | pas encore |
| R3 | ASTM D7573-18, Standard Test Method for Total Carbon and Organic Carbon in Water by High Temperature Catalytic Combustion and Infrared Detection, ASTM International, 2018. | norme | [lien](https://cdn.standards.iteh.ai/samples/100710/8899043e943e4c098c82cc33f3c6596a/ASTM-D7573-18.pdf) | pas encore |

## Explication

Le carbone d'un échantillon aqueux est oxydé en CO2, par combustion catalytique à haute température ou par voie humide (persulfate, UV), et le CO2 est dosé, le plus souvent par infrarouge non dispersif. Le carbone organique total s'obtient soit par différence entre carbone total et carbone inorganique, soit directement après acidification et dégazage du carbone inorganique (carbone organique non purgeable, NPOC) ; le carbone organique dissous se mesure sur un échantillon filtré à 0,45 µm. En sciences des matériaux, il sert surtout à mesurer la minéralisation d'un polluant en photocatalyse ou en oxydation avancée, et la libération de matière organique par un matériau.

**Ce que la grille couvre.** Inclus : COT, COD, NPOC, carbone total et inorganique d'échantillons liquides, suivi de minéralisation. Exclus : carbone d'un solide par combustion (grille elemental_analysis, analyse CHNS), demande chimique en oxygène, dosage d'un composé précis (grilles chromatography_ms, UV_vis).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Carbone organique total ou dissous** `solution_concentration` | mg/L (de C) | Lecture sur l'étalonnage, en mode NPOC ou TC − IC, blanc soustrait. Hypothèses : oxydation complète de toute la matière organique (dépend du principe d'oxydation), aucune perte de volatils (mode NPOC), échantillon sans particules du matériau. | R1, R2, R3 |
| **Taux de minéralisation (ou d'élimination du COT)** `removal_rate` | % | (1 − COT_t/COT_0) × 100 entre le début et la fin de l'essai. Hypothèses : même mode de mesure aux deux instants, catalyseur retiré, carbone éventuellement adsorbé sur le matériau compté à part (un COT qui baisse par adsorption n'est pas une minéralisation). Le vocabulaire rattache aujourd'hui cette propriété à membrane_filtration et adsorption_test : à étendre à TOC_analysis. | R2, R1 |

## Réglages

### Essentiels (4)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Principe d'oxydation (combustion catalytique à haute température, persulfate, UV-persulfate) et détection du CO2 (infrarouge non dispersif, conductimétrie)**<br/>`toc_oxidation_method` |  | instrument | La combustion à haute température oxyde aussi les particules et les composés réfractaires ; l'oxydation humide peut les sous-estimer, si bien que deux analyseurs donnent des COT différents pour une eau chargée en particules ou en sous-produits aromatiques. ISO 8245 et EPA 415.3 décrivent ces principes et leurs limites. | R1, R2 |
| **Mode de calcul (différence TC − IC ou NPOC après acidification et dégazage)**<br/>`toc_measurement_mode` |  | acquisition | La différence TC − IC devient imprécise quand le carbone inorganique domine (eaux carbonatées, tampons bicarbonate) ; le NPOC évite cette soustraction mais perd les composés organiques volatils purgés avec le CO2, ce qui sous-estime le COT de solutions contenant des solvants ou des intermédiaires volatils. Le mode doit être donné pour interpréter un taux de minéralisation. | R2, R3 |
| **Étalonnage (hydrogénophtalate de potassium pour le carbone organique, carbonates pour le carbone inorganique ; plage, nombre de niveaux)**<br/>`calibration` |  | étalonnage | L'étalonnage se fait habituellement avec de l'hydrogénophtalate de potassium séché (solution mère à 1000 mg/L de carbone, ISO 8245) ; la plage doit encadrer les échantillons, car les analyseurs ne sont pas linéaires sur plusieurs décades. C'est le seul réglage attendu par le vocabulaire actuel, et il manquait dans la seule mesure v2. | R1, R2 |
| **Préparation (filtration 0,45 µm pour le COD, retrait du catalyseur, acidification, dilution, conservation)**<br/>`sample_preparation` |  | échantillon | Dans un essai photocatalytique, le catalyseur en suspension doit être retiré (filtration ou centrifugation) : des particules de carbone, de MOF ou de polymère comptées comme COT faussent la minéralisation. Le COD se définit sur un filtrat à 0,45 µm (ASTM D7573), et le filtre lui-même peut relarguer du carbone. La conservation (acidification, froid, délai) évite la biodégradation avant mesure. | R3, R1 |

### Recommandés (4)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Analyseur (fabricant, modèle)**<br/>`instrument_model` |  | instrument | Le modèle fixe le principe d'oxydation, la gamme et le volume injecté ; il suffit souvent à retrouver le mode de mesure quand l'article ne le décrit pas. Les valeurs basses (< 1 mg/L) sont particulièrement sensibles au blanc propre à l'appareil. | R1, R2 |
| **Blanc (eau ultrapure, filtre, réactifs) et sa valeur**<br/>`blank_reference` |  | étalonnage | À faible teneur, le blanc de l'eau de dilution, des filtres et du persulfate est du même ordre que le signal ; il doit être mesuré et soustrait. Un taux de minéralisation de 90 % sur une solution initiale à 5 mg/L de COT n'a de sens qu'avec un blanc nettement inférieur à 0,5 mg/L. | R1, R2 |
| **Volume injecté**<br/>`injection_volume` | µL | acquisition | Le volume injecté fixe la sensibilité et la gamme ; il change aussi la représentativité pour des échantillons contenant des particules. Il est rarement précisé. | R2 |
| **Nombre d'injections par échantillon et dispersion acceptée**<br/>`replicates` |  | acquisition | Les analyseurs moyennent plusieurs injections et rejettent les valeurs aberrantes selon un critère de dispersion ; le nombre d'injections et l'écart toléré conditionnent l'incertitude d'un taux de minéralisation, calculé comme différence de deux mesures. | R2 |

<details>
<summary>Ce que chaque source apporte (3)</summary>

- **R1** : Guide de dosage du COT : principes d'oxydation, carbone inorganique, étalonnage à l'hydrogénophtalate de potassium (solution mère de 2,125 g/L, soit 1000 mg/L de C). Édition de 1987 consultée (extrait) ; une édition plus récente et la norme européenne EN 1484 existent probablement : à vérifier.
- **R2** : Méthode de dosage du COT et du COD des eaux : modes d'oxydation, TC − IC et NPOC, étalonnage au KHP, blancs et contrôle qualité. Titre complet donné d'après la référence usuelle ; seule la révision 1.1 a été relevée sur la page consultée : à vérifier.
- **R3** : Combustion catalytique à haute température et détection infrarouge ; définit le COD sur filtrat à 0,45 µm et discute la perte des organiques purgeables en mode NPOC. Titre complet reconstitué : à vérifier.

</details>
