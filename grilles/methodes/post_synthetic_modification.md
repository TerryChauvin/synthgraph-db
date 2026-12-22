<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/post_synthetic_modification.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/post_synthetic_modification.md">Español</a></p>

# Modification postsynthèse (MOF, zéolithes, silices, surfaces : greffage, fonctionnalisation, échange de ligand ou de métal)

`post_synthetic_modification` · [Retour aux grilles de méthode](README.md)

> La chimie d'un matériau poreux (MOF, silice) est modifiée après sa synthèse, sans casser sa charpente.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 10 essentiels, 6 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Cohen S. M., Postsynthetic methods for the functionalization of metal-organic frameworks, Chemical Reviews 112(2), 970-1000, 2012. | revue | [DOI](https://doi.org/10.1021/cr200179u) | pas encore |
| R2 | Tanabe K. K., Cohen S. M., Postsynthetic modification of metal-organic frameworks - a progress report, Chemical Society Reviews 40, 498-519, 2011. | revue | [DOI](https://doi.org/10.1039/C0CS00031K) | pas encore |
| R3 | Kim M., Cahill J. F., Fei H., Prather K. A., Cohen S. M., Postsynthetic ligand and cation exchange in robust metal-organic frameworks, Journal of the American Chemical Society 134(43), 18082-18088, 2012. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ja3079219) | pas encore |
| R4 | Kim M., Cahill J. F., Su Y., Prather K. A., Cohen S. M., Postsynthetic ligand exchange as a route to functionalization of 'inert' metal-organic frameworks, Chemical Science 3(1), 126-130, 2012. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1039/c1sc00394a) | pas encore |
| R5 | Fei H., Cahill J. F., Prather K. A., Cohen S. M., Tandem postsynthetic metal ion and ligand exchange in zeolitic imidazolate frameworks, Inorganic Chemistry 52(7), 4011-4016, 2013. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/ic400048g) | pas encore |
| R6 | Brozek C. K., Dincă M., Cation exchange at the secondary building units of metal-organic frameworks, Chemical Society Reviews, 2014. | revue | sans lien | pas encore |
| R7 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | pas encore |

## Explication

