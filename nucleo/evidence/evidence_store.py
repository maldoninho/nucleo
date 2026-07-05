from ..core.database import get_db


def add_evidence(memory_id: int, evidence_type: str, content: str,
                 source_id: int | None = None, confidence: float = 0.5) -> int:
    db = get_db()
    cur = db.execute(
        "INSERT INTO evidence_records (memory_id, evidence_type, content, source_id, confidence) VALUES (?, ?, ?, ?, ?)",
        (memory_id, evidence_type, content, source_id, confidence),
    )
    db.commit()
    return cur.lastrowid


def get_evidence_for_memory(memory_id: int) -> list[dict]:
    db = get_db()
    rows = db.execute(
        "SELECT * FROM evidence_records WHERE memory_id = ?", (memory_id,)
    ).fetchall()
    return [dict(r) for r in rows]


def get_evidence_by_id(evidence_id: int) -> dict | None:
    db = get_db()
    row = db.execute(
        "SELECT * FROM evidence_records WHERE id = ?", (evidence_id,)
    ).fetchone()
    return dict(row) if row else None
