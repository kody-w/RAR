---
name: "rar-kody-w-journal-recall"
description: "Look up earlier conversations with this Brainstem from the owner's own journal: 'what did I ask about X', 'what did we say last Tuesday', 'find the answer about Y' (action recall, with query and optional since/until dates). Also 'stop logging' / 'pause the journal' (pause_logging), 'start logging again' (resume_logging), and 'are you keeping the log?' (status)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/journal_recall_agent", "rar_sha256": "f6358978b97b93606c74b987803dfc099f42e3ff143825040616102d5f8201bf", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["journal", "memory", "history", "search", "recall"]}
---

# Journal Recall

Finds what you and your AI said before about a topic, in a journal kept on your computer.

- **Needs:** the Brainstem Journal, a program that keeps the record and that nobody has published, so it finds nothing today
- **Keeps:** only an empty file, ~/.brainstem/journal/paused, when you ask it to pause

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "status"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `journal_recall_agent.py`: it is the whole skill.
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
        "recall",
        "pause_logging",
        "resume_logging",
        "status"
      ],
      "type": "string"
    },
    "n": {
      "description": "for recall: how many matches (default 10)",
      "type": "integer"
    },
    "query": {
      "description": "for recall: the words to look for (topic, name, phrase)",
      "type": "string"
    },
    "since": {
      "description": "for recall: ISO date or datetime, e.g. 2026-11-01",
      "type": "string"
    },
    "until": {
      "description": "for recall: ISO date or datetime",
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

Journal Recall — ask your Brainstem what you two said before, from the record you own.

"What did I ask about the Peru trip?", "what did we say last Tuesday?", "stop logging for a while", "are you
keeping the log?" The answers come from the Brainstem Journal on this device (the sidecar on :7074, fed by the
journal_tap grail layer). Nothing leaves the device; the agent only reads the journal's search door.

## In this folder

`journal_recall_agent.py` is `@kody-w/journal_recall_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
