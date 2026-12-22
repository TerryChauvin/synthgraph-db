<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/SAXS.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/SAXS.md">Español</a></p>

# Diffusion des rayons X aux petits angles (SAXS, USAXS)

`SAXS` · [Retour aux grilles de mesure](README.md)

> Mesure des tailles et des organisations de 1 à 100 nm environ dans tout l'échantillon.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 6 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| S1 | Glatter O., Kratky O. (dir.), Small Angle X-ray Scattering, Academic Press, Londres et New York, 1982. | livre de référence | sans lien | pas encore |
| S2 | Guinier A., Fournet G., Small-Angle Scattering of X-rays, John Wiley and Sons, New York, 1955. | article fondateur | sans lien | pas encore |
| S3 | Pauw B. R., Everything SAXS: small-angle scattering pattern collection and correction, Journal of Physics: Condensed Matter 25 (2013) 383201. | revue | [DOI](https://doi.org/10.1088/0953-8984/25/38/383201) | pas encore |
| S4 | ISO 17867:2020, Particle size analysis — Small angle X-ray scattering (SAXS), 2e éd., ISO/TC 24/SC 4. | norme | [lien](https://www.iso.org/standard/69213.html) | pas encore |
| S5 | Allen A. J., Zhang F., Kline R. J., Guthrie W. F., Ilavsky J., NIST Standard Reference Material 3600: Absolute Intensity Calibration Standard for Small-Angle X-ray Scattering, Journal of Applied Crystallography 50 (2017) 462–474. | recommandation | [DOI](https://doi.org/10.1107/S1600576717001972) | pas encore |
| S6 | Pauw B. R., Kästner C., Thünemann A. F., Nanoparticle size distribution quantification: results of a small-angle X-ray scattering inter-laboratory comparison, Journal of Applied Crystallography 50 (2017) 1280–1288. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1107/S160057671701010X) | pas encore |
| S7 | Bressler I., Pauw B. R., Thünemann A. F., McSAS: software for the retrieval of model parameter distributions from scattering patterns, Journal of Applied Crystallography 48 (2015) 962–969. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1107/S1600576715007347) | pas encore |
| S8 | Beaucage G., Kammler H. K., Pratsinis S. E., Particle size distributions from small-angle scattering using global scattering functions, Journal of Applied Crystallography (2004). | article sur l'effet d'un paramètre | [lien](https://journals.iucr.org/paper?ks5024) | pas encore |
| S9 | Zhang F., Ilavsky J., Long G., Quintana J., Allen A., Jemian P., Glassy carbon as an absolute intensity calibration standard for small-angle scattering, Metallurgical and Materials Transactions A 41 (2010) 1151–1158. | article sur l'effet d'un paramètre | [lien](https://usaxs.xray.aps.anl.gov/documentation/glassy-carbon-standard) | pas encore |

## Explication

On mesure en transmission l'intensité diffusée aux très petits angles (2θ de quelques centièmes de degré à quelques degrés), qui provient des fluctuations de densité électronique à l'échelle de 1 à 100 nm environ : particules en suspension, pores, précipités, mésophases. L'intensité I(q), q = 4π sin θ / λ, s'analyse par la loi de Guinier (rayon de giration), la loi de Porod (interface), des modèles de facteur de forme et de structure, la transformée de Fourier indirecte ou des méthodes de Monte-Carlo, qui donnent taille, forme, distribution de tailles, surface spécifique et organisation. Sur une échelle absolue, elle donne aussi la fraction volumique ou la concentration.

**Ce que la grille couvre.** Inclus : SAXS et USAXS de laboratoire ou synchrotron, en transmission, sur dispersions, poudres, gels, films ou matériaux massifs, y compris la mesure des pics de Bragg de mésophases (silices mésoporeuses, super-réseaux) quand ils sont analysés comme une organisation. Exclus : la diffraction des mésophases interprétée seulement par la position d'une raie aux petits angles sur un diffractomètre de poudre (XRD), la diffusion aux grands angles (WAXS, traitée en XRD), la diffusion aux petits angles des neutrons (SANS, à ajouter si présente dans le corpus, grille semblable avec contraste isotopique), la diffusion en incidence rasante (GISAXS) qui demande des réglages supplémentaires d'angle d'incidence.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Taille des objets diffusants (rayon de giration, rayon ou diamètre moyen)** `particle_size` | nm | Rayon de giration par la loi de Guinier I(q) = I0 exp(−q²Rg²/3) aux faibles q (pour une sphère homogène R = √(5/3)·Rg) ; ou rayon moyen d'un modèle de facteur de forme ajusté ; préciser la pondération (nombre, volume) et le modèle. Domaine 1–100 nm environ selon ISO 17867. | S2, S4, S6 |
| **Largeur de la distribution de tailles** `size_dispersity` | nm ; % | Écart-type ou paramètre de forme de la loi de distribution ajustée (lognormale) ou distribution libre par Monte-Carlo ; indice de polydispersité de Beaucage à partir des constantes de Guinier et de Porod. | S7, S8, S6 |
| **Forme des objets (sphère, bâtonnet, feuillet, cœur-coquille, fractal)** `morphology` |  | Pente de la courbe log I – log q (q⁻¹ bâtonnets, q⁻² feuillets ou chaînes gaussiennes, q⁻⁴ interfaces nettes de Porod, pentes fractionnaires des agrégats fractals) et choix du facteur de forme le mieux ajusté ; non unique sans information indépendante (microscopie). | S1, S3 |
| **Distance de corrélation entre objets ou période d'une organisation** `interparticle_spacing` | nm | Position q* d'un pic de corrélation ou de Bragg : d = 2π/q* ; le rapport des positions des pics (1 : √3 : 2 pour une phase hexagonale) identifie la symétrie de la mésophase. | S1 |
| **Épaisseur de feuillets ou de coquilles** `thickness_layers` | nm | Ajustement d'un facteur de forme de disque, de lamelle ou de cœur-coquille ; dépend du contraste supposé entre couches. | S1, S7 |
| **Taille de pores (matériaux poreux) — extension proposée** `pore_diameter` | nm | Même analyse que pour des particules, les pores jouant le rôle d'objets diffusants ; le vocabulaire ne rattache pas encore pore_diameter au SAXS. | S1, S5 |

## Réglages

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Rayonnement : anode (Cu Kα, Mo Kα) ou énergie synchrotron, longueur d'onde**<br/>`radiation` | Å ; keV | instrument | La longueur d'onde convertit l'angle en q et conditionne l'absorption de l'échantillon, donc l'épaisseur optimale et la transmission ; une énergie proche d'un seuil d'absorption d'un élément de l'échantillon crée de la fluorescence et fausse le fond. Non citée dans les 2 mesures v2 de la grille actuelle. | S3, S1 |
| **Collimation et instrument : trou (pinhole), fente (Kratky) avec désétalement, Bonse-Hart (USAXS), taille du faisceau ; modèle d'instrument ou ligne de lumière**<br/>`collimation` |  | instrument | Une collimation en fente « étale » la courbe I(q) et impose un désétalement (desmearing) avant tout ajustement de modèle ; une courbe non désétalée analysée comme une courbe ponctuelle donne des tailles fausses. La collimation fixe aussi la résolution en q et le q minimal accessible, donc la plus grande taille mesurable. Pauw (2013) en fait la première étape de la description d'une mesure. | S3, S5 |
| **Distance échantillon–détecteur (et nombre de configurations combinées)**<br/>`sample_to_detector_distance` | m | instrument | Avec la longueur d'onde, la distance fixe la plage de q mesurée : une grande distance donne accès aux petits q (gros objets), une courte aux q élevés (petits objets, interface de Porod). Beaucoup d'études combinent deux ou trois distances ; il faut alors dire comment les courbes ont été raccordées. | S3, S4 |
| **Plage de q effectivement exploitée**<br/>`scan_range` | nm⁻¹ ; Å⁻¹ | acquisition | La plus grande dimension mesurable est de l'ordre de π/qmin : une distribution de tailles ajustée au-delà de cette limite est extrapolée, pas mesurée. La norme ISO 17867 limite la méthode aux tailles moyennes de 1 à 100 nm en dispersion diluée. Non citée dans les 2 mesures v2 de la grille actuelle. | S4, S3 |
| **Étalonnage de l'échelle de q sur un étalon (béhénate d'argent, collagène, silicium)**<br/>`instrument_standard` |  | étalonnage | Le béhénate d'argent, avec sa longue période lamellaire et ses nombreuses harmoniques, est l'étalon usuel de l'échelle de q aux petits angles ; Allen et al. (2017) l'emploient pour étalonner leurs configurations avant de certifier le SRM 3600. Une erreur d'échelle de q de quelques pour cent se reporte directement sur toutes les tailles. | S5, S3 |
| **Porte-échantillon : capillaire (verre, quartz, polyimide) et diamètre, cellule à fenêtres, film autoporteur ; épaisseur d'échantillon**<br/>`sample_container` |  | échantillon | L'épaisseur traversée fixe la transmission (optimale vers 1/e pour un échantillon homogène) et intervient dans la normalisation absolue ; le contenant vide diffuse lui-même et doit être mesuré pour être soustrait. Un capillaire dont le diamètre varie d'une mesure à l'autre fausse la soustraction du solvant. | S3 |
| **Concentration ou fraction volumique de l'échantillon mesuré**<br/>`concentration`<br/>*seulement si : échantillon en dispersion* | g/L ; % vol | échantillon | Les analyses de forme et de distribution de tailles supposent des particules sans interaction : au-delà de quelques pour cent en volume, un facteur de structure apparaît (pic de corrélation, chute aux petits q) et la taille extraite d'un simple facteur de forme est biaisée. ISO 17867 restreint explicitement la méthode aux dispersions diluées. Vu hors grille pour PL et DLS, presque jamais donné pour SAXS. | S4, S3 |
| **Soustraction du fond : contenant vide, solvant, fond plat incohérent ; corrections appliquées (masque, polarisation, angle solide)**<br/>`background_subtraction` |  | traitement des données | Aux petites tailles et faibles concentrations, le signal de l'objet n'est qu'une fraction de celui du solvant : une soustraction mal faite crée une pente ou un plateau aux grands q qui fausse la loi de Porod et la taille. Pauw (2013) détaille l'ensemble des corrections et leur propagation d'incertitude ; les articles se limitent souvent à « background subtracted ». | S3 |
| **Méthode d'analyse : Guinier (plage de q·Rg), Porod, facteur de forme (sphère, cylindre, cœur-coquille) et loi de distribution (lognormale, gaussienne), facteur de structure, transformée de Fourier indirecte, Monte-Carlo (McSAS), fonction unifiée de Beaucage**<br/>`analysis_model` |  | traitement des données | La taille extraite dépend du modèle : Guinier ne donne qu'un rayon de giration et ne vaut que pour q·Rg < 1,3 environ, un modèle de sphères avec distribution lognormale donne rayon moyen et largeur, la méthode de Monte-Carlo une distribution sans forme imposée. La comparaison interlaboratoires de Pauw et al. (2017) montre que le choix de la méthode d'évaluation affecte un peu les résultats, alors que l'instrument ne les affecte pas ; ISO 17867 exige que la méthode soit indiquée. | S4, S6, S7, S8 |
| **Pondération de la distribution de tailles rapportée (en nombre, en volume, en intensité)**<br/>`size_weighting`<br/>*seulement si : taille rapportée* |  | traitement des données | La diffusion d'une particule croît comme le carré de son volume : une moyenne pondérée en volume ou en intensité est plus grande qu'une moyenne en nombre (Pauw et al. 2017 : Rn = 2,76 nm, Rv = 3,20 nm pour le même échantillon). Comparer une taille SAXS à une taille MET (pondérée en nombre) sans le dire induit un écart systématique. | S6, S7 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mise à l'échelle absolue de l'intensité (cm⁻¹ sr⁻¹) : carbone vitreux NIST SRM 3600, eau, ou absence de calibration**<br/>`absolute_intensity_calibration` | cm⁻¹ | étalonnage | Seule une intensité en unités absolues donne la fraction volumique ou la concentration en particules et la surface spécifique par la constante de Porod ; le carbone vitreux SRM 3600 est certifié pour q de 0,008 à 0,25 Å⁻¹, l'eau sert d'étalon primaire. La comparaison interlaboratoires de Pauw et al. (2017) montre que la concentration n'est accessible qu'avec cette mise à l'échelle. | S5, S6, S9 |
| **Milieu de dispersion (solvant, tampon, matrice) et préparation (dilution, filtration, sonication)**<br/>`dispersant` |  | échantillon | Le contraste de densité électronique entre objet et milieu fixe l'intensité diffusée ; un changement de solvant change ce contraste et l'état d'agrégation. Le solvant seul doit être mesuré dans le même contenant pour le soustraire. | S3, S1 |
| **Durée d'acquisition (par image, nombre d'images)**<br/>`exposure_time` | s | acquisition | La statistique aux grands q, où l'intensité décroît en q⁻⁴, limite la détermination de l'interface (Porod) et du fond ; une exposition trop longue au synchrotron peut endommager les échantillons organiques ou biologiques. À donner avec le nombre d'images moyennées. | S3 |
| **Mesure de la transmission de l'échantillon et du blanc (diode, beamstop semi-transparent)**<br/>`transmission_measurement` |  | acquisition | La soustraction du solvant et du contenant n'est correcte que si chaque courbe est normalisée par sa propre transmission ; c'est aussi un terme de la mise à l'échelle absolue. Pauw (2013) la place parmi les corrections indispensables. | S3, S5 |
| **Température de mesure**<br/>`measurement_temperature` | °C | acquisition | Les micelles, gels, cristaux liquides et dispersions stabilisées par des polymères changent de taille ou d'organisation avec la température ; une mesure in situ (croissance, gélification) n'a de sens qu'avec le profil de température. | S1 |
| **Logiciels de réduction et d'analyse (pyFAI, DAWN, Irena, SasView, SASfit, McSAS, GIFT)**<br/>`software` |  | traitement des données | Les logiciels implantent des modèles et des contraintes différents (lissage et positivité pour la transformée indirecte, positivité seule pour McSAS) ; les nommer permet de refaire l'analyse. | S6, S7 |

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **S1** : Ouvrage de référence de la technique : théorie, instrumentation, collimation et désétalement, interprétation (Guinier, Porod, transformée indirecte). Vu cité dans Allen et al. (2017) et Pauw et al. (2017) ; non consulté directement.
- **S2** : Ouvrage fondateur (loi de Guinier, rayon de giration). Vu cité dans Allen et al. (2017) et dans « Small-angle scattering for beginners » (J. Appl. Cryst. 2021).
- **S3** : Revue en accès libre de toutes les étapes de collecte et de correction des données (transmission, fond, contenant, étalonnage, incertitudes) avec une liste de contrôle de ce qu'il faut mesurer ; fond méthodologique principal de la grille.
- **S4** : Norme de mesure de la taille moyenne de particules de 1 à 100 nm en dispersion diluée ; décrit Guinier, ajustement de modèle, Monte-Carlo, transformée de Fourier indirecte et maximisation d'espérance, et exige que la méthode d'évaluation soit déclarée.
- **S5** : Certification de l'étalon d'intensité absolue en carbone vitreux (q de 0,008 à 0,25 Å⁻¹), étalonnage de q au béhénate d'argent, soustraction du faisceau vide.
- **S6** : Première comparaison interlaboratoires SAXS sur des nanoparticules d'argent : résultats cohérents entre instruments, légère dépendance à la méthode d'évaluation (GIFT, SASfit, McSAS), écart entre rayons pondérés en nombre et en volume, concentration accessible par l'échelle absolue.
- **S7** : Méthode de Monte-Carlo donnant une distribution de tailles sans forme imposée, avec incertitudes ; discute la pondération des distributions.
- **S8** : Fonction unifiée (Guinier + Porod) et indice de polydispersité PDI = B·Rg⁴/(1,62·G) pour des poudres d'aérosol ; comparaison à la taille BET. Volume et pages non relevés.
- **S9** : Emploi du carbone vitreux comme étalon secondaire d'intensité absolue et méthode de conversion en section efficace différentielle ; cité par la page de la ligne USAXS de l'APS (article indiqué en accès libre).

</details>
