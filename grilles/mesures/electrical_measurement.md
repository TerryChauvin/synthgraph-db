<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/electrical_measurement.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/electrical_measurement.md">Español</a></p>

# Mesures électriques en courant continu : résistance de couche, résistivité, conductivité, effet Hall

`electrical_measurement` · [Retour aux grilles de mesure](README.md)

> Mesure la résistivité, la conductivité et l'effet Hall en courant continu.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 5 recommandés |
| **Sources** | 3, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Smits F. M., Measurement of sheet resistivities with the four-point probe, Bell System Technical Journal 37 (1958) 711–718. | article fondateur | [DOI](https://doi.org/10.1002/j.1538-7305.1958.tb03883.x) | pas encore |
| R2 | van der Pauw L. J., A method of measuring specific resistivity and Hall effect of discs of arbitrary shape, Philips Research Reports 13 (1958) 1–9. | article fondateur | sans lien | pas encore |
| R3 | Naftaly M. et al., Sheet resistance measurements of conductive thin films: a comparison of techniques, Electronics 10 (2021) 960. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3390/electronics10080960) | pas encore |

## Explication

On fait passer un courant connu dans un film, une pastille ou un échantillon massif et l'on mesure une tension entre des contacts. La méthode à quatre pointes alignées et la méthode de van der Pauw éliminent les résistances de contact et donnent la résistance de couche, convertie en résistivité par l'épaisseur ; des facteurs de correction tiennent compte de la taille finie de l'échantillon. Sous champ magnétique, la tension de Hall donne le type, la concentration et la mobilité des porteurs. Les résultats dépendent de la géométrie, de la qualité des contacts, de l'épaisseur utilisée, de la température et de l'atmosphère.

**Ce que la grille couvre.** Inclus : mesures à deux ou quatre pointes, van der Pauw, effet Hall, conductivité en fonction de la température, mesures sur pastilles pressées et films ; mesures I-V d'un échantillon sans dispositif. Exclus : l'impédance alternative (impedance_spectroscopy), les mesures en cellule électrochimique (electrochemistry), les caractéristiques d'un dispositif fini (transistor, photodétecteur, cellule : device_test), la résistance de couche par méthode sans contact (micro-onde, térahertz), signalée comme alternative par Naftaly et al.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Résistance de couche ou résistivité** `resistivity` | Ω/□ ; Ω·cm | Quatre pointes : Rs = (π/ln 2)·(V/I)·F avec le facteur de correction F ; van der Pauw : exp(−πRA/Rs) + exp(−πRB/Rs) = 1 ; ρ = Rs·t. | R1, R2 |
| **Conductivité électrique** `conductivity` | S/cm | σ = 1/ρ ; sur une pastille poreuse, conductivité apparente non corrigée de la porosité sauf mention. | R2 |
| **Type, concentration et mobilité des porteurs (effet Hall)** `carrier_transport` | cm⁻³ ; cm²/(V·s) | Coefficient de Hall RH = VH·t/(I·B), n = 1/(e·RH) (un seul type de porteur), mobilité µ = σ·\|RH\| ; le signe de RH donne le type. | R2 |
| **Énergie d'activation de la conduction** `activation_energy` | eV | Pente de ln σ en fonction de 1/T sur un domaine sans transition. | R2 |

