from biblioteca.memory.ingestion import ingest_memory
from biblioteca.memory.hybrid_search import search_hybrid


def _populate():
    ingest_memory({
        "title": "Python Setup",
        "content": "How to set up Python for data science projects.",
        "memory_type": "workflow_note",
        "project_id": "data",
        "tags": "python,setup",
    })
    ingest_memory({
        "title": "Rust Setup",
        "content": "How to set up Rust for systems programming.",
        "memory_type": "workflow_note",
        "project_id": "systems",
        "tags": "rust,setup",
    })


def test_hybrid_search():
    _populate()
    results = search_hybrid("setup", limit=10)
    assert len(results) >= 2


def test_hybrid_search_filtered():
    _populate()
    results = search_hybrid("setup", project_id="data")
    assert len(results) == 1
    assert results[0]["project_id"] == "data"


def test_hybrid_search_filters_before_layer_limits():
    for i in range(5):
        ingest_memory({
            "title": f"Noise Setup {i}",
            "content": "Setup note for the wrong project.",
            "memory_type": "workflow_note",
            "project_id": "noise",
            "agent_id": "wrong-agent",
            "source_type": "api",
            "tags": "setup,noise",
        })
    ingest_memory({
        "title": "Target Setup",
        "content": "Setup note for the selected project and agent.",
        "memory_type": "workflow_note",
        "project_id": "data",
        "agent_id": "agent-a",
        "source_type": "manual",
        "tags": "setup,python",
    })

    results = search_hybrid(
        "setup",
        project_id="data",
        agent_id="agent-a",
        source_type="manual",
        tags="python",
        limit=1,
    )

    assert len(results) == 1
    assert results[0]["title"] == "Target Setup"
