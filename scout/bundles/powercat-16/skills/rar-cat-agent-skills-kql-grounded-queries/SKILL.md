---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Points to \"KQL Grounded Queries\" in \"CAT Agent Skills\" and doesn't do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "929035cdfc24258b9e5ffaf0333b3ac7e0023ebedca2fc8ccebf3068ed215407", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
---

# KQL Grounded Queries

Points to "KQL Grounded Queries" in "CAT Agent Skills" and doesn't do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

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

`kql_grounded_queries_agent.py` is `@cat-agent-skills/kql_grounded_queries` 3.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
