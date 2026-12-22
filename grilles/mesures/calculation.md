<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/calculation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/calculation.md">Español</a></p>

# Calcul et simulation : théorie de la fonctionnelle de la densité (DFT), dynamique moléculaire, simulations optiques

`calculation` · [Retour aux grilles de mesure](README.md)

> Prédit une propriété à partir d'un modèle atomique (DFT, dynamique moléculaire, optique).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 5 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Lejaeghere K. et al., Reproducibility in density functional theory calculations of solids, Science 351 (2016) aad3000. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1126/science.aad3000) | pas encore |
| R2 | Bosoni E. et al., How to verify the precision of density-functional-theory implementations via reproducible and universal workflows, Nature Reviews Physics 6 (2024) 45–58. | revue | [DOI](https://doi.org/10.1038/s42254-023-00655-3) | pas encore |
| R3 | Monkhorst H. J., Pack J. D., Special points for Brillouin-zone integrations, Physical Review B 13 (1976) 5188–5192. | article fondateur | [DOI](https://doi.org/10.1103/PhysRevB.13.5188) | pas encore |
| R4 | Dudarev S. L., Botton G. A., Savrasov S. Y., Humphreys C. J., Sutton A. P., Electron-energy-loss spectra and the structural stability of nickel oxide: An LSDA+U study, Physical Review B 57 (1998) 1505–1509. | article fondateur | [DOI](https://doi.org/10.1103/PhysRevB.57.1505) | pas encore |
| R5 | Grimme S., Antony J., Ehrlich S., Krieg H., A consistent and accurate ab initio parametrization of density functional dispersion correction (DFT-D) for the 94 elements H-Pu, Journal of Chemical Physics 132 (2010) 154104. | article fondateur | [DOI](https://doi.org/10.1063/1.3382344) | pas encore |

## Explication

Une voie de type calcul prédit des propriétés (structure relaxée, énergies d'adsorption, de formation ou de réaction, barrières, structure de bandes, densité d'états, spectres) à partir d'un modèle atomistique. En DFT, le résultat dépend de la fonctionnelle d'échange-corrélation et de ses corrections (dispersion, U de Hubbard, hybride), de la représentation des électrons (ondes planes et pseudopotentiels, PAW, bases localisées, tous électrons), des paramètres numériques (énergie de coupure, maillage de points k, critères de convergence) et du modèle structural (supercellule, surface, vide). Lejaeghere et al. et Bosoni et al. ont montré que, réglages déclarés et convergés, les codes modernes concordent à la précision expérimentale ; sans eux, un calcul ne se refait pas.

**Ce que la grille couvre.** Inclus : DFT périodique et moléculaire, DFT+U, hybrides, calculs de phonons et de spectres, dynamique moléculaire ab initio et classique, Monte-Carlo, simulations optiques (FDTD, matrices de transfert) et ajustements de modèles physiques quand ils constituent une voie de calcul. Exclus : les ajustements de données expérimentales par un modèle (kinetics_fit, isothermes), qui restent des traitements de mesure de la technique concernée ; l'apprentissage automatique sur bases de données hors corpus.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Valeur calculée (énergie, longueur de liaison, moment, propriété optique), à préciser par suffixe** `calculated_value` |  | Valeur tirée de l'énergie totale ou de la structure électronique convergées, avec la fonctionnelle et les références déclarées. | R2, R1 |
| **Énergie d'adsorption calculée** `calculated_value_adsorption_energy` | eV | Eads = E(surface + adsorbat) − E(surface) − E(adsorbat de référence) ; signe et référence à déclarer, dispersion incluse ou non. | R5 |
| **Bande interdite calculée** `calculated_value_band_gap` | eV | Écart entre le haut de la bande de valence et le bas de la bande de conduction sur la structure de bandes ou la densité d'états ; dépend fortement de la fonctionnelle (GGA, +U, hybride). | R4 |
| **Énergie de formation (composé, défaut, lacune)** `calculated_value_formation_energy` | eV | Différence entre l'énergie du système et celles des références (éléments, potentiels chimiques), corrigée de la charge pour les défauts chargés. | R2 |
| **Barrière d'activation calculée** `calculated_value_reaction_barrier` | eV | Différence d'énergie entre l'état de transition (NEB, dimère) et l'état initial. | R2 |

## Réglages

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Code de calcul et version (VASP, Quantum ESPRESSO, CASTEP, Gaussian, CP2K, LAMMPS, Lumerical…)**<br/>`software` |  | instrument | Les codes diffèrent par leurs potentiels, leurs bases et leurs réglages par défaut ; Lejaeghere et al. montrent que la concordance entre codes dépend des potentiels utilisés. La version compte quand les valeurs par défaut changent. Absent dans 9 calculs v2 sur 15. | R1, R2 |
| **Fonctionnelle d'échange-corrélation (LDA, PBE, PBEsol, SCAN, HSE06, B3LYP) ou champ de force**<br/>`functional_or_model` |  | acquisition | La fonctionnelle fixe la qualité de la prédiction : une GGA sous-estime la bande interdite, souvent de plusieurs dixièmes d'eV à plus de 1 eV, alors qu'une hybride la corrige en partie ; les énergies d'adsorption et les paramètres de maille en dépendent aussi. Citée dans les 15 calculs v2. | R1 |
| **Traitement des électrons de cœur (pseudopotentiels : bibliothèque, électrons de valence ; PAW ; tous électrons)**<br/>`pseudopotential`<br/>*seulement si : calcul DFT à pseudopotentiels* |  | instrument | Le choix du pseudopotentiel est un réglage de premier ordre : les anciens jeux de pseudopotentiels s'écartent des calculs tous électrons bien plus que les codes récents entre eux (Lejaeghere et al.). Le nombre d'électrons de valence (semi-cœur des métaux de transition) change aussi les énergies. | R1, R2 |
| **Base (ondes planes : énergie de coupure ; base localisée : nom de la base) et test de convergence**<br/>`basis_or_cutoff` | eV | acquisition | Une énergie de coupure insuffisante donne des énergies et des contraintes non convergées, surtout pour les relaxations de maille (contrainte de Pulay) ; la valeur seule ne suffit pas, il faut dire qu'elle a été convergée. Absente dans 11 calculs v2 sur 15. | R2, R1 |
| **Échantillonnage de la zone de Brillouin (maillage Monkhorst-Pack ou centré Γ, densité de points k)**<br/>`kpoint_mesh`<br/>*seulement si : calcul périodique* |  | acquisition | L'intégration sur la zone de Brillouin par les points spéciaux de Monkhorst et Pack converge avec la densité du maillage ; un maillage trop grossier donne des erreurs d'énergie supérieures aux différences étudiées, en particulier pour les métaux. Le maillage doit être donné pour chaque cellule (massif, surface). | R3, R2 |
| **Critères de convergence (énergie électronique, forces résiduelles, contraintes)**<br/>`convergence_criteria` | eV/Å | acquisition | Une structure relaxée jusqu'à 0,05 eV/Å et une autre jusqu'à 0,01 eV/Å ne donnent pas les mêmes géométries de surface ni les mêmes énergies d'adsorption à 0,05 eV près ; les critères sont indispensables à la reproduction. | R2 |
| **Polarisation de spin et ordre magnétique initial (ferro, antiferro), couplage spin-orbite**<br/>`spin_treatment` |  | acquisition | Pour les composés de métaux de transition, l'ordre magnétique et la polarisation de spin changent la structure électronique et les énergies ; le couplage spin-orbite est indispensable pour les éléments lourds (pérovskites au plomb, tellurures). | R4 |
| **DFT+U : formulation (Dudarev, Liechtenstein), valeurs de U (et J) par élément et orbitale, origine des valeurs**<br/>`hubbard_u`<br/>*seulement si : calcul DFT+U* | eV | acquisition | La valeur de U modifie la bande interdite, les moments et les énergies de réaction des oxydes de métaux de transition ; elle est souvent choisie pour reproduire une donnée expérimentale. Sans la formulation et la valeur, le calcul ne se refait pas et ses énergies ne se comparent pas à d'autres. | R4 |
| **Correction de dispersion (DFT-D2, D3, D3(BJ), TS, vdW-DF)**<br/>`dispersion_correction` |  | acquisition | Les fonctionnelles semi-locales ne décrivent pas les interactions de van der Waals ; pour l'adsorption de molécules, les solides lamellaires et les MOF, la correction de dispersion change les énergies d'adsorption de plusieurs dixièmes d'eV (Grimme et al.). | R5 |
| **Modèle structural : cellule ou supercellule, source de la structure initiale, surface (plan, épaisseur, couches fixées), épaisseur du vide, défauts, taux de dopage**<br/>`structural_model` |  | échantillon | La taille de supercellule fixe la concentration de défauts et les interactions entre images périodiques ; l'épaisseur de la couche et du vide conditionne l'énergie de surface et d'adsorption. Un dopage de 3 % expérimental est souvent modélisé à 12,5 % faute de grande cellule : la différence doit être dite. | R2 |
| **États de référence des énergies (molécules en phase gaz, phase massique, potentiels chimiques) et corrections d'énergie libre**<br/>`reference_states` |  | traitement des données | Une énergie d'adsorption ou de formation est une différence d'énergies : changer la référence (O2 calculé ou corrigé, H2O, métal massif) déplace toutes les valeurs. Les énergies de formation se reproduisent seulement si les références sont explicites (Bosoni et al. discutent leur réutilisation). | R2 |
| **Dynamique moléculaire : ensemble, thermostat et barostat, pas de temps, durée d'équilibration et de production, champ de force**<br/>`md_protocol`<br/>*seulement si : dynamique moléculaire* | fs ; ps | acquisition | Les propriétés moyennes (diffusion, structure) ne convergent qu'avec une durée suffisante ; un pas de temps trop long fait dériver l'énergie. Ces réglages remplacent, pour la dynamique, la base et les points k. | R2 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Occupation électronique (méthode d'élargissement : Gaussienne, Methfessel-Paxton, Marzari-Vanderbilt, tétraèdres ; largeur)**<br/>`smearing` | eV | acquisition | Pour les métaux, l'élargissement accélère la convergence en points k mais introduit une erreur d'entropie électronique ; une largeur trop grande fausse les énergies et les forces. | R2 |
| **Relaxation : positions seules ou positions et maille, contraintes, algorithme ; états de transition (NEB, nombre d'images)**<br/>`relaxation_scheme` |  | acquisition | Une maille fixée à la valeur expérimentale et une maille relaxée avec la fonctionnelle donnent des énergies différentes ; la méthode de recherche de l'état de transition conditionne la barrière. | R2 |
| **Solvatation et électrolyte (implicite, explicite) et correction de potentiel (électrode à hydrogène calculée)**<br/>`solvation_model` |  | acquisition | Les énergies d'intermédiaires en électrocatalyse dépendent de la solvatation et de la référence de potentiel ; les corrections d'énergie libre (point zéro, entropie) doivent être données. | R2 |
| **Simulation optique : constantes optiques d'entrée (n, k, sources), méthode (FDTD, matrices de transfert), maillage, conditions aux limites**<br/>`input_optical_constants` |  | acquisition | Le résultat d'une simulation optique dépend entièrement des constantes optiques d'entrée, souvent prises dans la littérature pour un matériau voisin ; leur source doit être citée. Vu hors grille dans 1 calcul v2. | R2 |
| **Mise à disposition des entrées et sorties (structures, fichiers d'entrée, dépôt de données)**<br/>`data_availability` |  | traitement des données | Bosoni et al. défendent des flux de travail reproductibles où les entrées sont publiées ; un fichier de structure et un fichier d'entrée déposés suffisent à refaire le calcul. | R2 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Compare 15 codes DFT et 40 jeux de potentiels ou de bases sur les équations d'état PBE de 71 cristaux élémentaires : les codes récents concordent à la précision expérimentale, les anciens pseudopotentiels non ; le choix du potentiel est un réglage de premier ordre.
- **R2** : Recommandation d'experts : 960 équations d'état de référence (Z = 1 à 96) calculées par deux codes tous électrons, protocoles de vérification et flux de travail reproductibles (AiiDA) ; fixe ce qu'il faut déclarer pour qu'un calcul se refasse.
- **R3** : Grilles de points k de Monkhorst-Pack pour l'intégration sur la zone de Brillouin, utilisées par la plupart des codes à ondes planes.
- **R4** : Formulation simplifiée de DFT+U (U effectif = U − J) qui corrige la localisation des électrons d sur NiO ; la valeur de U change bande interdite, moments et énergies.
- **R5** : Correction de dispersion DFT-D3 : coefficients et rayons de coupure par paire d'atomes ; réduit de 15 à 40 % l'erreur sur les interactions non covalentes ; indispensable pour l'adsorption et les solides lamellaires.

</details>
