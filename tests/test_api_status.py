import json
import os
from http.server import HTTPServer
from threading import Thread
from urllib.request import urlopen

from biblioteca.core.database import get_db
from biblioteca.interfaces.api import BibliAPIHandler


def test_api_status():
    get_db()
    port = 19990
    os.environ["BIBLIOTECA_API_PORT"] = str(port)
    server = HTTPServer(("0.0.0.0", port), BibliAPIHandler)
    t = Thread(target=server.serve_forever, daemon=True)
    t.start()

    try:
        resp = urlopen(f"http://0.0.0.0:{port}/status")
        data = json.loads(resp.read())
        assert data["status"]["status"] == "ok"
    finally:
        server.shutdown()
