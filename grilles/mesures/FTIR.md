<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/FTIR.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/FTIR.md">Español</a></p>

# Spectroscopie infrarouge à transformée de Fourier (transmission, ATR, réflexion diffuse)

`FTIR` · [Retour aux grilles de mesure](README.md)

> Repère les groupes chimiques par leur absorption dans l'infrarouge.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 4 essentiels, 9 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | ASTM E1252-98(2021), Standard Practice for General Techniques for Obtaining Infrared Spectra for Qualitative Analysis, ASTM International, 2021. | norme | [lien](https://store.astm.org/e1252-98r21.html) | pas encore |
| R2 | Shimadzu Corporation, Measurement Methods for Powder Samples (KBr Pellet, Nujol, Diffuse Reflection, ATR), page technique « FTIR Talk » consultée en 2026. | revue | [lien](https://www.ssi.shimadzu.com/service-support/technical-support/analysis-basics/ftirtalk/talk8.html) | pas encore |
| R3 | Shimadzu Corporation, Q: How deep does the infrared light penetrate at the position of contact between the prism and sample during ATR measurements?, FAQ FTIR consultée en 2026. | revue | [lien](https://www.shimadzu.com/an/service-support/faq/ftir/2/index.html) | pas encore |
| R4 | Chalmers J. M., Mid-Infrared Spectroscopy: Anomalies, Artifacts and Common Errors, dans Chalmers J. M., Griffiths P. R. (dir.), Handbook of Vibrational Spectroscopy, John Wiley & Sons, 2006. | livre de référence | [DOI](https://doi.org/10.1002/9780470027325.s3101) | pas encore |
| R5 | Harrick N. J., Internal Reflection Spectroscopy, Interscience Publishers, New York, 1967. | article fondateur | sans lien | pas encore |
| R6 | Emeis C. A., Determination of integrated molar extinction coefficients for infrared absorption bands of pyridine adsorbed on solid acid catalysts, Journal of Catalysis 141 (1993) 347–354. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1006/jcat.1993.1145) | pas encore |

## Explication

Un interféromètre de Michelson module un rayonnement infrarouge large bande ; la transformée de Fourier de l'interférogramme donne le spectre d'absorption de l'échantillon, en général dans l'infrarouge moyen (4000–400 cm−1). Les bandes correspondent aux modes de vibration qui font varier le moment dipolaire : groupes fonctionnels organiques, eau et hydroxyles, carbonates et nitrates, liaisons métal–oxygène sous 1000 cm−1. Selon l'échantillonnage (pastille d'halogénure alcalin, réflexion totale atténuée, réflexion diffuse), l'intensité et parfois la position des bandes changent.

**Ce que la grille couvre.** Inclus : transmission (pastille KBr ou CsI, film, cellule liquide), ATR, DRIFTS, infrarouge in situ avec molécule sonde (pyridine, CO), micro-infrarouge. Exclus : Raman (grille Raman), proche infrarouge et infrarouge lointain au-delà de la plage de l'appareil (à traiter comme variante), analyse thermogravimétrique couplée (grille TGA pour la perte de masse). L'acidité par désorption de NH3 relève de TPD_TPR ; l'acidité par pyridine adsorbée suivie en infrarouge relève d'ici.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Bande infrarouge (position, attribution, intensité)** `ftir_band` | cm−1 | Position du maximum d'absorbance (ou du minimum de transmittance) lue sur le spectre, puis attribuée par comparaison avec des tables ou des références. Hypothèses : pas de saturation (absorbance de préférence sous 0,7 pour rester linéaire), pas de glissement lié à l'ATR ou à la dispersion d'indice, pas de contribution du KBr ou de l'atmosphère. L'intensité n'est comparable qu'à préparation et mode égaux. | R4, R1, R3 |
| **Quantité et nature des sites acides (Brønsted, Lewis) par adsorption de pyridine** `acidity` | µmol/g | Aire intégrée des bandes à 1545 et 1450 cm−1 après désorption à une température donnée, convertie en quantité par la loi de Beer-Lambert avec des coefficients d'extinction molaires intégrés (Emeis 1993) : q = A·S/(ε·m), où S est la surface de la pastille et m sa masse. Hypothèses : coefficients transférables d'un solide à l'autre (discuté), pastille autoportée homogène. | R6 |

## Réglages

### Essentiels (4)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mode d'échantillonnage (transmission en pastille, ATR, DRIFTS, film, suspension dans l'huile de paraffine)**<br/>`ir_sampling_mode` |  | échantillon | La transmission sur pastille donne un spectre d'absorbance proportionnel à la quantité traversée ; l'ATR renforce les bandes à bas nombre d'onde, car la profondeur de pénétration croît avec la longueur d'onde (de 0,5 à 5 µm environ entre 4000 et 400 cm−1 pour un cristal de ZnSe) ; la réflexion diffuse exalte les bandes faibles et demande une transformation de Kubelka-Munk. Les positions peuvent aussi glisser en ATR pour un échantillon d'indice élevé. Le mode est donné dans environ 40 % des mesures v2, par le biais de la préparation. | R1, R3, R4 |
| **Préparation (proportion échantillon/KBr, masse, broyage, pression et diamètre de la pastille, séchage ; dépôt sur le cristal ATR)**<br/>`sample_preparation` |  | échantillon | En pastille, la proportion habituelle est de 0,1 à 1 % d'échantillon dans 200 à 250 mg de KBr ; trop concentré, les bandes fortes saturent ; mal broyé, la diffusion fausse la ligne de base (effet Christiansen). Le KBr hygroscopique ajoute des bandes d'eau à 3400 et 1630 cm−1 qui se confondent avec les hydroxyles du matériau, et un KBr de qualité ordinaire contient du nitrate (bande vers 1384 cm−1) souvent attribuée à tort à l'échantillon. La préparation est donnée dans 16 mesures v2 sur 42. | R2, R4, R1 |
| **Cristal ATR (diamant, ZnSe, Ge), angle d'incidence, nombre de réflexions**<br/>`atr_crystal`<br/>*seulement si : mode ATR* |  | instrument | L'indice du cristal et l'angle fixent la profondeur de pénétration : un cristal de Ge (n ≈ 4) sonde environ trois fois moins profond qu'un cristal de ZnSe (n ≈ 2,4) à 45°, ce qui change les intensités et rend le spectre plus sensible à la surface. Le diamant coupe une partie du spectre vers 2000–2300 cm−1 et sous environ 200 cm−1. Essentiel quand le mode ATR est utilisé ; donné dans 1 mesure v2 sur 42. | R3, R5 |
| **Plage de nombres d'onde enregistrée**<br/>`wavenumber_range` | cm⁻¹ | acquisition | Les vibrations métal–oxygène des oxydes, ferrites et spinelles tombent entre 400 et 700 cm−1 ; un spectre coupé à 500 ou 600 cm−1 (limite de certains accessoires ATR ou fenêtres) ne permet pas de conclure à l'absence de ces bandes. Les pastilles de CsI permettent de descendre vers 250 cm−1. ASTM E1252 couvre 4000 à 50 cm−1. La plage est donnée dans 12 mesures v2 sur 42. | R1, R2 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Spectromètre (fabricant, modèle) et accessoire d'échantillonnage**<br/>`instrument_model` |  | instrument | La séparatrice et le détecteur fixent la plage utile et la sensibilité ; l'accessoire (ATR à une ou plusieurs réflexions, cellule DRIFTS chauffante) fixe le trajet optique effectif. Deux spectres d'un même solide pris sur deux accessoires différents n'ont pas les mêmes intensités relatives. Le modèle de l'appareil est souvent donné, l'accessoire beaucoup moins. | R1, R2 |
| **Résolution spectrale**<br/>`spectral_resolution` | cm⁻¹ | acquisition | La résolution courante de 4 cm−1 suffit pour les bandes larges des solides ; elle ne sépare pas deux bandes de carbonyle ou d'hydroxyle distantes de quelques cm−1, et elle change la hauteur apparente des bandes fines. Elle est indispensable pour comparer des positions à quelques cm−1 près. Donnée dans 3 mesures v2 (hors grille). | R1 |
| **Nombre d'interférogrammes accumulés**<br/>`number_of_scans` |  | acquisition | Le rapport signal sur bruit croît comme la racine du nombre d'accumulations (typiquement 16 à 256) ; pour des bandes faibles (groupes greffés à faible taux, pyridine adsorbée), un nombre insuffisant rend la bande indiscernable du bruit. Il est rarement donné, alors qu'il conditionne la détection des bandes faibles. | R1 |
| **Détecteur (DTGS, MCT refroidi)**<br/>`detector` |  | instrument | Un détecteur MCT est plus sensible et plus rapide qu'un DTGS, mais sa plage s'arrête souvent vers 650 cm−1 ; le choix fixe à la fois la plage basse accessible et le bruit. Donné dans 2 mesures v2 (hors grille). | R1 |
| **Spectre de fond (pastille de KBr seule, cristal ATR propre, cellule vide sous gaz)**<br/>`blank_reference` |  | étalonnage | Le fond enregistré sur une pastille de KBr pur corrige la diffusion et l'eau adsorbée par le sel ; un fond pris sur le porte-échantillon vide laisse ces contributions dans le spectre de l'échantillon. En ATR, un cristal mal nettoyé ajoute les bandes de l'échantillon précédent. Rarement précisé. | R2, R4 |
| **Purge du spectromètre (air sec, N2) ou atmosphère de la cellule**<br/>`atmosphere` |  | acquisition | La vapeur d'eau (raies fines vers 3600–3900 et 1400–1900 cm−1) et le CO2 atmosphérique (doublet vers 2350 cm−1) varient entre le fond et l'échantillon et laissent des bandes parasites parfois attribuées au matériau (CO2 adsorbé, eau). Une purge stable ou une correction atmosphérique documentée évite ces artefacts. | R4, R1 |
| **Prétraitement de l'échantillon in situ (dégazage sous vide, température, durée) avant mesure ou adsorption de sonde**<br/>`pretreatment` |  | échantillon | Les hydroxyles de surface, l'eau et les carbonates dépendent du traitement thermique sous vide qui précède la mesure ; un catalyseur non activé montre surtout de l'eau. Pour l'acidité, la quantité de pyridine retenue dépend de la température d'activation et de la température de désorption. Essentiel quand l'acidité ou les hydroxyles sont quantifiés. | R6, R1 |
| **Molécule sonde adsorbée (pyridine, CO, NH3) : pression, température d'adsorption et de désorption**<br/>`probe_gas` |  | acquisition | La pyridine distingue les sites de Brønsted (ion pyridinium, bande vers 1545 cm−1) et de Lewis (vers 1450 cm−1) ; la quantité de sites calculée dépend de la température de désorption choisie (force des sites) et des coefficients d'extinction intégrés employés. Essentiel quand l'acidité est rapportée. | R6 |
| **Traitements du spectre (correction ATR, Kubelka-Munk, ligne de base, soustraction, normalisation, lissage)**<br/>`spectral_processing` |  | traitement des données | La correction ATR redresse le renforcement des bandes à bas nombre d'onde, la transformation de Kubelka-Munk rend un spectre DRIFTS comparable à un spectre de transmission, et une ligne de base mal placée crée ou efface des épaulements. Ces traitements changent les intensités relatives qu'on compare entre échantillons ; ils ne sont presque jamais décrits. | R3, R4 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Pratique de référence pour obtenir des spectres infrarouges (4000–50 cm−1) de liquides, solides et vapeurs : pastilles d'halogénures alcalins, ATR, réflexion diffuse, cellules à gaz, films, suspensions.
- **R2** : Note de fabricant (non évaluée par les pairs) : proportions usuelles d'une pastille (0,1 à 1 % dans 200–250 mg de KBr), fond sur pastille de KBr seule, eau adsorbée, CsI pour le bas nombre d'onde, transformation de Kubelka-Munk en réflexion diffuse.
- **R3** : Note de fabricant : tableau des profondeurs de pénétration calculées (ZnSe et Ge, 45°, n = 1,5) de 4000 à 400 cm−1, dépendance au nombre d'onde, à l'angle et à l'indice du prisme.
- **R4** : Chapitre du handbook de référence sur les artefacts : eau des pastilles de KBr, nitrate contaminant le KBr, effets d'angle en ATR, réflexion diffuse, linéarité (absorbance au plus 0,7 en quantitatif).
- **R5** : Ouvrage fondateur de la réflexion interne : onde évanescente, profondeur de pénétration et profondeur effective, rôle de l'indice et de l'angle.
- **R6** : Coefficients d'extinction intégrés des bandes de pyridine sur sites de Brønsted et de Lewis, base de la quantification de l'acidité par infrarouge.

</details>
