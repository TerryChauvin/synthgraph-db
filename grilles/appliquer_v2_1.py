"""Applique aux grilles JSON les décisions v2.1 validées par l'utilisateur le 14/12/2026.

    python3 -I grilles/appliquer_v2_1.py          # modifie grilles/methodes/*.json et grilles/mesures/*.json
    python3 -I grilles/rendre.py                  # puis régénérer les pages .md

Décisions : grilles/A_TRANCHER.md (section « Décisions du 14/12/2026 »). Idempotent : relancer ne change rien
(le bilan n'est réécrit que s'il y a des changements). Bilan : grilles/journaux/v2_1_application.md.
"""
import json
import re
from pathlib import Path

G = Path(__file__).resolve().parent
LOG = []
DATE = "2026-12-14"


def log(grille, msg):
    LOG.append(f"- `{grille}` : {msg}")


# ------------------------------------------------------------------ tables de décision
# T6 (point 9) : doublons fusionnés ; 21 : un seul nom de réacteur
REN_PARAM = {"base_concentration": "precipitant_concentration",
             "template_or_additive": "structure_directing_agent",
             "vessel_type": "reactor_type", "furnace_type": "reactor_type", "flow_reactor_type": "reactor_type"}
# T3 (points 6, 14, 23) : grandeurs mesurées sur le produit -> résultats attendus
VERS_RESULTATS = {"yield", "actual_metal_loading", "exchange_degree", "conversion_degree", "mass_loss",
                  "growth_per_cycle"}
# T2 (point 24) : pas d'action laser_ablate (laser_ablation est une méthode) -> irradiate
REN_ETAPE = {"laser_ablate": "irradiate"}
# T5 / 40 : réglages de mesure renommés, par technique
REN_REGL = {
    ("BET", "calculation_constant"): "molecular_cross_section",
    ("XRD", "calculation_constant"): "scherrer_constant",
    ("PL", "light_source"): "excitation_source",
    ("EPR", "light_source"): "in_situ_irradiation",
    ("Raman", "magnification"): "objective_magnification",
    ("DLS_zeta", "method"): "scattering_mode",
    ("density_porosimetry", "method"): "density_principle",
    ("electrical_measurement", "method"): "probe_configuration",
    ("profilometry", "method"): "profilometer_principle",
    ("SBF_immersion", "analysis_method"): "apatite_detection",
    ("vapor_adsorption_test", "analysis_method"): "uptake_detection",
    ("adsorption_test", "analysis_method"): "concentration_assay",
    ("catalytic_test", "analysis_method"): "concentration_assay",
    ("release_test", "analysis_method"): "concentration_assay",
    ("membrane_filtration", "analysis_method"): "concentration_assay",
}
# 30 : microscope hôte de l'EDS -> lien vers la mesure MEB/MET (champ linked_measurement)
RETIRER_REGL = {("EDS", "host_microscope")}
# 42 : ATG renommée
REN_TECH = {"TGA": "thermal_analysis"}
# 28 : pas de pdf_fit ; rietveld_fit devient structure_fit
REN_PROP = {"rietveld_fit": "structure_fit"}
# T7 : écritures d'unités unifiées (même grandeur)
UNITES = {"tr/min": "rpm", "mg/cm2": "mg/cm²", "cm−1": "cm⁻¹", "Å−1": "Å⁻¹", "W/cm2": "W/cm²",
          "mW/cm2": "mW/cm²", "% en masse": "% massique", "jour": "j", "jours": "j"}
MOLAIRE = re.compile(r"^(mol/L|mmol/L|µmol/L|mol/kg|µmol/L ou mmol/L)$")
MASSIQUE = re.compile(r"^(% massique|mg/mL|g/L|% massique ou g/mL)$")
# T7 : paramètres qualitatifs, l'unité est retirée (une quantité éventuelle va dans un autre paramètre)
QUALITATIFS = {"precursor_identity", "solvent", "substrate", "capping_agent", "dispersant", "precipitant_agent",
               "pretreatment", "sample_preparation", "sample_container", "detector", "calibration",
               "blank_reference", "internal_standard", "instrument_standard", "spectral_processing", "irradiation"}
