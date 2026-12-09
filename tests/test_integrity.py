from maths_ai_team import integrity
from maths_ai_team.paths import SKILL_ARCHIVE, SKILL_DIR


def test_archive_present_and_dir_extracted():
    assert SKILL_ARCHIVE.is_file()
    assert (SKILL_DIR / "SKILL.md").is_file()


def test_skill_is_intact():
    assert integrity.verify() == []


def test_manifest_covers_32_files():
    assert len(integrity.read_manifest()) == 32


def test_compare_detects_changes():
    exp = {"a": "1", "b": "2"}
    assert integrity.compare(exp, {"a": "1", "b": "9", "c": "3"}) == ["en trop : c", "modifié : b"]
    assert integrity.compare(exp, {"a": "1"}) == ["manquant : b"]
