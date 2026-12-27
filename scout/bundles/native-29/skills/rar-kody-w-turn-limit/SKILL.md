---
name: "rar-kody-w-turn-limit"
description: "Shows or changes how many agent calls this Brainstem allows in one turn (it starts at three). Use action=set with `to` ONLY when the person asks for more calls in a turn; action=undo puts it back to three. It changes one number in this device's own Brainstem file and takes effect on the next turn."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/turn_limit_agent", "rar_sha256": "6e063eddc8ff3330e2c172b5a3caad1be9c0d9d6dd1bbb6f90b8cfa5c737d49f", "source_kind": "rar-agent", "source_commit": "ff42d4d7711d2815ab41eb44ab8a8968448a244a", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["limit", "turn", "settings", "brainstem"]}
---

# TurnLimit

Lets your Brainstem take more than three steps for one answer, up to 25, and can undo it.

- **Needs:** a Brainstem on this computer, with this skill's folder put beside its brainstem.py; a restart after a change; a licence for business use
- **Keeps:** a copy of the Brainstem's file as it was, in the Brainstem's own folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "look"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `turn_limit_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "look: the limit now. set: change it. undo: back to three.",
      "enum": [
        "look",
        "set",
        "undo"
      ],
      "type": "string"
    },
    "to": {
      "description": "For set: the new number of agent calls in one turn, 3 to 25.",
      "type": "integer"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

TurnLimit: raise how many agent calls this Brainstem allows in one turn.

A Brainstem allows three agent calls in one turn. By design that number is written in the Brainstem's own file
(brainstem.py), and the copy on your device is yours: when a job needs more, the number in YOUR copy is changed.
This agent does exactly that and nothing else: it changes that one number, in the two places it appears, keeps the
original file beside it, and can put it back in one step. The public Brainstem everyone installs from is never touched.

    {"action": "look"}              what the limit is now
    {"action": "set", "to": 8}      change it (3 to 25); only when the person asks for more
    {"action": "undo"}              back to three; the file is then byte for byte the original

It takes effect on the next turn (a Brainstem running as a server needs a restart). If the file does not look
exactly as expected, nothing is changed. Self-test: python3 turn_limit_agent.py --self-test

## In this folder

`turn_limit_agent.py` is `@kody-w/turn_limit_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
