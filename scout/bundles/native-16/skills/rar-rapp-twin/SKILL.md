---
name: "rar-rapp-twin"
description: "Manages the local digital-twin lifecycle \u2014 summon, hatch eggs, boot each twin as its own brainstem, stop, chat, inspect \u2014 under ~/.rapp/twins/."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/twin_agent", "rar_sha256": "2ff3a9ce91ea45d371877f98c192f59976338f2fb41aecc29e3adde398b41997", "source_kind": "rar-agent", "source_commit": "722153b85e047217e80293b3914cdd7b685607f8", "version": "1.1.4", "author": "RAPP", "tags": ["twin", "summon", "hatch", "boot", "lifecycle", "egg", "estate", "local-first"]}
---

# Twin

Makes an AI character from a name and one line about it, and saves it on your computer.

- **Needs:** a Brainstem on this computer to talk to a character; making one works without
- **Sends:** what you tell a character and your Brainstem's ID, to the Brainstem it runs on, which asks its AI model
- **Keeps:** the characters, in ~/.rapp/twins; packed copies, in ~/.rapp/eggs

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "summon", "twin_name": "corner-bakery", "kind": "place", "description": "A small bakery that knows its cakes, its opening hours and its regulars"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `twin_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Which lifecycle action.",
      "enum": [
        "summon",
        "hatch",
        "boot",
        "stop",
        "list",
        "update_identity",
        "update_soul",
        "lay_egg",
        "overview",
        "inspect",
        "eggs",
        "history",
        "lineage",
        "chat"
      ],
      "type": "string"
    },
    "brainstem_url": {
      "description": "Used by chat. Explicit base URL of the peer brainstem to chat with (e.g. http://192.168.1.50:7071 on LAN, https://my-tunnel.example.com over the public internet). Omit when the peer is a same-machine twin — chat resolves the URL from the local port file via rappid_uuid.",
      "type": "string"
    },
    "description": {
      "description": "One-line description woven into soul.md (summon).",
      "type": "string"
    },
    "egg_path": {
      "description": "Absolute path to a local .egg file (hatch). One of egg_path or egg_url is required.",
      "type": "string"
    },
    "egg_url": {
      "description": "URL to a remote .egg file (hatch). Downloads to a temp file, then unpacks. Use for hatching eggs from rapp-egg-hub: 'https://raw.githubusercontent.com/kody-w/rapp-egg-hub/main/eggs/grandma-rose.egg'.",
      "type": "string"
    },
    "expect_sha256": {
      "description": "Optional sha256 hex digest the egg must match before unpacking (hatch). Refuses to hatch if the local egg's hash doesn't match. Use when hatching from URLs you don't fully trust — combined with auto-fetched hub sidecars, gives content-integrity verification.",
      "type": "string"
    },
    "kind": {
      "description": "Kind of twin for summon.",
      "enum": [
        "personal",
        "pre-founder",
        "memorial",
        "project",
        "place",
        "custom"
      ],
      "type": "string"
    },
    "message": {
      "description": "Used by chat. The user_input to POST to the peer brainstem's /chat endpoint.",
      "type": "string"
    },
    "new_soul": {
      "description": "The new soul.md content (markdown). Used by 'update_soul'. The previous soul.md is backed up to .brainstem_data/soul_history/ before being replaced. Twins adapt — this is how their voice grows.",
      "type": "string"
    },
    "port": {
      "description": "Optional port for boot. Auto-allocates from 7081-7200 if omitted.",
      "type": "integer"
    },
    "rappid_uuid": {
      "description": "Twin identifier for boot/stop. Use 'list' first if unsure.",
      "type": "string"
    },
    "reason": {
      "description": "Optional human-readable reason for an update_soul edit. Recorded in the backup filename for future-you to know why each version exists.",
      "type": "string"
    },
    "timeout_s": {
      "description": "Used by chat. How long to wait for the peer's response in seconds (default 90).",
      "type": "integer"
    },
    "twin_name": {
      "description": "Slug for summon. Examples: 'grandma-rose', 'cofounder-bot'.",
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

Twin — full digital-twin lifecycle in a single drop-in cartridge.

One file. Drop into ~/.brainstem/agents/ on any standard rapp-installer'd
brainstem. The LLM gets a tool called `Twin` with an `action` parameter:

  • summon — birth a new twin from a soul template (no egg)
  • hatch  — import a .egg cartridge into a local twin
  • boot   — start the twin as its own brainstem on its own port
  • stop   — SIGTERM a running twin
  • list   — show every twin on this device + which are running

Self-contained: stdlib only, plus the brainstem's BasicAgent. Embeds the
six soul templates, a minimal zip-based egg unpacker, subprocess boot
with PID tracking, and free-port allocation. No dependency on rappterbox,
rapp-zoo, peer_registry, estate body_function, or any other layer.

Conversation:
  User: "Make me a memorial twin called grandma-rose"
  Model: Twin(action="summon", twin_name="grandma-rose", kind="memorial")
  Tool result: "Created memorial twin grandma-rose (rappid 7bd3...).
                Workspace at ~/.rapp/twins/7bd3.../. To talk to her:
                Twin(action='boot', rappid_uuid='7bd3...')"

  User: "Boot her"
  Model: Twin(action="boot", rappid_uuid="7bd3...")
  Tool result: "grandma-rose is live at http://127.0.0.1:7081/
                (pid 12345). Open that URL to chat with her."

The flow is the user's chosen mental model from a single tool, exposed
as plain English to the LLM.

## In this folder

`twin_agent.py` is `@rapp/twin_agent` 1.1.4 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
