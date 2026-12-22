<!-- langues --><p align="center"><a href="en/methodology_v2.md">English</a> · <b>Français</b> · <a href="es/methodology_v2.md">Español</a></p>

# Méthodologie V2 : des grilles, des règles et un vocabulaire

La V2 répond à trois manques de la V1 : des paramètres essentiels non définis, des règles non écrites et des noms libres.

| Quand | Ce qui a été fait |
|---|---|
| Octobre 2026 | Vocabulaire commun, testé sur 50 publications (parties 1 à 5) |
| Novembre – décembre 2026 | Grilles de paramètres essentiels par méthode de synthèse (partie 6) |
| Novembre – décembre 2026 | Règles du projet et règles du graphe (partie 7) |

Elle n'a pas été publiée comme base : elle prépare la V2.1, qui ajoute les grilles de mesure des propriétés.

## 1. Le problème des noms libres

En V1, l'agent nommait librement les méthodes, les paramètres et les propriétés. Seules 2 % des méthodes et 15 % des propriétés portaient un nom commun. Comparer deux voies demandait de deviner quels noms voulaient dire la même chose.

## 2. Ce que le vocabulaire change

| Changement | Comment |
|---|---|
| **Vocabulaire contrôlé** | L'agent choisit chaque nom dans une liste définie. |
| **Vocabulaire extensible** | S'il manque un nom, il cherche d'abord un équivalent, puis l'ajoute avec une définition. |
| **Pas de nom fourre-tout** | `other`, `misc` ou `unknown` sont refusés par le code. |
| **Résultat relié à sa mesure** | Chaque propriété pointe vers la technique et les réglages qui l'ont donnée. |
| **Littérature à part** | Les valeurs que l'article cite d'autres travaux sont séparées de ses propres résultats. |

## 3. Le vocabulaire en chiffres

| | |
|---|---|
| Entrées au départ | 324 |
| Ajouts des agents | 153 |
| Entrées après relecture et fusion | 476 |
| Noms du vocabulaire parmi les actions, paramètres, propriétés et techniques | 100 % |

## 4. Résultats sur les mêmes 50 publications

| | V1 (4 passes) | Premier essai V2 (extraction seule) |
|---|---|---|
| Cellules de tableaux reprises | 71,6 % | 95,6 % |
| Nombres avec unité repris, partie expérimentale | 95,0 % | 98,5 % |
| Résultats | 3 278 | 5 568 |
| Réglages de mesure extraits | non prévus | 2 088 |
| Constats de la critique, périmètre commun (10 publications) | 84 | 42 |
| Jetons par publication (médiane) | 640 k | 233 k |

Le coût n'est pas comparable passe pour passe : celui de la V1 comprend les deux critiques et la correction.

## 5. Les six défauts trouvés au premier essai, et leur suite

| Défaut de la V2 | Suite donnée |
|---|---|
| Grilles trop pauvres pour les gestes courants (dissoudre, ajouter, agiter) | Des grilles de référence par méthode et par geste |
| Pas de place pour les témoins et les échantillons commerciaux | Une voie de type « référence », sans étapes |
| Mesures communes recopiées sur chaque voie | Des mesures décrites une fois, au niveau de l'article |
| Pas d'état « sans objet » | Un troisième état pour chaque case |
| Réglages fourre-tout dans le vocabulaire de départ | Des réglages précis à la place |
| Contrôles du code incomplets | Contrôles des nombres et des noms complétés |

## 6. Les grilles de paramètres essentiels

Pour chacune des 43 méthodes de synthèse, une grille liste ce qu'un chimiste doit connaître pour refaire le geste : 863 paramètres, dont 502 essentiels. Chaque paramètre porte :

- un nom unique et une unité ;
- un niveau, essentiel ou recommandé ;
- l'étape où il s'applique ;
- la raison physique ou chimique de sa présence, avec ses sources.

Exemple : le taux de remplissage de l'autoclave est essentiel en hydrothermal, parce que la pression en dépend.

## 7. Les règles

**Règles du projet.** Une citation exacte pour chaque valeur, aucune valeur inventée, un nom = une grandeur, un résultat n'est pas un paramètre.

**Règles du graphe.** 66 règles en 10 chapitres : principes, nœuds, arêtes, squelette et grilles, modules, branches, voies successives, valeurs multiples, comparaison, gouvernance. Elles fixent par exemple qu'une étape *consomme* des entrées et *produit* un échantillon. Le graphe lui-même reste à construire sur la base complète.

Le détail : [règles de la base](regles.md).

Rapport complet : [évaluation de la V2](../audits/v2/rapport.md). La suite : [méthodologie V2.1](methodologie_v2_1.md).
