<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/total_scattering_pdf.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/total_scattering_pdf.md">Español</a></p>

# Diffusion totale et fonction de distribution de paires (PDF)

`total_scattering_pdf` · [Retour aux grilles de mesure](README.md)

> Donne les distances entre atomes, même dans un solide désordonné ou nanométrique.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 5 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| P1 | Egami T., Billinge S. J. L., Underneath the Bragg Peaks: Structural Analysis of Complex Materials, 2e éd., Pergamon Materials Series vol. 16, Elsevier, 2012. | livre de référence | [lien](https://www.sciencedirect.com/bookseries/pergamon-materials-series/vol/16/suppl/C) | pas encore |
| P2 | Keen D. A., A comparison of various commonly used correlation functions for describing total scattering, Journal of Applied Crystallography 34 (2001) 172–177. | revue | [DOI](https://doi.org/10.1107/S0021889800019993) | pas encore |
| P3 | Chupas P. J., Qiu X., Hanson J. C., Lee P. L., Grey C. P., Billinge S. J. L., Rapid-acquisition pair distribution function (RA-PDF) analysis, Journal of Applied Crystallography 36 (2003) 1342–1347. | article fondateur | [DOI](https://doi.org/10.1107/S0021889803017564) | pas encore |
| P4 | Juhás P., Davis T., Farrow C. L., Billinge S. J. L., PDFgetX3: a rapid and highly automatable program for processing powder diffraction data into total scattering pair distribution functions, Journal of Applied Crystallography 46 (2013) 560–566. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1107/S0021889813005190) | pas encore |
| P5 | Farrow C. L., Juhás P., Liu J. W., Bryndin D., Božin E. S., Bloch J., Proffen Th., Billinge S. J. L., PDFfit2 and PDFgui: computer programs for studying nanostructure in crystals, Journal of Physics: Condensed Matter 19 (2007) 335219. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1088/0953-8984/19/33/335219) | pas encore |

## Explication

On mesure toute l'intensité diffusée, raies de Bragg et diffusion diffuse, jusqu'à un grand transfert de moment Q (rayons X de haute énergie au synchrotron, plusieurs dizaines de keV, ou neutrons en temps de vol), on la corrige et la normalise en facteur de structure S(Q), puis on la transforme par Fourier en fonction de distribution de paires G(r) = (2/π)∫Q[S(Q)−1]sin(Qr)dQ. G(r) donne directement les distances interatomiques et leur nombre : elle décrit l'ordre local des matériaux désordonnés, amorphes ou nanométriques que l'affinement de Bragg ne décrit pas. On l'analyse par ajustement d'un modèle en espace réel (« small box », PDFgui) ou par modélisation à grande boîte (RMC).

**Ce que la grille couvre.** Inclus : PDF aux rayons X (synchrotron, laboratoire à anode Mo ou Ag) et aux neutrons, mesures in situ, ajustements en espace réel et comparaisons de modèles. Exclus : l'affinement de Bragg seul (XRD, neutron_diffraction), la diffusion aux petits angles (SAXS), l'EXAFS (XAS) qui donne aussi un ordre local mais par élément absorbeur.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Position d'un pic de G(r) et paires attribuées** `pdf_peak_distance` | Å | Lue directement sur G(r) : chaque pic correspond à une distance interatomique ; l'aire donne le nombre de coordination pondéré par les facteurs de diffusion. La résolution en r est limitée par Qmax et l'ondulation de troncature peut créer de faux pics. | P1, P2 |
| **Résultat d'ajustement en espace réel (Rw, paramètres affinés)** `structure_fit` | % | Facteur d'accord pondéré Rw de l'ajustement « small box » sur une plage de r donnée ; les valeurs de Rw d'une PDF, nettement plus élevées en général, ne se comparent pas à celles d'un Rietveld de Bragg. Le vocabulaire range ce résultat sous rietveld_fit ; un nom propre (pdf_fit) pourrait être préférable. | P5 |
| **Paramètres de maille locaux ou moyens affinés en espace réel** `lattice_parameter` | Å | Ajustement d'un modèle cristallin à G(r) sur une plage de r ; un écart entre la maille ajustée à courte et à longue distance signale une distorsion locale. | P5, P1 |
| **Comparaison de modèles structuraux à l'échelle locale** `structure_similarity` |  | Comparaison des Rw ou des distances ajustées de plusieurs modèles sur la même plage de r ; dépend des paramètres libérés dans chaque modèle. | P5 |
| **Diamètre de domaine ordonné tiré de l'amortissement de G(r) (extension proposée)** `crystallite_size` | nm | Paramètre de diamètre d'une enveloppe sphérique multipliant la PDF d'un cristal infini (PDFgui) ; il n'est séparable de l'amortissement instrumental que si Qdamp a été fixé sur un étalon. Le vocabulaire ne rattache pas encore crystallite_size à cette technique. | P5, P1 |

## Réglages

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Rayonnement : énergie ou longueur d'onde des rayons X (ou neutrons en temps de vol)**<br/>`radiation` | keV ; Å | instrument | Le Q maximal accessible vaut 4π/λ : une anode Cu (λ ≈ 1,54 Å) plafonne vers 8 Å⁻¹, insuffisant pour une PDF résolue, alors qu'un faisceau synchrotron de haute énergie permet de dépasser 25 Å⁻¹ (Chupas et al. 2003). L'énergie conditionne aussi l'absorption, la fluorescence et la diffusion Compton à corriger. C'est la première donnée qu'un lecteur doit connaître pour juger la résolution en r. | P1, P3 |
| **Distance échantillon–détecteur et son étalonnage (CeO2, LaB6, Ni)**<br/>`sample_to_detector_distance` | mm | étalonnage | Avec un détecteur plan, la distance fixe à la fois la plage de Q couverte (courte distance pour atteindre un grand Q) et la résolution en Q (grande distance pour la résolution). Elle est étalonnée, avec le centre du faisceau et l'inclinaison du détecteur, sur une poudre étalon ; une erreur d'étalonnage dilate toute l'échelle des distances r. | P3, P1 |
| **Étalon de calibration et de résolution instrumentale (Ni, CeO2, LaB6 NIST SRM 660) et valeurs Qdamp, Qbroad tirées de son ajustement**<br/>`instrument_standard` |  | étalonnage | L'ajustement de la PDF d'un étalon bien cristallisé fixe les paramètres d'amortissement (Qdamp) et d'élargissement (Qbroad) liés à la résolution en Q, qu'on fige ensuite pour l'échantillon : sans eux, la décroissance de G(r) avec r serait attribuée à tort à une petite taille de domaine. PDFgui prévoit explicitement ces paramètres expérimentaux. | P5, P1 |
| **Contenant : capillaire de Kapton, de silice ou de borosilicate, diamètre et épaisseur ; capillaire vide mesuré**<br/>`sample_container` |  | échantillon | La diffusion du capillaire vide se superpose à celle de l'échantillon et doit être mesurée dans les mêmes conditions puis soustraite ; un capillaire en verre apporte ses propres pics de PDF (Si–O à 1,6 Å). Le diamètre fixe l'absorption et la quantité de matière dans le faisceau. | P1, P4 |
| **Plage de Q mesurée et Qmax retenu pour la transformée de Fourier (Qmin–Qmax)**<br/>`scan_range` | Å⁻¹ | traitement des données | La résolution en espace réel vaut environ 2π/Qmax et la troncature à Qmax crée des ondulations parasites autour des pics de G(r) ; deux PDF calculées avec des Qmax différents ne se comparent pas. Le Qmax retenu, souvent inférieur au Qmax mesuré pour couper le bruit, doit être publié. | P1, P4, P2 |
| **Réduction des données : intégration azimutale, soustraction du fond, composition chimique déclarée, corrections (Compton, polarisation, absorption) ou correction ad hoc (paramètre rpoly), logiciel (PDFgetX3, GudrunX, xPDFsuite)**<br/>`pdf_data_reduction` |  | traitement des données | La normalisation de I(Q) en S(Q) requiert la composition de l'échantillon et un ensemble de corrections ; PDFgetX3 les remplace par un filtrage ad hoc du signal lentement variable, réglé par le paramètre rpoly, et donne des PDF presque identiques aux méthodes classiques (Juhás et al.). Une composition erronée change l'échelle de G(r) et les facteurs d'agitation affinés. | P4, P1 |
| **Ajustement en espace réel : modèle (structure de départ, groupe d'espace, nanoparticule sphérique), plage de r ajustée, paramètres affinés (maille, positions, Uiso, delta2, diamètre de particule), logiciel (PDFgui/PDFfit2, DiffPy-CMI, TOPAS, RMCProfile)**<br/>`fitting`<br/>*seulement si : modèle structural affiné* |  | traitement des données | Le résultat dépend de la plage de r ajustée (un modèle peut convenir aux courtes distances et échouer au-delà, ce qui est l'information recherchée), des paramètres libérés et des corrélations atomiques (delta1, delta2). PDFfit2 ajuste paramètres de maille, positions, facteurs d'agitation anisotropes et effets expérimentaux ; sans ces choix, le Rw publié n'est pas interprétable. | P5, P1 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Installation et ligne de lumière (11-ID-B à l'APS, ID15 à l'ESRF, P02.1 à PETRA III…) ou instrument neutronique**<br/>`beamline` |  | instrument | La ligne fixe l'énergie disponible, le détecteur et la résolution en Q, donc l'amortissement instrumental de la PDF (paramètre Qdamp) ; la connaître permet d'utiliser les valeurs instrumentales publiées pour cette ligne. | P3 |
| **Détecteur bidimensionnel (plaque image, détecteur plan amorphe Si) ou balayage ponctuel**<br/>`detector` |  | instrument | La méthode d'acquisition rapide (RA-PDF) repose sur un détecteur 2D à grande distance angulaire, avec des temps de mesure de la seconde à quelques dizaines de secondes (Chupas et al. 2003) ; le détecteur impose ses corrections propres (polarisation, angle oblique, non-linéarité) et sa résolution en Q. | P3 |
| **Durée d'exposition par diagramme et nombre d'images sommées**<br/>`exposure_time` | s | acquisition | La statistique à grand Q, où l'intensité est faible et multipliée par Q dans la transformée, gouverne le bruit de la PDF ; Chupas et al. obtiennent des PDF de qualité en une à quelques dizaines de secondes au synchrotron, mais une source de laboratoire demande des heures. | P3 |
| **Température de mesure et environnement (cryostat, four, cellule in situ)**<br/>`measurement_temperature` | K | acquisition | La largeur des pics de G(r) contient l'agitation thermique : une mesure à basse température sépare mieux le désordre statique du désordre thermique. Les mesures in situ (cristallisation, réduction) suivent l'évolution des distances en fonction du temps ou de la température. | P1 |
| **Fonction de corrélation présentée et normalisation : G(r), g(r), D(r), T(r)**<br/>`pdf_function_definition` |  | traitement des données | Plusieurs fonctions de corrélation coexistent, avec des définitions et des normalisations différentes, ce qui crée des confusions dans la littérature (Keen 2001) : la hauteur ou l'aire d'un pic ne se compare qu'à fonction connue. | P2 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **P1** : Ouvrage de référence de la méthode : théorie de la diffusion totale et de la PDF, expériences aux rayons X, aux neutrons et aux électrons, réduction des données, extraction de l'information structurale, nanoparticules. DOI de l'ouvrage non relevé.
- **P2** : Jeu cohérent de définitions des fonctions de corrélation (G(r), g(r), D(r), T(r)) et comparaison avec les définitions concurrentes.
- **P3** : Méthode d'acquisition rapide avec rayons X de haute énergie et détecteur 2D (Qmax jusqu'à 28,5 Å⁻¹, une à quelques dizaines de secondes), devenue la pratique courante au synchrotron.
- **P4** : Logiciel de réduction le plus employé ; décrit la correction ad hoc et l'effet des paramètres de calcul (dont Qmax et rpoly) sur la PDF obtenue.
- **P5** : Programme d'ajustement en espace réel de référence : paramètres structuraux, corrélations atomiques et facteurs expérimentaux (Qdamp, Qbroad), enveloppe de nanoparticule.

</details>
