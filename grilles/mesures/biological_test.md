<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/biological_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/biological_test.md">Español</a></p>

# Essais biologiques in vitro : activité antibactérienne et antifongique, cytotoxicité, hémolyse, activité antioxydante

`biological_test` · [Retour aux grilles de mesure](README.md)

> Teste l'effet sur des bactéries, des champignons ou des cellules in vitro.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 13 essentiels, 3 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | CLSI M07-Ed12, Methods for Dilution Antimicrobial Susceptibility Tests for Bacteria That Grow Aerobically, 12e édition, Clinical and Laboratory Standards Institute, 2024. | recommandation | [lien](https://clsi.org/shop/standards/m07/) | pas encore |
| R2 | ISO 10993-5:2009, Biological evaluation of medical devices — Part 5: Tests for in vitro cytotoxicity (confirmée en 2022). | norme | [lien](https://committee.iso.org/standard/36406.html) | pas encore |
| R3 | Balouiri M., Sadiki M., Ibnsouda S. K., Methods for in vitro evaluating antimicrobial activity: A review, Journal of Pharmaceutical Analysis 6 (2016) 71–79. | revue | [DOI](https://doi.org/10.1016/j.jpha.2015.11.005) | pas encore |
| R4 | Wiegand I., Hilpert K., Hancock R. E. W., Agar and broth dilution methods to determine the minimal inhibitory concentration (MIC) of antimicrobial substances, Nature Protocols 3 (2008) 163–175. | revue | [DOI](https://doi.org/10.1038/nprot.2007.521) | pas encore |
| R5 | ISO 22196:2011, Measurement of antibacterial activity on plastics and other non-porous surfaces, 2e édition, 2011. | norme | [lien](https://webstore.ansi.org/standards/iso/iso221962011) | pas encore |
| R6 | Kroll A., Pillukat M. H., Hahn D., Schnekenburger J., Current in vitro methods in nanoparticle risk assessment: limitations and challenges, European Journal of Pharmaceutics and Biopharmaceutics 72 (2009) 370–377. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.ejpb.2008.08.009) | pas encore |

## Explication

Le matériau (poudre dispersée, extrait, surface ou disque imprégné) est mis en contact avec des micro-organismes ou des cellules dans des conditions de culture définies, puis on mesure une réponse : croissance bactérienne (concentration minimale inhibitrice par dilution, diamètre de zone d'inhibition par diffusion, réduction logarithmique sur surface), viabilité cellulaire (MTT, XTT, résazurine, rouge neutre), hémolyse ou piégeage de radicaux (DPPH, ABTS). Les résultats dépendent de la souche ou de la lignée, de l'inoculum, du milieu, du mode d'exposition, des témoins et des interférences entre nanomatériaux et lecture colorimétrique.

**Ce que la grille couvre.** Inclus : CMI, CMB, diffusion en gélose (disque, puits), essais de surface (ISO 22196, JIS Z 2801), courbes de croissance, inhibition de biofilm, cytotoxicité (ISO 10993-5), hémolyse, essais antioxydants, essais antifongiques. Exclus : les essais in vivo (hors corpus), la bioactivité par immersion en SBF (SBF_immersion), la libération d'un principe actif (release_test), l'imagerie des bactéries seule (SEM).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Activité antibactérienne ou antifongique (CMI, CMB, zone d'inhibition, réduction logarithmique)** `antibacterial` | µg/mL ; mm ; log | CMI : plus faible concentration sans croissance visible ; CMB : plus faible concentration tuant 99,9 % de l'inoculum ; réduction log = log(témoin) − log(traité) après 24 h (ISO 22196). | R1, R4, R5 |
| **Viabilité cellulaire, CI50, taux d'hémolyse, activité antioxydante** `biological` | % ; µg/mL | Viabilité = (A_traité − A_blanc)/(A_témoin − A_blanc) ; un matériau est réputé non cytotoxique si la viabilité reste ≥ 70 % du témoin (critère de l'ISO 10993-5 pour les extraits) ; CI50 par ajustement d'une courbe dose-réponse. | R2, R6 |

## Réglages

### Essentiels (13)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Méthode d'essai (microdilution en bouillon, dilution en gélose, diffusion en disque ou en puits, ISO 22196, MTT, XTT, hémolyse, DPPH)**<br/>`assay_method` |  | acquisition | La diffusion en gélose est qualitative : le diamètre de zone dépend de la diffusion de l'agent dans la gélose, faible pour des nanoparticules ; la dilution donne une CMI quantitative (Balouiri et al.). Une « activité antibactérienne » sans méthode n'est pas comparable. Citée dans les 41 mesures v2. | R3, R4 |
| **Norme ou protocole de référence suivi (CLSI M07, CLSI M02, ISO 22196, ISO 10993-5)**<br/>`standard` |  | acquisition | Les normes fixent milieu, inoculum, incubation, lecture et souches de contrôle ; un essai « selon CLSI » se refait sans autre précision, un essai « adapté » doit dire ce qui change. | R1, R5, R2 |
| **Souche ou lignée cellulaire avec sa référence de collection (ATCC, DSM) et son origine**<br/>`organism_or_cell_line` |  | échantillon | La sensibilité varie fortement entre Gram positif et Gram négatif, entre souches d'une même espèce (souches de référence ou isolats cliniques résistants) et entre lignées cellulaires (cancéreuses, fibroblastes, ostéoblastes). Sans numéro de collection, l'essai ne se reproduit pas. Citée dans 33 mesures v2 sur 36. | R1, R2 |
| **Inoculum : densité (échelle McFarland, UFC/mL), phase de croissance, volume**<br/>`inoculum` | UFC/mL | échantillon | La CMI augmente avec la densité de l'inoculum (effet inoculum) ; la norme CLSI M07 et le protocole de Wiegand et al. fixent une densité standardisée (≈ 5 × 10⁵ UFC/mL en microdilution) préparée à partir d'une culture en phase exponentielle. Vu hors grille dans 5 mesures v2. | R4, R1 |
| **Cytotoxicité : densité d'ensemencement des cellules, durée d'adhésion avant exposition**<br/>`cell_seeding_density` | cellules/puits | échantillon | Le signal MTT est proportionnel au nombre de cellules métaboliquement actives ; une densité trop forte atteint la confluence et masque la toxicité, trop faible rend le signal bruité. | R2 |
| **Milieu de culture (Mueller-Hinton, LB, DMEM + % de sérum) et additifs**<br/>`test_medium` |  | acquisition | La composition du milieu change la croissance et la biodisponibilité de l'agent : les ions phosphate et chlorure précipitent Ag+, les protéines du sérum forment une couronne sur les nanoparticules et modulent leur toxicité. Les normes imposent le Mueller-Hinton pour la CMI. Vu hors grille dans 2 mesures v2. | R1, R6 |
| **Mode d'exposition (dispersion du matériau, extrait selon ISO 10993-12, contact direct, surface) et préparation de la dispersion (ultrasons, dispersant)**<br/>`exposure_mode` |  | échantillon | Un extrait, un contact direct et une dispersion de nanoparticules ne mesurent pas la même chose (ISO 10993-5) ; l'agglomération et la sédimentation des nanoparticules changent la dose réellement reçue par les cellules. | R2, R6 |
| **Gamme de concentrations testées (et dilutions successives)**<br/>`concentration_range` | µg/mL | acquisition | Une CMI ou une CI50 n'a de sens qu'à l'intérieur de la gamme testée ; une gamme trop étroite donne « CMI > x ». Citée dans 29 mesures v2 sur 35. | R4, R2 |
| **Incubation : température, durée, atmosphère (CO2 5 %, aérobie), agitation, obscurité ou lumière**<br/>`incubation_conditions` |  | acquisition | La CMI se lit après 16–20 h à 35 °C pour la plupart des bactéries aérobies (CLSI M07) ; les essais de cytotoxicité durent 24 à 72 h ; une activité photo-induite exige de déclarer l'éclairement. Citées dans 38 mesures v2 sur 40. | R1, R2 |
| **Témoins : négatif (sans matériau, support seul), positif (antibiotique de référence, agent cytotoxique), solvant, souches de contrôle qualité**<br/>`control_treatments` |  | acquisition | Le témoin positif valide la sensibilité de l'essai, le témoin du support ou du solvant (DMSO, ligand libre, précurseur) montre ce qui ne revient pas au matériau ; les normes exigent des souches de contrôle qualité. | R1, R2 |
| **Contrôles d'interférence du matériau avec la lecture (puits sans cellules avec matériau, adsorption du colorant, absorbance propre)**<br/>`assay_interference_control` |  | étalonnage | Les nanoparticules adsorbent les colorants et les réactifs, absorbent ou diffusent la lumière et peuvent réduire elles-mêmes le MTT ; Kroll et al. recommandent des puits sans cellules contenant le matériau pour soustraire ces artefacts. Rarement fait, alors qu'une « viabilité » de 120 % en est souvent le signe. | R6 |
| **Lecture et calcul : longueur d'onde, soustraction du blanc, normalisation au témoin non traité, définition de la CMI ou de la CI50, mesure de zone (diamètre total ou net)**<br/>`viability_calculation` |  | traitement des données | La viabilité est rapportée au témoin non traité après soustraction du blanc ; la CMI est la plus faible concentration sans croissance visible (Wiegand et al.) ; un diamètre de zone peut inclure ou non le disque. La définition change la valeur rapportée. | R4, R2, R3 |
| **Répétitions techniques et biologiques (cultures ou expériences indépendantes)**<br/>`replicates` |  | acquisition | Trois puits d'une même suspension ne sont pas trois expériences ; ISO 22196 demande au moins des triples, et les différences entre matériaux ne s'interprètent qu'avec des répétitions biologiques. Absentes dans 8 mesures v2 sur 34. | R5, R4 |

### Recommandés (3)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Quantité de matériau par disque, par puits ou par surface (diffusion, surface)**<br/>`tested_material_dose` | µg | échantillon | En diffusion, le diamètre de zone dépend de la charge du disque ; en essai de surface, de la teneur en agent dans le matériau. Vu hors grille dans 9 mesures v2. | R3 |
| **Stérilisation ou décontamination du matériau avant essai (autoclave, UV, éthanol, filtration)**<br/>`material_sterilization` |  | échantillon | Une contamination microbienne fausse les essais cellulaires ; la stérilisation peut modifier le matériau (agrégation à l'autoclave, oxydation aux UV) et doit être déclarée. | R2 |
| **Traitement statistique (test, seuil de signification, correction pour comparaisons multiples)**<br/>`statistical_test` |  | traitement des données | Les différences de viabilité de quelques pour-cent ne sont significatives qu'avec un test approprié ; le test et le nombre de répétitions doivent accompagner les étoiles de signification. | R2 |

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Méthodes de référence de la CMI par macrodilution, microdilution en bouillon et dilution en gélose : milieux, inoculum, incubation, souches de contrôle qualité. La diffusion en gélose relève de CLSI M02.
- **R2** : Essais de cytotoxicité in vitro par extrait, contact direct ou indirect, sur cellules de mammifère ; critères d'évaluation (morphologie, MTT, XTT, rouge neutre, formation de colonies).
- **R3** : Revue des méthodes antimicrobiennes (diffusion en disque ou en puits, dilution, cytométrie, bioluminescence) avec leurs avantages et limites ; la diffusion est qualitative et dépend de la diffusion de l'agent dans la gélose.
- **R4** : Protocole détaillé de la CMI en gélose et en microplaque : préparation de l'inoculum standardisé, gamme de dilutions, lecture de la plus petite concentration sans croissance visible.
- **R5** : Activité antibactérienne d'une surface traitée : inoculum couvert d'un film, 24 h en atmosphère humide, comparaison en log de réduction à une surface non traitée, en triple ; exclut textiles (ISO 20743) et photocatalyseurs (ISO 27447).
- **R6** : Montre que les nanoparticules interfèrent avec les essais de cytotoxicité (adsorption des réactifs, absorbance et fluorescence propres, activité catalytique) et recommande des témoins sans cellules et la validation des essais.

</details>
