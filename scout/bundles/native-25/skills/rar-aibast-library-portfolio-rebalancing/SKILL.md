---
name: "rar-aibast-library-portfolio-rebalancing"
description: "Points to \"Portfolio Rebalancing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/portfolio_rebalancing", "rar_sha256": "c91f47693b9c5217f52b3af9446c3962393a80e747cbc7916fa4b6e6e2f308ce", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["portfolio", "rebalancing", "allocation", "tax", "trading", "financial_services"]}
---

# Portfolio Rebalancing Agent

Points to "Portfolio Rebalancing Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.

**This skill lives in AIBAST Agents Library: <https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/portfolio_rebalancing_stack/portfolio_rebalancing_agent.py>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `portfolio_rebalancing_agent.py`: it is the whole skill.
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
      "description": "What to apply this capability to.",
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

`portfolio_rebalancing_agent.py` is `@aibast-library/portfolio_rebalancing` 3.1.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
