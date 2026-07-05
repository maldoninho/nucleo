from datetime import datetime


def rerank(results: list[dict]) -> list[dict]:
    now = datetime.now()

    def score(r):
        s = r.get("reliability_score", 0.5) * 0.4
        s += r.get("importance_score", 0.5) * 0.3
        s += r.get("usefulness_score", 0.5) * 0.2
        last_used = r.get("last_used_at", "")
        if last_used:
            try:
                days = (now - datetime.strptime(last_used, "%Y-%m-%d %H:%M:%S")).days
                recency = max(0, 1 - days / 365)
                s += recency * 0.1
            except (ValueError, TypeError):
                pass
        return s

    results_sorted = sorted(results, key=score, reverse=True)
    return results_sorted
