from .config import Config


def can_research() -> bool:
    return Config.allow_external_research


def can_write_memory(project_id: str | None = None) -> bool:
    return True


def can_read_project(project_id: str | None) -> bool:
    return True


def can_access_api() -> bool:
    return True
