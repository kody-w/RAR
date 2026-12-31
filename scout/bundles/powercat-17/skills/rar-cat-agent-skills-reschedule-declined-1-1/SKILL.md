---
name: "rar-cat-agent-skills-reschedule-declined-1-1"
description: "Points to \"Reschedule Declined 1:1\" in \"CAT Agent Skills\" and doesn't do it itself: When a one-on-one meeting is declined \u2014 by you or by the other person \u2014 finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reschedule_declined_1_1", "rar_sha256": "45c7b0299535c9c2b1c40a6928e4e91210cf6043e40c18e6ac98e1f0fa9ecdf7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "scheduling", "one_on_one", "outlook", "teams", "email"]}
---

# Reschedule Declined 1:1

Points to "Reschedule Declined 1:1" in "CAT Agent Skills" and doesn't do it itself: When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/reschedule-declined-1-1/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `reschedule_declined_1_1_agent.py`: it is the whole skill.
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

`reschedule_declined_1_1_agent.py` is `@cat-agent-skills/reschedule_declined_1_1` 3.1.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
