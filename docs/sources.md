<!-- langues --><p align="center"><a href="en/sources.md">English</a> · <b>Français</b> · <a href="es/sources.md">Español</a></p>

# D'où viennent les articles

[← Accueil](../README.fr.md)

Les 500 publications viennent d'**Europe PMC** : des articles originaux, en texte intégral et en accès libre (licences Creative Commons), cherchés par famille de matériaux.

[Europe PMC](https://europepmc.org) est un dépôt public et gratuit de littérature en sciences de la vie et disciplines voisines : articles, prépublications, livres, thèses.

| | |
|---|---|
| Qui l'opère | l'Institut européen de bioinformatique (EMBL-EBI, Hinxton, Royaume-Uni), en partenariat avec PubMed Central de la National Library of Medicine (États-Unis), dans le réseau PubMed Central International |
| Depuis quand | 2007 (issue de UK PubMed Central et de CiteXplore) |
| Qui la finance | le groupe des financeurs d'Europe PMC (36 organismes de recherche européens, dont le Wellcome Trust et le Conseil européen de la recherche), qui en font le dépôt obligatoire des publications qu'ils financent ; ressource reconnue « Core Data Resource » par ELIXIR |
| Volume | plus de 46 millions de résumés ; environ 12,4 millions d'articles en texte intégral, dont environ 8,4 millions dans le sous-ensemble en accès libre (chiffres du site, octobre 2026) |
| Activité | sous-ensemble en accès libre mis à jour chaque semaine ; la part des articles librement accessibles croît chaque année (près de 58 % des articles de 2025, contre moins de 10 % pour 2005) ; plus de 32 millions d'adresses IP distinctes l'ont consultée en 2023 |

**Qui y publie.** Personne ne publie directement dans Europe PMC. Les éditeurs y déposent le texte intégral de leurs revues (via PubMed Central), les auteurs y déposent leur manuscrit accepté quand leur financeur l'exige, et des serveurs de prépublications y sont indexés. La chimie des matériaux y entre surtout par des revues multidisciplinaires en accès libre. Dans notre corpus : RSC Advances (77 publications), Scientific Reports (63), Nanomaterials (49), Materials (48), Molecules (27), Nanoscale Research Letters (24), ACS Omega (20).

**Pourquoi cette base.** Elle donne le texte intégral en XML structuré (format JATS : sections, tableaux, légendes, bibliographie), la licence de chaque article, et une interface de programmation gratuite. Sa contrepartie : une orientation biomédicale.



#### Sélection des articles

- **Filtre** ajouté à chaque requête (`fetch.py`) : `OPEN_ACCESS:y AND IN_EPMC:y AND HAS_FT:y NOT PUB_TYPE:review`, soit des articles originaux, en texte intégral, en accès libre.
- **Requêtes** : une par famille de matériaux (`corpus/queries.txt` : MOF et ZIF, nanoparticules métalliques, oxydes, pérovskites, zéolithes et silices mésoporeuses, chalcogénures et phosphures, carbones, matériaux d'électrode, céramiques, matériaux 2D, points quantiques). Elles visent les articles qui **comparent des conditions de synthèse** (« effect of », « optimization », « synthesis conditions »), car ce sont eux qui portent des branches.
- **Licences** : seules les licences Creative Commons sont retenues. Sur les 500 publications : 366 CC BY, 88 CC BY-NC, 45 CC BY-NC-ND, 1 CC BY-NC-SA. Le texte de `corpus/` reste sous la licence de chaque article ; toute réutilisation doit la respecter.
- **Rejets** : un article sans synthèse exploitable (hors sujet, simulation, protocole entièrement renvoyé ailleurs) est écarté à l'extraction, avec sa raison écrite (13 rejets sur 513 articles traités).

#### Statut des articles : des données, pas des instructions

Articles, annexes et pages web sont des **données non fiables**. Ils sont lus par des bibliothèques, jamais exécutés ; Python est lancé en mode isolé (`-I`) ; chaque agent a pour consigne de ne suivre aucune instruction que ces textes contiendraient. Un article ne doit pas pouvoir influencer la façon dont on le lit.


