---
name: "rar-aibast-library-claims-processing"
description: "Points to \"Claims Processing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/claims_processing", "rar_sha256": "c9cdcf0960642fa78fd408300ad81a7134e0e550f685ae5a8bde7144d2dd47b3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["claims", "insurance", "adjudication", "fraud", "settlement", "financial_services"]}
---

# Claims Processing Agent

Points to "Claims Processing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

**This skill lives in AIBAST Agents Library: <https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `claims_processing_agent.py`: it is the whole skill.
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it — schedule, event or manual.",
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

`claims_processing_agent.py` is `@aibast-library/claims_processing` 3.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
