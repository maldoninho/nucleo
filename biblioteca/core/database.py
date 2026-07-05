import sqlite3
from pathlib import Path
from .config import Config

_conn: sqlite3.Connection | None = None
_conn_path: Path | None = None


def get_db() -> sqlite3.Connection:
    global _conn, _conn_path
    db_path = Config.current_db_path()
    if _conn is not None and _conn_path != db_path:
        close_db()
    if _conn is None:
        Config.ensure_dirs()
        db_path.parent.mkdir(parents=True, exist_ok=True)
        _conn = sqlite3.connect(str(db_path), check_same_thread=False)
        _conn.row_factory = sqlite3.Row
        _conn.execute("PRAGMA journal_mode=WAL")
        _conn.execute("PRAGMA foreign_keys=ON")
        _init_schema()
        _conn_path = db_path
    return _conn


def _init_schema():
    schema_path = Path(__file__).parent / "schema.sql"
    sql = schema_path.read_text()
    _conn.executescript(sql)
    _conn.commit()


def close_db():
    global _conn, _conn_path
    if _conn:
        _conn.close()
        _conn = None
        _conn_path = None


def health() -> dict:
    try:
        conn = get_db()
        conn.execute("SELECT 1")
        return {"status": "ok", "db": str(Config.current_db_path())}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
