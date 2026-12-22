<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/solution_reflux.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/solution_reflux.md">Español</a></p>

# Synthèse en solution à reflux

`solution_reflux` · [Retour aux grilles de méthode](README.md)

> La solution bout dans un ballon et le solvant condensé retombe : la température est fixée par le solvant.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 7 essentiels, 10 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Setianingsih T., Ewies E. F., Hydrothermal Methods in Synthesis of Inorganic Materials, ChemEngineering 10(8), 103, 2026. | revue | [DOI](https://doi.org/10.3390/chemengineering10080103) | pas encore |
| R2 | Ammar S., Fiévet F., Polyol Synthesis: A Versatile Wet-Chemistry Route for the Design and Production of Functional Inorganic Nanoparticles, Nanomaterials 10(6), 1217, 2020. | revue | [DOI](https://doi.org/10.3390/nano10061217) | pas encore |
| R3 | Fiévet F., Ammar-Merah S., Brayner R., Chau F., Giraud M., Mammeri F., Peron J., Piquemal J.-Y., Sicard L., Viau G., The polyol process: a unique method for easy access to metal nanoparticles with tailored sizes, shapes and compositions, Chemical Society Reviews 47, 5187–5233, 2018. | revue | sans lien | pas encore |
| R4 | Hemery G., Keyes A. C., Garaio E., Rodrigo I., Garcia J. A., Plazaola F., Garanger E., Sandre O., Tuning Sizes, Morphologies, and Magnetic Properties of Monocore Versus Multicore Iron Oxide Nanoparticles through the Controlled Addition of Water in the Polyol Synthesis, Inorganic Chemistry 56, 8232–8243, 2017. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/acs.inorgchem.7b00956) | pas encore |
| R5 | Bibani M., Breitwieser R., Aubert A., Loyau V., Mercone S., Ammar S., Mammeri F., Tailoring the magnetic properties of cobalt ferrite nanoparticles using the polyol process, Beilstein Journal of Nanotechnology 10, 2019. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3762/bjnano.10.116) | pas encore |
| R6 | Baričić M., Nuñez J. M., Aguirre M. H., Hrabovsky D., Seydou M., Meneghini C., Peddis D., Ammar S., Advancements in polyol synthesis: expanding chemical horizons and Néel temperature tuning of CoO nanoparticles, Scientific Reports 14, 12529, 2024. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1038/s41598-024-54892-2) | pas encore |
| R7 | Wetterskog E., Agthe M., Mayence A., Grins J., Wang D., Rana S., Ahniyaz A., Salazar-Alvarez G., Bergström L., Precise control over shape and size of iron oxide nanocrystals suitable for assembly into ordered particle arrays, Science and Technology of Advanced Materials 15, 055010, 2014. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1088/1468-6996/15/5/055010) | pas encore |

## Explication

Réaction en solution maintenue à l'ébullition dans un ballon surmonté d'un réfrigérant qui condense et renvoie le solvant, à pression atmosphérique. La température est plafonnée par le point d'ébullition du mélange (eau 100 °C, éthanol 78 °C, éthylène glycol vers 197 °C, polyols lourds 250–320 °C) et reste stable sans perte de solvant. Utilisée pour les précipitations et hydrolyses forcées (voie polyol, oxydes et hydroxydes), les réductions de sels métalliques, les complexes de coordination et certains MOF ; alternative simple et extrapolable à l'autoclave quand la phase visée cristallise sous le point d'ébullition.

**Ce que la grille couvre.** Inclus : chauffage à ébullition sous réfrigérant, en solvant aqueux, alcoolique ou polyol, sous air ou gaz inerte, avec ou sans ajout de réactif pendant le reflux ; la voie polyol à reflux en fait partie. Exclus : chauffage sous le point d'ébullition sans reflux (react ou heat d'une autre méthode : precipitation, chemical_reduction, sol_gel, room_temperature_solution si ambiant) ; récipient scellé (hydrothermal, solvothermal) ; programme de nucléation colloïdale en solvant non polaire avec ligands (heat_up, hot_injection, même si le palier final est un reflux) ; micro-ondes ouvert (microwave_assisted). Une voie peut porter aussi chemical_reduction ou precipitation quand le reflux sert une réduction ou une précipitation.

**Étapes habituelles** : `dissolve`, puis `mix`, puis `add`, puis `adjust_ph`, puis `degas`, puis `heat`, puis `reflux`, puis `cool`, puis `centrifuge`, puis `filter`, puis `wash`, puis `dry`, puis `collect`.

## Paramètres

