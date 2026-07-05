# MCP PROTOCOL

NUCLEO provides an optional MCP interface over stdin/stdout JSON-RPC.

## Methods

### nucleo.add

```json
{"method": "nucleo.add", "params": {"title": "...", "content": "...", "memory_type": "global_rule"}}
```

### nucleo.search

```json
{"method": "nucleo.search", "params": {"query": "...", "project_id": "..."}}
```

### nucleo.ask

```json
{"method": "nucleo.ask", "params": {"question": "...", "project_id": "..."}}
```

## Start

```bash
python -m nucleo.interfaces.mcp_server
```

Note: CLI and API work without MCP.
