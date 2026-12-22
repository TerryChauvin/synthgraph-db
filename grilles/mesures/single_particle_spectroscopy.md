<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/single_particle_spectroscopy.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/single_particle_spectroscopy.md">Español</a></p>

# Spectroscopie de photoluminescence de particules uniques (corrélation de photons, spectroscopie annoncée)

`single_particle_spectroscopy` · [Retour aux grilles de mesure](README.md)

> Mesure la lumière émise par une seule particule à la fois.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 5 recommandés |
| **Sources** | 3, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Lubin G. et coll., Resolving the controversy in biexciton binding energy of cesium lead halide perovskite nanocrystals through heralded single-particle spectroscopy, ACS Nano (2021). | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acsnano.1c06624) | pas encore |
| R2 | Nair G., Zhao J., Bawendi M. G., Biexciton quantum yield of single semiconductor nanocrystals from photon statistics, Nano Letters 11 (2011) 1136–1140. | article fondateur | [DOI](https://doi.org/10.1021/nl104054t) | pas encore |
| R3 | Nirmal M., Dabbousi B. O., Bawendi M. G., Macklin J. J., Trautman J. K., Harris T. D., Brus L. E., Fluorescence intermittency in single cadmium selenide nanocrystals, Nature 383 (1996) 802–804. | article fondateur | [DOI](https://doi.org/10.1038/383802a0) | pas encore |

## Explication

Des nanocristaux très dilués dans une matrice sont observés un à un au microscope confocal ou inversé à grande ouverture numérique, sous excitation laser pulsée ; les photons émis sont comptés par des détecteurs de photons uniques datés en temps (photodiodes à avalanche, barrettes SPAD). La corrélation d'ordre deux des temps d'arrivée g(2)(τ), mesurée dans un montage de Hanbury Brown et Twiss, prouve qu'on observe un émetteur unique (dégroupement, g(2)(0) < 0,5) et donne le rapport des rendements du biexciton et de l'exciton ; la spectroscopie dite annoncée isole les cascades biexciton–exciton et en tire l'énergie de liaison du biexciton particule par particule. Les traces d'intensité révèlent le clignotement.

**Ce que la grille couvre.** Inclus : spectres, déclins et g(2) de nanocristaux, boîtes quantiques, centres colorés ou molécules isolés, à l'ambiante ou à froid ; traces de clignotement ; spectroscopie annoncée par barrette SPAD. Exclus : photoluminescence d'ensemble (grille PL), microscopie de fluorescence d'imagerie biologique, cathodoluminescence.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Énergie de liaison du biexciton** `biexciton_binding_energy` | meV | Différence entre l'énergie d'émission de l'exciton et celle du biexciton, lues sur les spectres des premiers et seconds photons des cascades isolées par spectroscopie annoncée (positive pour une interaction attractive). Hypothèses : une seule particule (critère de g(2) filtré), cascades biexciton–exciton correctement séparées des trions et des états d'ordre supérieur (⟨N⟩ faible). À donner par particule ou en moyenne avec dispersion et nombre de particules. | R1 |
| **Corrélation d'ordre deux à délai nul g(2)(0), filtrée ou non** `photon_antibunching_g2` |  | Aire du pic central de l'histogramme des délais entre photons divisée par l'aire moyenne des pics latéraux (excitation pulsée). Sous excitation faible, g(2)(0) approche le rapport des rendements quantiques du biexciton et de l'exciton (Nair et coll.) ; la version filtrée en temps écarte les multiexcitons et sert de critère de particule unique. | R2, R1 |
| **Énergie d'émission d'une particule** `PL_emission_peak` | eV | Maximum ajusté du spectre d'une particule ; reflète son degré de confinement (taille) et sert à corréler les autres grandeurs particule par particule. | R1 |
| **Largeur de raie d'une particule** `FWHM` | meV | Largeur de la lorentzienne ajustée ; élargissement homogène et diffusion spectrale pendant l'acquisition, sans élargissement inhomogène d'ensemble. Dépend de la température et de la durée d'acquisition. | R1 |
| **Durée de vie d'une particule (exciton, biexciton)** `PL_lifetime` | ns | Ajustement des histogrammes de délais photon–impulsion, après sélection éventuelle par intensité (états allumés) ou par ordre de photon dans la cascade. Résolution limitée par la réponse temporelle du montage. | R1 |
| **Trace d'intensité et clignotement** `PL_intensity` | coups/s | Intensité en fonction du temps par tranches (10 ms à 1 s) ; Nirmal et coll. ont montré que l'émission d'un nanocristal unique s'allume et s'éteint de façon intermittente, ce qu'une mesure d'ensemble ne voit pas. Les statistiques (fraction de temps allumé) dépendent de la largeur des tranches et du seuil choisi. | R3 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Longueur d'onde du laser d'excitation**<br/>`excitation_wavelength` | nm | acquisition | Elle fixe la section efficace d'absorption, donc la relation entre puissance et nombre moyen d'excitations, et l'énergie en excès déposée (échauffement, photo-ionisation). Toujours donnée dans les 4 mesures v2. | R1, R2 |
| **Fréquence de répétition du laser pulsé**<br/>`excitation_repetition_rate` | MHz | acquisition | L'intervalle entre impulsions (200 ns à 5 MHz) doit dépasser largement la durée de vie de l'exciton pour que chaque cascade soit attribuée à une impulsion ; il fixe aussi la fenêtre disponible pour le filtrage temporel et la normalisation du g(2) sur les pics latéraux. | R1, R2 |
| **Puissance d'excitation (moyenne, au plan de l'échantillon)**<br/>`laser_power` | µW | acquisition | À forte puissance, des états multiexcitoniques d'ordre supérieur apparaissent et la particule se dégrade vite ; Nair et coll. tirent le rendement du biexciton d'une mesure sous excitation faible justement pour éviter le blanchiment. La puissance seule ne se transpose pas d'un montage à l'autre : il faut aussi le nombre moyen d'excitations par impulsion. | R2, R1 |
| **Nombre moyen d'excitations absorbées par particule et par impulsion ⟨N⟩, et méthode d'estimation**<br/>`average_excitation_number` |  | acquisition | C'est la grandeur transférable entre laboratoires : g(2)(0) et la part des cascades dépendent de ⟨N⟩ par la statistique de Poisson. Lubin et coll. le maintiennent sous 0,4 pour limiter la dégradation et l'excitation d'états d'ordre supérieur, et décrivent son estimation en annexe. Rarement donné hors des articles spécialisés. | R1, R2 |
| **Détecteurs de photons uniques (photodiodes à avalanche, barrette SPAD, efficacité, gigue temporelle)**<br/>`detector` |  | instrument | L'efficacité de détection dépend de la longueur d'onde (deux fois moindre au pic de CsPbI3 qu'à celui de CsPbBr3 pour la barrette de Lubin et coll.), ce qui change la statistique accumulée par particule ; la gigue temporelle limite la résolution des déclins et du g(2) ; le temps mort et la diaphonie entre pixels créent de fausses coïncidences. | R1 |
| **Fenêtre temporelle de sélection des photons (par rapport à l'impulsion)**<br/>`time_gate` | ns | traitement des données | Le g(2)(0) filtré (photons arrivant de 1 à 30 ns après l'impulsion chez Lubin et coll.) écarte l'émission rapide des multiexcitons et sert de critère de particule unique ; la valeur obtenue dépend directement des bornes de la fenêtre. Donnée dans les 4 mesures v2. | R1 |
| **Critère retenu pour accepter une particule comme unique (seuil de g(2)(0) ou de g(2)(0) filtré)**<br/>`single_particle_criterion` |  | traitement des données | Deux particules voisines dans le spot simulent un biexciton ; le seuil choisi sur g(2)(0) filtré élimine ces agrégats, mais un seuil trop strict trie aussi les particules selon leur rendement de biexciton. Le critère conditionne donc la population décrite par les statistiques publiées. | R1, R2 |
| **Nombre de particules mesurées et retenues**<br/>`particles_counted` |  | acquisition | Les grandeurs varient fortement d'une particule à l'autre (énergie de liaison du biexciton de 10 ± 6 meV pour CsPbBr3, rendement du biexciton très dispersé chez Nair et coll.) : une moyenne n'a de sens qu'avec le nombre de particules et la dispersion. Le nom existe dans le vocabulaire pour les distributions de taille ; sa définition est à élargir. | R1, R2 |
| **Dilution et dépôt (matrice polymère, concentration, substrat, encapsulation)**<br/>`sample_preparation` |  | échantillon | La dilution doit laisser moins d'une particule par spot ; la matrice (PMMA à 3 % dans le toluène, déposé à la tournette sur lamelle chez Lubin et coll.) protège plus ou moins de l'oxygène et de l'humidité et modifie le clignotement et la stabilité. Donnée dans 2 mesures v2 (hors grille). | R1, R3 |
| **Température de mesure (ambiante ou cryogénique)**<br/>`measurement_temperature` | K | acquisition | À basse température, les raies d'une particule unique s'affinent de plusieurs ordres de grandeur et la structure fine apparaît ; à l'ambiante, l'élargissement par les phonons domine et seule une énergie moyenne par particule est accessible, d'où l'intérêt de la spectroscopie annoncée. Une énergie de liaison mesurée à 4 K et à 295 K ne se compare pas directement. | R1 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Montage (microscope, objectif, spectromètre, électronique de datation)**<br/>`instrument_model` |  | instrument | Ces montages sont construits au laboratoire : la combinaison microscope, filtres dichroïques, spectromètre et électronique (convertisseurs temps-numérique) fixe l'efficacité de collection, la résolution spectrale et la réponse temporelle (environ 180 ps de largeur à mi-hauteur dans le montage de Lubin et coll.). Sa description détaillée est la seule façon de reproduire la mesure. | R1 |
| **Objectif (grossissement, ouverture numérique, immersion)**<br/>`objective_numerical_aperture` |  | instrument | L'ouverture numérique fixe la fraction de photons collectés et la taille du spot d'excitation, donc le nombre moyen d'excitations par impulsion à puissance donnée et la durée d'acquisition nécessaire avant photodégradation. Les mesures de référence utilisent un objectif à immersion d'ouverture 1,3–1,4. | R1 |
| **Durée d'acquisition par particule**<br/>`exposure_time` | min | acquisition | La précision du g(2) et des spectres annoncés croît avec le nombre de paires détectées, donc avec la durée (5 min par particule chez Lubin et coll.), mais les particules peu stables se dégradent avant la fin ; les particules perdues biaisent l'échantillon vers les plus stables. | R1 |
| **Résolution spectrale (dispersion par pixel, largeur de fente)**<br/>`spectral_resolution` | nm | instrument | Environ 1,5 nm par pixel dans la barrette SPAD de Lubin et coll. : l'énergie de liaison du biexciton (quelques meV) est obtenue par ajustement de deux spectres, et sa précision dépend de la résolution et du nombre de photons. Donnée dans 2 mesures v2 (hors grille). | R1 |
| **Ajustement des spectres annoncés et normalisation du g(2) (forme de raie, aire des pics latéraux)**<br/>`fitting` |  | traitement des données | L'énergie de liaison est l'écart entre les maxima des spectres du biexciton et de l'exciton ajustés (lorentziennes chez Lubin et coll.) ; g(2)(0) se calcule en normalisant le pic central par les pics latéraux. Ces choix changent les valeurs à quelques meV et quelques centièmes près. Cité dans 2 mesures v2 (hors grille). | R1, R2 |

<details>
<summary>Ce que chaque source apporte (3)</summary>

- **R1** : Article du corpus (PMC8717625) qui décrit en détail le montage (microscope inversé, objectif ×100 1,3 NA, laser 470 nm à 5 MHz, barrette SPAD de 512 pixels, réponse d'environ 180 ps), le critère de g(2)(0) filtré (1–30 ns), ⟨N⟩ < 0,4, la préparation en PMMA et l'extraction de l'énergie de liaison. Seul le premier auteur a été relevé : liste à compléter. Aucun handbook de spectroscopie de particules uniques trouvé ; cet article et R2 servent de référence de méthode.
- **R2** : Relie l'amplitude du pic central de g(2) sous excitation faible au rapport des rendements du biexciton et de l'exciton ; montre la forte dispersion de ce rapport d'une particule à l'autre.
- **R3** : Découverte du clignotement des nanocristaux uniques sous excitation continue (temps caractéristique d'environ 0,5 s), invisible dans les mesures d'ensemble.

</details>
