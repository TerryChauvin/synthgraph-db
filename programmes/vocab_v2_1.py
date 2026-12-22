"""Vocabulaire version 3 (format v2.1) : intègre les grilles de référence et les décisions du 14/12/2026.

    python3 -I programmes/vocab_v2_1.py        # vocabulaire/vocabulaire.json version 2 -> 3, puis contexte_agents.md

- Chaque nom des grilles (`grilles/methodes`, `grilles/mesures`) entre dans le vocabulaire, défini par son libellé.
- Méthode : `parametres_v21` = paramètres essentiels de sa grille (nom, étape, applicable_if).
- Technique : `reglages_v21` = réglages essentiels de sa grille (nom, applicable_if).
- Action : `cases_v21` = cases enrichies des actions courantes (décision C1).
- Noms renommés ou scindés : l'ancien nom reste, marqué `obsolete` avec `remplace_par` (les extractions au format 3
  restent lisibles ; au format 4, `load.py` refuse un nom obsolète).
Idempotent : ne fait rien si la version 3 est déjà là.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "programmes"))
import vocab  # noqa: E402

G = ROOT / "grilles"

CHAMPS_REACTIF = {"precursor_identity", "reagent_purity", "precursor_purity"}
# C1 : cases des actions courantes (≥ 3 en moyenne ; v2 : 2,6 par étape)
CASES_V21 = {
    "dissolve": ["volume", "temperature", "stirring_speed"],
    "mix": ["duration", "temperature", "stirring_speed"],
    "add": ["addition_rate", "temperature", "addition_mode"],
    "stir": ["duration", "temperature", "stirring_speed"],
    "disperse": ["duration", "power", "volume"],
    "sonicate": ["duration", "power", "frequency"],
    "filter": ["filter_pore_size", "filter_type"],
    "wash": ["wash_solvent", "repetitions", "volume"],
    "dry": ["temperature", "duration", "atmosphere"],
    "centrifuge": ["centrifuge_speed", "duration"],
    "heat": ["temperature", "duration", "heating_rate", "atmosphere"],
    "calcine": ["temperature", "duration", "heating_rate", "atmosphere"],
    "anneal": ["temperature", "duration", "heating_rate", "atmosphere"],
    "adjust_ph": ["ph", "ph_agent"],
    "age": ["temperature", "duration"],
    "cool": ["cooling"],
    "react": ["temperature", "duration", "atmosphere"],
    "reflux": ["temperature", "duration", "atmosphere"],
    "hydrothermal_treatment": ["temperature", "duration", "fill_fraction", "reactor_type"],
    "solvothermal_treatment": ["temperature", "duration", "fill_fraction", "reactor_type"],
    "reduce": ["reducing_agent", "temperature", "duration", "atmosphere"],
    "intercalate": ["intercalant", "temperature", "duration"],
    "plasma_treat": ["plasma_gas", "power", "duration", "pressure"],
}
NOUVELLES_ACTIONS = {
    "reduce": "Réduire un solide ou un précurseur : par un réducteur chimique en solution (NaBH4, hydrazine, acide ascorbique) ou sous gaz réducteur (H2, H2/Ar) à chaud.",
    "intercalate": "Insérer des ions ou des molécules entre les feuillets d'un matériau lamellaire (argile, graphite, MXène), sans en détruire l'empilement.",
    "plasma_treat": "Exposer un matériau à un plasma (O2, N2, Ar, H2…) pour modifier sa surface, la nettoyer ou la doper.",
}
NOUVEAUX_PARAMS = {
    "addition_mode": ("Mode d'ajout (goutte à goutte, d'un coup, pompe, ordre d'ajout)", None),
    "filter_pore_size": ("Taille de pore du filtre ou de la membrane", "µm"),
    "filter_type": ("Nature du filtre (papier, membrane PTFE, nylon, fritté)", None),
    "ph_agent": ("Acide ou base utilisé pour ajuster le pH, avec sa concentration", None),
    "reducing_agent": ("Agent réducteur (chimique ou gaz) et sa quantité ou sa teneur", None),
    "intercalant": ("Espèce insérée entre les feuillets et sa concentration", None),
    "plasma_gas": ("Gaz du plasma et sa pureté", None),
    "vessel_material": ("Matière du récipient (PTFE, quartz, verre, alumine…)", None),
    "pore_volume_ratio": ("Volume de solution rapporté au volume poreux du support (imprégnation à sec ≈ 1)", "sans unité"),
}
NOUVELLES_PROPS = {
    "structure_fit": ("Facteur d'accord d'un affinement structural (Rwp, Rw, χ²) ; la technique liée dit s'il s'agit de Rietveld ou de PDF.",
                      ["XRD", "neutron_diffraction", "total_scattering_pdf"]),
    "saturation_magnetization": ("Aimantation à saturation Ms.", ["magnetometry"]),
    "remanent_magnetization": ("Aimantation rémanente Mr.", ["magnetometry"]),
    "coercivity": ("Champ coercitif Hc.", ["magnetometry"]),
    "blocking_temperature": ("Température de blocage TB d'un système superparamagnétique.", ["magnetometry"]),
    "g_factor": ("Facteur g d'un signal de RPE.", ["EPR"]),
    "spin_concentration": ("Concentration de spins non appariés mesurée par RPE.", ["EPR"]),
    "total_organic_carbon": ("Carbone organique total d'une solution ou d'un solide.", ["TOC_analysis"]),
    "burn_off": ("Taux de combustion (perte de masse) d'une activation physique.", []),
}
OBSOLETES = {  # (type, ancien) -> nouveau nom (ou liste)
    ("propriete", "rietveld_fit"): "structure_fit",
    ("propriete", "magnetic"): ["saturation_magnetization", "remanent_magnetization", "coercivity", "blocking_temperature"],
    ("reglage", "measurement_conditions"): "réglages précis de la grille de la technique",
    ("reglage", "method"): "nom précis selon la technique (probe_configuration, density_principle, scattering_mode, profilometer_principle)",
    ("reglage", "analysis_method"): "concentration_assay, apatite_detection ou uptake_detection",
    ("reglage", "calculation_constant"): "molecular_cross_section (BET) ou scherrer_constant (DRX)",
    ("reglage", "host_microscope"): "champ linked_measurement de la mesure EDS",
    ("parametre", "base_concentration"): "precipitant_concentration",
    ("parametre", "template_or_additive"): "structure_directing_agent",
    ("parametre", "vessel_type"): "reactor_type",
    ("parametre", "furnace_type"): "reactor_type",
    ("parametre", "flow_reactor_type"): "reactor_type",
    ("parametre", "yield"): "résultat (outcomes, propriété yield)",
}
TECH_RENOMMEES = {"TGA": ("thermal_analysis", "Analyse thermique : ATG, ATD et DSC (perte de masse, flux de chaleur, transitions).", ["tga", "dsc", "dta", "atd", "atg", "thermogravimetry"])}


def main():
    v = vocab.charger_officiel()
    if v["version"] >= 3:
        print(f"déjà en version {v['version']}")
        return
    E = v["entrees"]
    idx = {(e["type"], e["nom"]): e for e in E}

    def ajoute(typ, nom, definition, **kw):
        if (typ, nom) in idx:
            e = idx[(typ, nom)]
            for k, val in kw.items():
                if val is not None and not e.get(k):
                    e[k] = val
            return e
        e = dict(type=typ, nom=nom, definition=definition, origine="grilles v2.1", **{k: x for k, x in kw.items() if x is not None})
        E.append(e)
        idx[(typ, nom)] = e
        return e

    # 42 : technique renommée, l'ancien nom devient synonyme
    for ancien, (nouveau, d, syn) in TECH_RENOMMEES.items():
        e = idx.pop(("technique", ancien))
        e["nom"], e["definition"] = nouveau, d
        e["synonymes"] = sorted(set((e.get("synonymes") or []) + syn + [ancien]))
        idx[("technique", nouveau)] = e
        for p in E:
            if p["type"] == "propriete" and ancien in (p.get("techniques") or []):
                p["techniques"] = [nouveau if t == ancien else t for t in p["techniques"]]
    for n, d in NOUVELLES_ACTIONS.items():
        ajoute("action", n, d, cases=[])
    for n, (d, u) in NOUVEAUX_PARAMS.items():
        ajoute("parametre", n, d, unite=u)
    for n, (d, t) in NOUVELLES_PROPS.items():
        ajoute("propriete", n, d, techniques=t)
    # grilles de méthodes
    for f in sorted((G / "methodes").glob("*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        m = ajoute("methode", j["nom"], j["definition"].split(". ")[0].rstrip(".") + ".")
        ess = []
        for p in j["parametres"]:
            ajoute("parametre", p["nom"], p["libelle"], unite=p.get("unite"))
            if p.get("etape"):
                ajoute("action", p["etape"], NOUVELLES_ACTIONS.get(p["etape"], p["etape"]), cases=[])
            # décision 8 : identité et pureté des réactifs sont des champs du réactif, pas des cases d'étape
            if p["niveau"] == "essentiel" and p["nom"] not in CHAMPS_REACTIF:
                ess.append({k: p[k] for k in ("nom", "etape", "applicable_if") if p.get(k)})
        m["parametres_v21"] = ess
        for r in j.get("resultats_attendus") or []:
            ajoute("propriete", r["nom"], r["libelle"], techniques=[])
    # grilles de mesure
    for f in sorted((G / "mesures").glob("*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        t = ajoute("technique", j["nom"], j["definition"].split(". ")[0].rstrip(".") + ".", reglages=[])
        ess = []
        for r in j["reglages"]:
            ajoute("reglage", r["nom"], r["libelle"], unite=r.get("unite"))
            if r["niveau"] == "essentiel":
                ess.append({k: r[k] for k in ("nom", "applicable_if") if r.get(k)})
        t["reglages_v21"] = ess
        for p in j.get("proprietes") or []:
            e = ajoute("propriete", p["nom"], p["libelle"], techniques=[])
            if j["nom"] not in (e.get("techniques") or []):
                e.setdefault("techniques", []).append(j["nom"])
    # 26 : une taille issue de la DRX est une taille de cristallite
    ps = idx[("propriete", "particle_size")]
    ps["techniques"] = [t for t in ps.get("techniques") or [] if t != "XRD"]
    # C1 : cases des actions courantes
    for a, cases in CASES_V21.items():
        e = idx.get(("action", a))
        if e is None:
            continue
        for c in cases:
            if ("parametre", c) not in idx:
                raise SystemExit(f"case {c} de {a} absente des paramètres")
        e["cases_v21"] = cases
    # noms obsolètes (format 4 : refusés ; format 3 : avertissement)
    for (typ, n), rem in OBSOLETES.items():
        if (typ, n) in idx:
            idx[(typ, n)]["obsolete"] = True
            idx[(typ, n)]["remplace_par"] = rem
    v["version"] = 3
    v["date"] = time.strftime("%Y-%m-%d")
    v["note"] = "version 3 : format v2.1 (grilles de référence intégrées, décisions du 14/12/2026)"
    vocab.OFFICIEL.write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("version 3 :", dict(Counter(e["type"] for e in E)), len(E), "entrées")
    vocab.cmd_contexte()


if __name__ == "__main__":
    main()
