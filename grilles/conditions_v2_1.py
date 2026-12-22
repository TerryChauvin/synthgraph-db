"""G1 (méthode d'extraction v2.1, validé le 15/12/2026) : conditions « applicable si » des cases conditionnelles,
propriété phase_fraction, champ dans_vocabulaire rafraîchi.

    python3 -I grilles/conditions_v2_1.py      # grilles/mesures/*.json, vocabulaire.json, contexte_agents.md, pages .md

Idempotent. Une case conditionnelle dont la condition n'est pas remplie se déclare par une simple chaîne dans
`not_applicable` ; les autres « sans objet » demandent une raison (load.check_not_applicable).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "programmes"))
import vocab  # noqa: E402

TAILLE_IMG = "taille de particules mesurée sur les images"
COND = {
    "AFM": {"height_measurement_method": "hauteur ou épaisseur rapportée", "roughness_parameter": "rugosité rapportée"},
    "BET": {"dft_kernel": "distribution de pores calculée par DFT ou NLDFT", "bet_pressure_range": "surface BET rapportée",
            "isotherm_branch_used": "distribution de taille de pores rapportée",
            "total_pore_volume_p_p0": "volume poreux total rapporté"},
    "DLS_zeta": {"zeta_model": "potentiel zêta mesuré", "size_distribution_weighting": "taille hydrodynamique mesurée"},
    "EDS": {"conductive_coating": "échantillon non conducteur", "quantification_method": "teneurs quantitatives rapportées"},
    "FTIR": {"atr_crystal": "mode ATR"},
    "NMR": {"diffusion_time": "RMN de diffusion (DOSY, PFG)"},
    "PL": {"quantum_yield_method": "rendement quantique rapporté", "quantum_yield_standard": "rendement quantique rapporté",
           "lifetime_technique": "durée de vie de luminescence mesurée",
           "fitting": "durée de vie ou déconvolution de spectre rapportée",
           "detection_wavelength": "spectre d'excitation ou durée de vie mesuré",
           "concentration": "échantillon en solution ou en dispersion", "dispersant": "échantillon en solution ou en dispersion"},
    "Raman": {"fitting": "déconvolution ou rapport d'intensités (ID/IG…) rapporté"},
    "SAED": {"reference_pattern": "anneaux ou taches indexés"},
    "SAXS": {"size_weighting": "taille rapportée", "concentration": "échantillon en dispersion"},
    "SEM": {"particles_counted": TAILLE_IMG, "size_analysis_method": TAILLE_IMG, "size_descriptor": TAILLE_IMG},
    "TEM": {"particles_counted": TAILLE_IMG, "size_analysis_method": TAILLE_IMG, "size_descriptor": TAILLE_IMG},
    "UV_vis": {"reflectance_standard": "réflectance diffuse",
               "optical_path_length": "mesure en transmission d'une solution ou d'une dispersion",
               "concentration": "mesure en transmission d'une solution ou d'une dispersion",
               "band_gap_method": "bande interdite rapportée", "tauc_fit_range": "bande interdite rapportée"},
    "XAS": {"ft_window": "analyse EXAFS", "fitting": "analyse EXAFS ou combinaison linéaire",
            "reference_compounds": "comparaison à des composés de référence"},
    "XPS": {"fitting": "déconvolution des pics", "background_subtraction": "déconvolution ou quantification des pics",
            "relative_sensitivity_factors": "composition de surface quantitative rapportée"},
    "XRD": {"incidence_angle": "DRX en incidence rasante (film)",
            "instrument_standard": "taille de cristallite ou paramètres de maille rapportés",
            "instrumental_broadening_correction": "taille de cristallite rapportée",
            "crystallite_size_method": "taille de cristallite rapportée", "scherrer_constant": "taille de cristallite par Scherrer",
            "profile_fitting": "affinement ou ajustement de profil (Rietveld, Le Bail, Pawley)",
            "phase_quantification_method": "fractions de phase rapportées"},
    "adsorption_test": {"fitting": "modèle d'isotherme ou de cinétique ajusté"},
    "catalytic_test": {"dark_adsorption_time": "essai photocatalytique", "oxidant": "réaction d'oxydation",
                       "reaction_pressure": "réaction en phase gaz ou sous pression", "space_velocity": "réacteur à écoulement",
                       "reaction_solvent": "réaction en phase liquide"},
    "chromatography_ms": {"ionization_mode": "détection par spectrométrie de masse", "mrm_transitions": "MS/MS en mode MRM"},
    "density_porosimetry": {"mercury_contact_angle_surface_tension": "porosimétrie au mercure",
                            "pressure_range": "porosimétrie au mercure"},
    "device_test": {"jv_scan_protocol": "dispositif caractérisé par courbe J-V (cellule solaire, diode)",
                    "emission_collection_geometry": "dispositif émetteur de lumière",
                    "analyte_exposure_protocol": "capteur", "cycling_protocol": "dispositif cyclé (batterie, supercondensateur)",
                    "illumination": "dispositif photoactif"},
    "electrochemistry": {"reference_conversion": "potentiels convertis vers une autre référence (RHE…)",
                         "capacity_calculation_basis": "capacité ou capacitance rapportée",
                         "activity_normalization": "activité électrocatalytique rapportée",
                         "cycling_protocol": "cyclage ou essai de stabilité", "current_density": "mesure galvanostatique",
                         "scan_rate": "voltampérométrie", "active_mass_loading": "électrode à matériau actif déposé",
                         "electrode_formulation": "électrode à matériau actif déposé"},
    "elemental_analysis": {"digestion": "analyse en solution (ICP, AAS)"},
    "impedance_spectroscopy": {"fitting": "circuit équivalent ajusté"},
    "magnetometry": {"zfc_fc_protocol": "courbes ZFC/FC mesurées"},
    "mechanical_test": {"indentation_load": "indentation ou dureté", "indenter_geometry": "indentation ou dureté",
                        "loading_rate": "essai de traction, compression ou flexion",
                        "strain_measurement": "essai de traction, compression ou flexion",
                        "thickness_used": "film ou revêtement"},
    "microwave_vna": {"reflection_loss_model": "perte par réflexion rapportée",
                      "filler_loading": "matériau dispersé dans une matrice"},
    "optical_microscopy": {"particles_counted": TAILLE_IMG, "size_analysis_method": TAILLE_IMG},
    "profilometry": {"stylus_tip_radius": "profilomètre à stylet", "objective": "profilomètre optique",
                     "step_height_preparation": "épaisseur mesurée sur une marche",
                     "roughness_parameter": "rugosité rapportée", "filter_cutoff": "rugosité rapportée"},
    "rheometry": {"strain_amplitude": "mesure oscillatoire"},
    "total_scattering_pdf": {"fitting": "modèle structural affiné"},
    "vapor_adsorption_test": {"carrier_gas_flow": "mesure dynamique (courbe de percée)",
                              "regeneration_procedure": "cycles d'adsorption et de désorption"},
    "calculation": {"kpoint_mesh": "calcul périodique", "md_protocol": "dynamique moléculaire",
                    "pseudopotential": "calcul DFT à pseudopotentiels"},
}
# cases d'action conditionnelles (load.slots_v21 lit `cases_v21_if`)
COND_ACTION = {"add": {"addition_rate": "ajout d'un liquide ou d'une solution"},
               "disperse": {"power": "dispersion par ultrasons ou mécanique à puissance réglable"}}


def main():
    v = vocab.charger_officiel()
    idx = {(e["type"], e["nom"]): e for e in v["entrees"]}
    n = 0
    for tech, conds in COND.items():
        f = ROOT / "grilles" / "mesures" / f"{tech}.json"
        j = json.loads(f.read_text(encoding="utf-8"))
        noms = {r["nom"] for r in j["reglages"]}
        for s in conds:
            if s not in noms:
                raise SystemExit(f"{tech} : réglage {s} absent de la grille")
        for r in j["reglages"]:
            r["dans_vocabulaire"] = ("reglage", r["nom"]) in idx
            if r["nom"] == "conductive_coating":   # l'article peut toujours dire s'il a métallisé : pas de condition
                r.pop("applicable_if", None)
            if r["nom"] in conds and r.get("applicable_if") != conds[r["nom"]]:
                r["applicable_if"] = conds[r["nom"]]
                n += 1
        f.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for r in idx[("technique", tech)].get("reglages_v21") or []:
            if r["nom"] == "conductive_coating":
                r.pop("applicable_if", None)
            if r["nom"] in conds:
                r["applicable_if"] = conds[r["nom"]]
    for f in sorted((ROOT / "grilles" / "methodes").glob("*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        for p in j["parametres"]:
            p["dans_vocabulaire"] = ("parametre", p["nom"]) in idx
        f.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for a, conds in COND_ACTION.items():
        e = idx[("action", a)]
        assert all(c in e["cases_v21"] for c in conds), a
        e["cases_v21_if"] = conds
    if ("propriete", "phase_fraction") not in idx:
        e = {"type": "propriete", "nom": "phase_fraction",
             "definition": "Fraction d'une phase cristalline dans l'échantillon (massique, molaire ou volumique), "
                           "issue d'un affinement Rietveld ou d'une autre quantification ; suffixe = phase (phase_fraction_anatase).",
             "synonymes": ["phase fraction", "phase content", "weight fraction", "rietveld phase fraction"],
             "techniques": ["XRD", "neutron_diffraction", "Raman"]}
        v["entrees"].append(e)
    v["note"] = v.get("note", "") + " ; G1 du 15/12/2026 : conditions applicable_if, phase_fraction"
    vocab.OFFICIEL.write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{n} conditions posées")
    vocab.cmd_contexte()
    subprocess.run([sys.executable, "-I", str(ROOT / "grilles" / "rendre.py")], check=True)


if __name__ == "__main__":
    main()
