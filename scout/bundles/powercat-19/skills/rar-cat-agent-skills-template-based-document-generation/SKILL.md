---
name: "rar-cat-agent-skills-template-based-document-generation"
description: "Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/template_based_document_generation", "rar_sha256": "f30c4c31c0fcff620c787b2b154aed9a0490182d48520c6c31a462e02ea3ebf5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "5.8.1", "author": "sgshaji", "tags": ["word", "docx", "templates", "documents", "automation", "python"]}
---

# Template-Based Document Generation

Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/template-based-document-generation/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `template_based_document_generation_agent.py`: it is the whole skill.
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

`template_based_document_generation_agent.py` is `@cat-agent-skills/template_based_document_generation` 5.8.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
