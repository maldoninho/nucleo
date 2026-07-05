MEMORY_TYPES = frozenset({
    "global_rule", "project_context", "agent_learning", "approved_pattern",
    "failure_record", "correction_record", "prompt_version", "tool_usage",
    "research_source", "decision_log", "evidence_record", "user_preference",
    "security_note", "workflow_note", "reusable_template",
})

STATUS_VALUES = frozenset({
    "active", "archived", "low_confidence", "rejected", "private", "global", "pending_review",
})

SOURCE_TYPES = frozenset({
    "manual", "cli", "api", "mcp", "inbox", "agent", "research", "import",
})


def validate_memory_type(t: str):
    if t not in MEMORY_TYPES:
        raise ValueError(f"Invalid memory_type: {t}. Allowed: {sorted(MEMORY_TYPES)}")


def validate_status(s: str):
    if s not in STATUS_VALUES:
        raise ValueError(f"Invalid status: {s}. Allowed: {sorted(STATUS_VALUES)}")


def validate_source_type(s: str):
    if s not in SOURCE_TYPES:
        raise ValueError(f"Invalid source_type: {s}. Allowed: {sorted(SOURCE_TYPES)}")
