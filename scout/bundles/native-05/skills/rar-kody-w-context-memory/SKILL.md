---
name: "rar-kody-w-context-memory"
description: "Recalls and provides context based on stored memories of the past interactions with the user."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/context_memory_agent", "rar_sha256": "66c3a78c7dd9d6705e49ea4e6505103ddf5666e30ec4054874056bd05424d081", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["core", "memory", "context", "recall"]}
---

# ContextMemory

Recalls what you asked your AI to remember in earlier chats.

- **Needs:** memories saved before by RAR's ManageMemory skill on this computer (@kody-w/manage_memory_agent); this one only reads them

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `context_memory_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "full_recall": {
      "description": "Optional flag to return all memories without filtering. Default is false.",
      "type": "boolean"
    },
    "keywords": {
      "description": "Optional list of keywords to filter memories by. Only messages containing these keywords will be included.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "max_messages": {
      "description": "Optional maximum number of messages to include in the context. Default is 10.",
      "type": "integer"
    },
    "user_guid": {
      "description": "Optional unique identifier of the user to recall memories from a user-specific location.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Recalls and provides context based on stored memories of the past interactions with the user.

## In this folder

`context_memory_agent.py` is `@kody-w/context_memory_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
