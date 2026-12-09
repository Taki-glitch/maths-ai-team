"""Accès SQLite (bibliothèque standard uniquement)."""
from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from .paths import DB_SCHEMA, DEFAULT_DB

SCHEMA_VERSION = 1


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def db_path(path: str | Path | None = None) -> Path:
    return Path(path or os.environ.get("MATHS_AI_DB") or DEFAULT_DB)


def connect(path: str | Path | None = None) -> sqlite3.Connection:
    p = db_path(path)
    if str(p) != ":memory:":
        p.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(p))
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    init(con)
    return con


def init(con: sqlite3.Connection) -> None:
    con.executescript(DB_SCHEMA.read_text(encoding="utf-8"))
    version = con.execute("PRAGMA user_version").fetchone()[0]
    if version != SCHEMA_VERSION:
        raise RuntimeError(f"Version de schéma inattendue : {version} (attendu {SCHEMA_VERSION})")
    con.commit()


def log(con: sqlite3.Connection, mission_id: str | None, type_: str, detail: str = "") -> None:
    con.execute("INSERT INTO events(mission_id, quand, type, detail) VALUES (?,?,?,?)",
                (mission_id, now(), type_, detail))


def memoire_set(con, cle: str, valeur: str, niveau: str = "", chapitre_id: str = "", source: str = "") -> None:
    con.execute(
        "INSERT INTO memoire(niveau, chapitre_id, cle, valeur, source, maj_le) VALUES (?,?,?,?,?,?) "
        "ON CONFLICT(niveau, chapitre_id, cle) DO UPDATE SET valeur=excluded.valeur, "
        "source=excluded.source, maj_le=excluded.maj_le",
        (niveau, chapitre_id, cle, valeur, source, now()))
    con.commit()


def memoire_get(con, cle: str, niveau: str = "", chapitre_id: str = "") -> str | None:
    row = con.execute("SELECT valeur FROM memoire WHERE niveau=? AND chapitre_id=? AND cle=?",
                      (niveau, chapitre_id, cle)).fetchone()
    return row["valeur"] if row else None
