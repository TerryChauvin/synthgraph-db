"""Cartes SVG anglaises et espagnoles à partir des cartes françaises (textes remplacés, tracés inchangés)."""
import re
T='''Ré-extraction à l'aveugle (V1, 20 publications)§Blind re-extraction (V1, 20 publications)§Reextracción a ciegas (V1, 20 publicaciones)
paramètres confirmés§parameters confirmed§parámetros confirmados
résultats confirmés§results confirmed§resultados confirmados
paramètres retrouvés§parameters recovered§parámetros encontrados
résultats retrouvés§results recovered§resultados encontrados
confirmé : l’aveugle et la base concordent§confirmed: blind pass and database agree§confirmado: la prueba ciega y la base coinciden
Paramètres essentiels (V1, liste courte)§Essential parameters (V1, short list)§Parámetros esenciales (V1, lista corta)
cités dans l’article§stated in the article§citados en el artículo
déclarés « non cité »§declared "not stated"§declarados «no citado»
non renseignés§not filled in§sin rellenar
non renseigné : l’agent n’a rien écrit§not filled in: the agent wrote nothing§sin rellenar: el agente no escribió nada
Paramètres essentiels trouvés, par version§Essential parameters found, by version§Parámetros esenciales encontrados, por versión
trouvé§found§hallado
cherché, absent de l’article§searched, not in article§buscado, no está
sans objet§not applicable§no aplicable
jamais cherché§never searched§nunca buscado
567 cases demandées par les grilles V2.1, 50 publications§567 cells required by the V2.1 grids, 50 publications§567 casillas pedidas por las plantillas V2.1, 50 publicaciones
Voies de base par famille§Base routes by family§Rutas de base por familia
composite§composite§material compuesto
oxyde§oxide§óxido
pérovskite§perovskite§perovskita
nanoparticule métalliq…§metal nanoparticle§nanopartícula metálica
autre§other§otro
chalcogénure§chalcogenide§calcogenuro
quantum dot§quantum dot§punto cuántico
Limites de reproductibilité§Reproducibility limits§Límites de reproducibilidad
incohérence interne de…§internal inconsistency§incoherencia interna
preuve non discriminan…§inconclusive evidence§prueba no concluyente
interprétation contest…§disputed interpretation§interpretación discutible
bilan de matière / stœ…§mass balance / stoich.§balance de materia
annexe absente du dépôt§missing suppl. file§anexo ausente
conditions manquantes§missing conditions§faltan condiciones
quantités manquantes§missing amounts§faltan cantidades
unité ou lecture ambig…§ambiguous unit/reading§unidad ambigua
Types de synthèse§Types of synthesis§Tipos de síntesis
hydrothermal§hydrothermal§hidrotermal
précipitation§precipitation§precipitación
solvothermal§solvothermal§solvotermal
non classée§unclassified§sin clasificar
voie verte / bio§green / bio route§ruta verde / bio
dépôt de film§film deposition§depósito de película
réduction chimique§chemical reduction§reducción química
Propriétés étudiées (% des voies)§Properties studied (% of routes)§Propiedades estudiadas (% de las rutas)
morphologie§morphology§morfología
structure§structure§estructura
composition§composition§composición
optique§optical§óptica
fonctionnelle (catalyse…)§functional (catalysis…)§funcional (catálisis…)
texture (BET, pores)§texture (BET, pores)§textura (BET, poros)
électrochimie§electrochemistry§electroquímica
thermique§thermal§térmica
électrique§electrical§eléctrica
V1 · 5 338 voies · une voie compte une fois par groupe§V1 · 5,338 routes · a route counts once per group§V1 · 5 338 rutas · una ruta cuenta una vez por grupo
Respect de la science (V1, 2 988 voies jugées)§Scientific soundness (V1, 2,988 routes judged)§Respeto de la ciencia (V1, 2 988 rutas juzgadas)
voie cohérente§consistent route§ruta coherente
voie douteuse§doubtful route§ruta dudosa
voie incohérente§inconsistent route§ruta incoherente
invérifiable§unverifiable§inverificable
jugement porté sur la voie publiée par les auteurs§judgment on the route as published by the authors§juicio sobre la ruta publicada por los autores
V1, V2 et V2.1 sur les mêmes 50 publications§V1, V2 and V2.1 on the same 50 publications§V1, V2 y V2.1 en las mismas 50 publicaciones
Paramètres essentiels trouvés§Essential parameters found§Parámetros esenciales hallados
Nombres des tableaux repris§Numbers recovered, tables§Números recogidos, tablas
Nombres des résultats repris§Numbers recovered, results§Números recogidos, resultados
Nombres de la partie§Numbers recovered,§Números recogidos,
expérimentale repris§experimental section§parte experimental
Propriétés nommées avec le§Properties named with the§Propiedades nombradas con el
vocabulaire commun§common vocabulary§vocabulario común
Résultats reliés à leur mesure§Results linked to measurement§Resultados unidos a su medida
V1 : après critiques et correction ; V2 et V2.1 : extraction seule§V1: after reviews and correction; V2 and V2.1: extraction only§V1: tras críticas y corrección; V2 y V2.1: solo extracción'''
D={a:(b,c) for a,b,c in (l.split('§') for l in T.split('\n'))}
import html
for n in 'aveugle2 essentiels2 evolution familles limites methodes proprietes science versions'.split():
    s=open(f'carte_{n}_fr.svg').read()
    for k,l in enumerate(('en','es')):
        def f(m):
            t=html.unescape(m[2])
            if t in D: return m[1]+html.escape(D[t][k],quote=True)+m[3]
            if re.search(r'[a-zé]{4}',t) : print('NON TRADUIT',n,t)
            if l=='en': t=re.sub(r'(\d),(\d)',r'\1.\2',t); t=re.sub(r'(\d)[\s\u202f\u00a0](\d)',r'\1,\2',t); t=re.sub(r'(\d)[\s\u202f\u00a0]%',r'\1%',t)
            return m[1]+t+m[3]
        r=re.sub(r'(>)([^<>]+)(</text>)',f,s); r=re.sub(r'(aria-label=")([^"]*)(")',f,r)
        open(f'carte_{n}_{l}.svg','w').write(r)
