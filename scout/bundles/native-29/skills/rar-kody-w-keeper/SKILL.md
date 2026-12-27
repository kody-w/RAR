---
name: "rar-kody-w-keeper"
description: "Keeps the list of everything the person asked for, so nothing is forgotten. Use it whenever someone asks what is open, what is left, what was asked, what was done, or wants to add, close or sort an ask. It is the only source for those answers: never answer them from memory. ask='open': what is not sorted and what is open, oldest first (the AI asks this at the start of every turn). ask='left': the same list in plain words for the person. ask='add': keep a new ask (needs words; from_message when it came from an unsorted message). ask='not_an_ask': mark an unsorted message as not an ask (needs id and why). ask='close': close an ask (needs id and evidence a person can open: a link, a file path, a count from a run; 'done' is refused). ask='note': say what is still left on an open ask (needs id and left). ask='told': the AI says what it did this turn (needs words). ask='weakness': keep a named AI weakness and its remedy (needs words and remedy). ask='by_hand': keep a step the AI did by hand (needs words, and wanted: the agent action it should become). ask='owed': hand steps that are not an agent action yet. ask='became': a hand step is now an agent action (needs id like h2 and evidence). ask='hand_over': the whole open state as one record, for another chat to take over. ask='absorb': take in another Keeper's record (needs source: the path of its record folder or of a hand_over file). ask='decided': keep one decision and its reason in plain words (needs words, and why), so the reasoning outlives the AI's own memory of it. ask='resume': everything an AI needs to carry on with no memory of its earlier thinking (after a sign-in change, a new chat or a summary): the last things told, the decisions and why, open asks, owed hand steps. Changes nothing. It deletes nothing and sends nothing anywhere."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/keeper_agent", "rar_sha256": "06e45d3960d8e9852331efcb9a0358a1069ef18933f881f8157598b5addf8bab", "source_kind": "rar-agent", "source_commit": "22f3608dbb8587c74aa14a82951553ff83fb11df", "version": "1.0.1", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["keeper", "asks", "memory", "handover", "owner"]}
---

# Keeper

Keeps a list of what you asked your AI for, and ticks nothing off without a link, file or number.

- **Needs:** a licence if you use it for business; the part that notes every message by itself isn't in this folder
- **Keeps:** your list, in ~/.owner-keeper/record (or the folder named in KEEPER_HOME)

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"ask": "left"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `keeper_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "ask": {
      "description": "What to do. 'open' when unsure.",
      "enum": [
        "open",
        "left",
        "add",
        "not_an_ask",
        "close",
        "note",
        "told",
        "weakness",
        "by_hand",
        "owed",
        "became",
        "hand_over",
        "absorb",
        "decided",
        "resume"
      ],
      "type": "string"
    },
    "evidence": {
      "description": "For close: what a person can open to see it is finished: a link, a file path, or a count from a run.",
      "type": "string"
    },
    "from_message": {
      "description": "For add: the unsorted message id (like m12) this ask came from, so it counts as sorted.",
      "type": "string"
    },
    "id": {
      "description": "An ask id like a3, or an unsorted message id like m12.",
      "type": "string"
    },
    "left": {
      "description": "For note: what is still left to do on this ask, in plain words.",
      "type": "string"
    },
    "limit": {
      "description": "For open and left: how many to show. Default 12.",
      "type": "integer"
    },
    "remedy": {
      "description": "For weakness: what now stops it (for example: a hook that asks the Keeper every turn).",
      "type": "string"
    },
    "source": {
      "description": "For absorb: the path of another Keeper's record folder, or of a file made by hand_over.",
      "type": "string"
    },
    "wanted": {
      "description": "For by_hand: the agent action this hand step should become, in plain words.",
      "type": "string"
    },
    "why": {
      "description": "For not_an_ask: why this message asks for nothing (for example: a thank you, or a go-ahead for an ask already kept).",
      "type": "string"
    },
    "words": {
      "description": "For add: the ask in the person's own words. For told: what was done this turn. For weakness: its name.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Keeper: holds everything the person asked for, so the AI doing the work cannot forget it.

Why it exists: an AI in a long chat forgets older asks when a newer job is in hand, and then says "done" from memory.
The remedy is to keep the list OUTSIDE the AI, in a Brainstem the AI must ask every turn and the person can ask too.

The record is plain files in one folder (KEEPER_HOME, default: the brainstem data folder, keeper/):
  inbox.jsonl   every message the person typed, word for word, written by a hook the moment it is sent (never by the AI)
  asks.json     the asks: open or closed, the evidence that closed each, and what the AI said it did each turn

Rules the AI cannot talk its way around:
  - a message the AI has not sorted counts as OPEN. Sorting is: add it as an ask, or mark it not an ask with a reason.
  - an ask closes only with evidence a person can open (a link, a file, a count from a run). "done" is not evidence.
  - nothing is ever deleted. A closed ask stays, with its evidence.

Taking work over: "hand_over" gives the whole open state as one record; "absorb" takes another Keeper's record in, so a
new chat picks up another chat's work with nothing lost. Work the AI did by hand is kept with "by_hand" until it
"became" an agent's action: the count of hand steps still owed may only go down.

One file, standard library only. It knows nothing about who calls it.

## In this folder

`keeper_agent.py` is `@kody-w/keeper_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
