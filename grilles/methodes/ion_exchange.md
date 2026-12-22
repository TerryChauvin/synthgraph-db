<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/ion_exchange.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/ion_exchange.md">Español</a></p>

# Échange d'ions (zéolithes, argiles, solides lamellaires, nanocristaux ; en solution ou à l'état solide)

`ion_exchange` · [Retour aux grilles de méthode](README.md)

> Les ions mobiles d'un solide (zéolithe, argile, nanocristal) sont remplacés par d'autres.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 15 essentiels, 7 recommandés |
| **Sources** | 5, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Townsend R. P., Coker E. N., chapitre sur l'échange d'ions dans les zéolithes, dans van Bekkum H., Flanigen E. M., Jacobs P. A., Jansen J. C. (éd.), Introduction to Zeolite Science and Practice, Studies in Surface Science and Catalysis 137, 467-524, Elsevier, 2001. | livre de référence | sans lien | pas encore |
| R2 | Karge H. G., Solid-state ion exchange in zeolites, dans Handbook of Heterogeneous Catalysis, Wiley-VCH, 2008. | livre de référence | [DOI](https://doi.org/10.1002/9783527610044.hetcat0023) | pas encore |
| R3 | Pérez-Botella E., et al., Rey F., Zeolites in adsorption processes: state of the art and future prospects, Chemical Reviews 122, 2022. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.2c00140) | pas encore |
| R4 | Son D. H., Hughes S. M., Yin Y., Alivisatos A. P., Cation exchange reactions in ionic nanocrystals, Science 306(5698), 1009-1012, 2004. | article fondateur | [DOI](https://doi.org/10.1126/science.1103755) | pas encore |
| R5 | Beberwyck B. J., Surendranath Y., Alivisatos A. P., Cation exchange: a versatile tool for nanomaterials synthesis, Journal of Physical Chemistry C 117(39), 2013. | revue | [DOI](https://doi.org/10.1021/jp405989z) | pas encore |

## Explication

Les ions mobiles d'un solide (cations compensateurs d'une zéolithe ou d'une argile, cations ou anions interfoliaires d'un solide lamellaire, cations du réseau d'un nanocristal ionique) sont remplacés par d'autres ions apportés par une solution ou, à l'état solide, par un sel mélangé et chauffé. La charpente ou le sous-réseau anionique est conservé, ce qui permet de régler la composition (forme H, Na, Cu, Ag, Zn d'une zéolithe ; nanocristaux Cu2-xS ou PbS obtenus à partir de CdS) sans resynthétiser le matériau. Le taux d'échange dépend de l'équilibre (isotherme d'échange, sélectivité), de la cinétique de diffusion dans les pores ou dans le réseau, et du nombre de cycles.

**Ce que la grille couvre.** Inclus : échange en solution aqueuse ou organique dans les zéolithes, les zéotypes, les argiles et les hydroxydes doubles lamellaires ; échange ammonium suivi de calcination pour obtenir la forme protonique ; échange à l'état solide par mélange avec un sel et chauffage ; échange de cations (ou d'anions) dans les nanocristaux colloïdaux, total ou partiel. Exclus : l'imprégnation, où le précurseur reste entièrement sur le support sans lavage (impregnation) ; l'échange de métal ou de ligand dans un MOF, classé dans post_synthetic_modification ; la désalumination ou la désilication par acide, base ou vapeur (post_synthetic_modification) ; l'intercalation suivie d'exfoliation (exfoliation). La synthèse du matériau parent relève de sa propre voie (hydrothermal, hot_injection…).

**Étapes habituelles** : `disperse`, puis `ion_exchange_step`, puis `filter`, puis `centrifuge`, puis `wash`, puis `dry`, puis `grind`, puis `heat`, puis `calcine`, puis `collect`.

## Paramètres

### Essentiels (15)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Matériau parent : type de charpente ou de feuillet, rapport Si/Al, forme cationique de départ, fournisseur ou voie de synthèse**<br/>`parent_material` |  | ion_exchange_step | La capacité d'échange d'une zéolithe est fixée par sa teneur en aluminium (un site par Al de charpente) : une zéolithe à faible rapport Si/Al échange davantage ; la taille des fenêtres limite les cations qui peuvent entrer. La forme de départ (Na, NH4, H) change la sélectivité et l'équilibre. Pour un nanocristal, la composition, la taille et la forme fixent la cinétique et la conservation de la morphologie. | R1, R3, R4 |
| **Sel apportant l'ion entrant (nitrate, chlorure, acétate, sulfate, NH4NO3) et sa pureté**<br/>`exchange_salt` |  | ion_exchange_step | Le contre-ion du sel change le pH de la solution, la formation de complexes et donc l'espèce réellement échangée (Cu2+ ou [Cu(OH)]+ selon l'acétate ou le nitrate) ; les chlorures résiduels peuvent rester dans le solide. Pour l'échange à l'état solide, la fusion ou la décomposition du sel conditionne la diffusion vers les sites. | R2, R3 |
| **Concentration de la solution d'échange**<br/>`molar_concentration` | mol/L | ion_exchange_step | L'isotherme d'échange relie la fraction échangée dans le solide à la fraction de l'ion entrant en solution ; pour les échanges entre ions de charges différentes, la concentration totale déplace aussi l'équilibre (effet de dilution sur la sélectivité). Des solutions diluées (0,01 à 0,1 mol/L) sont utilisées pour les métaux de transition afin de limiter l'hydrolyse, des solutions concentrées (1 mol/L) pour l'ammonium. | R1, R3 |
| **Rapport volume de solution / masse de solide**<br/>`liquid_solid_ratio` | mL/g | ion_exchange_step | Avec la concentration, ce rapport fixe le nombre d'équivalents de l'ion entrant par site d'échange, donc le taux d'échange atteint à l'équilibre ; un faible rapport avec une solution concentrée et un grand rapport avec une solution diluée ne sont pas équivalents. Il permet de recalculer l'excès d'ions, qui est rarement donné directement. | R1 |
| **Température de l'échange**<br/>`temperature` | °C | ion_exchange_step | La température accélère la diffusion des cations hydratés dans les pores étroits et peut faciliter le départ de leur sphère d'hydratation pour atteindre les sites des petites cages ; elle modifie aussi l'équilibre d'échange. Des échanges à 60 à 80 °C sont courants pour l'ammonium. Elle n'est citée que dans une étape d'échange sur deux des extractions v2. | R1, R3 |
| **Durée de chaque échange**<br/>`duration` | h | ion_exchange_step | L'échange est limité par la diffusion dans le solide ; la durée doit suffire à approcher l'équilibre, de quelques minutes pour les nanocristaux (beaucoup plus rapides que les solides massifs) à plusieurs heures pour les zéolithes à petits pores. Une durée trop courte donne un échange partiel et hétérogène. | R1, R4 |
| **Nombre de cycles d'échange avec solution fraîche**<br/>`repetitions` | cycles | ion_exchange_step | Un seul contact s'arrête à l'équilibre de l'isotherme ; plusieurs cycles avec solution renouvelée (souvent 2 à 3, avec lavage entre deux) poussent l'échange vers la saturation, en particulier pour retirer les derniers Na+ des sites peu accessibles. Ce nombre est absent des deux étapes d'échange des extractions v2. | R1, R3 |
| **pH de la solution d'échange**<br/>`ph` | sans unité | ion_exchange_step | À pH bas, les protons entrent en compétition avec les cations et peuvent désaluminer la charpente ; à pH élevé, les cations de transition s'hydrolysent et précipitent en hydroxydes à la surface au lieu de s'échanger, ce qui donne des oxydes en surface plutôt que des cations isolés. L'échange lent avec les ions hydronium en solution aqueuse fausse aussi les isothermes mesurées. | R3, R1 |
| **Température de calcination (désammoniation en forme H, activation des cations)**<br/>`temperature` | °C | calcine | La calcination de la forme ammonium libère NH3 et laisse les sites acides protoniques ; trop haute ou en présence de vapeur d'eau, elle désalumine partiellement la charpente et crée de l'aluminium extra-réseau. Pour les zéolithes échangées par des métaux, elle fixe la position et l'état d'oxydation des cations. | R3, R1 |
| **Rapport sel / matériau parent (échange à l'état solide)**<br/>`mass_ratio` | rapport massique ou molaire | grind | Dans l'échange à l'état solide, le sel (chlorure, oxyde) est mélangé intimement au solide sous forme H ou NH4 ; la quantité de sel par site fixe le taux d'échange, qui peut atteindre 100 % en une seule étape alors qu'il est difficile à obtenir en solution. L'excès reste dans le solide s'il n'est pas lavé. | R2 |
| **Température et durée du chauffage de l'échange à l'état solide**<br/>`temperature` | °C | heat | Le chauffage du mélange au-delà de la température de fusion ou de décomposition du sel permet la diffusion des ions vers les sites et le départ de HCl ou de NH3 ; la température, la durée et le balayage gazeux fixent le taux d'échange et la formation d'agrégats d'oxyde à la place de cations isolés. | R2 |
| **Atmosphère de l'échange à l'état solide (vide, gaz inerte, flux)**<br/>`atmosphere` |  | heat | Le balayage ou le vide évacue les produits gazeux (HCl, NH3, H2O) et déplace l'équilibre vers l'échange ; sous air humide, les cations s'hydrolysent et forment des oxydes. L'atmosphère fixe aussi l'état d'oxydation du cation introduit (Cu+ contre Cu2+). | R2 |
| **Solvant de l'échange (eau, méthanol, toluène, mélanges) pour les nanocristaux**<br/>`solvent` |  | ion_exchange_step | Pour les nanocristaux colloïdaux, la solvatation des cations entrant et sortant fixe la thermodynamique de l'échange : le méthanol solvate fortement Cd2+ et rend favorable son remplacement par Ag+ ou Cu+, l'inverse demande un autre solvant ou un ligand. Le solvant doit aussi garder les nanocristaux en dispersion. | R5, R4 |
| **Ligand ou complexant ajouté (phosphines, amines, acides gras) et sa quantité**<br/>`coordinating_agent` | mmol | ion_exchange_step | Un complexant sélectif (la trioctylphosphine pour Cu+, par exemple) lie fortement l'ion sortant ou l'ion entrant et peut inverser le sens favorable de l'échange ; c'est le principal levier pour accéder à des compositions inaccessibles autrement. Les ligands de surface résiduels des nanocristaux influent aussi sur la vitesse. | R5 |
| **Rapport molaire ion entrant / ion sortant du nanocristal**<br/>`molar_ratio` | sans unité | ion_exchange_step | Pour les nanocristaux, la quantité d'ion entrant contrôle l'avancement de la réaction de façon stœchiométrique : un défaut d'ion entrant donne un échange partiel et des hétérostructures (cœur-coquille, segments), un excès un échange complet. Le contrôle stœchiométrique est ce qui permet d'obtenir des nanocristaux dopés ou multicomposants. | R5, R4 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Capacité d'échange du matériau parent (CEC ou capacité théorique)**<br/>`exchange_capacity` | meq/g | ion_exchange_step | La capacité d'échange est la référence pour exprimer un taux d'échange et pour calculer l'excès de cations apporté par la solution ; les écarts entre isothermes publiées pour un même système viennent en grande partie de capacités supposées différentes. Elle est rarement mesurée et souvent prise d'une fiche fournisseur. | R1, R3 |
| **Agitation pendant l'échange**<br/>`stirring_speed` | rpm | ion_exchange_step | L'agitation réduit la résistance au transfert externe et maintient le solide en suspension ; elle compte surtout pour les échanges courts. Elle est souvent seulement qualifiée. | R3 |
| **Lavage après échange (solvant, nombre de lavages, contrôle de l'absence de sel)**<br/>`wash_solvent` |  | wash | Le lavage retire le sel en excès qui, sinon, précipiterait en oxyde au séchage et serait compté à tort comme cation échangé ; un lavage trop prolongé à l'eau peut provoquer un échange inverse partiel par les protons (hydrolyse). Le nombre de lavages et le critère d'arrêt (test aux chlorures, conductivité) doivent être donnés. | R3, R1 |
| **Température de séchage après échange**<br/>`temperature` | °C | dry | Le séchage déshydrate partiellement les cations, qui migrent alors vers d'autres sites ; un séchage à haute température d'un solide mal lavé fait précipiter les sels résiduels. Il accompagne la description du lavage. | R1 |
| **Atmosphère de calcination (air sec, flux, vapeur d'eau)**<br/>`atmosphere` |  | calcine | La vapeur d'eau dégagée par la désammoniation dans un lit épais (conditions de « self-steaming ») désalumine davantage qu'un traitement sous flux d'air sec en couche mince ; l'atmosphère fixe donc l'acidité finale. | R3 |
| **Vitesse de montée de la calcination**<br/>`heating_rate` | °C/min | calcine | Une montée lente évacue l'ammoniac et l'eau progressivement et limite la désalumination locale ; elle est rarement donnée. | R3 |
| **Atmosphère de l'échange en solution organique (gaz inerte, boîte à gants)**<br/>`atmosphere` |  | ion_exchange_step | Les cations entrant de faible degré d'oxydation (Cu+, Sn2+) et les nanocristaux de chalcogénures s'oxydent à l'air ; l'échange se fait souvent sous gaz inerte. Elle n'est pas pertinente pour l'échange aqueux des zéolithes, ce que l'article peut simplement dire. | R5 |

## Résultats à relever sur le produit

- Taux d'échange mesuré (fraction des sites ou des cations remplacés, méthode de dosage) `exchange_degree` (%)

<details>
<summary>Ce que chaque source apporte (5)</summary>

- **R1** : Chapitre de référence sur l'échange d'ions dans les zéolithes (isothermes, sélectivité, capacité, cinétique), cité comme référence de méthode dans une revue consultée (npj Materials Sustainability 2024). Le titre exact du chapitre et le titre du volume sont à confirmer : seuls les auteurs, les éditeurs, le volume 137 et les pages 467-524 ont été vus.
- **R2** : Chapitre de référence sur l'échange à l'état solide : mélange du sel et de la zéolithe en forme H ou NH4, chauffage, incorporation complète des cations en une étape, cas de Co, Ni, Cu, Zn ; dépendance de la capacité au rapport SiO2/Al2O3.
- **R3** : Revue récente : échange alcalin puis ammonium et calcination pour obtenir la forme protonique, modifications postsynthèse (échange, désilication, fonctionnalisation, calcination, traitement à la vapeur), affinités d'échange, problème de l'échange lent avec H3O+ dans les mesures d'isothermes. Co-auteurs intermédiaires à compléter.
- **R4** : Article fondateur de l'échange de cations dans les nanocristaux : échange complet et réversible, beaucoup plus rapide que dans les solides massifs, taille critique en dessous de laquelle la forme évolue et au-dessus de laquelle le sous-réseau anionique et la forme sont conservés.
- **R5** : Revue des bases thermodynamiques et cinétiques de l'échange de cations dans les nanocristaux colloïdaux : rôle de la coordination sélective des ions en solution, conservation de la morphologie, contrôle stœchiométrique de l'avancement, phases métastables, dopage et hétérostructures.

</details>
