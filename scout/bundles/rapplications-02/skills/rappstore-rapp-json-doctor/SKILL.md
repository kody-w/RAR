---
name: "rappstore-rapp-json-doctor"
description: "Inspect, validate, diff or query a JSON/JSONL file. Infers the shape with per-field coverage, points at the exact line and column of a syntax error, compares two files structurally, and pulls values out by dotted path."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/json-doctor", "rar_sha256": "e532be574326b108ede0dbbd7d3c012cf275c9f2aee51793864c45546938f20e", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["data", "json", "schema", "diff", "local-first", "singleton"]}
---

# json_doctor_agent

Says what is in a large JSON data file, where it is broken, and what changed between two of them

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "inspect", "path": "rapp/agent.lock.json"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `json_doctor_agent.py`: it is the whole skill.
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
        "inspect",
        "validate",
        "diff",
        "query"
      ],
      "type": "string"
    },
    "key": {
      "description": "Dotted path for action=query, e.g. users.0.name",
      "type": "string"
    },
    "other": {
      "description": "Second file, for action=diff.",
      "type": "string"
    },
    "path": {
      "description": "Path to the JSON/JSONL file.",
      "type": "string"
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

JSON Doctor — understand, validate and compare JSON without opening it.

Four things you actually need when a JSON file is too big to read:

    inspect   what shape is this? (inferred schema, key coverage, sample values)
    validate  is it well-formed, and where exactly does it break?
    diff      what changed between two of them, structurally?
    query     pull a value out by dotted path, including through arrays

Works on .json and .jsonl. No network, no credentials, no dependencies.

WHY IT REPORTS COVERAGE, NOT JUST KEYS

A key that appears in 3% of records is a different fact from one that appears in
100%, and the difference is usually the bug. A schema that says {"id": "string"}
hides that half the records have no id at all. So every inferred field carries
how often it was actually present, and optional fields are named as optional.

WHY VALIDATION POINTS AT A LINE AND COLUMN

"Invalid JSON" is a useless error on a 40MB file. json.JSONDecodeError already
knows the position; this surfaces it with the surrounding text so you can see
the trailing comma rather than go hunting for it.

## In this folder

`json_doctor_agent.py` is `@rapp/json-doctor` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
