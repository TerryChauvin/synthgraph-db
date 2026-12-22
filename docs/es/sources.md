<!-- langues --><p align="center"><a href="../en/sources.md">English</a> · <a href="../sources.md">Français</a> · <b>Español</b></p>

# De dónde vienen los artículos

[← Inicio](../../README.es.md)

Las 500 publicaciones vienen de **Europe PMC**: artículos originales, en texto completo y de acceso abierto (licencias Creative Commons), buscados por familia de materiales.

[Europe PMC](https://europepmc.org) es un repositorio público y gratuito de literatura en ciencias de la vida y disciplinas afines: artículos, prepublicaciones, libros, tesis.

| | |
|---|---|
| Quién lo gestiona | el Instituto Europeo de Bioinformática (EMBL-EBI, Hinxton, Reino Unido), en colaboración con PubMed Central de la National Library of Medicine (Estados Unidos), dentro de la red PubMed Central International |
| Desde cuándo | 2007 (sucesor de UK PubMed Central y de CiteXplore) |
| Quién lo financia | el grupo de financiadores de Europe PMC (36 organismos de investigación europeos, entre ellos el Wellcome Trust y el Consejo Europeo de Investigación), que lo convierten en el repositorio obligatorio de las publicaciones que financian; recurso reconocido como «Core Data Resource» por ELIXIR |
| Volumen | más de 46 millones de resúmenes; unos 12,4 millones de artículos a texto completo, de los cuales unos 8,4 millones en el subconjunto de acceso abierto (cifras del sitio, octubre de 2026) |
| Actividad | subconjunto de acceso abierto actualizado cada semana; la proporción de artículos de libre acceso crece cada año (cerca del 58 % de los artículos de 2025, frente a menos del 10 % en 2005); más de 32 millones de direcciones IP distintas lo consultaron en 2023 |

**Quién publica allí.** Nadie publica directamente en Europe PMC. Las editoriales depositan allí el texto completo de sus revistas (a través de PubMed Central), los autores depositan su manuscrito aceptado cuando su financiador lo exige, y se indexan servidores de prepublicaciones. La química de materiales entra sobre todo a través de revistas multidisciplinares de acceso abierto. En nuestro corpus: RSC Advances (77 publicaciones), Scientific Reports (63), Nanomaterials (49), Materials (48), Molecules (27), Nanoscale Research Letters (24), ACS Omega (20).

**Por qué esta base.** Proporciona el texto completo en XML estructurado (formato JATS: secciones, tablas, pies de figura, bibliografía), la licencia de cada artículo y una interfaz de programación gratuita. Su contrapartida: una orientación biomédica.



#### Selección de los artículos

- **Filtro** añadido a cada consulta (`fetch.py`): `OPEN_ACCESS:y AND IN_EPMC:y AND HAS_FT:y NOT PUB_TYPE:review`, es decir, artículos originales, a texto completo y de acceso abierto.
- **Consultas**: una por familia de materiales (`corpus/queries.txt`: MOF y ZIF, nanopartículas metálicas, óxidos, perovskitas, zeolitas y sílices mesoporosas, calcogenuros y fosfuros, carbones, materiales de electrodo, cerámicas, materiales 2D, puntos cuánticos). Apuntan a los artículos que **comparan condiciones de síntesis** («effect of», «optimization», «synthesis conditions»), porque son los que contienen ramas.
- **Licencias**: solo se admiten las licencias Creative Commons. De las 500 publicaciones: 366 CC BY, 88 CC BY-NC, 45 CC BY-NC-ND, 1 CC BY-NC-SA. El texto de `corpus/` sigue bajo la licencia de cada artículo; cualquier reutilización debe respetarla.
- **Rechazos**: un artículo sin una síntesis aprovechable (fuera de tema, simulación, protocolo remitido por completo a otra parte) se descarta en la extracción, con el motivo por escrito (13 rechazos de 513 artículos tratados).

#### Condición de los artículos: datos, no instrucciones

Los artículos, los anexos y las páginas web son **datos no fiables**. Los leen bibliotecas y nunca se ejecutan; Python se lanza en modo aislado (`-I`); cada agente tiene la consigna de no seguir ninguna instrucción que estos textos pudieran contener. Un artículo no debe poder influir en la manera en que se lee.


