import re

import yaml

from maths_ai_team.paths import ROOT

GH = ROOT / ".github"


def _load(p):
    return yaml.safe_load(p.read_text(encoding="utf-8"))


def test_workflows_yaml_valides():
    for p in (GH / "workflows").glob("*.yml"):
        d = _load(p)
        assert "jobs" in d, p.name
        # PyYAML lit « on » comme True
        assert d.get("on") or d.get(True), p.name


def test_ci_se_lance_a_chaque_push():
    d = _load(GH / "workflows" / "tests.yml")
    assert "push" in (d.get("on") or d.get(True))
    cmds = " ".join(s.get("run", "") for s in d["jobs"]["tests"]["steps"])
    for c in ("pytest", "verify-skill", "build-agents --check", "doctor", "pandoc"):
        assert c in cmds


def test_workflow_sequence_securise():
    p = GH / "workflows" / "sequence-issue.yml"
    txt = p.read_text(encoding="utf-8")
    assert "github.repository_owner" in txt
    assert "contains(github.event.issue.labels" in txt
    # le contenu de l'issue n'est jamais interpolé dans le prompt
    assert "issue.body" not in txt and "issue.title" not in txt
    # secrets référencés, jamais écrits
    assert not re.search(r"(sk-ant-|ghp_)", txt)


def test_formulaire_issue():
    d = _load(GH / "ISSUE_TEMPLATE" / "nouvelle-sequence.yml")
    assert d["labels"] == ["sequence"]
    ids = {b["id"] for b in d["body"]}
    assert {"niveau", "chapitre", "nb_seances", "options", "notes"} <= ids
    niveau = next(b for b in d["body"] if b["id"] == "niveau")
    assert niveau["attributes"]["options"] == ["6ème", "5ème", "3ème", "1ère tronc commun"]