# T1 (points 10, 20, 39) : essentiels sous condition, texte de la condition
APPLICABLE_SI = {
    ("flow_synthesis", "segmentation_fluid"): "écoulement segmenté (gouttes ou bouchons)",
    ("reverse_microemulsion", "cosurfactant"): "microémulsion à quatre constituants",
    ("catalytic_test", "light_source"): "essai photocatalytique (sous lumière)",
    ("catalytic_test", "light_intensity"): "essai photocatalytique (sous lumière)",
    ("chromatography_ms", "mobile_phase"): "chromatographie liquide",
    ("electrochemistry", "rotation_rate"): "électrode tournante (RDE, RRDE)",
    ("electrical_measurement", "magnetic_field"): "mesure d'effet Hall",
    ("release_test", "membrane_cutoff"): "libération à travers un sac de dialyse",
    ("graphite_oxidation", "dimension"): "purification par dialyse",
    ("EPR", "in_situ_irradiation"): "RPE sous irradiation (photo-RPE)",
    ("NMR", "mas_spinning_rate"): "RMN du solide en rotation à l'angle magique",
    ("adsorption_test", "flow_rate"): "essai en colonne (lit fixe)",
    ("electrospinning", "collector_rotation_speed"): "collecteur tournant",
    ("thermal_decomposition", "crucible_type"): "régime à l'état solide",
    ("calculation", "hubbard_u"): "calcul DFT+U",
}
# T1 : condition écrite dans le libellé
COND_RE = re.compile(r"\((?:si |s'il |le cas échéant)[^)]*\)|^(?:Si |En cas de )[^:,]+|le cas échéant")
# 18 / 36 : types de référence
RECO = re.compile(r"IUPAC|ICTAC|Recommendation|nomenclature|guidelines|Terminology", re.I)
NOTE = re.compile(r"Application Note|Quantum Design|Shimadzu|Malvern|Micromeritics|Note technique|Technical Note", re.I)
NORME = re.compile(r"\bISO\b|ASTM|\bDIN\b|\bIEC\b|\bEN \d|\bJIS\b|\bUSP\b|OECD|ICH Q|EPA|SANTE/")


def ref_type(r):
    t, c = r.get("type"), r.get("citation", "")
    if t != "norme":
        return t
    if NOTE.search(c):
        return "note_technique"
    if NORME.search(c):
        return "norme"
    if re.search(r"Catalog|Neutron News|tables", c):
        return "handbook"
    return "recommandation"


def commun(j, items):
    """T8 : paramètre sans source marqué ; références orphelines retirées ; 18 : types de référence."""
    nom = j["nom"]
    for r in j["references"]:
        t = ref_type(r)
        if t != r["type"]:
            log(nom, f"référence {r['id']} : type {r['type']} -> {t}")
            r["type"] = t
    texte = json.dumps({k: v for k, v in j.items() if k != "references"}, ensure_ascii=False)
    garde = []
    for r in j["references"]:
        if re.search(r"\b" + re.escape(r["id"]) + r"\b", texte):
            garde.append(r)
        else:
            log(nom, f"référence orpheline {r['id']} retirée ({r['citation'][:60]}…)")
    j["references"] = garde
    for p in items:
        if not p.get("sources") and not p.get("sans_source"):
            log(nom, f"{p['nom']} : marqué sans source")
            p["sans_source"] = True


def unite(nom_grille, p):
    if p.get("unite") in UNITES:
        p["unite"] = UNITES[p["unite"]]
    if p["nom"] in QUALITATIFS and p.get("unite"):
        log(nom_grille, f"{p['nom']} : unité {p['unite']!r} retirée (paramètre qualitatif, T7)")
        p["unite"] = None
    n, u = p["nom"], p.get("unite") or ""
    nouveau = None
    if n == "concentration" and MOLAIRE.match(u):
        nouveau = "molar_concentration"
    elif n == "concentration" and MASSIQUE.match(u):
        nouveau = "mass_concentration"
    elif n == "centrifuge_speed" and u == "g":
        nouveau = "centrifuge_rcf"
    elif n == "atmosphere" and "HR" in u:
        nouveau, p["unite"] = "relative_humidity", "%"
    elif n == "deposition_rate" and "cycle" in u:
        nouveau = "growth_per_cycle"
    elif n == "light_source" and u:
        nouveau = "light_intensity"
    if nouveau:
        log(nom_grille, f"{n} ({u}) -> {nouveau} (T7)")
        p["nom"] = nouveau


