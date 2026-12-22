<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/PL.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/PL.md">Español</a></p>

# Photoluminescence (spectres stationnaires, excitation, déclins résolus en temps, rendement quantique)

`PL` · [Retour aux grilles de mesure](README.md)

> Mesure la lumière réémise après excitation : couleur, durée de vie, rendement.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 13 recommandés |
| **Sources** | 8, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Lakowicz J. R., Principles of Fluorescence Spectroscopy, 3e édition, Springer, 2006. | livre de référence | [DOI](https://doi.org/10.1007/978-0-387-46312-4) | pas encore |
| R2 | Brouwer A. M., Standards for photoluminescence quantum yield measurements in solution (IUPAC Technical Report), Pure and Applied Chemistry 83 (2011) 2213–2228. | recommandation | [DOI](https://doi.org/10.1351/PAC-REP-10-09-31) | pas encore |
| R3 | Würth C., Grabolle M., Pauli J., Spieles M., Resch-Genger U., Relative and absolute determination of fluorescence quantum yields of transparent samples, Nature Protocols 8 (2013) 1535–1550. | revue | [DOI](https://doi.org/10.1038/nprot.2013.087) | pas encore |
| R4 | de Mello J. C., Wittmann H. F., Friend R. H., An improved experimental determination of external photoluminescence quantum efficiency, Advanced Materials 9 (1997) 230–232. | article fondateur | [DOI](https://doi.org/10.1002/adma.19970090308) | pas encore |
| R5 | Sillen A., Engelborghs Y., The correct use of « average » fluorescence parameters, Photochemistry and Photobiology 67 (1998) 475–486. | article sur l'effet d'un paramètre | [lien](https://lirias.kuleuven.be/54753) | pas encore |
| R6 | Nair G., Zhao J., Bawendi M. G., Biexciton quantum yield of single semiconductor nanocrystals from photon statistics, Nano Letters 11 (2011) 1136–1140. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nl104054t) | pas encore |
| R7 | Currie L. A., Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995), Pure and Applied Chemistry 67 (1995) 1699–1723. | recommandation | [DOI](https://doi.org/10.1351/pac199567101699) | pas encore |
| R8 | ICH Q2(R2), Validation of analytical procedures, International Council for Harmonisation, adoptée en 2023 (en vigueur dans l'Union européenne depuis le 14 juin 2024). | norme | [lien](https://www.ema.europa.eu/nl/ich-q2r2-validation-analytical-procedures-scientific-guideline) | pas encore |

## Explication

L'échantillon est excité par une lumière d'énergie supérieure à sa bande interdite ou à sa transition d'absorption ; on enregistre la lumière réémise en fonction de la longueur d'onde (spectre d'émission), de la longueur d'onde d'excitation à émission fixée (spectre d'excitation), ou du temps après une impulsion (déclin, durée de vie). Le rendement quantique est le rapport des photons émis aux photons absorbés, mesuré relativement à un étalon ou de façon absolue en sphère d'intégration. La photoluminescence sert à caractériser les émetteurs (nanocristaux, boîtes de carbone, luminophores dopés, pérovskites), les défauts et la recombinaison des porteurs, et à construire des sondes de détection par extinction ou exaltation de la fluorescence.

**Ce que la grille couvre.** Inclus : PL en solution, en film et sur poudre, PLE, déclins par comptage de photons uniques corrélé en temps (TCSPC) ou caméra à balayage de fente, rendement quantique relatif et absolu, PL en température, essais de détection fondés sur la fluorescence (la mesure de PL et son étalonnage). Exclus : spectroscopie de particules uniques (grille single_particle_spectroscopy), électroluminescence et essais de dispositifs (device_test), absorption transitoire, Raman.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Maximum d'émission** `PL_emission_peak` | nm | Lecture du maximum du spectre corrigé à une excitation donnée. Hypothèses : spectre corrigé de la réponse de l'appareil, pas d'effet de filtre interne (absorbance faible), excitation précisée pour les émetteurs dont l'émission dépend de l'excitation. | R1, R3 |
| **Maximum du spectre d'excitation** `PL_excitation_peak` | nm | Intensité à émission fixée en fonction de la longueur d'onde d'excitation, corrigée de l'intensité de la lampe ; elle doit ressembler au spectre d'absorption si un seul émetteur est en jeu. | R1 |
| **Intensité de photoluminescence (absolue ou relative)** `PL_intensity` | unité arbitraire ou relative | Intensité au maximum ou intégrée ; ne se compare qu'à appareil, fentes, excitation, concentration et géométrie égaux. Une hausse ou une baisse d'intensité entre échantillons n'est pas un rendement quantique. | R1, R3 |
| **Largeur à mi-hauteur de l'émission** `FWHM` | nm ou meV | Lue sur le spectre corrigé ; élargie par la fente d'émission et, pour un ensemble, par la polydispersité (élargissement inhomogène). La conversion nm → meV dépend de la longueur d'onde. | R1 |
| **Rendement quantique de photoluminescence** `quantum_yield` | % | Relatif : Φ = Φref·(F/Fref)·(Aref/A)·(n²/nref²), avec F l'émission intégrée corrigée, A l'absorbance à l'excitation (faible), n l'indice du solvant. Absolu (sphère d'intégration) : photons émis divisés par photons absorbés, tirés de trois mesures (sphère vide, échantillon hors faisceau, échantillon dans le faisceau) selon de Mello et coll. Hypothèses : étalon fiable (Brouwer), spectres corrigés, réabsorption négligeable. | R2, R3, R4 |
| **Durée de vie de photoluminescence** `PL_lifetime` | ns | Ajustement du déclin (après reconvolution avec la réponse instrumentale) par une somme d'exponentielles I(t) = Σai·exp(−t/τi) ; rapporter chaque τi avec son amplitude et la définition de la moyenne (amplitude ou intensité). Hypothèse : régime de faible excitation, sans empilement ni repliement. | R5, R1 |
| **Constantes de désexcitation radiative et non radiative** `recombination_rate` | s−1 | kr = Φ/τ et knr = (1 − Φ)/τ, en supposant un seul état émetteur ; pour un déclin multiexponentiel, la durée de vie moyenne pondérée par les amplitudes est celle qui convient selon Sillen et Engelborghs. Dérivée de deux mesures : ses hypothèses s'additionnent. | R5, R1 |
| **Extinction de la fluorescence par un analyte (F/F0, constante de Stern-Volmer)** `fluorescence_quenching` | L/mol | F0/F = 1 + KSV[Q] dans le cas d'une extinction dynamique ou statique simple ; comparer F0/F et τ0/τ distingue extinction dynamique (les deux varient) et statique (la durée de vie ne change pas). Un effet de filtre interne de l'analyte (absorption à l'excitation ou à l'émission) imite une extinction et doit être corrigé. | R1 |
| **Limite de détection d'une sonde fluorescente** `limit_of_detection` | mol/L | 3σ/S ou 3,3σ/S, avec σ l'écart-type du blanc (nombre de répétitions donné) ou des résidus et S la pente dans le domaine linéaire (Currie ; ICH Q2(R2)). | R7, R8 |
| **Limite de quantification** `limit_of_quantification` | mol/L | 10σ/S ou rapport signal sur bruit de 10 ; mêmes hypothèses que la limite de détection. | R8, R7 |
| **Domaine linéaire de la réponse** `linear_range` | mol/L | Plage où F0/F (ou F) varie linéairement avec la concentration ; à justifier par les résidus, et à borner par les concentrations réellement mesurées. | R8 |
| **Sensibilité (pente de l'étalonnage)** `analytical_sensitivity` | L/mol | Pente de la réponse en fonction de la concentration dans le domaine linéaire. | R8, R7 |
| **Taux de recouvrement en échantillon réel** `analytical_recovery` | % | Concentration trouvée sur concentration ajoutée dans une matrice dopée (eau, sérum, forme galénique), avec le nombre de répétitions et l'écart-type relatif. | R8 |
| **Tolérance aux espèces interférentes** `interference_tolerance` | rapport molaire | Concentration maximale d'une espèce coexistante qui change le signal de moins d'un seuil donné par l'auteur ; le seuil doit être précisé. | R8 |
| **Coordonnées chromatiques CIE, température de couleur** `emission_color_metrics` |  | Calculées à partir du spectre d'émission corrigé et des fonctions colorimétriques CIE 1931 ; un spectre non corrigé ou tronqué donne des coordonnées fausses. Norme CIE non consultée dans ce lot (à compléter). | R3 |
| **Stabilité de l'émission (photostabilité, stockage, cycles)** `retention_stability` | % | Intensité (ou rendement) après irradiation, stockage ou cycles rapportée à la valeur initiale, à appareil et réglages identiques ; préciser la dose ou la durée. | R1 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Longueur d'onde d'excitation**<br/>`excitation_wavelength` | nm | acquisition | Pour les boîtes de carbone et beaucoup d'émetteurs hétérogènes, le maximum d'émission dépend de la longueur d'onde d'excitation ; pour les luminophores dopés, l'excitation choisit le centre excité ; le rendement quantique se rapporte à une excitation donnée. Sans elle, ni le spectre ni le rendement ne se reproduisent. Elle est donnée dans 45 mesures v2 sur 67. | R1, R3 |
| **Correction spectrale de l'émission (et de l'excitation) pour la réponse de l'appareil**<br/>`emission_correction` |  | étalonnage | Un spectre non corrigé est déformé par la réponse du monochromateur et du détecteur : maximum déplacé, émission rouge sous-estimée. Le calcul d'un rendement quantique relatif suppose des spectres corrigés de l'échantillon et de l'étalon ; Würth et coll. et le rapport IUPAC de Brouwer placent cette correction parmi les premières sources d'erreur. Elle n'est presque jamais mentionnée. | R3, R2, R1 |
| **Forme de l'échantillon (solution, dispersion, film, poudre) et préparation**<br/>`sample_preparation` |  | échantillon | La même substance émet différemment en solution diluée, en film ou en poudre (agrégation, extinction par concentration, réabsorption, diffusion). Pour un solide, la mesure se fait en face avant et le rendement relatif à un étalon en solution n'a pas de sens : il faut une sphère d'intégration. La forme est donnée dans 12 mesures v2 (hors grille). | R3, R4 |
| **Concentration ou absorbance de l'échantillon à la longueur d'onde d'excitation**<br/>`concentration`<br/>*seulement si : échantillon en solution ou en dispersion* | mg/mL ou absorbance | échantillon | Au-delà d'une absorbance d'environ 0,1 en cuve de 1 cm, l'effet de filtre interne (absorption de l'excitation à l'entrée, réabsorption de l'émission) rend l'intensité non proportionnelle à la concentration et déplace le maximum vers le rouge. Les protocoles de rendement relatif demandent des solutions diluées d'absorbances comparables pour l'échantillon et l'étalon. Donnée dans 10 mesures v2 (hors grille). | R3, R2, R1 |
| **Solvant ou milieu (avec indice de réfraction si rendement relatif)**<br/>`dispersant`<br/>*seulement si : échantillon en solution ou en dispersion* |  | échantillon | Le solvant change la position (solvatochromie), l'intensité et la durée de vie ; dans le calcul du rendement relatif, le rapport des carrés des indices de réfraction de l'échantillon et de l'étalon intervient directement (facteur (1,50/1,33)² ≈ 1,26 entre le toluène et l'eau). Souvent implicite. | R3, R2 |
| **Méthode du rendement quantique (relative à un étalon ou absolue en sphère d'intégration)**<br/>`quantum_yield_method`<br/>*seulement si : rendement quantique rapporté* |  | étalonnage | La méthode relative compare l'émission intégrée de l'échantillon et d'un étalon de rendement connu, à absorbance et excitation données ; la méthode absolue (de Mello et coll.) compte en sphère les photons d'excitation absorbés et les photons émis et convient aux solides, aux films et aux échantillons diffusants. Würth et coll. estiment qu'une incertitude de 5 à 10 % est accessible avec un protocole soigné ; sans protocole, l'écart peut être bien plus grand. Méthode donnée dans 4 mesures v2 (hors grille). | R3, R4, R2 |
| **Étalon de rendement quantique (nature, solvant, valeur de rendement retenue)**<br/>`quantum_yield_standard`<br/>*seulement si : rendement quantique rapporté* |  | étalonnage | Le rendement relatif est proportionnel au rendement attribué à l'étalon ; le rapport IUPAC de Brouwer ne retient que trois étalons bien établis et signale que beaucoup d'étalons courants ont des valeurs incertaines (sulfate de quinine selon l'acide, rhodamine 6G, fluorescéine selon le pH). L'étalon doit absorber et émettre dans la même région que l'échantillon. Essentiel quand la méthode relative est utilisée. | R2, R3 |
| **Technique de mesure des déclins (TCSPC, caméra à balayage de fente, déclin par lampe pulsée)**<br/>`lifetime_technique`<br/>*seulement si : durée de vie de luminescence mesurée* |  | instrument | La résolution temporelle et la fenêtre accessible dépendent de la technique : le TCSPC résout des déclins de quelques dizaines de ps à quelques µs, une lampe flash pulsée sert aux durées de vie de la ms des lanthanides. Une durée de vie proche de la réponse de l'appareil n'est fiable qu'après déconvolution. Rarement précisé hors des articles de spectroscopie. | R1 |
| **Longueur d'onde (ou bande) d'émission suivie pour le déclin**<br/>`detection_wavelength`<br/>*seulement si : spectre d'excitation ou durée de vie mesuré* | nm | acquisition | Dans un ensemble polydisperse ou un matériau à plusieurs centres émetteurs, la durée de vie varie le long de la bande d'émission ; un déclin mesuré au maximum, sur le flanc rouge ou intégré sur toute l'émission ne donne pas la même valeur. Souvent omise. | R1 |
| **Ajustement des déclins (nombre d'exponentielles, domaine, χ², définition de la durée de vie moyenne)**<br/>`fitting`<br/>*seulement si : durée de vie ou déconvolution de spectre rapportée* |  | traitement des données | La plupart des matériaux donnent des déclins multiexponentiels ; la durée de vie « moyenne » peut être pondérée par les amplitudes (Σaiτi/Σai) ou par les intensités (Σaiτi²/Σaiτi), qui diffèrent souvent d'un facteur 2 ou plus. Sillen et Engelborghs montrent laquelle utiliser selon le calcul visé (constante radiative, extinction). Une durée de vie moyenne sans sa définition n'est pas comparable. | R5, R1 |

### Recommandés (13)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Spectrofluorimètre ou montage (fabricant, modèle, détecteur, monochromateurs)**<br/>`instrument_model` |  | instrument | La réponse spectrale du détecteur et des réseaux varie fortement, surtout au-delà de 700 nm où beaucoup de photomultiplicateurs perdent leur sensibilité ; sans correction, la forme et le maximum d'une émission rouge ou proche infrarouge changent d'un appareil à l'autre. Lakowicz consacre un chapitre à l'instrumentation et à ces corrections. Le modèle est souvent donné, le détecteur rarement. | R1, R3 |
| **Source d'excitation (lampe Xe, laser continu ou pulsé, LED) et filtres**<br/>`excitation_source` |  | instrument | Une lampe Xe filtrée par un monochromateur et un laser n'excitent pas avec la même densité de puissance : sous laser, les nanocristaux et les pérovskites peuvent passer en régime multiexcitonique ou subir une photo-activation ou une photo-dégradation. Les filtres de coupure évitent que l'ordre deux du réseau ou la diffusion du laser ne soient pris pour une émission. Cité dans 5 mesures v2 (hors grille). | R1 |
| **Puissance ou densité de puissance (fluence par impulsion) d'excitation**<br/>`laser_power` | mW/cm² ou µJ/cm² | acquisition | L'intensité, la forme et la dynamique de l'émission dépendent de la densité d'excitation dès que plusieurs porteurs coexistent (recombinaison Auger, recombinaison bimoléculaire, saturation des défauts) ; un déclin mesuré à forte fluence est plus rapide qu'à faible fluence. Essentiel sous excitation laser pulsée ; rarement donné. | R1, R6 |
| **Plage d'émission (ou d'excitation) enregistrée**<br/>`wavelength_range` | nm | acquisition | Le rendement quantique et les coordonnées chromatiques s'intègrent sur toute l'émission ; un spectre coupé tôt (filtre, limite du détecteur) sous-estime l'émission large ou les queues de défauts. Donnée dans 7 mesures v2 sur 67 seulement. | R2, R3 |
| **Largeurs de fente d'excitation et d'émission (bandes passantes)**<br/>`spectral_resolution` | nm | acquisition | Les fentes fixent à la fois l'intensité mesurée et la largeur apparente des raies : comparer des intensités entre échantillons n'a de sens qu'à fentes égales, et la largeur à mi-hauteur d'une raie fine (lanthanides, pérovskites) est élargie par une fente large. Rarement donné. | R1 |
| **Dégazage ou atmosphère (O2 retiré, argon, air)**<br/>`atmosphere` |  | échantillon | L'oxygène dissous éteint les états triplets et les émissions de longue durée de vie (phosphorescence, complexes métalliques, certains défauts) : rendement et durée de vie peuvent changer d'un ordre de grandeur entre une solution aérée et dégazée. Lakowicz traite l'oxygène comme extincteur collisionnel type. | R1 |
| **Température de mesure**<br/>`measurement_temperature` | K | acquisition | L'extinction thermique réduit le rendement et la durée de vie quand la température monte, et les raies se rétrécissent à basse température ; les luminophores et les pérovskites y sont particulièrement sensibles. Sans indication, l'ambiante est supposée ; donnée dans 14 mesures v2 sur 67. | R1 |
| **Fréquence de répétition des impulsions d'excitation**<br/>`excitation_repetition_rate` | MHz | acquisition | L'intervalle entre impulsions doit dépasser plusieurs fois la durée de vie la plus longue, sinon l'émission résiduelle s'accumule et la composante lente est mal mesurée (repliement du déclin). En TCSPC, le taux de comptage doit rester faible devant la fréquence de répétition pour éviter l'effet d'empilement qui raccourcit les déclins. | R1 |
| **Réponse instrumentale (largeur, mode de mesure) et déconvolution**<br/>`instrument_response_function` | ps | étalonnage | La réponse instrumentale, mesurée sur une solution diffusante, se convolue avec le déclin ; sans reconvolution, une composante courte de durée comparable à la réponse est surestimée. Elle conditionne la plus petite durée de vie publiable. | R1 |
| **pH du milieu (sondes et essais de détection)**<br/>`solution_ph` |  | échantillon | La protonation des groupes de surface des boîtes de carbone et des colorants modifie l'intensité et la position de l'émission, et la complexation d'un ion analysé dépend du pH ; une sonde étalonnée à un pH ne s'applique pas à un autre. Cité dans 3 mesures v2 (hors grille). | R1 |
| **Temps d'incubation entre ajout de l'analyte et mesure**<br/>`contact_time` | min | acquisition | L'extinction ou l'exaltation par un analyte peut demander plusieurs minutes pour s'établir (diffusion, complexation, agrégation) ; une droite d'étalonnage mesurée à un autre délai ne s'applique pas. Cité dans 3 mesures v2 (hors grille). | R1 |
| **Concentrations d'analyte testées pour l'étalonnage**<br/>`concentration_range` | mol/L | étalonnage | La plage testée borne le domaine linéaire et la limite de détection annoncés : une limite de détection extrapolée bien en dessous de la plus petite concentration mesurée n'est pas démontrée. Citée dans 8 mesures v2 (hors grille). | R7, R8 |
| **Nombre de répétitions (blancs et étalons)**<br/>`replicates` |  | étalonnage | Une limite de détection en 3σ/S demande l'écart-type du blanc ou des résidus sur un nombre de mesures déclaré ; sans lui, la valeur peut être arbitrairement basse. Currie souligne le rôle central du blanc. | R7, R8 |

<details>
<summary>Ce que chaque source apporte (8)</summary>

- **R1** : Ouvrage de référence : instrumentation, correction des spectres, effets de solvant, durées de vie (TCSPC, déconvolution), extinction (Stern-Volmer, oxygène), rendement quantique. Sert de fond pour toute la grille.
- **R2** : Rapport technique IUPAC : sources d'erreur des mesures de rendement, exigences pour un étalon, trois étalons bien établis, six vérifiés, et nombreux étalons d'usage dont la valeur est incertaine.
- **R3** : Protocole détaillé des mesures relative (spectrofluorimètre) et absolue (sphère étalonnée), sources d'incertitude, huit étalons candidats de 350 à 950 nm ; incertitude de 5 à 10 % accessible.
- **R4** : Méthode de la sphère d'intégration à détection résolue spectralement, adaptée aux films minces, aux faibles déplacements de Stokes et aux échantillons diffusants.
- **R5** : Distingue les durées de vie moyennes pondérées par les intensités et par les amplitudes, et indique laquelle employer pour l'extinction, le transfert d'énergie et la constante radiative.
- **R6** : Montre que l'émission des multiexcitons des nanocristaux a un rendement propre (biexciton), d'où la dépendance des mesures à la densité d'excitation.
- **R7** : Définitions IUPAC des limites de détection et de quantification et du rôle du blanc.
- **R8** : Validation d'une méthode d'analyse : linéarité, domaine, exactitude (recouvrement), fidélité, spécificité, limites de détection et de quantification.

</details>