## Réglages

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Méthode (deux pointes, quatre pointes alignées, van der Pauw, barre de Hall, mesure sans contact)**<br/>`probe_configuration` |  | acquisition | La mesure à deux pointes inclut les résistances de contact et de fils, qui peuvent dominer pour un échantillon conducteur ; les méthodes à quatre contacts les éliminent. La méthode fixe aussi les facteurs de correction applicables. Citée dans la mesure v2. | R1, R2, R3 |
| **Géométrie de l'échantillon (forme, dimensions latérales) et position des contacts**<br/>`specimen_geometry` | mm | échantillon | La résistance de couche d'un échantillon fini se calcule avec un facteur de correction qui dépend du rapport entre l'espacement des pointes et les dimensions de l'échantillon (Smits) ; la méthode de van der Pauw exige des contacts petits, en périphérie, sur un échantillon sans trou. | R1, R2 |
| **Épaisseur utilisée pour passer de la résistance de couche à la résistivité, et sa méthode de mesure (profilomètre, coupe MEB, micromètre)**<br/>`thickness_used` | nm | traitement des données | ρ = Rs·t : une épaisseur mal mesurée (rugosité, porosité du film) se reporte entièrement sur la conductivité ; sur une pastille pressée, la porosité abaisse la conductivité apparente. Citée dans la mesure v2. | R2, R3 |
| **Contacts : nature (Au, Ag, In, pâte d'argent), dépôt, caractère ohmique vérifié (I-V linéaire)**<br/>`electrode_contacts` |  | échantillon | Un contact redresseur (barrière de Schottky) rend la tension non proportionnelle au courant et fausse la résistivité, surtout sur les semi-conducteurs peu dopés ; on vérifie la linéarité I-V dans les deux sens de courant avant la mesure. | R2 |
| **Température de mesure (et programme si σ(T))**<br/>`measurement_temperature` | K | acquisition | La conductivité d'un semi-conducteur ou d'un conducteur ionique dépend exponentiellement de la température ; celle d'un métal varie linéairement. Une valeur sans température n'est pas comparable. Citée dans la mesure v2. | R2 |
| **Effet Hall : champ magnétique appliqué et inversion de champ**<br/>`magnetic_field`<br/>*seulement si : mesure d'effet Hall* | T | acquisition | La tension de Hall est proportionnelle au champ ; l'inversion du champ et du courant élimine la tension de désalignement des contacts. Sans le champ, la concentration et la mobilité ne se calculent pas. | R2 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Espacement des pointes et rayon de leurs extrémités**<br/>`probe_spacing` | mm | instrument | La relation ρs = (π/ln 2)·V/I ne vaut que pour un film mince infini ; dès que l'épaisseur ou la taille de l'échantillon n'est pas grande devant l'espacement, un facteur de correction fondé sur cet espacement est nécessaire. | R1 |
| **Courant injecté (ou tension appliquée) et inversion de polarité**<br/>`source_current` | A | acquisition | Un courant trop fort échauffe l'échantillon et change sa résistance ; l'inversion de polarité élimine les tensions thermoélectriques. Le courant conditionne aussi le rapport signal/bruit pour les échantillons très résistifs. | R1 |
| **Facteurs de correction appliqués (taille finie, épaisseur, position) et leur source**<br/>`geometric_correction_factor` |  | traitement des données | Smits a tabulé les facteurs pour des échantillons rectangulaires et circulaires ; leur omission peut surestimer la résistance de couche de plusieurs dizaines de pour-cent sur un petit échantillon. Il faut dire lequel est appliqué. | R1 |
| **Atmosphère et humidité de mesure (air, vide, gaz inerte)**<br/>`atmosphere` |  | acquisition | Les oxydes semi-conducteurs, les polymères conducteurs et les matériaux carbonés échangent de l'oxygène ou de l'eau avec l'air, ce qui change leur conductivité de surface ; c'est le principe même des capteurs de gaz. | R3 |
| **Préparation : pressage d'une pastille (pression, densité relative), film (substrat, recuit), nettoyage**<br/>`sample_preparation` |  | échantillon | La conductivité d'une pastille pressée de poudre est dominée par les contacts entre grains et augmente avec la pression de pressage ; celle d'un film dépend du substrat et du recuit. Ces informations sont nécessaires pour comparer des valeurs. | R3 |

<details>
<summary>Ce que chaque source apporte (3)</summary>

- **R1** : Facteurs de correction géométrique de la sonde à quatre pointes pour des échantillons rectangulaires et circulaires de taille finie.
- **R2** : Méthode de van der Pauw : résistivité et effet Hall d'un échantillon plat de forme quelconque à partir de deux résistances, à condition que l'épaisseur soit uniforme et petite devant les dimensions latérales et que les contacts soient petits et en périphérie.
- **R3** : Compare sonde à quatre pointes, résonateur micro-onde et spectroscopie térahertz sur les mêmes films minces : les résistances de couche concordent quand chaque méthode est bien appliquée.

</details>
