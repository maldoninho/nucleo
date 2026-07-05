from .ingestion import ingest_memory


def batch_ingest(entries: list[dict]) -> dict:
    results = {"total": len(entries), "success": 0, "failed": 0, "errors": []}
    for entry in entries:
        r = ingest_memory(entry)
        if r.get("success"):
            results["success"] += 1
        else:
            results["failed"] += 1
            results["errors"].append({
                "title": entry.get("title", "?"),
                "errors": r.get("errors", ["unknown"]),
            })
    return results
