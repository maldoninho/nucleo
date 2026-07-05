from biblioteca.memory.ingestion import ingest_memory
from biblioteca.evidence.evidence_store import add_evidence, get_evidence_for_memory
from biblioteca.evidence.source_registry import register_source, get_sources_for_memory
from biblioteca.evidence.citation_builder import build_citation


def test_add_evidence():
    result = ingest_memory({
        "title": "Evidence Test",
        "content": "Content with evidence.",
        "memory_type": "evidence_record",
    })
    mid = result["memory_id"]
    eid = add_evidence(mid, "test", "This is the evidence content", confidence=0.9)
    assert eid > 0
    records = get_evidence_for_memory(mid)
    assert len(records) == 1


def test_register_source():
    result = ingest_memory({
        "title": "Sourced Memory",
        "content": "Memory with external source.",
        "memory_type": "research_source",
    })
    mid = result["memory_id"]
    sid = register_source(mid, url="https://example.com", title="Example", source_type="web")
    assert sid > 0
    sources = get_sources_for_memory(mid)
    assert len(sources) == 1


def test_build_citation():
    result = ingest_memory({
        "title": "Citation Test",
        "content": "Cited content.",
        "memory_type": "decision_log",
    })
    mid = result["memory_id"]
    register_source(mid, url="https://docs.example.com", title="Official Docs", source_type="web")
    citation = build_citation(mid)
    assert "Citation Test" in citation
    assert "Official Docs" in citation
