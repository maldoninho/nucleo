from biblioteca.core.database import get_db, health
from biblioteca.core.config import Config


def test_db_creates():
    db = get_db()
    tables = db.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    ).fetchall()
    names = [r["name"] for r in tables]
    assert "memories" in names
    assert "memory_fts" in names
    assert "memory_chunks" in names
    assert "memory_events" in names
    assert "evidence_records" in names
    assert "projects" in names
    assert "agents" in names


def test_health():
    h = health()
    assert h["status"] == "ok"
