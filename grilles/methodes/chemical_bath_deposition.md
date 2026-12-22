<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/chemical_bath_deposition.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/chemical_bath_deposition.md">Español</a></p>

# Dépôt en bain chimique

`chemical_bath_deposition` · [Retour aux grilles de méthode](README.md)

> Un film pousse sur un substrat plongé dans une solution tiède, sans courant électrique.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 11 essentiels, 10 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | G. Hodes, Chemical Solution Deposition of Semiconductor Films, Marcel Dekker, New York, 2002 (ISBN 978-0-8247-0851-1). | livre de référence | [lien](https://www.routledge.com/Chemical-Solution-Deposition-Of-Semiconductor-Films/Hodes/p/book/9780429221583) | pas encore |
| R2 | G. Hodes, Semiconductor and ceramic nanoparticle films deposited by chemical bath deposition, Physical Chemistry Chemical Physics 9, 2181–2196, 2007. | revue | [DOI](https://doi.org/10.1039/B616684A) | pas encore |
| R3 | R. S. Mane, C. D. Lokhande, Chemical deposition method for metal chalcogenide thin films, Materials Chemistry and Physics 65(1), 1–31, 2000. | revue | [DOI](https://doi.org/10.1016/S0254-0584(00)00217-0) | pas encore |
| R4 | L. Vayssieres, Growth of arrayed nanorods and nanowires of ZnO from aqueous solutions, Advanced Materials 15(5), 464–466, 2003. | article fondateur | [DOI](https://doi.org/10.1002/adma.200390108) | pas encore |
| R5 | L. E. Greene, M. Law, J. Goldberger, F. Kim, J. C. Johnson, Y. Zhang, R. J. Saykally, P. Yang, Low-temperature wafer-scale production of ZnO nanowire arrays, Angewandte Chemie International Edition 42, 3031–3034, 2003. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1002/anie.200351461) | pas encore |

## Explication

Croissance d'un film ou d'un réseau de nanostructures sur un substrat immergé dans une solution de précurseurs, à basse température (ambiante à environ 95 °C), à pression ambiante et sans courant imposé. La sursaturation est maintenue faible par libération lente d'un des ions (thiourée ou thioacétamide pour S²⁻, sélénosulfate pour Se²⁻, hexaméthylènetétramine ou urée pour OH⁻) et par complexation du cation (ammoniaque, citrate, triéthanolamine), si bien que la croissance se fait ion par ion sur le substrat ou par adsorption d'agrégats colloïdaux formés dans le bain. Produits typiques : films de CdS, ZnS, PbS, CdSe, réseaux de nanobâtonnets de ZnO sur couche de germination, oxydes et hydroxydes.

**Ce que la grille couvre.** Inclus : dépôt en bain ouvert ou en flacon fermé placé à l'étuve sous 100 °C, croissance de nanobâtonnets de ZnO sur couche de germination (souvent appelée « hydrothermale » par les auteurs), SILAR si elle est décrite comme bains successifs (à signaler, voir journal). La préparation de la couche de germination (spin coating, pulvérisation, recuit) fait partie de la voie et est décrite par le paramètre seed_layer ; ses propres étapes gardent les grilles de leurs actions. Exclus : autoclave scellé chauffé au-dessus de 100 °C (hydrothermal), dépôt sous courant (electrochemical_synthesis), dépôt d'une encre ou d'une solution par centrifugation ou trempage-retrait (solution_film_deposition), précipitation en poudre sans substrat (precipitation), recuit ultérieur (action anneal, méthode thermal_treatment).

**Étapes habituelles** : `wash`, puis `spin_coat`, puis `anneal`, puis `dissolve`, puis `mix`, puis `adjust_ph`, puis `transfer`, puis `heat`, puis `react`, puis `dry`.

## Paramètres

### Essentiels (11)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Substrat (nature, orientation cristalline, conducteur ou non)**<br/>`substrate` |  | transfer | La croissance démarre par nucléation hétérogène sur le substrat : verre, ITO, FTO, silicium ou polymère n'offrent pas les mêmes sites, et l'orientation d'un substrat cristallin peut imposer l'épitaxie. Le substrat est presque toujours nommé, mais sa qualité (fournisseur, résistance carrée d'un oxyde conducteur) rarement. | R1, R3 |
| **Nettoyage et activation du substrat (détergent, ultrasons, solvants, acide, plasma, UV-ozone)**<br/>`substrate_cleaning` |  | wash | Une contamination organique ou une surface hydrophobe empêche la nucléation uniforme et donne des films lacunaires ou non adhérents ; les protocoles enchaînent détergent, acétone, éthanol, eau sous ultrasons, parfois un traitement acide ou plasma. La séquence est souvent donnée, rarement les durées. | R1, R3 |
| **Couche de germination (méthode, précurseur, nombre de couches, épaisseur, recuit)**<br/>`seed_layer` |  | spin_coat | Pour les nanobâtonnets de ZnO, la couche de nanocristaux de germination (5–10 nm, déposée par centrifugation ou trempage puis recuite, ou par pulvérisation) fixe la densité, l'alignement et le diamètre des bâtonnets ; le recuit de la couche améliore l'adhérence et la texture. Sans couche de germination, la croissance est clairsemée ou désorientée. Les articles décrivent parfois la couche dans une voie séparée ou par renvoi à un travail antérieur. | R5, R4 |
| **Sel métallique (nature, contre-ion, hydratation)**<br/>`precursor_identity` |  | dissolve | Le sel apporte le cation et un contre-ion qui peut complexer ou s'incorporer (acétate, chlorure, nitrate, sulfate) ; pour le ZnO, nitrate et acétate de zinc ne donnent pas la même morphologie, et pour les sulfures le contre-ion change la vitesse de dépôt. L'hydratation fixe la quantité réelle. | R2, R3 |
| **Concentration du cation dans le bain**<br/>`molar_concentration` | mol/L | dissolve | La concentration en cation, avec la vitesse de libération de l'anion, fixe la sursaturation : trop haute, la précipitation homogène dans le bain l'emporte, consomme les réactifs et dépose des agrégats poudreux ; trop basse, le dépôt est lent et mince. Pour le ZnO, elle module aussi le diamètre des bâtonnets. Elle est en général donnée. | R1, R4 |
| **Source d'anion ou de base à libération lente (thiourée, thioacétamide, sélénosulfate, HMTA, urée)**<br/>`anion_source` |  | dissolve | Le principe de la méthode est la génération lente de l'anion dans tout le bain : thiourée et thioacétamide s'hydrolysent en S²⁻ à des vitesses différentes, l'hexaméthylènetétramine libère OH⁻ et sert de tampon et d'agent de forme pour le ZnO. La nature et la concentration de cette source commandent la vitesse et le mécanisme de croissance (ion par ion ou par agrégats). | R1, R2, R3 |
| **Agent complexant (ammoniaque, citrate, triéthanolamine, EDTA) et concentration**<br/>`complexing_agent` | mol/L | dissolve | Le complexant maintient le cation libre à très faible concentration pour éviter la précipitation dans le bain et favoriser la croissance sur le substrat ; changer le complexant ou sa concentration change la vitesse de dépôt, l'épaisseur finale et la taille des cristallites. Pour les sulfures, c'est souvent le premier paramètre ajusté. | R1, R3 |
| **Rapports molaires des réactifs (cation / source d'anion / complexant)**<br/>`molar_ratio` | mol/mol | mix | Le rapport cation/source d'anion (par exemple Zn/HMTA souvent équimolaire) et le rapport complexant/cation fixent ensemble la sursaturation et la stœchiométrie du film ; un excès de soufre ou de cation se retrouve dans le film. Il se calcule si les concentrations sont toutes données. | R3, R4 |
| **pH du bain**<br/>`ph` |  | adjust_ph | Le pH commande l'hydrolyse de la thiourée ou de la thioacétamide (beaucoup plus rapide en milieu basique), l'équilibre de complexation par l'ammoniaque et la formation d'hydroxydes parasites ; pour le ZnO, il change la vitesse de croissance selon l'axe c. Il est fixé par l'ammoniaque ou l'HMTA et rarement mesuré. | R1, R3 |
| **Température du bain pendant le dépôt**<br/>`temperature` | °C | react | La température accélère la décomposition de la source d'anion et la croissance ; les dépôts de sulfures se font de l'ambiante à 80 °C, la croissance du ZnO vers 85–95 °C. Au-dessus de 100 °C en enceinte scellée, il s'agit d'une voie hydrothermale. Toujours à relever, avec la manière de chauffer (étuve, bain thermostaté). | R1, R5 |
| **Durée du dépôt**<br/>`duration` | h | react | L'épaisseur ou la longueur des bâtonnets croît avec la durée jusqu'à épuisement du bain, puis plafonne ou régresse (redissolution, détachement) ; deux durées données à une même température ne sont donc pas interchangeables. Presque toujours donnée. | R2, R4 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Mise en température (bain préchauffé ou chauffé avec le substrat, montée)**<br/>`heating_rate` | °C/min | heat | Si le substrat est plongé dans un bain déjà chaud, la croissance démarre tout de suite ; si le bain est chauffé avec le substrat, une partie de la nucléation a lieu pendant la montée, avec un autre rapport entre précipitation homogène et croissance sur le substrat. Cette information est presque toujours absente. | R1 |
| **Position du substrat (face vers le bas, vertical, incliné, flottant)**<br/>`substrate_orientation` |  | transfer | Les agrégats formés dans le bain sédimentent sur une face tournée vers le haut et y laissent un dépôt poudreux ; placer le substrat face vers le bas ou verticalement limite ce dépôt parasite, comme dans la croissance de ZnO sur plaquette entière. La position est souvent dite (« face down ») et doit être relevée. | R5, R1 |
| **Récipient (ouvert, flacon fermé, bécher, flacon en verre ou en PTFE) et mode de chauffage**<br/>`reactor_type` |  | react | Un récipient ouvert perd de l'ammoniaque et de l'eau, ce qui fait dériver pH et concentrations au cours du dépôt ; un flacon fermé à l'étuve garde la composition. Le matériau du récipient offre aussi des sites de nucléation concurrents. Le récipient permet en outre de distinguer cette voie d'une voie hydrothermale en autoclave. | R5, R1 |
| **Volume du bain (et surface de substrat immergée)**<br/>`volume` | mL | mix | Le rapport entre volume de bain et surface à couvrir fixe la quantité de matière disponible par unité de surface, donc l'épaisseur maximale atteignable avant épuisement ; transposer un protocole à un substrat plus grand sans changer le volume donne un film plus mince. Le volume est souvent donné, la surface rarement. | R1 |
| **Agitation du bain**<br/>`stirring_speed` | rpm | react | L'agitation renouvelle la solution au contact du substrat et peut améliorer l'uniformité, mais elle favorise aussi la précipitation homogène et le dépôt d'agrégats ; beaucoup de croissances de ZnO se font sans agitation. Il faut savoir si le bain était agité ou immobile. | R1 |
| **Additif de forme (polyéthylèneimine, citrate, tensioactif) et concentration**<br/>`growth_modifier` |  | dissolve | Un additif qui s'adsorbe sur les faces latérales (polyéthylèneimine pour le ZnO) augmente le rapport longueur/diamètre des bâtonnets ; un citrate favorise au contraire des plaquettes. Essentiel quand présent. | R4, R2 |
| **Nombre de dépôts successifs (renouvellement du bain)**<br/>`repetitions` |  | react | Comme un bain s'épuise, les films épais ou les bâtonnets longs s'obtiennent par plusieurs dépôts dans des bains neufs ; le nombre de cycles fixe alors l'épaisseur et peut créer des interfaces entre couches. À relever avec la durée de chaque cycle. | R1 |
| **Rinçage après dépôt (solvant, ultrasons)**<br/>`wash_solvent` |  | wash | Le rinçage, parfois sous ultrasons, retire les agrégats faiblement liés déposés depuis le bain ; il change donc l'épaisseur et la rugosité mesurées. Souvent donné sans durée. | R1, R2 |
| **Température de séchage**<br/>`temperature` | °C | dry | Le séchage retire l'eau et les espèces adsorbées ; un séchage à chaud peut déjà déshydrater un hydroxyde en oxyde. Le recuit à plus haute température qui suit souvent relève de l'action anneal. | R1 |
| **Épaisseur du film ou longueur des nanostructures obtenues**<br/>`thickness` | nm | react | L'épaisseur atteinte (profilométrie, MEB en coupe) est le contrôle le plus direct que le protocole a été reproduit et sert à normaliser les propriétés optiques et électriques. Elle est souvent donnée dans les résultats plutôt que dans la synthèse. | R2 |

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Ouvrage de référence du dépôt en bain chimique : principes, mécanismes ion par ion et par agrégats, complexants, pH, température, substrat, semi-conducteurs déposés. Fond de la grille ; les catalogues donnent 2002 ou 2003. Contenu non consulté au-delà de la table des matières.
- **R2** : Revue des films de sulfures, séléniures et oxydes déposés en bain chimique : taille des cristallites, morphologie, effet des conditions.
- **R3** : Revue très citée du dépôt en bain chimique des chalcogénures : paramètres de préparation (concentrations, complexant, pH, température, substrat) et mécanismes de croissance.
- **R4** : Croissance en solution aqueuse, sans gabarit ni tensioactif, de réseaux orientés de nanobâtonnets de ZnO ; référence des paramètres concentration, durée et rapports Zn/HMTA.
- **R5** : Couche de germination de nanocristaux de ZnO (5–10 nm, recuite à 150 °C) puis croissance à 90 °C, plaquette suspendue face vers le bas en récipient ouvert ; source pour la couche de germination, la position du substrat et le récipient. Copie de l'auteur en ligne.

</details>
