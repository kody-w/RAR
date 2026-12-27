---
name: "rar-kody-w-education-shorts"
description: "Turns a topic into an animated 9:16 educational YouTube Short: linted script, HyperFrames composition, check, MP4 \u2014 every stage a file on a chained ledger."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/education_shorts_agent", "rar_sha256": "36711e8da4ce32d9b11fc02c18e925f955ca0588dcc65a5ea08099d1f4233f1f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["video", "youtube-shorts", "hyperframes", "animation", "education", "creative"]}
---

# Education Shorts

Makes a short animated lesson video, sized for a phone, from a topic you give it.

- **Needs:** Git, to fetch its program from GitHub first, even for the example; Node.js 22.19 or newer and ffmpeg for the film; your AI writes the script
- **Sends:** your topic, to GitHub Copilot, only if that program is installed and you give no script
- **Keeps:** the videos and its tools, in ~/.rapp/education-shorts

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "brief", "topic": "Why bread rises", "audience": "children of about ten"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `education_shorts_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default: status.",
      "enum": [
        "setup",
        "brief",
        "once",
        "script",
        "compose",
        "check",
        "render",
        "status",
        "list",
        "verify"
      ],
      "type": "string"
    },
    "audience": {
      "description": "Who it is for, e.g. 'curious teens'.",
      "type": "string"
    },
    "notes": {
      "description": "Anything the writer must include or avoid.",
      "type": "string"
    },
    "quality": {
      "description": "Render quality. Default high.",
      "enum": [
        "draft",
        "high"
      ],
      "type": "string"
    },
    "script": {
      "description": "A rapp-education-short/1.0 script object (from action='brief'): title, topic, chip, scenes[] with kind/heading/lines/visual/emphasis. If given, YOU are the writer.",
      "type": "object"
    },
    "skip_render": {
      "description": "Stop after compose + check (no MP4).",
      "type": "boolean"
    },
    "slug": {
      "description": "Short id, e.g. 'why-sky-blue' (lowercase, hyphens).",
      "type": "string"
    },
    "theme": {
      "description": "Palette. Default: hashed from slug.",
      "enum": [
        "midnight",
        "ember",
        "forest",
        "paper",
        "ocean"
      ],
      "type": "string"
    },
    "tone": {
      "description": "e.g. 'clear, warm, a little playful'.",
      "type": "string"
    },
    "topic": {
      "description": "What the Short teaches (one sentence).",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Education Shorts — turn a topic into an animated 9:16 educational YouTube Short.

Drives kody-w/rapp-education-shorts (public, MIT): brief → SCRIPT.json → HyperFrames
composition → `hyperframes check` → MP4, every stage a file and a ledger entry.

The brainstem's own model can be the writer: call with action="brief" to get the
script contract for a topic, then call action="once" with the script JSON you wrote
(no Copilot CLI needed). If the GitHub Copilot CLI is on PATH, action="once" with
only a topic lets the pack's confined model (no tools) write it instead.

Prereqs on the machine: git, python3 (3.9+), Node/npx (the HyperFrames renderer is
fetched by npx and pinned per project). No secrets, no environment variables.
The pack is cloned on first use into ~/.rapp/education-shorts/pack; shorts land in
~/.rapp/education-shorts/shorts/<slug>/ (override with EDUCATION_SHORTS_HOME).

## In this folder

`education_shorts_agent.py` is `@kody-w/education_shorts_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
