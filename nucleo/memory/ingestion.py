from .writeback import write_memory
from .chunking import chunk_memory
from ..core.database import get_db
from ..core.hashing import hash_content


def ingest_memory(entry: dict) -> dict:
    result = write_memory(entry)
    if not result["success"]:
        return result

    memory_id = result["memory_id"]
    content = f"{entry.get('title', '')} {entry.get('summary', '')} {entry['content']}"
    n_chunks = chunk_memory(memory_id, content)

    db = get_db()
    db.execute(
        "INSERT INTO memory_events (memory_id, event_type, detail) VALUES (?, ?, ?)",
        (memory_id, "ingested", f"ingested with {n_chunks} chunks"),
    )
    db.commit()

    result["chunks"] = n_chunks
    return result
