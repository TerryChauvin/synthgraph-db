"""Vérifie contre Crossref les références des grilles (à lancer sur le PC : Crossref est bloqué depuis le cloud).

    python -I grilles/verifier_dois.py            # écrit grilles/verification_dois.md, met verifie=true quand le titre concorde

Pour chaque référence avec DOI : titre Crossref comparé au titre cité. Concordant → `verifie: true` dans le JSON.
Discordant ou inconnu → listé dans le rapport, JSON inchangé. Sans DOI → recherche par titre, proposition listée.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

G = Path(__file__).resolve().parent
UA = {"User-Agent": "synthese-materiaux-grilles/1.0"}


def simp(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)["message"]


def main():
    L = ["# Vérification Crossref des références des grilles", ""]
    n = ok = 0
    for f in sorted(list(G.glob("methodes/*.json")) + list(G.glob("mesures/*.json"))):
        d = json.loads(f.read_text(encoding="utf-8"))
        changed = False
        for r in d.get("references") or []:
            n += 1
            cit = r.get("citation") or ""
            try:
                if r.get("doi"):
                    m = get("https://api.crossref.org/works/" + urllib.parse.quote(r["doi"]))
                    titre = " ".join((m.get("title") or [""])[0].split())
                    if simp(titre)[:30] and simp(titre)[:30] in simp(cit):
                        if not r.get("verifie"):
                            r["verifie"] = True
                            changed = True
                        ok += 1
                    else:
                        L.append(f"- TITRE {f.stem} {r['id']} : DOI {r['doi']} → « {titre} » ; cité : {cit}")
                else:
                    q = urllib.parse.quote(cit[:250])
                    items = get(f"https://api.crossref.org/works?rows=1&query.bibliographic={q}").get("items") or []
                    if items:
                        t = " ".join((items[0].get("title") or [""])[0].split())
                        L.append(f"- SANS DOI {f.stem} {r['id']} : proposition {items[0].get('DOI')} « {t} » ; cité : {cit}")
                    else:
                        L.append(f"- SANS DOI {f.stem} {r['id']} : rien trouvé ; cité : {cit}")
            except Exception as e:
                L.append(f"- ECHEC {f.stem} {r['id']} : {r.get('doi')} ({e}) ; cité : {cit}")
            time.sleep(0.2)
        if changed:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    L.insert(2, f"{n} références, {ok} DOI concordants (passés à `verifie: true`). Ci-dessous, les cas à traiter à la main.\n")
    (G / "verification_dois.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{n} références, {ok} concordantes ; rapport grilles/verification_dois.md")


if __name__ == "__main__":
    sys.exit(main())
