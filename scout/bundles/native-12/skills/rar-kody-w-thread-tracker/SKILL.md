---
name: "rar-kody-w-thread-tracker"
description: "Routes remarks into durable local topic threads, lists open work, and parks or closes threads without deleting their history."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/thread_tracker_agent", "rar_sha256": "c6768a7a25c21f3047e8cb47a96528f83f126742bdbafb9f13e4df4ebb30aad5", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["threads", "notes", "routing", "append-only", "offline"]}
---

# Thread Tracker

Keeps track of loose ends you mention, sorted by topic, and shows which are still open.

- **Keeps:** your loose ends, in ~/.rapp/agent_data/thread_tracker.jsonl

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "place", "text": "Call Maria back about the wedding cake before Friday"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `thread_tracker_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "enum": [
        "place",
        "open",
        "list",
        "topics",
        "close",
        "park",
        "show"
      ],
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "text": {
      "type": "string"
    },
    "thread": {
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

Thread Tracker — local append-only topic routing that keeps work from getting lost.

## In this folder

`thread_tracker_agent.py` is `@kody-w/thread_tracker_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
