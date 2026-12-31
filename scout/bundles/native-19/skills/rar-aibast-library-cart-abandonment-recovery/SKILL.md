---
name: "rar-aibast-library-cart-abandonment-recovery"
description: "Points to \"Cart Abandonment Recovery Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cart_abandonment_recovery", "rar_sha256": "c3bbc1adcd3b8a45de2ff85abcf221e924607e8d32da96a21d8a4c0cba7e375b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["cart_abandonment", "recovery", "ecommerce", "conversion", "email", "b2c"]}
---

# Cart Abandonment Recovery Agent

Points to "Cart Abandonment Recovery Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.

**This skill lives in AIBAST Agents Library: <https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/cart_abandonment_recovery_stack/cart_abandonment_recovery_agent.py>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `cart_abandonment_recovery_agent.py`: it is the whole skill.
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

`cart_abandonment_recovery_agent.py` is `@aibast-library/cart_abandonment_recovery` 3.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
