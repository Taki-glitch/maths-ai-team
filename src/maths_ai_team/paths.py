"""Chemins du dépôt (le skill original n'est jamais modifié, seulement lu)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_NAME = "agents-prof-maths"
SKILL_ARCHIVE = ROOT / f"{SKILL_NAME}.skill"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
AGENTS_SRC = SKILL_DIR / "references" / "agents"
AGENTS_OUT = ROOT / ".claude" / "agents"
SCRIPTS_DIR = SKILL_DIR / "scripts"
MANIFEST = ROOT / "integrity" / f"{SKILL_NAME}.sha256"
DB_SCHEMA = ROOT / "db" / "schema.sql"
DEFAULT_DB = ROOT / "data" / "maths_ai_team.sqlite"
