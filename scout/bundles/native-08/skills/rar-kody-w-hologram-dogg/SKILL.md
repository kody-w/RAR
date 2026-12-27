---
name: "rar-kody-w-hologram-dogg"
description: "Lists the public RAR hologram DOGG channel and asks a local RAPP Zoo to summon a named, hash-verified character or data projection. Downloads data only; the zoo owns the sandboxed renderer."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/hologram_dogg", "rar_sha256": "d4ad3769e2ef14bdef527072bdda1f2d126905bfbe52f30e74ba72ca953c11ee", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "Kody Wildfeuer", "tags": ["hologram", "dogg", "rar", "rapp-zoo", "three-js", "summon"]}
---

# HologramDOGG

Lists three ready-made 3D holograms and shows the one you pick in the RAPP Zoo program.

- **Needs:** the internet for the list; to show one, the RAPP Zoo program running on this computer

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `hologram_dogg_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "List, dimension-match, catch one DOGG, or inspect local bottles.",
      "enum": [
        "list",
        "match",
        "summon",
        "status"
      ],
      "type": "string"
    },
    "frame_json": {
      "description": "Optional RAPP frame whose payload supplies match dimensions.",
      "type": "string"
    },
    "hologram_id": {
      "description": "RAR DOGG id, for example holo-avatar.",
      "type": "string"
    },
    "query": {
      "description": "Natural-language dimensions to match against cached bottles.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

List and summon data-only hologram DOGGs through a local RAPP Zoo.

## In this folder

`hologram_dogg_agent.py` is `@kody-w/hologram_dogg` 1.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
