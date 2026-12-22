<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/AFM.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/AFM.md">Español</a></p>

# Microscopie à force atomique (topographie, épaisseur de feuillets, rugosité)

`AFM` · [Retour aux grilles de mesure](README.md)

> Une pointe suit la surface et mesure sa rugosité ou l'épaisseur de feuillets.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 7 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| A1 | ISO 11952:2019, Surface chemical analysis — Scanning-probe microscopy — Determination of geometric quantities using SPM: Calibration of measuring systems, 2e éd. | norme | [lien](https://www.iso.org/standard/67552.html) | pas encore |
| A2 | Villarrubia J. S., Algorithms for scanned probe microscope image simulation, surface reconstruction, and tip estimation, Journal of Research of the National Institute of Standards and Technology 102 (1997) 425–454. | article fondateur | [DOI](https://doi.org/10.6028/jres.102.030) | pas encore |
| A3 | Nečas D., Klapetek P., Gwyddion: an open-source software for SPM data analysis, Central European Journal of Physics 10 (2012) 181–188. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.2478/s11534-011-0096-2) | pas encore |
| A4 | Nemes-Incze P., Osváth Z., Kamarás K., Biró L. P., Anomalies in thickness measurements of graphene and few layer graphite crystals by tapping mode atomic force microscopy, Carbon 46 (2008) 1435–1442. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.carbon.2008.06.022) | pas encore |
| A5 | ISO 25178-2:2021, Geometrical product specifications (GPS) — Surface texture: Areal — Part 2: Terms, definitions and surface texture parameters, 2e éd. | norme | [lien](https://cdn.standards.iteh.ai/samples/74591/ce47c8b0f69c4ce1ba65b323feae60f5/ISO-25178-2-2021.pdf) | pas encore |
| A6 | ISO 21920-2:2021, Geometrical product specifications (GPS) — Surface texture: Profile — Part 2: Terms, definitions and surface texture parameters (remplace ISO 4287:1997). | norme | [lien](https://www.iso.org/standard/72226.html) | pas encore |

## Explication

Une pointe de rayon nanométrique, portée par un microlevier, balaie la surface ; la déflexion ou la variation d'amplitude et de phase d'oscillation du levier, maintenue constante par une boucle de rétroaction qui déplace la pointe en z, donne une carte de hauteurs avec une résolution verticale inférieure au nanomètre. On en tire l'épaisseur de feuillets et de films (marche), la hauteur et la forme de nanoparticules, et la rugosité de surface. Les modes contact, contact intermittent (tapping) et non-contact se distinguent par la force appliquée ; des modes dérivés mesurent des propriétés mécaniques, électriques ou magnétiques.

**Ce que la grille couvre.** Inclus : imagerie topographique en mode contact, contact intermittent ou force pulsée (PeakForce), à l'air, en liquide ou sous atmosphère contrôlée ; mesures d'épaisseur de feuillets 2D, de hauteur de particules et de rugosité. Exclus : les mesures mécaniques quantitatives (module, adhésion, nanoindentation par AFM, à rattacher à mechanical_test), les modes électriques et magnétiques (KPFM, c-AFM, MFM) qui demanderaient leurs propres réglages, et la microscopie à effet tunnel.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Rugosité de surface** `roughness` | nm | Moyenne arithmétique (Ra, Sa) ou quadratique (Rq, Sq) des écarts de hauteur à la surface de référence après redressement et filtrage (ISO 21920-2 pour les profils, ISO 25178-2 pour les surfaces) ; dépend de la taille de zone, de la taille de pixel et de la pointe. | A5, A6, A3 |
| **Épaisseur d'un feuillet ou d'un film, nombre de couches** `thickness_layers` | nm | Hauteur de marche entre substrat et feuillet (profil ou histogramme des hauteurs), divisée par l'épaisseur d'une couche pour le nombre de couches ; l'épaisseur apparente du premier feuillet est biaisée par les paramètres de tapping et les adsorbats (Nemes-Incze et al.). | A4, A1 |
| **Hauteur de nanoparticules (dimension fiable) ou taille latérale (élargie par la pointe)** `particle_size` | nm | La hauteur maximale au-dessus du substrat est la mesure fiable ; la largeur latérale est la dilatation de l'objet par la pointe et doit être corrigée ou évitée. | A2 |
| **Morphologie de surface** `morphology` |  | Lecture qualitative de la carte de hauteurs ; formes arrondies par la convolution de pointe. | A2 |
| **Dispersion des hauteurs ou des épaisseurs** `size_dispersity` | nm | Écart-type des hauteurs mesurées sur N objets ; préciser N. | A3 |
| **Rapport dimension latérale / épaisseur de feuillets** `aspect_ratio` |  | Rapport d'une taille latérale (corrigée ou de grands feuillets pour lesquels l'élargissement est négligeable) à l'épaisseur. | A2 |
| **Nombre d'objets par unité de surface** `areal_number_density` | µm⁻² | Comptage sur la zone balayée ; préciser la surface totale. | A3 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mode : contact, contact intermittent (tapping), non-contact, force pulsée (PeakForce)**<br/>`afm_mode` |  | acquisition | Le mode fixe la force exercée et le mécanisme de contraste : en contact, une force latérale peut déplacer des nanoparticules ou déchirer des feuillets ; en tapping, la hauteur apparente dépend des forces attractives et répulsives, si bien que Nemes-Incze et al. mesurent sur le même feuillet de graphène des épaisseurs apparentes qui varient selon les paramètres de mode. Cité dans 2 mesures v2 sur 4. | A4, A1 |
| **Sonde : matériau (Si, Si3N4, revêtue), rayon de pointe nominal, constante de raideur et fréquence de résonance du levier, référence commerciale**<br/>`probe` | nm ; N/m ; kHz | instrument | L'image est la dilatation de la surface par la forme de la pointe : un objet plus étroit que la pointe paraît élargi du rayon de celle-ci, si bien que les largeurs latérales de nanoparticules sont surestimées alors que leurs hauteurs restent justes (Villarrubia 1997). La raideur du levier fixe la force et le choix du mode (levier souple pour le contact, raide pour le tapping). Presque jamais indiquée, alors que la référence commerciale suffit. | A2, A1 |
| **Taille de la zone balayée**<br/>`scan_size` | µm | acquisition | La rugosité dépend de l'échelle d'observation : sur une surface auto-affine, Rq ou Sq croissent avec la taille de la zone jusqu'à une longueur de corrélation ; deux valeurs de rugosité mesurées sur 1 × 1 µm² et 10 × 10 µm² ne se comparent pas. Les normes de texture de surface lient tout paramètre à une échelle (filtres et zone d'évaluation). Souvent visible sur l'image, rarement associé à la valeur publiée. | A5, A6 |
| **Préparation : substrat (mica clivé, silicium, SiO2/Si, verre) et sa rugosité, dépôt (goutte, spin coating, trempage), rinçage, séchage**<br/>`sample_preparation` |  | échantillon | Le substrat doit être bien plus lisse que les objets mesurés : on mesure des feuillets de 1 nm sur mica ou silicium, pas sur verre. Une couche d'eau ou de résidus de solvant et de tensioactif piégée sous un feuillet ajoute de l'épaisseur apparente ; Nemes-Incze et al. discutent ces effets pour le graphène sur SiO2. Vu hors grille dans 2 mesures v2. | A4, A1 |
| **Traitement de l'image : soustraction de plan ou de polynôme, alignement des lignes (flatten), filtres, masques d'exclusion des objets**<br/>`image_processing` |  | traitement des données | Le redressement de l'image modifie directement hauteurs et rugosités : un ajustement de plan ou de polynôme sans masque sur une image contenant un feuillet ou une particule crée des creux artificiels et change la hauteur de marche ; un filtrage passe-bas réduit la rugosité. Gwyddion et les normes de texture de surface décrivent ces opérations, que les articles résument par « images were flattened ». | A3, A5 |
| **Mesure de hauteur ou d'épaisseur : profil en ligne (nombre de profils), histogramme des hauteurs (écart entre pics substrat et objet), moyenne sur plusieurs objets**<br/>`height_measurement_method`<br/>*seulement si : hauteur ou épaisseur rapportée* |  | traitement des données | Un seul profil sur un bord de feuillet donne une valeur sensible au bruit et aux plis ; l'écart entre les pics de l'histogramme des hauteurs du substrat et du feuillet est plus robuste. Le nombre de couches déduit d'une épaisseur AFM doit tenir compte du décalage du premier feuillet, que Nemes-Incze et al. recommandent de confronter à une autre méthode. | A4, A3 |
| **Paramètre de rugosité rapporté (Ra, Rq profil ; Sa, Sq surface ; Rz, Sz) avec zone et filtrage**<br/>`roughness_parameter`<br/>*seulement si : rugosité rapportée* | nm | traitement des données | Ra et Rq diffèrent (Rq ≈ 1,25 Ra pour une surface gaussienne) et la valeur dépend de la zone et des filtres ; ISO 25178-2 définit les paramètres surfaciques (Sa, Sq) et ISO 21920-2, qui remplace ISO 4287, les paramètres de profil. « RMS roughness » sans zone ni traitement n'est pas reproductible. | A5, A6 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Consigne de rétroaction : amplitude libre et rapport d'amplitude (tapping), force normale (contact), gains**<br/>`setpoint` | nm ; nN | acquisition | Nemes-Incze et al. montrent que l'amplitude libre et la consigne d'amplitude mal choisies sont la principale cause d'épaisseurs apparentes erronées de feuillets de graphène en tapping, car elles font basculer l'interaction entre régime attractif et répulsif différemment sur le feuillet et sur le substrat. Une force trop forte en contact écrase les matériaux mous. | A4 |
| **Nombre de points par ligne et de lignes (taille de pixel)**<br/>`image_resolution` | pixels | acquisition | La taille de pixel, rapport de la taille de zone au nombre de points, borne la plus petite longueur d'onde de rugosité et la précision latérale ; 256 points sur 10 µm donnent des pixels de 40 nm, plus gros que bien des particules mesurées. | A5, A3 |
| **Vitesse de balayage (lignes par seconde)**<br/>`line_scan_rate` | Hz | acquisition | Un balayage trop rapide empêche la rétroaction de suivre les marches et arrondit ou écrête les bords, ce qui sous-estime les hauteurs de marche et les rugosités ; les images aller et retour diffèrent alors. | A2, A4 |
| **Milieu de mesure : air (humidité relative), liquide, atmosphère inerte**<br/>`relative_humidity` | % | acquisition | À l'air, un ménisque d'eau entre pointe et surface ajoute une force capillaire qui dépend de l'humidité et modifie les hauteurs apparentes en tapping ; les matériaux hygroscopiques ou les hydrogels changent de volume. Mesurer en liquide supprime le ménisque mais change l'état de l'échantillon. | A4 |
| **Étalonnage des axes x, y, z sur des réseaux et marches de hauteur certifiés (ISO 11952), date**<br/>`calibration` |  | étalonnage | Les scanners piézoélectriques présentent non-linéarité, hystérésis et fluage ; ISO 11952 décrit la caractérisation et l'étalonnage des axes pour rendre les mesures géométriques traçables au mètre. Une épaisseur de feuillet de 0,7 nm n'a de sens que si l'axe z est étalonné à mieux que quelques pour cent. | A1 |
| **Correction de l'effet de pointe (reconstruction aveugle, érosion) ou non**<br/>`tip_deconvolution` |  | traitement des données | Les dimensions latérales d'objets de taille comparable au rayon de pointe sont surestimées ; Villarrubia décrit les algorithmes de reconstruction de la pointe et d'érosion de l'image. Sans correction, une taille latérale AFM de nanoparticules n'est pas comparable à une taille MET : seule la hauteur l'est. | A2 |
| **Logiciel de traitement (Gwyddion, NanoScope Analysis, SPIP, WSxM)**<br/>`software` |  | traitement des données | Les logiciels n'appliquent pas les mêmes traitements par défaut (ordre du redressement, définition des paramètres) ; Gwyddion, libre, documente ses algorithmes. | A3 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **A1** : Caractérisation et étalonnage des axes de balayage des microscopes à sonde locale pour des mesures géométriques traçables, modèle d'incertitude et rapport.
- **A2** : Traitement géométrique de l'interaction pointe-surface : simulation d'image par dilatation, reconstruction de la surface par érosion, estimation aveugle de la pointe ; recommandations pratiques. Référence de fond accessible pour les artefacts de pointe.
- **A3** : Logiciel libre de référence pour le traitement des images de sonde locale (redressement, statistiques de hauteur, rugosité, grains) ; documente les algorithmes appliqués.
- **A4** : Montre que l'épaisseur apparente de feuillets de graphène mesurée en tapping dépend de l'amplitude libre et de la consigne, et recommande de confronter le nombre de couches à une autre méthode ; version arXiv en accès libre.
- **A5** : Définitions des paramètres surfaciques de texture (Sa, Sq, Sz…) et des surfaces filtrées (S-L, S-F) ; mentionne l'AFM comme méthode de mesure possible.
- **A6** : Définitions des paramètres de rugosité de profil (Ra, Rq, Rz…) ; remplace ISO 4287, encore citée par la plupart des articles.

</details>
