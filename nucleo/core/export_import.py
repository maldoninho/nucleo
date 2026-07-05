import json
from datetime import datetime
from pathlib import Path
from .database import get_db
from .config import Config
from .backup import create_backup


def export_memories(memory_type: str | None = None,
                    project_id: str | None = None,
                    status: str | None = None,
                    output: str | None = None) -> Path:
    db = get_db()
    query = "SELECT * FROM memories WHERE 1=1"
    params = []
    if memory_type:
        query += " AND memory_type = ?"
        params.append(memory_type)
    if project_id:
        query += " AND project_id = ?"
        params.append(project_id)
    if status:
        query += " AND status = ?"
        params.append(status)

    rows = db.execute(query, params).fetchall()
    data = [dict(r) for r in rows]

    if output:
        out = Path(output)
    else:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out = Config.storage_exports / f"export_{ts}.json"

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, default=str))
    return out


def import_memories(path: str) -> dict:
    src = Path(path)
    if not src.exists():
        return {"success": False, "error": f"File not found: {path}"}

    data = json.loads(src.read_text())
    if isinstance(data, dict):
        data = [data]

    from ..memory.ingestion import ingest_memory
    results = {"total": len(data), "imported": 0, "failed": 0, "errors": []}

    for entry in data:
        clean = {
            "title": entry.get("title", "Imported"),
            "content": entry.get("content", ""),
            "memory_type": entry.get("memory_type", "workflow_note"),
            "project_id": entry.get("project_id", "global"),
            "tags": entry.get("tags", ""),
            "source": entry.get("source", "import"),
            "source_type": "import",
            "confidence_score": entry.get("confidence_score", 0.5),
            "reliability_score": entry.get("reliability_score", 0.5),
        }
        r = ingest_memory(clean)
        if r.get("success"):
            results["imported"] += 1
        else:
            results["failed"] += 1
            results["errors"].append({"title": clean["title"], "error": r.get("errors", ["unknown"])})

    return results
