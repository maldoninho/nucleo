from ..core.database import get_db


def chunk_memory(memory_id: int, content: str, chunk_size: int = 1000):
    db = get_db()
    db.execute("DELETE FROM memory_chunks WHERE memory_id = ?", (memory_id,))
    words = content.split()
    chunks = []
    current = []
    count = 0
    for w in words:
        current.append(w)
        count += 1
        if count >= chunk_size:
            chunks.append(" ".join(current))
            current = []
            count = 0
    if current:
        chunks.append(" ".join(current))

    for idx, chunk in enumerate(chunks):
        db.execute(
            "INSERT INTO memory_chunks (memory_id, chunk_index, content, tokens_approx) VALUES (?, ?, ?, ?)",
            (memory_id, idx, chunk, len(chunk.split())),
        )
    db.commit()
    return len(chunks)
