# Journal — lot 2, méthodes en solution à pression ambiante (2026-11-03)

Dix grilles : precipitation, coprecipitation, chemical_reduction, green_synthesis, sonochemical, electrochemical_synthesis, chemical_bath_deposition, biomineralization, graphite_oxidation, polymerization. Environ 55 recherches web au total ; WebFetch était bloqué hors des domaines autorisés (academic.oup.com, portal.fis.tum.de), donc toutes les références viennent des extraits des pages de recherche.

Choix non évidents :

- **Noms harmonisés avec le lot 1** (déjà écrits sur disque : hydrothermal, sol_gel…) : `precursor_identity`, `reagent_purity`, `substrate_cleaning`, `vessel_type`, `yield`. Même nom de base à plusieurs étapes (`temperature` à `add`, `age`, `dry`) : c'est le couple (nom, étape) qui est unique, comme dans le lot 1. Les suffixes ne servent qu'aux rapports, pour dire ce qui est rapporté à quoi (`molar_ratio_cations`, `molar_ratio_base_metal`, `molar_ratio_reducer_metal`, `mass_ratio_support_monomer`…) ; marqués `dans_vocabulaire: true` (suffixe permis par le vocabulaire).
- **`yield`** marqué `dans_vocabulaire: false` (le lot 1 l'a mis à `true`) : c'est un champ de la voie, pas un paramètre d'étape du vocabulaire. À harmoniser.
- **`growth_modifier`** (additif de forme : tensioactif, polymère, complexant) repris dans six grilles plutôt que six noms différents. `capping_agent` reste à part pour chemical_reduction (le stabilisant y est un réactif principal) ; le lot 1 l'utilise aussi en solvothermal.
- **Réactifs** : nature, pureté et quantités sont en partie des champs des réactifs (`reagents`) ; ils sont mis dans la grille comme paramètres de l'étape `dissolve` ou `add` pour qu'ils soient exigés. À voir si l'extraction v2.1 les contrôle dans `reagents` ou dans `parameters`.
- **Nouvelle action proposée : `reduce`** (graphite_oxidation) — « Réduire chimiquement ou thermiquement un solide déjà formé (oxyde de graphène réduit) ». Sinon température et durée d'oxydation et de réduction tombaient toutes deux sous `react`.
- **Calcination exclue** de precipitation, coprecipitation et green_synthesis : elle a sa propre grille (action `calcine`, méthode thermal_treatment). De même, le recuit pour electrochemical_synthesis et chemical_bath_deposition.
- **green_synthesis** inclut la préparation de l'extrait (10 paramètres) ; si l'article la met dans une voie `precursor_preparation`, la grille vaut pour la paire de voies.
- **electrochemical_synthesis** couvre aussi l'électropolymérisation (définition du vocabulaire) ; `counter_electrode` et `reference_electrode` existent comme réglages de mesure, pas comme paramètres : marqués `false`.
- **polymerization** : polymères de coordination et MOF exclus (ce sont des réseaux métal-ligand, pas des polymérisations au sens du vocabulaire) — demandé « si pertinent », jugé non pertinent ; à trancher.
- **Type de référence** : Koda 2003 (dosimétrie KI) et le rapport IUPAC de Stejskal sur la polyaniline sont classés `norme` (recommandations de méthode), ISO 23317 est une vraie norme.
- **Affirmations retirées faute de source vue** : effet de la fréquence (maximum aux fréquences intermédiaires), 2,5 nm/V pour l'alumine, meilleure monodispersité de la méthode citrate inverse ; la liste d'auteurs de Marcano 2010 (seul le premier auteur a été vu).
- **DOI non vus** (null) : Massart 1981, Matijević 1993, LaMer 1950, Roth 2015, Mason 1992, Roy-Berger-Schmuki 2011, Masuda 1995, livres de Jolivet, Hodes et Paunovic.
- **Pas de handbook en accès libre** pour la synthèse verte, la sonochimie, l'oxydation du graphite et la coprécipitation en général : le fond est une revue très citée ou un article fondateur.
