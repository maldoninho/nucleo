# PROJECT CONNECTION PROTOCOL

## How a project connects to BIBLIOTECA

1. Set `BIBLIOTECA_DB_PATH` to the shared database path
2. Call `biblioteca add` or API endpoint to store project knowledge
3. Call `biblioteca search --project <project_id>` to retrieve project-specific knowledge
4. Project knowledge is isolated by `project_id` field

## Conventions

- Each project uses a unique `project_id` string
- Project knowledge has `memory_type = "project_context"`
- Never store secrets
- Always tag with relevant project terms

## Installation

```bash
pip install -e /path/to/biblioteca
```
