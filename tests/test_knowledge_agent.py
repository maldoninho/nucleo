from biblioteca.memory.ingestion import ingest_memory
from biblioteca.agent.knowledge_agent import ask


def _populate():
    ingest_memory({
        "title": "Python Language",
        "content": "Python is a high-level programming language.",
        "memory_type": "global_rule",
        "tags": "python,language",
        "confidence_score": 0.9,
        "reliability_score": 0.8,
    })


def test_ask_known():
    _populate()
    result = ask("What is Python?")
    assert len(result["evidence"]) > 0
    assert "answer" in result


def test_ask_unknown():
    _populate()
    result = ask("What is quantum cryptography?")
    assert result["uncertain"] is True
