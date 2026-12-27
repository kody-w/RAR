---
name: "rar-discreetrappers-dynamics-crud"
description: "Performs CRUD operations on Dynamics 365 entities (accounts, contacts, opportunities, leads, tasks, activities). Handles disambiguation when multiple records match a query by asking clarifying questions and learning user preferences."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/dynamics_crud_agent", "rar_sha256": "5ecb7c5df541c3659764417cb7cc0122fec1954583390881e4e9fee7bea60e3a", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["integrations", "dynamics-365", "crm", "crud", "microsoft"]}
---

# DynamicsCRUD

Shows how you could look up and change Dynamics sales records by chat, with made-up customers.

- **Keeps:** the customer you picked, in ~/.rapp/storage, only when a user_guid is given with it

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "search", "entity_type": "account", "query": "Contoso"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `dynamics_crud_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "data": {
      "description": "Data to create or update (field-value pairs)",
      "type": "object"
    },
    "disambiguation_choice": {
      "description": "User's choice when disambiguating (1-based index)",
      "type": "integer"
    },
    "entity_type": {
      "description": "The Dynamics 365 entity type",
      "enum": [
        "account",
        "contact",
        "opportunity",
        "lead",
        "task",
        "phonecall",
        "email",
        "appointment"
      ],
      "type": "string"
    },
    "operation": {
      "description": "The CRUD operation to perform",
      "enum": [
        "create",
        "read",
        "update",
        "delete",
        "search",
        "disambiguate"
      ],
      "type": "string"
    },
    "query": {
      "description": "Search query or entity name to find (e.g., 'Contoso', 'Q1 Enterprise Deal', 'SPS-2026-0142')",
      "type": "string"
    },
    "record_id": {
      "description": "Specific record ID for update/delete operations",
      "type": "string"
    },
    "user_guid": {
      "description": "User identifier for preference storage",
      "type": "string"
    }
  },
  "required": [
    "operation",
    "entity_type"
  ],
  "type": "object"
}
```

## From its maker

Dynamics 365 CRUD Agent - Entity Operations with Disambiguation

This agent handles Create, Read, Update, Delete operations against Dynamics 365
with built-in disambiguation when multiple records match a query.

## In this folder

`dynamics_crud_agent.py` is `@discreetRappers/dynamics_crud_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
