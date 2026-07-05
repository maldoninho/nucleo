import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from ..core.database import health
from ..memory.memory_router import route_ingest, route_query, count_memories
from ..agent.knowledge_agent import ask
from ..core.config import Config


class BibliAPIHandler(BaseHTTPRequestHandler):
    def _json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, default=str).encode())

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length:
            return json.loads(self.rfile.read(length))
        return {}

    def do_GET(self):
        if self.path == "/status":
            self._json({"status": health(), "memories": count_memories()})
        elif self.path == "/health":
            self._json(health())
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self):
        if self.path == "/memory":
            entry = self._read_body()
            result = route_ingest(entry)
            status = 201 if result.get("success") else 400
            self._json(result, status)
        elif self.path == "/search":
            body = self._read_body()
            result = route_query(
                body.get("query", ""),
                strategy=body.get("strategy", "hybrid"),
                project_id=body.get("project_id"),
                agent_id=body.get("agent_id"),
                memory_type=body.get("memory_type"),
                tags=body.get("tags"),
                status=body.get("status", "active"),
                source_type=body.get("source_type"),
                date_from=body.get("date_from"),
                date_to=body.get("date_to"),
                limit=body.get("limit", 20),
            )
            self._json(result)
        elif self.path == "/ask":
            body = self._read_body()
            result = ask(
                body.get("question", ""),
                project_id=body.get("project_id"),
                allow_external=body.get("allow_external", False),
            )
            self._json(result)
        else:
            self._json({"error": "not found"}, 404)

    def log_message(self, fmt, *args):
        pass


def run_api():
    addr = ("0.0.0.0", Config.api_port)
    server = HTTPServer(addr, BibliAPIHandler)
    print(f"BIBLIOTECA API listening on http://{addr[0]}:{addr[1]}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    run_api()
