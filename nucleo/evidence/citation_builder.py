from ..core.database import get_db


def build_citation(memory_id: int) -> str:
    db = get_db()
    mem = db.execute(
        "SELECT id, title, memory_type, hash_sha256, created_at FROM memories WHERE id = ?",
        (memory_id,),
    ).fetchone()
    if not mem:
        return ""

    sources = db.execute(
        "SELECT url, title, source_type FROM research_sources WHERE memory_id = ?",
        (memory_id,),
    ).fetchall()

    parts = [
        f"Memory #{mem['id']}: {mem['title']}",
        f"Type: {mem['memory_type']}",
        f"Hash: {mem['hash_sha256'][:16]}...",
        f"Created: {mem['created_at']}",
    ]

    if sources:
        src_lines = []
        for s in sources:
            label = s["title"] or s["url"] or s["source_type"]
            src_lines.append(f"  - {label}")
        parts.append("Sources:\n" + "\n".join(src_lines))

    return "\n".join(parts)
