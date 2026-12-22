<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/pyrolysis_carbonization.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/pyrolysis_carbonization.md">Español</a></p>

# Pyrolyse et carbonisation (biomasse, polymères, MOF)

`pyrolysis_carbonization` · [Retour aux grilles de méthode](README.md)

> Une matière organique (biomasse, polymère, MOF) est chauffée sans oxygène et devient un carbone.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 6 essentiels, 9 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Antal M. J., Grønli M., The art, science, and technology of charcoal production, Industrial & Engineering Chemistry Research 42 (2003) 1619–1640. | revue | [DOI](https://doi.org/10.1021/ie0207919) | pas encore |
| R2 | Weber K., Quicker P., Properties of biochar, Fuel (2018). | revue | [DOI](https://doi.org/10.1016/j.fuel.2017.12.054) | pas encore |
| R3 | Franklin R. E., Crystallite growth in graphitizing and non-graphitizing carbons, Proceedings of the Royal Society A 209 (1951) 196–218. | article fondateur | [DOI](https://doi.org/10.1098/rspa.1951.0197) | pas encore |
| R4 | Nair R. R. et al., The influence of sample mass (scaling effect) on the synthesis and structure of non-graphitizing carbon (biochar) during the analytical pyrolysis of biomass, RSC Advances (2023). | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/D3RA01911J) | pas encore |

## Explication

Un précurseur organique (biomasse lignocellulosique, polymère, résine, sucre, MOF ou ZIF, liquide ionique) est chauffé sous atmosphère inerte ou pauvre en oxygène, typiquement entre 400 et 1100 °C : il perd ses hétéroatomes sous forme de gaz et de goudrons, et le résidu s'aromatise puis s'organise en carbone désordonné (non graphitable pour la plupart des biomasses et résines, graphitable pour les brais). Avec un MOF, on obtient un carbone dopé N contenant des nanoparticules ou des atomes isolés de métal, ou un carbone poreux après évaporation du zinc ou lavage acide. Le rendement en carbone, la surface, la conductivité et la composition dépendent du précurseur et du programme thermique.

**Ce que la grille couvre.** Inclus : carbonisation lente de biomasse (biochar), pyrolyse de polymères et de résines, carbonisation de MOF et de ZIF, carbonisation d'un précurseur dans un gabarit (à cumuler avec templating), dopage par co-pyrolyse (urée, mélamine). Exclus ou à cumuler : la carbonisation hydrothermale relève de hydrothermal ; l'activation par KOH, ZnCl2, H3PO4, CO2 ou vapeur relève de chemical_activation (souvent cumulée) ; la décomposition d'un précurseur métallique en oxyde sous air relève de thermal_treatment ou thermal_decomposition ; un recuit de graphitisation au-delà de 2000 °C reste ici (température de pic). Les réglages communs de four sont dans thermal_treatment.

**Étapes habituelles** : `wash`, puis `dry`, puis `grind`, puis `sieve`, puis `impregnate`, puis `pyrolyze`, puis `cool`, puis `etch`.

## Paramètres

### Essentiels (6)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Précurseur : espèce et partie de la biomasse, polymère et masse molaire, MOF (identité, lot)**<br/>`precursor_identity` |  | pyrolyze | La teneur en lignine, cellulose et hémicellulose d'une biomasse fixe le rendement en charbon et sa structure ; Weber et Quicker montrent que les propriétés du biochar dépendent d'abord de la matière première, puis de la température. Pour un MOF, le métal et le ligand fixent la teneur en azote et le devenir du métal (Zn s'évapore, Co ou Fe restent en particules). Les articles nomment la plante sans la partie utilisée, ou le MOF sans renvoyer à sa voie de synthèse. | R2, R1 |
| **Température de pic de la carbonisation**<br/>`temperature` | °C | pyrolyze | C'est le paramètre de premier ordre : en montant de 400 à 900 °C, le rendement baisse, la teneur en carbone fixe, l'aromaticité et la conductivité augmentent, les groupes oxygénés et azotés disparaissent progressivement (N pyridinique et graphitique selon la température). Franklin distingue carbones graphitables et non graphitables selon leur évolution au-delà de 1000 °C. Pour les ZIF au zinc, le métal s'évapore au-dessus d'environ 900 °C, ce qui ouvre la porosité. La température doit être la consigne au palier et, si possible, la température mesurée. | R2, R3, R1 |
| **Vitesse de montée**<br/>`heating_rate` | °C/min | pyrolyze | Une montée lente laisse aux vapeurs le temps de réagir avec le solide (réactions secondaires) et augmente le rendement en charbon ; une montée rapide favorise les goudrons et les gaz. Antal et Grønli en font un des leviers majeurs de la production de charbon. Pour les MOF, elle influe sur l'effondrement ou la conservation de la morphologie. Elle manquait dans les cinq étapes `pyrolyze` de l'audit v2. | R1, R2 |
| **Durée de palier à la température de pic**<br/>`duration` | h | pyrolyze | À température donnée, la carbonisation continue pendant le palier (départ de H et O, condensation aromatique) ; les durées vont de quelques minutes à plusieurs heures. Pour les MOF, la durée règle la quantité de métal évaporée ou agrégée en particules. | R2, R1 |
| **Atmosphère (N2, Ar, NH3, CO2, vide, air limité) et pureté du gaz**<br/>`atmosphere` |  | pyrolyze | L'azote et l'argon sont considérés comme inertes, mais des traces d'oxygène ou d'eau brûlent partiellement le carbone à haute température et ouvrent une porosité non voulue ; NH3 dope en azote et attaque le carbone ; CO2 active. L'audit v2 a trouvé l'atmosphère omise dans les cinq étapes `pyrolyze` décrites, alors qu'elle change la nature du produit. | R1, R2 |
| **Post-traitement acide (HCl, H2SO4, HF) : acide, concentration, durée, température**<br/>`molar_concentration` | mol/L | etch | Le lavage acide retire les cendres d'une biomasse ou les nanoparticules métalliques non protégées d'un carbone issu de MOF ; il libère de la porosité, change la teneur en métal (donc les sites actifs) et oxyde partiellement la surface. HF est nécessaire pour retirer la silice des cendres. L'acide, sa concentration et la durée conditionnent la composition finale et sont souvent résumés par « acid washed ». | R2 |

### Recommandés (9)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Composition du précurseur (humidité, cendres, analyse élémentaire ou immédiate)**<br/>`precursor_composition` | % massique | dry | Les minéraux de la biomasse (K, Ca, Si) catalysent la pyrolyse, modifient le rendement et restent dans le carbone sous forme de cendres qui faussent la surface massique ; l'humidité consomme de la chaleur et change le rendement apparent. Antal et Grønli comme Weber et Quicker considèrent la teneur en cendres comme une donnée de base, rarement fournie dans les articles de matériaux. | R1, R2 |
| **Prétraitement mécanique : taille de particule ou maille de tamisage du précurseur**<br/>`dimension` | µm | sieve | La taille des particules règle les transferts de chaleur et la durée de séjour des vapeurs dans le grain : de grosses particules favorisent les réactions secondaires des goudrons et augmentent le rendement en charbon. Le broyage et la maille sont souvent cités, la distribution réelle rarement. | R1 |
| **Débit du gaz de balayage**<br/>`gas_flow` | mL/min | pyrolyze | Le débit fixe le temps de séjour des vapeurs au contact du solide : un balayage fort réduit les réactions secondaires et le rendement en charbon ; un débit trop faible laisse entrer de l'air par rétrodiffusion. Antal et Grønli relient pression et temps de séjour des vapeurs au rendement. Le débit doit être donné avec le diamètre du tube pour être transposable. | R1 |
| **Pression dans le réacteur (atmosphérique, sous pression, vide)**<br/>`pressure` | kPa | pyrolyze | Une pression élevée retient les vapeurs dans le solide et augmente le rendement en charbon, un vide les évacue et le diminue ; Antal et Grønli décrivent cet effet pour la production de charbon de bois. Implicitement atmosphérique dans presque tous les articles. | R1 |
| **Masse de précurseur, contenant (nacelle, creuset couvert) et hauteur du lit**<br/>`mass` | g | pyrolyze | Nair et al. montrent, en pyrolyse analytique de biomasse, que la masse d'échantillon change le mécanisme et la structure du carbone obtenu (microporosité notamment) jusqu'à une masse seuil au-delà de laquelle l'effet devient faible. Un creuset couvert crée une atmosphère auto-générée différente d'une nacelle balayée. Paramètre souvent omis, important pour transposer une recette. | R4, R1 |
| **Réacteur ou four (tubulaire à balayage, moufle avec creuset couvert, four rotatif, thermobalance)**<br/>`reactor_type` |  | pyrolyze | Un four à moufle sans balayage, un tube balayé et une thermobalance n'imposent ni le même transfert de chaleur ni la même évacuation des vapeurs, d'où des rendements et des structures différents pour une même consigne. Le type de four est le contexte nécessaire pour interpréter la température et le débit. | R1, R4 |
| **Refroidissement (sous gaz inerte jusqu'à quelle température)**<br/>`cooling` |  | cool | Un carbone chaud exposé à l'air s'oxyde ou s'enflamme ; les carbones contenant des métaux réduits peuvent être pyrophoriques. Refroidir sous inerte jusqu'à l'ambiante préserve la chimie de surface mesurée ensuite. Rarement précisé au-delà de « naturally cooled ». | R1 |
| **Agent de dopage co-pyrolysé (urée, mélamine, thiourée, acide borique) et rapport au précurseur**<br/>`dopant_ratio` | g/g | impregnate | La quantité d'agent azoté ou soufré fixe la teneur en hétéroatomes et leur forme (pyridinique, pyrrolique, graphitique) à une température donnée ; elle modifie aussi le rendement et la porosité. Le rapport massique et le mode de mélange (broyage, imprégnation) doivent être donnés. | R2 |
| **Lavage final jusqu'à neutralité (solvant, critère de fin)**<br/>`wash_solvent` |  | wash | Un acide résiduel ou des sels piégés ajoutent de la masse inerte et des espèces électrochimiquement actives ; le critère (pH du filtrat neutre, absence de chlorure) garantit un état reproductible. Souvent réduit à « washed with water until neutral ». | R2 |

## Résultats à relever sur le produit

- Rendement en carbone (masse de charbon / masse de précurseur sec) `yield` (%)

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Revue de référence sur la carbonisation de la biomasse : effet de la température, de la vitesse de chauffe, de la pression, du temps de séjour des vapeurs, des minéraux et de la taille des particules sur le rendement et les propriétés du charbon ; définition du rendement en carbone fixe.
- **R2** : Revue des propriétés des biochars en fonction de la matière première et des conditions de pyrolyse (température, durée, procédé) : composition, cendres, structure, porosité. Volume et pages non relevés.
- **R3** : Article fondateur qui distingue carbones graphitables et non graphitables d'après leur évolution structurale entre 1000 et 3000 °C ; justifie la dépendance de la structure au précurseur et à la température.
- **R4** : Montre que la masse d'échantillon pyrolysée change le mécanisme de pyrolyse, la chaleur de réaction et la structure du carbone (microporosité), avec une masse seuil au-delà de laquelle l'effet devient faible. Liste complète des auteurs non relevée.

</details>
