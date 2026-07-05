from biblioteca.memory.ingestion import ingest_memory
from biblioteca.memory.memory_router import route_query


def _populate():
    ingest_memory({
        "title": "Project Alpha Config",
        "content": "Alpha project configuration details.",
        "memory_type": "project_context",
        "project_id": "alpha",
        "tags": "config",
    })
    ingest_memory({
        "title": "Project Beta Config",
        "content": "Beta project configuration details.",
        "memory_type": "project_context",
        "project_id": "beta",
        "tags": "config",
    })


def test_project_isolation():
    _populate()
    alpha_results = route_query("config", project_id="alpha")
    assert len(alpha_results) > 0
    for r in alpha_results:
        assert r["project_id"] == "alpha"
