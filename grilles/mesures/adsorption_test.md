<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/adsorption_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/adsorption_test.md">Español</a></p>

# Essai d'adsorption en solution (lot ou colonne) : capacité, cinétique, isotherme, thermodynamique

`adsorption_test` · [Retour aux grilles de mesure](README.md)

> Mesure ce qu'un matériau retient d'un polluant ou d'une molécule en solution.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 8 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Tran H. N. et al., Mistakes and inconsistencies regarding adsorption of contaminants from aqueous solutions: a critical review, Water Research 120 (2017) 88–116. | revue | [DOI](https://doi.org/10.1016/j.watres.2017.04.014) | pas encore |
| R2 | Foo K. Y., Hameed B. H., Insights into the modeling of adsorption isotherm systems, Chemical Engineering Journal 156 (2010) 2–10. | revue | [DOI](https://doi.org/10.1016/j.cej.2009.09.013) | pas encore |
| R3 | Lima E. C., Sher F., Guleria A., Saeb M. R., Anastopoulos I., Tran H. N., Hosseini-Bandegharaei A., Is one performing the treatment data of adsorption kinetics correctly?, Journal of Environmental Chemical Engineering 9 (2021) 104813. | article sur l'effet d'un paramètre | sans lien | pas encore |
| R4 | Simonin J.-P., On the comparison of pseudo-first order and pseudo-second order rate laws in the modeling of adsorption kinetics, Chemical Engineering Journal 300 (2016) 254–263. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.cej.2016.04.079) | pas encore |
| R5 | Lima E. C., Hosseini-Bandegharaei A., Moreno-Piraján J. C., Anastopoulos I., A critical review of the estimation of the thermodynamic parameters on adsorption equilibria, Journal of Molecular Liquids (2019). | revue | [lien](https://typeset.io/papers/a-critical-review-of-the-estimation-of-the-thermodynamic-1tahe0dfmy) | pas encore |

## Explication

On met en contact une masse connue d'adsorbant avec un volume de solution contenant le soluté (colorant, ion métallique, médicament, polluant organique) à pH, température et agitation fixés ; après séparation des phases, on dose la concentration restante. La capacité q = (C0 − C)·V/m se suit au cours du temps (cinétique) et en fonction de la concentration à l'équilibre (isotherme), puis s'ajuste par des modèles (pseudo-premier et pseudo-second ordre, Langmuir, Freundlich…). Les grandeurs dépendent de la dose, du rapport volume/masse, du pH et de la force ionique, et les modèles linéarisés introduisent des biais bien documentés.

**Ce que la grille couvre.** Inclus : adsorption en lot et en colonne de solutés en phase aqueuse ou organique, échange d'ions mesuré par dosage, désorption et régénération, point de charge nulle par dérive de pH, chargement d'une molécule bioactive sur un support. Exclus : l'adsorption de gaz et de vapeurs (vapor_adsorption_test, BET), la dégradation photocatalytique (catalytic_test, même si l'équilibre à l'obscurité s'y mesure), la libération d'une molécule chargée (release_test).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Capacité d'adsorption à l'équilibre ou maximale (Langmuir)** `adsorption_capacity` | mg/g | qe = (C0 − Ce)·V/m ; qmax tirée de l'ajustement de Langmuir, valable si le plateau est atteint expérimentalement. | R2, R1 |
| **Taux d'élimination** `removal_efficiency` | % | 100·(C0 − Ce)/C0 aux conditions déclarées (dose, C0, volume). | R1 |
| **Constantes cinétiques (pseudo-premier, pseudo-second ordre, diffusion intraparticulaire)** `kinetics_fit` | min⁻¹ ; g/(mg·min) | Ajustement non linéaire de q(t) ; Simonin montre que le choix du modèle par R² des formes linéarisées est biaisé. | R4, R3 |
| **Paramètres d'isotherme (Langmuir KL, Freundlich KF et n, Sips, Temkin)** `adsorption_isotherm_fit` |  | Ajustement de qe(Ce) avec les formes originales des modèles (Foo et Hameed) et une fonction d'erreur déclarée. | R2, R1 |
| **ΔG°, ΔH°, ΔS° d'adsorption** `thermodynamic_parameter` | kJ/mol | Van't Hoff sur une constante d'équilibre rendue sans dimension, à au moins trois températures. | R5 |
| **Temps d'équilibre** `adsorption_equilibrium_time` | min | Durée au-delà de laquelle q ne varie plus au-delà de l'incertitude, lue sur la cinétique. | R3 |
| **Capacité d'échange ionique** `ion_exchange_capacity` | meq/g | Quantité d'ion fixée (ou d'ion libéré) par gramme dans les conditions déclarées. | R1 |
| **pH de charge nulle (méthode de dérive de pH)** `point_of_zero_charge` |  | pH où pH final = pH initial pour une série de suspensions dans un électrolyte de fond. | R1 |

## Réglages

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Soluté adsorbé (nature, pureté, forme chimique ou sel utilisé)**<br/>`adsorbate` |  | échantillon | La capacité dépend de la molécule et de sa spéciation (Cr(VI) en chromate ou dichromate selon le pH, colorant cationique ou anionique) ; la forme du sel (nitrate, chlorure) apporte des contre-ions qui entrent en compétition. | R1 |
| **Mode d'essai (lot, colonne à lit fixe) et récipient**<br/>`adsorption_mode` |  | instrument | En lot on mesure un équilibre, en colonne une capacité dynamique jusqu'à la percée, qui dépend du débit et de la hauteur de lit. Les deux grandeurs ne sont pas interchangeables. | R1 |
| **Masse ou dose d'adsorbant (g/L)**<br/>`adsorbent_dose` | g/L | échantillon | La capacité q diminue quand la dose augmente (moins de soluté par gramme), alors que le taux d'élimination augmente : un taux d'élimination de 99 % obtenu avec 5 g/L ne dit rien de la capacité. Citée dans 27 mesures v2 sur 31. | R1 |
| **Concentration initiale (ou gamme pour l'isotherme)**<br/>`initial_concentration` | mg/L | acquisition | La capacité augmente avec la concentration initiale jusqu'à saturation ; l'isotherme exige une gamme qui atteigne le plateau, sinon qmax de Langmuir est une extrapolation. Citée dans 27 mesures v2 sur 31. | R2, R1 |
| **Volume de solution**<br/>`solution_volume` | mL | acquisition | Il entre directement dans q = (C0 − Ce)·V/m ; sans lui, une capacité ne peut pas être recalculée à partir des concentrations publiées. Absent dans 16 mesures v2 sur 31, c'est la case la plus omise de la technique. | R1 |
| **Temps de contact (équilibre) et instants de prélèvement en cinétique**<br/>`contact_time` | min | acquisition | Une isotherme mesurée avant l'équilibre sous-estime les capacités ; la cinétique doit couvrir la montée et le plateau avec assez de points pour que l'ajustement ait un sens (Lima et al. 2021). Cité dans 26 mesures v2 sur 31. | R3, R4 |
| **pH initial et final, réactifs d'ajustement**<br/>`solution_ph` |  | acquisition | Le pH commande la charge de surface de l'adsorbant (par rapport à son point de charge nulle) et la spéciation du soluté ; le pH dérive pendant l'essai, d'où l'intérêt du pH final. Absent dans 13 mesures v2 sur 31. | R1 |
| **Température de l'essai (thermostatée ou ambiante)**<br/>`temperature` | °C | acquisition | L'adsorption dépend de la température, et les grandeurs thermodynamiques se calculent à partir d'isothermes à plusieurs températures ; « température ambiante » sans valeur ne permet pas ce calcul. Absente dans 7 mesures v2 sur 31. | R5 |
| **Agitation (type, vitesse)**<br/>`agitation` | rpm | acquisition | La vitesse d'adsorption dépend du transfert externe à travers la couche limite ; une agitation faible ralentit la cinétique et change les constantes ajustées. Citée dans 26 mesures v2 sur 31. | R1 |
| **Dosage de la concentration résiduelle (UV-visible à λ donnée, ICP-OES, AAS, HPLC) et domaine linéaire**<br/>`concentration_assay` |  | traitement des données | La précision de q dépend de celle de C0 − Ce : quand l'élimination est faible ou totale, l'incertitude relative explose. Un dosage UV doit rester dans le domaine linéaire (dilution) et vérifier que le pH ne déplace pas λmax. Cité dans toutes les mesures v2. | R1 |
| **Ajustement des modèles cinétiques et d'isotherme : formes (non linéaire ou linéarisée), fonction d'erreur, critère de choix**<br/>`fitting`<br/>*seulement si : modèle d'isotherme ou de cinétique ajusté* |  | traitement des données | Les formes linéarisées déforment les erreurs et favorisent le pseudo-second ordre (Simonin) ; Tran et al. relèvent des expressions de modèles erronées dans la littérature. L'ajustement non linéaire avec une fonction d'erreur déclarée et un critère (R² ajusté, χ², AIC) est recommandé. | R4, R1, R2 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Force ionique ou sel ajouté (nature, concentration)**<br/>`added_salt` | mol/L | acquisition | Les ions en solution écrantent les interactions électrostatiques et entrent en compétition ; une capacité en eau pure ne se transpose pas à une eau réelle. Vu hors grille dans 1 mesure v2. | R1 |
| **Séparation des phases avant dosage (filtration : membrane et porosité ; centrifugation : vitesse, durée)**<br/>`phase_separation` |  | échantillon | Un filtre peut adsorber le soluté ou laisser passer de fines particules d'adsorbant qui diffusent la lumière en UV-visible ; la méthode de séparation conditionne la concentration mesurée. | R1 |
| **Étalonnage du dosage (gamme, R², blanc)**<br/>`calibration` |  | étalonnage | La droite d'étalonnage dans la même matrice (pH, sel) fixe l'exactitude des concentrations résiduelles. Vu hors grille dans 1 mesure v2. | R1 |
| **Témoin sans adsorbant (pertes sur le récipient, le filtre, photolyse)**<br/>`blank_reference` |  | étalonnage | Le soluté peut s'adsorber sur la verrerie ou le filtre, ou se dégrader à la lumière ; un témoin sans adsorbant soustrait ces pertes. | R1 |
| **Calcul des grandeurs thermodynamiques : constante d'équilibre utilisée (sans dimension) et conversion**<br/>`thermodynamic_calculation` |  | traitement des données | ΔG° = −RT ln K exige une constante sans dimension ; utiliser KL en L/mg ou Kd en mL/g sans conversion donne des valeurs fausses, erreur fréquente relevée par Lima et al. (2019). | R5, R1 |
| **Colonne : débit, hauteur et masse de lit, diamètre, concentration d'alimentation**<br/>`flow_rate`<br/>*seulement si : essai en colonne (lit fixe)* | mL/min | acquisition | La courbe de percée et la capacité dynamique dépendent du temps de séjour et de la géométrie du lit ; sans eux, un temps de percée n'est pas transposable. | R1 |
| **Désorption et régénération (éluant, concentration, durée, nombre de cycles)**<br/>`regeneration_procedure` |  | acquisition | La réutilisabilité dépend de l'éluant (acide, base, solvant) et de la perte de masse à chaque cycle. Vue hors grille dans 4 mesures v2. | R1 |
| **Nombre de répétitions et barres d'erreur**<br/>`replicates` |  | acquisition | Les capacités issues de petites différences de concentration sont incertaines ; les répétitions permettent de juger l'écart entre adsorbants. Vu hors grille dans 8 mesures v2. | R1 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Revue critique des erreurs courantes des essais d'adsorption en solution : formes erronées des modèles cinétiques et d'isotherme, linéarisations, calcul des grandeurs thermodynamiques, points expérimentaux incohérents, surface spécifique mal mesurée.
- **R2** : Revue très citée des modèles d'isotherme (Langmuir, Freundlich, Temkin, Dubinin-Radushkevich, Sips, etc.), de leurs hypothèses et des fonctions d'erreur pour l'ajustement non linéaire.
- **R3** : Recommandations pour le traitement des données cinétiques d'adsorption (ajustement non linéaire, nombre de points, temps d'équilibre).
- **R4** : Montre que la comparaison usuelle (R² des formes linéarisées) favorise à tort le modèle de pseudo-second ordre ; propose une analyse non biaisée.
- **R5** : Revue critique du calcul de ΔG, ΔH et ΔS d'adsorption par van't Hoff : la constante d'équilibre doit être sans dimension ; l'usage de KL en L/mg donne des valeurs fausses.

</details>
