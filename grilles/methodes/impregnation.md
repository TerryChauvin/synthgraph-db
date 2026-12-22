<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/impregnation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/impregnation.md">Español</a></p>

# Imprégnation et dépôt-précipitation sur support (catalyseurs supportés)

`impregnation` · [Retour aux grilles de méthode](README.md)

> Un support poreux absorbe une solution de métal, puis il est séché et traité pour fixer la phase active.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 17 essentiels, 8 recommandés |
| **Sources** | 6, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Munnik P., de Jongh P. E., de Jong K. P., Recent developments in the synthesis of supported catalysts, Chemical Reviews 115(14), 6687-6718, 2015. | revue | [DOI](https://doi.org/10.1021/cr500486u) | pas encore |
| R2 | de Jong K. P. (éd.), Synthesis of Solid Catalysts, Wiley-VCH, 2009. | livre de référence | [DOI](https://doi.org/10.1002/9783527626854) | pas encore |
| R3 | Jiao L., Regalbuto J. R., The synthesis of highly dispersed noble and base metals on silica via strong electrostatic adsorption: I. Amorphous silica, Journal of Catalysis 260(2), 329-341, 2008. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.jcat.2008.09.022) | pas encore |
| R4 | Zhu X., Cho H.-R., Pasupong M., Regalbuto J. R., Charge-enhanced dry impregnation: a simple way to improve the preparation of supported metal catalysts, ACS Catalysis 3, 625-630, 2013. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/cs3008347) | pas encore |
| R5 | van Dillen A. J., Terörde R. J. A. M., Lensveld D. J., Geus J. W., de Jong K. P., Synthesis of supported catalysts by impregnation and drying using aqueous chelated metal complexes, Journal of Catalysis 216, 2003. | revue | [lien](https://www.sciencedirect.com/science/article/abs/pii/S0021951702001306) | pas encore |
| R6 | Regalbuto J. R., The many applications of electrostatic adsorption for the preparation of supported metal nanoparticles, Chemical Reviews, 2026. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.5c01067) | pas encore |

## Explication

