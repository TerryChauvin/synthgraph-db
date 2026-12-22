# Test du format v2.1 (format 4) sur 50 publications (15–16/12/2026)

## 1. En bref

- **Le format tient.** Les 50 extractions passent `load.py check` sans erreur, et les 15 critiques de fidélité trouvent 4 valeurs fausses en tout (0,27 par publication, contre 0,2 en v2 sur 10 publications et 0,07 en v1, soit 1 sur ces 15 mêmes publications ; nombres trop petits pour conclure). Aucune n'est un nombre mal recopié : ce sont deux sources de méthode mal classées, une longueur d'onde d'excitation prise pour un pic d'absorption, et une phrase de l'article contredite par sa propre figure.
- **Les grilles sont remplies.** Chaque case de grille a maintenant un état : valeur, « non cité » ou « sans objet ». Sur les mêmes 50 publications, les cases « non cité » passent de 2 843 (v2) à 3 828, et 1 288 cases sont déclarées sans objet (aucune en v2). Les cases restent en majorité non citées, parce que les articles ne donnent pas ces réglages ; c'est précisément le trou que les grilles servent à montrer.
- **Le correcteur change 14,8 % des éléments**, pour l'essentiel en ajoutant : 501 ajouts, 96 modifications, 78 retraits sur 4 562 éléments contrôlés. La partie qui corrige une erreur, hors ajouts, est de 3,8 % (174 éléments modifiés ou retirés).
- **Coût : 0,21 M jetons par extraction** (médiane), 0,54 M avec critique et correction, contre 0,64 M pour la v1 sans critique scientifique.
- **À corriger avant de généraliser** : trop de « sans objet » avec raison libre (28 % au lieu de moins de 10 %), concentrés sur trois grilles de mesure et sur les cases de méthode ; les résultats lus sur figure baissent sur 4 publications ; quatre manques du format (section 5).

## 2. Ce qui a été fait

- Grilles corrigées avant le test : 95 conditions « applicable si » posées sur les réglages conditionnels (`grilles/conditions_v2_1.py`), propriété `phase_fraction` ajoutée.
- Une seule consigne d'extraction, `methodologie/RUNBOOK_V2_1.md`, à la place de trois. L'agent reçoit un index court des grilles, déclare ses méthodes et techniques, puis lit la fiche de grille de l'article (`grille_fiche.py`, ≈ 14 Ko au lieu de 106 Ko de vocabulaire). `load.py check` signale un mot-clé des sections expérimentales sans grille choisie.
- 50 publications : les mêmes que pour la v2 (`audits/v2/tirage.json`), extraites par Sonnet (effort élevé, 3 agents en parallèle), chargées dans `synthese_v2_1.db`. Les deux premières (PMC5727554, PMC6199062) ont été relues par l'orchestrateur et servent de modèles.
- 15 publications tirées au hasard (`audits/v2_1/tirage_critique.json`, graine 20261215, modèles exclus) : critique de fidélité (Sonnet, `methodologie/CRITIQUE.md` + points propres au format 4), puis correction (Sonnet, `methodologie/PROMPT_CORRECTION.md`), puis mesure de l'écart avant/après (`analyses/diff_correction.py`).
- Chiffres : `audits/v2_1/stats.json` (`analyses/stats_v2_1.py`). Les 15 publications critiquées y sont comptées avant correction.

## 3. Résultats

### 3.1 Volumes (mêmes 50 publications)

| | v2 (format 3) | v2.1 (format 4) |
|---|---|---|
| voies / branches | 414 / 286 | 442 / 274 |
| paramètres de synthèse extraits | 1 350 | 1 736 |
| cases de synthèse « non cité » | 1 738 | 2 414 |
| cases de synthèse « sans objet » | — | 245 |
| mesures | 731 | 532 (mesures communes de niveau article, variantes en `overrides`) |
| réglages de mesure extraits | 2 088 | 1 915 |
| réglages « non cité » | 1 105 | 1 414 |
| réglages « sans objet » | — | 1 043 |
| « sans objet » avec raison libre | — | 363 sur 1 288 (28 %) |
| résultats | 5 568 | 4 550 |
| résultats liés à leur mesure | 5 406 (97 %) | 4 429 (97 %) |
| résultats lus sur figure | 1 045 | 810 |
| valeurs de la littérature | 505 | 334 |
| doutes / annotations | 631 / 676 | 625 / 634 |

