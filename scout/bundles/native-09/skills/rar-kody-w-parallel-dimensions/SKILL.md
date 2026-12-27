---
name: "rar-kody-w-parallel-dimensions"
description: "Tracks independent what-if branches, detects conflicting assertions, and merges only compatible dimensions using an append-only local record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/parallel_dimensions_agent", "rar_sha256": "d1e6ed9c0a69f581b705a4e8ee01440d5a0e3b5ad9efa9a78fcd156eb4ac1aad", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["planning", "what-if", "branches", "append-only", "offline"]}
---

# Parallel Dimensions

Keeps your what-if plans side by side and tells you where two of them clash.

- **Keeps:** your plans, in ~/.rapp/agent_data/parallel_dimensions.jsonl; nothing in it is ever deleted

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `parallel_dimensions_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "about": {
      "type": "string"
    },
    "action": {
      "enum": [
        "branch",
        "explore",
        "compatible",
        "merge",
        "amend",
        "show",
        "list"
      ],
      "type": "string"
    },
    "assertions": {
      "type": "object"
    },
    "dimension": {
      "type": "string"
    },
    "other": {
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "step": {
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

Parallel Dimensions — append-only what-if branches with deterministic merging.

## In this folder

`parallel_dimensions_agent.py` is `@kody-w/parallel_dimensions_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
