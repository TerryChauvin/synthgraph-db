# Vérification Crossref des sources de la critique scientifique (paliers 1 à 10)

Date : 2026-11-03. Outil : python -I sources_check.py --palier N 100000 (sorties brutes : palier_001.txt à palier_010.txt). Aucune modification de synthese.db, critiques/ ni extractions/.

Méthode d'exécution : trois voies en parallèle, puis relance en série des paliers 3, 4, 5, 7 et 8 pour éliminer les codes 429. Les paliers 1, 2, 6, 9 et 10 n'ont eu aucun 429. Les sorties restantes ne contiennent aucune erreur réseau classée ECHEC.

## 1. Totaux par palier

| Palier | Sources | OK | TITRE | ECHEC | URL | DOI? |
|---|---|---|---|---|---|---|
| 1 | 409 | 223 | 1 | 0 | 166 | 19 |
| 2 | 402 | 190 | 3 | 2 | 180 | 27 |
| 3 | 399 | 218 | 2 | 1 | 106 | 72 |
| 4 | 412 | 230 | 7 | 0 | 128 | 47 |
| 5 | 396 | 216 | 3 | 0 | 110 | 67 |
| 6 | 417 | 168 | 2 | 3 | 205 | 39 |
| 7 | 412 | 218 | 1 | 1 | 103 | 89 |
| 8 | 418 | 247 | 2 | 1 | 98 | 70 |
| 9 | 455 | 221 | 5 | 5 | 178 | 46 |
| 10 | 419 | 227 | 6 | 1 | 115 | 70 |
| **Total** | **4139** | **2158** | **32** | **14** | **1389** | **546** |

Les 4 139 sources sont des couples (PMCID, DOI ou URL) distincts.

## 2. Traitement des 46 lignes TITRE et ECHEC

| Catégorie | TITRE | ECHEC | Total |
|---|---|---|---|
| Conforme (même article ; titre abrégé, traduit ou typographie ; ou DOI retrouvé par le titre pour une source sans DOI) | 31 | 9 | 40 |
| DOI faux, source réelle | 1 | 1 | 2 |
| Source mal attribuée | 0 | 0 | 0 |
| Introuvable | 0 | 1 | 1 |
| À revoir | 0 | 3 | 3 |

### 2.1 DOI faux, source réelle (2)

| PMCID | DOI cité | Titre du critique | Constat |
|---|---|---|---|
| PMC11266555 | 10.1021/ja983333t | From Condensed Lanthanide Coordination Solids to Microporous Frameworks Having Accessible Metal Sites (1999) | Le DOI cité désigne « A Bulky Benzoate Ligand for Modeling the Carboxylate-Rich Active Sites of Non-Heme Diiron Enzymes » (1998). L'article du critique existe, titre identique et année 1999, sous **10.1021/ja983577d**. |
| PMC6814701 | 10.1021/ja971471k | Transition Metal Nanocluster Formation Kinetic and Mechanistic Studies. A New Mechanism When Hydrogen Is the Reductant: Slow, Continuous Nucleation and Fast Autocatalytic Surface Growth (1997) | DOI inconnu de Crossref (404). L'article existe, titre identique, 1997, sous **10.1021/ja9705102**. |

### 2.2 Source mal attribuée (0)

Aucun cas. Les TITRE où le critique ne donne qu'une description (« titre exact non relevé », « article de … ») désignent bien, d'après le titre et le résumé Crossref ou le texte de l'article, un article du sujet décrit : PMC10372942, PMC5080270 (le Tableau 7 de l'article, raies de l'or, existe), PMC10262014, PMC8199406, PMC7181732, PMC11806586, PMC9064236 (deux DOI), PMC6915586, PMC5369406, PMC6266794 (voir 3). Limite : le contenu précis cité par la critique (valeur numérique) n'a pas été recontrôlé dans ces articles, sauf le Tableau 7 de PMC5080270.

### 2.3 Introuvable (1)

| PMCID | DOI cité | Titre du critique | Constat |
|---|---|---|---|
| PMC8155954 | 10.3139/146.111701 | Structural evolution and formation mechanism of LiNi0.6Co0.2Mn0.2O2 during high-temperature solid-state synthesis (« Deng et al., Int. J. Mater. Res. », année non relevée) | DOI : 404 chez Crossref et chez doi.org. Quatre recherches bibliographiques Crossref (titre complet, mots-clés, filtre sur le préfixe 10.3139) ne renvoient aucun article de ce titre. Source non retrouvée. |

### 2.4 À revoir (3) : références internes, pas des sources bibliographiques

