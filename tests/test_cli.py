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
