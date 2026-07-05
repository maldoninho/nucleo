import shutil
from datetime import datetime
from pathlib import Path
from .config import Config
from .database import close_db


def create_backup() -> Path:
    close_db()
    Config.ensure_dirs()
    src = Config.current_db_path()
    if not src.exists():
        raise FileNotFoundError(f"Database not found: {src}")
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    dst = Config.storage_backups / f"biblioteca_backup_{ts}.db"
    shutil.copy2(str(src), str(dst))
    return dst


def list_backups() -> list[Path]:
    return sorted(Config.storage_backups.glob("biblioteca_backup_*.db"), reverse=True)


def restore_backup(backup_path: str | Path) -> Path:
    from .database import close_db
    src = Path(backup_path)
    if not src.exists():
        raise FileNotFoundError(f"Backup not found: {src}")
    close_db()
    create_backup()
    import shutil
    shutil.copy2(str(src), str(Config.db_path))
    return Config.db_path
