# MCP PROTOCOL

BIBLIOTECA provides an optional MCP interface over stdin/stdout JSON-RPC.

## Methods

### biblioteca.add

```json
{"method": "biblioteca.add", "params": {"title": "...", "content": "...", "memory_type": "global_rule"}}
```

### biblioteca.search

```json
{"method": "biblioteca.search", "params": {"query": "...", "project_id": "..."}}
```

### biblioteca.ask

```json
{"method": "biblioteca.ask", "params": {"question": "...", "project_id": "..."}}
```

## Start

```bash
python -m biblioteca.interfaces.mcp_server
```

Note: CLI and API work without MCP.
