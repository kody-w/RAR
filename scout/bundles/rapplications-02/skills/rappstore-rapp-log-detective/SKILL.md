---
name: "rappstore-rapp-log-detective"
description: "Summarise a log file, cluster near-identical errors into signatures, build a timeline of events per bucket, or grep with context. Reads plain text and JSON-lines. Never uploads anything."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/log-detective", "rar_sha256": "5d3b06228dddc510fb3a84a30b1e3517387d52388cdf66e6879e4be9e5c7a81f", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["logs", "debugging", "observability", "local-first", "singleton"]}
---

# log_detective_agent

Reads the log file a program writes and shows which errors keep coming back, and its busiest minute

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "summarise", "path": "<full path of their log file>"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants. Put the real thing in place of the words in `< >`.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `log_detective_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "summarise",
        "signatures",
        "timeline",
        "grep"
      ],
      "type": "string"
    },
    "context": {
      "description": "For grep: lines of context. Default 1.",
      "type": "integer"
    },
    "path": {
      "description": "Path to the log file.",
      "type": "string"
    },
    "pattern": {
      "description": "For grep: a regular expression.",
      "type": "string"
    },
    "top": {
      "description": "How many signatures/buckets. Default 10.",
      "type": "integer"
    }
  },
  "required": [
    "action",
    "path"
  ],
  "type": "object"
}
```

## From its maker

Log Detective — turn a wall of log lines into the three things you needed.

    summarise   level counts, time span, busiest minute, top error signatures
    signatures  cluster near-identical errors by shape, not text
    timeline    events per bucket, so a spike has a timestamp
    grep        filtered lines with surrounding context

No network, no credentials, no parsing config. Handles plain text, and reads
JSON-lines logs structurally when it detects them.

WHY IT CLUSTERS BY SIGNATURE INSTEAD OF COUNTING LINES

Ten thousand errors are usually four errors. Raw counts hide that: every line
differs by a request id, a timestamp, a port number, so nothing groups and you
scroll. Normalising the variable parts — numbers, hex ids, UUIDs, paths, quoted
strings — collapses them into a handful of shapes, and the shape is the bug.

WHY 'BUSIEST MINUTE' IS ITS OWN NUMBER

An incident is a spike, and a spike is invisible in a total. Knowing that 80% of
the day's errors landed inside one minute changes what you go and look at.

WHY IT NEVER PHONES HOME

Logs are the single most PII-dense artifact most systems produce. Anything that
uploads them to be "analysed" is a data-egress decision disguised as a feature.
This reads local files and returns local results.

## In this folder

`log_detective_agent.py` is `@rapp/log-detective` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
