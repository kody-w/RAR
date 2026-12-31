---
name: "rar-cat-agent-skills-d365-fo-batch-job-health"
description: "Points to \"D365 F&O Batch Job Health\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/d365_fo_batch_job_health", "rar_sha256": "b9f8c79297a7ed9099d8765a4950bf7bb38b981ff6c23de0d8f03d42384be0ee", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Brandon Ward", "tags": ["dynamics_365", "finance_and_operations", "erp", "batch_jobs", "performance", "monitoring", "diagnostics", "operations"]}
---

# D365 F&O Batch Job Health

Points to "D365 F&O Batch Job Health" in "CAT Agent Skills" and doesn't do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/d365-fo-batch-job-health/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `d365_fo_batch_job_health_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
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
      "description": "The symptom — what was observed, not what you think caused it.",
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

`d365_fo_batch_job_health_agent.py` is `@cat-agent-skills/d365_fo_batch_job_health` 3.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
