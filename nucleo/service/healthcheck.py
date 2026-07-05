from ..core.database import health, get_db
from ..memory.memory_router import count_memories


def full_health() -> dict:
    db = health()
    try:
        counts = count_memories()
    except Exception as e:
        counts = {"error": str(e)}

    return {
        "database": db,
        "memories": counts,
        "version": "0.1.0",
    }
