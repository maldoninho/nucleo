import hashlib
from ..core.database import get_db
from .filters import build_memory_filter_sql

VECTOR_DIM = 64


def _text_to_vector(text: str) -> list[float]:
    h = hashlib.sha256(text.encode()).digest()
    vec = [((h[i % 32] << 8) | h[(i + 1) % 32]) / 65535.0 for i in range(VECTOR_DIM)]
    return vec


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(x * x for x in b) ** 0.5
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def search_vector(query: str, limit: int = 20, project_id: str | None = None,
                  agent_id: str | None = None, memory_type: str | None = None,
                  tags: str | None = None, status: str | None = "active",
                  date_from: str | None = None, date_to: str | None = None,
                  source_type: str | None = None) -> list[dict]:
    db = get_db()
    qvec = _text_to_vector(query)
    where, params = build_memory_filter_sql(
        alias="", project_id=project_id, agent_id=agent_id,
        memory_type=memory_type, tags=tags, status=status,
        date_from=date_from, date_to=date_to, source_type=source_type,
    )
    rows = db.execute(
        """SELECT id, title, summary, content, memory_type, project_id,
        agent_id, source, source_type, tags, status, reliability_score,
        usefulness_score, importance_score, confidence_score, created_at,
        updated_at, last_used_at, version, hash_sha256
        FROM memories WHERE """ + where,
        params,
    ).fetchall()

    scored = []
    for row in rows:
        dvec = _text_to_vector(f"{row['title']} {row['content']}")
        sim = _cosine_similarity(qvec, dvec)
        scored.append((sim, dict(row)))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in scored[:limit]]
