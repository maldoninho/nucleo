import os
import tempfile

import pytest

_db_path = os.path.join(tempfile.mkdtemp(), "test.db")
os.environ["BIBLIOTECA_DB_PATH"] = _db_path


@pytest.fixture(autouse=True)
def _clean_db():
    from biblioteca.core.database import get_db
    db = get_db()
    db.executescript("""
        PRAGMA foreign_keys=OFF;
        DELETE FROM memory_chunks;
        DELETE FROM memory_events;
        DELETE FROM memory_quality;
        DELETE FROM evidence_records;
        DELETE FROM research_sources;
        DELETE FROM failure_records;
        DELETE FROM correction_records;
        DELETE FROM approved_patterns;
        DELETE FROM writeback_logs;
        DELETE FROM memories;
        PRAGMA foreign_keys=ON;
    """)
    db.commit()
    yield
