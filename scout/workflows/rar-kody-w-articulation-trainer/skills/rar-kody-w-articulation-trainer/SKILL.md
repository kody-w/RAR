---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, carries your progress inside its own file, and opens a one-tap, 3 minute practice game."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "5c311d248e7c4e51809663552dd188e69972e881e454744164111c71ab25dbf3", "source_kind": "rar-agent", "source_commit": "55cbfeb03a528ca06ac6e28b695560961e39842f", "version": "1.2.0", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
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
      "description": "Set it when the person names one. Default: the next level.",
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
      "description": "Session length, 3 to 30. Default 3.",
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
  "I have a break"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. The "app" is a 3 minute game: tap
the mouth, say the word, tap when it is clear. It picks the sound, levels you up and
stops by itself. The agent coaches 20 sounds in chat and reads the same log.

This file carries your practice: each logged round is written into the SAVED line
below, in the installed copy. Hot-load that copy anywhere and your progress and game
come with it. So a used file is personal: share the catalog's copy, not yours.

A second copy of the log, and the page, live in $BRAINSTEM_DATA_DIR/articulation_trainer,
else ~/.brainstem/articulation_trainer. The two are always joined, by round.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.

## In this folder

`articulation_trainer_agent.py` is `@kody-w/articulation_trainer_agent` 1.2.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
