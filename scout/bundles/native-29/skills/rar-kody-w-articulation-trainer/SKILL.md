---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, carries your scores and next level inside its own file, and opens a record-and-compare trainer page."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "e34b58b6286a13da990611273c335db1c7cac25e810d8458c7dc5393e0a98ebd", "source_kind": "rar-agent", "source_commit": "bd9eba12772a5bb98267993e781f07f726fe668e", "version": "1.1.0", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
---

# Articulation Trainer

Trains clearer English pronunciation with drills and tongue twisters, which you score yourself.

- **Needs:** a fresh copy of this folder after each saved score: saving changes its own file, and the changed file no longer starts here
- **Keeps:** your scores, in ~/.brainstem/articulation_trainer and in the skill's own file

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "session", "sound": "r", "minutes": 5}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `articulation_trainer_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Default: session. To open the trainer, use app.",
      "enum": [
        "session",
        "sounds",
        "lesson",
        "check",
        "log",
        "progress",
        "app",
        "save",
        "import",
        "reset"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "reset: leave out at first. The answer names a number; send it only after the person then says yes.",
      "type": "integer"
    },
    "correct": {
      "description": "log: tries that sounded right.",
      "type": "integer"
    },
    "data": {
      "description": "import: the text copied from the trainer page.",
      "type": "string"
    },
    "heard": {
      "description": "check: the dictation transcript, unedited.",
      "type": "string"
    },
    "level": {
      "description": "Default: the next level from the log.",
      "enum": [
        "syllables",
        "words",
        "phrases",
        "sentences",
        "twister"
      ],
      "type": "string"
    },
    "minutes": {
      "description": "Session length, 3 to 30. Default 5.",
      "type": "integer"
    },
    "position": {
      "description": "Where the sound sits in a word.",
      "enum": [
        "initial",
        "medial",
        "final"
      ],
      "type": "string"
    },
    "sound": {
      "description": "One of: . th is think, dh is this. Use endings for mumbling or general clarity. log: the sound just practiced in this chat.",
      "type": "string"
    },
    "target": {
      "description": "check: the line the person meant to say.",
      "type": "string"
    },
    "total": {
      "description": "log: tries in all.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Articulation Trainer: practice saying English speech sounds clearly.

Ask things like:
  "Give me a five minute articulation warm-up"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. It holds:
  * a drill bank: 20 targets, each with a placement cue, syllables, words by
    position, phrases, a sentence, a tongue twister and sound-alike pairs;
  * a practice log (JSON) that decides when to move up a level;
  * a trainer page (action="app"): one offline HTML file with a model voice,
    record-and-compare, scoring, and a copyable result the agent can import.

This file carries your practice. After every logged round the agent writes your
rounds into the SAVED line below, in the installed copy of this file. Hot-load that
copy in any other chat or Brainstem and your levels, history and trainer page come
with it. So the file is personal once used: share the catalog's copy, not yours.

A second copy of the log and the trainer page live in
$BRAINSTEM_DATA_DIR/articulation_trainer when that is set, else
~/.brainstem/articulation_trainer. Updating the agent keeps your practice, because
the two copies are always joined, by round.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.

## In this folder

`articulation_trainer_agent.py` is `@kody-w/articulation_trainer_agent` 1.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
