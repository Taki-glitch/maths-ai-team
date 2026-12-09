from maths_ai_team import cli


def test_doctor_tout_vert(capsys):
    assert cli.main(["doctor"]) == 0
    assert "ÉCHEC" not in capsys.readouterr().out


def test_verify_skill():
    assert cli.main(["verify-skill"]) == 0


def test_build_agents_check():
    assert cli.main(["build-agents", "--check"]) == 0


def test_sympy_cli(capsys):
    assert cli.main(["sympy", "egal", "2*(x+3)", "2*x+6"]) == 0


def test_mission_cli_de_bout_en_bout(tmp_path, capsys, monkeypatch):
    from maths_ai_team import orchestrator

    monkeypatch.setattr(orchestrator, "WORKSPACE", tmp_path / "ws")
    db = str(tmp_path / "m.sqlite")
    assert cli.main(["mission", "create", "--niveau", "6ème", "--chapitre", "Les divisions",
                     "--chapitre-id", "6eme_divisions", "--sans-drive", "--db", db]) == 0
    mid = capsys.readouterr().out.strip()
    assert cli.main(["mission", "next", mid, "--db", db]) == 0
    assert "cadrage" in capsys.readouterr().out
    assert cli.main(["mission", "start", mid, "cours", "--db", db]) == 2  # dépendances non terminées
    assert cli.main(["mission", "done", mid, "cadrage", "--db", db]) == 0
    assert cli.main(["mission", "status", mid, "--db", db]) == 0
    assert "[x]" in capsys.readouterr().out
    assert cli.main(["memoire", "set", "style", "tutoiement", "--niveau", "6ème", "--db", db]) == 0
    assert cli.main(["memoire", "get", "style", "--niveau", "6ème", "--db", db]) == 0
    assert "tutoiement" in capsys.readouterr().out


def test_drive_check(capsys):
    assert cli.main(["drive-check"]) == 0
    assert "NON TESTÉE" in capsys.readouterr().out
