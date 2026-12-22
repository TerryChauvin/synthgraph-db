<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/thermal_treatment.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/thermal_treatment.md">Español</a></p>

# Traitement thermique (calcination, recuit, frittage, réduction sous gaz)

`thermal_treatment` · [Retour aux grilles de méthode](README.md)

> Un solide déjà formé est chauffé pour changer sa composition ou ses cristaux : calcination, recuit, frittage, réduction.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 9 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | West A. R., Solid State Chemistry and its Applications, 2e édition, Wiley, 2014. | livre de référence | sans lien | pas encore |
| R2 | Rahaman M. N., Ceramic Processing and Sintering, 2e édition, CRC Press, 2003. | livre de référence | [DOI](https://doi.org/10.1201/9781315274126) | pas encore |
| R3 | Hanaor D. A. H., Sorrell C. C., Review of the anatase to rutile phase transformation, Journal of Materials Science 46 (2011) 855–874. | revue | [DOI](https://doi.org/10.1007/s10853-010-5113-0) | pas encore |
| R4 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115 (2015) 6687–6718. | revue | [DOI](https://doi.org/10.1021/cr500486u) | pas encore |
| R5 | Argyle M. D., Bartholomew C. H., Heterogeneous catalyst deactivation and regeneration: a review, Catalysts 5 (2015) 145–269. | revue | [DOI](https://doi.org/10.3390/catal5010145) | pas encore |
| R6 | Rahaman M. N., Ceramic Processing, 2e édition, CRC Press, 2017. | livre de référence | [lien](https://www.routledge.com/Ceramic-Processing/Rahaman/p/book/9781498716413) | pas encore |

## Explication

Chauffage d'un solide déjà formé (gel, précipité, poudre, film, pastille) à une température et sous une atmosphère contrôlées pour en changer la composition (départ d'eau, de nitrates, de gabarit ou d'organiques ; oxydation ; réduction), la phase et la cristallinité (cristallisation d'un amorphe, transition polymorphique comme anatase-rutile), la microstructure (croissance des grains, densification par frittage) ou la dispersion d'une phase active (catalyseurs). C'est une méthode transverse appliquée après une autre voie ; le résultat dépend autant du programme thermique et du gaz que de la température maximale.

**Ce que la grille couvre.** Inclus : calcination à l'air ou sous gaz, recuit de poudres et de films, frittage d'une pastille (y compris pressage à chaud et frittage flash ou SPS), réduction sous H2 ou H2/Ar, nitruration sous NH3, oxydation contrôlée, passivation après réduction. Exclus : séchage sous ≈ 200 °C (étape `dry` de la voie), carbonisation d'un précurseur organique (pyrolysis_carbonization), activation des carbones (chemical_activation), réaction entre poudres qui forme le composé (solid_state_reaction, dont cette grille reprend les réglages communs de four). Le vocabulaire n'a pas d'action pour la réduction sous gaz : l'action `reduce` est proposée (à trancher), à défaut on emploie `anneal` avec l'atmosphère réductrice.

**Étapes habituelles** : `press`, puis `calcine`, puis `anneal`, puis `sinter`, puis `reduce`, puis `cool`, puis `grind`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Température de consigne du palier (calcination, recuit, frittage ou réduction)**<br/>`temperature` | °C | calcine | La température fixe la phase et la taille des cristallites : la transformation anatase-rutile de TiO2 se produit selon Hanaor et Sorrell sur une large plage de températures qui dépend des dopants, de la taille des grains et de l'atmosphère, si bien qu'une même consigne donne des fractions de phases différentes selon le matériau. Pour le frittage, elle règle densification et croissance des grains. S'applique de la même façon aux actions anneal, sinter et reduce ; chaque palier d'un programme doit être donné. | R3, R1, R2 |
| **Durée du palier**<br/>`duration` | h | calcine | La croissance des cristallites, la densification et la conversion d'un précurseur progressent avec le temps à température donnée ; Hanaor et Sorrell rappellent que la transformation anatase-rutile est cinétique, donc dépendante de la durée. La durée de chaque palier est nécessaire, et la durée totale du cycle ne la remplace pas. | R3, R1 |
| **Vitesse de montée**<br/>`heating_rate` | °C/min | calcine | Lors de la calcination d'un précurseur (nitrates, organiques, gabarit), la vitesse de montée fixe la concentration des gaz dégagés (NOx, H2O, CO2) autour des grains et donc la dispersion d'une phase supportée, la porosité et la fissuration ; Munnik et al. décrivent ces effets pour les catalyseurs supportés. En frittage, elle règle la compétition entre densification et croissance des grains. L'audit v2 la trouve absente dans près de la moitié des calcinations. | R4, R1 |
| **Atmosphère (air statique ou en flux, O2, N2, Ar, H2/Ar, NH3, vide)**<br/>`atmosphere` |  | calcine | L'atmosphère fixe l'état d'oxydation, la stœchiométrie en oxygène, les lacunes et parfois la phase (Hanaor et Sorrell montrent que l'atmosphère déplace la transformation anatase-rutile) ; elle conditionne aussi le frittage des métaux supportés, plus rapide sous O2 que sous H2 et accéléré par la vapeur d'eau selon Argyle et Bartholomew. L'audit v2 la trouve absente dans 22 calcinations sur 31. | R3, R5, R4 |
| **Réduction : composition du gaz réducteur (% H2 dans Ar ou N2, CO, NH3) et humidité**<br/>`gas_composition` | % en volume | reduce | La fraction d'hydrogène et la teneur en eau fixent la force réductrice et la vitesse de réduction : 5 % H2/Ar et H2 pur n'atteignent pas le même degré de réduction ni la même taille de particules métalliques, et l'eau formée par la réduction accélère le frittage du métal. Argyle et Bartholomew décrivent l'effet de l'atmosphère et de la vapeur d'eau sur le frittage des métaux supportés. | R5, R4 |
| **Réduction : débit du gaz réducteur rapporté à la masse d'échantillon**<br/>`gas_flow` | mL/min | reduce | Le débit évacue l'eau produite par la réduction ; un débit faible pour une masse importante laisse une pression partielle d'eau qui ralentit la réduction et fait grossir les particules métalliques. Le rapport débit/masse (ou vitesse spatiale) est nécessaire pour transposer une réduction. | R5, R4 |
| **Réduction : température et durée du palier de réduction**<br/>`temperature` | °C | reduce | La température de réduction, choisie en général d'après un profil de réduction programmée (TPR), fixe le degré de réduction et la taille des particules métalliques ; au-delà, le métal fritte et peut interagir fortement avec le support. Elle doit être donnée avec la durée du palier. | R5, R4 |
| **Passivation après réduction (gaz, % O2, durée) ou transfert sans exposition à l'air**<br/>`passivation` |  | cool | Les nanoparticules de Ni, Co, Fe ou Cu fraîchement réduites s'oxydent violemment à l'air, parfois jusqu'à l'inflammation ; une passivation sous 1 % O2 dans N2 forme une couche d'oxyde protectrice mais change la surface mesurée ensuite. Si l'échantillon est transféré sans exposition à l'air, il faut le dire. Ce point est presque toujours omis. | R5 |
| **Refroidissement (dans le four, vitesse contrôlée, trempe) et atmosphère pendant le refroidissement**<br/>`cooling` | °C/min | cool | Le refroidissement fixe la phase et la stœchiométrie retenues : une trempe conserve une phase ou un désordre de haute température, un refroidissement lent sous O2 réoxyde, un refroidissement rapide fissure les céramiques denses par choc thermique. L'audit v2 trouve le refroidissement absent dans 17 calcinations sur 31 et dans tous les recuits. | R1, R2 |
| **Frittage : pression de compactage de la pièce crue et densité à cru**<br/>`pressure` | MPa | press | La densité à cru et l'homogénéité du compact conditionnent la densité finale et les défauts après frittage ; Rahaman montre que les hétérogénéités du compact limitent la densification. La pression est souvent donnée en tonnes sans le diamètre de la matrice, ou le pressage isostatique n'est pas distingué du pressage uniaxial. | R2, R6 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Température réelle de l'échantillon (position du thermocouple, étalonnage, écart à la consigne)**<br/>`temperature_measurement` | °C | calcine | Dans un four tubulaire ou un moufle, l'échantillon peut être à plusieurs dizaines de degrés de la consigne selon sa position dans la zone homogène ; une réaction exothermique (combustion d'organiques, oxydation) dépasse aussi la consigne. Les articles donnent presque toujours la consigne seule ; préciser la mesure rend les transitions de phase comparables entre laboratoires. | R1, R2 |
| **Programme à plusieurs paliers (paliers intermédiaires de séchage, de décomposition, de déliantage)**<br/>`temperature_program` |  | calcine | Un palier intermédiaire (par exemple 300 °C pour décomposer les nitrates ou brûler un liant avant la montée finale) évite les dégagements brutaux et les réactions exothermiques incontrôlées, et change la microstructure finale. Le programme complet est souvent réduit au palier final. | R1, R4 |
| **Débit de gaz (calcination, recuit)**<br/>`gas_flow` | mL/min | calcine | Le débit évacue les gaz de décomposition (H2O, NOx) dont la pression partielle locale favorise l'agrégation des particules supportées ; il renouvelle l'oxydant. Un « air » statique dans un moufle et un balayage d'air à 100 mL/min ne donnent pas la même dispersion. Rarement chiffré. | R4, R5 |
| **Creuset, nacelle ou support (alumine, quartz, platine, porcelaine) et forme de l'échantillon (lit de poudre, pastille, film)**<br/>`crucible_material` |  | calcine | Le creuset peut réagir (alcalins et lithium avec l'alumine ou la silice) et sa forme règle l'échange gazeux ; une poudre en lit épais, une pastille et un film mince ne voient pas la même atmosphère ni la même température. Indispensable pour les composés réactifs, rarement donné. | R1, R6 |
| **Masse traitée et hauteur du lit**<br/>`mass` | g | calcine | Avec le débit, la masse et la hauteur du lit déterminent la pression partielle locale des gaz dégagés et la diffusion de l'oxydant ou du réducteur dans le lit : un même programme sur 50 mg ou sur 10 g ne donne pas toujours le même produit. Paramètre utile au passage à l'échelle. | R4 |
| **Type de four (moufle, tubulaire, rotatif, recuit rapide RTA, micro-ondes, frittage flash SPS)**<br/>`reactor_type` |  | calcine | Le mode de chauffage change la vitesse de montée réellement subie, l'homogénéité et l'atmosphère : un recuit rapide de film, un frittage SPS (courant pulsé et pression) ou un four à micro-ondes ne se comparent pas à un moufle à consigne égale. Rahaman décrit ces techniques de frittage. | R6, R2 |
| **Frittage sous charge ou sous vide : pression appliquée ou niveau de vide pendant le palier**<br/>`pressure` | MPa | sinter | Le pressage à chaud et le SPS densifient à des températures plus basses et en moins de temps, ce qui limite la croissance des grains ; un recuit sous vide change la stœchiométrie en oxygène. Pression et niveau de vide doivent être donnés quand ils s'appliquent. | R6, R2 |
| **Additif de frittage (nature, teneur) et liant organique**<br/>`sintering_aid` | % massique | press | Un additif (par exemple quelques dixièmes de pour-cent d'oxyde formant une phase liquide) abaisse la température de frittage et change les joints de grains et donc les propriétés ; le liant organique doit être brûlé par un palier de déliantage. Rahaman traite le frittage en phase liquide et ses additifs. | R2 |
| **Nombre de traitements successifs et broyages intermédiaires**<br/>`repetitions` |  | grind | Plusieurs traitements avec broyage intermédiaire homogénéisent et achèvent la conversion ; un recuit répété change aussi la taille des grains. Le nombre et les conditions de chaque traitement sont nécessaires. | R1 |

## Résultats à relever sur le produit

- Perte de masse mesurée au cours du traitement `mass_loss` (%)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Manuel de référence : traitements thermiques, atmosphères, récipients, transitions de phase, trempe. Référence relevée dans la bibliographie de Miura et al. (Adv. Mater. 2021) ; page d'éditeur non consultée.
- **R2** : Ouvrage de référence sur le frittage (solide, liquide, sous charge), la croissance des grains, les hétérogénéités du compact et les additifs ; sert de fond pour la partie frittage.
- **R3** : Revue en accès libre, cas d'école de l'effet de la température, de la durée, de l'atmosphère, des dopants et de la taille des grains sur une transition de phase pendant un traitement thermique.
- **R4** : Revue de la préparation des catalyseurs supportés, dont les étapes de séchage, de calcination et de réduction et l'effet de leurs conditions (gaz, vitesse de chauffe, débit) sur la dispersion de la phase active.
- **R5** : Revue en accès libre ; partie sur la dégradation thermique et le frittage : effet de la température, de l'atmosphère (O2, H2), de la vapeur d'eau et du support sur la croissance des particules métalliques, utile pour les calcinations et réductions.
- **R6** : Édition récente qui couvre le pressage, les additifs, le frittage sous charge, le frittage flash et le SPS ; complète R2 pour les fours et techniques modernes.

</details>
