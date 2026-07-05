RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "evidence": {"type": "array"},
        "sources": {"type": "array"},
        "uncertain": {"type": "boolean"},
    },
}


def validate_response(response: dict) -> bool:
    if "answer" not in response:
        return False
    if "evidence" not in response:
        return False
    if "sources" not in response:
        return False
    if "uncertain" not in response:
        return False
    return True