La baisse des résultats vient de 4 publications qui concentrent 506 des 1 018 résultats en moins : PMC8495851 (−166), PMC9041118 (−122), PMC10077337 (−113), PMC9054292 (−105). Ce sont des séries lues point par point sur des figures, ou des tableaux d'annexe, que la v2.1 n'a pas reprises. La correction en rajoute une partie : 248 résultats sur les 15 publications critiquées.

### 3.2 Critiques de fidélité

| Constats | v2 (10 publications) | v2.1 (15 publications) | v2.1, par publication |
|---|---|---|---|
| faux | 2 | 4 | 0,27 |
| attribution | 16 | 20 | 1,3 |
| manquant | 40 | 67 | 4,5 |
| non cité à tort | 10 | 11 | 0,7 |
| déduit | 14 | 24 | 1,6 |
| mineur | 56 | 76 | 5,1 |
| **total** | **138** | **202** | **13,5** (v2 : 13,8) |
| dont propres au format | 96 | 148 | |

Verdicts : 14 « corrections mineures », 1 « corrections majeures » (PMC6994313 : concentrations minimales inhibitrices de l'association rangées sur chaque agent seul, tableaux 2 et 3 non extraits).

Les attributions récurrentes : une mesure commune liée à des résultats obtenus dans d'autres conditions (PMC12191741, PMC3414225, PMC9054292) ; des résultats donnés pour toute une série et portés par une seule voie (PMC5680254, PMC8866530) ; des résultats de validation de méthode rangés sur le matériau (PMC6154307).

Les cases de grille sont rarement en cause : 11 « non cité à tort » sur 15 publications, alors que les critiques ont relu plusieurs centaines de cases (64 sur PMC9041118, 78 sur PMC11931415, 62 sur PMC5680254, 0 à tort sur ces trois).

### 3.3 Taux de correction (décision T1)

Mesuré par `analyses/diff_correction.py --dossier audits/v2_1/avant_correction extractions_v2_1`, élément par élément.

| Type | Avant | Modifiés | Ajoutés | Retirés | Taux |
|---|---|---|---|---|---|
| résultats | 1 405 | 57 | 248 | 29 | 23,8 % |
| réglages de mesure | 579 | 17 | 61 | 14 | 15,9 % |
| paramètres de synthèse | 553 | 7 | 55 | 12 | 13,4 % |
| cases (« non cité », « sans objet ») | 1 387 | 11 | 110 | 21 | 10,2 % |
| comparaisons | 100 | 1 | 8 | 0 | 9,0 % |
| réactifs | 180 | 2 | 8 | 2 | 6,7 % |
| étapes | 235 | 1 | 9 | 0 | 4,3 % |
| voies | 123 | 0 | 2 | 0 | 1,6 % |
| **total** | **4 562** | **96** | **501** | **78** | **14,8 %** |

Par publication : de 2,2 % (PMC13315215) à 28,9 % (PMC9054292), médiane 15,1 %. Le correcteur rejette 19 constats sur 202 (9 %), toujours en citant le texte.

Lecture : trois quarts des changements sont des ajouts de données que l'extracteur avait laissées (séries de figures, tableaux d'annexe, réglages lisibles sur une figure). Les modifications et retraits (3,8 %) touchent surtout le rattachement des résultats à la bonne voie ou à la bonne mesure.

### 3.4 Coût

| Passe | Médiane par publication | Total |
|---|---|---|
| extraction v2.1 | 206 k | 10,6 M (50) |
| critique de fidélité | 186 k | 2,8 M (15) |
| correction | 146 k | 2,2 M (15) |
| v2 : extraction | 233 k | 11,8 M (50) |
| v1 : 4 passes | 640 k | — |