### Essentiels (7)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Nature des précurseurs (sel et contre-ion, hydratation, oxyde ou hydroxyde de départ)**<br/>`precursor_identity` |  | dissolve | Dans la voie polyol, l'acétate hydraté de cobalt ou de fer est le point de départ d'une hydrolyse forcée ; un chlorure ou un nitrate donne une autre cinétique et d'autres intermédiaires (hydroxydes lamellaires). L'eau d'hydratation compte dans le bilan d'eau, qui est un paramètre clé de la voie. | R2, R5 |
| **Solvant ou mélange (nature, volume, qualité)**<br/>`solvent` |  | mix | Le solvant fixe la température de reflux, la viscosité et, pour les polyols, le pouvoir réducteur : en voie polyol, passer du triéthylène au tétraéthylène glycol change la température de reflux (270 contre 290 °C dans une étude) et la taille des ferrites ; un polyol à chaîne plus longue lève les limites de la synthèse de CoO en permettant de régler la taille sans réduire le cobalt. Le volume compte car il fixe la concentration et le temps de montée. | R5, R6, R2 |
| **Quantité d'eau ajoutée (ou rapport eau/métal) et moment de l'ajout**<br/>`water_content` | mol/mol | add | En hydrolyse forcée, l'eau est un réactif : sa quantité et la température à laquelle elle est injectée dans le reflux changent la taille (de 4 à 37 nm) et l'organisation des nanoparticules d'oxyde de fer (monocœurs ou multicœurs en fleurs), tous autres paramètres constants. Le rapport eau/cations est aussi un paramètre réglé dans la synthèse de CoO. | R4, R6, R2 |
| **Concentration des précurseurs**<br/>`molar_concentration` | mol/L | mix | Comme pour toute précipitation, la concentration fixe la sursaturation et le nombre de germes, donc la taille et l'agrégation ; les suspensions polyol peuvent atteindre 20 % massique de solide stable, mais la taille dépend alors de la charge. | R2 |
| **Rapports molaires (cations entre eux, base ou acide/métal, réducteur/métal)**<br/>`molar_ratio` |  | mix | Pour les ferrites, le rapport des cations dans la solution fixe la stœchiométrie x de CoxFe3−xO4, qui commande les propriétés magnétostrictives ; une base ou un acétate en excès change la vitesse d'hydrolyse. | R5 |
| **Température de reflux réellement mesurée dans le liquide**<br/>`temperature` | °C | reflux | La température de reflux d'un mélange n'est pas le point d'ébullition du solvant pur : les solutés et l'eau ajoutée l'abaissent ou l'élèvent, et elle baisse si de l'eau se forme ; elle a été trouvée plus basse que prévu pour le triéthylène glycol. La température doit être mesurée dans le liquide ; « à reflux » sans valeur ne suffit pas pour un mélange. | R5, R7, R6 |
| **Durée du reflux**<br/>`duration` | h | reflux | La durée contrôle la croissance et la cristallinité : des ferrites de cobalt maintenues 3, 6 ou 15 h au reflux n'ont pas la même taille. Elle est le plus souvent donnée. | R5 |

