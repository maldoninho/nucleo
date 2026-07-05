def assess_content_quality(content: str) -> tuple[float, list[str]]:
    notes = []
    score = 1.0

    if len(content.strip()) < 20:
        score -= 0.3
        notes.append("content too short (<20 chars)")

    if len(content.strip()) > 50000:
        score -= 0.1
        notes.append("content very long (>50K chars)")

    lines = content.strip().split("\n")
    if len(lines) == 1 and len(content.strip()) < 50:
        score -= 0.1
        notes.append("single line, might be too brief")

    if not content.strip():
        score -= 0.5
        notes.append("empty content")

    score = max(0.0, min(1.0, score))
    return score, notes
