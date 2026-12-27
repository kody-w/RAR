---
name: "rar-kody-w-replay"
description: "Make a shared chat file run on this Brainstem: 'load' fetches the exact agent versions the file points to (checked by fingerprint) so they are usable from the next message; 'unload' removes them again; 'status' lists them."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/replay_agent", "rar_sha256": "337b4b6d960fbe4a96a89547311f090d1b621befec25974c588779075654d974", "source_kind": "rar-agent", "source_commit": "58a7c49b68d8b93db5f30657f0a6a5afdcc087c3", "version": "0.1.0", "author": "kody-w", "tags": ["replay", "chat-file", "pointer", "hotload", "share"]}
---

# Replay

Gives your Brainstem the exact skills a shared chat file used, and takes them out again.

- **Needs:** a Brainstem that runs this file from its own agents folder; run here, the skills only land in this folder, where nothing uses them
- **Keeps:** the skills it fetches and a list of them, in this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "status"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `replay_agent.py`: it is the whole skill.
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
        "load",
        "unload",
        "status"
      ],
      "type": "string"
    },
    "file": {
      "description": "For load: full path of the chat or room file.",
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

Replay: make a shared chat file run here. A room or chat file carries pointers (catalog guid + fingerprint per agent
file) instead of copies of agents. Dropped into any Brainstem's agents/ folder, this one file fetches each pointed version
from the catalog, checks its fingerprint, and hot loads it; 'unload' removes exactly what it loaded. The kernel is untouched.
Lessons paid by others: npm/PyPI lockfiles (install by exact hash, never 'latest'); Docker pulls by digest; and the xz
backdoor (2024): never run a fetched file whose fingerprint was not checked first.
Catalogs, tried in order: REPLAY_CATALOG (this device's, a folder or https base; layout <guid>/<first 8 of sha256>.py), then the
public RAR version store (REPLAY_PUBLIC; layout versions/@publisher/<slug>/<first 12 of sha256>.py).

## In this folder

`replay_agent.py` is `@kody-w/replay_agent` 0.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
