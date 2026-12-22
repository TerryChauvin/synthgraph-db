<!-- langues --><p align="center"><a href="../../docs/en/grids/measurements/catalytic_test.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/measurements/catalytic_test.md">Español</a></p>

# Essai catalytique ou photocatalytique (phase liquide ou gazeuse, en lot ou en continu)

`catalytic_test` · [Retour aux grilles de mesure](README.md)

> Mesure la conversion et la sélectivité d'une réaction, avec ou sans lumière.

| Fiche de la grille | |
|---|---|
| **Statut** | 🟡 À valider |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | un agent Claude Opus, le 03/11/2026 |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 17 essentiels, 8 recommandés |
| **Sources** | 7, dont 0 contrôlées contre Crossref |

## Sources

| N° | Source | Type | Lien | Contrôlée |
|---|---|---|---|---|
| R1 | Bligaard T., Bullock R. M., Campbell C. T. et al., Toward benchmarking in catalysis science: best practices, challenges, and opportunities, ACS Catalysis 6 (2016) 2590–2602. | revue | [DOI](https://doi.org/10.1021/acscatal.6b00183) | pas encore |
| R2 | Hoque M. A., Guzman M. I., Photocatalytic activity: experimental features to report in heterogeneous photocatalysis, Materials (2018). | revue | [lien](https://pmc.ncbi.nlm.nih.gov/articles/PMC6213138/) | pas encore |
| R3 | Boudart M., Turnover rates in heterogeneous catalysis, Chemical Reviews 95 (1995) 661–666. | revue | [lien](https://typeset.io/pdf/turnover-rates-in-heterogeneous-catalysis-1ibj8wwjqm.pdf) | pas encore |
| R4 | Kisch H., Bahnemann D., Best practice in photocatalysis: comparing rates or apparent quantum yields?, Journal of Physical Chemistry Letters (2015). | revue | sans lien | pas encore |
| R5 | Madon R. J., Boudart M., Experimental criterion for the absence of artifacts in the measurement of rates of heterogeneous catalytic reactions, Industrial & Engineering Chemistry Fundamentals 21 (1982) 438–447. | article fondateur | [DOI](https://doi.org/10.1021/i100008a022) | pas encore |
| R6 | Buriak J. M., Kamat P. V., Schanze K. S., Best practices for reporting on heterogeneous photocatalysis, ACS Applied Materials & Interfaces 6 (2014) 11815–11816. | revue | [DOI](https://doi.org/10.1021/am504389z) | pas encore |
| R7 | ISO 10678:2010, détermination de l'activité photocatalytique de surfaces en milieu aqueux par dégradation du bleu de méthylène (remplacée par l'édition 2024). | norme | [lien](https://www.iso.org/standard/46019.html) | pas encore |

## Explication

Le matériau est mis en contact avec un ou plusieurs réactifs dans un réacteur (lot agité, lit fixe traversé, photoréacteur) à température, pression et, pour la photocatalyse, éclairement contrôlés ; on dose réactifs et produits au cours du temps ou en sortie. On en tire conversion, sélectivité, rendement, vitesse, fréquence de rotation (TOF) et stabilité. Ces grandeurs ne mesurent une propriété du catalyseur que si l'essai est en régime cinétique (sans limitation de transfert de chaleur et de matière), si les blancs sont faits et si le bilan de matière est bouclé ; en photocatalyse, la vitesse dépend autant du réacteur et de la lampe que du matériau.

**Ce que la grille couvre.** Inclus : catalyse hétérogène en phase gaz ou liquide, catalyse homogène ou supportée en lot, photocatalyse (dégradation de polluants, production de H2, réduction de CO2), photo-Fenton et activation de persulfate, tests de recyclage. Exclus : l'électrocatalyse en cellule (electrochemistry) ; l'adsorption sans transformation (adsorption_test), qu'il faut pourtant mesurer à l'obscurité avant toute photocatalyse ; la caractérisation de l'acidité (TPD_TPR).

## Propriétés mesurées

| Propriété | Unité | Comment elle est obtenue | Sources |
|---|---|---|---|
| **Conversion, sélectivité, rendement, vitesse de production, TOF** `catalytic_performance` | % ; µmol/(g·h) ; s⁻¹ | Conversion = (n0 − n)/n0 ; sélectivité = n(produit)·νC/Σ ; TOF = vitesse molaire/nombre de sites (Boudart) ; préciser temps, conversion et base de normalisation. | R3, R1 |
| **Constante de vitesse apparente et ordre** `kinetics_fit` | min⁻¹ | Ajustement de ln(C0/C) = k·t (pseudo-premier ordre, Langmuir-Hinshelwood à faible concentration) ou d'une loi d'ordre n ; dépend du réacteur, de la dose et de l'éclairement. | R2 |
| **Énergie d'activation apparente** `activation_energy` | kJ/mol | Pente d'Arrhenius de ln k en fonction de 1/T en régime cinétique vérifié. | R5 |
| **Rendement quantique apparent** `apparent_quantum_yield` | % | Nombre de molécules converties (× nombre d'électrons requis) divisé par le nombre de photons incidents à la longueur d'onde donnée, mesuré par actinométrie ou radiométrie. | R4 |
| **Stabilité au recyclage ou en continu** `retention_stability` | % | Activité au cycle n ou après t heures rapportée à l'activité initiale, avec dosage de la lixiviation. | R1 |
| **Grandeurs d'activation (ΔH‡, ΔS‡) ou thermodynamiques de réaction** `thermodynamic_parameter` | kJ/mol | Ajustement d'Eyring ou de van't Hoff sur des constantes mesurées à plusieurs températures. | R1 |

## Réglages

### Essentiels (17)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Réacteur (lot agité, autoclave, lit fixe, photoréacteur : géométrie, matériau, fenêtre, distance à la lampe)**<br/>`reactor_type` |  | instrument | En lit fixe on mesure une conversion en fonction du temps de contact, en lot une évolution dans le temps ; en photocatalyse, la géométrie (épaisseur de suspension, fenêtre en quartz ou en verre, distance) fixe la fraction de photons absorbés. Kisch et Bahnemann soulignent qu'une vitesse photocatalytique dépend du réacteur et ne se compare pas d'un laboratoire à l'autre. | R1, R4 |
| **Masse ou dose de catalyseur (g/L en suspension, mg en lit fixe) et teneur en phase active**<br/>`catalyst_mass` | g/L | échantillon | La vitesse globale est proportionnelle à la masse tant que le régime est cinétique ; en photocatalyse, au-delà d'une dose optimale, la suspension diffuse la lumière et la vitesse sature. La teneur en phase active est nécessaire pour la normalisation par site. Citée dans 31 mesures v2 sur 37. | R5, R2 |
| **Prétraitement ou activation du catalyseur avant l'essai (réduction, calcination, séchage, conditionnement)**<br/>`pretreatment` |  | échantillon | Un catalyseur métallique supporté non réduit avant l'essai n'a pas la même phase active ; un photocatalyseur non lavé garde des résidus organiques qui se dégradent aussi. Vu hors grille dans 10 mesures v2. | R1 |
| **Concentration initiale du substrat ou composition de l'alimentation (pressions partielles)**<br/>`reactant_concentration` | mg/L | acquisition | La vitesse dépend de la concentration (ordre de réaction) ; un taux de dégradation de 95 % en 60 min n'a de sens qu'à concentration initiale donnée, et une concentration trop faible flatte le résultat. Citée dans 31 mesures v2 sur 37. | R2, R1 |
| **Solvant ou milieu réactionnel (eau, tampon, solvant organique) et additifs**<br/>`reaction_solvent`<br/>*seulement si : réaction en phase liquide* |  | acquisition | Le solvant change la solubilité des réactifs (O2, H2), la compétition à l'adsorption et la sélectivité ; en photocatalyse de H2, l'agent sacrificiel (méthanol, triéthanolamine) fournit les électrons et doit être traité comme un réactif. Vu hors grille dans 4 mesures v2. | R1 |
| **Oxydant ou co-réactif (H2O2, persulfate, TBHP, O2) : nature et quantité**<br/>`oxidant`<br/>*seulement si : réaction d'oxydation* |  | acquisition | En oxydation catalytique ou en procédé de type Fenton, l'oxydant est un réactif et sa quantité borne la conversion ; un essai sans oxydant (blanc) montre ce qui revient au catalyseur. Vu hors grille dans 12 mesures v2, c'est le réglage hors grille le plus fréquent de la technique. | R1 |
| **Volume réactionnel (ou débit et volume de lit en continu)**<br/>`reaction_volume` | mL | acquisition | Avec la masse et la concentration, il fixe la quantité de substrat par gramme de catalyseur et donc la vitesse spécifique ; en photocatalyse, le volume éclairé et le volume total peuvent différer. Cité dans 29 mesures v2 sur 37. | R2 |
| **Température de réaction (et sa mesure dans le milieu ou le lit)**<br/>`reaction_temperature` | °C | acquisition | La vitesse suit une loi d'Arrhenius ; en photocatalyse, la lampe échauffe le milieu de plusieurs degrés si le réacteur n'est pas thermostaté, ce qui accélère aussi la réaction en solution. Absente dans 14 mesures v2 sur 37. | R1, R2 |
| **Pression totale et pressions partielles (gaz, autoclave)**<br/>`reaction_pressure`<br/>*seulement si : réaction en phase gaz ou sous pression* | bar | acquisition | Pour une hydrogénation, une oxydation par O2 ou une réaction en phase gaz, la pression fixe la concentration du réactif gazeux et la vitesse ; elle manque souvent quand le gaz est « bullé ». | R1 |
| **Lit fixe : débit d'alimentation et vitesse spatiale (GHSV, WHSV) ou temps de contact**<br/>`space_velocity`<br/>*seulement si : réacteur à écoulement* | h⁻¹ | acquisition | En continu, la conversion dépend du temps de contact ; une conversion sans vitesse spatiale n'est pas une activité. Pour comparer des vitesses intrinsèques, il faut se placer à faible conversion (régime différentiel). | R1, R3 |
| **Durée de l'essai et instants de prélèvement**<br/>`reaction_time` | min | acquisition | La conversion et la sélectivité évoluent dans le temps (produits secondaires, désactivation) ; une valeur à un seul instant ne permet ni constante de vitesse ni comparaison. Absente dans 12 mesures v2 sur 37. | R2 |
| **Agitation (vitesse, type) en lot**<br/>`agitation` | rpm | acquisition | En suspension, une agitation insuffisante limite le transfert de matière vers les grains et la vitesse mesurée devient celle de la diffusion ; on le vérifie en montrant que la vitesse ne change plus quand on agite plus. Vu hors grille dans 8 mesures v2. | R5, R1 |
| **Photocatalyse : lampe (type, puissance électrique), spectre, filtres (coupure < 420 nm…), irradiance ou flux photonique au niveau de l'échantillon**<br/>`light_intensity`<br/>*seulement si : essai photocatalytique (sous lumière)* | mW/cm² | instrument | La vitesse photocatalytique est proportionnelle au flux de photons absorbés à faible éclairement ; la puissance électrique de la lampe ne dit rien de l'irradiance reçue. Un essai « sous lumière visible » sans filtre de coupure peut être dû aux UV de la lampe. Absente ou incomplète dans 19 mesures v2 sur 37 ; Hoque et Guzman et l'éditorial de Buriak et al. en font l'élément à déclarer en premier. | R2, R6, R4 |
| **Photocatalyse : durée d'équilibre d'adsorption à l'obscurité avant éclairement et quantité adsorbée**<br/>`dark_adsorption_time`<br/>*seulement si : essai photocatalytique* | min | acquisition | Un colorant adsorbé disparaît de la solution sans être dégradé ; sans équilibre d'adsorption à l'obscurité et sans le dire, une partie de la « dégradation » est de l'adsorption. La norme ISO 10678 prévoit ce conditionnement. | R7, R2 |
| **Essais témoins : sans catalyseur, sans lumière, support seul, sans oxydant, catalyseur de référence**<br/>`control_experiments` |  | acquisition | La photolyse directe d'un colorant, la décomposition thermique de H2O2 ou l'activité du support peuvent expliquer une partie de la conversion ; Bligaard et al. recommandent aussi un catalyseur de référence commun (P25 en photocatalyse) pour situer les résultats. | R1, R2, R6 |
| **Dosage (UV-visible et longueur d'onde, HPLC, GC, COT) et préparation des prélèvements (filtration, centrifugation)**<br/>`concentration_assay` |  | traitement des données | Le suivi par absorbance d'un colorant ne mesure que la disparition du chromophore, pas la minéralisation ; un intermédiaire absorbant à la même longueur d'onde fausse le taux. La filtration du prélèvement retire le catalyseur mais peut adsorber le substrat. Cité dans 33 mesures v2 sur 37. | R2, R7 |
| **Définition et formule des grandeurs (conversion, sélectivité sur base carbone, rendement, TOF, vitesse de production) et bilan carbone**<br/>`performance_metric_definition` |  | traitement des données | La sélectivité peut être calculée sur la base des produits détectés ou du réactif converti ; sans bilan carbone, une sélectivité de 100 % peut cacher des produits non détectés ou un dépôt de coke. Boudart définit la TOF par site et distingue le rendement spatio-temporel par site. | R3, R1 |

### Recommandés (8)

Notés seulement si l'article les donne.

| Réglage | Unité | Catégorie | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Photocatalyse : mesure du flux photonique (actinométrie, radiomètre, puissance-mètre) pour le rendement quantique apparent**<br/>`photon_flux_measurement` |  | étalonnage | Le rendement quantique apparent (molécules converties par photon incident) rend comparables des essais faits dans des réacteurs différents ; il exige un flux photonique mesuré à la longueur d'onde de l'essai. | R4, R2 |
| **pH du milieu (initial, ajusté, final)**<br/>`solution_ph` |  | acquisition | Le pH change la charge de surface du catalyseur et la spéciation du substrat, donc l'adsorption et la vitesse ; il évolue pendant une dégradation. Vu hors grille dans 3 mesures v2. | R2 |
| **Vérification du régime cinétique (critère de Madon-Boudart, variation de taille de grain ou d'agitation, critère de Weisz-Prater)**<br/>`transport_limitation_test` |  | acquisition | Une vitesse limitée par le transfert de matière ou de chaleur n'est pas une propriété du catalyseur ; Madon et Boudart montrent que la vitesse par site doit rester la même pour des catalyseurs de teneurs différentes. Rarement fait dans les articles de matériaux, il est indispensable pour une TOF. | R5, R3 |
| **Photocatalyse : pièges à espèces actives (nature, concentration)**<br/>`radical_scavenger` | mM | acquisition | Les pièges (isopropanol pour •OH, benzoquinone pour O2•−, EDTA pour les trous) servent à identifier l'espèce active ; leur concentration et l'absence d'effet propre (absorption de lumière, réaction directe) doivent être données. Vu hors grille dans 2 mesures v2. | R2 |
| **Étalon interne et étalonnage des produits (GC, HPLC)**<br/>`internal_standard` |  | étalonnage | La conversion et la sélectivité tirées de l'aire des pics exigent des facteurs de réponse étalonnés ; un étalon interne corrige les variations d'injection. Vu hors grille dans 4 mesures v2. | R1 |
| **Comptage des sites pour la TOF (chimisorption, dispersion, teneur métallique par ICP, titrage)**<br/>`active_site_quantification` | µmol/g | traitement des données | La TOF dépend entièrement du nombre de sites supposé : rapportée au métal total, elle sous-estime l'activité par site de surface ; rapportée à une dispersion mesurée, elle s'en approche. La méthode de comptage doit être dite. | R3, R1 |
| **Recyclage : récupération du catalyseur, lavage, séchage ou recalcination entre cycles, nombre de cycles, perte de masse**<br/>`regeneration_procedure` |  | acquisition | Une activité stable sur cinq cycles n'a de sens que si la masse récupérée et le traitement entre cycles sont dits ; la lixiviation de la phase active (dosage du filtrat, test de filtration à chaud) distingue catalyse hétérogène et homogène. | R1 |
| **Nombre d'essais répétés et barres d'erreur**<br/>`replicates` |  | acquisition | Les vitesses photocatalytiques varient de plusieurs pour-cent d'un essai à l'autre (position de la lampe, vieillissement) ; Hoque et Guzman comptent la reproductibilité parmi les quatre éléments à rapporter. | R2 |

<details>
<summary>Ce que chaque source apporte (7)</summary>

- **R1** : Perspective sur la comparaison équitable des catalyseurs (hétérogènes, moléculaires, électrocatalyse) : mesures en régime cinétique, normalisation par site, matériaux de référence, documentation et partage des données.
- **R2** : Liste des éléments à déclarer en photocatalyse : caractérisation du matériau, évaluation de l'activité (source, irradiance, géométrie, témoins), stabilité et reproductibilité, mécanisme ; relève les incohérences courantes de la littérature.
- **R3** : Définit la fréquence de rotation (TOF, s−1) rapportée au nombre de sites et la distingue du rendement spatio-temporel par site ; souligne que le comptage des sites doit être explicite.
- **R4** : Plaide pour comparer des rendements quantiques apparents (molécules converties par photon incident) plutôt que des vitesses, qui dépendent du réacteur et de la lampe.
- **R5** : Critère de Madon-Boudart : la vitesse par site doit rester la même pour des catalyseurs de teneurs en phase active différentes, faute de quoi des limitations de transfert de chaleur ou de matière faussent la mesure.
- **R6** : Éditorial de revue fixant ce qu'un article de photocatalyse hétérogène doit déclarer (source lumineuse, essais témoins, rendement quantique) pour être évalué.
- **R7** : Essai normalisé de dégradation du bleu de méthylène sous UV : conditionnement à l'obscurité, irradiance UV fixée, suivi en absorbance ; exclut l'activité sous lumière visible.

</details>
