# Qui lance quoi : schéma d'orchestration du pipeline (v1)

Qui lance quel programme, quel contexte reçoit chaque agent, et ce que fait chaque code (grosses flèches vertes).
*Who launches what, which context each agent receives, and what each script does (big green arrows).*

| | Français | English |
|---|---|---|
| PDF vectoriel, net à tout zoom | [schema_fr.pdf](schema_fr.pdf) | [schema_en.pdf](schema_en.pdf) |
| Image entière, 3 360 px de large | schema_fr_complet.png | schema_en_complet.png |
| Source modifiable | [schema_fr.html](schema_fr.html) | [schema_en.html](schema_en.html) |

Le schéma décrit la **v1** (les 500 publications). Il ne montre pas les étapes de la v2.1 (`grille_fiche.py`, `vocab.py`).
Sources : `archives/attente/charger.sh`, `clore.sh`, les prompts `T_*.txt` et les programmes à la racine du dépôt.

## Français

![Étapes 1 et 2 : préparation du contexte, extraction](schema_fr_1.png)
![Étapes 3 et 4 : chargement, critiques de fidélité et scientifique](schema_fr_2.png)
![Étapes 5 et 6 : décision, correction](schema_fr_3.png)
![Étapes 7 à 9 : clôture, audit de palier, analyses et site](schema_fr_4.png)

## English

![Steps 1 and 2: preparing the context, extraction](schema_en_1.png)
![Steps 3 and 4: loading, fidelity and scientific reviews](schema_en_2.png)
![Steps 5 and 6: decision, correction](schema_en_3.png)
![Steps 7 to 9: closing, batch audit, analyses and website](schema_en_4.png)
