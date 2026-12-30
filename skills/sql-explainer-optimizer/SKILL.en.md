---
name: sql-explainer-optimizer
description: "Read-only SQL assistant for AI agents: builds a safe SELECT from a schema (DDL, table list) and a natural-language question. Use when a schema and a question are available. Keywords: sql, query, select, schema, sqlite."
license: MIT
---

# SQL Assistant

Builds SQL from a database schema and a question. Runs locally, no API keys.

## When to use

- A DDL/schema and a question are available: "how many paid orders per city".
- You must prove that a query against an unknown database changes nothing.
- An agent is about to run `UPDATE`/`DELETE`/`DROP` on a foreign table — build a read-only SELECT first.

## How to use

```bash
npx sql-explainer-optimizer-spru --schema schema.sql --question "How many paid orders per city?" --execute
npx sql-explainer-optimizer-spru --demo
```

| Flag | Meaning |
|---|---|
| `--schema <file>` | DDL, table list or CSV |
| `--question "<text>"` | natural-language question |
| `--dialect sqlite\|postgres` | SQL dialect |
| `--format sql\|explain\|json` | output format |
| `--execute` | run the SELECT on a temporary SQLite database |

## Rules

- Read-only: only `SELECT` is generated, mutations are rejected.
- An ambiguous question returns `needs_clarification` instead of a guess.
- No network access; execution happens on a temporary local database.

## Permissions

- **Read:** only the input passed by the caller and files named in explicit arguments;
- **Write:** none — the skill writes nothing to disk;
- **Network:** disabled — the skill makes no network calls and needs no API keys;
- **Delete:** none — nothing is deleted;
- **External programs:** none.
- **Secrets:** never read and never logged;
- **Outside the given file:** nothing is changed, system directories are never read.
