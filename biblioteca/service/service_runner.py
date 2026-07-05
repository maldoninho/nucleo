import threading
from ..interfaces.api import run_api
from ..interfaces.mcp_server import run_mcp
from ..interfaces.inbox_watcher import watch_inbox
from ..core.database import get_db
from ..core.config import Config
from ..core.logging_config import setup_logging

logger = setup_logging(__name__)


def run_service(api: bool = True, mcp: bool = False, inbox: bool = False):
    Config.ensure_dirs()
    get_db()
    logger.info("BIBLIOTECA service starting")

    threads = []

    if api:
        t = threading.Thread(target=run_api, daemon=True)
        t.start()
        threads.append(t)
        logger.info("API thread started on port %d", Config.api_port)

    if mcp:
        t = threading.Thread(target=run_mcp, daemon=True)
        t.start()
        threads.append(t)
        logger.info("MCP thread started")

    if inbox:
        t = threading.Thread(target=watch_inbox, daemon=True)
        t.start()
        threads.append(t)
        logger.info("Inbox watcher thread started")

    for t in threads:
        t.join()


if __name__ == "__main__":
    run_service()
