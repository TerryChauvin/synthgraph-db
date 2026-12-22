<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/flow_synthesis.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/flow_synthesis.md">Español</a></p>

# Synthèse en continu (réacteur à écoulement, milli- ou microfluidique)

`flow_synthesis` · [Retour aux grilles de méthode](README.md)

> Les réactifs sont pompés en continu dans un tube ou un microcanal, et le produit sort en permanence.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 13 essentiels, 7 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Darr J. A., Zhang J., Makwana N. M., Weng X., Continuous Hydrothermal Synthesis of Inorganic Nanoparticles: Applications and Future Directions, Chemical Reviews 117, 11125–11238, 2017. | revue | [DOI](https://doi.org/10.1021/acs.chemrev.6b00417) | pas encore |
| R2 | Marre S., Jensen K. F., Synthesis of micro and nanostructures in microfluidic systems, Chemical Society Reviews 39, 1183–1202, 2010. | revue | [DOI](https://doi.org/10.1039/b821324k) | pas encore |
| R3 | Nightingale A. M., deMello J. C., Segmented Flow Reactors for Nanocrystal Synthesis, Advanced Materials 25, 1813–1821, 2013. | revue | [DOI](https://doi.org/10.1002/adma.201203252) | pas encore |
| R4 | Phillips T. W., Lignos I. G., Maceiczyk R. M., deMello A. J., deMello J. C., Nanocrystal synthesis in microfluidic reactors: where next?, Lab on a Chip 14, 3172–3180, 2014. | revue | [DOI](https://doi.org/10.1039/C4LC00429A) | pas encore |
| R5 | Sebastian Cabeza V., Kuhn S., Kulkarni A. A., Jensen K. F., Size-Controlled Flow Synthesis of Gold Nanoparticles Using a Segmented Flow Microfluidic Platform, Langmuir 28, 7007–7013, 2012. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1021/la205131e) | pas encore |
| R6 | Clark I., Dunne P. W., Gomes R. L., Lester E., Continuous hydrothermal synthesis of Ca2Al-NO3 layered double hydroxides: The impact of reactor temperature, pressure and NaOH concentration on crystal characteristics, Journal of Colloid and Interface Science 504, 492–499, 2017. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.1016/j.jcis.2017.05.105) | pas encore |
| R7 | Rydfjord J., Svensson F., Fagrell M., Sävmarker J., Thulin M., Larhed M., Temperature measurements with two different IR sensors in a continuous-flow microwave heated system, Beilstein Journal of Organic Chemistry 9, 2079–2087, 2013. | article sur l'effet d'un paramètre | [DOI](https://doi.org/10.3762/bjoc.9.244) | pas encore |

## Explication

Synthèse dans laquelle les solutions de réactifs sont pompées en continu à travers un mélangeur puis un canal ou un tube chauffé (de quelques dizaines de micromètres à quelques millimètres de diamètre), le produit sortant en permanence. Le temps de séjour remplace la durée de réaction, la température est fixée par zone et le mélange par la géométrie et l'écoulement. Variantes : écoulement monophasique laminaire ; écoulement segmenté gaz-liquide ou liquide-liquide (gouttes ou bouchons) qui supprime la dispersion des temps de séjour et l'encrassement ; synthèse hydrothermale continue où une solution de sels rencontre de l'eau sous- ou supercritique (jusqu'à 400 °C et 25 MPa) dans un mélangeur à contre-courant. Produits : nanocristaux colloïdaux, nanoparticules métalliques, oxydes, hydroxydes doubles lamellaires, MOF.

**Ce que la grille couvre.** Inclus : tout réacteur où les réactifs circulent et le produit sort en continu (puce, capillaire, tube enroulé, mélangeur statique, réacteur hydrothermal continu, réacteur de Taylor-Couette), chauffé par bain, four, micro-ondes ou induction. La voie porte en second la méthode chimique transposée (hot_injection, hydrothermal, chemical_reduction, coprecipitation). Exclus : ajout continu d'un réactif dans un réacteur fermé (addition_rate d'une voie discontinue) ; spray et aérosols (spray_pyrolysis) ; dépôt en phase gazeuse (chemical_vapor_deposition) ; essais de catalyse en flux (mesure catalytic_test, pas synthèse).

**Étapes habituelles** : `dissolve`, puis `mix`, puis `degas`, puis `react`, puis `heat`, puis `cool`, puis `collect`, puis `centrifuge`, puis `wash`, puis `dry`.

## Paramètres

### Essentiels (13)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Type de réacteur et régime d'écoulement (monophasique, segmenté gaz-liquide ou liquide-liquide, hydrothermal continu à contre-courant)**<br/>`reactor_type` |  | react | En écoulement monophasique laminaire, le profil de vitesse parabolique donne une large distribution des temps de séjour, cause importante de polydispersité ; l'écoulement segmenté supprime cette dispersion et limite l'encrassement des parois. Pour l'or, la distribution de tailles en écoulement segmenté dépend surtout de la vitesse de glissement entre phases et du mélange interne des bouchons. Le régime d'écoulement est donc une partie de la recette. | R3, R5, R4 |
| **Géométrie du canal (diamètre intérieur, longueur de la zone chauffée) et matériau (PTFE, PFA, acier, verre, silicium)**<br/>`dimension` | mm | react | Le diamètre fixe la vitesse de transfert de chaleur et de matière (un canal fin atteint la température en quelques secondes) et, avec la longueur, le volume réactionnel, donc le temps de séjour. Le matériau conditionne la tenue en température et en pression, la mouillabilité (indispensable au régime segmenté) et l'encrassement par dépôt de particules sur les parois. | R2, R3 |
| **Débit de chaque flux (réactifs, eau chaude, phase de segmentation)**<br/>`flow_rate` | mL/min | react | Les débits fixent à la fois le temps de séjour, le rapport de mélange et la qualité du mélange (nombre de Reynolds, recirculation dans les bouchons) ; à volume égal, des débits plus élevés resserrent souvent la distribution de tailles. C'est la donnée de base de toute synthèse en continu, souvent donnée sans le volume du réacteur. | R2, R5, R1 |
| **Rapport des débits entre flux (précurseur/eau surchauffée, phase aqueuse/phase de segmentation)**<br/>`volume_ratio` | v/v | mix | En synthèse hydrothermale continue, le rapport du flux de sels froids au flux d'eau supercritique fixe la température de mélange et donc la vitesse d'hydrolyse ; en écoulement segmenté, le rapport des phases fixe la longueur des bouchons et le mélange interne. Il doit être donné en plus des débits absolus. | R1, R5 |
| **Mélangeur (T, Y, contre-courant, mélangeur statique, injection coaxiale) et ses dimensions**<br/>`mixer_type` |  | mix | La nucléation se produit au point de mélange : un mélange lent par rapport à la réaction élargit la distribution et provoque des dépôts. Les questions de mélange sont centrales en synthèse hydrothermale continue, où la géométrie du mélangeur (contre-courant) a été développée pour éviter les zones mortes et le colmatage. | R1, R4 |
| **Phase de segmentation (gaz inerte, huile fluorée, silicone) et rapport de phases**<br/>`segmentation_fluid`<br/>*seulement si : écoulement segmenté (gouttes ou bouchons)* |  | react | La nature du fluide de segmentation change la distribution de tailles obtenue à temps de séjour égal, car elle modifie le mélange interne et la vitesse de glissement ; un gaz réactif ou un fluide qui dissout les ligands change aussi la chimie. Essentiel en régime segmenté, sans objet sinon. | R5, R3 |
| **Temps de séjour moyen dans la zone chauffée (et son mode de calcul)**<br/>`residence_time` | s | react | Le temps de séjour joue le rôle de la durée de réaction : il est réglé par le débit à volume constant, de quelques secondes à quelques minutes, et fixe la taille. Calculé à partir du débit à température ambiante, il est surestimé quand le fluide se dilate en chauffant (cas de l'eau près du point critique) ; la méthode de calcul doit être dite. | R2, R1, R4 |
| **Température de la zone de réaction (et de préchauffage, et du point de mélange si différente)**<br/>`temperature` | °C | react | Comme en discontinu, la température fixe la cinétique et la phase ; pour les hydroxydes doubles Ca2Al-NO3 en continu, la taille des domaines cristallins varie avec la température (75 à 200 °C). En hydrothermal continu, la température de mélange, plus basse que celle de l'eau préchauffée, est celle qui compte. Il faut dire où et comment elle est mesurée. | R6, R1 |
| **Pression du système (régulateur de contre-pression)**<br/>`pressure` | MPa | react | Le régulateur de contre-pression maintient le solvant liquide au-dessus de son point d'ébullition et fixe la densité de l'eau en hydrothermal continu (souvent vers 24 MPa) ; pour Ca2Al-NO3, la taille des domaines cristallins augmente puis diminue entre 50 et 200 bar à 200 °C. Sans pression, la température annoncée peut correspondre à un écoulement diphasique non voulu. | R6, R1 |
| **Nature des précurseurs et des solutions pompées (sels, complexes, ligands, solvant)**<br/>`precursor_identity` |  | dissolve | La chimie des précurseurs est transposée de la voie discontinue mais doit tolérer le pompage : une solution qui précipite ou s'oxyde dans la seringue, ou un précurseur qui réagit dans la ligne avant le mélangeur, bouche le réacteur et change la composition. La chimie des précurseurs et les produits accessibles en continu sont discutés en détail pour l'hydrothermal continu. | R1, R2 |
| **Concentration des précurseurs dans chaque flux et après mélange**<br/>`molar_concentration` | mol/L | mix | La concentration après mélange fixe la sursaturation au point de nucléation ; une concentration élevée augmente la production mais aussi l'encrassement. Les articles donnent souvent la concentration des solutions d'alimentation sans celle après mélange, qui se déduit du rapport des débits. | R1, R2 |
| **Concentration de base ou d'acide dans le flux d'alimentation (NaOH, KOH, NH3)**<br/>`precipitant_concentration` | mol/L | mix | En hydrothermal continu, la concentration de NaOH change la vitesse de nucléation et de croissance ; pour Ca2Al-NO3, 0,5 à 1 M de NaOH précipite Ca(OH)2 en impureté. Elle est à donner par flux et après mélange. | R6 |
| **Refroidissement en sortie (échangeur, bain, dilution froide) et temps jusqu'à la trempe**<br/>`cooling` |  | cool | La croissance continue tant que le fluide reste chaud : la trempe en sortie de zone chauffée définit la fin du temps de séjour. En hydrothermal continu, un échangeur refroidit le flux avant le régulateur de pression ; sa position et son efficacité font partie du temps de séjour réel. | R1, R2 |

### Recommandés (7)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Distribution des temps de séjour (mesurée ou estimée) ou dispersion axiale**<br/>`residence_time_distribution` |  | react | En monophasique, la différence de vitesse entre le centre et la paroi donne aux particules des histoires thermiques différentes, d'où une dispersion des propriétés ; la mesurer ou au moins donner le régime (laminaire, segmenté) permet d'interpréter la largeur de la distribution de tailles. | R4, R3 |
| **Mode de chauffage de la zone de réaction (bain d'huile, four, bloc, micro-ondes, induction) et mesure de température**<br/>`heating_device` |  | heat | Dans un canal fin, la température du fluide suit rapidement celle de la paroi, mais un chauffage par micro-ondes ou un capteur extérieur peut donner une valeur différente de la température réelle du fluide, comme le montre la comparaison de capteurs infrarouges et d'une sonde interne en écoulement continu. | R7, R2 |
| **Pompes (seringue, HPLC, péristaltique) et stabilité du débit**<br/>`pump_type` |  | react | Les pulsations d'une pompe péristaltique ou d'une pompe à piston non amortie font varier le rapport de mélange et la longueur des bouchons ; les pompes seringues sont stables mais limitent la durée de production. Le type de pompe explique des écarts de distribution de tailles. | R4 |
| **Dégazage des solutions et atmosphère des réservoirs**<br/>`degassing` |  | degas | Les gaz dissous dégazent en chauffant et créent des bulles qui perturbent l'écoulement monophasique ; pour des précurseurs sensibles à l'air (nanocristaux de semi-conducteurs), les réservoirs sont gardés sous gaz inerte. | R3 |
| **Temps de mise en régime avant collecte (volume ou durée écartés)**<br/>`equilibration_time` | min | collect | Les premières fractions sortent avant que la température, la pression et les débits soient stabilisés ; les écarter (souvent plusieurs volumes de réacteur) est nécessaire pour obtenir un produit représentatif. Rarement précisé. | R3 |
| **Durée de fonctionnement et production (masse par heure)**<br/>`production_rate` | g/h | collect | L'intérêt du continu est la production stable et la mise à l'échelle ; la durée de fonctionnement sans colmatage et la production horaire sont les indicateurs à rapporter, avec le rendement. | R1 |
| **Purification du produit collecté (centrifugation, dialyse, lavages)**<br/>`wash_solvent` |  | wash | Le produit sort dilué dans les eaux mères ; la purification (centrifugation, dialyse, lavages) conditionne la teneur en sels et en ligands comme en discontinu. | aucune |

## Résultats à relever sur le produit

- Rendement (conversion du précurseur en produit collecté) `yield` (%)

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Revue de référence (tient lieu de handbook) de la synthèse hydrothermale continue : exigences d'un procédé continu, propriétés de l'eau supercritique, questions de mélange, chimie des précurseurs, appareillage (chauffage rapide, haut débit, mise à l'échelle).
- **R2** : Revue critique de la synthèse en microfluidique (polymérisation, précipitation, sol-gel, thermolyse, procédés multi-étapes) : contrôle de la taille et de la forme, accès à des températures et pressions difficiles en discontinu.
- **R3** : Fonctionnement des réacteurs segmentés : suppression de la dispersion des vitesses (cause majeure de polydispersité) et de l'encrassement, application aux nanocristaux et défis restants.
- **R4** : Article de perspective en accès libre : distribution des temps de séjour et dispersion des propriétés en monophasique, réacteurs segmentés gaz-liquide à haute température, ajout de réactifs par fusion de gouttes ou injection directe.
- **R5** : En écoulement segmenté, la distribution de tailles des particules d'or est gouvernée par la vitesse de glissement entre fluides et le mélange interne des bouchons plutôt que par la seule réduction de la dispersion axiale.
- **R6** : Effets séparés de la température (75–200 °C), de la pression (50–200 bar) et de la concentration de NaOH sur la taille des domaines cristallins et la surface d'hydroxydes doubles lamellaires en continu ; Ca(OH)2 parasite à 0,5–1 M NaOH.
- **R7** : En écoulement continu chauffé par micro-ondes, la température lue par un capteur infrarouge diffère de celle d'une sonde interne et doit être étalonnée ; illustre l'importance du mode de mesure de température dans un réacteur continu.

</details>
