import sqlite3

import pytest

from maths_ai_team import db


def test_schema_tables(con):
    tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"missions", "steps", "artifacts", "validations", "memoire", "events"} <= tables
    assert con.execute("PRAGMA user_version").fetchone()[0] == db.SCHEMA_VERSION
    assert con.execute("PRAGMA foreign_keys").fetchone()[0] == 1


def test_init_idempotent(con):
    db.init(con)
    db.init(con)


def test_memoire_upsert(con):
    db.memoire_set(con, "tutoiement", "oui", niveau="6ème", source="professeur")
    db.memoire_set(con, "tutoiement", "non", niveau="6ème", source="professeur")
    assert db.memoire_get(con, "tutoiement", niveau="6ème") == "non"
    assert db.memoire_get(con, "tutoiement", niveau="3ème") is None
    assert con.execute("SELECT COUNT(*) FROM memoire").fetchone()[0] == 1


def test_contraintes(con):
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO missions(id, niveau, chapitre, statut, creee_le, maj_le) VALUES ('a','6','c','nimporte','t','t')")
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO steps(mission_id, code, ordre, kind, titre) VALUES ('absente','x',1,'agent','t')")
