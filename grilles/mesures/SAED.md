<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/SAED.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/SAED.md">Español</a></p>

# Diffraction électronique en aire sélectionnée (MET)

`SAED` · [Retour aux grilles de mesure](README.md)

> Donne le cliché de diffraction d'une petite zone choisie au microscope électronique.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 4 essentiels, 5 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| E1 | Williams D. B., Carter C. B., Transmission Electron Microscopy: A Textbook for Materials Science, 2e éd., Springer, New York, 2009. | livre de référence | [DOI](https://doi.org/10.1007/978-0-387-76501-3) | pas encore |
| E2 | ISO 25498:2025, Microbeam analysis — Analytical electron microscopy — Selected area electron diffraction analysis using a transmission electron microscope (remplace ISO 25498:2018 et 2010). | norme | [lien](https://standards.iteh.ai/catalog/standards/iso/ca4713de-bc0e-4451-be7c-dc83428e3511/iso-25498-2025) | pas encore |
| E3 | Egerton R. F., Li P., Malac M., Radiation damage in the TEM and SEM, Micron 35 (2004) 399–409. | revue | [DOI](https://doi.org/10.1016/j.micron.2004.02.003) | pas encore |
| T6 | Schneider C. A., Rasband W. S., Eliceiri K. W., NIH Image to ImageJ: 25 years of image analysis, Nature Methods 9 (2012) 671–675. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/nmeth.2089) | pas encore |

## Explication

Dans un microscope électronique en transmission, un diaphragme placé dans le plan image de l'objectif sélectionne une zone de l'échantillon (de l'ordre de 0,1 à quelques micromètres) dont on enregistre le cliché de diffraction dans le plan focal. La longueur d'onde des électrons (2,51 pm à 200 kV) étant très courte, les angles de Bragg sont petits et le cliché est une section plane du réseau réciproque : taches pour un monocristal orienté selon un axe de zone, anneaux pour un polycristal, halos diffus pour un amorphe. Les distances d s'obtiennent par la relation de caméra R·d = λL, après étalonnage de la constante λL.

**Ce que la grille couvre.** Inclus : diffraction en aire sélectionnée sur poudres dispersées, coupes et lames minces, en mode taches ou anneaux, indexation et mesure de d. Les variantes en faisceau convergent ou nanométrique (CBED, NBED, précession) et la transformée de Fourier d'images haute résolution ne relèvent pas de cette grille : la FFT d'une image HRTEM est traitée dans la grille TEM. La diffraction électronique 3D pour résoudre une structure n'est pas couverte.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Distance interréticulaire** `d_spacing` | Å ; nm | d = λL / R, R distance entre la tache (ou l'anneau) et le centre, mesurée de préférence comme demi-distance entre taches symétriques ; λL constante de caméra étalonnée. Précision de l'ordre du pour cent au mieux. | E2, E1 |
| **Phase identifiée par indexation** `phase` |  | Correspondance des d et des angles entre taches (ou de la suite des anneaux) avec une structure de référence ; peu discriminante entre phases proches sans étalonnage, à recouper avec la diffraction X. | E2, E1 |
| **Caractère monocristallin, polycristallin ou amorphe de la zone sélectionnée** `crystallinity` |  | Taches discrètes (monocristal), anneaux continus ou ponctués (polycristal, plus ou moins texturé), halos diffus (amorphe) ; vaut pour la zone sélectionnée et peut être modifié par l'irradiation. | E1, E3 |
| **Paramètres de maille estimés** `lattice_parameter` | Å | Calculés à partir de plusieurs d indexés ; incertitude bien supérieure à celle d'un affinement de diffraction X. | E2 |
| **Taches de surstructure attribuées à un ordre de lacunes** `oxygen_vacancy_evidence` |  | Réflexions supplémentaires (surstructure) interprétées comme un ordre de lacunes ; à distinguer de la diffraction double et des réflexions interdites rendues visibles par l'épaisseur. | E1 |

## Réglages

### Essentiels (4)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Tension d'accélération**<br/>`accelerating_voltage` | kV | instrument | La tension fixe la longueur d'onde relativiste des électrons et donc, avec la longueur de caméra, la conversion des rayons des anneaux en distances d ; elle conditionne aussi les dommages d'irradiation (déplacement d'atomes au-dessus d'un seuil de tension, radiolyse plus forte à basse tension pour les matériaux isolants ou organiques). Valeurs usuelles 80 à 300 kV. | E1, E3 |
| **Longueur de caméra nominale (ou constante de caméra λL)**<br/>`camera_length` | cm | acquisition | La distance d se calcule par d = λL/R : sans longueur de caméra étalonnée, les distances mesurées sur un cliché ne sont pas absolues et une indexation ne peut distinguer deux phases de mailles proches. La longueur nominale affichée par le microscope dépend de l'excitation des lentilles et de la hauteur de l'échantillon ; la norme ISO 25498 décrit l'étalonnage de la constante de diffraction. | E2, E1 |
| **Étalonnage de la constante de caméra sur un étalon (or ou aluminium polycristallin évaporé, TlCl) ou sur une phase connue de l'échantillon**<br/>`calibration` |  | étalonnage | L'étalonnage sur un film polycristallin dont les anneaux sont connus, dans les mêmes conditions optiques et à la même hauteur que l'échantillon, ramène l'incertitude sur d à environ un pour cent ; sans lui, elle peut atteindre plusieurs pour cent, trop pour séparer des polymorphes. ISO 25498 en fait une étape de la méthode. Les articles écrivent « SAED pattern indexed to » sans dire comment l'échelle a été établie. | E2, E1 |
| **Fiche ou structure de référence utilisée pour l'indexation (PDF, CIF)**<br/>`reference_pattern`<br/>*seulement si : anneaux ou taches indexés* |  | traitement des données | L'indexation consiste à faire correspondre les distances et les angles mesurés à une structure : sans la référence, un lecteur ne peut vérifier si des phases voisines (anatase et rutile, spinelles) ont été écartées. La précision de la SAED étant inférieure à celle de la diffraction X, l'attribution doit être cohérente avec celle-ci. | E2, E1 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Diaphragme de sélection d'aire : diamètre (ou taille de la zone sélectionnée rapportée à l'échantillon)**<br/>`selected_area_aperture` | µm | acquisition | La taille de la zone sélectionnée décide de ce que représente le cliché : un seul cristal, quelques grains ou un agrégat de nombreuses nanoparticules (anneaux). Une conclusion « monocristallin » ou « polycristallin » ne vaut que pour cette zone ; l'erreur de sélection due à l'aberration sphérique limite la plus petite zone vraiment sélectionnée. | E1, E2 |
| **Axe de zone et inclinaison (cliché de taches d'un monocristal)**<br/>`zone_axis` |  | acquisition | Un cliché de taches n'est indexable sans ambiguïté que si l'axe de zone est identifié et, souvent, confirmé par un second axe obtenu par inclinaison ; une seule section du réseau réciproque peut être compatible avec plusieurs phases. L'axe de zone renseigne aussi sur la direction de croissance des nanofils ou l'orientation de facettes. | E1, E2 |
| **Préparation : dispersion de poudre sur grille (solvant, sonication), lame mince (amincissement ionique, FIB, ultramicrotomie), support**<br/>`sample_preparation` |  | échantillon | L'épaisseur et le support (film de carbone amorphe) ajoutent de la diffusion diffuse ; une poudre broyée ou un amincissement ionique peuvent amorphiser ou transformer la surface. Les mêmes conditions que pour l'imagerie MET s'appliquent ; elles sont données dans 14 mesures MET v2 sur 53. | E1 |
| **Dose ou densité de courant électronique, mode faible dose, température du porte-objet (cryo)**<br/>`electron_dose` | e⁻/Å² | acquisition | Les MOF, COF, pérovskites hybrides, zéolithes et polymères s'amorphisent sous le faisceau en quelques secondes ou minutes : un cliché « amorphe » peut résulter de la mesure elle-même. Egerton et al. décrivent radiolyse, échauffement, charge et déplacement d'atomes, et les stratégies de réduction (faible dose, refroidissement). Presque jamais rapportée. | E3 |
| **Mesure du cliché : rayons des anneaux ou distances entre taches symétriques, profil radial intégré, logiciel (ImageJ, CrysTBox, ProcessDiffraction, DigitalMicrograph)**<br/>`pattern_measurement_method` |  | traitement des données | Le centre du cliché, saturé par le faisceau transmis, est difficile à localiser : ISO 25498 recommande de mesurer la distance entre deux taches symétriques hkl et −h−k−l plutôt qu'un rayon. L'intégration radiale d'un cliché d'anneaux donne un profil comparable à un diagramme X. La méthode fixe la précision des d publiés. | E2, T6 |

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **E1** : Manuel de référence de la microscopie électronique en transmission : formation et indexation des clichés de diffraction, diaphragme de sélection d'aire, constante de caméra, axes de zone, diffraction double.
- **E2** : Norme de la méthode : acquisition des clichés, indexation, étalonnage de la constante de diffraction, mesure des distances entre taches symétriques plutôt qu'au centre saturé.
- **E3** : Revue très citée des dommages d'irradiation (échauffement, charge, radiolyse, déplacement, pulvérisation, contamination) et des stratégies pour les réduire ; justifie le réglage de dose.
- **T6** : Référence du logiciel ImageJ, employé pour mesurer les clichés et les images.

</details>
