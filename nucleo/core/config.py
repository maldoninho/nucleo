import os
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent.parent

class Config:
    home: Path = Path(os.getenv("NUCLEO_HOME", str(BASE / "nucleo")))
    default_db_path: Path = BASE / "storage" / "sqlite" / "nucleo.db"
    db_path: Path = Path(os.getenv("NUCLEO_DB_PATH", str(default_db_path)))
    log_level: str = os.getenv("NUCLEO_LOG_LEVEL", "INFO")
    allow_external_research: bool = os.getenv("NUCLEO_ALLOW_EXTERNAL_RESEARCH", "false").lower() == "true"
    api_port: int = int(os.getenv("NUCLEO_API_PORT", "8090"))
    mcp_port: int = int(os.getenv("NUCLEO_MCP_PORT", "8091"))

    storage_sqlite: Path = BASE / "storage" / "sqlite"
    storage_vector: Path = BASE / "storage" / "vector"
    storage_evidence: Path = BASE / "storage" / "evidence"
    storage_logs: Path = BASE / "storage" / "logs"
    storage_backups: Path = BASE / "storage" / "backups"
    storage_exports: Path = BASE / "storage" / "exports"
    inbox: Path = BASE / "storage" / "inbox"
    outbox: Path = BASE / "storage" / "outbox"

    @classmethod
    def ensure_dirs(cls):
        for p in [cls.storage_sqlite, cls.storage_vector, cls.storage_evidence,
                  cls.storage_logs, cls.storage_backups, cls.storage_exports,
                  cls.inbox, cls.outbox]:
            p.mkdir(parents=True, exist_ok=True)

    @classmethod
    def current_db_path(cls) -> Path:
        cls.db_path = Path(os.getenv("NUCLEO_DB_PATH", str(cls.default_db_path)))
        return cls.db_path
