<!-- langues --><p align="center"><a href="../../docs/en/grids/methods/physical_activation.md">English</a> · <b>Français</b> · <a href="../../docs/es/grids/methods/physical_activation.md">Español</a></p>

# Activation physique (CO2, vapeur d'eau)

`physical_activation` · [Retour aux grilles de méthode](README.md)

> Du CO2 ou de la vapeur d'eau creuse des pores dans un carbone à haute température, sans agent chimique.

| Fiche de la grille | |
|---|---|
| **Statut** | ⚪ À rédiger |
| **Validée par** | personne pour l’instant |
| **Rédigée par** | liste de départ créée le 14/12/2026, sans texte ni sources vérifiées |
| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |
| **Contenu** | 5 essentiels, 2 recommandés |
| **Sources** | aucune |

## Explication

Développement de la porosité d'un carbone par gazéification partielle sous un gaz oxydant (CO2, vapeur d'eau, air) à haute température, sans agent chimique.

**Ce que la grille couvre.** Inclus : activation au CO2, à la vapeur, à l'air, et l'étape physique d'une activation combinée. Exclus : l'activation par KOH, ZnCl2, H3PO4 (chemical_activation) et la carbonisation seule (pyrolysis_carbonization).

**Étapes habituelles** : `activate`, puis `heat`.

## Paramètres

### Essentiels (5)

Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Gaz oxydant (CO2, H2O, air) et pureté**<br/>`activating_gas` |  | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Débit du gaz**<br/>`gas_flow` | mL/min | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Température d'activation**<br/>`temperature` | °C | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Durée d'activation**<br/>`duration` | h | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Vitesse de chauffe**<br/>`heating_rate` | °C/min | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |

### Recommandés (2)

Notés seulement si l'article les donne.

| Paramètre | Unité | Étape | Pourquoi il compte | Sources |
|---|---|---|---|---|
| **Atmosphère inerte pendant la montée et le refroidissement**<br/>`purge_atmosphere` |  | heat | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |
| **Masse de précurseur traitée**<br/>`sample_mass` | g | activate | À rédiger et à sourcer (grille créée par la décision v2.1). | aucune |

## Résultats à relever sur le produit

- Taux de combustion (burn-off) `burn_off` (% massique)
