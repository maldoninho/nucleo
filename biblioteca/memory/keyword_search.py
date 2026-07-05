from ..core.database import get_db
from .filters import build_memory_filter_sql


def search_fts(query: str, limit: int = 20, project_id: str | None = None,
               agent_id: str | None = None, memory_type: str | None = None,
               tags: str | None = None, status: str | None = "active",
               date_from: str | None = None, date_to: str | None = None,
               source_type: str | None = None) -> list[dict]:
    db = get_db()
    sanitized = _sanitize_fts_query(query)
    if not sanitized:
        return []
    where, params = build_memory_filter_sql(
        project_id=project_id, agent_id=agent_id, memory_type=memory_type,
        tags=tags, status=status, date_from=date_from, date_to=date_to,
        source_type=source_type,
    )
    rows = db.execute(
        """
        SELECT m.id, m.title, m.summary, m.content, m.memory_type, m.project_id,
               m.agent_id, m.source, m.source_type, m.tags, m.status,
               m.reliability_score, m.usefulness_score, m.importance_score,
               m.confidence_score, m.created_at, m.updated_at, m.last_used_at,
               m.version, m.hash_sha256,
               rank
        FROM memory_fts
        JOIN memories m ON m.id = memory_fts.rowid
        WHERE memory_fts MATCH ? AND """ + where + """
        ORDER BY rank
        LIMIT ?
        """,
        [sanitized] + params + [limit],
    ).fetchall()
    return [dict(r) for r in rows]


def _sanitize_fts_query(q: str) -> str:
    parts = q.strip().split()
    if not parts:
        return ""
    return " AND ".join(f'"{p}"' for p in parts if p)
