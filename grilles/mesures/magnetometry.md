<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/magnetometry.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/magnetometry.md">Español</a></p>

# Magnétométrie (VSM, SQUID) : cycles d'aimantation, courbes ZFC/FC, susceptibilité

`magnetometry` · [Retour aux grilles de mesure](README.md)

> Mesure l'aimantation selon le champ appliqué et la température.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 6 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Foner S., Versatile and sensitive vibrating-sample magnetometer, Review of Scientific Instruments 30 (1959) 548–557. | article fondateur | [DOI](https://doi.org/10.1063/1.1716679) | pas encore |
| R2 | Bedanta S., Kleemann W., Supermagnetism, Journal of Physics D: Applied Physics 42 (2009) 013001. | revue | [DOI](https://doi.org/10.1088/0022-3727/42/1/013001) | pas encore |
| R3 | Sawicki M., Stefanowicz W., Ney A., Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26 (2011) 064006. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1088/0268-1242/26/6/064006) | pas encore |
| R4 | Cullity B. D., Graham C. D., Introduction to Magnetic Materials, 2e édition, IEEE Press et Wiley, Hoboken, 2009. | livre de référence | [lien](https://libcat.library.tamu.edu/Record/in00002747771) | pas encore |
| R5 | Quantum Design, Application Note 1500-012 (SQUID VSM, champs rémanents de la bobine supraconductrice), 2010. | note technique | [lien](https://qdusa.com/siteDocs/appNotes/1500-012.pdf) | pas encore |
| R6 | Goldfarb R. B., Fickett F. R., Units for Magnetic Properties, NBS Special Publication 696, National Bureau of Standards, 1985. | recommandation | [DOI](https://doi.org/10.6028/NBS.SP.696) | pas encore |

## Explication

On mesure le moment magnétique global d'un échantillon en fonction du champ appliqué (cycle d'hystérésis M(H)) et de la température (M(T), courbes refroidies sans champ et sous champ, ZFC/FC), par magnétomètre à échantillon vibrant (VSM, Foner 1959) ou à SQUID (mesure par extraction ou SQUID-VSM). Le moment, normalisé par la masse ou le volume, donne l'aimantation à saturation, l'aimantation rémanente, le champ coercitif, la température de blocage des nanoparticules superparamagnétiques, les températures d'ordre et la susceptibilité. Le signal mesuré est la somme de tout ce qui est dans le porte-échantillon : la qualité du résultat dépend autant de la soustraction des contributions parasites que de l'appareil.

**Ce que la grille couvre.** Inclus : VSM, SQUID (DC, RSO, VSM), magnétomètre à gradient alternatif, mesures M(H), M(T), ZFC/FC, susceptibilité AC, thermorémanence. Exclus : RPE (grille EPR), spectroscopie Mössbauer, dichroïsme magnétique (XMCD, variante de XAS), mesures d'absorption des micro-ondes (grille microwave_vna), séparation magnétique qualitative à l'aimant (propriété sans mesure).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Aimantation à saturation Ms** `saturation_magnetization` | emu/g | Ms : aimantation au champ maximal ou extrapolée par M en fonction de 1/H (loi d'approche), à donner avec le champ et la base de normalisation. Mr et Hc : intersections du cycle avec les axes, après soustraction du fond et correction du champ rémanent. TB : maximum de la courbe ZFC (ou maximum de la dérivée de ZFC − FC), dépend du champ et de la vitesse ; relié à l'anisotropie par KV ≈ 25 kB·TB dans un modèle de Néel–Brown sans interactions (Bedanta et Kleemann). Susceptibilité paramagnétique : ajustement de Curie–Weiss χ = C/(T − θ), d'où le moment effectif. Le suffixe précise la grandeur (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Aimantation rémanente Mr** `remanent_magnetization` | emu/g | Ms : aimantation au champ maximal ou extrapolée par M en fonction de 1/H (loi d'approche), à donner avec le champ et la base de normalisation. Mr et Hc : intersections du cycle avec les axes, après soustraction du fond et correction du champ rémanent. TB : maximum de la courbe ZFC (ou maximum de la dérivée de ZFC − FC), dépend du champ et de la vitesse ; relié à l'anisotropie par KV ≈ 25 kB·TB dans un modèle de Néel–Brown sans interactions (Bedanta et Kleemann). Susceptibilité paramagnétique : ajustement de Curie–Weiss χ = C/(T − θ), d'où le moment effectif. Le suffixe précise la grandeur (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Champ coercitif Hc** `coercivity` | Oe | Ms : aimantation au champ maximal ou extrapolée par M en fonction de 1/H (loi d'approche), à donner avec le champ et la base de normalisation. Mr et Hc : intersections du cycle avec les axes, après soustraction du fond et correction du champ rémanent. TB : maximum de la courbe ZFC (ou maximum de la dérivée de ZFC − FC), dépend du champ et de la vitesse ; relié à l'anisotropie par KV ≈ 25 kB·TB dans un modèle de Néel–Brown sans interactions (Bedanta et Kleemann). Susceptibilité paramagnétique : ajustement de Curie–Weiss χ = C/(T − θ), d'où le moment effectif. Le suffixe précise la grandeur (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |
| **Température de blocage TB** `blocking_temperature` | K | Ms : aimantation au champ maximal ou extrapolée par M en fonction de 1/H (loi d'approche), à donner avec le champ et la base de normalisation. Mr et Hc : intersections du cycle avec les axes, après soustraction du fond et correction du champ rémanent. TB : maximum de la courbe ZFC (ou maximum de la dérivée de ZFC − FC), dépend du champ et de la vitesse ; relié à l'anisotropie par KV ≈ 25 kB·TB dans un modèle de Néel–Brown sans interactions (Bedanta et Kleemann). Susceptibilité paramagnétique : ajustement de Curie–Weiss χ = C/(T − θ), d'où le moment effectif. Le suffixe précise la grandeur (magnetic_Ms, magnetic_Hc, magnetic_TB). | R2, R4, R3, R6 |

## Réglages

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type de magnétomètre et modèle (VSM, SQUID-VSM, SQUID DC ou RSO, AGM)**<br/>`magnetometer_type` |  | instrument | La sensibilité va de 10−6 emu environ pour un VSM à électroaimant à 10−8 emu pour un SQUID ; le champ maximal va de 1–2 T (électroaimant) à 7–14 T (bobine supraconductrice) ; les artefacts diffèrent (champ rémanent des bobines supraconductrices, effet de taille de l'échantillon). Sawicki et coll. décrivent les artefacts propres aux magnétomètres SQUID commerciaux. Le type est souvent donné, le modèle aussi. | R1, R4, R3 |
| **Champ maximal appliqué et plage du cycle**<br/>`field_range` | kOe ou T | acquisition | Une aimantation « à saturation » lue au champ maximal d'un électroaimant (1–2 T) sous-estime la saturation des nanoparticules, dont l'aimantation approche lentement la saturation à cause des spins de surface désordonnés ; il faut le champ maximal pour juger si la saturation est atteinte, ou extrapoler M en fonction de 1/H. Donné dans 4 mesures v2 sur 5. | R3, R2 |
| **Température de mesure des cycles (et plage pour M(T))**<br/>`measurement_temperature` | K | acquisition | Le même échantillon de nanoparticules est superparamagnétique (sans coercivité) au-dessus de sa température de blocage et ferromagnétique en dessous ; aimantation à saturation et coercivité changent fortement entre 5 K et 300 K. Toujours donnée dans les mesures v2 (5 sur 5), parfois seulement implicitement « à l'ambiante ». | R2, R3 |
| **Protocole ZFC/FC (champ de refroidissement, champ de mesure, plage et vitesse en température, démagnétisation préalable de la bobine)**<br/>`zfc_fc_protocol`<br/>*seulement si : courbes ZFC/FC mesurées* | Oe, K/min | acquisition | La température de blocage lue sur la courbe ZFC dépend du champ de mesure (elle baisse quand le champ augmente) et de la vitesse de balayage ; un champ résiduel de la bobine pendant le refroidissement « sans champ » rend la courbe ZFC partiellement FC. Bedanta et Kleemann décrivent ces mesures pour distinguer superparamagnétisme et états collectifs. Essentiel dès que des courbes ZFC/FC sont publiées. | R2, R5 |
| **Masse (ou volume) de l'échantillon et grandeur de normalisation (masse totale, masse de phase magnétique, masse de métal)**<br/>`sample_mass` | mg | échantillon | L'aimantation en emu/g se calcule en divisant le moment par une masse : celle de l'échantillon entier (avec ligands, enrobage de silice ou de polymère, support) ou celle de la seule phase magnétique. Une aimantation « faible » d'une particule enrobée peut n'être qu'un effet de dilution ; sans la base de normalisation, les comparaisons sont impossibles. Rarement explicité. | R3, R1 |
| **Soustraction du porte-échantillon, du substrat et des contributions diamagnétiques ou paramagnétiques**<br/>`sample_holder_background` | emu | traitement des données | Pour un échantillon peu magnétique (oxyde dopé, « ferromagnétisme » de matériaux non magnétiques, couche mince sur substrat), le signal du porte-échantillon, du substrat diamagnétique et d'une contamination ferreuse (pince, spatule, colle) peut dominer ; Sawicki et coll. détaillent ces artefacts et leurs corrections. Une pente diamagnétique soustraite à la main peut aussi créer une saturation artificielle. Presque jamais décrit. | R3 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Vitesse ou mode de balayage du champ (continu, par paliers, oscillation à zéro)**<br/>`field_sweep_rate` | Oe/s | acquisition | Pour des particules proches du blocage, le champ coercitif dépend du temps de mesure (relaxation thermiquement activée) ; le mode d'approche des champs change aussi le champ rémanent de la bobine supraconductrice (1 Oe après remise à zéro, 2,5 Oe après oscillation depuis plusieurs teslas selon la note 1500-012 de Quantum Design). Rarement donné. | R5, R2 |
| **Conditionnement (poudre compactée en gélule, immobilisée dans une résine ou de la paraffine, dispersion gelée, film et orientation par rapport au champ)**<br/>`sample_preparation` |  | échantillon | Une poudre mobile se réoriente dans le champ et déforme le cycle ; une dispersion liquide au-dessus de son point de fusion relaxe par rotation des particules (relaxation de Brown) ; un film n'a pas la même coercivité dans le plan et hors du plan. Sawicki et coll. montrent aussi l'effet de la forme et de la position de l'échantillon par rapport aux bobines. Donné dans 1 mesure v2 (hors grille). | R3, R2 |
| **Correction du champ rémanent de la bobine (étalon paramagnétique Pd ou Gd2O3, démagnétisation)**<br/>`remanent_field_correction` | Oe | étalonnage | Le champ affiché par un magnétomètre à bobine supraconductrice est calculé à partir du courant : après un passage à fort champ, le champ réel diffère de quelques Oe à plusieurs dizaines d'Oe, ce qui fausse les coercivités faibles et peut même inverser un cycle. Quantum Design documente ces champs rémanents et leur correction. Essentiel pour des coercivités de quelques dizaines d'Oe. | R5, R3 |
| **Étalonnage du moment (étalon Ni, Pd, YIG) et date**<br/>`calibration` |  | étalonnage | Le moment mesuré dépend de la géométrie de détection : l'étalonnage sur un étalon de même forme et position que l'échantillon fixe l'exactitude absolue (quelques %) ; un échantillon de forme différente demande un facteur de correction (Sawicki et coll.). Cité dans 1 mesure v2 (hors grille). | R3, R1 |
| **Correction du champ démagnétisant (facteur de forme)**<br/>`demagnetization_correction` |  | traitement des données | Le champ interne d'un échantillon aimanté vaut H − N·M ; pour un film mesuré perpendiculairement ou un matériau très aimanté, ne pas corriger change la susceptibilité initiale et la forme du cycle. Cullity et Graham traitent ce facteur en détail. Rarement nécessaire pour des poudres diluées, mais à préciser pour films et massifs. | R4 |
| **Système d'unités et conversions (emu/g, A·m²/kg, Oe, T)**<br/>`unit_system` |  | traitement des données | Les articles mélangent unités CGS et SI (1 emu/g = 1 A·m²/kg ; 1 Oe ≈ 79,6 A/m ; μ0H en T) et confondent parfois champ et induction ; la note NBS SP 696 de Goldfarb et Fickett donne les conversions de référence. Une unité mal lue fausse une valeur d'un facteur 4π ou 1000. | R6 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Article fondateur du magnétomètre à échantillon vibrant : principe, sensibilité, mesures en champ, en température et en orientation.
- **R2** : Revue du magnétisme des assemblées de nanoparticules : superparamagnétisme (modèle de Néel–Brown), verres de superspins, superferromagnétisme ; mesures ZFC/FC, relaxation et effets d'interactions.
- **R3** : Artefacts des magnétomètres SQUID commerciaux, liés à l'appareil et à l'utilisateur : taille et position de l'échantillon (facteurs de correction), substrat, contamination ferreuse, soustraction de fond. Prépublication arXiv en accès libre.
- **R4** : Manuel de référence : grandeurs et unités, mesures (VSM, SQUID, AGM), champ démagnétisant, anisotropie, cycles d'hystérésis, superparamagnétisme. Fond pour toute la grille.
- **R5** : Note de fabricant (non évaluée par les pairs) : champs rémanents typiques (environ 1 Oe après remise à zéro, 2,5 Oe après oscillation depuis plusieurs teslas), effet sur les mesures ZFC et à faible champ. Titre exact non relevé.
- **R6** : Tableau de conversion CGS–SI des grandeurs magnétiques, conventions B = μ0(H + M).

</details>
