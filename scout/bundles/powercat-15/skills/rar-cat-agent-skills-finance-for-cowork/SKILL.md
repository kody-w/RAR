---
name: "rar-cat-agent-skills-finance-for-cowork"
description: "Points to \"Finance\" in \"CAT Agent Skills\" and doesn't do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/finance_for_cowork", "rar_sha256": "07b9f66b774863344e661b7366467c7821c5deb60b4cf656adbb86d0d355baf4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.9", "author": "Microsoft", "tags": ["finance", "financial_modeling", "reporting"]}
---

# Finance

Points to "Finance" in "CAT Agent Skills" and doesn't do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/finance-for-cowork/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `finance_for_cowork_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

`finance_for_cowork_agent.py` is `@cat-agent-skills/finance_for_cowork` 3.0.9 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
