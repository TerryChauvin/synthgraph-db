<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/TPD_TPR.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/TPD_TPR.md">Español</a></p>

# Désorption, réduction et oxydation programmées en température (TPD de NH3, CO2 ; TPR-H2 ; TPO)

`TPD_TPR` · [Retour aux grilles de mesure](README.md)

> Suit les gaz libérés ou consommés pendant une chauffe : acidité, basicité, réductibilité.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 2 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Monti D. A. M., Baiker A., Temperature-programmed reduction. Parametric sensitivity and estimation of kinetic parameters, Journal of Catalysis 83 (1983) 323–335. | article fondateur | [DOI](https://doi.org/10.1016/0021-9517(83)90058-1) | pas encore |
| R2 | Katada N., Niwa M., Analysis of acidic properties of zeolitic and non-zeolitic solid acid catalysts using temperature-programmed desorption of ammonia, Catalysis Surveys from Asia 8 (2004) 161–170. | revue | [DOI](https://doi.org/10.1023/B:CATS.0000038534.37849.16) | pas encore |
| R3 | Malet P., Caballero A., The selection of experimental conditions in temperature-programmed reduction experiments, Journal of the Chemical Society, Faraday Transactions 1, 84 (1988) 2369–2375. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/F19888402369) | pas encore |
| R4 | Niwa M., Katada N., New method for the temperature-programmed desorption (TPD) of ammonia experiment for characterization of zeolite acidity: a review, The Chemical Record (2013). | revue | [DOI](https://doi.org/10.1002/tcr.201300009) | pas encore |

## Explication

L'échantillon, placé dans un microréacteur traversé par un gaz, est chauffé à vitesse constante ; un détecteur (catharomètre ou spectromètre de masse) suit la désorption d'une molécule sonde préalablement adsorbée (NH3 ou pyridine pour l'acidité, CO2 pour la basicité), la consommation d'hydrogène par réduction des oxydes (TPR) ou celle d'oxygène (TPO). La position des pics renseigne sur la force des sites ou la réductibilité, leur aire sur le nombre de sites ou la quantité d'espèce réduite, une fois le détecteur étalonné. Les profils dépendent fortement de la vitesse de chauffe, de la masse et du débit.

**Ce que la grille couvre.** Inclus : TPD de NH3, pyridine, CO2, H2 ; TPR-H2 ou CO ; TPO ; chimisorption pulsée associée au même appareil (dispersion métallique). Exclus : l'ATG (TGA) ; la spectroscopie infrarouge de pyridine adsorbée (FTIR), qui distingue Brønsted et Lewis ; l'essai catalytique (catalytic_test).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Quantité et force des sites acides (ou basiques)** `acidity` | mmol/g | Aire du pic de désorption de NH3 (ou CO2) convertie par étalonnage, rapportée à la masse ; la force se lit sur la température du pic ou se calcule en enthalpie de désorption (méthode de Niwa-Katada). | R2, R4 |
| **Température de réduction et consommation d'hydrogène (TPR)** `reducibility` | °C ; mmol H2/g | Température des maxima des pics de TPR et aire convertie en H2 consommé ; le rapport H2/métal donne le degré de réduction attendu d'une stœchiométrie supposée. | R1, R3 |
| **Énergie d'activation de désorption ou de réduction** `activation_energy` | kJ/mol | Déplacement de la température du pic avec la vitesse de chauffe (méthode de Kissinger ou équivalent), sous conditions sans limitation de transfert. | R1, R3 |

## Réglages

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Gaz sonde ou réactif et sa concentration (NH3, CO2, 5–10 % H2/Ar…)**<br/>`probe_gas` |  | instrument | La sonde définit ce qu'on mesure (acidité totale pour NH3, basicité pour CO2, réductibilité pour H2) ; en TPR, la concentration en H2 fixe la sensibilité et, avec le débit, la forme des pics (Monti et Baiker). Cité dans la seule mesure v2. | R1, R2 |
| **Prétraitement (température, durée, gaz) avant adsorption ou réduction**<br/>`pretreatment` |  | échantillon | Un catalyseur non calciné ou hydraté libère de l'eau qui se confond avec la désorption de NH3 et masque des sites ; en TPR, une oxydation préalable fixe l'état initial. Absent de la seule mesure v2, il est pourtant ce qui rend deux profils comparables. | R2, R3 |
| **Adsorption de la sonde : température, durée ou nombre de pulses, purge du physisorbé (température, durée, traitement à la vapeur)**<br/>`adsorption_conditions` |  | acquisition | Le NH3 adsorbé à température trop basse ou mal purgé ajoute un pic de NH3 physisorbé ou faiblement lié vers 100–200 °C, qui gonfle l'acidité « faible ». Katada et Niwa proposent une purge à la vapeur d'eau pour l'éliminer. Les conditions d'adsorption et de purge fixent la frontière entre sites faibles et physisorption. | R2, R4 |
| **Vitesse de chauffe**<br/>`heating_rate` | °C/min | acquisition | La température des pics augmente avec la vitesse de chauffe ; une vitesse trop forte fusionne les étapes de réduction successives. Malet et Caballero montrent que la vitesse, la masse et le débit doivent satisfaire un critère commun pour éviter des profils déformés ; plusieurs vitesses permettent de tirer une énergie d'activation (Kissinger). Absente de la seule mesure v2. | R3, R1 |
| **Masse d'échantillon**<br/>`sample_mass` | mg | échantillon | Avec le débit et la concentration de H2, la masse fixe le nombre caractéristique de Monti et Baiker : trop de matière réductible épuise localement l'hydrogène et élargit les pics, trop peu donne un signal faible. La masse est aussi la base de la quantité de sites en µmol/g. | R1, R3 |
| **Gaz porteur et débit total**<br/>`carrier_gas_flow` | mL/min | acquisition | Le débit règle le temps de séjour et la réadsorption : à faible débit, NH3 se réadsorbe dans les pores et les pics de TPD glissent vers les hautes températures ; en TPR, il entre dans le critère de Monti et Baiker. | R1, R2 |
| **Détecteur (catharomètre, spectromètre de masse, masses suivies) et piège à eau**<br/>`detector` |  | instrument | Le catharomètre répond à toute variation de conductivité thermique : l'eau formée en TPR ou désorbée en TPD doit être piégée, sinon elle s'ajoute au signal ; le spectromètre de masse identifie l'espèce (NH3 m/z 16/17, H2O 18). Vu hors grille dans la seule mesure v2. | R4, R3 |
| **Étalonnage de la réponse du détecteur (boucle de gaz, réduction de CuO ou Ag2O de référence)**<br/>`calibration` |  | étalonnage | La conversion de l'aire des pics en µmol de H2 consommé ou de NH3 désorbé exige un étalonnage par pulses de volume connu ou par la réduction d'un oxyde de stœchiométrie connue. Sans lui, seules les positions de pics sont exploitables. | R1 |

### Recommandés (2)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Plage de température du programme**<br/>`temperature_range` | °C | acquisition | Un programme arrêté trop tôt tronque les pics de réduction des espèces massiques ou de désorption des sites forts ; au-delà de la température de calcination, l'échantillon se transforme pendant la mesure. | R3 |
| **Décomposition des profils en pics (nombre, forme, ligne de base)**<br/>`peak_deconvolution` |  | traitement des données | La répartition des sites en faibles, moyens et forts dépend du nombre de gaussiennes ajustées et des bornes de température choisies ; ces choix doivent être donnés pour que les quantités par classe soient reproductibles. | R2 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Article de référence de la TPR : sensibilité du profil à la vitesse de chauffe, à la quantité d'espèce réductible, au débit et à la concentration en H2 ; propose un nombre caractéristique pour choisir ces conditions.
- **R2** : Revue de la TPD de NH3 : rôle de l'adsorption physique et de la réadsorption, traitement à la vapeur d'eau pour éliminer le NH3 faiblement retenu, calcul de la quantité et de la force des sites acides.
- **R3** : Montre qu'un mauvais choix de la vitesse de chauffe, de la masse et du débit d'H2 déforme les profils TPR et fusionne les étapes de réduction ; propose un critère reliant ces trois grandeurs.
- **R4** : Méthode IRMS-TPD (infrarouge et spectrométrie de masse couplés) qui distingue sites de Brønsted et de Lewis ; montre les limites de la TPD de NH3 simple.

</details>
