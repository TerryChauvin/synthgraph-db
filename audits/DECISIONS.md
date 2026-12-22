<!-- langues --><p align="center"><a href="../docs/en/decisions.md">English</a> · <b>Français</b> · <a href="../docs/es/decisions.md">Español</a></p>

# Historique des décisions

[← Accueil](../README.fr.md) · [L'audit en détail](../docs/audit.md) · [Règles](../docs/regles.md) · [Grilles](../grilles/README.md)

Ce fichier garde **ce que l'auteur du projet a décidé**, avec la date, la raison et l'effet. Il sert à deux choses :

- **un lecteur** peut savoir pourquoi une règle existe ;
- **un agent** le lit avant chaque audit : il ne repose pas une question déjà tranchée et n'applique pas une règle refusée.

> **Ce qui est ici.** Les décisions qui changent la base ou ses règles, reprises des documents du projet. Les décisions de pure organisation (horaires, nombre d'agents) n'y sont pas. Elles viennent des fichiers du dépôt, toutes branches comprises, et des pages de questions où l'auteur a répondu. Chaque partie indique sa liste complète.

## Comment ajouter une décision

1. L'audit ou un agent pose une question, avec sa recommandation.
2. L'auteur choisit. **Un refus se note comme un accord.**
3. Une ligne est ajoutée en bas du tableau concerné. Si deux décisions se contredisent, **la plus récente l'emporte**.

| Champ | Contenu |
|---|---|
| **Date** | Jour de la décision |
| **Question** | Ce qui était à trancher |
| **Décision** | Le choix de l'auteur |
| **Raison** | Pourquoi, si elle est connue |
| **Effet** | La règle, la grille ou le fichier modifié |

## Le projet et la base (V1)

| Date | Question | Décision | Effet |
|---|---|---|---|
| 12/10/2026 | La cible est-elle 500 voies ou 500 publications ? | 500 publications, auditées par lots de 50. | 10 lots |
| 13/10/2026 | Faut-il extraire toutes les cultures d'un article qui produit une enzyme ? | Non : seule la voie réutilisée pour le matériau est gardée. | Exception « bioprocédé » dans `consignes/RUNBOOK.md` |
| 14/10/2026 | Comment garder la trace des choix des agents ? | Chaque agent écrit un journal court de ses choix non évidents. | Dossier `donnees/journaux/` |
| 28/10/2026 | Que faire d'un réglage absent de l'article ? | Il est toujours marqué : le trou est une information. | État « non cité » |
| 28/10/2026 | Un agent peut-il créer un nom ? | Oui, s'il n'existe pas déjà dans la liste et s'il écrit sa définition. Les doublons sont fusionnés à l'audit de 50. | Vocabulaire commun, `vocab.py` |
| 28/10/2026 | Faut-il garder les valeurs de référence, les statistiques, la littérature et les calculs ? | Oui, chacun à sa place. | Table `comparisons`, voies de calcul |

## Le graphe (V2)

**Validation d'ensemble : 24/11/2026** (version 1.0, 52 règles cochées et 6 commentées), complétée par 11 séries de questions jusqu'à la version 1.11, le 02/12/2026. Le code (D29, D46…) est celui de la page de questions.

| Date | Code | Question | Décision | Effet |
|---|---|---|---|---|
| 05/11 | | Quel modèle de graphe ? | Une recette en couches : précurseurs en bas, matériau, puis propriétés et mesures en haut. | Modèle « C » |
| 05/11 | | Un échantillon testé dans deux dispositifs compte-t-il deux fois ? | Non : un seul échantillon, un dispositif par test. | Nœud « dispositif » |
| 06/11 | | Quand une synthèse est-elle un échec ? | Seulement si les auteurs le disent. L'avis de l'agent ne suffit pas. | « Conforme » par défaut |
| 19/11 | | Une valeur peut-elle rester hors de la grille ? | Non : la grille s'étend si besoin. | Case ajoutée |
| 20/11 | | Où deux variantes se séparent-elles ? | Au premier changement ; toute la suite existe dans chaque branche. | Règles des bifurcations |
| 20/11 | | Qu'est-ce qu'un module ? | La liste de ce qu'il ajoute ou retire : entrées, réglages, étapes. | Règles des modules |
| 21/11 | | Peut-on ne garder que la moyenne de plusieurs valeurs ? | Non : toutes les valeurs du texte sont gardées. | Règles R8 |
| 27/11 | D5 | Quand un nom provisoire devient-il définitif ? | Définition relue et au moins 2 articles. | R10.1 |
| 27/11 | D6 | Qui fixe le statut d'une étape ? | Les sources, méthode par méthode ; les articles servent de contrôle. | R10.2 |
| 30/11 | D3 | Que note-t-on pour un échec ? | Le matériau visé, celui obtenu et la raison si l'article la donne. | R9.1 |
| 30/11 | D13a | Que faire si l'état du matériau mesuré n'est pas écrit ? | « Tel que préparé », marqué « déduit ». | R3.7 |
| 30/11 | D20 | La raison d'un échec peut-elle être proposée par l'agent ? | Oui, si elle manque, et marquée « déduit ». | R9.1 |
| 30/11 | D27 | Une valeur lue sur une figure est-elle acceptée ? | Oui, signalée. | R1.1 |
| 30/11 | D29 | Comment représenter un matériau préparé selon un autre article ? | L'article cité tient lieu d'étape. **Proposition inversée par l'auteur.** | R2.9, R3.11 |
| 01/12 | D35 | Que devient une variante non écrite ? | « Non cité », jamais une valeur par défaut. | R4.4 |
| 01/12 | D36 | Que vaut « température ambiante » ? | Le mot est gardé ; ≈ 25 °C (20–30 °C) est rangé à part, marqué « déduit ». | R1.8 |
| 01/12 | D39 | Micro-ondes et ultrasons sont-ils des étapes à part ? | Non : un réglage de l'étape, qui ouvre ses propres cases. | R4.4 |
| 01/12 | D40 | Un ou deux essais pilotes ? | Un seul, sur 7 publications, avec 95 % de valeurs justes exigés. | Essai pilote |
| 01/12 | D43 | Qu'est-ce qui identifie un échantillon ? | Son nom ou sa composition. Phase, forme et taille sont des propriétés mesurées. | R2.4 |
| 02/12 | D45 | Un solvant ou un gaz est-il un réglage ou une entrée ? | Une entrée, reliée à l'étape, avec son utilité. | R2.2 |
| 02/12 | D46 | Laver par centrifugation : une ou deux étapes ? | Deux : laver, puis centrifuger. **Recommandation non retenue** (une seule étape). | R1.6 |
| 02/12 | D49 | Mode de chauffage non écrit : combien de trous ? | Un seul : le mode de chauffage lui-même. | R4.4 |

Reportés par l'auteur : le calcul des effets entre échantillons et les familles de matériaux.

**Liste complète** : `graphe/DECISIONS.md`, branche `graphe`.

## Les grilles de synthèse (V2)

| Date | Code | Question | Décision | Effet |
|---|---|---|---|---|
| 28/10 | | Jusqu'où aller dans les grilles ? | Aussi complètes que possible, en synthèse et en mesure. | Une grille par méthode et par technique |
| 16/11 | A2 | Quel niveau de justesse exiger ? | Au moins 95 %, sinon on corrige et on mesure à nouveau. | Seuil des essais |
| 16/11 | A3 | Qui tranche les points de chimie ? | Les sources, avec un double avis d'agents ; un rapport pour un humain si le doute est important. L'auteur tranche la structure. | 63 points de chimie |
| 16/11 | 97 | Où ranger SBA-15 et MCM-41 ? | Sol-gel avec gabarit. **Recommandation non retenue** (précipitation). | Grilles sol-gel et gabarit |
| 16/11 | 103 | Un alcoxyde hydrolysé : sol-gel ou précipitation ? | Sol-gel, sauf si trois indices lisibles montrent une précipitation. | Frontière entre les deux grilles |
| 16/11 | 108 | Un agent peut-il proposer une variante ? | Oui, justifiée par l'article ; l'auteur l'accepte, la fusionne ou la refuse à l'audit de 50. | Consigne des agents |
| 21/11 | A5 | Dans quel ordre travailler ? | Le graphe, puis les grilles, puis les agents d'extraction. | Ordre des travaux |
| 28/11 | G3a | Le précurseur et la variante sont-ils essentiels ? | Oui, d'office : ils disent de quoi on parle. | Niveau des cases |
| 28/11 | G14 | Quelle source prouve à elle seule qu'un paramètre est essentiel ? | Seulement une norme ou une recommandation d'un organisme. | Échelle de preuve |
| 28/11 | G15 | Où noter la pureté et le fournisseur ? | Sur chaque réactif, pas dans la grille. | Champs du réactif |
| 30/11 | G1 | Quand un paramètre est-il essentiel ? | Avec une source d'autorité, ou deux preuves indépendantes. | Échelle de preuve A à F |
| 30/11 | G6 | Que faire si presque tous les articles font pareil sans le dire ? | La recette garde « non cité » ; l'usage est affiché à côté. | Champ « usage » |

**Liste complète** : `grilles/REGLES.md` et `grilles/A_TRANCHER.md`, branche `grilles`.

## Les grilles de mesure et le format (V2.1)

**36 points validés le 14/12/2026**, en deux tours : 27 du premier coup, 9 après révision.

| Code | Question | Décision | Raison |
|---|---|---|---|
| T1 | Que faire d'une case qui n'a pas de sens ici ? | Un troisième état, « sans objet », et une condition écrite dans la grille. Une case est donc extraite, non citée ou sans objet, rien d'autre. | Un « non cité » est un vrai trou, un « sans objet » non. |
| T2 | Quelles actions manquent ? | Réduire, intercaler, traiter au plasma. | Des étapes n'avaient pas de nom. |
| T3 | Le rendement est-il un paramètre ? | Non, un résultat. | Il est mesuré sur le produit. |
| T4 | Où décrire la calcination finale ? | Dans « traitement thermique », sauf retrait de gabarit. | Évite de recopier les mêmes cases. |
| T5, T6 | Quand réutiliser un nom ? | Même grandeur et même unité seulement. | Sinon deux valeurs du même nom ne se comparent pas. |
| T7 | Qui convertit les unités ? | Le code. L'agent garde l'unité de l'article. | Évite les erreurs de conversion. |
| T8 | Que faire d'un paramètre sans source ? | Le garder, marqué « sans source ». | La grille reste honnête. |
| 1 | Où ranger la voie citrate (Pechini) ? | Sol-gel, sauf auto-inflammation décrite. | Critère lisible dans l'article. |
| 2 | Et un MOF cristallisé à l'ambiante ? | Nouvelle méthode, à 40 °C au plus, sans enceinte fermée. | L'auto-assemblage n'a pas les bonnes cases. |
| 3 | Et l'activation physique ? | Méthode à part. | Paramètres différents de l'activation chimique. |
| 7 | Remplissage d'une jarre et d'un autoclave : même nom ? | Non, deux noms. | Effets physiques différents. |
| 8, C6 | Comment citer un réactif ? | Une citation pour chaque champ : identité, quantité, pureté, fournisseur. | La pureté se perdait. |
| 11 | Une ou deux grilles pour la décomposition thermique ? | Une, avec un régime « solution » ou « solide ». | Même geste chimique. |
| 12 | Les conseils d'analyse thermique valent-ils pour la synthèse ? | En « recommandé », pas en essentiel. | Ils viennent d'un domaine voisin. |
| 16 | Dopage : précipitation ou coprécipitation ? | Précipitation sous 5 % d'atomes dopants. | Critère chiffré. |
| 18, 36 | Une note de fabricant est-elle une norme ? | Non : deux types de sources ajoutés. | Ne pas surestimer une source. |
| 21 | Combien de noms pour le réacteur ? | Un seul, `reactor_type`, pour le réacteur, le récipient et le four. La matière est à part. | Même question pour le chimiste. |
| 22 | Rapport liquide/solide : un ou deux noms ? | Deux. | Unités différentes. |
| 26 | Une taille tirée des rayons X est-elle une taille de particule ? | Non, une taille de cristallite. | Confusion fréquente. |
| 27, 35, 44 | Quelles propriétés ajouter ? | Six liens propriété-technique, l'aimantation détaillée et 8 propriétés nouvelles. | Elles n'avaient pas de nom propre. |
| 28 | Comment noter la qualité d'un ajustement de structure ? | Un seul nom ; la technique fait la différence. | Cas rare. |
| 29 | Une grille pour chaque technique existante ? | Seulement si les articles l'emploient vraiment. | Pas de grille sans usage. |
| 30 | Comment noter le microscope d'une analyse EDS ? | Un lien vers la mesure MEB ou MET. | Évite de recopier les réglages. |
| 31 | Les éléments légers en EDS sont-ils fiables ? | Marqués « semi-quantitatif ». | Limite connue de la technique. |
| 40 | Garder une case fourre-tout « conditions de mesure » ? | Non : un réglage, une grandeur. | Une case vague ne se compare pas. |
| 42 | Où ranger ATG, ATD et DSC ? | Dans une même « analyse thermique ». | Le nom « ATG » était trompeur. |
| 43 | Que faut-il pour une perte par réflexion ? | L'épaisseur et le taux de charge, essentiels. | Sans eux, la valeur n'a pas de sens. |
| C1 | Les étapes courantes ont-elles assez de cases ? | Non : elles prennent les grilles validées. | Elles étaient trop pauvres. |
| C2 | Où ranger un témoin acheté ? | Dans une voie « référence », sans étapes. | Il n'avait pas de place. |
| C3 | Une mesure commune à plusieurs échantillons ? | Écrite une fois, au niveau de l'article. | Évite les copies. |
| R1 | Un réglage lu sur une figure est-il accepté ? | Oui, avec le numéro de la figure. | Il est dans l'article. |
| R2 | Et si l'unité manque ? | Ajoutée seulement si elle est évidente, signalée, avec un doute ouvert. | L'agent ne complète rien d'autre. |

Les autres points confirment une règle déjà citée ou demandent seulement une vérification.

**Liste complète** : [`grilles/A_TRANCHER.md`](../grilles/A_TRANCHER.md) et [`audits/v2/decisions_v2_1.md`](v2/decisions_v2_1.md).

## La méthode d'extraction (V2.1)

**9 points validés le 15/12/2026.** Deux ont été revus après un commentaire de l'auteur :

| Code | Commentaire de l'auteur | Décision |
|---|---|---|
| M1 | « Comment choisir quelle grille donner à l'agent ? » | L'agent lit l'article, choisit méthodes et techniques dans un index court, puis un programme lui donne les seules grilles utiles. |
| T1 | « J'aimerais déterminer le % de correction fait par le correcteur. » | 15 publications du test sont critiquées et corrigées ; la part de valeurs modifiées est mesurée. Résultat : 14,8 %, dont 3,8 % hors ajouts. |

Les sept autres fixent les conditions des grilles, les règles de classement, le déroulé de l'agent, les cases à remplir, leurs trois états et le plan du test.

## L'audit et la page d'accueil

| Date | Question | Décision | Effet |
|---|---|---|---|
| 22/12/2026 | Quel est le but de la base ? | **Règle fondamentale** : en suivant une voie du graphe, un chimiste doit pouvoir refaire complètement la synthèse et obtenir les mêmes propriétés. | Première règle du projet, critère de l'audit |
| 22/12/2026 | Que produit l'audit de 50 ? | Un rapport, des propositions de règles ou d'exceptions, et cet historique. | [L'audit en détail](../docs/audit.md) |
| 22/12/2026 | Combien de valeurs relire ? | Un pourcentage des valeurs extraites, pas un nombre fixe. | Pourcentages encore à confirmer |
| 22/12/2026 | Que faire quand deux décisions se contredisent ? | La plus récente l'emporte. Exceptionnellement, l'ancienne est supprimée de ce fichier. | Un seul nom de four, trois états par case |
| 22/12/2026 | Où ranger les décisions ? | Dans un fichier à part, pas dans la page de l'audit. | Ce fichier |

## Décisions prises mais pas encore appliquées

| Décision | Ce qu'il reste à faire |
|---|---|
| Micro-ondes = un réglage de l'étape « chauffer » (D39, 01/12) | La grille micro-ondes a encore sa propre étape : la rattacher à « chauffer » |
| Échelle de preuve A à F (G1, 30/11) | La reporter sur les grilles de la V2.1 |

## Questions encore ouvertes

| Question | Proposition | État |
|---|---|---|
| Quelle part des valeurs relire à chaque audit ? | 5 % par des agents, 1 % par l'auteur | À confirmer |
| Faut-il dire « non applicable » au lieu de « sans objet » ? | Oui | À confirmer |
| Faut-il demander le pH et le refroidissement pour toute la voie ? | Oui, dans les méthodes où ils sont essentiels | À confirmer |
