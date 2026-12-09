import json
import re

from maths_ai_team import drive_config as d
from maths_ai_team.paths import SKILL_DIR


def test_config_exemple_valide():
    assert d.validate_config(d.load_config(d.EXAMPLE)) == []


def test_ids_conformes_a_skill_md():
    """Les identifiants de dossiers viennent de SKILL.md : aucun n'est inventé."""
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    feuille = (SKILL_DIR / "references" / "agents" / "14-feuille-de-route.md").read_text(encoding="utf-8")
    for key, val in d.load_config(d.EXAMPLE)["dossiers"].items():
        assert val in skill or val in feuille, key


def test_detecte_secret_en_clair():
    assert d.scan_for_secrets({"headers": {"Authorization": "Bearer abcdef123456"}})
    assert d.scan_for_secrets({"client_secret": "x"})
    assert d.scan_for_secrets({"k": "ya29.a0AfH6SMBxxxxxxxxxxxxxxxx"})
    assert d.scan_for_secrets({"k": "-----BEGIN PRIVATE KEY-----"})


def test_accepte_reference_variable_env():
    assert d.scan_for_secrets({"headers": {"Authorization": "Bearer ${GDRIVE_MCP_TOKEN}"}}) == []


def test_modele_mcp_pas_encore_pret():
    errs = d.validate_mcp(d.MCP_EXAMPLE)
    assert any("à renseigner" in e for e in errs)
    assert not any("secret" in e.lower() or "jeton" in e for e in errs)


def test_mcp_renseigne(tmp_path):
    p = tmp_path / ".mcp.json"
    cfg = json.loads(d.MCP_EXAMPLE.read_text(encoding="utf-8"))
    cfg["mcpServers"]["google-drive"]["url"] = "https://exemple.invalide/mcp"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    assert d.validate_mcp(p) == []


DEFINIT_LES_MOTIFS = {"src/maths_ai_team/drive_config.py", "tests/test_drive_config.py"}  # contiennent les motifs eux-mêmes


def test_aucun_secret_dans_le_depot():
    import subprocess
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True, cwd=d.ROOT).stdout.split()
    pat = re.compile(r"(ya29\.|AIza[0-9A-Za-z_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|GOCSPX-)")
    for f in files:
        p = d.ROOT / f
        if p.suffix in {".docx", ".skill", ".pyc"} or not p.is_file() or f in DEFINIT_LES_MOTIFS:
            continue
        assert not pat.search(p.read_text(encoding="utf-8", errors="ignore")), f


def test_mcp_local_ignore_par_git():
    import subprocess
    assert subprocess.run(["git", "check-ignore", ".mcp.json"], cwd=d.ROOT, capture_output=True).returncode == 0
    assert subprocess.run(["git", "check-ignore", "data/maths_ai_team.sqlite"], cwd=d.ROOT, capture_output=True).returncode == 0
