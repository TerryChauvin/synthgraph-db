<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/microwave_assisted.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/microwave_assisted.md">Español</a></p>

# Synthèse en solution assistée par micro-ondes

`microwave_assisted` · [Retour aux grilles de méthode](README.md)

> Les micro-ondes chauffent directement la solution, donc vite et dans la masse.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 12 recommandés |
| **Sources** | 9, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Kappe C. O., Controlled Microwave Heating in Modern Organic Synthesis, Angewandte Chemie International Edition 43, 6250–6284, 2004. | revue | [DOI](https://doi.org/10.1002/anie.200400655) | pas encore |
| R2 | Bilecka I., Niederberger M., Microwave chemistry for inorganic nanomaterials synthesis, Nanoscale 2, 1358–1374, 2010. | revue | [DOI](https://doi.org/10.1039/b9nr00377k) | pas encore |
| R3 | Baghbanzadeh M., Carbone L., Cozzoli P. D., Kappe C. O., Microwave-assisted synthesis of colloidal inorganic nanocrystals, Angewandte Chemie International Edition 50, 11312–11359, 2011. | revue | [DOI](https://doi.org/10.1002/anie.201101274) | pas encore |
| R4 | Herrero M. A., Kremsner J. M., Kappe C. O., Nonthermal Microwave Effects Revisited: On the Importance of Internal Temperature Monitoring and Agitation in Microwave Chemistry, Journal of Organic Chemistry 73, 36–47, 2008. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/jo7022697) | pas encore |
| R5 | Obermayer D., Kappe C. O., On the importance of simultaneous infrared/fiber-optic temperature monitoring in the microwave-assisted synthesis of ionic liquids, Organic & Biomolecular Chemistry 8, 114–121, 2010. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/b918407d) | pas encore |
| R6 | Damm M., Kappe C. O., Parallel microwave chemistry in silicon carbide reactor platforms: an in-depth investigation into heating characteristics, Molecular Diversity 13, 529–543, 2009. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1007/s11030-009-9167-3) | pas encore |
| R7 | Pein A., Baghbanzadeh M., Rath T., Haas W., Maier E., Amenitsch H., Hofer F., Kappe C. O., Trimmel G., Investigation of the formation of CuInS2 nanoparticles by the oleylamine route: comparison of microwave-assisted and conventional syntheses, Inorganic Chemistry 50, 193–200, 2011. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ic101651p) | pas encore |
| R8 | Chikan V., McLaurin E. J., Rapid Nanoparticle Synthesis by Magnetic and Microwave Heating, Nanomaterials 6(5), 85, 2016. | revue | [DOI](https://doi.org/10.3390/nano6050085) | pas encore |
| R9 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3762/bjoc.9.244) | pas encore |

## Explication

Synthèse en solution dont le chauffage est assuré par l'absorption diélectrique d'un rayonnement micro-ondes (le plus souvent 2,45 GHz) par le solvant, les ions ou les précurseurs, en récipient ouvert (reflux) ou fermé (flacon scellé, réacteur sous pression). Le chauffage volumique et rapide (« flash heating ») raccourcit les durées de plusieurs heures à quelques minutes et favorise une nucléation brève ; les études contrôlées attribuent l'essentiel des différences avec le chauffage classique à la température réelle et à son homogénéité, non à un effet non thermique. Domaine : 60–250 °C, jusqu'à 20–30 bar en réacteur dédié. Produits : nanocristaux colloïdaux, oxydes, MOF, zéolithes, points de carbone.

**Ce que la grille couvre.** Inclus : toute voie en phase liquide où les micro-ondes sont la source de chaleur, en four domestique modifié ou en réacteur dédié mono- ou multimode, ouvert ou scellé ; les variantes « micro-ondes hydrothermal » et « micro-ondes solvothermal » relèvent de cette méthode, éventuellement associée à hydrothermal ou solvothermal si l'article insiste sur l'autoclave. Exclus : frittage ou calcination d'un solide aux micro-ondes (thermal_treatment), plasma micro-ondes (plasma_synthesis), combustion amorcée aux micro-ondes (solution_combustion), séchage micro-ondes seul (étape dry d'une autre voie), réacteur continu chauffé par micro-ondes (flow_synthesis avec cette méthode en second).

