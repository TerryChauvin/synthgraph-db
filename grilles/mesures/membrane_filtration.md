<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/membrane_filtration.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/membrane_filtration.md">Español</a></p>

# Essai de filtration ou de perméation d'une membrane (flux, perméance, rejet, colmatage)

`membrane_filtration` · [Retour aux grilles de mesure](README.md)

> Mesure le débit et le rejet d'une membrane.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 9 essentiels, 3 recommandés |
| **Sources** | 2, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Koros W. J., Ma Y. H., Shimidzu T., Terminology for membranes and membrane processes (IUPAC Recommendations 1996), Pure and Applied Chemistry 68 (1996) 1479–1489. | recommandation | [DOI](https://doi.org/10.1351/pac199668071479) | pas encore |
| R2 | Tiraferri A., Malaguti M., Mohamed M., Giagnorio M., Aschmoneit F., Standardizing practices and flux predictions in membrane science via simplified equations and membrane characterization, npj Clean Water 6 (2023) 58. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/s41545-023-00270-w) | pas encore |

## Explication

Une membrane d'aire connue est placée dans une cellule (frontale agitée ou tangentielle) et alimentée par de l'eau pure ou une solution sous une pression transmembranaire donnée ; on mesure le débit de perméat (flux, puis perméance rapportée à la pression) et la concentration du soluté dans l'alimentation et le perméat (rejet). Les performances dépendent de la compaction préalable, de la polarisation de concentration à la surface (agitation ou vitesse tangentielle), de la composition de l'alimentation et de la température.

**Ce que la grille couvre.** Inclus : ultrafiltration, nanofiltration, osmose inverse et directe, microfiltration, séparation huile-eau, perméation de gaz au travers de membranes denses si le corpus en contient (mêmes notions de perméance et de sélectivité), essais de colmatage et de nettoyage. Exclus : l'adsorption sur une membrane sans écoulement (adsorption_test) ; la caractérisation structurale de la membrane (SEM, contact_angle, BET).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Flux et perméance à l'eau pure ou à la solution** `water_flux` | L/(m²·h) ; L/(m²·h·bar) | J = V/(A·Δt) ; perméance = J/ΔP (ou J/(ΔP − Δπ)) après compaction, à la température déclarée. | R1, R2 |
| **Rejet ou taux d'élimination d'un soluté** `removal_rate` | % | R = 100·(1 − Cp/Cf) (rejet observé) ; préciser la définition de Cf et l'hydrodynamique. | R1 |
| **Taux de récupération de flux et stabilité du flux dans le temps** `retention_stability` | % | Flux d'eau pure après colmatage et nettoyage rapporté au flux initial ; ou flux à t rapporté au flux initial. | R2 |

## Réglages

### Essentiels (9)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Cellule et mode de filtration (frontale agitée, tangentielle ; fabricant, volume)**<br/>`device_architecture` |  | instrument | En mode frontal, la polarisation de concentration et le colmatage s'accumulent et le flux décroît dans le temps ; en tangentiel, la vitesse d'écoulement les limite. Le volume mort de la cellule et l'adsorption du soluté faussent le rejet en mode frontal (Tiraferri et al.). Citée dans les 2 mesures v2. | R2, R1 |
| **Surface active de membrane**<br/>`active_area` | cm² | échantillon | Le flux est le débit rapporté à la surface ; la surface réellement exposée (joint compris) peut différer de la surface du coupon. Citée dans les 2 mesures v2. | R1 |
| **Conditionnement et compaction (mouillage, pression et durée de précompaction jusqu'à flux stable)**<br/>`pretreatment` |  | acquisition | Une membrane polymère se comprime sous pression les premières heures et son flux baisse ; une mesure sans précompaction surestime la perméance. Le mouillage préalable (éthanol, eau) ouvre les pores des membranes hydrophobes. Cité dans les 2 mesures v2. | R2 |
| **Pression transmembranaire**<br/>`operating_pressure` | bar | acquisition | Le flux d'eau est proportionnel à la pression effective (moins la pression osmotique pour une solution salée) ; Tiraferri et al. recommandent de publier la perméance (flux/pression) plutôt que le flux brut. Absente dans les 2 mesures v2, alors qu'un flux sans pression n'est pas comparable. | R2, R1 |
| **Composition de l'alimentation (soluté, concentration, pH, sels de fond, eau réelle ou synthétique)**<br/>`feed_solution` |  | acquisition | Le rejet d'un sel dépend de sa valence et de la concentration (exclusion de Donnan), celui d'une molécule organique de sa taille et de sa charge ; un rejet mesuré avec un seul sel ne se transpose pas à un mélange. Citée dans les 2 mesures v2. | R2 |
| **Hydrodynamique côté alimentation : vitesse d'agitation (frontal) ou vitesse tangentielle et débit de recirculation**<br/>`agitation` | rpm ; m/s | acquisition | La polarisation de concentration augmente la concentration à la surface et abaisse le rejet observé ainsi que le flux ; elle est contrôlée par l'agitation ou la vitesse tangentielle, qu'il faut donc déclarer. | R2, R1 |
| **Température de l'alimentation**<br/>`temperature` | °C | acquisition | La viscosité de l'eau varie de ≈ 2 % par degré vers 25 °C, et le flux avec elle ; les perméances sont souvent normalisées à 25 °C. | R2 |
| **Dosage dans l'alimentation et le perméat (conductimétrie, UV-visible, COT, HPLC)**<br/>`concentration_assay` |  | traitement des données | Le rejet se calcule à partir de deux concentrations ; la méthode de dosage et sa limite de quantification bornent le rejet mesurable (un rejet de 99,9 % exige un dosage précis aux faibles concentrations). Cité dans les 2 mesures v2. | R1 |
| **Définition des grandeurs : flux, perméance, rejet observé ou réel, concentration d'alimentation de référence (initiale, moyenne)**<br/>`rejection_definition` |  | traitement des données | Le rejet observé 1 − Cp/Cf diffère du rejet réel corrigé de la polarisation ; en frontal, Cf change au cours de l'essai. Koros et al. donnent la terminologie IUPAC ; la définition doit accompagner chaque valeur. | R1, R2 |

### Recommandés (3)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Collecte du perméat : durée ou volume, taux de récupération, instant après stabilisation**<br/>`permeate_sampling` |  | acquisition | Au début de la filtration, l'adsorption du soluté sur la membrane donne des rejets transitoirement élevés ; un taux de récupération élevé en frontal concentre l'alimentation et abaisse le rejet. | R2 |
| **Essai de colmatage : agent colmatant et concentration, durée, nettoyage, cycles, calcul du taux de récupération de flux**<br/>`fouling_protocol` |  | acquisition | Le taux de récupération de flux dépend du colmatant (BSA, acide humique, huile), de la durée et du nettoyage ; sans protocole, deux valeurs « anticolmatantes » ne se comparent pas. | R2 |
| **Nombre de coupons de membrane testés**<br/>`replicates` |  | acquisition | Les membranes de laboratoire varient d'un coupon à l'autre (défauts, épaisseur) ; une moyenne sur plusieurs coupons donne l'incertitude réelle. | R2 |

<details>
<summary>Ce que chaque source apporte (2)</summary>

- **R1** : Terminologie IUPAC des membranes : flux, perméance, perméabilité, rejet, facteur de séparation, polarisation de concentration ; base des définitions de la grille.
- **R2** : Plaide pour rapporter la perméance plutôt que le flux brut et le rejet observé, propose des équations simplifiées de flux et de perméabilité au sel et renvoie à la base ouverte Open Membrane Database pour des données comparables.

</details>
