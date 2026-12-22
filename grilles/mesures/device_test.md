<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/device_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/device_test.md">Español</a></p>

# Test d'un dispositif complet (cellule photovoltaïque, diode électroluminescente, photodétecteur, capteur, batterie complète)

`device_test` · [Retour aux grilles de mesure](README.md)

> Mesure les performances d'un dispositif complet : cellule solaire, diode, capteur, batterie.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 4 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Christians J. A., Manser J. S., Kamat P. V., Best practices in perovskite solar cell efficiency measurements. Avoiding the error of making bad cells look good, Journal of Physical Chemistry Letters 6 (2015) 852–857. | revue | [DOI](https://doi.org/10.1021/acs.jpclett.5b00289) | pas encore |
| R2 | IEC 60904-3:2019 (éd. 4.0), Photovoltaic devices — Part 3: Measurement principles for terrestrial photovoltaic (PV) solar devices with reference spectral irradiance data. | norme | [lien](https://knowledge.bsigroup.com/products/photovoltaic-devices-measurement-principles-for-terrestrial-photovoltaic-pv-solar-devices-with-reference-spectral-irradiance-data) | pas encore |
| R3 | Khenkin M. V. et al., Consensus statement for stability assessment and reporting for perovskite photovoltaics based on ISOS procedures, Nature Energy 5 (2020) 35–49. | recommandation | [DOI](https://doi.org/10.1038/s41560-019-0529-5) | pas encore |
| R4 | Long B. R., Rinaldo S. G., Gallagher K. G., Dees D. W., Trask S. E., Polzin B. J., Jansen A. N., Abraham D. P., Bloom I., Bareño J., Croy J. R., Enabling high-energy, high-voltage lithium-ion cells: standardization of coin-cell assembly, electrochemical testing, and evaluation of full cells, Journal of The Electrochemical Society 163 (2016) A2999–A3009. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1149/2.0691614jes) | pas encore |
| R5 | Anaya M., Rand B. P., Holmes R. J., Credgington D., Bolink H. J., Friend R. H., Wang J., Greenham N. C., Stranks S. D., Best practices for measuring emerging light-emitting diode technologies, Nature Photonics 13 (2019) 818–821. | revue | [DOI](https://doi.org/10.1038/s41566-019-0543-y) | pas encore |

## Explication

Le matériau est intégré dans un dispositif (cellule solaire, DEL, photodétecteur, capteur de gaz ou d'humidité, batterie complète) dont on mesure les performances dans des conditions normalisées ou déclarées : caractéristique courant-tension sous éclairement AM1.5G, rendement quantique externe, luminance et spectre d'émission, réponse et temps de réponse à un stimulus, capacité et énergie d'une cellule complète, stabilité dans le temps. Les performances dépendent de l'architecture entière, de la surface active réellement mesurée, de l'étalonnage de la source, du protocole de balayage et de l'environnement, et se comparent sur un nombre suffisant de dispositifs.

**Ce que la grille couvre.** Inclus : cellules photovoltaïques (pérovskite, organique, à colorant, silicium, chalcogénures), DEL (OLED, QLED, PeLED) et luminophores convertisseurs en LED, photodétecteurs, capteurs de gaz ou d'humidité résistifs, transistors, batteries complètes et supercondensateurs assemblés, dispositifs thermoélectriques. Exclus : l'électrode seule en demi-cellule (electrochemistry), la résistivité d'un film (electrical_measurement), la photoluminescence du matériau (PL), la membrane en filtration (membrane_filtration).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Rendement de conversion photovoltaïque** `PCE` | % | PCE = Jsc·Voc·FF/Pin sous AM1.5G à 100 mW/cm², sur l'aire du masque ; préciser le sens de balayage ou donner la valeur stabilisée. | R2, R1 |
| **Tension en circuit ouvert** `Voc` | V | Tension à courant nul sur la courbe J-V sous éclairement. | R1 |
| **Densité de courant de court-circuit** `Jsc` | mA/cm² | Courant à tension nulle rapporté à l'aire du masque ; à contrôler par l'intégrale de l'EQE. | R1 |
| **Facteur de forme** `fill_factor` | % | FF = Pmax/(Jsc·Voc). | R1 |
| **Rendement quantique externe (cellule) ou EQE d'émission (DEL)** `IPCE_EQE` | % | Cellule : électrons collectés par photon incident en fonction de λ ; DEL : photons émis par électron injecté, avec la géométrie de collecte déclarée. | R1, R5 |
| **Coordonnées CIE, température de couleur, luminance, efficacité lumineuse** `emission_color_metrics` | cd/m² ; lm/W | Calculées à partir du spectre mesuré au spectroradiomètre et des fonctions colorimétriques ; luminance mesurée selon la géométrie déclarée. | R5 |
| **Photocourant, responsivité, détectivité** `photocurrent` | A ; A/W | Courant sous éclairement moins courant d'obscurité, rapporté à la puissance optique incidente sur l'aire active à la tension déclarée. |  |
| **Rapport des courants sous éclairement et à l'obscurité** `photocurrent_on_off_ratio` |  | Iclair/Iobscurité à tension et éclairement déclarés. |  |
| **Temps de montée et de décroissance** `photoresponse_time` | ms | Temps entre 10 et 90 % (ou 90 et 10 %) du signal lors d'une commutation de la lumière ; dépend de la résistance de charge et de l'oscilloscope. |  |
| **Réponse d'un capteur, temps de réponse et de récupération, limite de détection** `sensor_response` | % ; s | Réponse = Ra/Rg (gaz réducteur, type n) ou ΔR/R0 à concentration donnée ; temps à 90 % de la variation. |  |
| **Stabilité du dispositif (T80, rétention de capacité d'une cellule complète)** `retention_stability` | h ; % | Durée au bout de laquelle la performance tombe à 80 % de sa valeur initiale (ou après rodage) selon le protocole ISOS déclaré. | R3, R4 |

## Réglages

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Architecture complète du dispositif (empilement des couches, matériaux, épaisseurs, électrodes ; n-i-p ou p-i-n ; N/P d'une batterie complète)**<br/>`device_architecture` |  | échantillon | La performance d'un dispositif est celle de l'empilement : le même matériau absorbeur donne des rendements différents selon les couches de transport et les électrodes. Pour une batterie complète, le rapport de capacité négatif/positif (N/P) et la quantité d'électrolyte fixent la tenue en cyclage. Citée dans 5 mesures v2 sur 6. | R1, R4 |
| **Surface active du dispositif et masque d'ouverture (aire du masque)**<br/>`active_area` | cm² | échantillon | Sans masque, la lumière diffusée sur les bords augmente le photocourant et le rendement apparent d'une petite cellule ; Christians et al. recommandent un masque d'aire connue plus petite que l'électrode. La densité de courant dépend directement de l'aire utilisée. Absente dans les 6 mesures v2 : c'est la case la plus omise de la technique. | R1 |
| **Éclairement : spectre (AM1.5G), irradiance (100 mW/cm²), classe du simulateur, filtre ; longueur d'onde et puissance pour un photodétecteur**<br/>`illumination`<br/>*seulement si : dispositif photoactif* | mW/cm² | instrument | Le rendement de conversion se définit sous le spectre de référence AM1.5G à 1 000 W/m² (IEC 60904-3) ; un simulateur hors classe ou une irradiance mal réglée change directement Jsc et le rendement. Pour un photodétecteur, la responsivité n'a de sens qu'à longueur d'onde et puissance optique données. Citée dans 5 mesures v2 sur 6. | R2, R1 |
| **Étalonnage de l'éclairement (cellule de référence certifiée, filtre KG5) et correction de désaccord spectral**<br/>`calibration` |  | étalonnage | Le réglage de l'irradiance avec une cellule de référence de réponse spectrale différente de celle du dispositif introduit une erreur de désaccord spectral ; la comparaison de Jsc avec l'intégrale de l'EQE sur le spectre AM1.5G sert de contrôle. | R2, R1 |
| **Balayage courant-tension : sens (direct, inverse), vitesse ou pas et délai, plage, préconditionnement (lumière, tension)**<br/>`jv_scan_protocol`<br/>*seulement si : dispositif caractérisé par courbe J-V (cellule solaire, diode)* |  | acquisition | Les cellules pérovskites présentent une hystérésis : le rendement change avec le sens et la vitesse du balayage et avec le préconditionnement ; Christians et al. demandent de publier les deux sens et la vitesse pour ne pas « faire paraître bonne une mauvaise cellule ». | R1 |
| **DEL : collecte de l'émission (sphère d'intégration ou goniomètre, hypothèse lambertienne), spectroradiomètre, luminance-mètre**<br/>`emission_collection_geometry`<br/>*seulement si : dispositif émetteur de lumière* |  | instrument | Le rendement quantique externe d'une DEL calculé à partir de la luminance frontale suppose une émission lambertienne ; si l'émission ne l'est pas, l'erreur peut être importante. Anaya et al. recommandent une sphère d'intégration ou une mesure angulaire. | R5 |
| **Capteur : analyte, gamme de concentrations, gaz porteur, débit, température de fonctionnement, humidité, durée d'exposition et de récupération, définition de la réponse**<br/>`analyte_exposure_protocol`<br/>*seulement si : capteur* |  | acquisition | La réponse d'un capteur de gaz résistif dépend de la température de fonctionnement, de l'humidité et du débit ; la définition de la réponse (Ra/Rg, ΔR/R) et des temps de réponse (90 % du signal) doit être explicite pour comparer deux capteurs. | aucune |
| **Batterie complète ou supercondensateur assemblé : régimes, tensions de coupure, cycles de formation, température**<br/>`cycling_protocol`<br/>*seulement si : dispositif cyclé (batterie, supercondensateur)* |  | acquisition | Comme en demi-cellule, la capacité et la rétention d'une cellule complète dépendent du régime, des tensions de coupure et de la formation ; Long et al. standardisent ces protocoles pour les cellules complètes. | R4 |
| **Environnement de mesure (boîte à gants, air, humidité relative, température) et encapsulation**<br/>`atmosphere` |  | acquisition | Les dispositifs pérovskites et organiques se dégradent à l'humidité et à l'oxygène ; une mesure en boîte à gants et une mesure à l'air d'un dispositif non encapsulé ne donnent pas les mêmes performances ni la même stabilité. Remplace le réglage fourre-tout measurement_conditions, cité dans les 6 mesures v2. | R3 |
| **Protocole de stabilité (ISOS-D, ISOS-L, ISOS-T… ; éclairement, température, charge, durée, critère T80)**<br/>`stability_protocol` | h | acquisition | La déclaration de consensus de Khenkin et al. définit des protocoles de vieillissement et les informations à publier (conditions, encapsulation, état électrique) ; une « stabilité de 1 000 h » sans protocole n'est pas comparable. | R3 |
| **Nombre de dispositifs mesurés et statistique (moyenne, écart-type, histogramme), en plus du meilleur**<br/>`replicates` |  | acquisition | Le meilleur dispositif n'est pas représentatif ; Christians et al. demandent la distribution des performances sur un lot de dispositifs. Vu hors grille dans 1 mesure v2. | R1, R3 |

### Recommandés (4)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Puissance stabilisée (suivi du point de puissance maximale ou courant à tension fixée) et durée**<br/>`stabilized_output_measurement` | s | acquisition | Le suivi au point de puissance maximale pendant quelques minutes donne un rendement non affecté par l'hystérésis ; il est recommandé pour toute cellule à hystérésis. | R1 |
| **Rendement quantique externe : montage (monochromateur, lumière de fond, modulation), plage spectrale, étalonnage par photodiode**<br/>`eqe_measurement` |  | acquisition | L'EQE intégrée sur le spectre AM1.5G doit retrouver Jsc à quelques pour-cent près ; un écart signale un problème d'irradiance ou de surface. | R1, R2 |
| **Tension de polarisation ou de grille appliquée (photodétecteur, transistor, capteur)**<br/>`applied_potential` | V | acquisition | Le photocourant, le rapport on/off et la responsivité d'un photodétecteur augmentent avec la tension appliquée ; une valeur sans tension n'est pas comparable. | aucune |
| **Température du dispositif pendant la mesure**<br/>`measurement_temperature` | °C | acquisition | La tension de circuit ouvert d'une cellule baisse quand la température augmente ; sous simulateur, une cellule non thermostatée s'échauffe. La norme de référence fixe 25 °C. | R2 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Point de vue sur les erreurs de mesure des cellules pérovskites : hystérésis J-V selon le sens et la vitesse de balayage, masque d'ouverture, suivi au point de puissance maximale, statistique sur plusieurs cellules.
- **R2** : Spectre de référence terrestre (AM1.5G) et principes de mesure de la puissance des dispositifs photovoltaïques ; sert aussi à classer les simulateurs solaires (IEC 60904-9).
- **R3** : Déclaration de consensus (59 auteurs) fondée sur les protocoles ISOS : conditions de vieillissement (obscurité, lumière, chaleur, cyclage), grandeurs à rapporter (T80, conditions, encapsulation) pour comparer les stabilités.
- **R4** : Standardise l'assemblage des piles boutons et les protocoles de cyclage (formation, régimes, nombre de cellules) ; montre que la reproductibilité des piles boutons exige des paramètres d'assemblage fixés et une statistique sur plusieurs cellules.
- **R5** : Recommandations pour mesurer les DEL organiques, à boîtes quantiques et pérovskites de façon fiable et comparable (rendement quantique externe, luminance, spectre, durée de vie).

</details>
