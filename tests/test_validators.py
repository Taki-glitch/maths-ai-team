import shutil

import pytest

from maths_ai_team import integrity, validators
from maths_ai_team.paths import SKILL_DIR

FIX = __import__("pathlib").Path(__file__).parent / "fixtures"
needs_pandoc = pytest.mark.skipif(shutil.which("pandoc") is None, reason="pandoc absent")


def test_json_valide():
    r = validators.validate_seq_json(FIX / "sequence_fixture_valide.json")
    assert r.ok, r.output
    assert "0 erreur(s)" in r.output


def test_json_somme_des_phases_fausse():
    r = validators.validate_seq_json(FIX / "sequence_fixture_somme_fausse.json")
    assert r.code == 1
    assert "somme des phases = 65" in r.output


def test_json_illisible(tmp_path):
    p = tmp_path / "x.json"
    p.write_text("{pas du json", encoding="utf-8")
    assert validators.validate_seq_json(p).code == 1


def test_hors_programme_detecte_discriminant_en_1ere():
    r = validators.check_hors_programme("1ere_modelisation_quadratique", FIX / "hors_programme_1ere.md")
    assert r.code == 2
    assert "HORS PROGRAMME" in r.output


def test_hors_programme_ok():
    r = validators.check_hors_programme("6eme_divisions", FIX / "cours_ok.md")
    assert r.code == 0, r.output


def test_hors_programme_chapitre_inconnu():
    assert validators.check_hors_programme("inconnu", FIX / "cours_ok.md").code == 64


@needs_pandoc
def test_md_vers_docx_puis_controle_programme(tmp_path):
    out = tmp_path / "cours.docx"
    r = validators.md_to_docx(FIX / "cours_ok.md", out, niveau="6ème", chapitre="Divisions", entete_eleve=True)
    assert r.ok, r.output
    assert out.stat().st_size > 5_000
    r2 = validators.check_hors_programme("6eme_divisions", out)
    assert r2.code == 0, r2.output


def test_les_scripts_ne_modifient_pas_le_skill():
    validators.validate_seq_json(FIX / "sequence_fixture_valide.json")
    validators.check_hors_programme("6eme_divisions", FIX / "cours_ok.md")
    assert integrity.verify() == []
    assert not list(SKILL_DIR.rglob("__pycache__"))
