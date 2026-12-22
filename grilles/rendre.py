"""Pages lisibles des grilles sur GitHub, à partir des JSON (qui restent la source).

    python3 -I grilles/rendre.py

Écrit grilles/README.md, un index par famille (résumés et toutes les sources), une page par grille (statut, validation et
sources en tête) et parametres_communs.md. Résumés et classement : resumes_grilles.py. Relancer ensuite
docs/traduction/traduire.py pour les versions anglaise et espagnole.
"""
import collections
import importlib.util
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


R = charger("resumes_grilles", ICI / "resumes_grilles.py")
SRC = OUT = ICI
EXCLUES = {
    "calculation": "calcul ou simulation : voie de type `calcul`, pas une méthode de synthèse",
    "commercial_material": "produit acheté : voie de référence (témoin), pas une synthèse",
    "device_fabrication": "mise en forme d'un dispositif : voie de type `device`, grille propre au dispositif",
    "precursor_preparation": "préparation d'un réactif : étape ou voie intermédiaire décrite par la méthode qu'elle emploie",
    "physical_mixing": "simple mélange de poudres : étape `mix`, pas une méthode",
    "granulation": "mise en forme d'une poudre : étape de procédé, pas une méthode de synthèse",
    "room_temperature_solution": "trop vague : relève de `precipitation`, `chemical_reduction` ou `sol_gel` selon la chimie",
}
STATUT = {"propose": "🟡 À valider", "valide": "🟢 Validée", "a_revoir": "🟠 À revoir", "a_rediger": "⚪ À rédiger"}
TYPE = {"revue": "revue", "article_effet": "article sur l'effet d'un paramètre", "fondateur": "article fondateur", "handbook": "livre de référence",
        "recommandation": "recommandation", "norme": "norme", "note_technique": "note technique"}
KIND = {
    "methodes": dict(cle="parametres", col="etape", Col="Étape", mot="paramètre", titre="Grilles de méthode", groupes=R.METHODES,
                     objet="méthode de synthèse", but="refaire la synthèse"),
    "mesures": dict(cle="reglages", col="categorie", Col="Catégorie", mot="réglage", titre="Grilles de mesure", groupes=R.MESURES,
                    objet="technique de mesure", but="refaire la mesure et comparer les propriétés"),
}


def esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def pl(n, mot):
    return f"{n} {mot}{'s' if n > 1 else ''}"


def lien(r):
    if r.get("doi"):
        return f"[DOI](https://doi.org/{r['doi']})"
    return f"[lien]({r['url']})" if r.get("url") else "sans lien"


def verif(r):
    return "oui" if r.get("verifie") else "pas encore"


def niveaux(d, k):
    items = d.get(KIND[k]["cle"]) or []
    return [p for p in items if p.get("niveau") == "essentiel"], [p for p in items if p.get("niveau") != "essentiel"]


def page(d, k, resume):
    K = KIND[k]
    ess, rec = niveaux(d, k)
    refs = d.get("references") or []
    ctrl = sum(bool(r.get("verifie")) for r in refs)
    squelette = d.get("statut") == "a_rediger"
    L = [f"# {d.get('nom_fr') or d['nom']}", "", f"`{d['nom']}` · [Retour aux {K['titre'].lower()}](README.md)", "", f"> {resume}", "",
         "| Fiche de la grille | |", "|---|---|",
         f"| **Statut** | {STATUT[d['statut']]} |",
         f"| **Validée par** | {d.get('valide_par') or 'personne pour l’instant'} |",
         "| **Rédigée par** | " + ("liste de départ créée le 14/12/2026, sans texte ni sources vérifiées" if squelette else "un agent Claude Opus, le 03/11/2026") + " |",
         "| **Règles communes** | 36 décisions de l'auteur du projet, appliquées le 14/12/2026 ([détail](../A_TRANCHER.md)) |",
         f"| **Contenu** | {pl(len(ess), 'essentiel')}, {pl(len(rec), 'recommandé')} |",
         f"| **Sources** | {f'{len(refs)}, dont {ctrl} contrôlées contre Crossref' if refs else 'aucune'} |", ""]
    if refs:
        L += ["## Sources", "", "| N° | Source | Type | Lien | Contrôlée |", "|---|---|---|---|---|"]
        L += [f"| {r['id']} | {esc(r.get('citation'))} | {TYPE.get(r.get('type'), r.get('type'))} | {lien(r)} | {verif(r)} |" for r in refs] + [""]
    L += ["## Explication", "", d.get("definition") or "", ""]
    if d.get("perimetre"):
        L += [f"**Ce que la grille couvre.** {d['perimetre']}", ""]
    if d.get("etapes_types"):
        L += ["**Étapes habituelles** : " + ", puis ".join(f"`{a}`" for a in d["etapes_types"]) + ".", ""]
    if d.get("proprietes"):
        L += ["## Propriétés mesurées", "", "| Propriété | Unité | Comment elle est obtenue | Sources |", "|---|---|---|---|"]
        L += [f"| **{esc(p.get('libelle'))}** `{p['nom']}` | {esc(p.get('unite'))} | {esc(p.get('comment'))} | {', '.join(p.get('sources') or [])} |" for p in d["proprietes"]] + [""]
    L += [f"## {K['mot'].capitalize()}s", ""]

    def table(items):
        T = [f"| {K['mot'].capitalize()} | Unité | {K['Col']} | Pourquoi il compte | Sources |", "|---|---|---|---|---|"]
        for p in items:
            si = f"<br/>*seulement si : {esc(p['applicable_if'])}*" if p.get("applicable_if") else ""
            src = ", ".join(p.get("sources") or []) or "aucune"
            if p.get("source_transposee"):
                src += " (transposée d'un autre domaine)"
            T.append(f"| **{esc(p.get('libelle'))}**<br/>`{p['nom']}`{si} | {esc(p.get('unite'))} | {esc(p.get(K['col']))} | {esc(p.get('justification'))} | {src} |")
        return T + [""]
    L += [f"### Essentiels ({len(ess)})", "", "Chaque case doit être remplie : valeur citée, « non cité » ou « sans objet ».", ""] + table(ess)
    if rec:
        L += [f"### Recommandés ({len(rec)})", "", "Notés seulement si l'article les donne.", ""] + table(rec)
    if d.get("resultats_attendus"):
        L += ["## Résultats à relever sur le produit", ""]
        L += [f"- {r.get('libelle')} `{r['nom']}` ({r.get('unite') or 'sans unité'})" for r in d["resultats_attendus"]] + [""]
    L += [f"> {r}\n" for r in d.get("regles_v2_1") or []]
    apports = [r for r in refs if r.get("apport")]
    if apports:
        L += ["<details>", f"<summary>Ce que chaque source apporte ({len(apports)})</summary>", ""] + [f"- **{r['id']}** : {r['apport']}" for r in apports] + ["", "</details>", ""]
    if d.get("effets_parametres"):
        L += ["## Publications sur l'effet des paramètres", ""] + [f"- `{e.get('parametre')}` : {e.get('citation')} — {e.get('effet')}" for e in d["effets_parametres"]]
    return "\n".join(L).rstrip() + "\n"


