---
name: "rar-aibast-library-ai-customer-assistant"
description: "Points to \"Customer Escalations Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ai_customer_assistant", "rar_sha256": "87aaf2b45644831837f978896346159d05688107de8b1373bf72420b3a62a380", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["customer_service", "support", "knowledge_base", "escalation", "satisfaction"]}
---

# Customer Escalations Agent

Points to "Customer Escalations Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.

**This skill lives in AIBAST Agents Library: <https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `ai_customer_assistant_agent.py`: it is the whole skill.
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

`ai_customer_assistant_agent.py` is `@aibast-library/ai_customer_assistant` 3.1.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
