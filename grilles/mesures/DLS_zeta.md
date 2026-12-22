<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/DLS_zeta.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/DLS_zeta.md">Español</a></p>

# Diffusion dynamique de la lumière (taille hydrodynamique) et potentiel zêta (électrophorèse)

`DLS_zeta` · [Retour aux grilles de mesure](README.md)

> Mesure la taille des particules en suspension et leur charge de surface.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 8 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | ISO 22412:2017, Particle size analysis — Dynamic light scattering (DLS) (remplacée par ISO 22412:2025). | norme | [lien](https://statnano.com/standard/iso/1532/ISO-22412-2017) | pas encore |
| R2 | Delgado A. V., González-Caballero F., Hunter R. J., Koopal L. K., Lyklema J., Measurement and interpretation of electrokinetic phenomena (IUPAC Technical Report), Pure and Applied Chemistry 77 (2005) 1753–1805. | recommandation | [DOI](https://doi.org/10.1351/pac200577101753) | pas encore |
| R3 | Bhattacharjee S., DLS and zeta potential – What they are and what they are not?, Journal of Controlled Release 235 (2016) 337–351. | revue | [DOI](https://doi.org/10.1016/j.jconrel.2016.06.017) | pas encore |
| R4 | ISO 13099-2:2025, Colloidal systems — Methods for zeta-potential determination — Part 2: Optical methods, 2e édition, 2025. | norme | [lien](https://www.iso.org/standard/86762.html) | pas encore |

## Explication

La DLS mesure les fluctuations de l'intensité diffusée par des particules en mouvement brownien ; la fonction d'autocorrélation donne un coefficient de diffusion, converti en diamètre hydrodynamique par la relation de Stokes-Einstein (viscosité et température du milieu). Le potentiel zêta est calculé à partir de la mobilité électrophorétique mesurée par diffusion électrophorétique de la lumière sous champ électrique, via l'équation de Henry (approximations de Smoluchowski ou de Hückel). Les deux grandeurs dépendent fortement du milieu (force ionique, pH, dispersant) et de la préparation.

**Ce que la grille couvre.** Inclus : DLS (PCS, QELS), analyse cumulants (Z-moyenne, indice de polydispersité) et distributions, potentiel zêta par ELS ou PALS, titrages de zêta en fonction du pH (point isoélectrique). Exclus : la diffusion statique ou aux petits angles (SAXS) ; les tailles mesurées sur images (TEM, SEM) ; le pH de point de charge nulle mesuré par dérive de pH en adsorption (adsorption_test).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Diamètre hydrodynamique (Z-moyenne ou pic d'une distribution)** `hydrodynamic_size` | nm | Coefficient de diffusion D tiré de l'autocorrélation, converti par d_H = kT/(3πηD) ; la Z-moyenne est la moyenne harmonique pondérée en intensité ; inclut la couche de solvatation et les ligands. | R1, R3 |
| **Indice de polydispersité (PDI)** `size_dispersity` |  | Deuxième cumulant de l'analyse cumulants normalisé (PDI = µ2/Γ²) ; au-delà de ≈ 0,7, la distribution est trop large pour la DLS. | R1, R3 |
| **Potentiel zêta** `zeta_potential` | mV | Mobilité électrophorétique µ convertie par l'équation de Henry ζ = 3ηµ/(2ε f(κa)) avec l'approximation déclarée ; dépend du pH et de la force ionique. | R2, R4 |
| **Mobilité électrophorétique** `electrophoretic_mobility` | µm·cm/(V·s) | Grandeur directement mesurée (vitesse des particules par unité de champ) ; à rapporter quand le modèle de conversion est incertain. | R4, R2 |
| **Point isoélectrique (pH où ζ = 0)** `point_of_zero_charge` |  | Interpolation du titrage ζ(pH) à force ionique constante ; distinct du point de charge nulle (titrage acido-basique) en présence d'adsorption spécifique. | R2 |

## Réglages

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Milieu de dispersion : nature, viscosité, indice de réfraction, force ionique (sel de fond)**<br/>`dispersant` |  | échantillon | La taille hydrodynamique dépend de la viscosité du milieu par Stokes-Einstein ; le potentiel zêta dépend de la force ionique (compression de la double couche) et des ions spécifiquement adsorbés. L'IUPAC demande de toujours donner l'électrolyte de fond. Absent dans 9 mesures v2 sur 12, ce qui rend la plupart des potentiels zêta non comparables. | R2, R3 |
| **pH de la suspension au moment de la mesure**<br/>`solution_ph` |  | échantillon | Pour un oxyde, le potentiel zêta change de signe au point isoélectrique (souvent entre pH 2 et 10) : une valeur sans pH n'a pas de sens. L'agrégation, et donc la taille DLS, suit aussi le pH. Vu hors grille dans 2 mesures v2. | R2 |
| **Concentration de particules dans la cuve**<br/>`mass_concentration` | mg/mL | échantillon | Trop concentrée, la suspension diffuse plusieurs fois et les interactions entre particules faussent la taille apparente (ISO 22412 en fait un cas particulier) ; trop diluée, le signal est bruité. Absente dans 11 mesures v2 sur 12. | R1, R3 |
| **Grandeur rapportée : Z-moyenne (cumulants), distribution en intensité, en volume ou en nombre**<br/>`size_distribution_weighting`<br/>*seulement si : taille hydrodynamique mesurée* |  | traitement des données | La Z-moyenne et l'indice de polydispersité viennent de l'analyse cumulants et sont pondérés en intensité ; la conversion en volume ou en nombre suppose des sphères homogènes et un indice de réfraction, et peut déplacer le pic principal d'un facteur important. Beaucoup d'articles comparent une « taille DLS » en nombre à une taille TEM sans le dire. | R3, R1 |
| **Modèle de conversion mobilité → potentiel zêta (Smoluchowski, Hückel, Henry avec f(κa))**<br/>`zeta_model`<br/>*seulement si : potentiel zêta mesuré* |  | traitement des données | Le potentiel zêta est calculé, pas mesuré : Smoluchowski (f(κa) = 1,5) vaut pour des particules grandes devant la longueur de Debye en milieu aqueux, Hückel (1,0) pour de petites particules en milieu peu conducteur. Le rapport IUPAC détaille aussi les corrections de conductivité de surface. Un mauvais choix change la valeur d'un facteur 1,5. | R2, R4 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Préparation : dispersion (ultrasons : durée, puissance), filtration, temps d'attente avant mesure**<br/>`sample_preparation` |  | échantillon | Les ultrasons cassent des agglomérats et changent la taille mesurée ; une filtration retire les gros agrégats et les poussières qui dominent l'intensité diffusée (proportionnelle à d⁶ dans le régime de Rayleigh). Ces étapes définissent l'état de dispersion réellement mesuré. | R3, R1 |
| **Température de mesure et temps d'équilibrage**<br/>`measurement_temperature` | °C | acquisition | La température entre dans Stokes-Einstein directement et par la viscosité (celle de l'eau baisse d'environ 2 % par degré vers 25 °C) ; un échantillon non équilibré crée des courants de convection qui faussent la corrélation. Absente dans 10 mesures v2 sur 12. | R1 |
| **Angle de détection (rétrodiffusion 173°, 90°) et longueur d'onde du laser**<br/>`scattering_angle` | ° | instrument | La rétrodiffusion permet de mesurer des suspensions plus concentrées et réduit l'effet des poussières, mais l'angle change la sensibilité aux grosses particules ; pour des particules non sphériques, la taille apparente varie avec l'angle. Vu hors grille dans 1 mesure v2. | R1, R3 |
| **Indice de réfraction et absorption du matériau utilisés pour les conversions**<br/>`refractive_index_material` |  | traitement des données | La conversion intensité → volume → nombre (théorie de Mie) exige l'indice complexe des particules ; une valeur erronée déforme les distributions en volume et en nombre, sans changer la Z-moyenne. | R1 |
| **Cellule de mesure (cuve jetable, cellule capillaire repliée, électrode plongeante)**<br/>`cell_type` |  | instrument | L'électroosmose dans la cellule et l'usure des électrodes faussent la mobilité ; la norme ISO 13099-2 signale la contamination des surfaces optiques et les champs trop élevés comme sources d'erreur. | R4 |
| **Nombre de mesures et de sous-acquisitions**<br/>`replicates` |  | acquisition | La dispersion entre mesures successives révèle une sédimentation ou une agrégation en cours ; une valeur unique sans écart-type ne permet pas de juger une différence de quelques mV ou nm. | R3 |
| **Contrôle par un étalon (latex de taille certifiée, étalon de potentiel zêta)**<br/>`instrument_standard` |  | étalonnage | Les appareils sont vérifiés avec des sphères de latex de taille certifiée et des étalons de mobilité ; cela valide l'alignement optique et la température, surtout pour des comparaisons entre laboratoires. | R1, R4 |
| **Technique (DLS en lot, analyse de suivi de particules, ELS, PALS)**<br/>`scattering_mode` |  | instrument | Le suivi de particules individuelles (NTA) pondère en nombre et voit les particules une à une, la DLS pondère en intensité ; PALS mesure les faibles mobilités en milieu concentré en sel. Vu hors grille dans 4 mesures v2. | R3, R4 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Norme de la DLS : taille hydrodynamique moyenne et distribution de particules submicroniques ; exigences propres aux suspensions concentrées (diffusion multiple, interactions) qui font différer la taille apparente.
- **R2** : Rapport IUPAC sur les phénomènes électrocinétiques : conversion mobilité → potentiel zêta selon κa, conductivité de surface, tests de cohérence ; recommande de toujours donner l'électrolyte de fond et le pH.
- **R3** : Revue très citée : principes de la DLS et du potentiel zêta, relations de Stokes-Einstein et de Henry (approximations de Smoluchowski et Hückel), pondérations en intensité, volume et nombre, pièges courants.
- **R4** : Mesure de la mobilité électrophorétique par vidéomicroscopie ou diffusion électrophorétique de la lumière ; le passage au potentiel zêta suppose un modèle théorique (ISO 13099-1) ; points opératoires : contamination des surfaces, champ trop élevé.

</details>
