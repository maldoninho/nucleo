from biblioteca.memory.ingestion import ingest_memory
from biblioteca.core.export_import import export_memories, import_memories


def test_export():
    r = ingest_memory({"title": "Export Test", "content": "Will be exported.", "memory_type": "global_rule"})
    assert r.get("success")
    path = export_memories(output="/tmp/_bibt_export.json")
    assert path.exists()
    assert "Export Test" in path.read_text()
    print("test_export: OK")


def test_import():
    result = import_memories("/tmp/_bibt_export.json")
    assert result["total"] > 0
    print("test_import: OK")