| PMCID | Source dans la critique | Raison |
|---|---|---|
| PMC7996286 | « comparaison avec PMC10529665 (billes d'alginate de calcium) » | Renvoi à une autre extraction du dépôt (PMC10529665 est dans la base), sans DOI. Pas vérifiable sur Crossref. |
| PMC4973716 | « fichiers extractions/*.json du dépôt » (concentrations d'AgNO3 d'autres extractions) | Source interne au dépôt, sans DOI. |
| PMC9695608 | « comparaison base : PMC8866530 (pCFO_phi1.325_900C) » | Renvoi à une autre extraction du dépôt (PMC8866530 est dans la base). |

Décision à prendre : accepter les références internes comme source de comparaison, ou les remplacer par la littérature.

### 2.5 Conformes avec DOI à renseigner (9 lignes ECHEC)

Sources sans DOI dans la critique, retrouvées par leur titre sur Crossref (titre identique, année concordante) :
PMC9475401 → 10.1149/1.1544211 ; PMC9061421 (deux entrées) → 10.1016/j.tca.2004.05.018 ; PMC5567205 → 10.1016/s0022-3093(87)80333-2 ; PMC9069485 → 10.1063/1.2196057 ; PMC5746929 → 10.1016/s0955-2219(99)00203-4 ; PMC9064236 (J. Electrochem. Soc. 140, 1993) → 10.1149/1.2221111 ; PMC7503313 → 10.1016/b978-008096519-2.00027-8 ; PMC8153126 → 10.3390/ijms17111790.

## 3. Lignes URL

- **Contrôle automatique complémentaire.** 178 lignes « DOI hors Crossref mais connu de doi.org » ne sont pas toutes hors Crossref : elles sont tombées sur ce repli après une erreur transitoire. Reverifiées une par une : 175 sont conformes chez Crossref (dont PMC6266794, TITRE par description seulement), 3 DOI sont réellement absents de Crossref et à contrôler à la main : 10.7536/PC200625 (PMC6266651), 10.13208/j.electrochem.170317 (PMC7601971), 10.3303/CET23101025 (PMC7672297). Piste : sources_check.py devrait relancer Crossref avant de se rabattre sur doi.org.
- **Échantillon de 20 pages** (tirage aléatoire, graine 20261103, sur 1 389 lignes URL) : 20 sur 20 existent et traitent le sujet cité.
  PMC9960931 (cours de chimie, précipitation sélective), PMC11001879 (ASTM D3466), PMC9054292 (OMS, chrome dans l'eau potable), PMC9064236 (article PMC5747562, précurseur de TiO2), PMC10077552 (Cobalt Institute, classification CLP), PMC7660179 et PMC9777915 (Spectroscopy Online), PMC10966523 et PMC2897037 (Wikipédia), PMC7254238 (fiche NJ éthylène glycol), PMC8703864 (CEM, flacons Pyrex), PMC9069485 (NOAA CAMEO thioacétamide), PMC7321157 (Cayman, acide trimésique), PMC10424190 (NIST WebBook), PMC5887100 (HATU), PMC7078890 (DOI adfm.201301121, Crossref), PMC12191741 (brevet US3330697), PMC10131834 et PMC11099149 (PubChem, vérifiés par l'API PubChem : CID 410099 = phénazine-2,3-diamine, CID 11430 = carbonate de potassium), PMC8830207 (base NIST de solubilités).
  Tirées mais non ouvertes (accès refusé, délai dépassé ou page asynchrone), remplacées par d'autres pages du tirage : Sigma-Aldrich (2), ISO 13779-4, EUR-Lex 2018/1480, AIChE 2025.

## 4. Taux de sources conformes

Sur 4 139 sources :

| Statut | Nombre | Part |
|---|---|---|
| Conformes confirmées par Crossref (OK + TITRE conformes + ECHEC conformes + DOI? + URL reverifiées) | 2 919 | 70,5 % |
| Anomalies tranchées (DOI faux 2, introuvable 1) | 3 | 0,07 % |
| À revoir (références internes) | 3 | 0,07 % |
| Hors Crossref, non vérifiables automatiquement (pages web, arXiv, fiches, normes, 3 DOI d'autres agences) | 1 214 | 29,3 % |

Détail du calcul des conformes : 2 158 OK + 31 TITRE conformes + 9 ECHEC conformes + 546 DOI? + 175 URL reverifiées = 2 919. Parmi les sources vérifiables par Crossref (2 919 + 6), 99,8 % sont conformes.

## 5. PMCID dont la critique scientifique est à refaire

Règle de l'audit de palier : au moins une source « introuvable ». **1 PMCID : PMC8155954** (palier 3, source Deng et al., 10.3139/146.111701).

À corriger sans refaire la critique : le DOI de PMC11266555 (→ 10.1021/ja983577d) et celui de PMC6814701 (→ 10.1021/ja9705102).


## 6. Suites données dans le cloud (04/11/2026)

- DOI corrigés dans `critiques/PMC11266555_science.json` (→ 10.1021/ja983577d) et `critiques/PMC6814701_science.json` (→ 10.1021/ja9705102), critiques rechargées (`critic_load.py`).
- PMC8155954 : recherche web sans résultat pour le titre attribué à « Deng et al. » ; l'article réel le plus proche est Park et al., Nature Chemistry 14 (2022) 614, 10.1038/s41557-022-00915-2. Source considérée comme inventée : critique scientifique à refaire (agent Opus, sur autorisation).
- `sources_check.py` : Crossref relancé trois fois (2, 8, 30 s) sur erreur réseau, 429 ou 5xx avant le repli doi.org ; base ouverte en lecture seule (`mode=ro`), elle n'est plus modifiée.
- Restent : décision sur les 3 références internes ; contrôle à la main des 3 DOI hors Crossref ; vérification des DOI des grilles (`python -I grilles/verifier_dois.py` sur le PC, non faite).
