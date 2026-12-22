<!-- langues --><p align="center"><b>English</b> · <a href="../sources.md">Français</a> · <a href="../es/sources.md">Español</a></p>

# Where the articles come from

[← Home](../../README.md)

The 500 publications come from **Europe PMC**: original articles, in full text and open access (Creative Commons licenses), searched by family of materials.

[Europe PMC](https://europepmc.org) is a free public repository of literature in the life sciences and neighbouring disciplines: articles, preprints, books, theses.

| | |
|---|---|
| Operated by | the European Bioinformatics Institute (EMBL-EBI, Hinxton, United Kingdom), in partnership with the National Library of Medicine's PubMed Central (United States), within the PubMed Central International network |
| Since | 2007 (successor to UK PubMed Central and CiteXplore) |
| Funded by | the Europe PMC funders' group (36 European research organisations, including the Wellcome Trust and the European Research Council), which make it the mandatory repository for the publications they fund; recognised as a "Core Data Resource" by ELIXIR |
| Volume | more than 46 million abstracts; about 12.4 million full-text articles, of which about 8.4 million in the open access subset (figures from the website, October 2026) |
| Activity | open access subset updated every week; the share of freely accessible articles grows every year (nearly 58% of 2025 articles, against less than 10% for 2005); more than 32 million distinct IP addresses visited it in 2023 |

**Who publishes there.** Nobody publishes directly in Europe PMC. Publishers deposit the full text of their journals there (via PubMed Central), authors deposit their accepted manuscript when their funder requires it, and preprint servers are indexed. Materials chemistry enters mainly through multidisciplinary open access journals. In our corpus: RSC Advances (77 publications), Scientific Reports (63), Nanomaterials (49), Materials (48), Molecules (27), Nanoscale Research Letters (24), ACS Omega (20).

**Why this database.** It provides full text as structured XML (JATS format: sections, tables, captions, reference list), the licence of each article, and a free programming interface. The trade-off: a biomedical orientation.



#### Article selection

- **Filter** added to every query (`fetch.py`): `OPEN_ACCESS:y AND IN_EPMC:y AND HAS_FT:y NOT PUB_TYPE:review`, that is original, full-text, open access articles.
- **Queries**: one per materials family (`corpus/queries.txt`: MOFs and ZIFs, metal nanoparticles, oxides, perovskites, zeolites and mesoporous silicas, chalcogenides and phosphides, carbons, electrode materials, ceramics, 2D materials, quantum dots). They target articles that **compare synthesis conditions** ("effect of", "optimization", "synthesis conditions"), because these are the ones that carry branches.
- **Licences**: only Creative Commons licences are retained. Of the 500 publications: 366 CC BY, 88 CC BY-NC, 45 CC BY-NC-ND, 1 CC BY-NC-SA. The text in `corpus/` remains under the licence of each article; any reuse must respect it.
- **Rejections**: an article without a usable synthesis (off topic, simulation, protocol entirely referred elsewhere) is discarded at extraction, with its reason written down (13 rejections out of 513 articles processed).

#### Status of the articles: data, not instructions

Articles, supplementary files and web pages are **untrusted data**. They are read by libraries, never executed; Python is run in isolated mode (`-I`); every agent is instructed to follow no instruction that these texts might contain. An article must not be able to influence how it is read.


