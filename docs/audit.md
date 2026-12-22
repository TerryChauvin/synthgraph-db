<!-- langues --><p align="center"><a href="en/audit.md">English</a> · <b>Français</b> · <a href="es/audit.md">Español</a></p>

# L'audit toutes les 50 publications

[← Accueil](../README.fr.md)

**Définition.** Les critiques relisent un article à la fois. L'audit contrôle **un lot de 50 publications déjà en base**, puis pose la question de la règle fondamentale : *avec ce que contient le graphe, un chimiste peut-il refaire ces synthèses et obtenir les mêmes propriétés ?*

Il produit trois choses :

1. **Un rapport** : les anomalies trouvées, les valeurs relues, ce qui a été corrigé.
2. **Des propositions** : règles à ajouter ou à modifier, exceptions, changements dans les grilles ou le vocabulaire. L'humain les accepte ou les refuse.
3. **[L'historique des décisions](../audits/DECISIONS.md)** : ce que l'humain a décidé, quand et pourquoi.

```mermaid
flowchart TB
  classDef prog fill:#dbe6ff,color:#10204a,stroke:#2456d6
  classDef agent fill:#ffe500,color:#1a1a1a,stroke:#7a6c00
  classDef hum fill:#e6d6fa,color:#2b1450,stroke:#6b3fa0
  classDef fich fill:#ecebe6,color:#1a1a1a,stroke:#77756c
  L["Lot de 50 publications en base"]:::fich --> A["1 · Le code contrôle tout le lot<br/>citations, valeurs impossibles, chimie, cohérence"]:::prog
  A --> B(["2 · Les agents relisent un échantillon<br/>et corrigent en retournant à l'article"]):::agent
  B --> D1["Rapport<br/>anomalies, valeurs relues, corrections"]:::fich
  B --> D2["Propositions<br/>règles, exceptions, grilles, vocabulaire"]:::fich
  D1 & D2 --> H{{"3 · L'humain décide, avec une question :<br/>cela aide-t-il un chimiste à refaire la synthèse<br/>et à obtenir les mêmes propriétés ?"}}:::hum
  H -- "accepte ou refuse" --> J["Historique des décisions<br/>date, choix, raison"]:::fich
  J --> G["Règles et grilles mises à jour<br/>si la proposition est acceptée"]:::prog
  H -- "erreur à corriger" --> B
  G --> N["50 publications suivantes"]:::fich
  J -. "relu avant de proposer" .-> B
```

<sub><b>Figure 1. L'audit d'un lot, avec l'humain dans la boucle.</b> Bleu : programme ; jaune : agent d'IA ; violet : décision humaine ; gris : données et rapport.</sub>

## Ce que l'audit peut proposer

| Proposition | Quand | Exemple |
|---|---|---|
| **Nouvelle règle** | La même erreur revient dans plusieurs articles. | Une variante « sans X » n'hérite d'aucune condition que l'article ne justifie pas *(V1, lot 3)*. |
| **Exception** | Une règle ne convient pas à un cas réel. | Pour un bioprocédé, on ne garde que la voie du matériau *(V1, lot 2, décidé par l'auteur)*. |
| **Contrôle à ajuster** | Le code signale une erreur qui n'en est pas une. | Reconnaître « 1,73 × 10−4 » et le signe moins typographique *(V1, lot 2)*. |
| **Grille à compléter** | Une valeur hors grille revient souvent. | Ajouter le volume ou le mode de séchage là où ils manquent *(V2.1, à examiner)*. |
| **Nom à trancher** | Un agent a créé un nom. | Le garder s'il est bien défini et utilisé dans au moins 2 articles, le fusionner ou le rejeter *(V2.1, règle R10.1)*. |

Chaque proposition donne le constat, les articles concernés, le changement demandé et ce qu'il faudra reprendre dans la base. Si aucune règle nouvelle n'est utile, le rapport le dit : c'était le cas dans les cinq derniers lots de la V1.

## L'historique des décisions

Les décisions de l'humain sont dans un fichier à part : **[l'historique des décisions](../audits/DECISIONS.md)**. Chaque ligne donne la question, le choix, la raison et l'effet, **même pour un refus**. L'agent devra le relire avant chaque audit, pour ne pas reposer une question déjà tranchée.

## Ce que l'audit contrôle, point par point

| Contrôle | Question posée | Qui | Part contrôlée en V1 | Prévu en V2.1 | Si cela échoue |
|---|---|---|---|---|---|
| **Citations** | La phrase citée est-elle dans l'article, avec sa valeur ? | Code | 100 % | 100 % | Bloquant |
| **Valeurs impossibles** | pH hors de 0 à 14 ? | Code | 100 % | 100 % | Bloquant |
| **Valeurs suspectes** | Eau à 170 °C sans autoclave ? Étape de plus de 30 jours ? | Code | 100 % | 100 % | Avertissement |
| **Chimie** | Chaque élément du produit vient-il d'un réactif ? | Code | 100 % | 100 % | Avertissement |
| **Cohérence** | Un doute est-il resté ouvert ? Deux variantes sont-elles identiques ? | Code | 100 % | 100 % | Bloquant ou avertissement |
| **Relecture intégrale** | Toutes les valeurs de la publication sont-elles justes ? | Agents | 19 % des publications | 20 % | Correction |
| **Valeurs au hasard** | La citation soutient-elle la valeur, pour cette étape et cette voie ? | Agents | 1,6 % des paramètres, 0 % des résultats | **5 % de toutes les valeurs**, résultats compris | Correction |
| **Relecture humaine** | Même question, face à l'article | Humain | 0 % | **1 % de toutes les valeurs** | Correction |
| **Stœchiométrie** | Les quantités donnent-elles la formule visée ? | Agents | 4 % des voies de base | 5 % | Correction ou annotation |

<sub>Un pourcentage garde la même exigence quand un lot contient plus de valeurs. Un lot V2.1 compte environ 7 300 valeurs (réactifs, paramètres, variations, résultats) : 5 % en font 365, 1 % en fait 73. Si aucune des 365 n'est fausse, le taux d'erreur du lot est inférieur à 0,8 % environ (confiance de 95 %).</sub>

Une anomalie **bloquante** arrête le lot jusqu'à sa correction. Un **avertissement** est vérifié dans l'article : soit l'extraction est corrigée, soit l'article dit bien cela, et l'avertissement est accepté avec une explication. Une erreur de l'article n'est jamais « réparée » : elle est gardée telle quelle et annotée.

**Bilan en V1** : 10 audits, 0 anomalie bloquante restante, 421 avertissements acceptés avec leur raison. Aucune des valeurs tirées au hasard n'était fausse ; les relectures intégrales en ont trouvé 16 sur 11 285, toutes corrigées. Le tirage au hasard de la V1 ne portait que sur les paramètres : il laissait de côté les résultats, donc les propriétés.


## L'humain dans la boucle

| | Ce qui s'est passé en V1 | Ce qui est prévu en V2.1 |
|---|---|---|
| **Rapport** | `audit.py` liste les anomalies ; l'orchestrateur écrit le rapport. | Pareil, plus les manques qui empêchent de refaire une synthèse. |
| **Propositions** | L'orchestrateur ajoutait lui-même la plupart des règles à ses consignes. | Il les propose ; **seul l'humain les valide**. |
| **Relecture des valeurs** | Faite par des agents d'IA. | L'humain relit aussi 1 % des valeurs du lot, face à l'article. |
| **[Décisions](../audits/DECISIONS.md)** | Notées à plusieurs endroits. | Réunies dans un historique unique, relu avant chaque audit. |
| **Lot suivant** | Lancé par l'humain, parfois plusieurs lots d'affilée. | Attend la décision de l'humain. |

**Limites**

| Version | Ce qui n'est pas encore garanti |
|---|---|
| **V1** | Aucune valeur n'a été contrôlée systématiquement par un chimiste. Les paramètres essentiels jamais cherchés ne sont pas signalés. |
| **V2.1** | Testée sur 50 publications, sans audit de lot. Critiques sur 15 publications seulement : 4 valeurs fausses trouvées. Elle reprend moins de nombres des tableaux que la V2 (87 % contre 96 %). Aucune grille n'est encore validée une par une, et les sources des grilles ne sont pas vérifiées contre Crossref. |
| **Les deux** | Aucune synthèse n'a été refaite au laboratoire à partir du graphe. La règle fondamentale est un objectif contrôlé sur le papier, pas encore prouvé à la paillasse. |

**Rapports**

| Version | Rapports | État |
|---|---|---|
| **V1** | [10 audits de 50 publications](../audits/) | Faits |
| **V2.1** | [Test sur 50 publications](v2_1/rapport_test_v2_1.md) | Fait : c'est un test, pas un audit |
| **V2.1** | 10 audits de 50 publications, dans `audits/v2_1/` : rapport, propositions et décisions pour chaque lot | **Prévus**, à partir du premier lot de la base V2.1 |
