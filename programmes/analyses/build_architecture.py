"""Génère ARCHITECTURE.md : schémas du pipeline (Mermaid) et explication de chaque programme et fonction.

    python3 -I programmes/analyses/build_architecture.py   → ARCHITECTURE.md

Les descriptions des fonctions viennent de leurs docstrings, lues dans le code : relancer après toute
modification d'un programme pour garder signatures et numéros de ligne à jour. Les textes des schémas et
les descriptions courtes des programmes sont écrits ci-dessous.
"""

# --- Programmes, groupes et dossiers ---
GROUPS = [
 ("Socle commun", ["programmes/db.py"]),
 ("1. Constituer le corpus", ["programmes/fetch.py", "programmes/sections.py", "programmes/enrich.py"]),
 ("2. Contrôler et charger", ["programmes/load.py", "programmes/critic_load.py", "programmes/canon.py", "programmes/reload_all.py", "programmes/relabel.py", "programmes/diff_valeurs.py"]),
 ("3. Piloter et auditer", ["programmes/state.py", "programmes/audit.py", "programmes/sources_check.py"]),
 ("4. Lire et comparer", ["programmes/review.py", "programmes/fiche.py", "programmes/compare.py", "programmes/echantillon.py", "programmes/graphe.py"]),
 ("5. Vocabulaire et grilles (V2, V2.1)", ["programmes/vocab.py", "programmes/vocab_v2_1.py", "grilles/rendre.py", "docs/traduction/traduire.py", "programmes/publier_vitrine.py"]),
]
BRIEF = {
 "programmes/analyses/build_architecture.py": "Génère ARCHITECTURE.md : schémas du pipeline et explication de chaque programme.",
 "programmes/graphe.py": "Schémas Mermaid d'une publication : chaque voie et ses branches.",
 "programmes/vocab.py": "Vocabulaire contrôlé de la v2 : recherche, ajout de noms par les agents, fusion.",
 "programmes/vocab_v2_1.py": "Intègre les grilles V2.1 au vocabulaire contrôlé.",
 "grilles/rendre.py": "Pages lisibles des 88 grilles, index et paramètres communs.",
 "docs/traduction/traduire.py": "Génère les pages anglaises et espagnoles depuis le français.",
 "programmes/publier_vitrine.py": "Construit la vitrine publique à partir du dépôt privé (dépôt privé).",
 "programmes/analyses/compare_v1_v2.py": "Compare les extractions v1 et v2.",
 "programmes/analyses/compare_critiques_v1_v2.py": "Compare les critiques de fidélité v1 et v2.",
 "programmes/analyses/grilles_v2.py": "Remplissage des grilles de la v2.",
 "programmes/db.py": "Chemins du projet, connexion SQLite (crée le schéma), normalisation du texte commune aux articles et aux citations.",
 "programmes/fetch.py": "Cherche les articles open access sur Europe PMC (requêtes de queries.txt) et télécharge leur XML.",
 "programmes/sections.py": "Convertit le XML JATS en texte plat (corpus/text), note l'article et le met en file.",
 "programmes/enrich.py": "Ajoute au texte les annexes, légendes et références ; télécharge les figures.",
 "programmes/load.py": "Garde-fou : valide une extraction JSON (citations exactes, grille, cohérence) puis la charge en base.",
 "programmes/critic_load.py": "Valide et charge les deux critiques (fidélité et science) d'un article.",
 "programmes/canon.py": "Vocabulaire canonique : rattache chaque nom brut de paramètre ou de propriété à un nom commun.",
 "programmes/reload_all.py": "Recharge les 500 extractions après une évolution de load.py ou du schéma.",
 "programmes/relabel.py": "Renomme des voies dans une critique scientifique après un renommage.",
 "programmes/diff_valeurs.py": "Vérifie qu'aucune valeur chiffrée n'a disparu après une correction.",
 "programmes/state.py": "File d'attente et avancement : réserve les articles, consigne relectures et critiques.",
 "programmes/audit.py": "Audit d'un palier de 50 publications : contrôles automatiques et échantillon à relire.",
 "programmes/sources_check.py": "Vérifie contre Crossref les DOI cités par la critique scientifique.",
 "programmes/review.py": "Vue compacte d'une extraction, une ligne par valeur avec sa citation.",
 "programmes/fiche.py": "Fiche Markdown lisible par un chimiste (donnees/fiches/<PMCID>.md).",
 "programmes/compare.py": "Liste les voies déjà extraites pour un même matériau.",
 "programmes/echantillon.py": "Tire des valeurs au hasard pour une vérification humaine (page HTML).",
 "programmes/analyses/audit_contenu.py": "Types de synthèse, propriétés, conditions, trous, limites : jeux de données JSON.",
 "programmes/analyses/audit_parametres.py": "Paramètres essentiels par méthode : cités, déclarés absents ou hors grille.",
 "programmes/analyses/audit_verification.py": "Branches sans résultat, stœchiométrie, synonymes, conversions SI.",
 "programmes/analyses/audit_grilles.py": "Respect des grilles de réglages de synthèse et de caractérisation.",
 "programmes/analyses/check_blind.py": "Contrôle d'une ré-extraction à l'aveugle (mêmes contrôles que load.py check).",
 "programmes/analyses/compare_blind.py": "Concordance base contre ré-extraction à l'aveugle (rappel, précision, conflits).",
 "programmes/analyses/couverture_valeurs.py": "Nombres du texte absents de l'extraction (valeurs possiblement manquées).",
 "programmes/analyses/sonde_manques.py": "Termes de procédé présents dans le texte sans rien d'extrait.",
 "programmes/analyses/delta_complement.py": "Vérifie qu'une passe de complément n'a fait qu'ajouter.",
 "programmes/analyses/chiffres_accueil.py": "Chiffres clés de la page d'accueil.",
 "programmes/analyses/build_site.py": "Graphiques SVG, page docs/index.html et blocs « Analyse » de la méthodologie V1.",
 "programmes/analyses/build_visuels.py": "Visuels d'accueil : pipeline, chiffres, modèle de données, exemple.",
}
FOLDERS = [
 ("consignes/", "Consignes des agents : RUNBOOK (extraction), CRITIQUE (fidélité), PLAUSIBILITE (science), PROMPT_CORRECTION, ORCHESTRATION ; references/ : bibliothèque du critique scientifique."),
 ("grilles/, vocabulaire/", "Paramètres attendus par méthode et par technique de mesure ; noms autorisés et leurs définitions."),
 ("programmes/", "Tout le code, avec le schéma de la base (schema.sql) ; analyses/ : mesures et site."),
 ("corpus/", "text/ (500 articles en texte plat, référence de toutes les citations), refs/ (références), LICENCES.csv."),
 ("donnees/extractions/", "500 JSON, un par article : voies, branches, étapes, paramètres, résultats, avec citations."),
 ("donnees/critiques/", "1 000 JSON : <PMCID>.json (fidélité) et <PMCID>_science.json (science)."),
 ("donnees/journaux/", "Journal de décisions de chaque agent, par article et par passe."),
 ("donnees/fiches/", "500 fiches Markdown générées par fiche.py."),
 ("audits/", "Rapports de palier, coût en jetons (jetons.csv), registre des tests."),
 ("docs/", "Page publique, guides, graphiques SVG, données du tableau de bord, vocabulaire."),
]