### Recommandés (10)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **pH ou agent acido-basique ajouté (en milieu aqueux ou hydroalcoolique)**<br/>`ph` |  | adjust_ph | En milieu aqueux à reflux, le pH contrôle l'hydrolyse et la phase (oxydes, hydroxydes, phosphates) comme dans une voie hydrothermale, mais plafonnée à 100 °C ; un pH non précisé rend la phase imprévisible. Sans objet en polyol anhydre. | R1 |
| **Additif de surface ou de forme (PVP, citrate, amine, polyamine) : nature et quantité**<br/>`capping_agent` |  | add | Dans la voie polyol, un polymère ou une polyamine ajouté contrôle la taille et la forme des particules métalliques ou d'oxydes ; une poly(hydroxy)amine mélangée au polyol change la morphologie obtenue avec la même quantité d'eau. | R3, R4 |
| **Atmosphère (air, azote, argon ; barbotage ou couverture)**<br/>`atmosphere` |  | degas | Au reflux d'un polyol, les espèces réduites (Co2+, Fe2+, métaux) s'oxydent à l'air ; à l'inverse, l'air limite une réduction non voulue. Le gaz de couverture doit être donné quand la phase dépend de l'état d'oxydation. | R6, R3 |
| **Montage et chauffage (ballon, réfrigérant, bain d'huile, chauffe-ballon, consigne)**<br/>`heating_device` |  | heat | La consigne d'un bain ou d'un chauffe-ballon ne dit pas la température du liquide ; un réfrigérant inefficace ou un montage ouvert laisse partir l'eau et les composés volatils (NH3, acétate), ce qui change la composition et la température de reflux au cours du temps. Le montage est simple, mais les détails conditionnent la reproductibilité. | R1 |
| **Montée jusqu'au reflux (vitesse ou durée)**<br/>`heating_rate` | °C/min | heat | Le profil de chauffe fait partie des paramètres connus de la voie polyol (avec la température, la durée, le solvant et le précurseur) : en polyol, la nucléation survient près de l'ébullition, si bien que le temps passé à monter conditionne le nombre de germes. | R4, R5 |
| **Ajout de réactifs pendant le reflux (à chaud ou à froid, goutte à goutte ou d'un coup, vitesse)**<br/>`addition_mode` |  | add | Injecter l'eau ou un réactif dans le milieu déjà au reflux plutôt qu'au départ change la nucléation et la morphologie ; la vitesse d'ajout d'une solution pendant le reflux fixe la sursaturation. Ce mode est cité dans plusieurs voies à reflux des extractions v2. | R4 |
| **Agitation (vitesse, type)**<br/>`stirring_speed` | rpm | reflux | L'agitation homogénéise la température dans un ballon chauffé par le fond et maintient le solide en suspension ; sans elle, des dépôts sur la paroi chaude modifient la phase. Elle n'est chiffrée que 5 fois dans les voies à reflux des extractions v2. | aucune |
| **Refroidissement après reflux**<br/>`cooling` |  | cool | Un refroidissement lent dans le ballon prolonge la croissance et peut faire reprécipiter des espèces solubles à chaud ; un refroidissement rapide fige l'état. Il est cité 3 fois dans les voies à reflux des extractions v2. | aucune |
| **Séparation et lavages (centrifugation ou filtration, solvants, nombre de cycles)**<br/>`wash_solvent` |  | wash | En voie polyol, plusieurs cycles de centrifugation et lavage à l'acétone ou à l'éthanol retirent le polyol adsorbé ; un polyol résiduel modifie la surface et brûle au chauffage. Les lavages font partie de la définition du produit. | R5 |
| **Séchage (mode, température, durée)**<br/>`drying_mode` |  | dry | Un séchage à l'air à 50 °C est courant pour les oxydes polyol ; une température plus élevée peut oxyder une phase réduite ou déshydrater un hydroxyde. Le mode de séchage n'est cité que 4 fois dans les voies à reflux des extractions v2. | R5 |

## Résultats à relever sur le produit

- Rendement `yield` (%)

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Section sur le reflux comme alternative à l'autoclave : pression atmosphérique, température plafonnée au point d'ébullition, montage (réfrigérant, ampoule de coulée, agitation, bain d'eau ou d'huile, chauffe-ballon), productivité et coût. Pas de handbook dédié au reflux en synthèse de matériaux trouvé ; le reflux est une technique générale de laboratoire.
- **R2** : Éditorial-revue en accès libre des fondateurs de la voie polyol : réaction près du point d'ébullition pour favoriser l'hydrolyse forcée, rôle de l'eau (hydrates ou eau ajoutée), oxydes et ferrites cristallisés sous reflux à 150–225 °C, suspensions jusqu'à 20 % massique.
- **R3** : Revue de référence de la voie polyol (métaux : contrôle de taille, de forme et de composition par le polyol, les additifs, la température). Titre, auteurs, volume et pages relevés dans la bibliographie de R5 ; DOI non affiché sur les pages consultées.
- **R4** : Quantité d'eau et température à laquelle elle est injectée dans le reflux : particules de 4 à 37 nm, monocœurs ou multicœurs, avec polyol seul ou mélangé à une poly(hydroxy)amine ; rappelle l'importance connue de la température, de la durée, du profil de chauffe, du polyol et du précurseur.
- **R5** : Ferrites CoxFe3−xO4 par hydrolyse forcée en triéthylène ou tétraéthylène glycol au reflux (270 ou 290 °C) pendant 3, 6 ou 15 h : effet du polyol, de la température réelle de reflux (plus basse que prévu pour le TriEG), de la durée et de la stœchiométrie ; lavages à l'acétone, séchage à 50 °C.
- **R6** : CoO en polyol : la température doit être contrôlée pour nucléer CoO sans réduction par le diéthylène glycol ; un polyol à chaîne plus longue et le rapport eau/cations permettent de régler agrégats (20–150 nm), forme et taille de cristallite (8–35 nm).
- **R7** : Constate que l'ajout du précurseur élève légèrement la température de reflux du solvant ; illustre la nécessité de mesurer la température réelle du liquide au reflux.

</details>
