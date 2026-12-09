import json

import pytest

from maths_ai_team import orchestrator as o
from maths_ai_team.agents_build import PREFIX, SPECS
from maths_ai_team.paths import AGENTS_OUT

FIX = __import__("pathlib").Path(__file__).parent / "fixtures"


def codes(rows):
    return [r["code"] for r in rows]


def test_workflow_agents_existent():
    """Chaque agent cité par le workflow a son fichier dans .claude/agents/."""
    for s in o.WORKFLOW:
        if s.agent:
            assert (AGENTS_OUT / f"{s.agent}.md").is_file(), s.agent


def test_les_14_agents_sont_utilises_dans_le_workflow():
    utilises = {s.agent for s in o.WORKFLOW if s.agent}
    assert {PREFIX + sp.slug for sp in SPECS} <= utilises


def test_dependances_coherentes():
    codes_ = {s.code for s in o.WORKFLOW}
    for s in o.WORKFLOW:
        assert set(s.depends_on) <= codes_


def test_creation_et_options(con):
    mid = o.create_mission(con, "6ème", "Les divisions", "6eme_divisions", 5, options=[])
    cs = codes(o.steps(con, mid))
    assert "tache-complexe" not in cs and "bibliotheque" not in cs and "figures" not in cs
    assert cs[0] == "cadrage" and cs[-1] == "livraison"
    mid2 = o.create_mission(con, "5ème", "Les relatifs", options=["tache-complexe", "figures", "drive"])
    cs2 = codes(o.steps(con, mid2))
    assert {"tache-complexe", "figures", "bibliotheque"} <= set(cs2)


def test_options_inconnues(con):
    with pytest.raises(o.MissionError):
        o.create_mission(con, "6ème", "x", options=["magie"])
    with pytest.raises(o.MissionError):
        o.create_mission(con, "6ème", "x", chapitre_id="inconnu")


def test_ordre_et_parallelisme(con, tmp_path):
    mid = o.create_mission(con, "6ème", "Les divisions", "6eme_divisions", options=[])
    assert codes(o.ready_steps(con, mid)) == ["cadrage"]
    with pytest.raises(o.MissionError):
        o.start_step(con, mid, "cours")  # dépendances non terminées
    for c in ("cadrage", "programme-bo", "evaluation", "plan-sequence"):
        o.finish_step(con, mid, c)
    pret = o.ready_steps(con, mid)
    assert set(codes(pret)) == {"decouverte", "cours", "exercices", "questions-flash"}
    assert {r["groupe"] for r in pret} == {"production"}


def _jusqua_relecture(con, mid):
    for c in ("cadrage", "programme-bo", "evaluation", "plan-sequence",
              "decouverte", "cours", "exercices", "questions-flash", "relecture"):
        o.finish_step(con, mid, c)


def test_gate_json_bloque_puis_passe(con):
    mid = o.create_mission(con, "6ème", "Les divisions", "6eme_divisions", options=[])
    _jusqua_relecture(con, mid)
    o.finish_step(con, mid, "createdocmaths")
    with pytest.raises(o.MissionError, match="n'a pas réussi"):
        o.finish_step(con, mid, "validation-json")
    mauvais = o.run_gate(con, mid, "validation-json", FIX / "sequence_fixture_somme_fausse.json")
    assert mauvais.code == 1
    with pytest.raises(o.MissionError):
        o.finish_step(con, mid, "validation-json")
    bon = o.run_gate(con, mid, "validation-json", FIX / "sequence_fixture_valide.json")
    assert bon.ok
    o.finish_step(con, mid, "validation-json")
    assert con.execute("SELECT COUNT(*) FROM validations WHERE mission_id=?", (mid,)).fetchone()[0] == 2


def test_gate_programme_hors_programme_ne_passe_jamais(con):
    mid = o.create_mission(con, "1ère TC", "Modélisation quadratique", "1ere_modelisation_quadratique", options=[])
    _jusqua_relecture(con, mid)
    o.finish_step(con, mid, "word")
    res = o.run_gate(con, mid, "controle-programme", FIX / "hors_programme_1ere.md", accepter_non_liste=True)
    assert res.code == 2
    with pytest.raises(o.MissionError):
        o.finish_step(con, mid, "controle-programme")


def test_gate_programme_ok(con):
    mid = o.create_mission(con, "6ème", "Les divisions", "6eme_divisions", options=[])
    _jusqua_relecture(con, mid)
    o.finish_step(con, mid, "word")
    assert o.run_gate(con, mid, "controle-programme", FIX / "cours_ok.md").ok
    o.finish_step(con, mid, "controle-programme")


def test_gate_programme_sans_chapitre_id(con):
    mid = o.create_mission(con, "6ème", "Chapitre nouveau", options=[])
    _jusqua_relecture(con, mid)
    o.finish_step(con, mid, "word")
    with pytest.raises(o.MissionError, match="fiche programme"):
        o.run_gate(con, mid, "controle-programme", FIX / "cours_ok.md")


def test_artefact_enregistre_avec_empreinte(con, tmp_path):
    mid = o.create_mission(con, "6ème", "Les divisions", options=[])
    f = tmp_path / "cadrage.md"
    f.write_text("cadrage", encoding="utf-8")
    o.finish_step(con, mid, "cadrage", [f])
    row = con.execute("SELECT * FROM artifacts WHERE mission_id=?", (mid,)).fetchone()
    assert len(row["sha256"]) == 64
    with pytest.raises(o.MissionError):
        o.finish_step(con, mid, "programme-bo", [tmp_path / "absent.md"])


def test_mission_terminee_et_prompt(con, tmp_path):
    mid = o.create_mission(con, "6ème", "Les divisions", "6eme_divisions", 5, options=[])
    p = o.prompt_for(con, mid, "cadrage")
    assert "directeur-pedagogique" in p and "Les divisions" in p and "skills/agents-prof-maths/" in p
    assert "mission done" in p
    f = tmp_path / "a.md"
    f.write_text("x", encoding="utf-8")
    o.finish_step(con, mid, "cadrage", [f])
    assert str(f.name) in o.prompt_for(con, mid, "programme-bo")
    assert "[x]" in o.status_report(con, mid)


def test_workspace_ignore_par_git():
    import subprocess
    r = subprocess.run(["git", "check-ignore", "workspace/20260101-test/x.md"], capture_output=True, cwd=o.ROOT)
    assert r.returncode == 0
