from ..core.database import get_db


def is_duplicate_by_hash(hash_sha256: str) -> bool:
    db = get_db()
    return db.execute(
        "SELECT 1 FROM memories WHERE hash_sha256 = ?", (hash_sha256,)
    ).fetchone() is not None


def find_similar_by_title(title: str, threshold: float = 0.8) -> list[dict]:
    db = get_db()
    rows = db.execute(
        "SELECT id, title, hash_sha256 FROM memories WHERE status != 'rejected'"
    ).fetchall()
    results = []
    for row in rows:
        similarity = _simple_similarity(title.lower(), row["title"].lower())
        if similarity >= threshold:
            results.append(dict(row))
    return results


def _simple_similarity(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    set_a, set_b = set(a.split()), set(b.split())
    if not set_a and not set_b:
        return 1.0
    intersection = set_a & set_b
    union = set_a | set_b
    return len(intersection) / len(union) if union else 0.0
