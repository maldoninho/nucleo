from .retrieval import retrieve
from .ingestion import ingest_memory
from .writeback import write_memory
from ..core.database import get_db


def route_query(query: str, strategy: str = "hybrid",
                 project_id: str | None = None, memory_type: str | None = None,
                 tags: str | None = None, status: str | None = "active",
                 agent_id: str | None = None, source_type: str | None = None,
                 date_from: str | None = None, date_to: str | None = None,
                 limit: int = 20) -> list[dict]:
    return retrieve(query, strategy=strategy, project_id=project_id,
                    memory_type=memory_type, tags=tags, status=status,
                    agent_id=agent_id, source_type=source_type,
                    date_from=date_from, date_to=date_to, limit=limit)


def route_ingest(entry: dict) -> dict:
    return ingest_memory(entry)


def count_memories() -> dict:
    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
    by_type = db.execute(
        "SELECT memory_type, COUNT(*) FROM memories GROUP BY memory_type"
    ).fetchall()
    return {"total": total, "by_type": {r["memory_type"]: r[1] for r in by_type}}
