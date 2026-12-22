<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/release_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/release_test.md">Español</a></p>

# Essai de libération in vitro d'une molécule chargée (médicament, pesticide, biocide)

`release_test` · [Retour aux grilles de mesure](README.md)

> Suit la libération d'une molécule chargée dans le matériau au cours du temps.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 4 recommandés |
| **Sources** | 3, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | D'Souza S., A review of in vitro drug release test methods for nano-sized dosage forms, Advances in Pharmaceutics 2014 (2014) 304757. | revue | [DOI](https://doi.org/10.1155/2014/304757) | pas encore |
| R2 | Costa P., Sousa Lobo J. M., Modeling and comparison of dissolution profiles, European Journal of Pharmaceutical Sciences 13 (2001) 123–133. | revue | [DOI](https://doi.org/10.1016/S0928-0987(01)00095-1) | pas encore |
| R3 | United States Pharmacopeia, USP 38–NF 33, chapitre général <711> Dissolution, 2015. | norme | [lien](https://drugfuture.com/Pharmacopoeia/usp38/data/v38332/usp38nf33s2_c711.html) | pas encore |

## Explication

Le support chargé est dispersé ou placé dans un milieu de libération (tampon, milieu simulé) à température et agitation fixées ; on prélève le milieu au cours du temps et l'on dose la molécule libérée, exprimée en pourcentage cumulé de la quantité chargée. La forme du profil s'ajuste par des modèles (ordre zéro, premier ordre, Higuchi, Korsmeyer-Peppas, Weibull) qui renseignent sur le mécanisme. Le profil dépend du dispositif (sac de dialyse, prélèvement et séparation, appareil normalisé), des conditions puits (sink), du pH et de la manière de compter la quantité totale chargée.

**Ce que la grille couvre.** Inclus : libération de médicaments, de pesticides, de biocides, de facteurs de croissance, d'ions actifs depuis des nanovecteurs, hydrogels, fibres, films et poudres ; libération déclenchée par le pH, la température ou une enzyme. Exclus : la mesure du chargement lui-même (TGA, UV_vis ou elemental_analysis sur le support), l'essai d'adsorption (adsorption_test), la dissolution d'une forme pharmaceutique au sens de la pharmacopée si elle n'est pas liée à un matériau.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Pourcentage cumulé libéré au cours du temps** `drug_release` | % | Quantité cumulée dosée (corrigée des prélèvements) rapportée à la quantité chargée déterminée par ailleurs. | R1, R2 |
| **Paramètres de modèle de libération (k, exposant n de Korsmeyer-Peppas, constante de Higuchi)** `kinetics_fit` |  | Ajustement de Mt/M∞ = k·tⁿ, Mt/M∞ = kH·√t, etc., dans le domaine de validité du modèle. | R2 |

## Réglages

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Dispositif (sac de dialyse, prélèvement-centrifugation, flux continu, appareil de dissolution à palette ou panier, cellule de Franz)**<br/>`release_apparatus` |  | instrument | Avec un sac de dialyse, on mesure la libération puis la diffusion à travers la membrane, qui peut être l'étape limitante ou retenir la molécule ; D'Souza montre que les méthodes ne donnent pas les mêmes profils pour un même nanovecteur et qu'aucune n'est compendiale. | R1, R3 |
| **Membrane de dialyse : seuil de coupure (MWCO), matériau, volume interne**<br/>`membrane_cutoff`<br/>*seulement si : libération à travers un sac de dialyse* | kDa | instrument | Le seuil doit laisser passer librement la molécule libre et retenir le support ; une molécule hydrophobe s'adsorbe sur la cellulose régénérée et ralentit la libération apparente. | R1 |
| **Quantité de support chargé (et quantité de molécule correspondante) introduite**<br/>`tested_material_dose` | mg | échantillon | Avec le volume, elle fixe la concentration maximale atteignable dans le milieu et donc les conditions puits ; elle est la base du pourcentage libéré. Citée dans la mesure v2. | R1 |
| **Détermination de la quantité totale chargée servant de 100 % (dissolution complète, ATG, extraction) et taux de chargement**<br/>`total_payload_determination` | % massique | traitement des données | Le pourcentage cumulé est rapporté à une quantité chargée mesurée par une autre méthode ; une sous-estimation du chargement donne des libérations supérieures à 100 % ou flatteuses. La méthode et la valeur du chargement doivent accompagner le profil. | R1, R2 |
| **Milieu de libération (tampon et sa concentration, tensioactif, enzyme, milieu simulé)**<br/>`test_medium` |  | acquisition | La solubilité de la molécule dans le milieu, l'ajout d'un tensioactif (Tween 80) ou d'enzymes changent le profil ; un tampon de faible capacité dérive en pH pendant l'essai. Cité dans la mesure v2. | R1, R3 |
| **pH du milieu (et pH successifs pour une libération déclenchée)**<br/>`solution_ph` |  | acquisition | Les supports pH-sensibles (chitosane, polyacides, silice aminée) libèrent différemment à pH 5,0 et 7,4 ; le pH est la variable d'intérêt de nombreux articles. Cité dans la mesure v2. | R1 |
| **Température de l'essai**<br/>`temperature` | °C | acquisition | La diffusion et la dissolution dépendent de la température ; 37 ± 0,5 °C est la référence pour les essais biologiques (USP <711>), 25 °C pour des pesticides. Citée dans la mesure v2. | R3 |
| **Agitation (type, vitesse : agitateur orbital, palette en rpm)**<br/>`agitation` | rpm | acquisition | L'agitation règle l'épaisseur de la couche de diffusion et l'homogénéité des prélèvements ; les appareils normalisés fixent une géométrie et une vitesse pour que les hydrodynamiques soient reproductibles. Citée dans la mesure v2. | R3 |
| **Volume du milieu de libération (intérieur et extérieur du sac de dialyse)**<br/>`solution_volume` | mL | acquisition | Le volume fixe les conditions puits : la concentration atteinte doit rester très inférieure à la solubilité, sinon la libération ralentit artificiellement. Cité dans la mesure v2. | R1, R3 |
| **Prélèvements : instants, volume prélevé, remplacement par du milieu neuf**<br/>`sampling_protocol` | mL | acquisition | Chaque prélèvement retire de la molécule ; sans remplacement ou sans correction, le cumul est faux, et un remplacement modifie les conditions puits. Le calendrier des prélèvements détermine aussi la qualité de l'ajustement des modèles. | R1 |
| **Dosage (UV-visible à λ donnée, fluorescence, HPLC) et séparation du support avant dosage**<br/>`concentration_assay` |  | traitement des données | Des nanoparticules restées dans le prélèvement diffusent la lumière et faussent un dosage UV ; une molécule qui se dégrade dans le milieu (hydrolyse, photolyse) doit être dosée par une méthode séparative. Cité dans la mesure v2. | R1 |
| **Nombre d'essais répétés**<br/>`replicates` |  | acquisition | Les profils de libération sont dispersés ; les comparaisons de profils (facteur de similarité f2) exigent plusieurs répétitions. Cité dans la mesure v2. | R2 |

### Recommandés (4)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Vérification des conditions puits (rapport volume / volume de saturation)**<br/>`sink_condition` |  | acquisition | La définition courante demande un volume d'au moins trois fois celui nécessaire pour saturer le milieu ; pour une molécule peu soluble, un tensioactif ou un renouvellement du milieu sont nécessaires. | R3, R1 |
| **Correction du cumul pour les prélèvements et la dilution**<br/>`cumulative_correction` |  | traitement des données | Le pourcentage cumulé au prélèvement n doit ajouter les quantités retirées aux prélèvements précédents ; l'omission sous-estime la libération tardive. | R2 |
| **Étalonnage du dosage dans le milieu de libération**<br/>`calibration` |  | étalonnage | Le coefficient d'absorption dépend du pH et du tensioactif ; l'étalonnage doit être fait dans chaque milieu. | R1 |
| **Modèles ajustés (ordre zéro, premier ordre, Higuchi, Korsmeyer-Peppas, Weibull) et domaine (souvent < 60 % libéré pour Korsmeyer-Peppas)**<br/>`fitting` |  | traitement des données | L'exposant n de Korsmeyer-Peppas n'a de sens mécanistique que sur la première partie du profil et pour une géométrie donnée ; Costa et Sousa Lobo rappellent les conditions d'application de chaque modèle. | R2 |

<details>
<summary>Ce que chaque source apporte (3)</summary>

- **R1** : Revue des méthodes de libération in vitro des nanovecteurs (prélèvement-séparation, flux continu, sac de dialyse) : aucune méthode compendiale ; la membrane de dialyse peut retenir la molécule et ralentir la libération apparente.
- **R2** : Revue des modèles de profils de dissolution et de libération (ordre zéro, premier ordre, Higuchi, Korsmeyer-Peppas, Weibull…) et des méthodes de comparaison statistique des profils.
- **R3** : Appareils de dissolution normalisés (panier, palette…) à 37 ± 0,5 °C, géométrie des cuves, volumes et prélèvements ; référence des conditions d'essai même pour des formes non pharmaceutiques.

</details>