**Étapes habituelles** : `dissolve`, puis `mix`, puis `add`, puis `adjust_ph`, puis `stir`, puis `transfer`, puis `microwave_heating`, puis `cool`, puis `centrifuge`, puis `filter`, puis `dialyze`, puis `wash`, puis `dry`, puis `collect`.

## Paramètres

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature des précurseurs (sel et contre-ion, hydratation, complexe ou ligand)**<br/>`precursor_identity` |  | dissolve | Les ions et les précurseurs polaires absorbent eux-mêmes les micro-ondes : changer de contre-ion ou de concentration ionique change l'absorption et la vitesse de chauffe, en plus de la chimie. La nature exacte des précurseurs est donc doublement nécessaire. | R2, R3 |
| **Solvant (nature et mélange), avec son pouvoir d'absorption (tangente de pertes)**<br/>`solvent` |  | mix | La vitesse de chauffe dépend de la tangente de pertes du milieu : l'éthylène glycol, l'eau ionique ou le DMSO chauffent très vite, l'octadécène ou le toluène presque pas, sauf si un précurseur ou un suscepteur absorbe. Dans les solvants peu absorbants, c'est la paroi qui chauffe et le capteur infrarouge surestime la température de la solution. Le solvant fixe donc à la fois la chimie et la réalité du chauffage. | R3, R8, R2 |
| **Concentration des précurseurs**<br/>`molar_concentration` | mol/L | mix | Comme en chauffage classique, la concentration fixe la sursaturation et le nombre de germes ; s'y ajoute qu'une solution plus ionique absorbe davantage et chauffe plus vite. Les comparaisons micro-ondes contre chauffage classique ne sont valides qu'à concentration, volume et profil identiques. | R7, R3 |
| **Rapports molaires des réactifs (cations, ligand, base, agent de surface)**<br/>`molar_ratio` |  | mix | Les rapports fixent la phase et la stœchiométrie comme dans la voie classique correspondante ; dans les durées très courtes du micro-ondes, un écart de rapport peut laisser des intermédiaires non transformés. À donner explicitement, pas seulement en masses. | R2 |
| **Ligand, tensioactif ou polymère stabilisant (nature, quantité)**<br/>`capping_agent` |  | add | Les nanocristaux colloïdaux préparés aux micro-ondes reposent sur les mêmes ligands qu'en chauffage classique (oléylamine, acide oléique, PVP) ; leur quantité fixe la taille et la forme, et certains ligands polaires contribuent à l'absorption. | R3, R7 |
| **Appareil (réacteur dédié monomode ou multimode, four domestique modifié), marque et modèle**<br/>`microwave_reactor_type` |  | microwave_heating | Un four domestique ne contrôle ni la température ni l'homogénéité du champ : la puissance est hachée par cycles, la position du récipient compte et la température réelle est inconnue, ce qui rend la synthèse difficilement reproductible. Un réacteur monomode concentre le champ sur un petit volume ; un multimode traite plusieurs récipients avec des points chauds. Le modèle permet de retrouver le mode de mesure de température et la puissance maximale. | R1, R2 |
| **Récipient (ouvert à reflux ou scellé ; verre, PTFE, carbure de silicium ; volume)**<br/>`reactor_type` |  | microwave_heating | En récipient scellé, on dépasse le point d'ébullition sous pression ; en ouvert, la température est plafonnée au reflux. Le matériau compte : un flacon en carbure de silicium absorbe les micro-ondes et chauffe le milieu par conduction, ce qui supprime l'effet propre du champ et les points chauds (méthode de contrôle des effets non thermiques). Le volume du récipient fixe aussi le remplissage et la pression. | R6, R5 |
| **Température de palier (consigne atteinte)**<br/>`temperature` | °C | microwave_heating | Quand la température interne est correctement mesurée et le mélange agité, micro-ondes et chauffage classique donnent les mêmes nanocristaux de CuInS2 (phase, taille, distribution, propriétés optiques) : la température est donc le paramètre qui porte l'essentiel de l'effet. Une synthèse décrite seulement par une puissance n'est pas reproductible. | R7, R4 |
| **Mode de mesure de la température (capteur infrarouge extérieur, sonde à fibre optique interne, thermocouple blindé)**<br/>`temperature_measurement_method` |  | microwave_heating | Le capteur infrarouge lit la surface extérieure du flacon : il retarde ou se trompe de plusieurs dizaines de degrés avec les liquides ioniques très absorbants, et surestime la température dans les solvants peu absorbants (oléylamine, octadécène) où le verre chauffe plus que le liquide. La sonde à fibre optique immergée donne la température réelle ; des modèles d'étalonnage IR contre fibre existent. Beaucoup d'effets « micro-ondes » publiés se sont révélés être des erreurs de température. | R5, R4, R8, R9 |
| **Puissance micro-ondes (maximale ou appliquée) et, pour un four domestique, cycles marche/arrêt**<br/>`power` | W | microwave_heating | En puissance constante ou en four domestique, la puissance et le rapport cyclique sont les seules données de chauffage : ils doivent être donnés avec le volume pour estimer la vitesse de chauffe. En régulation de température, la puissance maximale autorisée fixe la vitesse de montée. La puissance seule ne fixe pas la température. | R2, R3, R1 |
| **Durée du palier à température (et durée totale d'irradiation)**<br/>`duration` | min | microwave_heating | Des nanocristaux de CuInS2 sont obtenus en 90 s au total ; à ces échelles de temps, une minute de plus change la taille de quelques nanomètres. Dire si la durée annoncée inclut la rampe. | R7 |
| **Agitation pendant l'irradiation**<br/>`stirring_speed` | rpm | microwave_heating | Le champ d'une cavité n'est pas homogène : sans agitation efficace, des gradients de température se forment dans le mélange, et ce sont eux, avec une mesure de température extérieure, qui expliquaient des écarts de conversion attribués à des effets non thermiques. L'agitation est donc une condition de reproductibilité, pas un détail. | R4 |

### Recommandés (12)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **pH initial en milieu aqueux**<br/>`ph` |  | adjust_ph | En micro-ondes hydrothermal, le pH contrôle l'hydrolyse et la phase comme en autoclave classique ; il change aussi la force ionique, donc l'absorption. Sans objet en solvant organique. | R2 |
| **Volume de mélange réactionnel irradié**<br/>`volume` | mL | microwave_heating | La profondeur de pénétration des micro-ondes est de l'ordre du centimètre dans les solvants absorbants : un volume plus grand chauffe moins uniformément et plus lentement, ce qui pèse sur la mise à l'échelle. À puissance égale, la vitesse de chauffe dépend directement du volume. | R2, R3 |
| **Taux de remplissage du récipient scellé**<br/>`fill_fraction` | % | microwave_heating | En flacon scellé, il conditionne la pression atteinte à la température visée et la marge de sécurité ; les réacteurs dédiés imposent un volume minimal et maximal par taille de flacon. Il est rarement donné, mais se déduit du volume de mélange et de celui du flacon. | R1 |
| **Mode de régulation (température imposée avec puissance variable, ou puissance constante)**<br/>`heating_control_mode` |  | microwave_heating | En régulation de température, la puissance délivrée varie et n'est qu'une donnée secondaire ; en puissance constante, la température dépend du volume, du solvant et de la conductivité. Le lecteur doit savoir laquelle des deux grandeurs était imposée pour interpréter la puissance et la température annoncées. | R1, R7 |
| **Fréquence du rayonnement**<br/>`frequency` | GHz | microwave_heating | La quasi-totalité des appareils fonctionne à 2,45 GHz ; d'autres fréquences (915 MHz, 5,8 GHz) changent la profondeur de pénétration et l'absorption. À donner seulement si elle n'est pas standard, mais à ne pas confondre avec la puissance. | R2 |
| **Temps ou vitesse de montée jusqu'au palier (rampe)**<br/>`heating_rate` | °C/min | microwave_heating | La montée de quelques dizaines de secondes est l'atout principal du micro-ondes : elle rapproche la synthèse d'une nucléation en bouffée, comme une injection à chaud. Pour des paliers de quelques minutes, la rampe représente une part importante du temps total et doit être donnée. | R3, R2 |
| **Pression maximale atteinte ou limite de sécurité du réacteur**<br/>`pressure` | bar | microwave_heating | En récipient scellé, la pression enregistrée par le réacteur confirme la température atteinte et révèle les dégagements gazeux (décomposition de nitrates, d'urée) ; elle est donnée dans une seule des quatre étapes micro-ondes des extractions v2. | R1 |
| **Atmosphère du flacon (air, gaz inerte) et dégazage**<br/>`atmosphere` |  | microwave_heating | Les synthèses de nanocristaux sensibles à l'oxydation sont conduites sous gaz inerte même en flacon micro-ondes ; l'air enfermé suffit à oxyder des précurseurs à basse valence. Rarement déclaré. | R3 |
| **Refroidissement en fin d'irradiation (air comprimé, refroidissement passif, bain)**<br/>`cooling` |  | cool | Les réacteurs dédiés refroidissent par jet d'air comprimé en une à deux minutes ; un refroidissement passif prolonge la croissance pendant un temps comparable au palier lui-même quand celui-ci ne dure que quelques minutes. | R1 |
| **Séparation (centrifugation, filtration, dialyse) et ses conditions**<br/>`centrifuge_speed` | rpm | centrifuge | Pour les nanocristaux et les points de carbone préparés aux micro-ondes, la purification (centrifugation, filtre, seuil de dialyse) sélectionne la fraction mesurée ensuite ; ses conditions font partie de la définition du produit. | aucune |
| **Solvants de lavage et nombre de cycles**<br/>`wash_solvent` |  | wash | Le lavage retire les sels ou l'excès de ligand ; il change la teneur en ligand de surface et donc la dispersibilité et les propriétés optiques. | aucune |
| **Mode et température de séchage**<br/>`drying_mode` |  | dry | Le séchage d'un produit nanométrique conditionne son agglomération et peut l'oxyder ; il est cité dans environ la moitié des étapes de séchage des extractions v2. | aucune |

## Résultats à relever sur le produit

- Rendement `yield` (%)

<details>
<summary>Ce que chaque source apporte (9)</summary>

- **R1** : Revue de référence (en accès gratuit chez l'éditeur) sur le chauffage micro-ondes contrôlé : réacteurs mono- et multimode, récipients scellés, régulation, phénomènes physiques et question des effets micro-ondes. Référence de fond pour l'appareillage et la régulation.
- **R2** : Revue de la synthèse inorganique aux micro-ondes (oxydes, métaux, chalcogénures) : principes du chauffage diélectrique, rôle du solvant et des précurseurs, paramètres de procédé. DOI vu dans la bibliographie de R8.
- **R3** : Revue critique des nanocristaux colloïdaux aux micro-ondes ; évalue le rôle spécifique de l'irradiation (chauffage flash, absorption sélective par précurseurs et ligands) et les conditions d'une comparaison valable avec le chauffage classique.
- **R4** : Avec sondes à fibre optique multiples : une agitation insuffisante crée des gradients de température dus aux inhomogénéités du champ, et les capteurs IR extérieurs se trompent ; à température interne égale et sous agitation, aucun effet non thermique.
- **R5** : Écarts importants entre capteur IR extérieur et sonde fibre optique interne avec un milieu très absorbant ; un récipient en carbure de silicium permet de maîtriser l'exotherme.
- **R6** : Les plaques en carbure de silicium chauffent de façon rapide et homogène sous micro-ondes et lissent les inhomogénéités du champ ; montre l'effet du matériau du récipient sur le chauffage.
- **R7** : À profil de chauffe, agitation, volume et concentration identiques, micro-ondes et chauffage classique donnent les mêmes nanoparticules (phase, taille, distribution, optique) ; taille 3–10 nm selon la durée, synthèse en 90 s possible.
- **R8** : Revue en accès libre : dans les solvants à faible tangente de pertes (oléylamine, octadécène), le capteur IR surestime la température de la solution car le verre chauffe davantage ; mesure par sonde fibre optique recommandée pour la reproductibilité.
- **R9** : Comparaison de deux capteurs IR à une sonde fibre optique interne et modèles statistiques d'étalonnage IR contre température réelle ; montre que la température lue dépend du capteur et du solvant.

</details>
