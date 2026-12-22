<!-- langues --><p align="center"><a href="en/versions.md">English</a> · <b>Français</b> · <a href="es/versions.md">Español</a></p>

# Les versions en détail

[← Accueil](../README.fr.md)

| | V1 | V2 | V2.1 |
|---|---|---|---|
| **Citation vérifiée pour chaque valeur** | oui | oui | oui |
| **[Vocabulaire commun](../grilles/parametres_communs.md)** | non | oui | oui |
| **[Grilles de paramètres essentiels de synthèse](../grilles/methodes/README.md)** | non | **créées** | oui |
| **[Règles du projet et règles du graphe](regles.md)** | non écrites | **créées** | oui |
| **[Grilles de mesure des propriétés](../grilles/mesures/README.md)** | non | non | **ajoutées** |

## V1 : prouver chaque valeur

**Le problème de départ.** Les recettes n'existaient qu'en prose, et une valeur extraite par une IA ne vaut rien sans preuve.

**Ce qu'elle apporte**
- une citation vérifiée par le code pour chaque valeur ;
- des voies de base et leurs variantes, donc l'effet de chaque variation testée ;
- deux critiques indépendantes, puis une correction, sur 500 publications.

**Exemple annoté.** La phrase de l'article : « *This was followed by the slow addition of 3.0 g of KMnO₄ to the reaction mixture with continuous stirring.* » <sub>(oxyde de graphène, PMC5238663)</sub>

| Ce que la V1 enregistre | Annotation |
|---|---|
| `addition_rate` = slow | **①** La valeur est gardée avec la phrase exacte. |
| non cité : `duration`, `temperature` | **②** Les manques sont notés, mais selon une liste courte et générale. |
| *(rien sur l'agitation)* | **③** « Continuous stirring » est perdu : aucune case ne le demandait. |

**Ce qu'elle a montré.** Les méthodes étaient trop génériques et leurs paramètres essentiels n'étaient définis nulle part : pour 28,6 % d'entre eux, l'agent n'avait rien écrit, ni valeur ni « non cité ».

**Pour aller plus loin** : [méthodologie V1](methodologie_v1.md) · [limites et avertissements](limites_et_avertissements.md)

## V2 : définir ce qu'il faut chercher, et les règles

**Le problème de départ.** Sans liste de paramètres essentiels ni règles écrites, chaque extraction dépendait du jugement de l'agent.

**Ce qu'elle apporte**

**1. [Des grilles de paramètres essentiels](../grilles/methodes/README.md).** Une grille pour chacune des [43 méthodes de synthèse](../grilles/methodes/README.md) : 863 paramètres, dont 502 essentiels, chacun justifié. Ceux qui n'ont pas de source sont marqués.

| Une case de la grille « hydrothermal » | Annotation |
|---|---|
| `fill_fraction`, en % | **①** Un nom unique pour une grandeur physique, avec son unité. |
| niveau : essentiel | **②** Sans elle, on ne peut pas refaire la synthèse. |
| « La pression dans un récipient fermé dépend du remplissage » | **③** La raison est écrite, avec ses sources. |

**2. [Des règles fondamentales pour le projet](regles.md#les-règles-dextraction).** Une citation exacte pour chaque valeur ; aucune valeur inventée ; un nom = une grandeur ; ce qui se mesure sur le produit est un résultat, pas un paramètre.

**3. [Des règles claires pour le graphe](regles.md#les-règles-du-graphe).** 66 règles disent ce qu'est un nœud, un lien, une branche, et comment deux voies se comparent.

| Un morceau du graphe | Annotation |
|---|---|
| nœuds : article, entrée, étape, échantillon | **①** Chaque chose a un seul type de nœud. |
| liens : *consomme*, *suivante*, *produit* | **②** Une étape consomme des entrées et produit un échantillon : la recette se lit dans l'ordre. |

**4. [Un vocabulaire commun](../grilles/parametres_communs.md).** Il comptait 476 noms définis après le premier essai ; l'agent peut en ajouter un, avec sa définition. La page donne les 159 paramètres présents dans plusieurs grilles, et dans lesquelles ; la liste complète est dans [`vocabulaire/`](../vocabulaire/vocabulaire.json).

**Ce qu'elle a montré.** Le premier essai sur 50 publications reprend 95,6 % des cellules de tableaux, contre 71,6 % en V1. Il a aussi montré qu'un vocabulaire ne suffit pas : c'est ce qui a mené aux grilles.

**Pour aller plus loin** : [méthodologie V2](methodologie_v2.md) · [règles du projet et du graphe](regles.md) · [grilles de synthèse](../grilles/README.md) · [rapport du premier essai](../audits/v2/rapport.md)

## V2.1 : savoir comment chaque propriété a été mesurée

**Le problème de départ.** Une surface de 800 m²/g ne se compare à une autre que si l'on sait comment elle a été mesurée. Or **chaque laboratoire a ses propres équipements et sa propre méthode** : la même poudre peut donner deux valeurs différentes dans deux laboratoires. Sans les réglages de mesure, on ne sait pas si l'écart vient du matériau ou de la mesure.

**Ce qu'elle apporte**
- une grille pour chacune des [45 techniques de mesure](../grilles/mesures/README.md) : 662 réglages, dont 366 essentiels ;
- 275 propriétés reliées aux techniques qui les donnent ;
- trois états pour chaque case : extraite, non citée ou sans objet.

**Exemple annoté.** La surface BET du Zn-MOF de l'exemple de l'accueil.

| Ce que la V2.1 enregistre | Annotation |
|---|---|
| `BET_surface_area` = 800 m²/g | **①** La propriété est reliée à la mesure qui la donne. |
| `adsorbate` = N2, appareil ASAP 2460 | **②** Les réglages cités par l'article. |
| non cité : `degassing`, `measurement_temperature`, `bet_pressure_range` | **③** L'article ne dit pas comment l'échantillon a été dégazé : la comparaison demande de la prudence. |
| sans objet : `dft_kernel` | **④** Ce réglage ne concerne pas un calcul BET. |

Et la phrase sur le KMnO₄ donne maintenant aussi l'agitation (`stirring_speed` = continuous stirring) et le rapport oxydant / graphite, parce que la grille les demande.

**Ce qu'elle a montré.** Sur 50 publications, 375 paramètres essentiels de synthèse sont trouvés, contre 194 en V1, et aucune case demandée ne reste vide. Restent à régler : les « sans objet » dont la raison est écrite librement (28 %), et certaines séries de points sur figure, moins bien lues qu'au premier essai.

**Pour aller plus loin** : [méthodologie V2.1](methodologie_v2_1.md) · [grilles de mesure](../grilles/mesures/README.md) · [rapport du test](v2_1/rapport_test_v2_1.md)