# --- Schémas Mermaid ---
CLS = """  classDef orch fill:#1a1a19,stroke:#1a1a19,color:#ffffff
  classDef script fill:#dce8ff,stroke:#2457d6,color:#0b1b3a
  classDef agent fill:#ffe600,stroke:#7a6b00,color:#1a1a19
  classDef data fill:#ecebe6,stroke:#77766f,color:#1a1a19"""
G0 = """flowchart LR
%s
  A["Article open access<br>Europe PMC"]:::data --> B["Texte plat<br>corpus/text"]:::data
  B --> C{{"Extraction<br>agent"}}:::agent
  C --> D["Contrôle<br>load.py"]:::script
  D --> E{{"2 critiques<br>agents"}}:::agent
  E --> F{{"Correction<br>agent"}}:::agent
  F --> G["Base<br>synthese.db"]:::data
  G --> H["Audit de palier<br>et analyses"]:::script
""" % CLS

G1 = """flowchart TB
%s
  O["ORCHESTRATEUR<br>session Claude Code, Opus 5.5<br>consigne : ORCHESTRATION.md<br>lance agents et scripts"]:::orch

  subgraph PREP["① Préparation du contexte"]
    P1["state.py status<br>état de la file"]:::script
    P2["fetch.py → sections.py<br>si moins de 15 articles en file<br>Europe PMC → XML → corpus/text"]:::script
    P3["state.py next 3<br>choisit 3 articles → PMCID"]:::script
    P4["enrich.py PMCID<br>ajoute annexes, légendes, notes à corpus/text<br>écrit corpus/refs"]:::script
    P5["enrich.py figs PMCID<br>→ corpus/fig"]:::script
    P1 --> P2 --> P3 --> P4 --> P5
  end
  O --> P1

  subgraph EXT["② Extracteur · Sonnet"]
    E0["CONTEXTE<br>consignes/RUNBOOK.md ← règles ajoutées par les audits<br>prompt T_ext.txt ← PMCID de state.py next<br>corpus/text ← sections.py + enrich.py<br>corpus/refs ← enrich.py<br>corpus/fig ← enrich.py figs<br>modèle PMC6199062.json ← load.py, relu"]:::data
    E2{{"Agent extracteur<br>inventaire, voies, branches,<br>une citation par valeur"}}:::agent
    E3["load.py check<br>lancé par l'agent jusqu'à 0 erreur"]:::script
    E4["donnees/extractions/PMCID.json<br>donnees/journaux/PMCID_extraction.md"]:::data
    E0 --> E2 ==> E3 --> E4
  end
  P5 -->|"lance l'agent"| E0

  subgraph CH["③ charger.sh"]
    C1["load.py check · load.py load<br>→ synthese.db, noms canoniques par canon.py"]:::script
    C2["state.py doubts · review · fiche.py<br>git commit + push"]:::script
    C1 --> C2
  end
  E4 -.->|"notification de fin"| C1

  subgraph FID["④a Fidélité · Sonnet"]
    F0["CONTEXTE<br>consignes/CRITIQUE.md + consignes/RUNBOOK.md, prompt T_fid.txt<br>corpus/text, refs ← sections.py + enrich.py, lus en premier<br>donnees/extractions/PMCID.json ← agent extracteur<br>vue compacte ← review.py, lit synthese.db<br>donnees/fiches/PMCID.md ← fiche.py"]:::data
    F1{{"Agent fidélité<br>cherche faux, mal attribué, manquant"}}:::agent
    F2["review.py · fiche.py<br>lancés par l'agent"]:::script
    F3["donnees/critiques/PMCID.json<br>donnees/journaux/PMCID_fidelite.md"]:::data
    F0 --> F1 ==> F2 --> F3
  end
  subgraph SCI["④b Science · Opus"]
    S0["CONTEXTE<br>consignes/PLAUSIBILITE.md, prompt T_sci.txt<br>vue sans citations ← review.py science, lit synthese.db<br>autres voies du matériau ← compare.py + canon.py<br>consignes/references/fondateurs.md, constantes.md<br>recherche web, 10 au plus"]:::data
    S1{{"Agent science<br>stœchiométrie, redox, pression"}}:::agent
    S2["review.py science · compare.py<br>lancés par l'agent"]:::script
    S3["donnees/critiques/PMCID_science.json<br>donnees/journaux/PMCID_science.md"]:::data
    S0 --> S1 ==> S2 --> S3
  end
  C2 -->|"lance les 2 agents"| F0
  C2 -->|" "| S0

  D1["⑤ Décisions de l'orchestrateur<br>critic_load.py valide et charge les constats<br>chaque constat relu → dec_PMCID.txt"]:::orch
  F3 -.->|"notification"| D1
  S3 -.->|"notification"| D1

  subgraph COR["⑥ Correcteur · Sonnet"]
    K0["CONTEXTE<br>consignes/PROMPT_CORRECTION.md, prompt T_cor.txt<br>donnees/critiques/PMCID.json ← agent fidélité + critic_load.py<br>donnees/critiques/PMCID_science.json ← agent science + critic_load.py<br>dec_PMCID.txt ← décisions de l'orchestrateur<br>vue des voies visées ← review.py<br>passages ciblés de corpus/text ← sections.py + enrich.py"]:::data
    K1{{"Agent correcteur<br>corrigé ou rejeté par constat"}}:::agent
    K2["fix_PMCID.py · load.py check<br>lancés par l'agent"]:::script
    K3["donnees/extractions/PMCID.json modifié<br>donnees/journaux/PMCID_correction.md"]:::data
    K0 --> K1 ==> K2 --> K3
  end
  D1 -->|"lance l'agent"| K0

  subgraph CL["⑦ clore.sh"]
    L1["diff_valeurs.py<br>aucune valeur perdue"]:::script
    L2["load.py check · load · critic_load.py"]:::script
    L3["state.py critiques · critic done<br>publication close · git push"]:::script
    L1 --> L2 --> L3
  end
  K3 -.->|"notification"| L1
  L3 -->|"article suivant"| P1

  subgraph AUD["⑧ Audit de palier · tous les 50"]
    A1["audit.py N → audits/palier_NNN.md"]:::script
    A2["state.py finding<br>chaque anomalie : corrigée ou acceptée"]:::script
    A3["sources_check.py --palier N 10<br>DOI contre Crossref"]:::script
    A4["compare.py<br>contrôle croisé"]:::script
    A5{{"Relectures intégrales 1 sur 5<br>agents Sonnet, T_rev.txt"}}:::agent
    A6["30 valeurs relues à la main<br>stœchiométrie de 5 voies"]:::orch
    A7["audits/palier_NNN_relecture.md<br>audit.py relancé jusqu'à 0 bloquant<br>erreur vue 2 fois → règle dans consignes/RUNBOOK.md"]:::data
    A1 --> A2 --> A3 --> A4 --> A6 --> A7
    A5 --> A6
  end
  L3 -->|"50e publication"| A1

  subgraph ANA["⑨ Analyses et site"]
    N1["canon.py apply · export"]:::script
    N2["programmes/analyses/*.py · build_site.py"]:::script
    N1 --> N2
  end
  A7 --> N1
  A7 -->|"palier suivant"| P1
""" % CLS

