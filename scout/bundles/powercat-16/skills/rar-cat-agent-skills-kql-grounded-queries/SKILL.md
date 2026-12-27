---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "7daf485d3c33b538d95d4729ff6740ef000e421ca7157dc83ab530de115ab03a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
---

# KQL Grounded Queries

Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `kql_grounded_queries_agent.py`: it is the whole skill.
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

`kql_grounded_queries_agent.py` is `@cat-agent-skills/kql_grounded_queries` 3.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
