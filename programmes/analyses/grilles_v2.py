"""Tableau de travail des grilles v2 : méthodes de synthèse, actions et leurs cases, techniques de mesure,
réglages attendus et propriétés mesurées, avec leur usage réel dans les extractions v2.

    python3 -I programmes/analyses/grilles_v2.py   →  audits/v2/grilles_v2.md

Lit vocabulaire/vocabulaire.json (noms, définitions, cases, réglages, techniques) et donnees/extractions_v2/*.json.
"""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V = json.loads((ROOT / "vocabulaire" / "vocabulaire.json").read_text(encoding="utf-8"))
E = {(e["type"], e["nom"]): e for e in V["entrees"]}


def noms(t):
    return sorted(n for (ty, n) in E if ty == t)


def base(t, nom):
    """Nom du vocabulaire dont `nom` est le nom exact ou le nom suivi d'un suffixe."""
    cands = [n for n in noms(t) if nom == n or nom.startswith(n + "_")]
    return max(cands, key=len) if cands else None


def origine(t, n):
    o = E[(t, n)].get("origine")
    return f"ajout ({o})" if o else "initial"


def court(s, n=110):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[:n - 1] + "…"


def main():
    meth_voies = collections.Counter()
    meth_actions = collections.defaultdict(collections.Counter)
    act_n = collections.Counter()
    act_cite = collections.defaultdict(collections.Counter)   # action -> case -> citée
    act_abs = collections.defaultdict(collections.Counter)    # action -> case -> déclarée absente
    tech_n = collections.Counter()
    tech_regl_cite = collections.defaultdict(collections.Counter)
    tech_regl_abs = collections.defaultdict(collections.Counter)
    tech_regl_hors = collections.defaultdict(collections.Counter)
    tech_props = collections.defaultdict(collections.Counter)
    prop_n = collections.Counter()
    pubs = sorted((ROOT / "donnees" / "extractions_v2").glob("PMC*.json"))
    for f in pubs:
        d = json.loads(f.read_text(encoding="utf-8"))
        chars = {}
        for r in d.get("routes") or []:
            ms = r.get("methods") or []
            for m in ms:
                meth_voies[m] += 1
            for st in r.get("steps") or []:
                a = st.get("action")
                act_n[a] += 1
                for m in ms:
                    meth_actions[m][a] += 1
                cases = (E.get(("action", a)) or {}).get("cases") or []
                for p in st.get("parameters") or []:
                    b = base("parametre", p.get("name") or "")
                    if b in cases:
                        act_cite[a][b] += 1
                for ns in st.get("not_stated") or []:
                    b = base("parametre", ns) or ns
                    if b in cases:
                        act_abs[a][b] += 1
            for c in r.get("characterizations") or []:
                t = c.get("technique")
                tech_n[t] += 1
                chars[c.get("id")] = t
                attendus = (E.get(("technique", t)) or {}).get("reglages") or []
                for s in c.get("settings") or []:
                    b = base("reglage", s.get("name") or "") or s.get("name")
                    (tech_regl_cite if b in attendus else tech_regl_hors)[t][b] += 1
                for ns in c.get("not_stated") or []:
                    tech_regl_abs[t][ns] += 1
        for r in d.get("routes") or []:
            for o in r.get("outcomes") or []:
                p = base("propriete", o.get("property") or "") or o.get("property")
                prop_n[p] += 1
                t = chars.get(o.get("measured_by"))
                if t:
                    tech_props[t][p] += 1

    L = [f"# Grilles v2 : méthodes, actions, mesures et propriétés",
         "",
         f"Vocabulaire version {V['version']} ({len(V['entrees'])} entrées) ; usage mesuré sur {len(pubs)} extractions v2 (`donnees/extractions_v2/`). "
         "Régénéré par `python3 -I programmes/analyses/grilles_v2.py`. Document de travail pour définir les grilles de la v2.1.", ""]

    # 1. méthodes
    L += ["## 1. Méthodes de synthèse", "",
          "Une voie de base porte une ou plusieurs méthodes. « Actions les plus vues » : actions des étapes des voies qui portent la méthode.", "",
          "| Méthode | Définition | Voies v2 | Actions les plus vues | Origine |", "|---|---|---|---|---|"]
    for m in sorted(noms("methode"), key=lambda n: (-meth_voies[n], n)):
        top = ", ".join(f"{a} ({k})" for a, k in meth_actions[m].most_common(5))
        L.append(f"| `{m}` | {court(E[('methode', m)]['definition'])} | {meth_voies[m]} | {top} | {origine('methode', m)} |")

    # 2. actions
    L += ["", "## 2. Actions d'étape et leur grille (cases)", "",
          "Chaque case est extraite (citée) ou déclarée absente. « Citée / absente » : nombre d'étapes v2. Une action sans case n'est contrôlée sur rien.", "",
          "| Action | Étapes v2 | Cases de la grille (citée / absente) | Définition |", "|---|---|---|---|"]
    for a in sorted(noms("action"), key=lambda n: (-act_n[n], n)):
        cases = E[("action", a)].get("cases") or []
        cs = ", ".join(f"{c} ({act_cite[a][c]}/{act_abs[a][c]})" for c in cases) or "**aucune**"
        L.append(f"| `{a}` | {act_n[a]} | {cs} | {court(E[('action', a)]['definition'], 80)} |")

    # 3. techniques
    L += ["", "## 3. Grille de mesure : techniques, réglages attendus, propriétés mesurées", "",
          "Réglages attendus : à extraire ou déclarer absents pour chaque mesure (cité / absent, en nombre de mesures v2). "
          "Hors grille : réglages extraits que la grille ne demande pas (candidats à y ajouter). "
          "Propriétés : résultats v2 liés à une mesure de cette technique.", ""]
    for t in sorted(noms("technique"), key=lambda n: (-tech_n[n], n)):
        e = E[("technique", t)]
        att = e.get("reglages") or []
        L.append(f"### `{t}` — {tech_n[t]} mesures v2 ({origine('technique', t)})")
        L.append("")
        L.append(court(e["definition"], 300))
        L.append("")
        L.append("- Réglages attendus : " + (", ".join(f"{r} ({tech_regl_cite[t][r]}/{tech_regl_abs[t][r]})" for r in att) or "**aucun**"))
        hors = tech_regl_hors[t].most_common(8)
        if hors:
            L.append("- Hors grille, vus en v2 : " + ", ".join(f"{r} ({k})" for r, k in hors))
        props_v = [p for (ty, p), x in E.items() if ty == "propriete" and t in (x.get("techniques") or [])]
        L.append("- Propriétés que le vocabulaire rattache à cette technique : " + (", ".join(f"`{p}`" for p in sorted(props_v)) or "aucune"))
        vues = tech_props[t].most_common(10)
        if vues:
            L.append("- Propriétés mesurées en v2 : " + ", ".join(f"{p} ({k})" for p, k in vues))
        L.append("")

    # 4. propriétés
    L += ["## 4. Propriétés", "", "| Propriété | Techniques qui la mesurent | Résultats v2 | Définition |", "|---|---|---|---|"]
    for p in sorted(noms("propriete"), key=lambda n: (-prop_n[n], n)):
        e = E[("propriete", p)]
        L.append(f"| `{p}` | {', '.join(e.get('techniques') or []) or '—'} | {prop_n[p]} | {court(e['definition'], 90)} |")

    out = ROOT / "audits" / "v2" / "grilles_v2.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    vides = [a for a in noms("action") if not E[("action", a)].get("cases") and act_n[a]]
    print(f"{out.relative_to(ROOT)} : {len(noms('methode'))} méthodes, {len(noms('action'))} actions "
          f"({len(vides)} employées sans case), {len(noms('technique'))} techniques, {len(noms('propriete'))} propriétés")


if __name__ == "__main__":
    main()
