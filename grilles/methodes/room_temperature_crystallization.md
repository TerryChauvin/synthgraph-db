<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/room_temperature_crystallization.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/room_temperature_crystallization.md">Español</a></p>

# Cristallisation en solution à l'ambiante (MOF, COF, polymères de coordination)

`room_temperature_crystallization` · [Retour aux grilles de méthode](README.md)

> Un réseau cristallin (MOF, COF) se forme par simple mélange des solutions, à 40 °C au plus.

| Fiche de la grille | |
|---|---|
| **Statut** | ⚪ À rédiger |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | liste de départ créée le 14/12/2026, sans texte ni sources vérifiées |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 8 essentiels, 2 recommandés |
| **Sources** | aucune |

## Explication

Cristallisation d'un réseau de coordination ou covalent par simple mélange des précurseurs en solution, à une température d'au plus 40 °C, sans enceinte fermée (ZIF-8 ou HKUST-1 à l'ambiante, COF à l'interface).

**Ce que la grille couvre.** Inclus : mélange direct, diffusion lente, interface liquide-liquide, avec ou sans modulateur. Exclus : la synthèse en autoclave (solvothermal), le chauffage à reflux (solution_reflux), l'auto-assemblage de tensioactifs (self_assembly).

**Étapes habituelles** : `dissolve`, puis `mix`, puis `add`, puis `age`, puis `stir`.

## Paramètres

### Essentiels (8)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Sel métallique et état d'hydratation**<br/>`metal_precursor` |  | dissolve | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Ligand organique**<br/>`linker` |  | dissolve | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Rapport molaire métal / ligand**<br/>`metal_linker_ratio` | mol/mol | mix | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Modulateur (acide monocarboxylique, base) et quantité**<br/>`modulator` | équivalents | add | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Solvant ou mélange**<br/>`solvent` |  | dissolve | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Concentration des précurseurs**<br/>`molar_concentration` | mol/L | mix | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Température de cristallisation**<br/>`temperature` | °C | age | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Durée de cristallisation**<br/>`duration` | h | age | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |

### Recommandés (2)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Ordre d'ajout des solutions**<br/>`addition_order` |  | add | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Agitation pendant la cristallisation**<br/>`stirring_speed` | rpm | stir | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
