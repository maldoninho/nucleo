from biblioteca.core.database import get_db, close_db
from biblioteca.core.backup import create_backup, list_backups
from biblioteca.core.config import Config


def test_backup():
    get_db()
    close_db()
    Config.ensure_dirs()
    path = create_backup()
    assert path.exists()
    assert path.suffix == ".db"
    backups = list_backups()
    assert len(backups) >= 1
