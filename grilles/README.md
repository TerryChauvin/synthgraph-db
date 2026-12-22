<!-- langues --><p align="center"><a href="../docs/en/grids/README.md">English</a> · <b>Français</b> · <a href="../docs/es/grids/README.md">Español</a></p>

# Les grilles

Une grille dit à l'agent **quoi chercher** dans un article, et au chimiste **ce qu'il doit savoir** pour refaire le travail. Il y en a deux familles.

Voir aussi : [les paramètres communs à plusieurs grilles](parametres_communs.md) · [les décisions de l'auteur](A_TRANCHER.md) · [les règles du graphe et de l'extraction](../docs/regles.md) · [retour à l'accueil du projet](../README.fr.md)

| | [Grilles de méthode](methodes/README.md) | [Grilles de mesure](mesures/README.md) |
|---|---|---|
| Question | Comment le matériau a-t-il été fabriqué ? | Comment ses propriétés ont-elles été mesurées ? |
| Nombre | 43 méthodes de synthèse | 45 techniques de mesure |
| Cases essentielles | 502 paramètres | 366 réglages |
| Sources différentes | 279 | 227 |
| Validées | 0 sur 43 | 0 sur 45 |

## Comment lire une grille

1. **La fiche**, en tête : statut, qui l'a validée, qui l'a rédigée.
2. **Les sources**, juste après, avec leur lien.
3. **L'explication** : le principe, et ce que la grille couvre ou non.
4. **Les paramètres ou réglages** : les essentiels, puis les recommandés, avec la raison et les sources de chacun.

## Comment une grille est validée

| Statut | Ce que cela veut dire |
|---|---|
| ⚪ À rédiger | Liste de départ, sans explication complète ni source |
| 🟡 À valider | Rédigée et sourcée par un agent, pas encore relue par un humain |
| 🟠 À revoir | Relue, avec des corrections demandées |
| 🟢 Validée | Relue et acceptée ; le nom du relecteur est écrit dans la fiche |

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
