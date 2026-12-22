<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/SBF_immersion.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/SBF_immersion.md">Español</a></p>

# Essai de bioactivité par immersion dans un fluide corporel simulé (SBF)

`SBF_immersion` · [Retour aux grilles de mesure](README.md)

> Teste si une couche d'apatite se forme dans un fluide proche du plasma humain.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 6 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Kokubo T., Takadama H., How useful is SBF in predicting in vivo bone bioactivity?, Biomaterials 27 (2006) 2907–2915. | article fondateur | [DOI](https://doi.org/10.1016/j.biomaterials.2006.01.017) | pas encore |
| R2 | ISO 23317:2014, Implants for surgery — In vitro evaluation for apatite-forming ability of implant materials (3e édition ; 4e édition 2025 : Simulated body fluid (SBF) preparation procedure and test method to detect apatite formation in SBF for initial screening of bone-contacting implant materials). | norme | [lien](https://www.iso.org/standard/54163.html) | pas encore |
| R3 | Bohner M., Lemaitre J., Can bioactivity be tested in vitro with SBF solution?, Biomaterials 30 (2009) 2175–2179. | revue | [DOI](https://doi.org/10.1016/j.biomaterials.2009.01.008) | pas encore |
| R4 | Maçon A. L. B. et al., A unified in vitro evaluation for apatite-forming ability of bioactive glasses and their variants, Journal of Materials Science: Materials in Medicine 26 (2015) 115. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1007/s10856-015-5403-9) | pas encore |

## Explication

Le matériau (pièce massive, pastille ou poudre) est immergé à 36,5–37 °C dans un fluide corporel simulé dont les concentrations ioniques sont proches de celles du plasma humain (SBF de Kokubo, tamponné au Tris à pH 7,40), pendant des durées allant de quelques heures à plusieurs semaines. On suit la formation d'une couche d'apatite à sa surface (DRX, FTIR, MEB-EDS) et l'évolution du pH et des concentrations en Ca, P, Si du fluide. L'essai repose sur la sursaturation du SBF vis-à-vis de l'apatite : préparation, rapport surface ou masse/volume, renouvellement et récipient changent le résultat, et sa valeur prédictive de la liaison à l'os est discutée.

**Ce que la grille couvre.** Inclus : immersion en SBF (c-SBF, r-SBF, m-SBF) de céramiques, verres bioactifs, ciments, revêtements, composites et poudres ; immersion en milieux voisins (tampon Tris, PBS, milieu de culture) quand l'article suit la même logique. Exclus : la dissolution d'un matériau pour la libération d'un principe actif (release_test), les essais cellulaires (biological_test).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Formation d'apatite (présence, échéance d'apparition, épaisseur, morphologie, Ca/P)** `apatite_formation` |  | Observation au MEB de sphérulites ou d'une couche continue, confirmée par DRX (raies à ≈ 26 et 32° 2θ Cu Kα) ou FTIR (doublet P–O) ; qualitative sauf mesure d'épaisseur. | R1, R2 |
| **pH du fluide au cours de l'immersion** `medium_ph` |  | Mesure au pH-mètre à température déclarée, à chaque échéance et avant renouvellement. | R1, R3 |
| **Concentrations en Ca, P, Si, alcalins du fluide au cours du temps** `solution_concentration` | mg/L | Dosage ICP-OES des prélèvements ; une baisse de Ca et P signe la précipitation de phosphate de calcium, une hausse traduit la dissolution du matériau. | R4 |

## Réglages

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Fluide d'immersion : recette (c-SBF de Kokubo, r-SBF, autre), concentrations ioniques, ordre de dissolution des réactifs, tampon**<br/>`test_medium` |  | acquisition | Le SBF est métastable : les variantes diffèrent par leurs concentrations en HCO3− et Cl−, et la sursaturation, donc la vitesse de précipitation, en dépend. L'ordre de dissolution des sels est imposé pour éviter une précipitation à la préparation (Kokubo et Takadama, ISO 23317). Cité dans les mesures v2. | R1, R2 |
| **pH initial du fluide et température à laquelle il est ajusté**<br/>`solution_ph` |  | acquisition | Le SBF est ajusté à pH 7,40 à 36,5 °C ; le pH du tampon Tris varie avec la température, si bien qu'un ajustement à l'ambiante donne un autre pH à 37 °C. La sursaturation en apatite croît fortement avec le pH. | R1, R2 |
| **Température d'immersion**<br/>`reaction_temperature` | °C | acquisition | La solubilité de l'apatite diminue quand la température augmente, si bien que la sursaturation et la vitesse de nucléation dépendent de la température ; la norme fixe 36,5 °C. Absente dans la mesure v2. | R2, R1 |
| **Durées d'immersion et échéances d'analyse**<br/>`reaction_time` | j | acquisition | La formation d'apatite est un critère cinétique : elle apparaît en quelques heures sur un verre 45S5, en plusieurs semaines sur d'autres matériaux ; les échéances doivent être données pour comparer. | R1 |
| **Volume de fluide et rapport à la surface (Vs = Sa/10) ou à la masse de poudre**<br/>`solution_volume` | mL | acquisition | La norme fixe le volume par rapport à la surface de l'éprouvette (Vs en mL = Sa en mm²/10) pour que le fluide ne s'appauvrisse pas en ions ; pour les poudres, dont la surface spécifique est grande, Maçon et al. proposent un rapport masse/volume fixé, car la norme pensée pour des pièces massives n'est pas adaptée. Absent dans la mesure v2. | R2, R4, R1 |
| **Forme, dimensions et surface de l'éprouvette (ou masse et granulométrie de la poudre)**<br/>`specimen_geometry` | mm² | échantillon | La surface conditionne le rapport surface/volume et la quantité d'ions échangés ; à composition égale, des poudres de granulométries différentes ne nucléent pas l'apatite au même rythme (Maçon et al.). L'édition 2025 de l'ISO 23317 restreint d'ailleurs l'essai normalisé aux matériaux massifs. | R4, R2 |
| **Renouvellement du fluide (fréquence) ou fluide statique**<br/>`medium_renewal` |  | acquisition | Sans renouvellement, la dissolution du matériau (Ca, Si, alcalins) élève le pH et modifie la sursaturation ; un renouvellement trop fréquent change aussi les conditions. La fréquence doit être dite pour interpréter les courbes de pH et de concentrations. | R3, R1 |
| **Méthodes de détection de l'apatite et de suivi du fluide (DRX, FTIR, MEB-EDS, ICP-OES du Ca, P, Si, pH-mètre)**<br/>`apatite_detection` |  | traitement des données | La DRX en incidence normale ne voit pas une couche d'apatite très mince ; le FTIR (bandes P–O à ≈ 560 et 600 cm⁻¹) et le MEB la détectent plus tôt. Le rapport Ca/P mesuré en EDS sur une couche mince est influencé par le substrat. Citée dans la mesure v2. | R1, R2 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Agitation (statique, orbitale : vitesse)**<br/>`agitation` | rpm | acquisition | Une poudre au fond d'un flacon statique n'échange pas avec tout le volume ; l'essai inter-laboratoires de Maçon et al. agite la solution pour rendre les résultats reproductibles. | R4 |
| **Récipient (polyéthylène, polystyrène ; jamais de verre) et fermeture**<br/>`sample_container` |  | instrument | Une surface de verre peut servir de site de nucléation d'apatite et appauvrir le fluide ; la norme impose des récipients en plastique fermés. | R2, R1 |
| **Pression partielle de CO2 au-dessus du fluide (récipient fermé, atmosphère contrôlée)**<br/>`co2_partial_pressure` | atm | acquisition | L'échange de CO2 avec l'air déplace le pH et la teneur en carbonate du fluide ; Bohner et Lemaitre recommandent d'imposer une pression partielle de CO2 d'environ 0,05 atm, en équilibre avec le sérum humain. | R3 |
| **Contrôle du fluide (filtration, absence de précipité, durée de stockage, concentrations vérifiées par dosage)**<br/>`sbf_stability_check` |  | étalonnage | Un SBF qui a précipité pendant le stockage n'a plus la sursaturation nominale ; Bohner et Lemaitre relèvent les solutions non filtrées et la préparation délicate parmi les faiblesses de l'essai. Un contrôle des concentrations avant usage le valide. | R3, R2 |
| **Traitement après immersion (rinçage à l'eau, séchage : température, durée)**<br/>`post_immersion_rinse` |  | échantillon | Un rinçage insuffisant laisse précipiter des sels du SBF au séchage (NaCl, phosphates) que l'on peut confondre avec une couche d'apatite ; un rinçage vigoureux peut l'arracher. Vu hors grille dans 1 mesure v2. | R2 |
| **Nombre d'éprouvettes par échéance**<br/>`replicates` |  | acquisition | La nucléation est hétérogène et aléatoire ; plusieurs éprouvettes par échéance sont nécessaires pour affirmer l'absence ou la présence d'apatite. | R4 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Référence du fluide corporel simulé (composition ionique proche du plasma, pH 7,40 à 36,5 °C, tampon Tris) et de l'essai de formation d'apatite comme prédicteur de bioactivité osseuse.
- **R2** : Norme de préparation du SBF et de l'essai d'immersion ; l'édition 2025 limite le domaine aux matériaux massifs, exclut poreux et particules, et précise qu'un résultat SBF seul n'établit pas la liaison à l'os.
- **R3** : Critique de l'essai SBF : formation d'apatite et liaison à l'os sont deux phénomènes distincts ; préparation délicate, solutions non filtrées, teneur en carbonate ; recommande d'imposer la pression partielle de CO2 et de mieux contrôler la sursaturation.
- **R4** : Essai inter-laboratoires pour les poudres de verre bioactif : rapport masse/volume fixé et solution agitée, car la surface spécifique des poudres rend la norme (pensée pour des pièces massives) inadaptée ; résultats reproductibles entre laboratoires.

</details>
