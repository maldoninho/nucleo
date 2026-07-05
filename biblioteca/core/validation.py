from .models import validate_memory_type, validate_status, validate_source_type


def validate_memory_entry(entry: dict) -> list[str]:
    errors = []
    required = ["title", "content", "memory_type"]
    for field in required:
        if not entry.get(field):
            errors.append(f"'{field}' is required")

    if errors:
        return errors

    try:
        validate_memory_type(entry["memory_type"])
    except ValueError as e:
        errors.append(str(e))

    try:
        validate_status(entry.get("status", "active"))
    except ValueError as e:
        errors.append(str(e))

    try:
        validate_source_type(entry.get("source_type", "manual"))
    except ValueError as e:
        errors.append(str(e))

    return errors
