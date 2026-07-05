from ..evidence.citation_builder import build_citation as _
from ..core.database import get_db


def express_uncertainty(question: str) -> str:
    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
    return (
        "I cannot provide a confident answer based on existing knowledge. "
        f"The library has {total} memory record(s), but none sufficiently match your question. "
        "Possible reasons:\n"
        "- The knowledge has not been stored yet.\n"
        "- The search terms did not match existing records.\n"
        "- The knowledge exists but is archived or restricted.\n\n"
        "To add this knowledge, use: biblioteca add"
    )
