"""grilles/parametres_communs.md : paramètres et réglages présents dans au moins deux grilles, et lesquelles.

Appelé par rendre.py.
"""
import collections
import json
import re
from pathlib import Path

# Nom français court de chaque paramètre partagé (les libellés des grilles sont propres à chaque méthode).
FR = dict(l.split("=", 1) for l in """temperature=Température
atmosphere=Atmosphère (air, azote, argon, vide…)
duration=Durée
molar_concentration=Concentration molaire
precursor_identity=Identité du précurseur
sample_preparation=Préparation de l'échantillon à mesurer
measurement_temperature=Température de mesure
solvent=Solvant
wash_solvent=Solvant de lavage
heating_rate=Vitesse de chauffe
stirring_speed=Vitesse d'agitation
replicates=Nombre de mesures répétées
ph=pH
calibration=Étalonnage
cooling=Refroidissement
reactor_type=Type de réacteur ou de récipient
instrument_model=Appareil (marque et modèle)
repetitions=Nombre de répétitions d'une opération
fitting=Ajustement des spectres ou des courbes
substrate=Substrat
gas_flow=Débit de gaz
software=Logiciel
addition_order=Ordre d'ajout
molar_ratio=Rapport molaire
pressure=Pression
mass=Masse de solide
centrifuge_speed=Vitesse de centrifugation
reagent_purity=Pureté des réactifs
power=Puissance
drying_mode=Mode de séchage
detector=Détecteur
addition_rate=Débit d'ajout
dimension=Dimension d'un équipement
addition_mode=Mode d'ajout
exposure_time=Temps d'exposition ou d'acquisition
volume=Volume
instrument_standard=Étalon de contrôle de l'appareil
substrate_cleaning=Prétraitement du substrat
distance=Distance
scan_range=Plage de balayage
mass_concentration=Concentration massique
frequency=Fréquence
growth_modifier=Additif de croissance ou de forme
sample_mass=Masse d'échantillon
pretreatment=Prétraitement avant mesure
blank_reference=Blanc ou fond de référence
solution_ph=pH de la solution d'essai
specimen_geometry=Géométrie de l'éprouvette
sample_container=Porte-échantillon ou cellule
mass_ratio=Rapport massique
thickness=Épaisseur
dispersant=Milieu ou agent de dispersion
agitation=Agitation pendant l'essai
spectral_resolution=Résolution spectrale
number_of_scans=Nombre d'acquisitions accumulées
volume_ratio=Rapport volumique
capping_agent=Stabilisant ou agent de forme
deposition_rate=Vitesse de dépôt
humidity=Humidité
potential_current=Potentiel ou courant imposé
antisolvent=Anti-solvant
concentration=Concentration (nom général)
accelerating_voltage=Tension d'accélération
particles_counted=Nombre de particules mesurées
equilibration_interval=Critère d'équilibre
concentration_assay=Méthode de dosage
internal_standard=Étalon interne
calibration_reference=Référence d'étalonnage
scan_step=Pas ou vitesse de balayage
radiation=Rayonnement
irradiation=Source de lumière
wash_endpoint=Critère de fin de lavage
water_content=Teneur en eau
pulse_parameters=Paramètres d'impulsion
residence_time=Temps de séjour
precipitant_agent=Agent précipitant
fill_fraction=Taux de remplissage
ligand_concentration=Quantité de ligand
flow_rate=Débit de liquide
crucible_material=Matière du creuset
magnification=Grossissement
size_analysis_method=Méthode de mesure de la taille
size_descriptor=Grandeur de taille mesurée
adsorbate=Espèce adsorbée
pressure_range=Plage de pression
carrier_gas_flow=Gaz porteur et son débit
regeneration_procedure=Régénération entre deux cycles
test_medium=Milieu d'essai
solution_volume=Volume de solution d'essai
excitation_wavelength=Longueur d'onde d'excitation
laser_power=Puissance du laser
active_area=Surface active
beamline=Ligne de lumière ou source
thickness_used=Épaisseur utilisée dans le calcul
spectral_processing=Traitement du spectre
reducing_agent=Agent réducteur
heating_device=Mode de chauffage
parent_material=Matériau de départ
liquid_solid_ratio=Rapport liquide / solide
base_pressure=Pression de base
precursor_source_temperature=Température de la source de précurseur
precipitant_concentration=Concentration de l'agent précipitant
molar_ratio_h2o_precursor=Rapport eau / précurseur
substrate_bias=Polarisation du substrat
structure_directing_agent=Agent structurant
separation_mode=Mode de séparation du solide
temperature_measurement_method=Façon de mesurer la température
modulator=Modulateur
autoclave_volume=Volume de l'autoclave
cell_configuration=Montage de la cellule électrochimique
counter_electrode=Contre-électrode
reference_electrode=Électrode de référence
electrolyte_composition=Composition de l'électrolyte
areal_density=Masse déposée par surface
storage_conditions=Conservation du produit
target_composition=Composition de la cible
laser_fluence=Fluence du laser
molar_ratio_template_precursor=Rapport gabarit / précurseur
template_removal_method=Retrait du gabarit
degassing=Dégazage
mixing_method=Mode de mélange
electron_dose=Dose d'électrons
fields_of_view=Nombre d'images et de zones
size_statistic_reported=Statistique de taille rapportée
analysis_model=Modèle d'analyse
adsorbent_dose=Dose d'adsorbant
reaction_temperature=Température de l'essai
reaction_time=Durée de l'essai
temperature_range=Plage de température
takeoff_angle=Angle d'émergence
working_distance=Distance de travail
beam_current=Courant de sonde
conductive_coating=Métallisation
analysis_area=Zone analysée
wavelength_range=Plage de longueurs d'onde
excitation_repetition_rate=Cadence des impulsions d'excitation
contact_time=Temps de contact
concentration_range=Gamme de concentrations
standard=Norme suivie
tested_material_dose=Dose de matériau testé
frequency_range=Plage de fréquences
device_architecture=Architecture du dispositif
applied_potential=Potentiel appliqué
cycling_protocol=Protocole de cyclage
injection_volume=Volume injecté
field_range=Plage de champ magnétique
chamber_pressure=Pression de la chambre
objective=Objectif du microscope
scan_size=Taille de la zone balayée
image_processing=Traitement de l'image
roughness_parameter=Paramètre de rugosité
probe_gas=Gaz sonde
xray_tube_voltage_current=Tension et courant du tube à rayons X
background_subtraction=Soustraction du fond
electrode_contacts=Contacts électriques
wavenumber_range=Plage de nombres d'onde
reference_pattern=Fiche de référence pour identifier les phases
profile_fitting=Affinement du diagramme
sample_to_detector_distance=Distance échantillon-détecteur""".splitlines())
KIND = {"methodes": "parametres", "mesures": "reglages"}


