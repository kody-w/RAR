---
name: "rar-cat-agent-skills-deliverable-review-quality-gate"
description: "Points to \"Deliverable Quality Gate\" in \"CAT Agent Skills\" and doesn't do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/deliverable_review_quality_gate", "rar_sha256": "6e85e09f51e1a811b3a7f52f956cc8c00098d8bdc85ef704aa4a182e5ecf586a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.11", "author": "Microsoft", "tags": ["professional_services", "quality_review", "deliverable", "qrm", "evidence", "release_gate"]}
---

# Deliverable Quality Gate

Points to "Deliverable Quality Gate" in "CAT Agent Skills" and doesn't do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/deliverable-review-quality-gate/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `deliverable_review_quality_gate_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed — a file path, URL, document or system.",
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

`deliverable_review_quality_gate_agent.py` is `@cat-agent-skills/deliverable_review_quality_gate` 3.0.11 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
