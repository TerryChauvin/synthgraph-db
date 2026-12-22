<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/mechanical_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/mechanical_test.md">Español</a></p>

# Essais mécaniques : traction, compression, flexion, dureté, nanoindentation

`mechanical_test` · [Retour aux grilles de mesure](README.md)

> Mesure la rigidité, la résistance et la dureté (traction, compression, indentation).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 2 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | ISO 527-1:2019, Plastics — Determination of tensile properties — Part 1: General principles, 3e édition, 2019. | norme | [lien](https://www.iso.org/standard/527-1) | pas encore |
| R2 | ASTM C1161-18(2023), Standard Test Method for Flexural Strength of Advanced Ceramics at Ambient Temperature, ASTM International, 2023. | norme | [lien](https://store.astm.org/c1161-18r23.html) | pas encore |
| R3 | Oliver W. C., Pharr G. M., An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments, Journal of Materials Research 7 (1992) 1564–1583. | article fondateur | [DOI](https://doi.org/10.1557/JMR.1992.1564) | pas encore |
| R4 | ISO 6507-1:2023, Metallic materials — Vickers hardness test — Part 1: Test method, 2023. | norme | [lien](https://scc-ccn.ca/standardsdb/standards/8184850) | pas encore |

## Explication

On applique à une éprouvette une sollicitation contrôlée (déplacement ou force) et l'on enregistre la force et la déformation : traction, compression ou flexion jusqu'à rupture donnent module, limite d'élasticité, résistance et allongement ; l'indentation (Vickers, Berkovich) donne la dureté et, en nanoindentation instrumentée, le module réduit par la méthode d'Oliver et Pharr. Les résultats dépendent de la géométrie de l'éprouvette, de la vitesse, de l'état de surface, des défauts et de l'humidité, d'où l'intérêt des normes et des répétitions.

**Ce que la grille couvre.** Inclus : essais quasi statiques de traction, compression, flexion trois et quatre points, cisaillement, dureté Vickers, Knoop, Brinell, Shore, nanoindentation, ténacité par indentation ou entaille, essais sur films (gonflement, traction de membranes autoportées), compression d'aérogels et de mousses. Exclus : la rhéologie des fluides et des gels mous (rheometry), l'analyse mécanique dynamique en température si elle sert à une transition thermique (à rapprocher de TGA/DSC), la tribologie.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Module d'élasticité (Young, en flexion, réduit en indentation)** `elastic_modulus` | GPa | Pente de la partie linéaire contrainte-déformation dans le domaine déclaré ; en nanoindentation, Er = (√π/2β)·S/√A à partir de la raideur de décharge S (Oliver-Pharr), puis E avec le coefficient de Poisson supposé. | R1, R3 |
| **Résistance (traction, compression, flexion) ou limite d'élasticité** `strength` | MPa | Force maximale rapportée à la section ; flexion quatre points : σ = 3F(L − Li)/(2bd²) pour la configuration 1/4 ; préciser le mode et la norme. | R2, R1 |
| **Dureté (Vickers, nanoindentation)** `hardness` | GPa ; HV | Vickers : HV = 0,1891·F/d² (F en N, d en mm) ; nanoindentation : H = Pmax/Ac avec l'aire de contact de la fonction d'aire. | R4, R3 |
| **Autre propriété mécanique (allongement à la rupture, ténacité, énergie de rupture, module de Weibull)** `mechanical` |  | Allongement à rupture sur l'extensomètre ; ténacité par indentation ou entaille selon le modèle déclaré ; module de Weibull par ajustement des probabilités de rupture. | R2, R1 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type d'essai (traction, compression, flexion 3 ou 4 points, dureté Vickers, nanoindentation, ténacité)**<br/>`mechanical_test_mode` |  | acquisition | La résistance d'une céramique en flexion trois points est nettement plus élevée qu'en quatre points (ASTM C1161), car le volume sous contrainte maximale est plus petit ; une « résistance mécanique » sans mode d'essai n'est donc pas comparable. Vu hors grille (method) dans 1 mesure v2. | R2, R1 |
| **Norme suivie (ISO 527, ASTM D638, ASTM C1161, ISO 6507, ISO 14577…)**<br/>`standard` |  | acquisition | Une norme fixe ensemble la géométrie, la vitesse, le conditionnement et le calcul ; la citer rend l'essai reproductible en une ligne. Citée dans 1 mesure v2 sur 2. | R1, R2, R4 |
| **Géométrie et dimensions de l'éprouvette (haltère, barreau, cylindre, film), longueur utile, portées**<br/>`specimen_geometry` | mm | échantillon | La section entre dans le calcul de la contrainte et la longueur utile dans celui de la déformation ; en flexion, les portées entrent dans la formule de la contrainte. Les effets d'échelle (volume sous contrainte) changent la résistance des matériaux fragiles. Citée dans les 2 mesures v2. | R1, R2 |
| **Vitesse d'essai (déplacement de traverse, vitesse de déformation, vitesse de chargement)**<br/>`loading_rate`<br/>*seulement si : essai de traction, compression ou flexion* | mm/min | acquisition | Les polymères et les gels sont viscoélastiques : module et résistance augmentent avec la vitesse ; les verres et oxydes subissent une propagation lente des fissures à faible vitesse en présence d'humidité. Citée dans les 2 mesures v2. | R1, R2 |
| **Préparation des éprouvettes (moulage, découpe, usinage, polissage, chanfreinage des arêtes) et conditionnement (température, humidité, durée)**<br/>`sample_preparation` |  | échantillon | Les défauts de surface et d'arête amorcent la rupture des matériaux fragiles ; le polissage est indispensable en indentation ; les polymères et les matériaux hydrophiles doivent être conditionnés en humidité, qui les plastifie. Vue hors grille dans 1 mesure v2. | R2, R1 |
| **Mesure de la déformation (extensomètre, corrélation d'images, déplacement de traverse corrigé de la complaisance)**<br/>`strain_measurement`<br/>*seulement si : essai de traction, compression ou flexion* |  | instrument | Le déplacement de traverse inclut la complaisance de la machine et des mors : un module calculé avec lui est sous-estimé, parfois d'un facteur important pour des matériaux rigides. La norme ISO 527 impose un extensomètre pour le module. | R1 |
| **Indentation : charge maximale, durée de maintien, profondeur, vitesse de charge-décharge**<br/>`indentation_load`<br/>*seulement si : indentation ou dureté* | mN | acquisition | La dureté dépend de la charge (effet de taille d'indentation) et le maintien laisse le fluage s'exprimer avant la décharge ; sur un film, une indentation trop profonde devant l'épaisseur fait intervenir le substrat. ISO 6507 fixe les domaines de force du Vickers. | R3, R4 |
| **Indenteur (Vickers, Berkovich, Knoop, sphère) et calibration de sa fonction d'aire et de la complaisance du bâti**<br/>`indenter_geometry`<br/>*seulement si : indentation ou dureté* |  | étalonnage | La méthode d'Oliver et Pharr tire l'aire de contact de la profondeur via la fonction d'aire calibrée sur silice fondue ; une pointe usée non recalibrée fausse dureté et module à faible profondeur. | R3 |
| **Épaisseur ou section utilisée dans le calcul (film, membrane, fibre) et sa mesure**<br/>`thickness_used`<br/>*seulement si : film ou revêtement* | µm | traitement des données | Pour un film ou une membrane, une erreur d'épaisseur se reporte directement sur la contrainte et le module ; la mesure (micromètre, MEB, profilomètre) doit être dite. Vue hors grille dans 1 mesure v2. | R1 |
| **Nombre d'éprouvettes ou d'indentations et statistique (moyenne, écart-type, Weibull)**<br/>`replicates` |  | acquisition | La résistance des matériaux fragiles est dispersée et se décrit par une statistique de Weibull sur un nombre suffisant d'éprouvettes ; une valeur sur une ou deux éprouvettes ne permet pas de comparer deux matériaux. Vu hors grille dans les 2 mesures v2. | R2, R1 |

### Recommandés (2)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Domaine de déformation ou de contrainte retenu pour le module, définition de la limite d'élasticité (0,2 %) et du critère de rupture**<br/>`modulus_fit_range` |  | traitement des données | Le module en traction des plastiques se calcule par la norme entre 0,05 et 0,25 % de déformation ; un autre domaine donne une autre valeur. La résistance d'une mousse ou d'un aérogel en compression n'a pas de pic de rupture : la contrainte à x % de déformation doit être définie. | R1 |
| **Température et humidité d'essai**<br/>`measurement_temperature` | °C ; %HR | acquisition | Le module des polymères chute près de la transition vitreuse et l'eau plastifie les polyamides, les hydrogels et les composites biosourcés ; l'humidité abaisse la résistance des verres et des oxydes (ASTM C1161). | R2, R1 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Principes de l'essai de traction des plastiques et composites : éprouvettes normalisées, vitesse d'essai, calcul de la résistance, du module et de l'allongement.
- **R2** : Flexion trois et quatre points des céramiques sur barreaux 3 × 4 × 45–50 mm : la résistance en flexion trois points est nettement plus élevée qu'en quatre points ; l'humidité abaisse la résistance des oxydes et des verres.
- **R3** : Méthode d'Oliver et Pharr : dureté et module réduit tirés de la courbe de décharge (raideur de contact, profondeur de contact, fonction d'aire de l'indenteur Berkovich).
- **R4** : Essai de dureté Vickers (diagonales de 0,020 à 1,400 mm), domaines de force ; renvoie à l'ISO 14577 pour les indentations plus petites (instrumentées).

</details>
