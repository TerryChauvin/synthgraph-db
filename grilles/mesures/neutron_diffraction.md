<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/neutron_diffraction.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/neutron_diffraction.md">Español</a></p>

# Diffraction des neutrons sur poudre (longueur d'onde fixe ou temps de vol)

`neutron_diffraction` · [Retour aux grilles de mesure](README.md)

> Localise les atomes légers et l'ordre magnétique, que les rayons X voient mal.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 7 recommandés |
| **Sources** | 8, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| N1 | Copley J. R. D., The Fundamentals of Neutron Powder Diffraction, NIST Recommended Practice Guide, NIST Special Publication 960-2, 2001. | livre de référence | [DOI](https://doi.org/10.6028/NBS.SP.960-2) | pas encore |
| N2 | Kisi E. H., Howard C. J., Applications of Neutron Powder Diffraction, Oxford University Press, Oxford, 2008. | livre de référence | sans lien | pas encore |
| N3 | Sears V. F., Neutron scattering lengths and cross sections, Neutron News 3(3) (1992) 26–37 ; table reprise par le NIST Center for Neutron Research. | livre de référence | [lien](https://www.ncnr.nist.gov/resources/n-lengths/list.html) | pas encore |
| N4 | McCusker L. B., Von Dreele R. B., Cox D. E., Louër D., Scardi P., Rietveld refinement guidelines, Journal of Applied Crystallography 32 (1999) 36–50 (Commission on Powder Diffraction de l'IUCr). | recommandation | [DOI](https://doi.org/10.1107/S0021889898009856) | pas encore |
| N5 | Rietveld H. M., A profile refinement method for nuclear and magnetic structures, Journal of Applied Crystallography 2 (1969) 65–71. | article fondateur | [DOI](https://doi.org/10.1107/S0021889869006558) | pas encore |
| N6 | Black D. R., Mendenhall M. H., Henins A., Filliben J., Cline J. P., Certification of SRM 640f line position and line shape standard for powder diffraction, Powder Diffraction (2020). | recommandation | [DOI](https://doi.org/10.1017/S0885715620000366) | pas encore |
| N7 | Toby B. H., R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21 (2006) 67–70. | revue | [DOI](https://doi.org/10.1154/1.2179804) | pas encore |
| N8 | Peterson V. K., Liu Y., Brown C. M., Kepert C. J., Neutron powder diffraction study of D2 sorption in Cu3(1,3,5-benzenetricarboxylate)2, Journal of the American Chemical Society 128 (2006) 15578. | article sur l'effet d'un paramètre | [lien](https://www.ncnr.nist.gov/instruments/bt1/pdf/bt1_papers_2006NDP%20study.pdf) | pas encore |

## Explication

Des neutrons thermiques (réacteur, longueur d'onde fixe sélectionnée par un monochromateur, typiquement 1–2,5 Å) ou un spectre polychromatique pulsé (source de spallation, analyse en temps de vol) sont diffusés par les noyaux de l'échantillon ; les raies de Bragg obéissent à la même loi que pour les rayons X. La longueur de diffusion varie irrégulièrement d'un élément et d'un isotope à l'autre et ne décroît pas avec l'angle : la technique localise les atomes légers (H/D, Li, O, N) à côté d'atomes lourds, distingue des voisins du tableau périodique et, par le moment magnétique du neutron, détermine les structures magnétiques. L'analyse se fait par affinement Rietveld.

**Ce que la grille couvre.** Inclus : diffraction de poudre aux neutrons, à longueur d'onde fixe ou en temps de vol, à température ambiante, basse ou haute, sous gaz adsorbé (D2, CO2) ou in operando ; affinement Rietveld et combiné rayons X + neutrons. Exclus : la diffusion totale aux neutrons analysée en fonction de distribution de paires (rattachée à total_scattering_pdf, dont la grille vaut aussi pour les neutrons), la diffusion aux petits angles (SANS), la diffusion inélastique et quasi élastique, la diffraction sur monocristal.

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Résultat d'affinement : facteurs d'accord, positions atomiques, occupations de sites, facteurs d'agitation thermique, fractions de phases** `structure_fit` | % | Affinement Rietveld (Rietveld 1969, conçu pour les neutrons) avec les longueurs de diffusion de Sears ; les occupations des atomes légers (Li, H/D, O) sont la valeur ajoutée principale par rapport aux rayons X. Les facteurs d'accord dépendent du fond (fort pour un échantillon hydrogéné). | N5, N4, N7 |
| **Paramètres de maille** `lattice_parameter` | Å | Affinés sur tout le diagramme ; leur valeur absolue dépend de l'étalonnage de la longueur d'onde ou des constantes de temps de vol sur un étalon. | N4, N6 |
| **Phases présentes** `phase` |  | Identification par les raies de Bragg nucléaires (et magnétiques) ; les raies du conteneur ou de l'environnement doivent être identifiées et exclues. | N1 |
| **Longueurs de liaison et distances interatomiques, y compris vers H/D ou Li** `bond_length` | Å | Calculées à partir des paramètres de maille et des positions affinées ; plus précises qu'aux rayons X pour les atomes légers grâce à leur longueur de diffusion comparable à celle des atomes lourds. | N1, N8 |
| **Similitude entre modèles structuraux** `structure_similarity` |  | Comparaison des structures affinées (déplacements atomiques, déformation spontanée) à partir des résultats d'affinement. | N4 |
| **Structure magnétique et moment par site (extension proposée de la propriété magnetic)** `magnetic` | μB | Affinement des raies magnétiques (diffusion par le moment du neutron) ; le vocabulaire rattache aujourd'hui magnetic à la seule magnétométrie, ce rattachement est proposé ici. | N1, N5 |

## Réglages

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Source et instrument : réacteur ou source de spallation, nom de l'installation et du diffractomètre (D2B, HRPD, POLARIS, BT-1, ECHIDNA…)**<br/>`beamline` |  | instrument | L'instrument fixe la résolution (très différente entre un diffractomètre haute résolution et un instrument à fort flux), la plage de d accessible et la fonction de profil à employer dans l'affinement ; les lignes directrices de l'IUCr traitent séparément longueur d'onde fixe et temps de vol. Sans le nom de l'instrument, un lecteur ne peut retrouver ni le profil instrumental ni la plage mesurée. | N2, N4 |
| **Longueur d'onde (instrument à longueur d'onde fixe) ou plage de temps de vol et bancs de détecteurs (temps de vol)**<br/>`radiation` | Å | instrument | À longueur d'onde fixe, λ convertit 2θ en d et doit être affinée ou étalonnée sur un étalon, la valeur nominale du monochromateur n'étant pas assez exacte pour des paramètres de maille absolus. En temps de vol, la conversion temps → d dépend de constantes d'étalonnage propres à chaque banc (DIFC, DIFA, ZERO). La longueur d'onde fixe aussi l'absorption, proportionnelle à λ pour la plupart des éléments (Copley). | N1, N4 |
| **Conteneur : vanadium, aluminium, alliage Ti-Zr à diffusion nulle, silice ; diamètre et épaisseur de paroi ; montage étanche (gant, indium)**<br/>`sample_container` |  | échantillon | Le vanadium diffuse presque uniquement de façon incohérente et ne donne pratiquement pas de raies de Bragg, d'où son emploi courant (Copley) ; l'aluminium ou le cuivre d'un environnement échantillon ajoutent des raies qu'il faut exclure ou affiner. Le diamètre fixe la correction d'absorption et contribue à la largeur des raies. Les échantillons sensibles à l'air (hydrures, matériaux de batterie) doivent être scellés en boîte à gants, ce qui doit être dit. | N1, N8 |
| **Substitution isotopique : deutération (D au lieu de H), 7Li au lieu du lithium naturel, 11B, autres isotopes**<br/>`isotopic_substitution` |  | échantillon | L'hydrogène a une section efficace incohérente d'environ 80 barns qui crée un fond très élevé ; on deutère donc les échantillons ou on charge D2 au lieu de H2 (Copley ; Peterson et al.). Le 6Li, le 10B, le cadmium ou le gadolinium absorbent fortement et imposent un isotope enrichi ou une correction d'absorption. La composition isotopique change aussi les longueurs de diffusion à entrer dans l'affinement (Sears 1992). C'est une étape de synthèse à part entière, souvent décrite en annexe seulement. | N1, N3, N8 |
| **Température de mesure et environnement (cryostat, four, cellule sous gaz ou électrochimique), avec pression de gaz chargé**<br/>`measurement_temperature` | K | acquisition | On mesure souvent à basse température (quelques kelvins) pour réduire l'agitation thermique et localiser des molécules adsorbées ou des ordres magnétiques ; les positions, les occupations et les paramètres de maille dépendent de la température. Pour une mesure sous gaz, la quantité chargée par site (par exemple D2 par métal) est la variable de l'expérience. | N8, N1 |
| **Affinement : Rietveld seul ou combiné avec des données X, logiciel (GSAS-II, FullProf, TOPAS, Jana), fonction de profil (Gauss, pseudo-Voigt, convolution temps de vol), paramètres affinés et contraintes**<br/>`profile_fitting` |  | traitement des données | Le résultat d'un affinement neutronique dépend du modèle de départ, des contraintes (occupations liées, facteurs d'agitation communs) et de la fonction de profil propre à l'instrument ; un affinement combiné X + neutrons contraint mieux les occupations mixtes. Les lignes directrices de l'IUCr et Toby (2006) indiquent ce qu'il faut publier pour juger un affinement. | N4, N5, N7 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Plage angulaire en 2θ ou plage de d couverte (par banc en temps de vol)**<br/>`scan_range` | ° 2θ ; Å | acquisition | Les petites valeurs de d (grands angles, bancs rétrodiffusés) portent l'information sur les déplacements atomiques et les facteurs d'agitation thermique ; les grandes valeurs de d sont nécessaires aux raies magnétiques. Une plage tronquée limite le nombre de paramètres affinables indépendamment. | N4, N1 |
| **Masse ou volume d'échantillon mesuré**<br/>`sample_amount` | g | échantillon | La diffusion neutronique étant faible, il faut en général plusieurs grammes de poudre (les lignes directrices de l'IUCr indiquent des échantillons nettement plus gros qu'en rayons X), ce qui contraint la synthèse ; la masse conditionne la statistique, l'absorption et la diffusion multiple. Une synthèse faite à l'échelle du milligramme et un échantillon neutronique de 5 g ne sont pas forcément le même matériau. | N4 |
| **Durée d'acquisition par diagramme (ou charge de protons accumulée en temps de vol, en µA·h)**<br/>`exposure_time` | h | acquisition | La durée fixe la statistique et donc l'incertitude sur les paramètres affinés, en particulier les occupations des atomes légers ; en temps de vol, elle s'exprime souvent en charge de protons sur la cible, à rapporter tel quel. | N4, N8 |
| **Étalon : silicium NIST SRM 640, LaB6 (au 11B) SRM 660, Na2Ca3Al2F14 (NAC), Y2O3 ; mesure du vanadium pour la normalisation des détecteurs**<br/>`instrument_standard` |  | étalonnage | L'étalon fixe la longueur d'onde (ou les constantes temps → d) et le profil instrumental ; le NIST certifie le SRM 640 pour les diffractomètres de poudre aux rayons X et aux neutrons. La mesure d'un barreau de vanadium normalise l'efficacité des détecteurs. Sans étalon, les paramètres de maille absolus ne sont pas comparables entre instruments. | N6, N1 |
| **Correction d'absorption et de diffusion multiple (coefficient μR, modèle cylindrique)**<br/>`absorption_correction` |  | traitement des données | Pour des échantillons contenant Li, B, Cd, Gd ou beaucoup d'hydrogène, l'absorption atténue différemment les raies selon l'angle (ou la longueur d'onde en temps de vol) et biaise les facteurs d'agitation thermique et les occupations si elle n'est pas corrigée. Les lignes directrices de l'IUCr en font une étape de l'affinement. | N1, N4 |
| **Longueurs de diffusion utilisées (table de Sears 1992 ou valeurs isotopiques)**<br/>`scattering_lengths` | fm | traitement des données | Les occupations affinées sont proportionnelles au contraste de longueurs de diffusion ; deux éléments de longueurs proches (Mn −3,73 fm et Ti −3,44 fm) ne se distinguent pas, et une composition isotopique enrichie impose d'entrer des valeurs non standard. La table de référence est celle de Sears (1992), reprise par le NIST. | N3 |
| **Logiciel de réduction des données de l'installation et d'affinement**<br/>`software` |  | traitement des données | Les données neutroniques passent par une réduction propre à l'installation (normalisation au vanadium, regroupement des détecteurs, correction de fond du conteneur) avant l'affinement ; nommer les logiciels permet de refaire l'analyse sur les données déposées. | N4 |

<details>
<summary>Ce que chaque source apporte (8)</summary>

- **N1** : Guide de pratique du NIST : principes, sources et instruments, absorption (Li, B, Cd, Gd), diffusion incohérente de l'hydrogène (~80 barns) et intérêt de la deutération, conteneurs en vanadium, diffraction magnétique, affinement Rietveld. Référence de fond accessible de la grille.
- **N2** : Ouvrage de référence sur la diffraction neutronique de poudre et ses applications (instruments, résolution, études in situ, structures magnétiques). Vu cité dans « Neutron diffraction: a primer » (Z. Kristallogr. 2024) avec l'année 2012 (réimpression) ; année de première édition et DOI à vérifier depuis le PC.
- **N3** : Table de référence des longueurs de diffusion cohérente et incohérente et des sections efficaces d'absorption de tous les éléments et isotopes, utilisée par les logiciels d'affinement.
- **N4** : Recommandations de l'IUCr, avec des sections propres aux neutrons à longueur d'onde fixe (géométrie Debye-Scherrer, échantillons plus gros) et en temps de vol.
- **N5** : Article fondateur de l'affinement de profil, développé pour les structures nucléaires et magnétiques en diffraction neutronique.
- **N6** : Le NIST indique que ses matériaux de référence de diffraction servent à évaluer les diffractomètres de poudre aux rayons X et aux neutrons ; certification du paramètre de maille du silicium.
- **N7** : Interprétation des facteurs d'accord d'un affinement et de leur dépendance au fond et au temps de comptage.
- **N8** : Exemple de protocole complet : conteneur en vanadium, longueur d'onde 2,0787 Å, plage 4–145° 2θ, chargement de D2 (et non H2, à cause de la diffusion incohérente de H) à des rapports D2/Cu donnés, mesure à 5 K ; montre l'effet de la quantité chargée sur l'occupation des sites.

</details>
