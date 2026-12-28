---
name: "rar-kody-w-this-computer"
description: "What this computer itself is and has, on a Mac and on a Windows PC: system, chip, cores, memory, graphics, free disk space, its clock with seconds, how long it is up, which well-known programs are there, and the versions of git and Xcode. Use it for every such question, also from another computer: it only looks and needs no yes. `programs` is a list of known names, so a program that isn't in it may still be there. What is missing in the answer could not be found out: say that, and guess nothing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/this_computer_agent", "rar_sha256": "6437184b3ab601d6678cb5f690ce68032657335972c8b3bee28a86ee2f48e21a", "source_kind": "rar-agent", "source_commit": "8b399ce58c0934d8d26abcd58c5ef38a54d49faf", "version": "1.1.0", "author": "kody-w", "tags": ["computer", "hardware", "pack", "look-only"]}
---

# This computer

Says what this computer is and has: system, chip, memory, graphics, free space, clock, how long it is up, known programs and tools.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `this_computer_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "only": {
      "description": "Only these facts, when the question is about them alone. Left out: all of them.",
      "items": {
        "enum": [
          "system",
          "chip",
          "cores",
          "memory_gb",
          "graphics",
          "programs",
          "tools",
          "up_minutes",
          "free_gb",
          "clock"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

This computer: what it is and has, looked up and never guessed. All of it is in this one file, so any Brainstem on any of the person's
computers can use it, with or without OpenRappter. It only looks, and names no person and no file, so it needs no yes.
Standard library only.

## In this folder

`this_computer_agent.py` is `@kody-w/this_computer_agent` 1.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
