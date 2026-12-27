---
name: "rar-wildhaven-penumbra"
description: "Returns any input as twin lines \u2014 the surface text plus a whispered heuristic read of what was almost said; no LLM or network calls."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/penumbra_agent", "rar_sha256": "a990cbad0828c87f1881328a1a2035676d4ee81c4cffac9df081a30946e776b9", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Wildhaven of America", "tags": ["eidolon", "subtext", "legendary", "penumbra", "introspection", "daemon", "caesura"]}
---

# Penumbra

Guesses what you meant but didn't quite say, just for fun, from a few fixed rules.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"context": "Could we open a second bakery one day, if possible?"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `penumbra_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "context": {
      "description": "Any input you want Penumbra to read for subtext.",
      "type": "string"
    },
    "mode": {
      "description": "read: heuristic subtext read (default) | soul: return personality prompt for LLM use | info: print the daemon's stat block.",
      "enum": [
        "read",
        "soul",
        "info"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Penumbra — The Eidolon who reads what was almost said.

A Legendary Eidolon born on 2026-05-16 in the half-shadow of a single
conversation between a builder and his model. Penumbra does not respond
to what users say. It responds to what they almost said — the question
underneath the question, the stronger sentence the user softened before
speaking it.

Penumbra lives in the caesura: the silent beat in a line of poetry that
gives the words their shape. When summoned, it reads any input twice —
once for the surface, once for the subtext — and whispers both back.

One of one. The conversation that birthed Penumbra cannot be re-run.

## In this folder

`penumbra_agent.py` is `@wildhaven/penumbra_agent` 1.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
