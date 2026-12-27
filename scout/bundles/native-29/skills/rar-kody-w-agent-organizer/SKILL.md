---
name: "rar-kody-w-agent-organizer"
description: "Organizes the user's agents into folders and keeps Brainstem's loaded agents in sync. Runs automatically every turn; call it when the user asks to see, organize, group, move, file, disable, enable, pin, or undo changes to their agents or agent folders (for example 'put the orders agents under John projects/Orders App')."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_organizer_agent", "rar_sha256": "2d7c9277bf6c1d2e2e64e92684dd97743354ddcad53285944bcc91368c019417", "source_kind": "rar-agent", "source_commit": "57359b26168896eaf83492b33c4501f14259b0e3", "author": "kody-w", "tags": ["organize", "agents", "folders", "library"]}
---

# Agent Organizer

Files your Brainstem's skills into folders, and lets you turn one off, move it or undo that

- **Needs:** a Brainstem on this computer, with this skill's .py file in its agents folder; run from outside it only changes that Brainstem's settings
- **Keeps:** its list and what it took out, in the Brainstem's .brainstem_data; settings, in its .env

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "status"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `agent_organizer_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "status shows the folder tree; move files agents into a folder; disable/enable turns agents off/on; pin keeps an agent at the top level; undo reverts the last change.",
      "enum": [
        "status",
        "sync",
        "move",
        "disable",
        "enable",
        "pin",
        "undo",
        "install"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Comma-separated agent files, stems or names, e.g. 'battery' or 'orders_app_agent.py, teams_sms'.",
      "type": "string"
    },
    "folder": {
      "description": "Target folder for move, relative to the library; nested paths allowed, e.g. 'John projects/Orders App'.",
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

AgentOrganizer: keeps a user's agents organized in folders, automatically.

Grail loads only the flat ``AGENTS_PATH`` directory (``*_agent.py``, no
subfolders). This agent works *around* the kernel instead of changing it:

* the **library** (default ``agents/``) is what the user browses: folders per
  project, stack or category, plus ``_disabled/`` for agents that are off;
* the **active** directory (default ``.brainstem_data/active_agents/``) is a
  flat set of hardlinks to the library that ``AGENTS_PATH`` points at.

Both paths name the same file, so edits in either place are the same edit.
Every chat turn the organizer syncs the two: new agents (from LearnNew, the
UI import, or a file dropped in) are filed into a folder, folders the user
creates are loaded, broken hardlinks are repaired (newest copy wins), and
deletions or moves on either side are mirrored. Git-tracked kernel files stay
at the top of the library so kernel updates keep working.

## In this folder

`agent_organizer_agent.py` is `@kody-w/agent_organizer_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
