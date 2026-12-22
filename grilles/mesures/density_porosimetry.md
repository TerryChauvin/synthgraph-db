<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/density_porosimetry.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/density_porosimetry.md">Español</a></p>

# Masse volumique et porosité : pycnométrie à gaz, poussée d'Archimède, porosimétrie au mercure, densité géométrique

`density_porosimetry` · [Retour aux grilles de mesure](README.md)

> Mesure la masse volumique et les gros pores (hélium, Archimède, mercure).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 7 recommandés |
| **Sources** | 3, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | ISO 15901-1:2016, Evaluation of pore size distribution and porosity of solid materials by mercury porosimetry and gas adsorption — Part 1: Mercury porosimetry, 2e édition, 2016. | norme | [lien](https://www.iso.org/standard/56005.html) | pas encore |
| R2 | ISO 12154:2014, Determination of density by volumetric displacement — Skeleton density by gas pycnometry, 1re édition, 2014. | norme | [lien](https://www.iso.org/standard/54731.html) | pas encore |
| R3 | ASTM B962-23, Standard Test Methods for Density of Compacted or Sintered Powder Metallurgy (PM) Products Using Archimedes' Principle, ASTM International, 2023. | norme | [lien](https://store.astm.org/b0962-23.html) | pas encore |

## Explication

Plusieurs mesures complémentaires donnent les masses volumiques d'un solide selon le volume pris en compte : la pycnométrie à hélium mesure le volume de squelette (pores fermés compris), la poussée d'Archimède dans un liquide donne la masse volumique apparente d'une pièce et sa porosité ouverte, la porosimétrie au mercure fait pénétrer le mercure non mouillant dans les pores sous une pression croissante et donne la distribution des tailles d'entrée des pores (≈ 4 nm à plusieurs centaines de µm) par l'équation de Washburn, ainsi que la masse volumique apparente. Le rapport entre ces masses volumiques et la masse volumique théorique donne la densité relative et la porosité.

**Ce que la grille couvre.** Inclus : pycnométrie à gaz (He, N2), méthode d'Archimède (eau, éthanol, xylène, avec ou sans imprégnation), masse volumique géométrique (masse/volume mesuré), masse volumique tassée ou en vrac d'une poudre, porosimétrie au mercure (intrusion-extrusion). Exclus : la physisorption de gaz (BET), qui couvre micro- et mésopores ; l'imagerie de la porosité (SEM, tomographie). La densité relative d'une céramique frittée relève d'ici, la masse volumique théorique cristallographique est une donnée de calcul (theoretical_density).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Masse volumique (squelette, apparente, en vrac, tassée) ou densité relative** `density` | g/cm³ | Masse divisée par le volume mesuré : volume de squelette (pycnométrie He), volume apparent (Archimède : ρ = m_sec·ρ_liq/(m_sat − m_imm)), volume d'enveloppe (géométrique ou mercure à basse pression). Densité relative = ρ/ρ_théorique ; préciser laquelle. | R2, R3, R1 |
| **Porosité totale, ouverte ou fermée** `porosity` | % | Totale : 1 − ρ_apparente/ρ_théorique ; ouverte (Archimède) : (m_sat − m_sec)/(m_sat − m_imm) ; ou volume de mercure introduit rapporté au volume apparent. La porosité fermée est la différence entre totale et ouverte. | R3, R1 |
| **Volume poreux introduit (porosimétrie Hg)** `pore_volume_total` | cm³/g | Volume de mercure introduit entre la pression de remplissage et la pression maximale, par gramme ; exclut les pores plus petits que le diamètre accessible et peut inclure les vides interparticulaires d'une poudre. | R1 |
| **Diamètre d'entrée de pore (mode ou médiane de la distribution Hg)** `pore_diameter` | µm | Équation de Washburn d = −4γ cos θ / p appliquée à la courbe d'intrusion ; diamètre d'entrée (col) et non de cavité, d'où l'hystérésis intrusion-extrusion. | R1 |

## Réglages

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Méthode de mesure (pycnométrie He, Archimède, géométrique, porosimétrie Hg, masse volumique tassée)**<br/>`density_principle` |  | acquisition | Chaque méthode mesure un volume différent : squelette (pycnométrie), apparent incluant pores fermés et ouverts selon l'imprégnation (Archimède), enveloppe (géométrique, mercure à basse pression). Une « densité » sans méthode ne peut pas être convertie en porosité. La seule mesure v2 de cette technique cite bien la méthode. | R1, R2, R3 |
| **Fluide de mesure (hélium, azote, eau, éthanol, mercure) et sa pureté**<br/>`probe_fluid` |  | instrument | L'hélium pénètre les pores les plus fins et donne le volume de squelette ; l'azote ou un liquide ne pénètrent pas les ultramicropores et donnent une masse volumique plus faible. En méthode d'Archimède, un liquide mouillant de faible tension de surface (éthanol, xylène) remplit mieux la porosité ouverte que l'eau ; sa masse volumique doit être connue à la température de mesure. | R2, R3 |
| **Préparation : séchage ou dégazage, forme (poudre, pastille, pièce frittée), état de surface**<br/>`sample_preparation` |  | échantillon | L'eau adsorbée ou un solvant résiduel faussent la masse et, en pycnométrie, dégazent pendant la mesure en faisant dériver le volume. Pour Archimède, la pièce doit être sèche, pesée, puis saturée et pesée immergée ; pour le mercure, l'échantillon est dégazé sous vide avant remplissage. La norme ISO 12154 consacre une section au prétraitement. | R2, R1 |
| **Porosimétrie Hg : domaine de pression (basse pression de remplissage, pression maximale) et nombre de points**<br/>`pressure_range`<br/>*seulement si : porosimétrie au mercure* | MPa | acquisition | La pression maximale fixe le plus petit diamètre accessible (≈ 4 nm à 400 MPa) ; la pression de remplissage initiale fixe le plus grand pore mesuré et la masse volumique apparente. Sous forte pression, certains matériaux se compriment, se fissurent ou s'effondrent, ouvrant des pores fermés : la norme ISO 15901-1 qualifie la méthode de comparative pour cette raison. | R1 |
| **Porosimétrie Hg : angle de contact et tension de surface du mercure utilisés dans l'équation de Washburn**<br/>`mercury_contact_angle_surface_tension`<br/>*seulement si : porosimétrie au mercure* | ° | traitement des données | Le diamètre d'entrée des pores se calcule par d = −4γ cos θ / p ; les valeurs usuelles (γ = 0,480–0,485 N/m, θ = 130–141°) changent le diamètre calculé de plus de 10 % d'un jeu à l'autre. Sans elles, une distribution de mercure n'est pas comparable à une autre. | R1 |
| **Masse volumique théorique prise comme référence (et sa source : maille, mélange, fiche)**<br/>`theoretical_density` | g/cm³ | traitement des données | La densité relative et la porosité totale se calculent par rapport à la masse volumique théorique ; pour une solution solide, un composite ou un matériau dopé, la valeur choisie (calculée sur la maille affinée, loi des mélanges, fiche) change le résultat de plusieurs pour-cent. Vue hors grille dans la mesure v2. | R1 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Imprégnation ou scellement des pores ouverts avant immersion (Archimède)**<br/>`pore_sealing` |  | échantillon | Sur une pièce à porosité ouverte, l'eau entre dans les pores de surface et la masse immergée surestime le volume de solide ; la norme ASTM B962 prescrit d'imprégner d'huile ou de sceller les pores, ou de peser la pièce saturée essuyée, pour séparer porosité ouverte et fermée. | R3 |
| **Température de mesure**<br/>`measurement_temperature` | °C | acquisition | La masse volumique du liquide d'immersion (eau : 0,9982 g/cm³ à 20 °C, 0,9970 à 25 °C) et le volume du gaz en pycnométrie dépendent de la température ; une erreur de quelques degrés change la troisième décimale de la masse volumique, ce qui compte pour une densité relative de 98 contre 99 %. Vue hors grille dans la mesure v2. | R2, R3 |
| **Pycnométrie : nombre de purges et de cycles, pression de remplissage, critère d'équilibre**<br/>`pycnometer_cycles` |  | acquisition | La mesure répète des cycles de détente jusqu'à stabilité du volume ; une poudre fine ou microporeuse qui retient de l'humidité donne un volume qui dérive au cours des cycles. Le nombre de cycles et le critère d'arrêt disent si la valeur est stabilisée. | R2 |
| **Étalonnage du volume de cellule (sphères étalons) et de la balance**<br/>`calibration` |  | étalonnage | La pycnométrie mesure une différence de volumes : l'étalonnage du volume de la cellule et du volume de référence avec une sphère de volume certifié conditionne l'exactitude. La norme ISO 12154 prévoit une procédure d'étalonnage. | R2 |
| **Porosimétrie Hg : temps d'équilibre par palier de pression**<br/>`equilibration_interval` | s | acquisition | L'intrusion dans des pores en bouteille d'encre ou dans un réseau étroit est lente ; un palier trop court déplace l'intrusion vers les hautes pressions et donc vers les petits diamètres. | R1 |
| **Porosimétrie Hg : correction de la compressibilité de l'échantillon et du blanc de cellule**<br/>`compressibility_correction` |  | traitement des données | À haute pression, la compression du mercure, de la cellule et de l'échantillon lui-même apparaît comme une fausse intrusion dans de petits pores ; le blanc de cellule et, si possible, une correction de compressibilité sont nécessaires (ISO 15901-1). | R1 |
| **Nombre de mesures ou de pièces mesurées**<br/>`replicates` |  | acquisition | La masse volumique d'une céramique frittée varie d'une pièce à l'autre ; une moyenne sur plusieurs pièces avec écart-type est nécessaire pour comparer deux conditions de frittage. | R3 |

<details>
<summary>Ce que chaque source apporte (3)</summary>

- **R1** : Norme de la porosimétrie au mercure (méthode de Ritter et Drake) : pression maximale ≈ 400 MPa soit ≈ 4 nm, caractère comparatif de la mesure (compression, rupture ou amalgame de l'échantillon), définitions des masses volumiques apparente, de squelette et de la porosité. Les parties 2 et 3 traitent des méso- et micropores par adsorption de gaz.
- **R2** : Norme de la pycnométrie à gaz : prétraitement et pesée de l'échantillon, mesure du volume de squelette, étalonnage, interférences (annexe).
- **R3** : Méthode d'Archimède pour les pièces à porosité ouverte : imprégnation ou scellement des pores de surface avant immersion, sans quoi l'eau pénètre et fausse le volume.

</details>
