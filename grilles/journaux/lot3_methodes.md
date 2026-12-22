# Lot 3 : sol-gel, gabarits, voies solides et thermiques (journal de rédaction)

Dix grilles écrites dans `grilles/methodes/` : sol_gel, templating, self_assembly, solution_combustion, solid_state_reaction, mechanochemical, pyrolysis_carbonization, chemical_activation, spray_pyrolysis, thermal_treatment. Une quinzaine de recherches web en tout ; Crossref et doi.org non consultés (`verifie: false` partout).

## Choix de périmètre

- **Pechini et citrate dans sol_gel** : Danks et al. (2016, accès libre) et Kakihana classent ces voies parmi les gels chélatés ou polymères. Frontière posée : si la résine nitrate-citrate s'enflamme et s'auto-entretient, la voie relève de solution_combustion ; si elle est décomposée progressivement, de sol_gel. Stöber est rangé dans sol_gel (même chimie, sans gel macroscopique).
- **Calcination finale** : elle n'est pas répétée dans les grilles de méthode ; elle se décrit avec thermal_treatment, à cumuler. Exception : templating garde la calcination de retrait du gabarit (rampe lente, température de compromis), qui est propre à la méthode.
- **self_assembly** : le vocabulaire y range « la cristallisation de MOF/COF à l'ambiante » ; la grille ne la couvre pas (EISA, colloïdes, couche par couche) et je propose de la rattacher à room_temperature_solution. EISA + gabarit retiré = cumuler self_assembly et templating.
- **Activation physique** (CO2, vapeur) rangée dans chemical_activation plutôt que de créer `physical_activation` ; ajout du paramètre `burn_off` qui ne vaut que pour elle.
- **spray_pyrolysis** couvre trois montages (four, substrat chaud, flamme) ; les paramètres propres à un montage le disent dans leur libellé (« Dépôt de film : », « Pyrolyse en flamme : ») plutôt que d'éclater la méthode.

## Noms

- Noms suffixés construits sur un nom du vocabulaire (`molar_ratio_h2o_precursor`, `mass_ratio_agent_precursor`…) : marqués `dans_vocabulaire: true`, puisque le suffixe de précision est permis.
- Alignés sur la grille hydrothermal du lot voisin : `precursor_identity`, `reagent_purity` (et `template_identity` par analogie).
- `yield` marqué `false` : il existe comme propriété (`outcomes`), pas comme paramètre d'étape. La grille hydrothermal le marque `true` : à harmoniser.
- `fill_fraction` désigne l'autoclave dans le vocabulaire ; pour la jarre de broyage, j'ai proposé `jar_fill_fraction` plutôt que de détourner le nom.
- Nouvelle action proposée : **`reduce`** (réduction sous gaz réducteur, H2, H2/Ar, NH3) ; le vocabulaire n'a pas d'action pour la réduction sous gaz, les extracteurs emploient `anneal` ou `calcine`. `solvent_extraction` est réemployée pour l'extraction du gabarit, mais sa définition (extraction de plantes) devrait être élargie.

## Sources

- Handbook trouvé et cité pour sol_gel (Brinker & Scherer ; chapitre de Schubert du Sol-Gel Handbook en extrait libre), solid_state_reaction et thermal_treatment (West ; Rahaman), chemical_activation (Marsh & Rodríguez-Reinoso). Pas de handbook accessible trouvé pour solution_combustion, self_assembly, mechanochemical, spray_pyrolysis et pyrolysis_carbonization : la référence de fond est une revue très citée (Varma 2016, Grosso 2004, Baláž 2013, Messing 1993, Antal & Grønli 2003).
- West (2014) n'a été vu que dans la bibliographie de Miura et al. ; plusieurs DOI viennent de bibliographies d'articles en accès libre (dit dans `apport`). Références sans DOI relevé : West, Adachi & Sakka, Liu 2014, Molina-Sabio 2004, Prauchner 2012, Perednis 2005, Mueller 2003, Mimani 2001, l'article ACS AMI 2016 sur les creusets (auteurs non relevés : à compléter ou retirer).
- Jain et al. (1981, calcul de φ) n'a pas été trouvé directement : il est seulement cité via Carlos et al., donc pas en référence.
- J'ai retiré des grilles les nombres que je n'avais pas vus dans une source (plage du rapport billes/poudre, échauffement des jarres, plage anatase-rutile).
- Les comptes « cités / absents » de l'audit v2 (calcine, anneal, pyrolyze, ball_mill) sont repris dans quelques justifications pour montrer les cases les plus omises.
