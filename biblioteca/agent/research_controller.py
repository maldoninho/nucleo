import json
from urllib.request import urlopen, Request
from urllib.parse import quote
from ..core.permissions import can_research
from ..core.logging_config import setup_logging

logger = setup_logging(__name__)

DDG_API = "https://api.duckduckgo.com/?q={q}&format=json&skip_disambig=1"


def external_research(question: str) -> dict | None:
    if not can_research():
        logger.info("External research blocked by config")
        return None

    try:
        url = DDG_API.format(q=quote(question))
        req = Request(url, headers={"User-Agent": "BIBLIOTECA/0.1"})
        resp = urlopen(req, timeout=10)
        data = json.loads(resp.read())

        answer = data.get("AbstractText", "") or data.get("Answer", "")
        source = data.get("AbstractURL", "") or data.get("Source", "")
        heading = data.get("Heading", "")

        if not answer:
            results = data.get("RelatedTopics", [])
            snippets = []
            for r in results[:3]:
                if "Text" in r:
                    snippets.append(r["Text"])
                elif "Topics" in r:
                    for t in r["Topics"][:2]:
                        snippets.append(t.get("Text", ""))
            answer = "\n".join(snippets) if snippets else ""

        if answer:
            sources = [source] if source else []
            return {
                "answer": f"[External] {heading}: {answer}" if heading else f"[External] {answer}",
                "evidence": [{"source": source, "text": answer[:300]}] if source else [],
                "sources": sources,
                "uncertain": False,
            }

        logger.info("No external result for: %s", question)
        return None

    except Exception as e:
        logger.warning("External research error: %s", e)
        return None
