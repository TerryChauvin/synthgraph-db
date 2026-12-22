<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/NMR.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/NMR.md">Español</a></p>

# Résonance magnétique nucléaire en solution et à l'état solide (MAS, relaxation, diffusion)

`NMR` · [Retour aux grilles de mesure](README.md)

> Décrit l'environnement de noyaux comme 1H, 13C ou 29Si, en solution ou dans un solide.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 9 essentiels, 7 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Harris R. K., Becker E. D., Cabral de Menezes S., Goodfellow R., Granger P., NMR nomenclature. Nuclear spin properties and conventions for chemical shifts (IUPAC Recommendations 2001), Pure and Applied Chemistry 73 (2001) 1795–1818. | recommandation | [lien](https://publications.iupac.org/ci/2002/2403/pac_harris.html) | pas encore |
| R2 | Harris R. K. et coll., Further conventions for NMR shielding and chemical shifts (IUPAC Recommendations 2008), Pure and Applied Chemistry 80 (2008) 59. | recommandation | [lien](https://publications.iupac.org/pac/80/1/0059/index.html) | pas encore |
| R3 | Duer M. J., Introduction to Solid-State NMR Spectroscopy, Blackwell, Oxford, 2004. | livre de référence | [lien](https://search.worldcat.org/oclc/53178681) | pas encore |
| R4 | Morcombe C. R., Zilm K. W., Chemical shift referencing in MAS solid state NMR, Journal of Magnetic Resonance 162 (2003) 479–486. | article sur l'effet d'un paramètre | [lien](https://scholarhub.vn/publication/Chemical-shift-referencing-in-MAS-solid-state-NMR/848bd873-ffd5-4bfd-99c4-aa39cdafd844) | pas encore |
| R5 | Bharti S. K., Roy R., Quantitative 1H NMR spectroscopy, TrAC Trends in Analytical Chemistry 35 (2012) 5–26. | revue | sans lien | pas encore |
| R6 | Price W. S., Pulsed-field gradient nuclear magnetic resonance as a tool for studying translational diffusion: Part 1. Basic theory, Concepts in Magnetic Resonance 9 (1997) 299–336 ; Part 2. Experimental aspects, Concepts in Magnetic Resonance 10 (1998) 197–237. | revue | [DOI](https://doi.org/10.1002/(sici)1099-0534(1997)9:5<299::aid-cmr2>3.0.co;2-u) | pas encore |

## Explication

Les noyaux de spin non nul (1H, 13C, 29Si, 27Al, 31P, 7Li, 19F…) placés dans un champ magnétique intense absorbent une radiofréquence à leur fréquence de Larmor, modulée par leur environnement électronique (déplacement chimique) et leurs couplages. En solution, les interactions anisotropes sont moyennées par le mouvement et les raies sont fines ; dans les solides, la rotation à l'angle magique (MAS) et des séquences de découplage ou de polarisation croisée sont nécessaires. La RMN identifie et quantifie les environnements (ligands d'un MOF après digestion, sites Qn d'une silice, Al tétra- et octaédrique d'une zéolithe), et mesure dynamique et transport (relaxation, diffusion par gradients pulsés).

**Ce que la grille couvre.** Inclus : RMN liquide 1D et 2D, RMN quantitative (qNMR) avec étalon interne, RMN du solide MAS (impulsion directe, polarisation croisée, noyaux quadripolaires), relaxométrie, RMN à gradients de champ pulsés (PFG) pour la diffusion, RMN en température. Exclus : RPE (grille EPR), IRM, relaxométrie de pores à bas champ si elle sert de porosimétrie (à traiter comme variante).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Signal RMN (déplacement chimique, intégrale, largeur)** `nmr_signal` | ppm | Déplacement δ = (ν − νref)/νref × 10⁶ par rapport à la référence déclarée (échelle unifiée IUPAC) ; l'intégrale relative mesure la proportion de noyaux si l'acquisition est quantitative (impulsion directe, délai ≥ 5 T1, pas d'effet Overhauser). Pour les noyaux quadripolaires, la position du maximum n'est pas le déplacement isotrope. | R1, R5, R3 |
| **Coefficient de diffusion (PFG ou relaxation)** `diffusion_coefficient` | m²/s | Ajustement de l'atténuation de l'écho par ln(I/I0) = −γ²g²δ²(Δ − δ/3)D (Stejskal–Tanner), en supposant une diffusion libre et isotrope pendant Δ ; dans un solide ou un milieu poreux, D dépend de Δ. Gradients étalonnés et température contrôlée. | R6 |
| **Énergie d'activation du mouvement (diffusion, sauts ioniques)** `activation_energy` | eV ou kJ/mol | Pente d'un tracé d'Arrhenius de D, de la largeur de raie ou du taux de relaxation en fonction de 1/T. Hypothèse d'un mécanisme unique sur la plage de température ; les températures doivent être étalonnées. | R6 |
| **Conductivité ionique estimée à partir de D** `conductivity` | S/cm | Relation de Nernst–Einstein σ = Nq²D/(kT), qui suppose des ions indépendants (rapport de Haven égal à 1) et une concentration de porteurs N connue ; la valeur est une estimation à confronter à l'impédance. Aucune source de méthode spécifique relevée dans ce lot (à compléter). |  |
| **Fréquence d'essai des sauts ioniques** `hopping_attempt_frequency` | s−1 | Facteur pré-exponentiel tiré de l'ajustement du taux de relaxation spin-réseau en fonction de la température par un modèle de type Bloembergen–Purcell–Pound, τc = τ0·exp(Ea/kT). Hypothèses du modèle (spectre de mouvement, dimensionnalité) à préciser. Aucune source de méthode spécifique relevée dans ce lot (à compléter). |  |

## Réglages

### Essentiels (9)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Noyau observé**<br/>`nucleus` |  | acquisition | Le noyau définit l'information et l'échelle de déplacement ; pour les noyaux quadripolaires (27Al, 23Na, 11B, 17O), la forme et la position apparente des raies dépendent du champ, ce qui rend le noyau indissociable de la fréquence. Toujours donné dans l'échantillon v2 (23 mesures sur 23). | R1, R3 |
| **Champ du spectromètre (fréquence 1H) ou fréquence du noyau observé**<br/>`spectrometer_frequency` | MHz | instrument | La résolution en ppm croît avec le champ ; pour les noyaux quadripolaires, le déplacement induit au second ordre varie en inverse du carré du champ, si bien que la position d'un pic de 27Al diffère entre 400 et 800 MHz. Les temps de relaxation dépendent aussi du champ, ce qui compte pour les énergies d'activation tirées de T1. Donné dans 18 mesures v2 sur 23. | R3, R1 |
| **Solvant deutéré (et concentration) ou rotor (diamètre, matériau) pour le solide**<br/>`solvent_or_rotor` |  | échantillon | En solution, le déplacement chimique dépend du solvant, de la concentration et du pH (D2O/NaOD pour digérer un MOF) ; les résidus de solvant non deutéré et l'eau peuvent masquer des signaux. À l'état solide, le diamètre du rotor fixe la vitesse de rotation maximale et la quantité d'échantillon, donc la sensibilité. Donné dans 17 mesures v2 sur 23. | R2, R3 |
| **Vitesse de rotation à l'angle magique**<br/>`mas_spinning_rate`<br/>*seulement si : RMN du solide en rotation à l'angle magique* | kHz | acquisition | La rotation moyenne l'anisotropie de déplacement chimique et les couplages dipolaires ; trop lente, elle laisse des bandes de rotation qui peuvent être prises pour des sites ; elle échauffe aussi l'échantillon par frottement, ce qui décale les mesures en température. Duer décrit les régimes de rotation et la polarisation croisée sous MAS. Essentiel à l'état solide ; souvent noyé dans la description du rotor. | R3 |
| **Référence de déplacement chimique (TMS, DSS, adamantane, référence secondaire) et mode (interne, externe, Ξ)**<br/>`calibration_reference` | ppm | étalonnage | L'IUPAC recommande une échelle unifiée rapportée au signal 1H du TMS, les autres noyaux étant référencés par le rapport de fréquences Ξ ; des écarts de référence entre TMS et DSS ou entre références secondaires du solide atteignent plusieurs dixièmes de ppm. Morcombe et Zilm montrent qu'un référencement externe des spectres MAS (adamantane) est reproductible à ±0,03 ppm s'il est fait correctement. Donnée dans 12 mesures v2 (hors grille). | R1, R2, R4 |
| **Séquence d'impulsions (impulsion directe, polarisation croisée et temps de contact, écho, PFG) et angle d'impulsion**<br/>`pulse_sequence` |  | acquisition | En polarisation croisée, l'intensité de chaque site dépend de sa proximité aux protons et du temps de contact : un spectre 29Si ou 13C en polarisation croisée n'est pas quantitatif, alors qu'une impulsion directe avec un délai suffisant l'est. Une distribution Q3/Q4 ou une teneur en groupes greffés ne se comprend qu'avec la séquence. Donnée dans 16 mesures v2 (hors grille). | R3, R5 |
| **Délai de recyclage entre acquisitions (et T1 mesuré ou estimé)**<br/>`recycle_delay` | s | acquisition | Pour un résultat quantitatif, le délai doit valoir environ cinq fois le T1 le plus long (aimantation revenue à plus de 99 %) ; un délai court sous-estime les sites lents à relaxer, ce qui est fréquent en 29Si, où T1 atteint des centaines de secondes. Bharti et Roy détaillent ces conditions pour la RMN 1H quantitative. Le délai est rarement donné alors qu'il conditionne toute proportion de sites. | R5, R3 |
| **Température de l'échantillon (étalonnée)**<br/>`measurement_temperature` | K | acquisition | Déplacements, largeurs, temps de relaxation et coefficients de diffusion dépendent de la température ; les énergies d'activation tirées d'une série en température demandent une température réelle étalonnée (la rotation MAS échauffe l'échantillon au-delà de la consigne). Price signale le contrôle de la température parmi les difficultés pratiques de la PFG. Donnée dans 4 mesures v2 (hors grille). | R6, R3 |
| **Temps de diffusion Δ et durée des gradients δ (PFG)**<br/>`diffusion_time`<br/>*seulement si : RMN de diffusion (DOSY, PFG)* | ms | acquisition | Dans l'équation de Stejskal–Tanner, l'atténuation dépend de γ²g²δ²(Δ − δ/3)D ; dans un milieu poreux ou granulaire, le coefficient apparent varie avec Δ (diffusion restreinte, échanges entre grains), si bien qu'une valeur sans Δ n'est pas transférable. Essentiel en PFG ; cité dans 2 mesures v2 (hors grille). | R6 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Découplage hétéronucléaire (type, puissance)**<br/>`decoupling` | kHz | acquisition | Sans découplage des protons, les raies 13C ou 29Si d'un solide sont élargies par les couplages dipolaires ; un découplage pendant le délai de recyclage en solution introduit un effet Overhauser nucléaire qui rend les intégrales 13C non quantitatives. Rarement précisé. | R3, R5 |
| **Nombre d'acquisitions accumulées**<br/>`number_of_scans` |  | acquisition | Le rapport signal sur bruit croît comme la racine du nombre d'acquisitions ; pour des noyaux peu abondants (29Si, 13C naturels) ou peu concentrés, il conditionne la détection de sites minoritaires et l'incertitude sur les intégrales. | R5 |
| **Intensité maximale des gradients et leur étalonnage**<br/>`gradient_strength` | T/m | étalonnage | Le coefficient de diffusion se calcule à partir de g² : une erreur d'étalonnage de 5 % sur g donne 10 % sur D. Price consacre une part de son second article à l'étalonnage des gradients et aux courants de Foucault. | R6 |
| **Étalon interne de quantification (nature, masse, pureté)**<br/>`internal_standard` |  | étalonnage | En RMN quantitative (teneur en ligand d'un MOF digéré, rapport de ligands mixtes, rendement d'une réaction), la quantité se déduit du rapport des intégrales à celle d'un étalon pesé ; sa pureté et son délai de relaxation propre comptent autant que ceux de l'analyte. Le nom existe dans le vocabulaire pour la chromatographie ; sa définition est à élargir. | R5 |
| **Préparation (digestion du solide, masse, séchage, remplissage du rotor, atmosphère)**<br/>`sample_preparation` |  | échantillon | Un MOF ou un hybride se dissout souvent dans un acide ou une base deutérés avant la RMN liquide : les conditions de digestion doivent ne pas dégrader le ligand. À l'état solide, l'eau adsorbée change les déplacements (27Al, 1H) et la mobilité ; un rotor mal rempli tourne mal. Rarement décrit. | R3, R5 |
| **Traitement (élargissement exponentiel, remplissage de zéros, phase, ligne de base)**<br/>`spectral_processing` |  | traitement des données | Un élargissement de raie de quelques dizaines de Hz améliore le bruit mais fusionne des raies proches ; une ligne de base mal corrigée change les intégrales de plusieurs pourcents, ce qui compte pour les analyses quantitatives. Rarement décrit. | R5 |
| **Décomposition des raies ou ajustement des courbes de relaxation et de diffusion**<br/>`fitting` |  | traitement des données | Les proportions de sites (Qn, Al(IV)/Al(VI)) viennent d'une décomposition dont le nombre de composantes, les formes et, pour les quadripolaires, le modèle de forme de raie conditionnent le résultat ; les coefficients de diffusion et les T1 viennent d'ajustements mono- ou multiexponentiels. Sans le modèle, les valeurs ne se refont pas. | R3, R6 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Recommandations IUPAC : échelle unifiée de déplacement chimique rapportée au 1H du TMS par le rapport Ξ, définition de δ, données de spin des isotopes. Repris dans Solid State NMR 22 (2002) 458–483, DOI 10.1006/snmr.2002.0063.
- **R2** : Premières recommandations IUPAC pour référencer et rapporter les déplacements chimiques dans les solides (MAS), coécrites avec Zilm. Liste complète des auteurs et pages de fin non relevées.
- **R3** : Manuel de RMN du solide : rotation à l'angle magique, polarisation croisée, découplage, noyaux quadripolaires. Fond pour la partie solide de la grille.
- **R4** : Étalonne l'adamantane comme référence externe du 13C solide, relie les échelles TMS et DSS, montre qu'un référencement externe est reproductible à ±0,03 ppm avec les corrections de susceptibilité.
- **R5** : Revue de la RMN quantitative : délai de recyclage et T1, angle d'impulsion, étalons internes et externes, traitement et intégration. Les conditions générales (délai ≥ 5 T1) valent pour les autres noyaux.
- **R6** : Théorie de l'atténuation de l'écho par diffusion (Stejskal–Tanner) et aspects pratiques : courants de Foucault, étalonnage des gradients, gradients internes, contrôle de la température. Le DOI est celui de la partie 1.

</details>
