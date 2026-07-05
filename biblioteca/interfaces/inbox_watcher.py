import json
import time
from pathlib import Path
from ..core.config import Config
from ..core.logging_config import setup_logging
from ..memory.memory_router import route_ingest

logger = setup_logging(__name__)


def watch_inbox(interval: float = 5.0):
    inbox = Config.inbox
    inbox.mkdir(parents=True, exist_ok=True)
    logger.info("Watching inbox: %s", inbox)

    while True:
        for f in sorted(inbox.glob("*.json")):
            try:
                entry = json.loads(f.read_text())
                result = route_ingest(entry)
                dest = Config.outbox / f.name
                f.rename(dest)
                logger.info("Processed %s: %s", f.name, "success" if result.get("success") else "failed")
            except Exception as e:
                logger.error("Error processing %s: %s", f.name, e)
                failed = inbox / "failed"
                failed.mkdir(exist_ok=True)
                f.rename(failed / f.name)
        time.sleep(interval)
