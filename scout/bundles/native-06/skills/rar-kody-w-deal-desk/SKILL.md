---
name: "rar-kody-w-deal-desk"
description: "Produces templated deal briefings, health scores, and competitive analyses for a named company, listing sales agents from the live RAR registry."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/deal_desk_agent", "rar_sha256": "68e3972b5c4a6b1b9f7105524aab0313aefcb121581beb8683fd98a0b90e2827", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "Kody Wildfeuer", "tags": ["deck", "deal", "sales", "b2b", "account-intelligence", "competitive", "pipeline", "crm"]}
---

# DealDesk

Shows a sample sales briefing: the same made-up score and rivals for any company you name.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"command": "analyze Corner Bakery"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `deal_desk_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "command": {
      "description": "Command to run:\n  analyze <company>   — full deal intelligence briefing for a company\n  score <company>     — deal health score with risk factors\n  compete <company>   — competitive landscape analysis\n  stack               — show all available B2B sales agents in RAPP\n  recommend <company> — suggest which RAPP agents to install for this deal",
      "type": "string"
    }
  },
  "required": [
    "command"
  ],
  "type": "object"
}
```

## From its maker

Deal Desk — B2B sales intelligence deck agent.

Runs a deal analysis pipeline: account briefing, competitive landscape, deal health
check, and proposal recommendations. Pulls live data from the RAPP registry to show
which specialized sales agents are available for deeper dives.

One prompt. Full deal intelligence. No CRM required.

## In this folder

`deal_desk_agent.py` is `@kody-w/deal_desk_agent` 1.1.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
