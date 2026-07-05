from ..core.database import get_db


def register_source(memory_id: int | None, url: str = "", title: str = "",
                    source_type: str = "", notes: str = "") -> int:
    db = get_db()
    cur = db.execute(
        "INSERT INTO research_sources (memory_id, url, title, source_type, notes) VALUES (?, ?, ?, ?, ?)",
        (memory_id, url, title, source_type, notes),
    )
    db.commit()
    return cur.lastrowid


def get_sources_for_memory(memory_id: int) -> list[dict]:
    db = get_db()
    rows = db.execute(
        "SELECT * FROM research_sources WHERE memory_id = ?", (memory_id,)
    ).fetchall()
    return [dict(r) for r in rows]
