---
name: "rappstore-kody-w-rapp-crispy-singleton"
description: "Local-first meeting stack. Records a meeting, denoises it with RNNoise, transcribes it on a local whisper.cpp server and writes notes via a user-owned hook whose default sends the transcript to Anthropic. Audio, denoising and transcription never leave the machine. Actions: doctor, record, denoise, transcribe, notes, run, list, read, bench, live_status."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-crispy-singleton", "rar_sha256": "d3133031a2e4ffc3be0ed282c2df7b73ca49e46e07b259dc704539904aaefe74", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.5.1", "author": "@kody-w", "tags": ["meetings", "audio", "denoise", "transcription", "local-first", "privacy"]}
---

# rapp_crispy_agent

Opens the RAPP Crispy app to record a meeting on your Mac, and reads you what was said in past ones

- **Needs:** a Mac with macOS 14 and the free RAPP Crispy app from GitHub; without the app: ffmpeg, a whisper.cpp server and a denoise model
- **Sends:** only if you allow notes: what was said, to the AI your own notes script calls
- **Keeps:** each meeting's sound and text, in ~/.rappcrispy/meetings

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_crispy_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default 'doctor'.",
      "enum": [
        "doctor",
        "record",
        "denoise",
        "transcribe",
        "notes",
        "run",
        "list",
        "read",
        "bench",
        "live_status"
      ],
      "type": "string"
    },
    "meeting": {
      "description": "Meeting id (folder name) for notes/read.",
      "type": "string"
    },
    "name": {
      "description": "Label for the meeting folder.",
      "type": "string"
    },
    "notes": {
      "description": "Request provider notes. Default false. Even when true, legacy hooks require CRISPY_NOTES_CONSENT=1 after reviewing the provider; the example hook sends transcripts to Anthropic. Native consent is configured separately in the graphical app.",
      "type": "boolean"
    },
    "path": {
      "description": "WAV path for denoise/transcribe.",
      "type": "string"
    },
    "screen": {
      "description": "Also capture screen video.",
      "type": "boolean"
    },
    "seconds": {
      "description": "Recording length for record/run. Required for headless use; there is no ENTER to press.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

RAPP Crispy — a local-first meeting stack as a rapplication.

Record, enhance and transcribe locally. Prefer installed native app controls
for capture; keep the legacy headless algorithms available explicitly.
Optional notes require provider consent: the example claude hook sends the
transcript to Anthropic. Neither missing consent nor a provider blocks local
audio or transcription.

Everything lands under ~/.rappcrispy/meetings/<timestamp>/ as plain files.

Measured on an Apple M4 (reproduce with action="bench"):
    white noise  -26 to -28 dB noise floor, -3.9 dB speech
    pink noise   -15 dB
    babble       -3.2 dB  <- known limitation, see the README
    real-time factor 0.014 (70x faster than real time)

RNNoise separates voice from non-voice. Babble IS voice, so it barely moves.
This is stated plainly rather than papered over.

Stdlib only. Shells out to ffmpeg; talks to the local ASR over HTTP.

## In this folder

`rapp_crispy_agent.py` is `@kody-w/rapp-crispy-singleton` 1.5.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
