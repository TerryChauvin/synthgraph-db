<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/polymerization.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/polymerization.md">Español</a></p>

# Polymérisation en solution (oxydante in situ, radicalaire, par condensation)

`polymerization` · [Retour aux grilles de méthode](README.md)

> Des monomères en solution réagissent pour former un polymère (polyaniline, polypyrrole, réseaux organiques).

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 10 recommandés |
| **Sources** | 4, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | J. Stejskal, R. G. Gilbert, Polyaniline. Preparation of a conducting polymer (IUPAC Technical Report), Pure and Applied Chemistry 74(5), 857–867, 2002. | recommandation | [DOI](https://doi.org/10.1351/pac200274050857) | pas encore |
| R2 | I. Sapurina, J. Stejskal, The mechanism of the oxidative polymerization of aniline and the formation of supramolecular polyaniline structures, Polymer International 57, 1295–1325, 2008. | revue | [DOI](https://doi.org/10.1002/pi.2476) | pas encore |
| R3 | G. Odian, Principles of Polymerization, 4e édition, John Wiley & Sons, Hoboken (NJ), 2004. | livre de référence | [DOI](https://doi.org/10.1002/047147875X) | pas encore |
| R4 | J. Stejskal, M. Trchová, Conducting polypyrrole nanotubes: a review, Chemical Papers, 2018. | revue | [DOI](https://doi.org/10.1007/s11696-018-0394-x) | pas encore |

## Explication

Formation d'un polymère ou d'un réseau organique à partir de monomères en solution ou en dispersion, à pression ambiante : polymérisation oxydante des polymères conducteurs (aniline, pyrrole, EDOT) par un oxydant (persulfate d'ammonium, FeCl3) en milieu acide, polymérisation radicalaire amorcée (acrylamide, acrylates, styrène) ou polymérisation par condensation. Pour les polymères conducteurs, l'acidité, le rapport oxydant/monomère et la température fixent la structure de chaîne, le dopage et la conductivité ; la polymérisation in situ en présence d'un support (oxyde, carbone, oxyde de graphène) donne des composites où le polymère enrobe le support. Domaine usuel : 0 à 80 °C.

**Ce que la grille couvre.** Inclus : polymérisation oxydante chimique en solution ou in situ sur un support (polyaniline, polypyrrole, PEDOT), polymérisation radicalaire en solution ou en émulsion de réseaux et d'hydrogels, polycondensation en solution. Exclus : électropolymérisation sur électrode (electrochemical_synthesis), polymères de coordination et MOF (réseaux métal-ligand, rangés sous solvothermal, room_temperature_solution ou self_assembly selon le chauffage ; à trancher par l'utilisateur), réseaux covalents organiques cristallins en autoclave (solvothermal), carbonisation d'un polymère (pyrolysis_carbonization), mise en forme d'un polymère déjà fait (solution_film_deposition, electrospinning), greffage de chaînes sur une surface (post_synthetic_modification).

**Étapes habituelles** : `dissolve`, puis `disperse`, puis `degas`, puis `add`, puis `polymerize`, puis `stir`, puis `filter`, puis `wash`, puis `dry`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Monomère (nature, forme : base ou sel, par exemple aniline ou chlorhydrate d'aniline)**<br/>`monomer` |  | dissolve | La nature du monomère fixe le polymère, mais sa forme compte aussi : le protocole de référence de l'IUPAC part du chlorhydrate d'aniline, pas de l'aniline, ce qui fixe l'acidité initiale. Les substituants (aniline méthylée, pyrrole substitué) changent le potentiel d'oxydation et la conductivité. Le monomère est toujours donné, sa forme pas toujours. | R1, R3 |
| **Concentration du monomère**<br/>`molar_concentration` | mol/L | dissolve | La concentration du monomère fixe la vitesse de polymérisation, la masse molaire et la morphologie : en polymérisation oxydante, une solution diluée favorise des nanofibres ou nanotubes, une solution concentrée des agrégats globulaires ; le protocole IUPAC utilise 0,2 mol/L de chlorhydrate d'aniline. En polymérisation radicalaire, elle commande aussi l'exotherme. | R1, R2, R3 |
| **Solvant ou milieu (eau, solution acide, mélange, émulsion)**<br/>`solvent` |  | dissolve | Le milieu fixe la solubilité du monomère et du polymère (précipitation du polymère pendant la croissance), la vitesse de transfert de chaîne en radicalaire et, pour les polymères conducteurs, l'acidité. Un système biphasique (interfacial) ou une émulsion donne d'autres morphologies qu'une solution homogène. | R3, R2 |
| **Acide dopant ou milieu acide (HCl, H2SO4, acide camphosulfonique ; concentration)**<br/>`dopant_acid` | mol/L | dissolve | Pour la polyaniline, l'acidité du milieu décide du mécanisme : en milieu fortement acide se forme la polyaniline conductrice para-couplée, en milieu peu acide ou neutre des oligomères ramifiés et non conducteurs ; l'acide fournit aussi le contre-ion dopant qui fixe la conductivité et la processabilité. Le rapport IUPAC a étudié l'effet d'une acidité plus forte sur la conductivité. | R1, R2 |
| **Oxydant ou amorceur (persulfate d'ammonium, FeCl3, AIBN, persulfate de potassium) et sa forme**<br/>`initiator_or_oxidant` |  | add | L'oxydant fixe le potentiel du milieu et donc le degré d'oxydation du polymère : le persulfate d'ammonium est la référence pour la polyaniline, FeCl3 pour le polypyrrole, avec des conductivités et morphologies différentes ; en radicalaire, l'amorceur et sa température de décomposition fixent la vitesse d'amorçage. Les sous-produits (sulfate, Fe²⁺) restent dans le produit s'il est mal lavé. | R1, R3, R4 |
| **Rapport molaire oxydant (ou amorceur) / monomère**<br/>`molar_ratio_oxidant_monomer` | mol/mol | add | La stœchiométrie de l'oxydation demande environ 1,25 persulfate par aniline (rapport du protocole IUPAC) et environ 2,3 FeCl3 par pyrrole ; un défaut laisse du monomère et des oligomères, un excès suroxyde le polymère (pernigraniline) et fait chuter la conductivité. En radicalaire, le rapport amorceur/monomère fixe la masse molaire. Il se calcule si les deux quantités sont données. | R1, R2, R4 |
| **Polymérisation in situ : support (nature) et rapport massique support / monomère**<br/>`mass_ratio_support_monomer` | g/g | disperse | Dans un composite préparé par polymérisation in situ, le rapport support/monomère fixe la teneur en polymère, l'épaisseur de l'enrobage et la part de polymère libre formée hors du support ; la surface du support sert de site de nucléation du polymère. Sans objet pour un polymère seul. | R2, R4 |
| **Température de polymérisation**<br/>`temperature` | °C | polymerize | Une polymérisation oxydante à 0–5 °C donne des chaînes plus longues, moins de défauts et souvent une conductivité plus élevée qu'à l'ambiante ; le rapport IUPAC a étudié cet effet. La réaction est exothermique : la température du milieu monte si elle n'est pas régulée. En radicalaire, la température fixe la décomposition de l'amorceur. | R1, R3 |
| **Durée de polymérisation**<br/>`duration` | h | polymerize | La polymérisation oxydante de l'aniline est quasi complète en une à quelques heures à l'ambiante, plus lente à 0 °C ; les protocoles laissent souvent la nuit, ce qui peut suroxyder ou dégrader le polymère au contact d'un excès d'oxydant. La durée est en général donnée. | R1, R2 |
| **Lavages (acide dilué, eau, acétone, éthanol ; nombre)**<br/>`wash_solvent` |  | wash | Le lavage à l'acide dilué retire l'oxydant et ses sous-produits tout en gardant la polyaniline dopée ; un lavage à l'eau seule ou à une base la dédope partiellement et fait chuter la conductivité ; l'acétone ou l'éthanol retirent les oligomères. Le choix du solvant change donc le produit, pas seulement sa pureté. | R1, R2 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Purification et conservation du monomère (distillation, stockage au froid et à l'abri de la lumière)**<br/>`monomer_purification` |  | dissolve | L'aniline et le pyrrole s'oxydent à l'air et à la lumière en oligomères colorés qui servent de germes et modifient la cinétique et la morphologie ; les inhibiteurs ajoutés aux monomères vinyliques retardent l'amorçage radicalaire. Une distillation récente ou un passage sur colonne est souvent mentionné, parfois omis. | R2, R3 |
| **Dispersion du support avant polymérisation (durée, ultrasons)**<br/>`duration` | min | disperse | Un support mal dispersé (agrégats de nanotubes ou de feuillets) n'est enrobé qu'en surface des agrégats ; la durée et le mode de dispersion (ultrasons, agitation) conditionnent l'homogénéité du composite. Souvent donnée sans puissance de sonication. | R2 |
| **Gabarit doux ou additif (tensioactif, colorant comme l'orange de méthyle, polymère stabilisant)**<br/>`growth_modifier` |  | dissolve | Un tensioactif, un polymère stabilisant ou un colorant organise la croissance : l'orange de méthyle guide la formation de nanotubes de polypyrrole de conductivité élevée, des stabilisants donnent des dispersions colloïdales. Essentiel quand présent, avec sa concentration. | R4, R2 |
| **Agent de réticulation (nature, proportion)**<br/>`crosslinker` | mol % | add | Pour un réseau ou un hydrogel radicalaire, la proportion de réticulant (par exemple N,N'-méthylènebisacrylamide) fixe la densité de réticulation, le gonflement et les propriétés mécaniques. Sans objet pour les polymères conducteurs linéaires ; essentiel pour les réseaux. | R3 |
| **Ordre d'ajout (oxydant dans le monomère, ou inverse) et pré-adsorption du monomère sur le support**<br/>`addition_order` |  | add | En polymérisation in situ, laisser le monomère s'adsorber sur le support avant d'ajouter l'oxydant favorise l'enrobage plutôt que la formation de particules libres ; ajouter le monomère à l'oxydant change le potentiel initial et la nucléation. Souvent implicite. | R2 |
| **Mode d'ajout de l'oxydant (en une fois, goutte à goutte, débit)**<br/>`addition_mode` |  | add | Un ajout en une fois produit une nucléation homogène simultanée, un ajout goutte à goutte une croissance prolongée sur les premiers germes, avec des morphologies (fibres, granules) et des masses molaires différentes. Le mode est souvent donné sans débit. | R2 |
| **Agitation (agité ou statique)**<br/>`stirring_speed` | rpm | polymerize | Une polymérisation statique et une polymérisation sous agitation ne donnent pas la même morphologie : l'agitation favorise des agrégats granulaires, l'absence d'agitation des nanostructures unidimensionnelles et des films sur les parois. Il faut au moins savoir si le milieu était agité. | R2 |
| **Atmosphère (air, N2, Ar ; dégazage du milieu)**<br/>`atmosphere` |  | degas | L'oxygène inhibe la polymérisation radicalaire (piégeage des radicaux) : un dégazage est alors essentiel ; pour la polymérisation oxydante, l'air a peu d'effet mais peut participer à la suroxydation. Souvent omis quand l'auteur travaille à l'air. | R3 |
| **Dédopage ou redopage (ammoniaque, autre acide ; concentration, durée)**<br/>`post_doping_treatment` |  | wash | Le traitement à l'ammoniaque convertit le sel d'émeraldine conducteur en base d'émeraldine isolante ; un redopage par un autre acide change le contre-ion, la conductivité et la solubilité. Quand il est fait, c'est une étape de la voie avec ses propres conditions. | R1 |
| **Température de séchage (et mode : vide, air, lyophilisation)**<br/>`temperature` | °C | dry | Les polymères conducteurs perdent une partie de leur dopant et de leur conductivité quand ils sont séchés à chaud, et la conductivité dérive ensuite au stockage, ce que le rapport IUPAC a suivi ; un séchage sous vide à température modérée limite ces effets. Mode et température sont à relever ensemble. | R1 |

## Résultats à relever sur le produit

- Rendement (masse de polymère par masse de monomère) `yield` (%)

<details>
<summary>Ce que chaque source apporte (4)</summary>

- **R1** : Rapport technique IUPAC : protocole standard (chlorhydrate d'aniline et persulfate d'ammonium dans l'eau à l'ambiante, rendement supérieur à 90 %) reproduit par plusieurs laboratoires ; effets de la température, de l'acidité et du stockage sur la conductivité. Référence de fond pour les polymères conducteurs.
- **R2** : Revue du mécanisme de polymérisation oxydante de l'aniline selon l'acidité et de la formation des morphologies (précipités, colloïdes, films, nanotubes) ; source pour l'acidité, la concentration, l'agitation et la polymérisation in situ.
- **R3** : Manuel de référence de la synthèse des polymères (radicalaire, condensation, amorçage, inhibition par l'oxygène, réticulation) ; source pour les voies non conductrices. DOI relevé sur les notices de bibliothèque.
- **R4** : Revue de la polymérisation oxydante du pyrrole en nanotubes guidée par un colorant (orange de méthyle) ; source pour l'oxydant, les gabarits doux et la morphologie du polypyrrole.

</details>
