# AGENT CONNECTION PROTOCOL

## How an agent connects to BIBLIOTECA

1. Import `biblioteca.memory.memory_router` or use CLI
2. Store learnings via `ingest_memory()` with `agent_id` set
3. Ask questions via `ask()` or CLI `biblioteca ask`
4. Register agent identity in `agents` table

## Agent Memory Conventions

```python
from biblioteca.memory.ingestion import ingest_memory
from biblioteca.agent.knowledge_agent import ask
from biblioteca.memory.memory_router import route_query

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
