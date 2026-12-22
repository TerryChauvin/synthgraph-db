<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/rheometry.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/rheometry.md">Español</a></p>

# Rhéométrie rotative et oscillatoire (viscosité, modules viscoélastiques, seuil d'écoulement)

`rheometry` · [Retour aux grilles de mesure](README.md)

> Mesure la viscosité et l'élasticité d'une suspension, d'un gel ou d'une pâte.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 5 recommandés |
| **Sources** | 2, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Mezger T. G., The Rheology Handbook: for users of rotational and oscillatory rheometers, 5e édition, Vincentz Network, 2020. | livre de référence | [DOI](https://doi.org/10.1515/9783748603702) | pas encore |
| R2 | Ewoldt R. H., Johnston M. T., Caretta L. M., Experimental challenges of shear rheology: how to avoid bad data, in Spagnolie S. (dir.), Complex Fluids in Biological Systems, Springer, 2015. | revue | [DOI](https://doi.org/10.1007/978-1-4939-2065-5_6) | pas encore |

## Explication

Un rhéomètre impose une vitesse de cisaillement (ou une contrainte) à l'échantillon placé dans une géométrie connue (cône-plan, plan-plan, cylindres coaxiaux) et mesure le couple (ou la vitesse). En écoulement continu, on obtient la viscosité en fonction de la vitesse de cisaillement ; en oscillation, les modules de conservation G′ et de perte G″ en fonction de l'amplitude et de la fréquence, d'où le domaine viscoélastique linéaire, le caractère gel ou liquide et le seuil d'écoulement. Les mesures sont sensibles au glissement aux parois, à l'évaporation, à l'histoire de cisaillement et aux limites de couple et d'inertie de l'appareil.

**Ce que la grille couvre.** Inclus : courbes d'écoulement, balayages en amplitude et en fréquence, fluage et recouvrance, thixotropie, suivi de gélification en temps ou en température, encres d'impression, suspensions de nanofeuillets, hydrogels. Exclus : les essais mécaniques sur solides (mechanical_test), la viscosité capillaire d'une solution de polymère pour la masse molaire (chromatography_ms ou mesure dédiée).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Viscosité (à vitesse de cisaillement donnée, à cisaillement nul)** `viscosity` | Pa·s | η = τ/γ̇ au régime stationnaire ; viscosité à cisaillement nul par extrapolation d'un modèle (Cross, Carreau). | R1 |
| **Modules de conservation G′ et de perte G″ (et tan δ)** `viscoelastic_modulus` | Pa | Réponse en oscillation dans le domaine linéaire, à fréquence et amplitude déclarées ; gel si G′ > G″ et peu dépendant de la fréquence. | R1 |
| **Seuil d'écoulement** `yield_stress` | Pa | Ajustement Herschel-Bulkley de la courbe d'écoulement, fin du domaine linéaire ou croisement G′ = G″ en balayage d'amplitude ; préciser la méthode. | R1 |

## Réglages

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type d'essai (écoulement continu, balayage d'amplitude, balayage de fréquence, fluage, rampe de température, thixotropie)**<br/>`rheology_test_mode` |  | acquisition | Chaque essai donne une grandeur différente : la viscosité d'écoulement continu et la viscosité complexe d'oscillation ne coïncident que pour certains fluides (règle de Cox-Merz) ; un module G′ n'a de sens que dans le domaine linéaire repéré par un balayage d'amplitude. | R1 |
| **Géométrie de mesure (cône-plan : diamètre, angle ; plan-plan : diamètre, entrefer ; Couette) et état de surface**<br/>`specimen_geometry` | mm | instrument | La géométrie fixe le champ de cisaillement (homogène en cône-plan, variable en plan-plan) et le volume ; un entrefer trop faible devant la taille des particules ou des agrégats fausse la mesure, et des surfaces lisses favorisent le glissement aux parois des suspensions et des gels. Citée dans la mesure v2. | R2, R1 |
| **Domaine balayé (vitesses de cisaillement, fréquences, amplitudes) et nombre de points**<br/>`scan_range` | s⁻¹ ; rad/s | acquisition | Aux faibles vitesses, le couple mesuré peut tomber sous la résolution de l'appareil et créer un faux rhéofluidifiant ; aux fortes vitesses, inertie, instabilités et éjection de l'échantillon créent un faux rhéoépaississant (Ewoldt et al.). Le domaine doit rester dans les limites de l'appareil. Cité dans la mesure v2. | R2 |
| **Amplitude de déformation ou de contrainte des essais oscillatoires et domaine linéaire repéré**<br/>`strain_amplitude`<br/>*seulement si : mesure oscillatoire* | % | acquisition | Au-delà du domaine viscoélastique linéaire, G′ et G″ dépendent de l'amplitude et la structure du gel est détruite ; le balayage en fréquence doit se faire à une amplitude choisie dans ce domaine. | R1 |
| **Température de mesure et régulation (Peltier, bain)**<br/>`measurement_temperature` | °C | acquisition | La viscosité des liquides baisse de quelques pour-cent par degré ; la gélification thermosensible (gélatine, poloxamères) se produit sur quelques degrés. Citée dans la mesure v2. | R1 |
| **Concentration ou fraction volumique de l'échantillon (et milieu)**<br/>`mass_concentration` | % massique | échantillon | La viscosité d'une suspension croît très fortement à l'approche de la fraction d'empilement ; celle d'une dispersion de nanofeuillets dépend aussi de leur taille et de leur exfoliation. Citée dans la mesure v2. | R1 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mise en place et histoire de cisaillement (précisaillement, temps de repos, chargement)**<br/>`preshear_protocol` | s | échantillon | Les matériaux thixotropes gardent la mémoire du chargement ; un précisaillement suivi d'un repos fixé efface cette histoire et rend les essais répétables. | R1, R2 |
| **Limitation de l'évaporation (piège à solvant, huile de garde, couvercle)**<br/>`evaporation_control` |  | acquisition | L'évaporation au bord de la géométrie forme une peau qui augmente le couple et fausse G′ dans le temps, surtout en plan-plan et pour les essais longs ; Ewoldt et al. la classent parmi les artefacts courants. | R2 |
| **Durée de mesure par point (temps d'intégration, critère de régime stationnaire)**<br/>`equilibration_interval` | s | acquisition | En écoulement, un point lu avant le régime stationnaire sous-estime ou surestime la viscosité d'un fluide structuré ; à basse fréquence, plusieurs cycles sont nécessaires. | R2 |
| **Rhéomètre (type à contrainte ou à déformation imposée, couple minimal, inertie)**<br/>`instrument_model` |  | instrument | Les limites basses de couple et l'inertie de l'appareil définissent la fenêtre de mesure valable ; Ewoldt et al. proposent de tracer ces limites sur les courbes pour repérer les données hors fenêtre. | R2 |
| **Modèle ajusté (loi de puissance, Herschel-Bulkley, Cross, Carreau) et domaine d'ajustement**<br/>`fitting` |  | traitement des données | Indice d'écoulement, consistance et seuil d'écoulement dépendent du modèle et du domaine ; un seuil tiré d'un ajustement Herschel-Bulkley et un seuil tiré du croisement G′ = G″ ne sont pas la même grandeur. | R1 |

<details>
<summary>Ce que chaque source apporte (2)</summary>

- **R1** : Manuel de référence des essais rotatifs et oscillatoires : géométries de mesure, balayages en amplitude et en fréquence, domaine viscoélastique linéaire, fluage et relaxation, guide de choix des essais.
- **R2** : Montre comment la résolution de l'appareil à faible vitesse et les écoulements non idéaux à forte vitesse font apparaître à tort un comportement rhéofluidifiant ou rhéoépaississant ; limites de couple, d'inertie, de glissement et d'évaporation.

</details>
