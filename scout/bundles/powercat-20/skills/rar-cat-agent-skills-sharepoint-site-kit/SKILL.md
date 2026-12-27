---
name: "rar-cat-agent-skills-sharepoint-site-kit"
description: "Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_site_kit", "rar_sha256": "5a0654ef24aed3c87439ddb0da5004c27f5de95d941d05b99398de0cbb50e7e3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.3.1", "author": "Manuela Pichler", "tags": ["sharepoint", "html", "site_pages", "branding", "landing_page", "list_view", "program_management", "design"]}
---

# SharePoint Site Kit

Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `sharepoint_site_kit_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints — budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

`sharepoint_site_kit_agent.py` is `@cat-agent-skills/sharepoint_site_kit` 3.3.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
