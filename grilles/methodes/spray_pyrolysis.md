<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/spray_pyrolysis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/spray_pyrolysis.md">Español</a></p>

# Pyrolyse d'aérosol (four, substrat chaud, flamme)

`spray_pyrolysis` · [Retour aux grilles de méthode](README.md)

> Des gouttelettes de solution passent dans un four, une flamme ou sur un substrat chaud et deviennent un solide.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 12 essentiels, 5 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Messing G. L., Zhang S.-C., Jayanthi G. V., Ceramic powder synthesis by spray pyrolysis, Journal of the American Ceramic Society 76 (1993) 2707–2726. | revue | [DOI](https://doi.org/10.1111/j.1151-2916.1993.tb04007.x) | pas encore |
| R2 | Teoh W. Y., Amal R., Mädler L., Flame spray pyrolysis: an enabling technology for nanoparticles design and fabrication, Nanoscale 2 (2010) 1324–1347. | revue | [DOI](https://doi.org/10.1039/c0nr00017e) | pas encore |
| R3 | Perednis D., Gauckler L. J., Thin film deposition using spray pyrolysis, Journal of Electroceramics 14 (2005) 103–111. | revue | [lien](https://www.ovid.com/journals/jelec/abstract/00124137-200514020-00002~thin-film-deposition-using-spray-pyrolysis) | pas encore |
| R4 | Jossen R., Pratsinis S. E., Stark W. J., Mädler L., Criteria for flame-spray synthesis of hollow, shell-like, or inhomogeneous oxides, Journal of the American Ceramic Society 88 (2005) 1388–1393. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1111/j.1551-2916.2005.00249.x) | pas encore |
| R5 | Mueller R., Mädler L., Pratsinis S. E., Nanoparticle synthesis at high production rates by flame spray pyrolysis, Chemical Engineering Science 58 (2003) 1969–1976. | article sur l'effet d'un paramètre | sans lien | pas encore |

## Explication

Une solution de précurseurs est atomisée en gouttelettes (nébuliseur ultrasonore, buse bi-fluide, électrospray) qui sont transportées par un gaz dans un four tubulaire, projetées sur un substrat chauffé, ou brûlées dans une flamme. Chaque gouttelette s'évapore, le soluté précipite, se décompose et se densifie en une particule (une gouttelette donne une particule dans la pyrolyse classique) ou se vaporise et renuclée en nanoparticules (pyrolyse en flamme). On obtient des poudres sphériques de 10 nm à quelques micromètres, pleines, creuses ou poreuses, ou des films minces et des revêtements, en continu et en quelques secondes de séjour.

**Ce que la grille couvre.** Inclus : pyrolyse d'aérosol en four (poudres), dépôt par pulvérisation sur substrat chaud (films), pyrolyse en flamme (FSP) et pyrolyse assistée par flamme, pyrolyse assistée par sel. Exclus ou à cumuler : un séchage par atomisation à basse température sans décomposition (spray drying) n'en relève pas ; la pulvérisation d'une encre à froid relève de solution_film_deposition ; le recuit des poudres ou films après dépôt se décrit avec thermal_treatment ; une combustion en volume d'une solution nitrate-combustible relève de solution_combustion.

**Étapes habituelles** : `dissolve`, puis `mix`, puis `spray`, puis `collect`, puis `anneal`, puis `calcine`.

## Paramètres

### Essentiels (12)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseurs (nitrates, chlorures, acétates, alcoxydes, organométalliques) et additifs**<br/>`precursor_identity` |  | dissolve | La solubilité, la température de fusion et de décomposition du précurseur décident si la gouttelette sèche en particule pleine ou en croûte creuse : un sel peu soluble précipite tôt en surface et donne des sphères creuses. En flamme, Jossen et al. établissent des critères : des précurseurs et solvants de faible enthalpie ou de point d'ébullition bas favorisent des particules creuses ou inhomogènes. La forme chimique exacte et les additifs (urée, acide citrique, sels) sont indispensables. | R1, R4, R2 |
| **Concentration de la solution**<br/>`molar_concentration` | mol/L | dissolve | En pyrolyse classique, chaque gouttelette donne une particule : le diamètre final varie comme la racine cubique de la concentration multipliée par le diamètre de la gouttelette. Messing et al. montrent qu'une concentration proche de la sursaturation critique, avec un séchage lent, donne des particules pleines. En flamme, la concentration règle la taille des nanoparticules par coalescence. | R1, R2 |
| **Solvant (eau, éthanol, xylène, acide 2-éthylhexanoïque) et proportions**<br/>`solvent` |  | dissolve | En four, le solvant fixe la vitesse d'évaporation de la gouttelette et donc la morphologie ; en flamme, il est aussi combustible : son enthalpie de combustion et son point d'ébullition comparés à ceux du précurseur décident d'une conversion homogène en phase gaz (nanoparticules uniformes) ou d'une conversion dans la gouttelette (grosses particules creuses). Jossen et al. en donnent les critères. | R4, R2 |
| **Atomiseur (ultrasonore et sa fréquence, buse bi-fluide, électrospray) et diamètre de gouttelettes**<br/>`atomizer_type` |  | spray | L'atomiseur fixe la taille et la dispersion des gouttelettes, donc celles des particules : un nébuliseur ultrasonore à 1,7 MHz donne des gouttelettes de quelques micromètres, une buse bi-fluide des gouttelettes plus grosses et plus dispersées. Messing et al. identifient l'atomisation comme le principal facteur de la distribution de tailles. Le type et la fréquence sont souvent donnés, le diamètre de gouttelettes rarement. | R1, R3 |
| **Débit de solution**<br/>`addition_rate` | mL/min | spray | En flamme, le débit de liquide et celui du gaz de dispersion fixent la hauteur et la température de la flamme et le temps de séjour à haute température, donc la taille des particules (quelques nanomètres à quelques dizaines). Pour les films, le débit règle le refroidissement du substrat par les gouttelettes et la vitesse de dépôt. | R2, R3, R5 |
| **Gaz porteur (air, N2, Ar, O2, mélange réducteur)**<br/>`atmosphere` |  | spray | Le gaz porteur fixe l'atmosphère de décomposition : air ou O2 pour les oxydes, N2/H2 pour des métaux ou des phases réduites. Il change l'état d'oxydation et le carbone résiduel des précurseurs organiques. | R1 |
| **Débit du gaz porteur**<br/>`gas_flow` | L/min | spray | Avec le volume du réacteur, le débit fixe le temps de séjour des gouttelettes dans la zone chaude (quelques secondes en four) et donc l'avancement de la décomposition et la cristallinité ; il agit aussi sur la concentration de gouttelettes et leur coalescence. | R1, R3 |
| **Pyrolyse en flamme : débit d'O2 de dispersion et perte de charge à la buse**<br/>`dispersion_gas_flow` | L/min | spray | En FSP, le gaz de dispersion atomise le liquide et alimente la combustion ; son débit et la perte de charge à la buse fixent la taille des gouttelettes, la hauteur de flamme et le temps de séjour. Teoh et al. et Mueller et al. montrent que le rapport des débits liquide et gaz est un levier principal de la taille et de la surface des particules. | R2, R5 |
| **Température du four (zones) ou du réacteur**<br/>`temperature` | °C | spray | La température de paroi du four fixe le séchage, la décomposition et la densification des particules pendant leur bref séjour ; plusieurs zones à températures différentes séparent séchage lent et décomposition. Messing et al. montrent qu'un séchage trop rapide donne des particules creuses ou éclatées. La consigne de chaque zone est nécessaire. | R1, R3 |
| **Dépôt de film : température de surface du substrat**<br/>`temperature` | °C | spray | Perednis et Gauckler la désignent comme le paramètre le plus critique du dépôt par pulvérisation : elle décide si les gouttelettes s'étalent et se décomposent sur le substrat (film dense) ou sèchent avant l'impact (film poudreux), et règle la rugosité, la fissuration et la cristallinité. La température affichée de la plaque chauffante dépasse souvent celle de la surface ; il faut préciser laquelle. | R3 |
| **Dépôt de film : distance buse-substrat**<br/>`distance` | cm | spray | La distance fixe le temps de vol et donc l'état de la gouttelette à l'impact (liquide, sèche, déjà décomposée) et la surface couverte ; elle interagit avec la température du substrat et le débit. Elle est souvent donnée, mais pas toujours. | R3 |
| **Dépôt de film : substrat et sa préparation**<br/>`substrate` |  | spray | La conductivité thermique et la nature du substrat (verre, FTO, silicium, acier) règlent la température de surface et l'adhérence ; un substrat mal nettoyé donne un film discontinu. Le substrat fixe aussi l'orientation cristalline possible. | R3 |

### Recommandés (5)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Pyrolyse en flamme : flamme pilote (débits CH4 et O2), gaz de gainage**<br/>`pilot_flame` | L/min | spray | La flamme pilote allume et stabilise le jet ; le gaz de gainage règle l'entraînement d'air et le refroidissement. Ces débits modifient le profil thermique de la flamme et doivent être donnés pour reproduire la taille des particules. | R2 |
| **Temps de séjour dans la zone chaude (calculé ou mesuré)**<br/>`residence_time` | s | spray | Le temps de séjour, calculable à partir du débit, de la température et de la géométrie du réacteur, conditionne la cristallinité et la pureté de phase à la sortie ; le rapporter rend comparables des montages différents. Rarement donné. | R1 |
| **Dimensions du réacteur (diamètre et longueur du tube, longueur chauffée)**<br/>`dimension` | mm | spray | La géométrie du tube et la longueur chauffée, avec le débit, fixent le temps de séjour et les gradients thermiques ; sans elles, une température et un débit ne se transposent pas d'un montage à l'autre. | R1 |
| **Dépôt de film : nombre de passes ou de cycles de pulvérisation et pause entre cycles**<br/>`repetitions` |  | spray | La pulvérisation intermittente laisse le substrat revenir en température entre deux passes ; le nombre de passes fixe l'épaisseur. Une pulvérisation continue refroidit le substrat et change la microstructure. Durée totale et pauses sont souvent omises. | R3 |
| **Collecte des poudres (filtre, précipitateur électrostatique, cyclone) et fraction récupérée**<br/>`collection_method` |  | collect | Le collecteur sélectionne une partie de la distribution : un cyclone perd les plus fines, un filtre les retient toutes ; la poudre analysée n'est donc pas forcément représentative de tout l'aérosol. Le mode de collecte et le rendement de collecte sont à donner. | R1, R2 |

## Résultats à relever sur le produit

- Rendement de collecte ou vitesse de production `yield` (g/h)

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Revue de référence de la pyrolyse d'aérosol pour les poudres : paramètres de procédé (atomisation, concentration, température, temps de séjour), formation de particules pleines ou creuses selon la sursaturation et le séchage. Sert de fond pour la grille.
- **R2** : Revue de référence de la pyrolyse en flamme : conception du réacteur, chimie des précurseurs et solvants, débits, produits (oxydes mixtes, métaux, cœur-coquille).
- **R3** : Revue des effets des paramètres de pulvérisation sur la qualité des films : la température de surface du substrat est le paramètre le plus critique (rugosité, fissuration, cristallinité). DOI non relevé sur la page consultée.
- **R4** : Critères (enthalpie de combustion, points d'ébullition et de décomposition du précurseur et du solvant) qui décident entre nanoparticules homogènes et particules creuses ou inhomogènes en flamme. DOI relevé dans la bibliographie d'un article en accès libre (Teoh, Materials 2013).
- **R5** : Effet des débits de liquide et de gaz de dispersion et de la concentration sur la taille et la surface des particules à forte production. Référence relevée dans la bibliographie d'un article en accès libre (PMC3568747) ; DOI non relevé.

</details>
