"""Traduction des pages Markdown par segments.
python3 -I docs/traduction/traduire.py extraire   -> segments français sans traduction (id, texte)
python3 -I docs/traduction/traduire.py ecrire     -> écrit README.md, README.es.md, docs/en/ et docs/es/
Les pages anglaises et espagnoles ne se corrigent jamais à la main : corriger i18n/*.tsv, puis « ecrire ».
Traductions : i18n/*.tsv, une ligne « id<TAB>en<TAB>es ». L'id est l'empreinte du texte français."""
import hashlib, re, sys, os
from pathlib import Path
I18N = Path(__file__).resolve().parent / 'i18n'
R = Path(__file__).resolve().parents[2]
PAGES = {  # page française -> chemin dans docs/<langue>/ (None : README)
    'README.fr.md': None, 'docs/qualite.md': 'quality.md', 'docs/sources.md': 'sources.md', 'docs/audit.md': 'audit.md',
    'docs/pipeline.md': 'pipeline.md', 'docs/versions.md': 'versions.md', 'docs/structure.md': 'structure.md',
    'docs/regles.md': 'rules.md', 'docs/limites_et_avertissements.md': 'limits.md', 'docs/guide_chimiste.md': 'chemist_guide.md',
    'docs/methodologie_v1.md': 'methodology_v1.md', 'docs/methodologie_v2.md': 'methodology_v2.md',
    'docs/methodologie_v2_1.md': 'methodology_v2_1.md', 'audits/DECISIONS.md': 'decisions.md',
    'grilles/README.md': 'grids/README.md', 'grilles/parametres_communs.md': 'grids/common_parameters.md',
    'grilles/A_TRANCHER.md': 'grids/decisions.md'}
for _k, _n in (('methodes', 'methods'), ('mesures', 'measurements')):
    for _f in sorted((R / 'grilles' / _k).glob('*.md')):
        PAGES[f'grilles/{_k}/{_f.name}'] = f'grids/{_n}/{_f.name}'
LETTRE = re.compile(r'[A-Za-zÀ-ÿ]{2}')

def cible(page, lang):
    n = PAGES[page]
    return ('README.md' if lang == 'en' else f'README.{lang}.md') if n is None else f'docs/{lang}/{n}'

def hid(t): return hashlib.sha1(t.encode()).hexdigest()[:6]

def urls(t):
    """Remplace les adresses des liens par leur rang."""
    L = []
    def f(m): L.append(m[1]); return f']({len(L)})'
    return re.sub(r'\]\(([^)\s]+)\)', f, t), L

BARRE = '<!-- langues -->'
ALT = {  # textes alternatifs des images : français -> (anglais, espagnol)
    'Base contre la littérature': ('Database versus literature', 'Base frente a la literatura'),
    'Base contre plages de référence relevées sur le web': ('Database versus reference ranges found on the web', 'Base frente a intervalos de referencia de la web'),
    'Branches sans résultat ni caractérisation': ('Branches without results or characterization', 'Ramas sin resultado ni caracterización'),
    'Chiffres clés de la base': ('Key figures of the database', 'Cifras clave de la base'),
    "Exemple d'une voie et de ses branches : Sb2S3 à 120, 150 et 180 °C": ('Example of a route and its branches: Sb2S3 at 120, 150 and 180 °C', 'Ejemplo de una ruta y sus ramas: Sb2S3 a 120, 150 y 180 °C'),
    'Modèle de données de la base': ('Data model of the database', 'Modelo de datos de la base'),
    'Motifs des limites de reproductibilité': ('Reasons for the reproducibility limits', 'Motivos de los límites de reproducibilidad'),
    'Mécanisme de formation : auteurs contre critique scientifique': ('Formation mechanism: authors versus scientific review', 'Mecanismo de formación: autores frente a crítica científica'),
    'Paramètres essentiels par méthode': ('Essential parameters by method', 'Parámetros esenciales por método'),
    'Pipeline détaillé : consignes et règles de vérification par étape': ('Detailed pipeline: instructions and checking rules by step', 'Pipeline detallado: instrucciones y reglas de verificación por paso'),
    'Pipeline multi-agent : article, extraction, contrôle, deux critiques, correction, audit, base': ('Multi-agent pipeline: article, extraction, check, two reviews, correction, audit, database', 'Pipeline multiagente: artículo, extracción, control, dos críticas, corrección, auditoría, base'),
    'Propriétés attendues les moins renseignées': ('Least reported expected properties', 'Propiedades esperadas menos informadas'),
    "Ré-extraction à l'aveugle (20)": ('Blind re-extraction (20)', 'Reextracción a ciegas (20)'),
    "Ré-extraction à l'aveugle de 20 publications": ('Blind re-extraction of 20 publications', 'Reextracción a ciegas de 20 publicaciones'),
    'Types de synthèse (classement par mots-clés de la méthode)': ('Types of synthesis (classified by method keywords)', 'Tipos de síntesis (clasificados por palabras clave del método)'),
    'Voies de base de matériau par famille': ('Base routes of materials by family', 'Rutas de base de materiales por familia'),
    'Étapes 1 et 2 : préparation du contexte et extraction': ('Steps 1 and 2: context preparation and extraction', 'Pasos 1 y 2: preparación del contexto y extracción'),
    'Étapes 3 et 4 : chargement et deux critiques en parallèle': ('Steps 3 and 4: loading and two parallel reviews', 'Pasos 3 y 4: carga y dos críticas en paralelo'),
    'Étapes 5 et 6 : décision et correction': ('Steps 5 and 6: decision and correction', 'Pasos 5 y 6: decisión y corrección'),
    'Étapes 7 à 9 : clôture, audit de palier, analyses et site': ('Steps 7 to 9: closing, batch audit, analyses and site', 'Pasos 7 a 9: cierre, auditoría de lote, análisis y sitio')}
