---
name: "rar-cat-agent-skills-semantic-pdf-image-extractor"
description: "Points to \"Semantic PDF Image Extractor\" in \"CAT Agent Skills\" and doesn't do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/semantic_pdf_image_extractor", "rar_sha256": "c0096ba488780f53e5e941e9ad283f0792391d2d1a53b8e58cb4fec817609415", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Bas", "tags": ["pdf", "images", "document_processing", "computer_vision", "knowledge_retrieval"]}
---

# Semantic PDF Image Extractor

Points to "Semantic PDF Image Extractor" in "CAT Agent Skills" and doesn't do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `semantic_pdf_image_extractor_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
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
      "description": "The input to convert — path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

`semantic_pdf_image_extractor_agent.py` is `@cat-agent-skills/semantic_pdf_image_extractor` 3.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