def court(d):
    return re.split(r"\s*\(|\s*:\s", d.get("nom_fr") or d["nom"])[0]


def main(src, out):
    pres = collections.defaultdict(lambda: collections.defaultdict(dict))  # nom -> famille -> grille -> essentiel ?
    nom = {}
    for k, cle in KIND.items():
        for f in sorted((src / k).glob("*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            nom[d["nom"]] = court(d)
            for p in d[cle]:
                g = pres[p["nom"]][k]
                g[d["nom"]] = g.get(d["nom"], False) or p["niveau"] == "essentiel"
    n = lambda x, k=None: len(pres[x][k]) if k else sum(len(v) for v in pres[x].values())
    communs = sorted((x for x in pres if n(x) > 1), key=lambda x: (-n(x), x))
    assert set(communs) <= set(FR), set(communs) - set(FR)
    deux = [x for x in communs if all(n(x, k) for k in KIND)]

    def liens(x, k):
        G = pres[x][k]
        f = lambda g: f"[{nom[g]}]({k}/{g}.md)"
        ess, rec = [f(g) for g in G if G[g]], [f(g) for g in G if not G[g]]
        return "<br/>".join(t for t in ((f"**Essentiel** ({len(ess)}) : " + ", ".join(ess)) if ess else "", (f"**Recommandé** ({len(rec)}) : " + ", ".join(rec)) if rec else "") if t)

    def table(noms, ks):
        L = ["| Paramètre | Grilles | Où il est présent |", "|---|---|---|"]
        for x in noms:
            ou = "<br/>".join((f"*{'Méthodes' if k == 'methodes' else 'Mesures'}* : " if len(ks) > 1 else "") + liens(x, k) for k in ks if n(x, k))
            L.append(f"| **{FR[x]}**<br/>`{x}` | {n(x)} | {ou} |")
        return L + [""]
    haut = [x for x in communs if n(x) >= 10]
    L = ["# Les paramètres communs", "", "[Accueil des grilles](README.md) · [Grilles de méthode](methodes/README.md) · [Grilles de mesure](mesures/README.md)", "",
         "Certains paramètres reviennent dans plusieurs grilles, sous **le même nom**. C'est ce qui permet de comparer deux synthèses faites par des méthodes différentes.", "",
         "| Noms de paramètres et de réglages | Nombre |", "|---|---|", f"| Présents dans une seule grille | {len(pres) - len(communs)} |",
         f"| **Communs à au moins deux grilles** | **{len(communs)}** |", f"| Total | {len(pres)} |", "",
         f"Parmi les communs, {len(deux)} servent à la fois dans des grilles de méthode et dans des grilles de mesure.", "",
         "## Les plus partagés", "", f"Les {len(haut)} noms présents dans au moins 10 grilles.", "",
         "| Paramètre | Grilles de méthode | dont essentiel | Grilles de mesure | dont essentiel |", "|---|---|---|---|---|"]
    for x in haut:
        L.append(f"| **{FR[x]}** `{x}` | " + " | ".join(f"{n(x, k) or '–'} | {sum(pres[x][k].values()) if n(x, k) else '–'}" for k in KIND) + " |")
    L += ["", "Un paramètre commun garde le même sens, mais **sa raison change selon la grille**. La température d'un séchage ne joue pas le même rôle que celle d'un autoclave : la page de chaque grille l'explique.", "", "## Où chaque paramètre est présent", ""]
    for titre, noms, ks in ((f"Communs aux méthodes et aux mesures ({len(deux)})", deux, list(KIND)),
                            ("Communs à plusieurs grilles de méthode", [x for x in communs if x not in deux and n(x, "methodes")], ["methodes"]),
                            ("Communs à plusieurs grilles de mesure", [x for x in communs if x not in deux and n(x, "mesures")], ["mesures"])):
        if "(" not in titre:
            titre += f" ({len(noms)})"
        L += ["<details>", f"<summary><b>{titre}</b></summary>", ""] + table(noms, ks) + ["</details>", ""]
    (out / "parametres_communs.md").write_text("\n".join(L), encoding="utf-8")
    print(len(pres), "noms,", len(communs), "communs,", len(deux), "aux deux,", len(haut), "dans 10 grilles ou plus")

