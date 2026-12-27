---
name: "rappstore-rapp-toaster"
description: "Convert a capability between agent.py, SKILL.md, openclaw and openrappter without losing fidelity; toast a raw SKILL.md so it gains a typed contract and can be measured; or soak it to prove it does not drift across conversion routes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/toaster", "rar_sha256": "d4d540104c288152b2761b7890aaf263e58af286acaf702d09422b6f3f198e16", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["skills", "portability", "drift", "conversion", "local-first", "singleton"]}
---

# toaster_agent

Turns a skill for one AI into the file another AI takes: SKILL.md, agent.py, OpenClaw or OpenRappter

- **Keeps:** the new file, next to yours; the action toast writes into your own file, so keep a copy

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "convert", "path": "SKILL.md", "to": "agent", "out": "example/converted_agent.py"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `toaster_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "toast",
        "inspect",
        "convert",
        "soak"
      ],
      "type": "string"
    },
    "out": {
      "description": "For convert: output path. Defaults beside the source.",
      "type": "string"
    },
    "path": {
      "description": "The capability file (SKILL.md or *_agent.py).",
      "type": "string"
    },
    "to": {
      "description": "For convert: the target format.",
      "enum": [
        "agent",
        "skill",
        "openclaw",
        "openrappter",
        "rci"
      ],
      "type": "string"
    }
  },
  "required": [
    "action",
    "path"
  ],
  "type": "object"
}
```

## From its maker

Toaster — carry a capability between agent formats without losing it.

A PORT, not a reimplementation. The entire upstream kody-w/rapp-toaster
implementation is carried verbatim; only the entry point changed. A
reimplementation drifts from its original the first time either side is
touched, and then you have two tools that disagree and no way to tell which is
right.

    toast     raw SKILL.md has no canonical form, so nothing can be measured
              against it. Toasting derives the deterministic layer the prose
              actually evidences, and anchors it.
    inspect   what survives a conversion, layer by layer
    convert   project into agent.py / SKILL.md / openclaw / openrappter / rci
    soak      prove it does not drift -- path independence across five routes

Local only. No network, no credentials.

## In this folder

`toaster_agent.py` is `@rapp/toaster` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
