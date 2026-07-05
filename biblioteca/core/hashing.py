import hashlib


def hash_content(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def hash_memory_entry(title: str, content: str, memory_type: str, project_id: str = "global") -> str:
    raw = f"{memory_type}|{project_id}|{title}|{content}"
    return hash_content(raw)
