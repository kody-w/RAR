---
name: "rappstore-kody-w-rapp-shot-singleton"
description: "Screenshots for review before sharing. Native capture/edit/OCR requests are staged in an installed RAPP Shot app; a user starts capture and approves the final preview before copy/export. Local OCR and opaque redaction can miss credentials. Explicit SHOT_CLI keeps the legacy backend. Actions: doctor, capture, ocr, redact, annotate, list."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-shot-singleton", "rar_sha256": "bc817f0fdf172cb4e16bbba507e8381838f444033cc0b277d0f55c679d72f61d", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.3.1", "author": "@kody-w", "tags": ["screenshot", "ocr", "redaction", "privacy", "local-first"]}
---

# rapp_shot_agent

Takes a screenshot on your Mac and paints over the passwords it finds, for you to check before you share it

- **Needs:** a Mac with the free app RAPP Shot (project rapp-shot on GitHub) in Applications; the app waits for your click
- **Keeps:** only pictures you save yourself; the older shot program keeps its own in ~/.rappshot

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_shot_agent.py`: it is the whole skill.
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
        "capture",
        "ocr",
        "redact",
        "annotate",
        "list"
      ],
      "type": "string"
    },
    "auto": {
      "description": "Redaction: find secrets by OCR.",
      "type": "boolean"
    },
    "box": {
      "description": "Manual region as x,y,w,h.",
      "type": "string"
    },
    "copy": {
      "description": "Request clipboard output. Native mode requires final preview approval; the legacy CLI retains its copy behavior.",
      "type": "boolean"
    },
    "dry_run": {
      "description": "Redaction: report without painting.",
      "type": "boolean"
    },
    "image": {
      "description": "Shot name or path; defaults to the most recent.",
      "type": "string"
    },
    "limit": {
      "description": "Max rows for list.",
      "type": "integer"
    },
    "mode": {
      "description": "Native app: all modes require user confirmation. Legacy CLI: only screen works headlessly.",
      "enum": [
        "region",
        "window",
        "screen"
      ],
      "type": "string"
    },
    "name": {
      "description": "Label for the capture.",
      "type": "string"
    },
    "text": {
      "description": "Annotation text as x,y,message.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

RAPP Shot — Capture, annotate and redact screenshots on-device. Finds credentials with OCR and paints them out opaquely.

Optional integration for an already-installed RAPP Shot app or legacy shot CLI.
Native capture/edit/OCR requests are staged for user review, never silently
captured or copied. Legacy CLI actions remain allowlisted subcommands; no shell
is used. Installing this Python file does not install the native application.

Stdlib only.

## In this folder

`rapp_shot_agent.py` is `@kody-w/rapp-shot-singleton` 1.3.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
