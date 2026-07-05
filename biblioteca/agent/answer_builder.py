import re
from ..evidence.citation_builder import build_citation

_STOP = frozenset({
    "what", "is", "are", "the", "a", "an", "in", "of", "to",
    "for", "on", "with", "by", "at", "do", "does", "did",
    "how", "when", "where", "who", "why", "which", "this",
    "that", "it", "be", "was", "were", "been", "have", "has",
    "had", "not", "no", "but", "or", "and", "if", "can",
    "will", "would", "should", "could", "may", "might",
    "o", "a", "os", "as", "um", "uma", "uns", "umas",
    "de", "do", "da", "dos", "das", "no", "na", "nos", "nas",
    "em", "com", "por", "para", "sem", "sob", "sobre",
    "é", "são", "foi", "foram", "ser", "estar", "está",
    "que", "se", "como", "qual", "quais", "quem", "quando",
    "onde", "porque", "mas", "ou", "e", "nem", "também",
    "meu", "minha", "seu", "sua", "nosso", "nossa",
    "eu", "tu", "ele", "ela", "nós", "vós", "eles", "elas",
    "isto", "isso", "aquilo", "este", "esta", "esse", "essa",
    "aquele", "aquela", "mesmo", "próprio",
})


def _words(text: str) -> set[str]:
    return set(re.sub(r'[^\w\s]', '', text.lower()).split()) - _STOP


def _relevance(question: str, result: dict) -> float:
    q_words = _words(question)
    if not q_words:
        return 0.0
    r_words = _words(result.get("title", "") + " " + result.get("content", ""))
    overlap = len(q_words & r_words)
    return overlap / max(len(q_words), 1)


def build_answer(question: str, results: list[dict]) -> dict:
    top = results[:5]

    evidence = []
    sources = []
    parts = []

    for r in top:
        if _relevance(question, r) < 0.1:
            continue
        citation = build_citation(r["id"])
        evidence.append({
            "memory_id": r["id"],
            "title": r.get("title", ""),
            "summary": r.get("summary", "")[:200],
            "confidence": r.get("confidence_score", 0.5),
            "reliability": r.get("reliability_score", 0.5),
            "citation": citation,
        })
        sources.append(citation)
        parts.append(f"- {r.get('title', 'Untitled')} (confidence: {r.get('confidence_score', 0.5):.2f})")

    if not evidence:
        return {
            "answer": "No sufficiently relevant knowledge found.",
            "evidence": [],
            "sources": [],
            "uncertain": True,
        }

    answer_text = (
        f"Based on {len(evidence)} memory record(s):\n"
        + "\n".join(parts)
    )

    avg_confidence = sum(e["confidence"] for e in evidence) / len(evidence) if evidence else 0

    return {
        "answer": answer_text,
        "evidence": evidence,
        "sources": sources,
        "uncertain": avg_confidence < 0.3,
    }