def condition(nom, p):
    cond = APPLICABLE_SI.get((nom, p["nom"]))
    if not cond:
        m = COND_RE.search(p["libelle"])
        cond = m.group(0).strip("() ") if m else None
    if cond and p.get("applicable_if") != cond:
        p["applicable_if"] = cond
        log(nom, f"{p['nom']} : applicable si « {cond} » (T1)")


def ecrire(f, j):
    f.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def methode(f):
    j = json.loads(f.read_text(encoding="utf-8"))
    nom, params, res = j["nom"], [], list(j.get("resultats_attendus") or [])
    for p in j["parametres"]:
        if p["nom"] in REN_PARAM:
            log(nom, f"{p['nom']} -> {REN_PARAM[p['nom']]} (T6/21)")
            p["nom"] = REN_PARAM[p["nom"]]
        if nom == "impregnation" and p["nom"] == "volume_ratio":
            log(nom, "volume_ratio -> pore_volume_ratio (22)")
            p["nom"], p["unite"] = "pore_volume_ratio", "sans unité"
        if p.get("etape") in REN_ETAPE:
            p["etape"] = REN_ETAPE[p["etape"]]
        unite(nom, p)
        if p["nom"] in VERS_RESULTATS:
            log(nom, f"{p['nom']} déplacé en résultat attendu (T3)")
            res.append({k: p[k] for k in ("nom", "libelle", "unite", "justification", "sources") if k in p})
            continue
        condition(nom, p)
        params.append(p)
    # 12 : recommandations ICTAC transposées -> recommandé, source marquée transposée
    ictac = {r["id"] for r in j["references"] if "ICTAC" in r["citation"]}
    for p in params:
        src = set(p.get("sources") or [])
        if src and src <= ictac and p["niveau"] == "essentiel":
            p["niveau"] = "recommande"
            log(nom, f"{p['nom']} : essentiel -> recommandé (source ICTAC transposée, 12)")
        if src & ictac and not p.get("source_transposee"):
            p["source_transposee"] = True
    # 11 : décomposition thermique, régime en paramètre essentiel
    if nom == "thermal_decomposition" and not any(p["nom"] == "decomposition_regime" for p in params):
        params.insert(0, {"nom": "decomposition_regime", "libelle": "Régime : en solution (solvant chaud, ligands) ou à l'état solide",
                          "unite": None, "niveau": "essentiel", "etape": "heat",
                          "justification": "Les deux régimes n'ont pas les mêmes paramètres : solvant, ligands et injection en solution ; masse, creuset et débit de gaz à l'état solide. Le régime décide des cases qui s'appliquent (attribut applicable_if).",
                          "sources": [], "sans_source": True, "dans_vocabulaire": False})
        log(nom, "decomposition_regime ajouté (11)")
        for p in params:
            if p["nom"] in ("crucible_type", "gas_flow", "mass") and not p.get("applicable_if"):
                p["applicable_if"] = "régime à l'état solide"
            if p["nom"] in ("solvent", "ligand", "injection_temperature", "capping_agent") and not p.get("applicable_if"):
                p["applicable_if"] = "régime en solution"
    j["parametres"] = params
    if res:
        j["resultats_attendus"] = res
    if "etapes_types" in j:
        j["etapes_types"] = list(dict.fromkeys(REN_ETAPE.get(e, e) for e in j["etapes_types"]))
    # 4 / 17 : la calcination finale est décrite par thermal_treatment, sauf retrait de gabarit
    if nom not in ("thermal_treatment", "templating", "solid_state_reaction"):
        for p in params:
            if p.get("etape") in ("calcine", "anneal"):
                p.setdefault("note_v2_1", "si l'étape suit la synthèse, la décrire par thermal_treatment (décision 4)")
    commun(j, params)
    j["decisions"] = f"v2.1 du {DATE}"
    ecrire(f, j)


