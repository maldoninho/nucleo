# AGENT CONNECTION PROTOCOL

## How an agent connects to NUCLEO

1. Import `nucleo.memory.memory_router` or use CLI
2. Store learnings via `ingest_memory()` with `agent_id` set
3. Ask questions via `ask()` or CLI `nucleo ask`
4. Register agent identity in `agents` table

## Agent Memory Conventions

```python
from nucleo.memory.ingestion import ingest_memory
from nucleo.agent.knowledge_agent import ask
from nucleo.memory.memory_router import route_query

# Store
ingest_memory({
    "title": "Learning",
    "content": "...",
    "memory_type": "agent_learning",
    "agent_id": "agent-name",
    "project_id": "project-id",
})

# Ask
result = ask("question", project_id="project-id")
print(result["answer"])

# Search
results = route_query("query", agent_id="agent-name")
```