Une solution de précurseur métallique est mise en contact avec un support poreux (alumine, silice, titane, carbone, zéolithe, oxydes) : soit en volume égal au volume poreux (imprégnation à humidité naissante, ou imprégnation sèche), soit en excès de solution (imprégnation humide, adsorption électrostatique forte quand le pH est réglé par rapport au point de charge nulle), soit avec une précipitation contrôlée à la surface du support par élévation progressive du pH (dépôt-précipitation, par exemple par hydrolyse de l'urée à 80 °C). Le solide est ensuite séché, calciné et souvent réduit sous hydrogène. La dispersion, la taille des particules et leur répartition dans le grain dépendent de l'interaction précurseur-support et de la redistribution pendant le séchage.

**Ce que la grille couvre.** Inclus : imprégnation à humidité naissante, imprégnation humide, coimprégnation et imprégnation successive, adsorption électrostatique forte (SEA) et imprégnation sèche à charge renforcée (CEDI), dépôt-précipitation à la soude ou à l'urée, imprégnation de complexes chélatés, ainsi que le séchage, la calcination et la réduction qui forment la phase active. Exclus : l'échange d'ions dans une zéolithe ou une argile, où le précurseur remplace des cations compensateurs et l'excès est lavé (ion_exchange) ; la coprécipitation du support et de la phase active ensemble (coprecipitation) ; le dépôt de particules préformées (colloïdes) sur un support, à décrire dans la voie de synthèse des colloïdes avec une étape mix ; l'ALD sur poudre (atomic_layer_deposition) ; l'imprégnation d'un gabarit par un précurseur pour former un matériau répliqué (templating).

**Étapes habituelles** : `dry`, puis `dissolve`, puis `adjust_ph`, puis `impregnate`, puis `age`, puis `filter`, puis `wash`, puis `calcine`, puis `reduce`, puis `collect`.

## Paramètres

### Essentiels (17)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Support : nature, fournisseur, surface spécifique, forme (poudre, extrudé, billes), granulométrie**<br/>`substrate` |  | impregnate | La surface spécifique, la chimie de surface (densité d'hydroxyles, point de charge nulle : environ 8 pour l'alumine, 6 pour la titane, 2 à 4 pour la silice), la porosité et la forme du support fixent l'interaction avec le précurseur et la dispersion du métal ; dans un grain de support millimétrique, la diffusion dans les pores crée des profils en coquille d'œuf ou uniformes. Le nom générique (« γ-Al2O3 ») sans fournisseur ni surface ne suffit pas à reproduire. | R1, R2 |
| **Volume poreux du support (mesuré, ou volume d'eau absorbé à humidité naissante)**<br/>`support_pore_volume` | mL/g | impregnate | En imprégnation à humidité naissante, le volume de solution est égal au volume poreux du support, et la concentration de la solution est calculée pour atteindre la charge visée : sans le volume poreux, ni la concentration ni la charge ne se recalculent. Il est souvent mesuré par absorption d'eau jusqu'à l'apparition d'une humidité de surface, et rarement rapporté. | R1, R2 |
| **Précurseur métallique : sel ou complexe (nitrate, chlorure, ammine, acétylacétonate, chélate), pureté**<br/>`precursor_identity` |  | dissolve | La charge du complexe (anionique comme [PtCl6]2- ou cationique comme [Pt(NH3)4]2+) décide s'il s'adsorbe sur une surface protonée ou déprotonée ; les ligands fixent la décomposition à la calcination et laissent parfois des résidus (chlorures qui empoisonnent ou frittent l'or). Les complexes chélatés (citrate, EDTA) augmentent la viscosité au séchage et limitent la redistribution, ce qui améliore l'uniformité et la dispersion. | R3, R5, R1 |
| **Charge nominale en métal (masse de métal / masse de catalyseur ou de support)**<br/>`mass_ratio` | % massique | impregnate | La charge fixe, avec la surface du support, la densité de particules et leur taille après traitement thermique ; au-delà de la capacité d'adsorption du support, l'excès de précurseur précipite au séchage en grosses particules. Préciser si le pourcentage est rapporté au support ou au catalyseur final, ce que les articles laissent souvent ambigu. | R1, R3 |
| **Concentration de la solution d'imprégnation**<br/>`molar_concentration` | mol/L | impregnate | À humidité naissante, la concentration est imposée par la charge visée et le volume poreux ; en imprégnation humide et en adsorption électrostatique, elle fixe la quantité adsorbée selon l'isotherme d'adsorption et la force ionique, qui elle-même écrante l'interaction électrostatique. Une concentration trop élevée réduit l'adsorption et favorise la précipitation au séchage. | R1, R3 |
| **Rapport volume de solution / volume poreux (imprégnation sèche ou humide), ou rapport liquide/solide**<br/>`pore_volume_ratio` | sans unité | impregnate | Ce rapport distingue l'imprégnation à humidité naissante (rapport 1) de l'imprégnation humide en excès ; dans le second cas, la surface de support par volume de solution (souvent exprimée en m2/L) fixe le pH final et la quantité adsorbée. Les articles écrivent souvent « imprégné » sans dire laquelle des deux méthodes est employée. | R1, R3, R4 |
| **pH initial et final de la suspension, par rapport au point de charge nulle du support**<br/>`ph` | sans unité | adjust_ph | Sous le point de charge nulle, la surface est protonée et positive, au-dessus elle est déprotonée et négative : un précurseur anionique s'adsorbe fortement à bas pH, un précurseur cationique à pH élevé, ce qui donne après réduction des particules de moins de 2 nm étroitement distribuées. Sans réglage, le pH d'une imprégnation humide dérive vers le point de charge nulle, où aucune interaction ne retient le précurseur. Le pH change aussi l'hydrolyse des métaux de transition, qui peuvent précipiter en hydroxydes. | R3, R6, R1 |
| **Ordre d'imprégnation des métaux (coimprégnation ou imprégnations successives avec traitements intermédiaires)**<br/>`addition_order` |  | impregnate | Pour un catalyseur bimétallique ou promu, l'imprégnation simultanée et l'imprégnation successive (avec séchage ou calcination entre les deux) donnent des degrés d'alliage et de contact différents ; la sélectivité de dépôt sur un support composite dépend aussi de l'ordre. Préciser les traitements entre deux imprégnations. | R6, R1 |
| **Agent précipitant du dépôt-précipitation (urée, NaOH, NH3) et sa concentration**<br/>`precipitant_agent` |  | impregnate | En dépôt-précipitation, l'urée s'hydrolyse lentement à 80 °C et élève le pH de façon homogène dans toute la suspension, ce qui dépose tout le métal présent en solution (jusqu'à 8 % massique d'or sur TiO2 en particules de 2 à 3 nm) ; la soude, à pH fixé vers 8, ne dépose qu'une partie de l'or (au plus environ 3 %). Le choix de l'agent change donc la charge et le mécanisme de dépôt. | R1 |
| **Température de l'imprégnation ou du dépôt-précipitation**<br/>`temperature` | °C | impregnate | Pour le dépôt-précipitation à l'urée, la température (souvent 80 à 90 °C) fixe la vitesse d'hydrolyse et donc la montée du pH ; pour l'imprégnation, elle agit sur la solubilité et l'adsorption. À l'ambiante, l'urée ne réagit pas : la température est alors un paramètre de méthode, pas un détail. | R1 |
| **Durée du dépôt-précipitation**<br/>`duration` | h | impregnate | En dépôt-précipitation à l'urée, la durée fixe le pH final atteint et la fraction de métal déposée, et elle influe sur la taille des particules d'or après calcination (fragmentation du précipité au cours de la montée de pH). Elle doit être donnée avec la température. | R1 |
| **Température de séchage**<br/>`temperature` | °C | dry | Pendant le séchage, la solution migre par capillarité vers l'extérieur des grains et le précurseur précipite là où le solvant s'évapore : un séchage rapide à haute température donne des répartitions en coquille d'œuf et des agrégats, un séchage lent ou une solution visqueuse (chélates) limite cette redistribution. Le séchage est l'étape la plus sous-estimée des catalyseurs imprégnés. | R1, R5 |
| **Mode de séchage (étuve statique, sous vide, sous flux de gaz, lyophilisation, évaporateur rotatif)**<br/>`drying_mode` |  | dry | Le mode de séchage fixe la vitesse d'évaporation et l'existence d'un flux capillaire vers l'extérieur ; la lyophilisation supprime la migration par capillarité, le séchage sous flux de gaz accélère l'évaporation de manière homogène. Deux catalyseurs identiques séchés différemment peuvent avoir des tailles de particules et des répartitions très différentes. | R1 |
| **Température de calcination**<br/>`temperature` | °C | calcine | La calcination décompose le précurseur en oxyde et fixe son interaction avec le support : trop basse, la décomposition est incomplète ; trop haute, frittage et formation de phases mixtes peu réductibles (aluminates de cobalt ou de nickel). Les nitrates se décomposent avec un dégagement de NOx et d'eau qui peut favoriser l'agglomération. | R1, R2 |
| **Atmosphère de calcination (air statique, flux d'air, N2, NO/N2) et débit**<br/>`atmosphere` |  | calcine | La décomposition des nitrates sous air statique concentre localement l'eau et les NOx et favorise de gros cristallites, alors qu'un flux de gaz les évacue ; des atmosphères comme NO dilué ont été utilisées pour obtenir des oxydes plus dispersés. Elle est citée dans moins d'un tiers des calcinations des extractions v2. | R1 |
| **Température de réduction sous gaz**<br/>`temperature` | °C | reduce | La réduction sous hydrogène transforme l'oxyde ou le précurseur en métal ; sa température fixe le degré de réduction (les phases en forte interaction avec le support se réduisent plus haut) et la taille des particules par frittage. Elle est souvent précisée, mais pas toujours distinguée d'une réduction in situ juste avant l'essai catalytique. | R1, R3 |
| **Gaz réducteur : composition (H2 pur, H2/Ar à x %), débit**<br/>`atmosphere` |  | reduce | La pression partielle d'hydrogène et l'évacuation de l'eau formée fixent la cinétique de réduction et le frittage hydrothermal : une réduction sous H2 pur à fort débit et une réduction sous H2 dilué en lit statique ne donnent pas les mêmes particules. Le débit rapporté à la masse de catalyseur est la donnée transposable. | R1, R2 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Prétraitement du support (séchage, calcination, lavage acide) avant imprégnation**<br/>`support_pretreatment` |  | dry | Le séchage ou la calcination préalable du support fixe la quantité d'eau adsorbée (qui fausse le volume d'imprégnation) et la densité d'hydroxyles de surface (qui fixe les sites d'adsorption) ; un lavage acide des carbones change leur point de charge nulle. Ce prétraitement est rarement décrit. | R1, R6 |
| **Mode de mise en contact (goutte à goutte sur poudre agitée, immersion, nébulisation)**<br/>`addition_mode` |  | impregnate | À humidité naissante, l'ajout goutte à goutte en malaxant la poudre répartit la solution uniformément ; un ajout rapide sature une partie des grains et laisse les autres secs. Pour les extrudés, l'immersion et la nébulisation ne donnent pas les mêmes profils radiaux. | R2 |
| **Durée de contact ou de maturation avant séchage**<br/>`duration` | h | age | La durée de contact laisse le temps au précurseur de diffuser dans les pores et d'atteindre l'équilibre d'adsorption ; un séchage immédiat fige un profil non uniforme. En adsorption électrostatique, une heure suffit souvent à atteindre l'équilibre. | R1, R3 |
| **Lavage après dépôt (solvant, nombre de cycles, contrôle des chlorures)**<br/>`wash_solvent` |  | wash | En imprégnation humide et en dépôt-précipitation, le lavage retire le précurseur non adsorbé et les contre-ions ; pour l'or, les chlorures résiduels favorisent le frittage et diminuent l'activité. Un lavage trop poussé peut aussi désorber une partie du métal. En imprégnation à humidité naissante, il n'y a normalement pas de lavage, ce qu'il faut dire. | R1, R4 |
| **Durée du séchage**<br/>`duration` | h | dry | La durée garantit l'élimination de l'eau libre avant la calcination ; un solide encore humide calciné rapidement subit une hydrolyse et un frittage par la vapeur. Elle accompagne la température de séchage. | R1 |
| **Vitesse de montée de la calcination**<br/>`heating_rate` | °C/min | calcine | Une montée lente laisse le précurseur se décomposer progressivement et évacuer les gaz, avec moins de redistribution et de frittage ; une montée rapide peut faire fondre les nitrates hydratés dans les pores. Elle est citée dans environ la moitié des calcinations des extractions v2. | R1 |
| **Durée de la réduction**<br/>`duration` | h | reduce | La durée du palier complète la réduction des phases difficiles et fait croître les particules par frittage ; elle accompagne la température et la rampe. | R1 |
| **Vitesse de montée de la réduction**<br/>`heating_rate` | °C/min | reduce | Une montée lente limite la pression partielle d'eau formée localement, qui accélère le frittage ; elle est rarement donnée alors qu'elle change la taille des particules finales. | R1 |

## Résultats à relever sur le produit

- Charge réelle en métal mesurée (ICP, XRF) et rendement de dépôt `actual_metal_loading` (% massique)

<details>
<summary>Ce que chaque source apporte (6)</summary>

- **R1** : Revue de fond des méthodes de préparation des catalyseurs supportés : dépôt-précipitation (or : urée contre NaOH), imprégnation à humidité naissante et humide, point de charge nulle des supports, adsorption, effets du séchage et de la calcination sur la répartition et la taille des particules (version de dépôt en libre accès à Utrecht).
- **R2** : Ouvrage de référence sur la préparation des catalyseurs solides (supports, imprégnation, séchage, traitements thermiques) ; DOI relevé dans une liste de références consultée, contenu détaillé non consulté.
- **R3** : Compare l'adsorption électrostatique forte et l'imprégnation à humidité naissante pour Pd, Cu, Co, Ru et Ni sur silice : interaction forte au bon pH et haute dispersion après réduction ; rappelle que le pH d'une imprégnation humide non réglée dérive vers le point de charge nulle.
- **R4** : Montre qu'en réglant le pH de la solution d'imprégnation à humidité naissante on induit l'interaction électrostatique et on améliore fortement la dispersion par rapport à l'imprégnation sèche classique.
- **R5** : Revue de l'imprégnation par des complexes chélatés : la forte hausse de viscosité au séchage empêche la redistribution de la solution et donne une phase active dispersée et uniformément répartie. DOI non affiché sur la page consultée.
- **R6** : Revue de 50 ans d'adsorption électrostatique : principe (protonation et déprotonation des hydroxyles autour du point de charge nulle), particules de moins de 2 nm, catalyseurs à atomes isolés, bimétalliques, dépôt sélectif sur supports composites, extension à l'imprégnation à humidité naissante et aux supports mis en forme, limites et dépannage. DOI tiré de l'adresse de la page.

</details>