def sources(grilles):
    """Sources dédoublonnées : même DOI ou même début de citation = une seule entrée."""
    par_cle, liste = {}, []
    for d in grilles:
        for r in d.get("references") or []:
            cles = ["t:" + re.sub(r"\W", "", r["citation"].lower())[:70]] + (["d:" + r["doi"].lower()] if r.get("doi") else [])
            e = next((par_cle[c] for c in cles if c in par_cle), None)
            if e is None:
                e = dict(r, grilles=[])
                liste.append(e)
            elif not e.get("doi") and r.get("doi"):
                e["doi"] = r["doi"]
            e["verifie"] = e.get("verifie") or r.get("verifie")
            if d["nom"] not in e["grilles"]:
                e["grilles"].append(d["nom"])
            for c in cles:
                par_cle[c] = e
    return sorted(liste, key=lambda e: e["citation"].lower())


def index(k, G, S):
    K = KIND[k]
    st = collections.Counter(d["statut"] for d in G.values())
    ess = sum(len(niveaux(d, k)[0]) for d in G.values())
    rec = sum(len(niveaux(d, k)[1]) for d in G.values())
    autre = "mesures" if k == "methodes" else "methodes"
    L = [f"# {K['titre']}", "", f"[Accueil des grilles](../README.md) · [{KIND[autre]['titre']}](../{autre}/README.md)", "",
         f"Une grille est la liste de ce qu'il faut connaître pour **{K['but']}**. Il y en a une par {K['objet']}. "
         "Clique sur un nom pour voir son explication, ses sources et chacun de ses " + K["mot"] + "s.", "",
         *(["Chaque laboratoire a ses propres équipements et sa propre méthode. Sans les réglages, on ne sait pas si l'écart entre deux valeurs vient du matériau ou de la mesure.", ""] if k == "mesures" else []),
         "| Grilles | Essentiels | Recommandés | Sources différentes | Validées |", "|---|---|---|---|---|",
         f"| {len(G)} | {ess} | {rec} | {len(S)} | {st['valide']} sur {len(G)} |", ""]
    notes = ["**Validation** : l'auteur du projet a tranché 36 règles communes le 14/12/2026, mais aucune grille n'a encore été validée une par une."
             if not st["valide"] else f"**Validation** : {st['valide']} grilles validées sur {len(G)}."]
    if st["a_rediger"]:
        notes.append(f"{st['a_rediger']} grilles sont encore à rédiger.")
    L += [" ".join(notes), "", "## Résumé de chaque grille", ""]
    for g, noms in K["groupes"].items():
        L += [f"### {g}", "", "| Grille | En bref | Essentiels | Recommandés | Sources | Statut |", "|---|---|---|---|---|---|"]
        for n, resume in noms.items():
            d = G[n]
            e, r = niveaux(d, k)
            L.append(f"| [{esc(court(d))}]({n}.md) | {resume} | {len(e)} | {len(r)} | {len(d.get('references') or [])} | {STATUT[d['statut']]} |")
        L.append("")
    if k == "methodes":
        ex = EXCLUES
        L += ["<details>", f"<summary>Noms retirés de la liste des méthodes ({len(ex)})</summary>", "", "| Ancien nom | Raison |", "|---|---|"] + [f"| `{a}` | {esc(b)} |" for a, b in ex.items()] + ["", "</details>", ""]
    ctrl = sum(bool(s.get("verifie")) for s in S)
    L += ["## Toutes les sources", "",
          f"{len(S)} sources différentes ont servi à écrire ces grilles. **Aucune n'a encore été contrôlée** contre la base Crossref, qui confirme qu'une référence existe." if not ctrl else
          f"{len(S)} sources différentes, dont {ctrl} contrôlées contre la base Crossref.", ""]
    par_type = collections.defaultdict(list)
    for s in S:
        par_type[s["type"]].append(s)
    for t in ("handbook", "recommandation", "norme", "fondateur", "revue", "article_effet", "note_technique"):
        if not par_type[t]:
            continue
        titre = {"handbook": "Livres de référence", "recommandation": "Recommandations", "norme": "Normes", "fondateur": "Articles fondateurs", "revue": "Revues",
                 "article_effet": "Articles sur l'effet d'un paramètre", "note_technique": "Notes techniques"}[t]
        L += [f"### {titre} ({len(par_type[t])})", "", "| Source | Lien | Grilles qui l'utilisent |", "|---|---|---|"]
        L += [f"| {esc(s['citation'])} | {lien(s)} | {', '.join(f'[{esc(court(G[g]))}]({g}.md)' for g in s['grilles'])} |" for s in par_type[t]] + [""]
    return "\n".join(L)