def agent(i, title, pairs, act, scripts, out):
    """Schéma d'un agent : programme → fichier de contexte → agent → scripts lancés et fichiers écrits."""
    L = ["flowchart LR", CLS, f'  {i}A{{{{"{act}"}}}}:::agent']
    for k, (prog, ctx) in enumerate(pairs):
        if prog:
            L.append(f'  {i}p{k}["{prog}"]:::script --o {i}c{k}["{ctx}"]:::data --> {i}A')
        else:
            L.append(f'  {i}c{k}["{ctx}"]:::data --> {i}A')
    L.append(f'  {i}A ==> {i}s["{scripts}"]:::script')
    L.append(f'  {i}A --> {i}o["{out}"]:::data')
    return (title, "\n".join(L))

AG = [
 agent("X", "1 · Extracteur · Sonnet 5.5, effort high", [
   ("fetch.py → sections.py<br>XML → texte plat", "corpus/text/PMCID.txt<br>corps et tableaux"),
   ("enrich.py", "fin de corpus/text<br>annexes, légendes, notes"),
   ("enrich.py", "corpus/refs/PMCID.txt"),
   ("enrich.py figs", "corpus/fig/PMCID/"),
   ("state.py next", "PMCID dans le prompt T_ext.txt"),
   ("audit.py + relecture<br>de chaque palier", "consignes/RUNBOOK.md<br>règles ajoutées après les erreurs"),
   ("load.py load<br>relu par l'orchestrateur", "modèle validé<br>donnees/extractions/PMC6199062.json"),
  ], "Agent extracteur", "load.py check<br>lancé par l'agent", "donnees/extractions/PMCID.json<br>donnees/journaux/PMCID_extraction.md"),
 agent("Fi", "2a · Critique de fidélité · Sonnet 5.5, sans web", [
   ("sections.py + enrich.py", "corpus/text et corpus/refs<br>lus en premier"),
   ("agent extracteur", "donnees/extractions/PMCID.json"),
   ("load.py load → review.py", "vue compacte, une ligne par valeur"),
   ("load.py load → fiche.py", "donnees/fiches/PMCID.md"),
   (None, "consignes/CRITIQUE.md + consignes/RUNBOOK.md<br>prompt T_fid.txt"),
  ], "Agent fidélité", "review.py · fiche.py<br>lancés par l'agent", "donnees/critiques/PMCID.json<br>donnees/journaux/PMCID_fidelite.md"),
 agent("Sc", "2b · Critique scientifique · Opus 5.5, avec web", [
   ("load.py load → review.py science", "vue sans citations<br>moitié moins de texte"),
   ("load.py + canon.py → compare.py", "autres voies du même matériau"),
   (None, "consignes/references/fondateurs.md<br>consignes/references/constantes.md"),
   (None, "recherche web, 10 au plus"),
   (None, "consignes/PLAUSIBILITE.md<br>prompt T_sci.txt"),
  ], "Agent science", "review.py science · compare.py<br>lancés par l'agent", "donnees/critiques/PMCID_science.json<br>donnees/journaux/PMCID_science.md"),
 agent("Co", "3 · Correcteur · Sonnet 5.5, effort high", [
   ("agent fidélité<br>validé par critic_load.py", "donnees/critiques/PMCID.json"),
   ("agent science<br>validé par critic_load.py", "donnees/critiques/PMCID_science.json"),
   ("orchestrateur", "dec_PMCID.txt<br>décisions constat par constat"),
   ("load.py load → review.py", "vue des voies visées"),
   ("sections.py + enrich.py", "passages ciblés de corpus/text"),
   (None, "consignes/PROMPT_CORRECTION.md<br>prompt T_cor.txt"),
  ], "Agent correcteur", "fix_PMCID.py · load.py check<br>lancés par l'agent", "donnees/extractions/PMCID.json modifié<br>donnees/journaux/PMCID_correction.md"),
]

