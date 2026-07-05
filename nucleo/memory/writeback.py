from ..core.database import get_db
from ..core.hashing import hash_memory_entry
from ..core.validation import validate_memory_entry
from ..core.security import contains_secret
from ..core.quality import assess_content_quality
from ..core.logging_config import setup_logging

logger = setup_logging(__name__)


def write_memory(entry: dict) -> dict:
    errors = validate_memory_entry(entry)
    if errors:
        return {"success": False, "errors": errors}

    content_text = f"{entry['title']}\n{entry.get('summary', '')}\n{entry['content']}"
    has_secret, detail = contains_secret(content_text)
    if has_secret:
        _log_writeback(None, "rejected_secret", False, detail)
        return {"success": False, "errors": [f"Secret detected: {detail}"]}

    quality_score, quality_notes = assess_content_quality(entry["content"])
    if quality_score < 0.3:
        _log_writeback(None, "rejected_low_quality", False, "; ".join(quality_notes))
        return {"success": False, "errors": ["Content quality too low"] + quality_notes}

    entry_hash = hash_memory_entry(
        entry["title"], entry["content"], entry["memory_type"],
        entry.get("project_id", "global"),
    )

    db = get_db()
    existing = db.execute(
        "SELECT id FROM memories WHERE hash_sha256 = ?", (entry_hash,)
    ).fetchone()
    if existing:
        _log_writeback(existing["id"], "rejected_duplicate", False, "hash_sha256 collision")
        return {"success": False, "errors": ["Duplicate memory (hash matches)"]}

    cur = db.execute("""
        INSERT INTO memories (title, summary, content, memory_type, project_id,
                              agent_id, source, source_type, tags, status,
                              reliability_score, usefulness_score, importance_score,
                              confidence_score, hash_sha256)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        entry["title"], entry.get("summary", ""), entry["content"],
        entry["memory_type"], entry.get("project_id", "global"),
        entry.get("agent_id", ""), entry.get("source", ""),
        entry.get("source_type", "manual"), entry.get("tags", ""),
        entry.get("status", "active"),
        entry.get("reliability_score", 0.5),
        entry.get("usefulness_score", 0.5),
        entry.get("importance_score", 0.5),
        entry.get("confidence_score", 0.5),
        entry_hash,
    ))
    memory_id = cur.lastrowid
    db.commit()

    _log_writeback(memory_id, "created", True, "")
    logger.info("Memory %d created: %s", memory_id, entry["title"])

    return {"success": True, "memory_id": memory_id, "hash": entry_hash}


def _log_writeback(memory_id, action, success, error_message=""):
    db = get_db()
    db.execute(
        "INSERT INTO writeback_logs (memory_id, action, success, error_message) VALUES (?, ?, ?, ?)",
        (memory_id, action, int(success), error_message),
    )
    db.commit()
