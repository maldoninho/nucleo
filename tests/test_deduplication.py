from biblioteca.core.hashing import hash_memory_entry
from biblioteca.memory.deduplication import is_duplicate_by_hash, find_similar_by_title
from biblioteca.memory.ingestion import ingest_memory


def test_hash_duplicate():
    h = hash_memory_entry("Title", "Content", "global_rule", "global")
    assert is_duplicate_by_hash(h) is False
    ingest_memory({"title": "Title", "content": "Content", "memory_type": "global_rule"})
    assert is_duplicate_by_hash(h) is True


def test_similar_title():
    ingest_memory({"title": "Python Best Practices", "content": "Write clean Python.", "memory_type": "global_rule"})
    similar = find_similar_by_title("Python Best Practice", threshold=0.5)
    assert len(similar) >= 1
