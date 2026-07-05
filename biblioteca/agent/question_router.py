QUESTION_TYPES = frozenset({"factual", "procedural", "research", "unknown"})


def route_question(question: str) -> str:
    q = question.lower().strip()
    research_triggers = {"search", "find", "look up", "research", "google", "web", "online", "externo"}
    procedural_triggers = {"how to", "how do", "steps", "procedure", "process", "workflow", "guide"}
    factual_triggers = {"what is", "what are", "who", "when", "where", "define", "explain", "mean"}

    for t in research_triggers:
        if q.startswith(t):
            return "research"

    for t in procedural_triggers:
        if q.startswith(t):
            return "procedural"

    for t in factual_triggers:
        if q.startswith(t):
            return "factual"

    return "unknown"
