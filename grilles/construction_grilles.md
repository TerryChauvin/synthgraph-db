## Comment une grille est construite

| Règle | Pourquoi |
|---|---|
| Une grille par méthode du corpus, jamais de grille sans usage. | Une grille vide n'aide aucun extracteur et alourdit le vocabulaire. |
| Chaque paramètre a un libellé, une unité canonique, un niveau (essentiel ou recommandé), une étape, une justification de 2 à 6 phrases et des sources. | Le chimiste doit savoir pourquoi un paramètre est demandé, pas seulement qu'il l'est. |
| Essentiel = sans lui, on ne refait pas la synthèse ou on change de produit. | C'est la définition de la reproductibilité qui sert de test. |
| Aucune affirmation sans source ; un paramètre sans source le dit (`source: aucune`). | Une source approximative ferait croire à une preuve qui n'existe pas. |
| Types de source distincts : article, revue, livre, norme, recommandation, note technique. | Une note de fabricant n'a pas le poids d'une norme ISO. |
| Les DOI doivent être contrôlés contre Crossref (pas encore fait) ; une source inventée fait refaire la grille. | Les agents peuvent produire des références plausibles mais fausses. |
| Les points qu'un agent ne peut trancher seul sont listés et décidés par l'auteur. | Les frontières entre méthodes sont des choix, pas des faits. |

### Les noms

| Règle | Pourquoi |
|---|---|
| **Un nom = un sens physique** : même grandeur, même unité. `concentration` devient `molar_concentration` et `mass_concentration`. | Deux valeurs de même nom doivent se comparer sans conversion douteuse. |
| L'extracteur recopie l'unité de l'article ; le code convertit en SI dans un champ séparé. | Une conversion par l'agent (tr/min en × g) demanderait une donnée absente : il inventerait. |
| Noms génériques refusés (`other`, `method`, `measurement_conditions`). | Un fourre-tout cache plusieurs grandeurs dans une case. |
| Un nom nouveau est accepté avec sa définition, puis relu et fusionné à l'audit. | Le vocabulaire s'étend sans créer de synonymes. |