Un matériau déjà synthétisé et en général activé est mis en réaction, le plus souvent en suspension dans un solvant, avec un réactif qui modifie sa chimie tout en conservant sa charpente : réaction covalente sur un groupe du ligand (amine d'un MOF avec un anhydride ou un isocyanate), coordination d'une molécule sur un site métallique ouvert, échange de ligands ou de cations des nœuds (MOF, ZIF), greffage d'organosilanes sur une silice, désalumination ou désilication d'une zéolithe. L'avancement, la conservation de la cristallinité et de la porosité, et l'élimination des réactifs non consommés définissent le produit. Pour les MOF, cette voie donne accès à des matériaux qu'on ne sait pas préparer directement (UiO-66 au titane, ZIF au manganèse).

**Ce que la grille couvre.** Inclus : PSM covalente et dative des MOF et COF, échange de ligands postsynthèse (y compris en solvant, SALE), échange de métal aux nœuds, fonctionnalisation des nœuds en solution, greffage de silanes ou d'amines sur silices et oxydes, échange de ligands de surface de nanoparticules, désalumination et désilication des zéolithes par acide, base ou vapeur, dopage postsynthèse par voie liquide. Exclus : l'échange des cations compensateurs d'une zéolithe ou d'une argile (ion_exchange) ; l'imprégnation d'une phase active sur un support (impregnation) ; le dépôt ALD dans un MOF (atomic_layer_deposition) ; les traitements purement thermiques (thermal_treatment) ou par plasma (plasma_synthesis) ; la carbonisation d'un MOF (pyrolysis_carbonization). L'activation d'un MOF sans modification chimique relève d'une étape activate de la voie de synthèse.

**Étapes habituelles** : `activate`, puis `disperse`, puis `functionalize`, puis `ion_exchange_step`, puis `react`, puis `filter`, puis `centrifuge`, puis `wash`, puis `dry`, puis `collect`.

## Paramètres

### Essentiels (10)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Matériau parent : identité, lot, taille des cristaux, défauts, état (solvaté ou activé)**<br/>`parent_material` |  | functionalize | L'avancement d'une PSM dépend de l'accès du réactif à l'intérieur des cristaux (taille des cristaux et des fenêtres) et de la densité de groupes réactifs ou de défauts (ligands manquants d'UiO-66) ; une même recette appliquée à des cristaux de 100 nm ou de 10 µm donne une modification homogène ou limitée à la surface. Le lot parent doit être caractérisé avant modification pour qu'on puisse attribuer les changements à la PSM. | R1, R2 |
| **Préparation du parent avant modification : échange de solvant, activation thermique ou sous vide**<br/>`parent_activation` |  | activate | L'échange du solvant de synthèse (DMF) par un solvant volatil puis l'activation libèrent les pores et, pour la PSM dative, les sites métalliques ouverts ; un parent encore rempli de DMF ou d'eau coordonnée réagit peu ou mal. Les conditions d'activation (température, vide, durée) doivent être compatibles avec la stabilité de la charpente. | R1, R2 |
| **Réactif de modification : nature (anhydride, isocyanate, silane, nouveau ligand, sel métallique, acide ou base), pureté, additifs (base, catalyseur de couplage)**<br/>`modifying_reagent` |  | functionalize | Le réactif définit la nouvelle fonction et la réaction mise en jeu ; sa taille doit être compatible avec les fenêtres du parent, sans quoi seule la surface est modifiée. Les additifs (triéthylamine, agents de couplage) peuvent attaquer la charpente. Pour la désalumination ou la désilication, l'acide ou la base et leur concentration fixent l'ampleur de l'extraction. | R1, R2, R7 |
| **Quantité de réactif par site réactif (équivalents par groupe fonctionnel, par ligand ou par métal)**<br/>`molar_ratio` | équivalents | functionalize | L'avancement de la PSM covalente et le taux d'échange de ligand ou de métal dépendent de l'excès de réactif par site ; un excès modéré donne une modification partielle et des matériaux mixtes, un grand excès une conversion plus complète. Les articles donnent souvent une masse de réactif sans la rapporter au nombre de sites, ce qui empêche de recalculer. | R1, R3 |
| **Solvant de la modification**<br/>`solvent` |  | functionalize | Le solvant conditionne la stabilité de la charpente pendant la réaction, la solubilité du réactif et, pour l'échange de ligand dans UiO-66, l'existence même de l'échange : il a été montré qu'il dépend du solvant. Pour le greffage de silanes, un solvant anhydre (toluène sec) évite la polycondensation en phase liquide ; dans l'eau, le silane forme des multicouches. Le solvant de l'échange de métal aux nœuds fixe aussi la solvatation des cations. | R4, R6, R1 |
| **Température de la modification**<br/>`temperature` | °C | functionalize | La température accélère la réaction et la diffusion, mais peut dégrader la charpente ou provoquer une dissolution-recristallisation au lieu d'un échange ; l'échange de ligand ou de métal dans des MOF dits inertes se fait souvent à température modérée, de l'ambiante à moins de 100 °C, et la cinétique d'inertie des ions (Cr(III)) peut l'empêcher. Elle est absente de toutes les étapes de fonctionnalisation des extractions v2. | R3, R5, R1 |
| **Durée de la modification**<br/>`duration` | h | functionalize | L'avancement croît avec la durée jusqu'à un plateau fixé par l'accessibilité des sites ; l'échange de ligand ou de métal peut demander des jours. Une durée trop longue dans un solvant agressif amorce la dégradation. La durée permet de comparer des taux de conversion publiés. | R3, R5 |
| **Sel métallique de l'échange aux nœuds (nature, contre-ion, concentration)**<br/>`metal_salt` | mol/L | ion_exchange_step | Dans l'échange de métal aux unités de construction secondaires d'un MOF, la nature du sel, la concentration et le solvant fixent la thermodynamique et le taux d'échange ; certains ions inertes ne s'échangent pas, d'autres changent de degré d'oxydation. Cet échange permet d'introduire des métaux inaccessibles en synthèse directe, comme Ti(IV) dans UiO-66 ou Mn(II) dans les ZIF. | R6, R3, R5 |
| **Lavage après modification (solvants, nombre de lavages, extraction Soxhlet)**<br/>`wash_solvent` |  | wash | Le réactif non consommé, les ligands déplacés et les sous-produits restent dans les pores s'ils ne sont pas extraits ; ils faussent le taux de conversion mesuré, la surface spécifique et les performances. Le nombre de lavages et le solvant doivent être donnés, et un contrôle (RMN après digestion, absence du réactif) est souhaitable. | R1, R2 |
| **Température d'activation après modification**<br/>`temperature` | °C | activate | Les groupes greffés sont souvent moins stables thermiquement que la charpente ; la température d'activation finale doit retirer le solvant sans décomposer la fonction introduite ni effondrer la porosité. Elle conditionne la surface spécifique et la capacité d'adsorption mesurées. | R2, R1 |

### Recommandés (6)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Concentration du réactif dans la solution de modification**<br/>`molar_concentration` | mol/L | functionalize | La concentration fixe la vitesse de réaction et la force motrice de diffusion dans les pores ; pour l'échange de ligand, une solution concentrée du nouveau ligand déplace l'équilibre. Pour les traitements acides ou basiques de zéolithes, la concentration fixe la quantité d'aluminium ou de silicium extraite de la charpente. | R4, R7 |
| **Rapport volume de solution / masse de solide**<br/>`liquid_solid_ratio` | mL/g | functionalize | Le rapport liquide/solide, avec la concentration, fixe le nombre d'équivalents réellement disponibles et la quantité de matière extraite dans les traitements acides ou basiques de zéolithes ; il est nécessaire pour transposer l'échelle. | R7 |
| **Atmosphère de la modification (air, gaz inerte, conditions anhydres)**<br/>`atmosphere` |  | functionalize | Les réactifs sensibles à l'eau (anhydrides, isocyanates, chlorosilanes, organométalliques) et les métaux introduits à bas degré d'oxydation exigent des conditions anhydres ou inertes ; sinon le réactif s'hydrolyse avant de réagir avec le solide. Elle est rarement précisée. | R1 |
| **Agitation pendant la modification (statique, agitation magnétique, rotation) et vitesse**<br/>`stirring_speed` | rpm | functionalize | L'agitation magnétique broie les cristaux et peut réduire leur taille ou leur cristallinité ; de nombreux protocoles de PSM des MOF se font en statique. L'échange peut aussi se faire entre deux solides mis en contact, sans solution de ligand libre. Le mode de contact doit être donné. | R3 |
| **Nombre de cycles de modification avec solution fraîche**<br/>`repetitions` | cycles | functionalize | Pour l'échange de ligand ou de métal et pour certaines fonctionnalisations, renouveler la solution déplace l'équilibre et augmente le taux de modification ; plusieurs échanges successifs (métal puis ligand) permettent de modifier les deux constituants d'un ZIF. | R5 |
| **Conditions d'activation après modification (vide, flux de gaz, durée)**<br/>`atmosphere` |  | activate | L'activation sous vide dynamique ou sous flux de gaz, et sa durée, fixent la quantité de solvant restant ; une activation incomplète sous-estime la surface et la capacité. À donner avec la température. | R2 |

## Résultats à relever sur le produit

- Taux de modification mesuré (fraction de ligands convertis ou échangés, rapport des métaux) et méthode `conversion_degree` (%)

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Revue de fond des méthodes postsynthèse sur les MOF : modifications covalentes, datives, échanges, conditions de réaction et caractérisation de l'avancement.
- **R2** : Revue tutorielle de la PSM des MOF : définition (modification hétérogène du réseau), effets sur l'adsorption de gaz, la catalyse, la bioactivité et la robustesse.
- **R3** : Montre l'échange de ligand et de métal dans des MOF dits inertes (MIL-53, MIL-68, ZIF, UiO-66, dont l'analogue Ti(IV)), entre solides en contact, l'absence d'échange avec MIL-101(Cr) attribuée à l'inertie de Cr(III), et des expériences écartant la dissolution-recristallisation.
- **R4** : Montre que l'échange de ligands dans UiO-66 dépend du solvant et permet d'obtenir des MOF fonctionnalisés difficiles à préparer par voie solvothermale.
- **R5** : Échange de Mn(II) dans ZIF-71 et ZIF-8 à température ambiante, puis échange successif du métal et du ligand ; caractérisation de la composition par EDX, spectrométrie de masse par particule, XRF et surface BET.
- **R6** : Revue de l'échange de cations aux nœuds des MOF (thermodynamique, rôle du solvant, changements d'état d'oxydation). Référence relevée dans une liste OSTI ; DOI et pages non affichés.
- **R7** : Recense les modifications postsynthèse des zéolithes (désilication, fonctionnalisation de surface, traitement à la vapeur, calcination, échange d'ions) ; référence de fond pour la partie zéolithes, sans protocole détaillé de désilication.

</details>
