from biblioteca.memory.ingestion import ingest_memory


def test_write_valid():
    result = ingest_memory({
        "title": "Test Rule",
        "content": "This is a test global rule for BIBLIOTECA.",
        "memory_type": "global_rule",
        "tags": "test,rule",
    })
    assert result["success"] is True
    assert "memory_id" in result
    assert result["chunks"] >= 1


def test_write_missing_field():
    result = ingest_memory({
        "title": "",
        "content": "",
        "memory_type": "invalid",
    })
    assert result["success"] is False
    assert len(result["errors"]) > 0


def test_write_duplicate():
    entry = {
        "title": "Duplicate",
        "content": "Exact duplicate content.",
        "memory_type": "workflow_note",
    }
    r1 = ingest_memory(entry)
    assert r1["success"] is True
    r2 = ingest_memory(entry)
    assert r2["success"] is False
    assert "Duplicate" in r2["errors"][0]
