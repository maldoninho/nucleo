from biblioteca.core.security import contains_secret
from biblioteca.memory.ingestion import ingest_memory


def test_contains_secret():
    assert contains_secret("my api_key = 1234567890abcdef1234567890abcdef")[0]
    assert contains_secret("sk-my-secret-key-that-should-be-blocked-12345")[0]
    assert contains_secret("-----BEGIN PRIVATE KEY-----\nabc123\n-----END PRIVATE KEY-----")[0]
    assert not contains_secret("Hello, this is normal content.")[0]


def test_reject_secret_memory():
    result = ingest_memory({
        "title": "Secret Leak",
        "content": "My API key is sk-1234567890abcdef1234567890abcdef",
        "memory_type": "global_rule",
    })
    assert result["success"] is False
    assert "Secret" in result["errors"][0] or "secret" in result["errors"][0].lower()
