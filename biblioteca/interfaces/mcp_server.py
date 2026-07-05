import json
import sys
from ..memory.memory_router import route_ingest, route_query
from ..agent.knowledge_agent import ask


def handle_mcp_request(request: dict) -> dict:
    method = request.get("method", "")
    params = request.get("params", {})

    if method == "biblioteca.add":
        result = route_ingest(params)
        return {"result": result}

    if method == "biblioteca.search":
        result = route_query(
            params.get("query", ""),
            strategy=params.get("strategy", "hybrid"),
            project_id=params.get("project_id"),
            memory_type=params.get("memory_type"),
            tags=params.get("tags"),
            limit=params.get("limit", 20),
        )
        return {"result": result}

    if method == "biblioteca.ask":
        result = ask(
            params.get("question", ""),
            project_id=params.get("project_id"),
            allow_external=params.get("allow_external", False),
        )
        return {"result": result}

    return {"error": f"Unknown method: {method}"}


def run_mcp():
    print("BIBLIOTECA MCP listening on stdin/stdout", file=sys.stderr)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
            response = handle_mcp_request(request)
            print(json.dumps(response), flush=True)
        except json.JSONDecodeError as e:
            print(json.dumps({"error": f"Invalid JSON: {e}"}), flush=True)


if __name__ == "__main__":
    run_mcp()
