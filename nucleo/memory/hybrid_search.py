from .keyword_search import search_fts
from .vector_search import search_vector


def search_hybrid(query: str, project_id: str | None = None,
                  memory_type: str | None = None, tags: str | None = None,
                  status: str | None = "active", agent_id: str | None = None,
                  source_type: str | None = None, date_from: str | None = None,
                  date_to: str | None = None, limit: int = 20) -> list[dict]:
    filters = {
        "project_id": project_id,
        "agent_id": agent_id,
        "memory_type": memory_type,
        "tags": tags,
        "status": status,
        "date_from": date_from,
        "date_to": date_to,
        "source_type": source_type,
    }
    fts_results = search_fts(query, limit=limit * 2, **filters)
    vec_results = search_vector(query, limit=limit * 2, **filters)

    seen = set()
    combined = []

    for r in fts_results:
        if r["id"] not in seen:
            seen.add(r["id"])
            r["_score"] = 0.7
            combined.append(r)

    for r in vec_results:
        if r["id"] not in seen:
            seen.add(r["id"])
            r["_score"] = 0.3
            combined.append(r)

    combined.sort(key=lambda x: x.get("_score", 0) * x.get("reliability_score", 0.5), reverse=True)

    return combined[:limit]
