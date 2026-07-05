import re

from .question_router import route_question
from .answer_builder import build_answer
from .research_controller import external_research
from .uncertainty import express_uncertainty
from ..core.logging_config import setup_logging

logger = setup_logging(__name__)

STOPWORDS = {
    "what", "which", "where", "when", "why", "how", "is", "are", "the",
    "a", "an", "of", "to", "for", "with",
}


def _relevant_results(question: str, results: list[dict]) -> list[dict]:
    terms = {t for t in re.findall(r"\w+", question.lower()) if len(t) > 2 and t not in STOPWORDS}
    if not terms:
        return results
    relevant = []
    for result in results:
        text = " ".join(str(result.get(k, "")) for k in ("title", "summary", "content", "tags")).lower()
        if terms & set(re.findall(r"\w+", text)):
            relevant.append(result)
    return relevant


def ask(question: str, project_id: str | None = None,
        allow_external: bool = False) -> dict:
    intent = route_question(question)

    if intent == "research" and allow_external:
        external_result = external_research(question)
        if external_result:
            return external_result

    from ..memory.retrieval import retrieve
    results = retrieve(question, project_id=project_id, limit=10)
    results = _relevant_results(question, results)

    if not results:
        return {
            "answer": express_uncertainty(question),
            "evidence": [],
            "sources": [],
            "uncertain": True,
        }

    answer = build_answer(question, results)
    return answer
