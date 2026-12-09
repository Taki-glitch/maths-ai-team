import pytest

from maths_ai_team import db, orchestrator


@pytest.fixture
def con(tmp_path, monkeypatch):
    monkeypatch.setattr(orchestrator, "WORKSPACE", tmp_path / "workspace")
    c = db.connect(tmp_path / "test.sqlite")
    yield c
    c.close()
