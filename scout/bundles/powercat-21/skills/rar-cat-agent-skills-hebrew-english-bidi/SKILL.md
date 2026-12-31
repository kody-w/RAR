---
name: "rar-cat-agent-skills-hebrew-english-bidi"
description: "Points to \"Hebrew-English Bidi\" in \"CAT Agent Skills\" and doesn't do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/hebrew_english_bidi", "rar_sha256": "b9bc98aa54d8b1c5e75083283dcf73de4959194203a6e3c2ac061fc9bdf87d32", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Ofir Gavish", "tags": ["hebrew", "english", "rtl", "bidi", "documents", "productivity"]}
---

# Hebrew-English Bidi

Points to "Hebrew-English Bidi" in "CAT Agent Skills" and doesn't do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/hebrew-english-bidi/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `hebrew_english_bidi_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it — this drives register, length and what can be assumed.",
      "type": "string"
    },
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "What to produce, and about what.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## In this folder

`hebrew_english_bidi_agent.py` is `@cat-agent-skills/hebrew_english_bidi` 3.0.3 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
