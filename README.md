# BIBLIOTECA

CENTRAL KNOWLEDGE BRAIN — local-first, persistent, evidence-based knowledge system.

## Quick Start

```bash
pip install -e .
biblioteca init
biblioteca status
biblioteca add --title "Hello" --content "World" --type global_rule
biblioteca search "World"
biblioteca ask "What do you know?"
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `biblioteca init` | Initialize storage and database |
| `biblioteca status` | Show system health and memory count |
| `biblioteca add` | Add a validated memory entry |
| `biblioteca search` | Hybrid search across memories |
| `biblioteca ask` | Ask the embedded Knowledge Agent |
| `biblioteca backup` | Create a database backup |
| `biblioteca count` | Show memory statistics |

## Architecture

```
CLI / API / MCP / Inbox
        ┃
  Knowledge Agent
        ┃
 Memory Pipeline (validate → hash → dedup → chunk → store)
        ┃
 SQLite + FTS5 + Vector + Evidence + Logs
```

## Rules

- BIBLIOTECA does not execute projects.
- BIBLIOTECA does not replace agency managers.
- Every important answer includes evidence or uncertainty.
- No memory is saved without validation.
- No secrets can be stored.
- CLI works offline without API or MCP.

## Docs

See `docs/` for detailed protocols and policies.