def court(d):
    """Nom français sans la parenthèse ni le détail après « : »."""
    return re.split(r"\s*\(|\s*:\s", d.get("nom_fr") or d["nom"])[0]


def main():
    tout, stats = {}, {}
    for k, K in KIND.items():
        G = {}
        for f in sorted((SRC / k).glob("*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            G[d["nom"]] = d
        classees = [n for g in K["groupes"].values() for n in g]
        assert sorted(classees) == sorted(G), (set(G) ^ set(classees), "grille sans résumé ou résumé sans grille")
        S = sources(G.values())
        tout[f"{k}/README.md"] = index(k, G, S)
        for g in K["groupes"].values():
            for n, resume in g.items():
                tout[f"{k}/{n}.md"] = page(G[n], k, resume)
        stats[k] = (len(G), sum(len(niveaux(d, k)[0]) for d in G.values()), len(S), sum(d["statut"] == "valide" for d in G.values()))
    m, r = stats["methodes"], stats["mesures"]
    hub = ["# Les grilles", "",
           "Une grille dit à l'agent **quoi chercher** dans un article, et au chimiste **ce qu'il doit savoir** pour refaire le travail. Il y en a deux familles.", "",
           "| | [Grilles de méthode](methodes/README.md) | [Grilles de mesure](mesures/README.md) |", "|---|---|---|",
           "| Question | Comment le matériau a-t-il été fabriqué ? | Comment ses propriétés ont-elles été mesurées ? |",
           f"| Nombre | {m[0]} méthodes de synthèse | {r[0]} techniques de mesure |",
           f"| Cases essentielles | {m[1]} paramètres | {r[1]} réglages |", f"| Sources différentes | {m[2]} | {r[2]} |",
           f"| Validées | {m[3]} sur {m[0]} | {r[3]} sur {r[0]} |", "",
           "## Comment lire une grille", "",
           "1. **La fiche**, en tête : statut, qui l'a validée, qui l'a rédigée.", "2. **Les sources**, juste après, avec leur lien.",
           "3. **L'explication** : le principe, et ce que la grille couvre ou non.",
           "4. **Les paramètres ou réglages** : les essentiels, puis les recommandés, avec la raison et les sources de chacun.", "",
           "## Comment une grille est validée", "", "| Statut | Ce que cela veut dire |", "|---|---|",
           "| ⚪ À rédiger | Liste de départ, sans explication complète ni source |", "| 🟡 À valider | Rédigée et sourcée par un agent, pas encore relue par un humain |",
           "| 🟠 À revoir | Relue, avec des corrections demandées |", "| 🟢 Validée | Relue et acceptée ; le nom du relecteur est écrit dans la fiche |", ""]
    hub[4:4] = ["Voir aussi : [les paramètres communs à plusieurs grilles](parametres_communs.md) · [les décisions de l'auteur](A_TRANCHER.md) · [les règles du graphe et de l'extraction](../docs/regles.md) · [retour à l'accueil du projet](../README.fr.md)", ""]
    hub += [(ICI / "construction_grilles.md").read_text(encoding="utf-8")]
    tout = {"README.md": "\n".join(hub), **tout}
    for p, t in tout.items():
        (OUT / p).parent.mkdir(parents=True, exist_ok=True)
        (OUT / p).write_text(t.rstrip() + "\n", encoding="utf-8")
    print(len(tout), "pages", stats)
    charger("parametres_communs", ICI / "parametres_communs.py").main(SRC, OUT)


if __name__ == "__main__":
    main()
