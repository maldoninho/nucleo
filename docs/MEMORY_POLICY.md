# MEMORY POLICY

## Ingestion Pipeline

Every memory passes through:

1. Normalize input
2. Detect secrets — reject if found
3. Validate type, status, source_type — reject if invalid
4. Compute SHA-256 hash
5. Check duplicate by hash — reject if exists
6. Assess content quality — reject if score < 0.3
7. Insert into `memories` table (transaction)
8. Create chunks in `memory_chunks`
9. Update FTS index (via trigger)
10. Log event in `memory_events`

## Quality Rules

- Content shorter than 20 characters is penalized
- Single-line content under 50 characters is flagged
- Empty content is rejected
- Quality score must be >= 0.3 to save

## Status Rules

- All memories start as "active"
- Rejected memories are never saved
- Archived memories are still searchable but deprioritized
- "private" status restricts search to same project_id

## Update Rules

- Memories are never hard-deleted (status changes)
- Each change increments version
- updated_at is refreshed on change
- Events are append-only
