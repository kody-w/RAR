---
name: "rappstore-kody-w-thoughtbox"
description: ""
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/thoughtbox", "rar_sha256": "d93b56abcc578d8299df787816142c3d0553a018d45e611ad54ac453bf11933b", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["rapplication", "journal", "local-first", "scratchpad", "has-ui"]}
---

# thoughtbox_agent

Was made as a private journal for your thoughts, but it forgets each one as soon as it has answered

- **Needs:** a place to save, which nothing gives this old version 1.0.0; RAR's newer Thoughtbox 1.0.1, in its stacks, keeps your thoughts itself

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `thoughtbox_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "The action to perform.",
      "enum": [
        "append",
        "list",
        "search",
        "tag",
        "export",
        "import_json",
        "stats",
        "delete"
      ],
      "type": "string"
    },
    "blob": {
      "description": "JSON string to import (for import_json).",
      "type": "string"
    },
    "id": {
      "description": "Entry ID (for delete).",
      "type": "string"
    },
    "limit": {
      "description": "Cap on results (default 50, max 1000).",
      "type": "integer"
    },
    "query": {
      "description": "Substring to search for in entry text.",
      "type": "string"
    },
    "tag": {
      "description": "Tag to filter by (for tag action).",
      "type": "string"
    },
    "tags": {
      "description": "Optional tags for the new entry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "text": {
      "description": "Body of a new entry (for append).",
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

Thoughtbox — a local-first reflection journal rapplication.

Drop this singleton into any standard brainstem (`agents/` directory)
and it auto-discovers. Pair it with `ui/index.html` for the bundled
rapplication; the agent works headless without it too.

State model
-----------
The agent is stateless on disk by default — it routes all reads/writes
through the rapplication workspace API (SPEC §12). Entries live under
the workspace key `entries.json` and are an append-only list of dicts:

    [{"id": "<uuid>", "text": "...", "tags": ["..."], "ts": "<iso8601>"}, ...]

If the host brainstem doesn't expose a workspace, the agent falls back
to an in-memory list scoped to the brainstem process — useful for
quick demos but volatile.

Why local-first
---------------
The whole point: nothing leaves the machine. No network calls, no
telemetry, no central server. Export + import are explicit user
actions that produce/consume a JSON blob the user controls.

## In this folder

`thoughtbox_agent.py` is `@kody-w/thoughtbox` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
