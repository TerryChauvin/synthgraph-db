<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/Raman.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/Raman.md">Español</a></p>

# Spectroscopie Raman (micro-Raman)

`Raman` · [Retour aux grilles de mesure](README.md)

> Repère les vibrations des liaisons avec un laser : phases, défauts des carbones, contraintes.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 4 essentiels, 11 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Ferrari A. C., Robertson J., Interpretation of Raman spectra of disordered and amorphous carbon, Physical Review B 61 (2000) 14095–14107. | article fondateur | [DOI](https://doi.org/10.1103/PhysRevB.61.14095) | pas encore |
| R2 | Ferrari A. C., Robertson J., Resonant Raman spectroscopy of disordered, amorphous, and diamondlike carbon, Physical Review B 64 (2001) 075414. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1103/PhysRevB.64.075414) | pas encore |
| R3 | Cançado L. G., Jorio A., Martins Ferreira E. H., Stavale F., Achete C. A., Capaz R. B., Moutinho M. V. O., Lombardo A., Kulmala T. S., Ferrari A. C., Quantifying defects in graphene via Raman spectroscopy at different excitation energies, Nano Letters 11 (2011) 3190–3196. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/nl201432g) | pas encore |
| R4 | Pimenta M. A., Dresselhaus G., Dresselhaus M. S., Cançado L. G., Jorio A., Saito R., Studying disorder in graphite-based systems by Raman spectroscopy, Physical Chemistry Chemical Physics 9 (2007) 1276–1291. | revue | [DOI](https://doi.org/10.1039/b613962k) | pas encore |
| R5 | ASTM E1840-96(2022), Standard Guide for Raman Shift Standards for Spectrometer Calibration, ASTM International, 2022. | norme | [DOI](https://doi.org/10.1520/E1840-96R22) | pas encore |
| R6 | ASTM E2911-23, Standard Guide for Relative Intensity Correction of Raman Spectrometers, ASTM International, 2023. | norme | [lien](https://store.astm.org/e2911-23.html) | pas encore |
| R7 | Alim K. A., Fonoberov V. A., Shamsa M., Balandin A. A., Micro-Raman investigation of optical phonons in ZnO nanocrystals, Journal of Applied Physics 97 (2005) 124313. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1063/1.1944222) | pas encore |

## Explication

Un laser monochromatique excite l'échantillon ; une petite fraction de la lumière diffusée a perdu (Stokes) ou gagné (anti-Stokes) l'énergie d'un mode de vibration qui fait varier la polarisabilité. Le spectre, en déplacement Raman (cm−1), identifie les phases (empreinte des oxydes polymorphes), renseigne sur l'ordre des carbones (bandes D et G), le nombre de couches d'un matériau 2D, les contraintes et le dopage. La mesure se fait le plus souvent sous microscope, sur un spot de l'ordre du micromètre, ce qui la rend locale et sensible à l'échauffement par le laser.

**Ce que la grille couvre.** Inclus : Raman dispersif sous microscope, Raman à transformée de Fourier (1064 nm), Raman résonant, cartographie Raman, Raman en température. Exclus : diffusion Raman exaltée de surface (SERS) quand elle sert d'essai de détection d'un analyte (à traiter comme essai), photoluminescence enregistrée sur un spectromètre Raman (grille PL), infrarouge (grille FTIR).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Bande Raman (position, attribution)** `raman_band` | cm−1 | Position du maximum ou du centre ajusté, rapportée à l'axe étalonné ; attribution par comparaison aux spectres de référence de la phase. Hypothèses : axe étalonné, pas de glissement par échauffement laser (contrôle à plusieurs puissances), pas de contrainte du substrat. | R5, R7 |
| **Rapport d'intensité des bandes D et G des carbones** `raman_ID_IG` |  | Rapport des hauteurs ou des aires des bandes D (vers 1350 cm−1) et G (vers 1580–1600 cm−1) après décomposition. Pour un graphite nanocristallin, la taille de cristallite La se tire d'une relation empirique inversement proportionnelle au rapport, à une constante qui dépend de la longueur d'onde ; pour le graphène, la distance entre défauts LD dépend aussi de E_L (Cançado et coll. 2011). Dans les carbones très désordonnés, la relation s'inverse (trajectoire d'amorphisation de Ferrari et Robertson) : un même rapport correspond à deux niveaux de désordre. | R1, R3, R4 |
| **Largeur à mi-hauteur d'une bande Raman** `FWHM` | cm−1 | Largeur de la composante ajustée, élargie par la résolution de l'appareil. Elle sert d'indicateur de désordre (largeur de G) ou de taille (confinement) ; un élargissement symétrique peut venir de l'échauffement, un élargissement asymétrique du confinement ou du couplage électron-phonon. | R1, R7 |
| **Phase identifiée par son empreinte Raman** `phase` |  | Présence des bandes caractéristiques d'un polymorphe (anatase, rutile ; phases de MoS2 ; carbonates) comparées à des spectres de référence. Locale (spot de 1 µm) et sensible aux phases mal cristallisées que la diffraction ne voit pas ; l'échauffement laser peut créer la phase observée. | R7, R4 |
| **Degré d'ordre ou de cristallinité tiré du Raman** `crystallinity` |  | Qualitatif ou semi-quantitatif : largeur et position de G, rapport ID/IG, présence de la bande 2D pour les carbones. Hypothèse d'un modèle d'ordre adapté au régime (nanocristallin ou amorphe) selon Ferrari et Robertson. | R1, R2 |
| **Nombre de couches d'un matériau 2D** `thickness_layers` | couches | Forme et largeur de la bande 2D, rapport I2D/IG pour le graphène ; écart entre deux modes pour les dichalcogénures. Hypothèses : même longueur d'onde que l'étalonnage, effet du substrat et du dopage contrôlé ; Pimenta et coll. résument l'identification monocouche/multicouche. | R4 |

## Réglages

### Essentiels (4)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Longueur d'onde du laser d'excitation**<br/>`excitation_wavelength` | nm | acquisition | Dans les carbones, la position de la bande D et le rapport ID/IG dépendent de l'énergie du laser (le rapport varie en E_L^−4 pour un même taux de défauts selon Cançado et coll.) ; dans les semi-conducteurs, une excitation proche de la bande interdite rend la diffusion résonante et change les intensités relatives et l'échauffement. Une excitation visible sur un matériau luminescent peut noyer le spectre dans la fluorescence. Donnée dans 7 mesures v2 sur 9. | R2, R3, R7 |
| **Puissance du laser sur l'échantillon (après filtres) et densité de puissance**<br/>`laser_power` | mW | acquisition | Les poudres nanométriques et les oxydes conduisent mal la chaleur : un spot de 1 µm et quelques mW peuvent les échauffer de plusieurs centaines de degrés. Alim et coll. attribuent à l'échauffement local, et non au confinement des phonons, des glissements jusqu'à 14 cm−1 vers le rouge sur des nanocristaux de ZnO ; l'échauffement peut aussi transformer une phase (anatase en rutile, oxydation d'un sulfure). Les auteurs de référence sur le graphène travaillent sous 1 mW pour l'éviter. La puissance n'est donnée que dans 3 mesures v2 sur 9. | R7, R3 |
| **Étalonnage en nombre d'onde (silicium à 520,7 cm−1, raies de lampe, étalons ASTM E1840)**<br/>`instrument_standard` |  | étalonnage | Les articles interprètent des glissements de quelques cm−1 (contrainte, dopage, taille, substitution) ; sans étalonnage récent de l'axe en nombre d'onde, une dérive de l'appareil de la même ampleur est indiscernable de l'effet. ASTM E1840 fournit des déplacements de référence de composés purs, utiles quand la longueur d'onde exacte du laser est incertaine. Presque jamais rapporté. | R5 |
| **Décomposition des bandes (nombre de bandes, formes lorentzienne, gaussienne ou BWF, hauteurs ou aires)**<br/>`fitting`<br/>*seulement si : déconvolution ou rapport d'intensités (ID/IG…) rapporté* |  | traitement des données | Le rapport ID/IG peut être un rapport de hauteurs ou d'aires, et la région 1000–1700 cm−1 des carbones désordonnés se décompose en deux à cinq bandes selon les auteurs ; ces choix changent nettement la valeur, si bien que deux rapports publiés ne se comparent qu'à méthode égale. Ferrari et Robertson définissent les paramètres à extraire (positions, largeurs, rapport d'intensité) et leur lien avec la structure. L'ajustement est rarement décrit. | R1, R4 |

### Recommandés (11)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Spectromètre (fabricant, modèle), réseau et détecteur**<br/>`instrument_model` |  | instrument | Le réseau (traits par mm) et la focale fixent la dispersion et la résolution ; le détecteur fixe la réponse spectrale, d'où des intensités relatives différentes d'un appareil à l'autre, que l'ASTM E2911 propose de corriger. Le modèle est presque toujours donné, le réseau rarement. | R6 |
| **Objectif (grossissement, ouverture numérique) et taille du spot**<br/>`objective_magnification` |  | instrument | L'objectif fixe la taille du spot (environ 1 µm avec un ×100) et donc la densité de puissance à puissance égale, ainsi que le volume sondé ; un ×50 longue distance diffuse la puissance sur une aire plus grande. Sans lui, la puissance seule ne permet pas d'estimer l'échauffement. Donné dans 2 mesures v2 (hors grille). | R3, R7 |
| **Correction de la réponse spectrale en intensité (étalons NIST SRM 224x, lampe étalonnée)**<br/>`intensity_axis_correction` |  | étalonnage | La transmission de l'optique et l'efficacité du détecteur varient avec la longueur d'onde : deux appareils donnent des rapports d'intensités différents pour le même échantillon. ASTM E2911 décrit la correction avec les verres fluorescents du NIST. Elle compte quand on compare des rapports de bandes éloignées (ID/IG et I2D/IG) entre laboratoires. | R6 |
| **Résolution spectrale (réseau, fente)**<br/>`spectral_resolution` | cm⁻¹ | instrument | Une résolution de 1 à 4 cm−1 suffit pour la plupart des bandes de solides ; une résolution plus grossière élargit les bandes fines, ce qui fausse les largeurs à mi-hauteur utilisées comme indicateurs d'ordre ou de taille, et empêche de séparer D' de G dans les carbones. | R4, R3 |
| **Plage de déplacement Raman enregistrée**<br/>`wavenumber_range` | cm⁻¹ | acquisition | Les modes de réseau des oxydes et des chalcogénures sont souvent sous 200 cm−1, accessibles seulement avec des filtres de réjection adaptés ; la bande 2D des carbones (vers 2700 cm−1), indispensable pour compter les couches, est hors d'une fenêtre centrée sur 1000–1800 cm−1. La plage dit ce que l'absence d'une bande signifie. | R4 |
| **Temps d'acquisition par spectre**<br/>`exposure_time` | s | acquisition | Le temps d'exposition fixe le signal recueilli, mais aussi la dose reçue : un matériau photosensible ou fragile (MOF, polymère, oxyde de graphène) peut évoluer pendant l'acquisition. Il est donné dans 3 mesures v2 (hors grille). | R7 |
| **Nombre d'accumulations par spectre**<br/>`number_of_scans` |  | acquisition | L'accumulation améliore le rapport signal sur bruit et permet de supprimer les rayons cosmiques par comparaison des acquisitions ; elle multiplie aussi la dose. Avec le temps d'exposition, elle conditionne la détection des bandes faibles (D' et D3 dans les carbones, phases minoritaires). | R4 |
| **Nombre de points ou de zones mesurés (cartographie)**<br/>`replicates` |  | acquisition | Le spot de 1 µm ne voit qu'une infime partie d'une poudre ou d'un film : un rapport ID/IG ou une phase minoritaire varie d'un point à l'autre. Un spectre unique présenté comme représentatif ne dit rien de la dispersion ; la moyenne et l'écart-type sur plusieurs points, ou une carte, le disent. Rarement donné. | R4 |
| **Préparation (poudre pressée, dépôt sur lame ou substrat, film transféré, encapsulation)**<br/>`sample_preparation` |  | échantillon | Le substrat (Si/SiO2, verre, métal) ajoute ses bandes et module les intensités des matériaux 2D par interférences ; une poudre compactée évacue mieux la chaleur qu'une poudre lâche. Pour les matériaux sensibles à l'air, l'encapsulation évite l'oxydation photo-induite. | R3, R7 |
| **Température de mesure (ambiante ou platine chauffante/refroidie)**<br/>`measurement_temperature` | K | acquisition | Les positions et largeurs des bandes varient avec la température (anharmonicité) ; une mesure en température sert aussi à étalonner l'échauffement par le laser. Le rapport anti-Stokes/Stokes donne la température locale réelle, souvent plus élevée que la consigne. | R7 |
| **Traitements (soustraction du fond de fluorescence, suppression des rayons cosmiques, normalisation)**<br/>`spectral_processing` |  | traitement des données | Le fond de fluorescence, souvent important pour les carbones dopés et les matériaux organiques, se soustrait par un polynôme ou une ligne de base dont le choix change les aires et les rapports de bandes. La normalisation (sur G, sur la bande la plus forte) conditionne les comparaisons d'intensité entre échantillons. | R4, R2 |

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Modèle en trois étapes reliant positions, intensités et largeurs des bandes D et G à l'ordre des carbones ; référence de l'interprétation de ID/IG.
- **R2** : Dispersion des bandes avec la longueur d'onde d'excitation (785 à 229 nm) : montre que position de D et rapport ID/IG dépendent du laser.
- **R3** : Relation entre ID/IG, densité de défauts et énergie du laser ; mesures à environ 1 mW pour éviter l'échauffement, spot d'environ 1 µm avec un ×100.
- **R4** : Revue des bandes D, D' et G' (2D), de la relation empirique entre taille de cristallite et rapport d'intensité, et de l'identification monocouche/multicouche. Pas de handbook Raman en accès libre trouvé pour les matériaux en général.
- **R5** : Déplacements Raman de référence de composés purs (moyennes de sept laboratoires) pour étalonner l'axe en nombre d'onde.
- **R6** : Correction de la réponse spectrale en intensité avec les étalons NIST SRM 2241 à 2246 ou une source étalonnée, et validation de la correction.
- **R7** : Montre qu'un laser UV même peu puissant échauffe fortement des nanocristaux de ZnO (glissements jusqu'à 14 cm−1) et que ces glissements ne viennent pas du confinement ; l'excitation non résonante n'échauffe pas notablement.

</details>
