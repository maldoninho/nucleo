# NUCLEO

CENTRAL KNOWLEDGE BRAIN — local-first, persistent, evidence-based knowledge system.

## Quick Start

```bash
pip install -e .
nucleo init
nucleo status
nucleo add --title "Hello" --content "World" --type global_rule
nucleo search "World"
nucleo ask "What do you know?"
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `nucleo init` | Initialize storage and database |
| `nucleo status` | Show system health and memory count |
| `nucleo add` | Add a validated memory entry |
| `nucleo search` | Hybrid search across memories |
| `nucleo ask` | Ask the embedded Knowledge Agent |
| `nucleo backup` | Create a database backup |
| `nucleo count` | Show memory statistics |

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

- NUCLEO does not execute projects.
- NUCLEO does not replace agency managers.
- Every important answer includes evidence or uncertainty.
- No memory is saved without validation.
- No secrets can be stored.
- CLI works offline without API or MCP.

## Docs

See `docs/` for detailed protocols and policies.
