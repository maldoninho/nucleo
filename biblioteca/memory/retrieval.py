from .keyword_search import search_fts
from .vector_search import search_vector
from .hybrid_search import search_hybrid
from .filters import build_memory_filter_sql
from .reranker import rerank
from ..core.database import get_db

RETRIEVAL_STRATEGIES = frozenset({"keyword", "vector", "hybrid"})


def _metadata_results(project_id=None, memory_type=None, tags=None, status="active",
                      agent_id=None, source_type=None, date_from=None, date_to=None,
                      limit: int = 20) -> list[dict]:
    where, params = build_memory_filter_sql(
        alias="", project_id=project_id, agent_id=agent_id,
        memory_type=memory_type, tags=tags, status=status,
        date_from=date_from, date_to=date_to, source_type=source_type,
    )
    rows = get_db().execute(
        """SELECT id, title, summary, content, memory_type, project_id,
        agent_id, source, source_type, tags, status, reliability_score,
        usefulness_score, importance_score, confidence_score, created_at,
        updated_at, last_used_at, version, hash_sha256
        FROM memories WHERE """ + where + """
        ORDER BY created_at DESC LIMIT ?""",
        params + [limit],
    ).fetchall()
    return [dict(r) for r in rows]


def retrieve(query: str, strategy: str = "hybrid",
              project_id: str | None = None, memory_type: str | None = None,
              tags: str | None = None, status: str | None = "active",
              agent_id: str | None = None, source_type: str | None = None,
              date_from: str | None = None, date_to: str | None = None,
              limit: int = 20) -> list[dict]:
    if strategy not in RETRIEVAL_STRATEGIES:
        strategy = "hybrid"

    if not (query or "").strip():
        results = _metadata_results(project_id, memory_type, tags, status,
                                    agent_id, source_type, date_from, date_to, limit)
        return rerank(results)

    if strategy == "keyword":
        results = search_fts(query, project_id=project_id, agent_id=agent_id,
                             memory_type=memory_type, tags=tags, status=status,
                             source_type=source_type, date_from=date_from,
                             date_to=date_to, limit=limit)
    elif strategy == "vector":
        results = search_vector(query, project_id=project_id, agent_id=agent_id,
                                memory_type=memory_type, tags=tags, status=status,
                                source_type=source_type, date_from=date_from,
                                date_to=date_to, limit=limit)
    else:
        results = search_hybrid(query, project_id=project_id, memory_type=memory_type,
                                tags=tags, status=status, agent_id=agent_id,
                                source_type=source_type, date_from=date_from,
                                date_to=date_to, limit=limit)

    for r in results:
        db = get_db()
        db.execute(
            "UPDATE memories SET last_used_at = datetime('now') WHERE id = ?",
            (r["id"],),
        )
    db = get_db()
    db.commit()

    return rerank(results)
