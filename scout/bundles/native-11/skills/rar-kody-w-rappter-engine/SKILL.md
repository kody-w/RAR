---
name: "rar-kody-w-rappter-engine"
description: "Provides a base class for rules-as-data content engines \u2014 subclass it, override tick(), and run it as a CLI or brainstem tool."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rappter_engine_agent", "rar_sha256": "21b6691e55f6bdd2694dff09a07f289ad2a550de400b6696dc94a2cc3ecdb7f1", "source_kind": "rar-agent", "source_commit": "565ea37a66c8874ea892042e3ab6bb122811815d", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["engine", "framework", "content", "automation", "rules-as-data", "heartbeat"]}
---

# RappterEngine

Gives programmers a starting point for a tool that writes posts from templates and rules.

- **Needs:** Python code of your own on top of it; by itself it makes nothing, and its run actions stop with an error

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "describe"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rappter_engine_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "count": {
      "description": "Number of ticks for burst mode",
      "type": "integer"
    },
    "operation": {
      "description": "Engine operation",
      "enum": [
        "run_tick",
        "run_burst",
        "get_state",
        "list_rules",
        "describe"
      ],
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## From its maker

Rappter Engine Agent — Base agent for building data-driven content engines.

Subclass RappterEngine, define your RULES as data, override tick(), and
you have an autonomous content engine that works as a CLI and as a
Brainstem-harnessable agent.

Every engine in the Rappter ecosystem (Zoo Heartbeat, Economy Engine,
Interaction Engine, Academy Engine, Rappterpedia Engine) follows this
pattern. This agent extracts the shared machinery so you can build
your own engine in minutes.

== QUICK START ==

    import random
    from rappter_engine_agent import RappterEngine  # this file, saved under that name next to yours

    class MyEngine(RappterEngine):
        ENGINE_NAME = "My Engine"
        RULES = {
            "post": {
                "weight": 5,
                "templates": ["Hello from {author} in {world}!"],
            },
        }

        def tick(self, state, ctx):
            rule_name, rule = self.pick_weighted(self.RULES)
            text = self.fill(random.choice(rule["templates"]), ctx)
            state.setdefault("items", []).append({"type": rule_name, "text": text})
            return [f"Generated: {text[:60]}"]

    if __name__ == "__main__":
        MyEngine().run()

Operations:
  - run_tick:     Execute one engine tick and return results
  - run_burst:    Execute multiple ticks
  - get_state:    Return current engine state as JSON
  - list_rules:   Show all registered rules
  - describe:     Describe the engine and its capabilities

## In this folder

`rappter_engine_agent.py` is `@kody-w/rappter_engine_agent` 1.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