LANG = None
FIXE = [('et coll.', 'et al.', 'et al.'), ('liste complète des auteurs non relevée', 'full author list not recorded', 'lista completa de autores no recogida'),
        ('en ligne en', 'online in', 'en línea en'), ('2e édition', '2nd edition', '2.ª edición'), ('support de cours', 'lecture notes', 'apuntes de curso')]
MOIS_EN = ' Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')
FIXE += [(f, e, s) for f, e, s in zip('janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(),
         'January February March April May June July August September October November December'.split(),
         'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()) if f not in ('mai', 'mars')]
def BIB(x):
    for f, en, es in FIXE if LANG else []: x = x.replace(f, en if LANG == 'en' else es)
    return x

def segments(txt, tr):
    """Parcourt la page ; tr(segment, genre) rend le texte de remplacement."""
    out, code = [], None
    for l in txt.split('\n'):
        m = re.match(r'\s*(?:> )?```(\w*)', l)
        if m:
            code = None if code is not None else (m[1] or 'txt'); out.append(l); continue
        if code == 'mermaid':
            if re.match(r'\s*(classDef|class |flowchart|direction|style|linkStyle|end\b)', l): out.append(l); continue
            l = re.sub(r'"([^"]*)"', lambda m: '"' + tr(m[1], 'mer') + '"', l)
            l = re.sub(r'\|([^|"]+)\|', lambda m: '|' + tr(m[1], 'mer') + '|', l)
            out.append(l); continue
        if code is not None:
            if code == 'txt':
                m = re.match(r'(.*?\s{2,}#? ?)(.*)$', l) if '#' in l or '  ' in l else None
                if m and LETTRE.search(m[2]): l = m[1] + tr(m[2], 'txt')
            out.append(l); continue
        if l.startswith(BARRE) or re.match(r'\s*<!--.*-->\s*$', l) or not LETTRE.search(l): out.append(l); continue
        q = re.match(r'(\s*(?:> ?)*)', l)[1]; b = l[len(q):]
        if b.startswith('|'):
            c = re.split(r'(?<!\\)\|', b)
            if re.search(r'\]\(https?://', b):
                c = [('\0' + ' ' + BIB(x.strip()) + ' ' if re.search(r'\b(1[89]|20)\d\d\b', x) and x.count(',') > 1 and '](' not in x else x) for x in c]
            out.append(q + '|'.join(x[1:] if x.startswith('\0') else x if not LETTRE.search(x) else ' ' + tr(x.strip(), 'cel') + ' ' for x in c)); continue
        m = re.match(r'((?:#{1,6} |[-*] (?:\[.\] )?|\d+\. |<sub>|<summary>|<p[^>]*>)?)(.*?)((?:</sub>|</summary>|</p>)?)$', b)
        out.append(q + m[1] + (tr(m[2], 'txt') if LETTRE.search(m[2]) else m[2]) + m[3])
    return '\n'.join(out)

def neutre(t):
    """Rien à traduire : code, nombres, images, noms de fichiers."""
    s = re.sub(r'`[^`]*`|<[^>]+>|https?://\S+|\]\(\d+\)|!\[', ' ', t)
    return not LETTRE.search(s)

def dico():
    d = {}
    for f in sorted(I18N.glob('*.tsv')):
        for l in f.read_text().split('\n'):
            if l.strip():
                p = l.split('\t')
                assert len(p) == 3, (f.name, l[:80])
                d[p[0]] = p[1:]
    return d

def slug(t):
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', re.sub(r'<[^>]+>|[*`]', '', t)).strip().lower()
    return re.sub(r'[^\w\- ]', '', t).replace(' ', '-')

def noms_grilles(d):
    """Nom de chaque grille tel que traduit dans le README : le même partout."""
    N, src = {}, (R / 'README.fr.md').read_text()
    lk = re.compile(r'\[([^\]]+)\]\((\d+)\)')
    def f(s, g):
        t, L = urls(s)
        if hid(t) in d and any(re.match(r'grilles/m\w+/(?!README)', u) for u in L):
            v = [dict((n, x) for x, n in lk.findall(y)) for y in d[hid(t)]]
            for x, n in lk.findall(t): N[x] = (v[0][n], v[1][n])
        return s
    segments(src, f)
    return N

def barre(p, lang):
    """Choix de la langue, en tête de chaque page."""
    ici = p if lang == 'fr' else cible(p, lang)
    o = []
    for l, nom in (('en', 'English'), ('fr', 'Français'), ('es', 'Español')):
        u = p if l == 'fr' else cible(p, l)
        o.append(f'<b>{nom}</b>' if l == lang else f'<a href="{os.path.relpath(u, os.path.dirname(ici) or ".")}">{nom}</a>')
    return BARRE + '<p align="center">' + ' · '.join(o) + '</p>\n\n'

def sans_barre(t): return re.sub(r'^' + re.escape(BARRE) + r'.*\n\n?', '', t)

def titres(txt):
    L, code = [], False
    for l in txt.split('\n'):
        if l.lstrip().startswith('```'): code = not code
        m = None if code else re.match(r'#{1,6} (.*)', l)
        if m: L.append(slug(m[1]))
    return L

if __name__ == '__main__':
    d = dico()
    if sys.argv[1] == 'extraire':
        vu = set()
        for p in sys.argv[2:] or PAGES:
            print('##', p)
            def f(s, g):
                t = urls(s)[0]; h = hid(t)
                if h not in d and h not in vu and not neutre(t): vu.add(h); print(h + '\t' + t)
                return s
            segments((R / p).read_text(), f)
    else:
        B = R; manque = 0
        NG = noms_grilles(d); print(len(NG), 'noms de grilles')
        for k, lang in enumerate(('en', 'es')):
            LANG = lang
            brut = {}
            for p in PAGES:
                def f(s, g):
                    global manque
                    t, L = urls(s)
                    if neutre(t): return s
                    if hid(t) not in d: manque += 1; return s
                    r = NG[t][k] if t in NG else d[hid(t)][k]
                    for x, n in re.findall(r'\[([^\]]+)\]\((\d+)\)', t):
                        if x in NG: r = re.sub(r'\[[^\]]+\]\(' + n + r'\)', lambda m: '[' + NG[x][k] + '](' + n + ')', r)
                    n = sorted(int(x) for x in re.findall(r'\]\((\d+)\)', r))
                    assert n == list(range(1, len(L) + 1)), (p, lang, t[:80], r[:80])
                    return re.sub(r'\]\((\d+)\)', lambda m: '](' + L[int(m[1]) - 1] + ')', r)
                brut[p] = segments(sans_barre((B / p).read_text()), f)
            anc = {p: (titres((B / p).read_text()), titres(brut[p])) for p in PAGES}
            for p, t in brut.items():
                dst = cible(p, lang)
                def lien(u):
                    if re.match(r'https?:|mailto:', u): return u
                    x, _, a = u.partition('#')
                    q = os.path.normpath(os.path.join(os.path.dirname(p), x)) if x else p
                    if q in PAGES:
                        if a and a in anc[q][0]: a = anc[q][1][anc[q][0].index(a)]
                        n = cible(q, lang)
                    else: n = q
                    if re.search(r'_fr(_\w+)?\.(svg|png|pdf|html)$', n):  # image traduite, sinon anglaise, sinon française
                        for v in (lang, 'en'):
                            w = re.sub(r'_fr(?=(_\w+)?\.\w+$)', '_' + v, n)
                            if (B / w).exists(): n = w; break
                    r = '' if n == dst and a else os.path.relpath(n, os.path.dirname(dst) or '.')
                    return r + ('#' + a if a else '')
                t = re.sub(r'\]\(([^)\s]+)\)', lambda m: '](' + lien(m[1]) + ')', t)
                t = re.sub(r'(href|src|srcset)="([^"]+)"', lambda m: f'{m[1]}="{lien(m[2])}"', t)
                t = re.sub(r'alt="([^"]*)"', lambda m: 'alt="' + ALT.get(m[1].replace('&#x27;', "'"), (m[1],) * 2)[k].replace('"', '&quot;') + '"', t)
                if lang == 'en':  # dates seules dans une case : jour/mois devient non ambigu
                    t = re.sub(r'(?<=\| )(\d\d)/(\d\d)/(20\d\d)(?= \|)', r'\3-\2-\1', t)
                    t = re.sub(r'(?<=\| )(\d\d)/(0[1-9]|1[0-2])(?= \|)', lambda m: MOIS_EN[int(m[2])] + ' ' + str(int(m[1])), t)
                t = barre(p, lang) + t
                (B / dst).parent.mkdir(parents=True, exist_ok=True); (B / dst).write_text(t)
        for p in PAGES:
            (B / p).write_text(barre(p, 'fr') + sans_barre((B / p).read_text()))
        print('segments sans traduction :', manque)