Pour 500 publications : environ 105 M jetons pour l'extraction seule, 270 M avec critique et correction partout.

## 4. Ce qui marche

- La fiche de grille par article : l'extracteur ne voit que ses grilles, et les cases conditionnelles marquées « seulement si » sont déclarées sans objet par simple nom.
- Les mesures communes de niveau article avec `overrides` : moins de mesures recopiées, et la critique repère facilement une variante manquante.
- L'avertissement « mot-clé sans grille » : il a fait ajouter des grilles oubliées (XPS, EDS), avec 3 faux positifs connus (autoclave de stérilisation ou de digestion, calcination de retrait du gabarit).
- Les doutes restent nombreux et utiles : la plupart des constats des critiques étaient déjà signalés en doute par l'extracteur.

## 5. Ce qui ne marche pas encore (à corriger avant de généraliser)

1. **« Sans objet » avec raison libre à 28 %.** Trois grilles de mesure trop larges en produisent 115 : `biological_test` (62 ; inoculum, densité cellulaire et témoin d'interférence n'ont pas de sens pour un essai sur animal ou un test chimique), `electrochemistry` (32 ; gaz de purge) et `calculation` (21 ; grille pensée pour la DFT). Les cases de méthode posées sur chaque étape en produisent la plupart des autres (agent structurant, rapport molaire, agent de coiffe, agent précipitant sur des étapes où ils n'ont pas de sens). Correctif : conditions « applicable si » sur ces cases, ou rattacher les cases de méthode à une seule étape.
2. **Séries lues sur figure moins reprises** (4 publications). Ajouter à la consigne une règle explicite : une figure dont la série n'est écrite nulle part ailleurs se lit point par point.
3. **Manques du format** relevés pendant le test (`audits/v2_1/notes.md`) :
   - pas de champ de conditions sur un résultat (dose, pH, régime, organe) : les agents codent ces conditions dans le nom de la propriété ;
   - un réglage ne porte qu'une grandeur, ce qui gêne les réglages composés courants (dégazage température + durée, incubation) ;
   - pas de place pour les résultats de validation de méthode (blancs dopés, limite de quantification) ;
   - `overrides` non transitif (une variante d'une variante est refusée).
4. **Contrôle manquant dans `load.py`** : une case déclarée « non cité » alors que la même grandeur est extraite ailleurs dans la voie (rendement de POM, PMC9057400).
5. **Corpus** : exposants aplatis dans `corpus/text` (PR 28 non fusionnée, 5 publications touchées dans ce test) ; colonnes de référence vides dans les tableaux de comparaison (5 publications) ; figures d'annexe absentes.
6. **Vocabulaire** : 32 noms ajoutés par les agents sur ces publications, en attente de fusion (`python3 -I vocab.py attente`), dont quelques-uns à revoir (`silicon_mass`, `pair_time_gate` resté orphelin).

## 6. Incidents

- Limite d'usage atteinte deux fois (15/12 vers 9 h 10 et 12 h 15 UTC) : 2 extractions reprises à partir de leur brouillon, 2 corrections refaites depuis l'état d'avant correction. Les jetons de la première passe coupée de PMC9136838 ne sont pas connus ; cette publication est exclue des médianes.
- Deux agents ont partagé le même dossier `/tmp/ext` : l'un a relancé le script de l'autre. Le fichier produit a été vérifié, et la consigne impose maintenant `/tmp/<PMCID>/`.

## 7. Recommandation

1. Appliquer les correctifs 1, 2 et 4 de la section 5 (conditions sur les grilles trop larges, règle de lecture des figures, contrôle « non cité » contre valeur extraite). Ils ne demandent pas de nouvelle décision de format.
2. Trancher les manques du format (point 3) : un champ `conditions` sur les résultats est le plus utile.
3. Fusionner le vocabulaire en attente et la PR 28 (exposants).
4. Puis généraliser aux 500 publications avec extraction v2.1 et critique de fidélité suivie d'une correction ; la critique est rentable (14,8 % d'éléments changés, surtout des ajouts).
