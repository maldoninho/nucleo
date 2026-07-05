# BIBLIOTECA SPEC

Version: 0.1.0  
Type: CENTRAL KNOWLEDGE BRAIN  
Status: active

## Mission

BIBLIOTECA is a local-first, persistent, auditable, searchable, evidence-based knowledge system. It does not execute projects. It is the single source of truth for all knowledge used by agents, agencies, and tools.

## Core Capabilities

1. Store 15 memory types validated and deduplicated
2. Search via metadata filtering, FTS5, local vector, and hybrid
3. Answer questions through an embedded Knowledge Agent
4. Reject secrets, low-quality content, and duplicates
5. Serve via CLI (required), API (optional), MCP (optional)
6. Work offline with no internet dependency
7. Cite sources and declare uncertainty when evidence is lacking

## Architecture

```
CLI / API / MCP / Inbox
        |
  Knowledge Agent
        |
 Memory Pipeline
  (validate → hash → dedup → chunk → store)
        |
 SQLite + FTS5 + Vector + Evidence + Logs
```

## Memory Types

global_rule, project_context, agent_learning, approved_pattern, failure_record, correction_record, prompt_version, tool_usage, research_source, decision_log, evidence_record, user_preference, security_note, workflow_note, reusable_template

## Status Values

active, archived, low_confidence, rejected, private, global, pending_review