def mesure(f):
    j = json.loads(f.read_text(encoding="utf-8"))
    ancien = j["nom"]
    nom = REN_TECH.get(ancien, ancien)
    if nom != ancien:
        log(ancien, f"technique renommée {nom} ; ATD et DSC incluses (42)")
        j["nom"], j["nom_fr"] = nom, "Analyse thermique (ATG, ATD, DSC)"
    regs = []
    for r in j["reglages"]:
        key = ("TGA" if nom == "thermal_analysis" else nom, r["nom"])
        if key in RETIRER_REGL:
            log(nom, f"{r['nom']} retiré (30 : champ linked_measurement vers la mesure MEB/MET)")
            continue
        if key in REN_REGL:
            log(nom, f"{r['nom']} -> {REN_REGL[key]} (T5/40)")
            r["nom"] = REN_REGL[key]
        unite(nom, r)
        condition(nom, r)
        regs.append(r)
    if nom == "chromatography_ms" and not any(r["nom"] == "carrier_gas" for r in regs):
        mp = next(r for r in regs if r["nom"] == "mobile_phase")
        regs.insert(regs.index(mp) + 1, dict(mp, nom="carrier_gas", libelle="Gaz porteur (He, H2, N2) et sa pureté",
                                             applicable_if="chromatographie en phase gazeuse"))
        log(nom, "carrier_gas ajouté, mobile_phase réservé à la chromatographie liquide (T5)")
    j["reglages"] = regs
    props = []
    for p in j.get("proprietes") or []:
        if nom == "XRD" and p["nom"] == "particle_size":
            log(nom, "particle_size retiré : toute taille de Scherrer va en crystallite_size (26)")
            continue
        if p["nom"] in REN_PROP:
            log(nom, f"propriété {p['nom']} -> {REN_PROP[p['nom']]} (28)")
            p["nom"] = REN_PROP[p["nom"]]
        if nom == "magnetometry" and p["nom"] == "magnetic":
            log(nom, "magnetic remplacé par saturation_magnetization, remanent_magnetization, coercivity, blocking_temperature (35)")
            base = {k: v for k, v in p.items() if k not in ("nom", "libelle", "unite")}
            props += [dict(base, nom="saturation_magnetization", libelle="Aimantation à saturation Ms", unite="emu/g"),
                      dict(base, nom="remanent_magnetization", libelle="Aimantation rémanente Mr", unite="emu/g"),
                      dict(base, nom="coercivity", libelle="Champ coercitif Hc", unite="Oe"),
                      dict(base, nom="blocking_temperature", libelle="Température de blocage TB", unite="K")]
            continue
        props.append(p)
    if nom == "EPR" and not any(p["nom"] == "g_factor" for p in props):
        props += [{"nom": "g_factor", "libelle": "Facteur g", "unite": "sans unité", "sources": []},
                  {"nom": "spin_concentration", "libelle": "Concentration de spins", "unite": "spins/g", "sources": []}]
        log(nom, "g_factor et spin_concentration ajoutés (35)")
    if nom == "EDS" and "regles_v2_1" not in j:
        j["regles_v2_1"] = ["Teneurs en éléments légers (C, N, O, B, F) marquées semi-quantitatives (31, ISO 22309).",
                            "Mesure MEB ou MET hôte : champ linked_measurement de la mesure EDS (30)."]
    j["proprietes"] = props
    commun(j, regs)
    j["decisions"] = f"v2.1 du {DATE}"
    out = f.with_name(nom + ".json")
    ecrire(out, j)
    if out != f:
        f.unlink()
        if f.with_suffix(".md").exists():
            f.with_suffix(".md").unlink()


