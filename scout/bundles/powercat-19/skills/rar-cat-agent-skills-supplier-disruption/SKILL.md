---
name: "rar-cat-agent-skills-supplier-disruption"
description: "Points to \"Supplier Disruption Assist\" in \"CAT Agent Skills\" and doesn't do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/supplier_disruption", "rar_sha256": "cd830d80fe1b62de99a2f3f07b34a82771df8ae4f03012c27f90964fe2a44554", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.4.5", "author": "Microsoft", "tags": ["supply_chain", "procurement", "shortage", "po", "erp", "mrp"]}
---

# Supplier Disruption Assist

Points to "Supplier Disruption Assist" in "CAT Agent Skills" and doesn't do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `supplier_disruption_agent.py`: it is the whole skill.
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

`supplier_disruption_agent.py` is `@cat-agent-skills/supplier_disruption` 3.4.5 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
