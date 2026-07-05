from biblioteca.memory.ingestion import ingest_memory
from biblioteca.memory.keyword_search import search_fts
from biblioteca.memory.vector_search import search_vector
from biblioteca.memory.memory_router import route_query


def _populate():
    for i in range(5):
        ingest_memory({
            "title": f"Rule {i}",
            "content": f"Content about {'Python' if i % 2 == 0 else 'Rust'} programming language rule number {i}.",
            "memory_type": "global_rule",
            "tags": "test,search",
        })


def test_keyword_search():
    _populate()
    results = search_fts("Python")
    assert len(results) > 0


def test_vector_search():
    _populate()
    results = search_vector("Python programming")
    assert len(results) > 0


def test_route_query():
    _populate()
    results = route_query("Rust", strategy="hybrid", memory_type="global_rule")
    assert len(results) > 0
