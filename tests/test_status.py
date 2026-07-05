from biblioteca.core.database import get_db, health
from biblioteca.memory.memory_router import count_memories


def test_status():
    get_db()
    h = health()
    assert h["status"] == "ok"
    counts = count_memories()
    assert counts["total"] == 0
    assert isinstance(counts["by_type"], dict)
