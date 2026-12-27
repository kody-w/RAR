---
name: "rappstore-kody-w-rapp-voice-singleton"
description: "Local hold-to-talk dictation. Speech recognition runs on-device via whisper.cpp; audio never leaves the machine. Actions: doctor, dictionary, add_term, stats, process."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-voice-singleton", "rar_sha256": "39028adae65b34b524fc615ca4bb7a135d4bf5720c7a5bccb51328891f52b398", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.1.1", "author": "@kody-w", "tags": ["dictation", "speech", "whisper", "local-first", "privacy"]}
---

# rapp_voice_agent

Checks the RAPP Voice dictation app on your Mac, teaches it your words, and tidies text the way it does

- **Needs:** the free RAPP Voice app for macOS 14 or newer, from github.com/kody-w/rapp-voice; without it only your word list works
- **Keeps:** your word list, in ~/.rappvoice/dictionary.txt

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "doctor"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_voice_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default doctor.",
      "enum": [
        "doctor",
        "dictionary",
        "add_term",
        "stats",
        "process"
      ],
      "type": "string"
    },
    "app": {
      "description": "Frontmost app to format for; terminals and editors get unformatted text.",
      "type": "string"
    },
    "term": {
      "description": "Vocabulary entry for add_term. Either a bare term, or 'heard text => Canonical Term'.",
      "type": "string"
    },
    "text": {
      "description": "Text to run through post-processing.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

RAPP Voice: native typed actions first, legacy Hammerspoon fallback.

The native executable accepts the existing five actions as JSON on stdin. None
can record audio, inject keys, or invoke a polish provider. When no native app
is installed, the legacy hs / localhost backend remains available. A native
failure is reported, not retried through a second backend with side effects.
Stdlib only; no protocol, manifest identity, or egg changes.

## In this folder

`rapp_voice_agent.py` is `@kody-w/rapp-voice-singleton` 1.1.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
