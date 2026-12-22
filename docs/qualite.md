<!-- langues --><p align="center"><a href="en/quality.md">English</a> · <b>Français</b> · <a href="es/quality.md">Español</a></p>

# Mesure de la qualité

[← Accueil](../README.fr.md)

Trois questions : les valeurs sont-elles justes (ré-extraction à l'aveugle : un agent seul, sans voir la base) ? A-t-on cherché ce qu'il fallait (paramètres essentiels des grilles) ? La chimie tient-elle (critique scientifique) ?

<table>
<tr><td width="50%"><img src="img/readme/carte_aveugle2_fr.svg" width="100%"></td><td width="50%"><img src="img/readme/carte_essentiels2_fr.svg" width="100%"></td></tr>
<tr><td><img src="img/readme/carte_science_fr.svg" width="100%"></td><td>

**Valeurs fausses ou inventées**

- Citation introuvable dans l'article : **refusée au chargement** (95 053 citations vérifiées).
- Valeurs fausses à la relecture intégrale : **16 sur 11 285** (V1, 0,14 %).
- Constats « faux » de la critique, avant correction, sur les 15 mêmes publications : **1 en V1, 4 en V2.1** ; sur les 10 publications critiquées en V2 : **2 en V1, 2 en V2**. Ces nombres sont trop petits pour départager les versions.
- Taux d'hallucination seul, et ré-extraction à l'aveugle en V2.1 : **à mesurer**.

</td></tr>
</table>

<sub><b>Figure 1. Qualité du pipeline.</b> Mesurée sur la V1, sauf indication.</sub>

## Évolution de la qualité entre versions

La V2.1 **cherche plus de paramètres, et en trouve plus**. Ses grilles définissent 502 paramètres essentiels pour 43 méthodes. La V1 n'avait pas de liste par méthode ; pour la contrôler après coup, une liste courte de 119 paramètres pour 20 familles de méthodes avait été écrite.

## Les trois versions sur les mêmes 50 publications

Pour comparer les trois versions, voici les mêmes comptes sur **les mêmes 50 publications** :

| Sur les mêmes 50 publications | V1 | V2 (essai) | V2.1 (test) |
|---|---|---|---|
| Voies de synthèse, variantes comprises | 407 | 414 | 442 |
| dont variantes | 277 | 286 | 274 |
| Citations | 8 779 | 13 488 | 12 391 |
| Paramètres de synthèse | 1 211 | 1 350 | 1 736 |
| Résultats | 3 278 | 5 568 | 4 550 |
| Jetons par publication, extraction seule | 166 k | 237 k | 210 k |

<sub>V1 : après les critiques et la correction ; V2 et V2.1 : extraction seule. Jetons : médiane sur les 44 publications mesurées dans les trois versions.</sub>

<p align="center"><img src="img/readme/carte_versions_fr.svg" width="100%"></p>

<sub><b>Figure 2. Les trois versions comparées.</b> « Nombres repris » : part des nombres de l'article que l'on retrouve dans l'extraction. Certains sont hors sujet (échantillon commercial, par exemple) : 100 % n'est pas attendu.</sub>

- **Ce que la V2.1 améliore** : les paramètres essentiels, trouvés presque deux fois plus souvent qu'en V1.
- **Ce que la V2 avait déjà réglé** : un vocabulaire commun, et chaque résultat relié à sa mesure.
- **Où la V2.1 recule par rapport à la V2** : les résultats des tableaux et les séries lues sur figure. La moitié de cette baisse vient de 4 publications. À corriger avant de passer aux 500.

Sur les mêmes 50 publications, les grilles V2.1 demandent 567 cases essentielles :

| | V1 | V2 | V2.1 |
|---|---|---|---|
| Paramètres essentiels trouvés | 194 | 245 | **375** |
| Cases jamais cherchées | 314 | 261 | **0** |

<p align="center"><img src="img/readme/carte_evolution_fr.svg" width="70%"></p>

<sub><b>Figure 3. Paramètres essentiels trouvés, par version.</b> Une case = une publication × un paramètre essentiel. « Jamais cherché » : la version ne demandait pas ce paramètre, l'agent n'a donc rien écrit. La V2 est le premier essai d'octobre, avant les grilles de référence. V1 : après correction ; V2 et V2.1 : extraction seule. La V1 et la V2 nommaient les choses autrement : les noms ont été rapprochés, leurs totaux peuvent être un peu sous-estimés.</sub>