NOUVELLES = {
    "room_temperature_crystallization": dict(
        nom_fr="Cristallisation en solution à l'ambiante (MOF, COF, polymères de coordination)",
        famille="Voies en solution à pression ambiante",
        definition="Cristallisation d'un réseau de coordination ou covalent par simple mélange des précurseurs en solution, à une température d'au plus 40 °C, sans enceinte fermée (ZIF-8 ou HKUST-1 à l'ambiante, COF à l'interface).",
        perimetre="Inclus : mélange direct, diffusion lente, interface liquide-liquide, avec ou sans modulateur. Exclus : la synthèse en autoclave (solvothermal), le chauffage à reflux (solution_reflux), l'auto-assemblage de tensioactifs (self_assembly).",
        parametres=[("metal_precursor", "Sel métallique et état d'hydratation", None, "essentiel", "dissolve"),
                    ("linker", "Ligand organique", None, "essentiel", "dissolve"),
                    ("metal_linker_ratio", "Rapport molaire métal / ligand", "mol/mol", "essentiel", "mix"),
                    ("modulator", "Modulateur (acide monocarboxylique, base) et quantité", "équivalents", "essentiel", "add"),
                    ("solvent", "Solvant ou mélange", None, "essentiel", "dissolve"),
                    ("molar_concentration", "Concentration des précurseurs", "mol/L", "essentiel", "mix"),
                    ("temperature", "Température de cristallisation", "°C", "essentiel", "age"),
                    ("duration", "Durée de cristallisation", "h", "essentiel", "age"),
                    ("addition_order", "Ordre d'ajout des solutions", None, "recommande", "add"),
                    ("stirring_speed", "Agitation pendant la cristallisation", "rpm", "recommande", "stir")]),
    "physical_activation": dict(
        nom_fr="Activation physique (CO2, vapeur d'eau)",
        famille="Voies solides et thermiques",
        definition="Développement de la porosité d'un carbone par gazéification partielle sous un gaz oxydant (CO2, vapeur d'eau, air) à haute température, sans agent chimique.",
        perimetre="Inclus : activation au CO2, à la vapeur, à l'air, et l'étape physique d'une activation combinée. Exclus : l'activation par KOH, ZnCl2, H3PO4 (chemical_activation) et la carbonisation seule (pyrolysis_carbonization).",
        parametres=[("activating_gas", "Gaz oxydant (CO2, H2O, air) et pureté", None, "essentiel", "activate"),
                    ("gas_flow", "Débit du gaz", "mL/min", "essentiel", "activate"),
                    ("temperature", "Température d'activation", "°C", "essentiel", "activate"),
                    ("duration", "Durée d'activation", "h", "essentiel", "activate"),
                    ("heating_rate", "Vitesse de chauffe", "°C/min", "essentiel", "activate"),
                    ("purge_atmosphere", "Atmosphère inerte pendant la montée et le refroidissement", None, "recommande", "heat"),
                    ("sample_mass", "Masse de précurseur traitée", "g", "recommande", "activate")],
        resultats=[("burn_off", "Taux de combustion (burn-off)", "% massique")]),
}


def nouvelles():
    for nom, d in NOUVELLES.items():
        f = G / "methodes" / f"{nom}.json"
        if f.exists():
            continue
        j = {"nom": nom, "nom_fr": d["nom_fr"], "famille": d["famille"], "definition": d["definition"],
             "perimetre": d["perimetre"], "etapes_types": list(dict.fromkeys(p[4] for p in d["parametres"])),
             "parametres": [{"nom": n, "libelle": l, "unite": u, "niveau": niv, "etape": e,
                             "justification": "À rédiger et à sourcer (grille créée par la décision v2.1).",
                             "sources": [], "sans_source": True, "dans_vocabulaire": False}
                            for n, l, u, niv, e in d["parametres"]],
             "references": [], "effets_parametres": [], "statut": "a_rediger", "valide_par": None,
             "decisions": f"v2.1 du {DATE}"}
        if d.get("resultats"):
            j["resultats_attendus"] = [{"nom": n, "libelle": l, "unite": u} for n, l, u in d["resultats"]]
        ecrire(f, j)
        log(nom, "nouvelle grille (squelette à rédiger et sourcer, 2 et 3)")


def main():
    for f in sorted((G / "methodes").glob("*.json")):
        methode(f)
    for f in sorted((G / "mesures").glob("*.json")):
        mesure(f)
    nouvelles()
    if LOG:
        (G / "journaux").mkdir(exist_ok=True)
        out = G / "journaux" / "v2_1_application.md"
        out.write_text(f"# Application des décisions v2.1 ({DATE})\n\nProduit par `grilles/appliquer_v2_1.py`.\n\n"
                       + "\n".join(LOG) + "\n", encoding="utf-8")
    print(f"{len(LOG)} changements")


if __name__ == "__main__":
    main()