# --- Architecture v2 (format 3, en évaluation sur 50 publications) ---
GV2 = """flowchart TB
%s
  O["ORCHESTRATEUR<br>session Claude Code, Opus 5.5<br>consignes : consignes/ARCHITECTURE_V2.md, CLAUDE.md"]:::orch

  subgraph VOC["⓪ Vocabulaire contrôlé"]
    V1["vocabulaire/initial.py<br>méthodes, actions et leurs cases,<br>techniques et leurs réglages, propriétés"]:::data
    V2["vocab.py construire"]:::script
    V3["vocabulaire/vocabulaire.json<br>vocabulaire officiel versionné"]:::data
    V4["vocab.py contexte"]:::script
    V5["vocabulaire/contexte_agents.md<br>nom + définition, ≈ 9 k jetons"]:::data
    V1 --> V2 --> V3 --> V4 --> V5
  end
  O --> V1

  P1["audits/v2/tirage.json<br>50 publications déjà extraites en v1, tirées par famille<br>corpus déjà prêt : sections.py + enrich.py"]:::data
  O --> P1

  subgraph EXT["② Extracteur v2 · Sonnet"]
    E0["CONTEXTE<br>consignes/RUNBOOK.md puis consignes/RUNBOOK_V2.md, qui l'emporte<br>contexte_agents.md ← vocab.py contexte<br>prompt T_ext_v2.txt ← PMCID du tirage<br>corpus/text, refs, fig ← sections.py + enrich.py<br>modèle PMC6199062.json ← load.py, relu<br>interdit : lire l'extraction v1"]:::data
    E2{{"Agent extracteur v2<br>noms pris dans la liste,<br>grille par action et par technique,<br>résultat relié à sa mesure"}}:::agent
    E5["vocab.py cherche → vocab.py ajoute<br>nom absent : recherche obligatoire,<br>définition, raison d'écarter les noms proches<br>lancés par l'agent"]:::script
    E3["load.py check, format 3<br>SYNTHESE_EXTRACT_DIR=extractions_v2<br>lancé par l'agent jusqu'à 0 erreur"]:::script
    E4["donnees/extractions_v2/PMCID.json<br>vocabulaire/ajouts/PMCID.json<br>donnees/journaux/PMCID_extraction_v2.md"]:::data
    E0 --> E2 ==> E5 --> E3 --> E4
  end
  P1 -->|"lance l'agent"| E0
  V5 --> E0

  subgraph CH["③ charger_v2.sh"]
    C1["load.py check · load.py load, format 3<br>→ synthese_v2.db, base séparée, v1 intacte<br>tables route_methods, char_settings, measured_by"]:::script
    C2["audits/jetons.csv · git commit + push"]:::script
    C1 --> C2
  end
  E4 -.->|"notification de fin"| C1

  subgraph FID["④ Fidélité v2 · 10 sur 50"]
    F0["CONTEXTE<br>consignes/CRITIQUE.md, consignes/RUNBOOK.md, consignes/RUNBOOK_V2.md<br>prompt T_fid_v2.txt<br>corpus/text, refs ← sections.py + enrich.py<br>donnees/extractions_v2/PMCID.json ← extracteur v2<br>vue compacte ← review.py sur synthese_v2.db<br>interdit : lire la v1 et ses critiques"]:::data
    F1{{"Agent fidélité v2<br>mêmes gravités, plus les points v3 :<br>réglages, lien résultat → mesure"}}:::agent
    F3["donnees/critiques_v2/PMCID.json<br>donnees/journaux/PMCID_fidelite_v2.md"]:::data
    F0 --> F1 --> F3
  end
  C2 -->|"lance, 1 publication sur 5"| F0

  subgraph BIL["⑤ Bilan des 50"]
    B1["compare_v1_v2.py<br>volumes, jetons, valeurs v1 absentes en v2<br>→ audits/v2/comparaison_v1_v2.md"]:::script
    B2["compare_critiques_v1_v2.py<br>→ audits/v2/critiques_v1_v2.md"]:::script
    B3["grilles_v2.py<br>remplissage des grilles → audits/v2/grilles_v2.md"]:::script
    B4["vocab.py attente<br>ajouts en attente et quasi-doublons"]:::script
    B5["vocab.py fusion --decisions fusion_decisions.json<br>ajouts promus ou renommés"]:::script
    B6["audits/v2/rapport.md<br>plus complet, aussi juste, ≈ 1/3 du coût"]:::data
    B4 --> B5
    B1 --> B6
    B2 --> B6
    B3 --> B6
  end
  C2 -->|"50e publication"| B1
  F3 -.->|"notification"| B2
  C2 --> B4
  B5 -->|"vocabulaire version 2"| V3
""" % CLS

