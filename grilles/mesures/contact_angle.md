<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/contact_angle.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/contact_angle.md">Español</a></p>

# Angle de contact (goutte posée, angles d'avancée et de recul, énergie de surface)

`contact_angle` · [Retour aux grilles de mesure](README.md)

> Mesure l'angle d'une goutte posée : la surface aime-t-elle l'eau ou la repousse-t-elle ?

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 6 recommandés |
| **Sources** | 2, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Huhtamäki T., Tian X., Korhonen J. T., Ras R. H. A., Surface-wetting characterization using contact-angle measurements, Nature Protocols 13 (2018) 1521–1538. | revue | [DOI](https://doi.org/10.1038/s41596-018-0003-z) | pas encore |
| R2 | Law K.-Y., Water–surface interactions and definitions for hydrophilicity, hydrophobicity and superhydrophobicity, Pure and Applied Chemistry 87 (2015). | revue | [DOI](https://doi.org/10.1515/pac-2014-1206) | pas encore |

## Explication

On dépose une goutte d'un liquide sonde sur une surface plane et on mesure l'angle entre la tangente au profil de la goutte et la surface au point triple, par analyse d'image (goniomètre). L'angle statique dépend de l'histoire de la goutte ; les angles d'avancée (goutte qui grossit) et de recul (goutte qui se rétracte) bornent l'hystérésis et caractérisent mieux la surface. Avec plusieurs liquides de tensions connues, on calcule l'énergie de surface (Owens-Wendt, van Oss). Rugosité, hétérogénéité chimique, contamination et évaporation modifient fortement les valeurs.

**Ce que la grille couvre.** Inclus : goutte posée statique et dynamique (avancée, recul, plan incliné, angle de glissement), bulle captive, méthode de Wilhelmy, angles sur poudres compactées, calcul de l'énergie de surface. Exclus : la sorption de vapeur d'eau (vapor_adsorption_test), la tension de surface d'un liquide seul.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Angle de contact (statique, d'avancée, de recul, hystérésis)** `contact_angle` | ° | Angle entre la tangente au profil et la ligne de base, moyenne de plusieurs gouttes ; hystérésis = avancée − recul ; préciser le mode. | R1 |
| **Énergie libre de surface et ses composantes** `surface_energy` | mJ/m² | Équation de Young combinée au modèle choisi (Owens-Wendt : γL(1 + cos θ) = 2(√γSdγLd + √γSpγLp)) sur au moins deux liquides. | R1 |
| **Angle de glissement (plan incliné)** `sliding_angle` | ° | Inclinaison du plan à laquelle une goutte de volume donné commence à rouler ; dépend du volume et de l'hystérésis. | R1, R2 |

## Réglages

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Liquide sonde (eau ultrapure, diiodométhane, formamide…) et sa pureté**<br/>`probe_liquid` |  | instrument | L'angle dépend de la tension de surface du liquide ; l'eau est sensible aux contaminants tensioactifs qui l'abaissent ; un calcul d'énergie de surface exige au moins deux liquides de composantes polaire et dispersive connues. Cité dans les 3 mesures v2. | R1, R2 |
| **Volume de goutte**<br/>`drop_volume` | µL | acquisition | Une goutte trop grosse s'aplatit sous la gravité (au-delà de la longueur capillaire ≈ 2,7 mm pour l'eau) et l'ajustement de profil devient faux ; une goutte trop petite s'évapore vite et l'angle dérive. Les volumes usuels vont de 2 à 10 µL ; le protocole de Huhtamäki fait varier le volume pour mesurer avancée et recul. Cité dans les 3 mesures v2. | R1 |
| **Mode de mesure (statique, avancée-recul par variation de volume, plan incliné, Wilhelmy)**<br/>`contact_angle_mode` |  | acquisition | Un angle statique peut prendre n'importe quelle valeur entre l'angle de recul et l'angle d'avancée selon la manière de déposer la goutte ; Huhtamäki et al. recommandent de mesurer les deux angles, et Law propose de définir l'hydrophobie par l'angle de recul. Sans le mode, une valeur de 95° ne dit pas si la surface est hydrophobe. | R1, R2 |
| **Préparation de la surface (nettoyage, séchage, pastillage d'une poudre, film déposé) et rugosité**<br/>`sample_preparation` |  | échantillon | Une poudre pressée en pastille a une rugosité et une porosité qui changent l'angle apparent (régimes de Wenzel et de Cassie-Baxter) ; une contamination organique de l'air rend hydrophobe un oxyde en quelques heures. Vu hors grille dans 1 mesure v2. | R1, R2 |
| **Nombre de gouttes et de positions mesurées**<br/>`replicates` |  | acquisition | La surface est rarement homogène : le protocole de référence prévoit plusieurs gouttes en plusieurs endroits et un écart-type. Vu hors grille dans les 3 mesures v2, c'est un réglage que les auteurs donnent volontiers et que la grille doit demander. | R1 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Instant de lecture après dépôt et durée de suivi**<br/>`measurement_time` | s | acquisition | Sur une surface poreuse ou hydrophile, la goutte s'étale ou est absorbée en quelques secondes ; l'évaporation réduit l'angle sur une minute. L'instant de lecture doit être fixé et donné. Vu hors grille (cadence d'enregistrement) dans 1 mesure v2. | R1 |
| **Cadence et durée d'enregistrement des images**<br/>`recording_rate` | images/s | instrument | Pour les mesures dynamiques ou sur surfaces absorbantes, la cadence limite la résolution temporelle de l'étalement ; elle conditionne l'angle « initial » publié. | R1 |
| **Méthode d'ajustement du profil (Young-Laplace, polynôme, tangente, ellipse) et logiciel**<br/>`fitting` |  | traitement des données | Près de 0° et au-delà de 150°, les méthodes d'ajustement divergent et la position de la ligne de base devient critique ; le protocole de référence insiste sur la ligne de base et l'ajustement pour réduire l'erreur systématique. | R1 |
| **Température et humidité de l'enceinte**<br/>`measurement_temperature` | °C | acquisition | La tension de surface de l'eau baisse avec la température et l'évaporation dépend de l'humidité ; une enceinte saturée en vapeur limite l'évaporation pendant les mesures dynamiques. Vue hors grille dans 2 mesures v2. | R1 |
| **Atmosphère de mesure (air, gaz, liquide environnant pour la bulle captive)**<br/>`atmosphere` |  | acquisition | En bulle captive ou en milieu huileux, l'angle mesuré est celui d'un système à trois phases différent ; l'atmosphère conditionne aussi l'adsorption de contaminants. Vue hors grille dans 2 mesures v2. | R1 |
| **Modèle de calcul de l'énergie de surface (Owens-Wendt, Wu, van Oss-Chaudhury-Good) et liquides utilisés**<br/>`surface_energy_model` |  | traitement des données | Les modèles découpent différemment l'énergie de surface en composantes et donnent des valeurs différentes pour les mêmes angles ; le choix des liquides et de leurs composantes de référence doit accompagner le résultat. | R1 |

<details>
<summary>Ce que chaque source apporte (2)</summary>

- **R1** : Protocole de référence de la goutte posée : mesurer les angles d'avancée et de recul (goutte qui grossit puis se rétracte) plutôt qu'un angle statique, minimiser les erreurs aléatoires et systématiques, répéter sur plusieurs zones.
- **R2** : Propose de définir hydrophilie et hydrophobie par l'angle de recul (≈ 90°) plutôt que par l'angle statique, et rappelle le rôle de la tension de surface de l'eau.

</details>
