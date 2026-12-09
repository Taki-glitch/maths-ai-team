"""Orchestrateur de missions (v0.1).

Rôle : transcrire en étapes suivies le déroulé de `skills/agents-prof-maths/SKILL.md`
(sections « Déroulement » 1 à 9), connaître les dépendances, produire pour chaque étape un
ordre précis à exécuter par la session Claude Code (qui lance les sous-agents), et refuser de
clore une étape contrôlée par un script tant que ce script n'a pas réussi.

Limite assumée : l'orchestrateur ne lance PAS les agents lui-même (aucun appel d'API, aucun
secret). Il planifie, journalise et contrôle ; l'exécution des agents est faite par Claude Code.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from . import db, validators
from .paths import ROOT

WORKSPACE = ROOT / "workspace"


@dataclass(frozen=True)
class StepDef:
    code: str
    kind: str                      # agent | script | manuel
    titre: str
    agent: str | None = None
    depends_on: tuple[str, ...] = ()
    groupe: str | None = None
    gate: str | None = None        # check_hors_programme | validate_seq_json
    option: str | None = None      # nom de l'option qui active l'étape (None = toujours)
    produit: str = ""              # fichier(s) attendu(s), pour guider


# Ordre et dépendances : SKILL.md, « Déroulement » (étapes 1 à 9).
WORKFLOW: tuple[StepDef, ...] = (
    StepDef("cadrage", "agent", "Cadrage : niveau, chapitre, séances, durées", "directeur-pedagogique",
            produit="cadrage.md"),
    StepDef("bibliotheque", "agent", "Sources et bibliothèque du professeur (Drive)", "maths-bibliotheque",
            ("cadrage",), option="drive", produit="bibliotheque.md"),
    StepDef("programme-bo", "agent", "Fiche chapitre ancrée dans le BO", "maths-programme-bo",
            ("cadrage",), produit="fiche-chapitre.md"),
    StepDef("evaluation", "agent", "Évaluation de fin de séquence (à rebours)", "maths-evaluation",
            ("programme-bo",), produit="evaluation.md"),
    StepDef("plan-sequence", "agent", "Plan de séquence", "directeur-pedagogique",
            ("programme-bo", "evaluation"), produit="plan-sequence.md"),
    StepDef("decouverte", "agent", "Activités de découverte", "maths-decouverte",
            ("plan-sequence",), "production", produit="decouverte.md"),
    StepDef("cours", "agent", "Cours (trace écrite)", "maths-cours",
            ("plan-sequence",), "production", produit="cours.md"),
    StepDef("exercices", "agent", "Exercices et corrigés (Vert/Bleu/Rouge)", "maths-exercices",
            ("plan-sequence",), "production", produit="exercices.md"),
    StepDef("questions-flash", "agent", "Questions flash", "maths-questions-flash",
            ("plan-sequence",), "production", produit="questions-flash.md"),
    StepDef("tache-complexe", "agent", "Tâche complexe et cartes coup de pouce", "maths-tache-complexe",
            ("plan-sequence",), "production", option="tache-complexe", produit="tache-complexe.md"),
    StepDef("figures", "agent", "Figures géométriques", "maths-figures",
            ("plan-sequence",), "production", option="figures", produit="figures/"),
    StepDef("relecture", "agent", "Relecture qualité (recalcul, programme, cohérence)", "maths-relecteur",
            ("decouverte", "cours", "exercices", "questions-flash", "tache-complexe", "figures"),
            produit="relecture.md"),
    StepDef("word", "script", "Export Word (charte graphique) via md_to_docx.py", None,
            ("relecture",), produit="*.docx"),
    StepDef("controle-programme", "script", "Contrôle hors programme sur les Word", None,
            ("word",), gate="check_hors_programme"),
    StepDef("createdocmaths", "agent", "JSON CreateDocMaths (séquence + séances)", "maths-createdocmaths",
            ("relecture",), produit="sequence_*.json"),
    StepDef("validation-json", "script", "Validation du JSON (validate_seq_json.py)", None,
            ("createdocmaths",), gate="validate_seq_json"),
    StepDef("cahier-modele", "agent", "Cahier modèle", "maths-cahier-modele",
            ("relecture",), option="cahier-modele", produit="cahier-modele.docx"),
    StepDef("cahier-de-textes", "agent", "Texte du cahier de textes", "maths-cahier-de-textes",
            ("relecture",), option="cahier-de-textes", produit="cahier-de-textes.txt"),
    StepDef("feuille-de-route", "agent", "Feuille de route (exercices du manuel)", "maths-feuille-de-route",
            ("programme-bo",), option="feuille-de-route", produit="feuille-de-route.md"),
    StepDef("livraison", "manuel", "Livraison au professeur (fichiers, points à vérifier, sources)", None, ()),
)

OPTIONS_DEFAUT = ("drive",)
OPTIONS_POSSIBLES = ("drive", "tache-complexe", "figures", "cahier-modele", "cahier-de-textes", "feuille-de-route")


class MissionError(Exception):
    pass


def slug(texte: str) -> str:
    t = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def _active(options: set[str]) -> list[StepDef]:
    return [s for s in WORKFLOW if s.option is None or s.option in options]


def create_mission(con: sqlite3.Connection, niveau: str, chapitre: str, chapitre_id: str | None = None,
                   nb_seances: int | None = None, options: list[str] | None = None) -> str:
    opts = set(OPTIONS_DEFAUT if options is None else options)
    inconnues = opts - set(OPTIONS_POSSIBLES)
    if inconnues:
        raise MissionError(f"Options inconnues : {sorted(inconnues)} ; possibles : {list(OPTIONS_POSSIBLES)}")
    if chapitre_id is not None and chapitre_id not in validators.CHAPITRES:
        raise MissionError(f"chapitre_id inconnu : {chapitre_id} ; connus : {list(validators.CHAPITRES)}")
    mission_id = f"{db.now().replace('-', '').replace(':', '').replace('T', '-')[:15]}-{slug(niveau)}-{slug(chapitre)}"
    t = db.now()
    con.execute("INSERT INTO missions(id, niveau, chapitre, chapitre_id, nb_seances, options, creee_le, maj_le) "
                "VALUES (?,?,?,?,?,?,?,?)",
                (mission_id, niveau, chapitre, chapitre_id, nb_seances, json.dumps(sorted(opts)), t, t))
    actives = _active(opts)
    codes = {s.code for s in actives}
    for i, s in enumerate(actives, 1):
        deps = [d for d in s.depends_on if d in codes]
        if s.code == "livraison":
            deps = [x.code for x in actives if x.code != "livraison"]
        con.execute("INSERT INTO steps(mission_id, code, ordre, kind, agent, titre, depends_on, groupe, gate) "
                    "VALUES (?,?,?,?,?,?,?,?,?)",
                    (mission_id, s.code, i, s.kind, s.agent, s.titre, json.dumps(deps), s.groupe, s.gate))
    db.log(con, mission_id, "mission_creee", f"{niveau} / {chapitre}")
    con.commit()
    (WORKSPACE / mission_id).mkdir(parents=True, exist_ok=True)
    return mission_id


def _mission(con, mission_id: str) -> sqlite3.Row:
    row = con.execute("SELECT * FROM missions WHERE id=?", (mission_id,)).fetchone()
    if not row:
        raise MissionError(f"Mission inconnue : {mission_id}")
    return row


def _step(con, mission_id: str, code: str) -> sqlite3.Row:
    row = con.execute("SELECT * FROM steps WHERE mission_id=? AND code=?", (mission_id, code)).fetchone()
    if not row:
        raise MissionError(f"Étape inconnue dans cette mission : {code}")
    return row


def steps(con, mission_id: str) -> list[sqlite3.Row]:
    _mission(con, mission_id)
    return con.execute("SELECT * FROM steps WHERE mission_id=? ORDER BY ordre", (mission_id,)).fetchall()


def ready_steps(con, mission_id: str) -> list[sqlite3.Row]:
    """Étapes à faire dont toutes les dépendances sont terminées (celles d'un même groupe sont parallélisables)."""
    rows = steps(con, mission_id)
    faits = {r["code"] for r in rows if r["statut"] == "fait"}
    return [r for r in rows if r["statut"] == "a_faire" and set(json.loads(r["depends_on"])) <= faits]


def _check_ready(con, mission_id: str, step: sqlite3.Row) -> None:
    faits = {r["code"] for r in steps(con, mission_id) if r["statut"] == "fait"}
    manque = [d for d in json.loads(step["depends_on"]) if d not in faits]
    if manque:
        raise MissionError(f"Étape « {step['code']} » impossible : dépendances non terminées : {manque}")


def start_step(con, mission_id: str, code: str) -> None:
    st = _step(con, mission_id, code)
    _check_ready(con, mission_id, st)
    con.execute("UPDATE steps SET statut='en_cours', debut_le=? WHERE id=?", (db.now(), st["id"]))
    db.log(con, mission_id, "etape_demarree", code)
    con.commit()


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _rel(path: Path) -> str:
    p = path.resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def finish_step(con, mission_id: str, code: str, outputs: list[str | Path] | None = None, note: str = "") -> None:
    st = _step(con, mission_id, code)
    _check_ready(con, mission_id, st)
    if st["gate"]:
        ok = con.execute(
            "SELECT 1 FROM validations WHERE mission_id=? AND step_code=? AND (code_retour=0 OR acceptee=1) LIMIT 1",
            (mission_id, code)).fetchone()
        if not ok:
            raise MissionError(f"Étape « {code} » : le contrôle {st['gate']} n'a pas réussi. "
                               f"Utiliser `mission gate` (aucun passage sans validation).")
    for out in outputs or []:
        p = Path(out)
        if not p.is_file():
            raise MissionError(f"Fichier de sortie introuvable : {p}")
        con.execute("INSERT INTO artifacts(mission_id, step_code, chemin, sha256, cree_le) VALUES (?,?,?,?,?)",
                    (mission_id, code, _rel(p), _sha(p), db.now()))
    con.execute("UPDATE steps SET statut='fait', fin_le=?, note=? WHERE id=?", (db.now(), note or st["note"], st["id"]))
    db.log(con, mission_id, "etape_terminee", code)
    if all(r["statut"] == "fait" for r in steps(con, mission_id)):
        con.execute("UPDATE missions SET statut='terminee', maj_le=? WHERE id=?", (db.now(), mission_id))
        db.log(con, mission_id, "mission_terminee")
    else:
        con.execute("UPDATE missions SET maj_le=? WHERE id=?", (db.now(), mission_id))
    con.commit()


def run_gate(con, mission_id: str, code: str, fichier: str | Path, accepter_non_liste: bool = False) -> validators.Result:
    """Exécute le script de contrôle de l'étape et enregistre le résultat.

    - validate_seq_json : réussi si code 0.
    - check_hors_programme : réussi si code 0 ; code 1 (« non listé ») exige l'accord explicite
      du professeur (`accepter_non_liste`) ; code 2 (hors programme explicite) bloque toujours.
    """
    m = _mission(con, mission_id)
    st = _step(con, mission_id, code)
    if not st["gate"]:
        raise MissionError(f"L'étape « {code} » n'a pas de contrôle automatique.")
    _check_ready(con, mission_id, st)
    if st["gate"] == "validate_seq_json":
        res = validators.validate_seq_json(fichier)
        script = "validate_seq_json.py"
    else:
        if not m["chapitre_id"]:
            raise MissionError("Contrôle impossible : chapitre sans fiche programme (chapitre_id absent). "
                               "Faire créer la fiche par l'agent Programme/BO, puis l'ajouter à hors_programme.json "
                               "(à la main, avec le professeur) ; contrôle manuel par le relecteur en attendant.")
        res = validators.check_hors_programme(m["chapitre_id"], fichier)
        script = "check_hors_programme.py"
    acceptee = int(res.code == 1 and st["gate"] == "check_hors_programme" and accepter_non_liste)
    con.execute("INSERT INTO validations(mission_id, step_code, script, fichier, code_retour, sortie, acceptee, cree_le) "
                "VALUES (?,?,?,?,?,?,?,?)",
                (mission_id, code, script, _rel(Path(fichier)), res.code, res.output, acceptee, db.now()))
    db.log(con, mission_id, "controle", f"{script} -> {res.code}")
    con.commit()
    return res


def prompt_for(con, mission_id: str, code: str) -> str:
    """Consigne prête à donner à la session Claude Code pour exécuter l'étape."""
    m, st = _mission(con, mission_id), _step(con, mission_id, code)
    wd = f"workspace/{mission_id}"
    amont = con.execute(
        "SELECT step_code, chemin FROM artifacts WHERE mission_id=? AND step_code IN (%s) ORDER BY id"
        % ",".join("?" * len(json.loads(st["depends_on"]) or [""])),
        (mission_id, *(json.loads(st["depends_on"]) or [""]))).fetchall()
    lignes = [f"Mission {mission_id} — {m['niveau']} — {m['chapitre']}"
              + (f" — {m['nb_seances']} séances" if m["nb_seances"] else ""),
              f"Étape « {st['code']} » : {st['titre']}",
              f"Dossier de travail : {wd}/ (ne jamais écrire dans skills/agents-prof-maths/)."]
    if m["chapitre_id"]:
        lignes.append(f"Fiche programme : skills/agents-prof-maths/references/programmes/ (chapitre_id = {m['chapitre_id']}).")
    else:
        lignes.append("Pas de fiche programme existante pour ce chapitre : à créer par l'agent Programme/BO, "
                      "et à signaler au professeur.")
    if amont:
        lignes.append("Entrées (sorties des étapes précédentes) :")
        lignes += [f"  - {a['chemin']} (étape {a['step_code']})" for a in amont]
    if st["kind"] == "agent":
        lignes.append(f"Action : lancer le sous-agent `{st['agent']}` (outil Agent) avec ces informations ; "
                      f"sauver sa production dans {wd}/.")
        if st["groupe"]:
            lignes.append(f"Les étapes du groupe « {st['groupe']} » se lancent en parallèle.")
    elif st["kind"] == "script":
        lignes.append("Action : exécuter le script original via `python -m maths_ai_team` "
                      f"(to-docx / check-programme / validate-json) puis `mission gate` pour l'étape {st['code']}."
                      if st["gate"] else
                      "Action : `python -m maths_ai_team to-docx entree.md sortie.docx --niveau ... --chapitre ...`.")
    else:
        lignes.append("Action : envoyer les fichiers au professeur avec 1 à 2 phrases de synthèse, "
                      "les points à vérifier et la liste des sources utilisées.")
    lignes.append(f"Ensuite : `python -m maths_ai_team mission done {mission_id} {st['code']} --output <fichier>`.")
    return "\n".join(lignes)


def status_report(con, mission_id: str) -> str:
    m = _mission(con, mission_id)
    icone = {"a_faire": "[ ]", "en_cours": "[~]", "fait": "[x]", "bloque": "[!]"}
    out = [f"{m['id']} — {m['niveau']} — {m['chapitre']} ({m['statut']})"]
    for r in steps(con, mission_id):
        cible = r["agent"] or r["kind"]
        out.append(f" {icone[r['statut']]} {r['ordre']:>2}. {r['code']:<20} {cible}")
    return "\n".join(out)
