---
name: "rar-kody-w-herd"
description: "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini and more), run, watched and steered from OpenRappter. A digest of herdr."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/herd_agent", "rar_sha256": "191f55630cef394ccfbb51b08e4403a20f246a4e7ec39d203602d3a4583556e8", "source_kind": "rar-agent", "source_commit": "52fcea9e5c9345a1f8d00dab61fd7a4991988e4a", "version": "1.1.0", "author": "OpenRappter", "tags": ["digest", "herdr", "agents", "claude", "codex", "copilot"]}
---

# Herd

Starts coding helpers like Claude Code and Codex for you, and tells you when one needs an answer.

- **Needs:** a coding helper such as Claude Code or Codex, the internet to fetch herdr once, and OpenRappter to show you the questions as cards
- **Keeps:** herdr and its logs, in .herd in this skill's folder; cards, in ~/.openrappter/needs

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "show"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `herd_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "enum": [
        "setup",
        "check",
        "show",
        "read",
        "start",
        "tell",
        "stop"
      ],
      "type": "string"
    },
    "folder": {
      "description": "For start: the folder it works in, like ~/src/app.",
      "type": "string"
    },
    "kind": {
      "description": "For start: which helper.",
      "enum": [
        "amp",
        "claude",
        "cline",
        "codex",
        "copilot",
        "cursor",
        "devin",
        "droid",
        "gemini",
        "grok",
        "kilo",
        "kimi",
        "kiro",
        "opencode",
        "pi",
        "qwen"
      ],
      "type": "string"
    },
    "who": {
      "description": "For read and tell: the helper's name, like claude-1.",
      "type": "string"
    },
    "words": {
      "description": "For start (optional) and tell: the work, in the person's words.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

herd_agent.py: the herdr digest. Every coding helper on this computer, seen and steered from OpenRappter.

One file. Drop it into a Brainstem (its agents/ folder, then ask it to set up; or ~/.openrappter/controllers/herd/,
then run it once with --setup, after which OpenRappter's controller shelf finds it):
it fetches herdr from scratch, checks it, starts its own server and its watcher, proves itself with its own tests,
and, in a controller folder, lays down the controller shape (controller.json, chain.jsonl, tests.json, proof/).
Everything it makes lives in .herd/ beside this file. Delete this file and herdr is disconnected: its server stops,
its open cards come down, and .herd/ is removed.

herdr (https://herdr.dev, Apache-2.0) runs Claude Code, Codex, Copilot CLI, Gemini CLI and about twenty others, each
in its own terminal, and knows whether each is working, done, idle, or blocked on a question. This one Brainstem
controller carries herdr (a pinned release, fetched once into this folder and checked against its fingerprint, never
patched) and runs it in its own session, apart from any herdr the person runs. OpenRappter itself is not changed:
it reaches this file only through its controller shelf, and deleting this folder disconnects herdr completely (the
watcher notices, stops this controller's herdr, and ends). See CONTROLLERS.md in OpenRappter.

Headless by default. The person never manages helpers: each moment that needs them (a question a helper asks, or a
helper that finished) reaches them as one card in OpenRappter's own card, one at a time, with its choices and a line
to type to it. A UI is made only when it helps: that one helper's screen, as one still page in the card (where this
OpenRappter shows pages); when a question can't be read, its screen comes with the card. This file opens no window.

Looking always runs. Changing things (start, tell, stop) only comes from the person's own words. A question a helper
asks (trust this folder? run this command?) becomes a card that shows the question and what it is about; only the
person answers it, and the key goes only if the helper is still waiting on that very question. Standard library only.

## In this folder

`herd_agent.py` is `@kody-w/herd_agent` 1.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