AGV2 = agent("V", "Extracteur v2 · Sonnet 5.5, effort high", [
   ("vocab.py construire → vocab.py contexte<br>depuis vocabulaire/initial.py", "vocabulaire/contexte_agents.md<br>noms permis et définitions"),
   ("vocab.py ajoute, par les autres agents", "vocabulaire/ajouts/*.json<br>visibles tout de suite par vocab.py cherche"),
   ("vocab.py fusion, tous les 50", "vocabulaire.json, version suivante"),
   ("sections.py + enrich.py", "corpus/text et corpus/refs"),
   ("enrich.py figs", "corpus/fig/PMCID/"),
   ("audits/v2/tirage.json", "PMCID dans le prompt T_ext_v2.txt"),
   (None, "consignes/RUNBOOK.md + consignes/RUNBOOK_V2.md"),
   ("load.py load, relu", "modèle donnees/extractions/PMC6199062.json"),
  ], "Agent extracteur v2", "vocab.py cherche · vocab.py ajoute<br>load.py check, format 3<br>lancés par l'agent", "donnees/extractions_v2/PMCID.json<br>vocabulaire/ajouts/PMCID.json<br>donnees/journaux/PMCID_extraction_v2.md")

V2_TABLE = [
 "| | v1 (sections 1 à 3) | v2 (format 3) |", "|---|---|---|",
 "| Noms (méthodes, actions, paramètres, propriétés, techniques) | texte libre, normalisé après coup par `canon.py` | vocabulaire contrôlé avec définitions, donné à l'agent ; nom hors liste refusé par `load.py` |",
 "| Nom nouveau | — | `vocab.py cherche` obligatoire, puis `vocab.py ajoute` avec définition ; fusion tous les 50 |",
 "| Méthode d'une voie | une chaîne `method` | `methods`, liste de méthodes du vocabulaire |",
 "| Grille de synthèse | 7 familles d'actions, mêmes cases | une grille par action, dont les actions propres à une méthode |",
 "| Mesures | `conditions` en texte libre | `settings` cités un par un ; grille par technique ; résultat relié à sa mesure (`measured_by`) |",
 "| Passes | extraction, 2 critiques, correction | extraction seule ; critique de fidélité sur 10 publications pour mesurer la justesse |",
 "| Sorties | `donnees/extractions/`, `synthese.db` | `donnees/extractions_v2/`, `synthese_v2.db` (non versionnée, régénérable) |",
]


