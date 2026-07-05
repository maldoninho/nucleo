def build_memory_filter_sql(
    alias: str = "m",
    project_id: str | None = None,
    agent_id: str | None = None,
    memory_type: str | None = None,
    tags: str | None = None,
    status: str | None = "active",
    date_from: str | None = None,
    date_to: str | None = None,
    source_type: str | None = None,
) -> tuple[str, list]:
    prefix = f"{alias}." if alias else ""
    clauses = []
    params = []

    for column, value in (
        ("project_id", project_id),
        ("agent_id", agent_id),
        ("memory_type", memory_type),
        ("status", status),
        ("source_type", source_type),
    ):
        if value is not None:
            clauses.append(f"{prefix}{column} = ?")
            params.append(value)

    for tag in [t.strip().lower() for t in (tags or "").split(",") if t.strip()]:
        clauses.append(f"(',' || replace(lower({prefix}tags), ' ', '') || ',') LIKE ?")
        params.append(f"%,{tag},%")

    if date_from:
        clauses.append(f"{prefix}created_at >= ?")
        params.append(date_from)
    if date_to:
        clauses.append(f"{prefix}created_at <= ?")
        params.append(date_to)

    return " AND ".join(clauses) if clauses else "1=1", params
