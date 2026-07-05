# API PROTOCOL

BIBLIOTECA provides an optional HTTP API. Default port: 8090.

## Endpoints

### GET /status

Returns database health and memory count.

### GET /health

Returns database health.

### POST /memory

Body: `{"title", "content", "memory_type", "project_id?", "tags?"}`
Returns: `{"success", "memory_id", "hash", "chunks"}`

### POST /search

Body: `{"query", "project_id?", "memory_type?", "tags?", "strategy?", "limit?"}`
Returns: array of memory records

### POST /ask

Body: `{"question", "project_id?", "allow_external?"}`
Returns: `{"answer", "evidence", "sources", "uncertain"}`

## Start

```bash
python -m biblioteca.interfaces.api
```

Note: CLI works without API running.