# ---------------------------------------------------------------------------
# Écriture de ARCHITECTURE.md
# ---------------------------------------------------------------------------
import ast, html, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "ARCHITECTURE.md"


# Dans la vitrine publique (pas de publier_vitrine.py), ou avec --vitrine : v1 seulement, sans programme privé.
VITRINE = "--vitrine" in sys.argv or not (ROOT / "programmes" / "publier_vitrine.py").exists()


def publies():
    """Fichiers présents dans la vitrine publique : publier_vitrine.LISTE, ou tout ce qui existe dans la vitrine elle-même."""
    if not (ROOT / "programmes" / "publier_vitrine.py").exists():
        return {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.py")}
    sys.path.insert(0, str(ROOT / "programmes"))
    import publier_vitrine
    return publier_vitrine.programmes()


def lire(path):
    """Lit un programme : docstring du module, nombre de lignes, fonctions avec signature et docstring."""
    src = (ROOT / path).read_text(encoding="utf-8")
    t = ast.parse(src)
    fs = []
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            sig = f"def {n.name}({ast.unparse(n.args)})" if not isinstance(n, ast.ClassDef) else f"class {n.name}"
            fs.append(dict(name=n.name, sig=sig, line=n.lineno, end=n.end_lineno, doc=ast.get_docstring(n) or ""))
    fs.sort(key=lambda x: x["line"])
    return dict(doc=ast.get_docstring(t) or "", lines=len(src.splitlines()), funcs=fs)


def mermaid(code):
    """Bloc Mermaid, rendu tel quel par GitHub."""
    return "```mermaid\n" + code.strip("\n") + "\n```\n"


def programme(path, lien=True):
    """Bloc dépliable d'un programme : description, lancement, puis une ligne dépliable par fonction."""
    v = lire(path)
    e = html.escape
    usage = "\n".join(l.strip() for l in v["doc"].splitlines() if l.strip().startswith("python"))
    nom = f'<a href="{path}"><code>{e(Path(path).name)}</code></a>' if lien else f"<code>{e(Path(path).name)}</code>"
    out = [f'<details><summary><b>{nom}</b> — {e(BRIEF[path])} <i>({v["lines"]} lignes, {len(v["funcs"])} fonctions)</i></summary>', ""]
    if v["doc"]:
        out += ["```text", v["doc"], "```", ""]
    if usage:
        out += ["**Lancer**", "", "```bash", usage, "```", ""]
    out += ["**Fonctions**", ""]
    for x in v["funcs"]:
        paras = x["doc"].split("\n\n")
        court = paras[0].replace("\n", " ") if x["doc"] else "(pas de docstring)"
        out += [f'<details><summary><code>{e(x["name"])}</code> — {e(court)}</summary>', "", "```python", x["sig"], "```", ""]
        if len(paras) > 1:
            out += [e(" ".join(p.replace("\n", " ") for p in paras[1:])), ""]
        if lien:
            out += [f'<a href="{path}#L{x["line"]}-L{x["end"]}">Voir le code, lignes {x["line"]} à {x["end"]}</a>', ""]
        out += ["</details>", ""]
    out += ["</details>", ""]
    return out


def main():
    """Point d'entrée : régénère ARCHITECTURE.md à partir du code (docstrings, signatures, numéros de ligne).

    Dans la vitrine publique (ou avec --vitrine), le fichier ne décrit que la v1 et les programmes publiés.
    """
    pub = publies()
    titres = ["v1 — Le pipeline en un coup d'œil", "v1 — Le déroulé complet : qui lance quoi",
              "v1 — D'où vient le contexte de chaque agent"]
    if not VITRINE:
        titres.append("v2 — Architecture en évaluation")
    titres += ["Les programmes", "Les dossiers", "Lancer"]
    num = {t: i + 1 for i, t in enumerate(titres)}

    def ancre(t):
        """Ancre GitHub d'un titre de section : minuscules, ponctuation retirée, espaces en tirets."""
        a = f"{num[t]}. {t}".lower()
        a = "".join(c for c in a if c.isalnum() or c in " -")
        return a.replace(" ", "-")

    def h2(t):
        """Titre de section numéroté."""
        return f"## {num[t]}. {t}"

    md = ["<!-- Fichier généré par programmes/analyses/build_architecture.py : ne pas modifier à la main. -->", "",
          "# Architecture du projet" + (" (v1)" if VITRINE else ""), "",
          "Comment la base est construite : qui lance quoi, ce que lit chaque agent et d'où vient ce qu'il lit, "
          "puis chaque programme et chaque fonction. Les schémas sont écrits en Mermaid et les blocs se déplient d'un clic.", "",
          "**Légende des schémas** : noir = orchestrateur (la session Claude Code qui pilote), bleu = script Python, "
          "jaune = agent (LLM), gris = document ou donnée.", ""]
    if VITRINE:
        md += ["Ce document décrit la **v1** : le pipeline qui a produit les 500 publications de cette base. "
               "La suite (vocabulaire contrôlé, grilles) est décrite dans [la méthodologie V2.1](docs/methodologie_v2_1.md).", ""]
    else:
        md += ["Deux architectures coexistent. La **v1** (sections 1 à 3) est le pipeline qui a produit les 500 publications de la base publiée. "
               "La **v2** (section 4) a été évaluée sur 50 de ces publications, dans le dépôt de travail ; elle n'est pas encore généralisée.", ""]
    md += [f"{num[t]}. [{t}](#{ancre(t)})" for t in titres] + [""]
    md += [h2(titres[0]), "", mermaid(G0),
           h2(titres[1]), "",
           "- `──▶` l'orchestrateur lance ; `══▶` l'agent lance lui-même ; `┄┄▶` notification de fin d'agent, puis l'orchestrateur reprend.",
           "- Dans les boîtes CONTEXTE, `fichier ← programme` indique le programme qui a produit ou amélioré ce que lit l'agent.",
           "- Rien n'est déclenché par un hook : quand un agent rend son JSON, Claude Code notifie l'orchestrateur, qui lance "
           "`charger.sh` après une extraction et `clore.sh` après une correction (scripts shell du dépôt de travail qui enchaînent les commandes Python).",
           "- Consignes des agents : `consignes/` (`RUNBOOK.md`, `CRITIQUE.md`, `PLAUSIBILITE.md`, `PROMPT_CORRECTION.md`, `ORCHESTRATION.md`). "
           "Les prompts modèles `T_*.txt` (PMCID et décisions à insérer) restent dans le dépôt de travail.", "",
           mermaid(G1),
           h2(titres[2]), "",
           "Chaque fichier lu par un agent a été produit ou amélioré par un programme (bleu). Les consignes sans programme sont "
           "écrites par l'orchestrateur et enrichies après chaque audit. Ordre : l'extracteur, puis les deux critiques en parallèle, puis le correcteur.", ""]
    for titre, code in AG:
        md += [f"### {titre}", "", mermaid(code)]
    if not VITRINE:
        md += [h2("v2 — Architecture en évaluation"), "",
               "Consigne de référence : `consignes/ARCHITECTURE_V2.md` et `consignes/RUNBOOK_V2.md` (dépôt de travail). "
               "Rapport de l'évaluation : `audits/v2/rapport.md`. La v1 et sa base `synthese.db` restent intactes.", "",
               "### Ce qui change", ""] + V2_TABLE + ["",
               "### Le déroulé v2 : qui lance quoi", "",
               "Mêmes conventions que la section 2. Nouveauté : le vocabulaire contrôlé, préparé une fois (⓪), "
               "enrichi par les agents pendant l'extraction et fusionné par l'orchestrateur tous les 50 articles.", "",
               mermaid(GV2),
               "### D'où vient le contexte de l'extracteur v2", "", mermaid(AGV2[1])]
    md += [h2("Les programmes"), "",
           "Cliquer sur un programme pour voir sa description, comment le lancer et ses fonctions ; cliquer sur une fonction pour voir sa signature et le lien vers son code. "
           "Tout est lancé depuis la racine du dépôt avec `python3 -I` (Python 3.13, bibliothèque standard uniquement).", ""]
    prives = []
    for groupe, paths in GROUPS:
        ps = [p for p in paths if p in pub and (ROOT / p).exists()]
        prives += [p for p in paths if p not in pub]
        if ps:
            md += [f"### {groupe}", ""]
            for p in ps:
                md += programme(p)
    ana = sorted(p for p in BRIEF if p.startswith("programmes/analyses/") and (ROOT / p).exists())
    md += ["### `programmes/analyses/` : mesures et site (base en lecture seule)", ""]
    for p in ana:
        if p in pub:
            md += programme(p)
        else:
            prives.append(p)
    prives = [p for p in prives if (ROOT / p).exists()]
    if prives and not VITRINE:
        md += ["### Dépôt de travail seulement (non publiés dans la vitrine)", ""]
        for p in prives:
            md += programme(p)
    md += [h2("Les dossiers"), "", "| Dossier | Contenu |", "|---|---|"]
    md += [f"| `{n}` | {t} |" for n, t in FOLDERS]
    md += ["", h2("Lancer"), "", "```bash",
           "python3 -I programmes/load.py check PMC6199062   # valide une extraction contre son texte (rien n'est écrit)",
           "python3 -I programmes/reload_all.py              # reconstruit synthese.db depuis donnees/extractions/",
           "python3 -I programmes/review.py PMC6199062       # vue compacte avec citations",
           "python3 -I programmes/compare.py \"ZnO\"           # voies d'un même matériau",
           "python3 -I programmes/analyses/build_site.py     # régénère graphiques et pages",
           "python3 -I programmes/analyses/build_architecture.py   # régénère ce fichier", "```", ""]
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"{OUT.name} : {len(md)} lignes" + (" (vitrine, v1)" if VITRINE else ""))


if __name__ == "__main__":
    main()
