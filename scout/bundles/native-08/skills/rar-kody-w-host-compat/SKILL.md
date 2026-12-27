---
name: "rar-kody-w-host-compat"
description: "Bridge to everything agent-host-shaped on this machine, across Claude Code, GitHub Copilot CLI and the open Agent Skills layout: skills (SKILL.md), plugins, slash commands / prompts, subagent personas, hooks, MCP servers, instruction files (CLAUDE.md, AGENTS.md, copilot-instructions.md) and local session transcripts. action='list' shows what exists; 'load' pulls a skill/command/persona's instructions into the conversation before doing that kind of work; 'read' returns a bundled file; 'run' executes a skill's bundled script; 'mcp_tools'/'mcp_call' use an MCP server; 'install' adds a plugin from a path or git URL; 'promote' compiles a skill into a native Brainstem agent; 'export' turns an agent into a SKILL.md; 'hook' fires a hook; 'instructions' returns the project's instruction files; 'transcripts' searches the user's own past CODING-ASSISTANT CHAT HISTORY \u2014 Claude Code and GitHub Copilot CLI session logs on this machine \u2014 across both hosts at once (query=...; this is the tool for 'what did I ask Claude/Copilot about X', 'find my earlier session where...', NOT for meeting or call transcripts); 'transcript' reads one session by id; 'index' backfills the session index; 'doctor' is a health report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/host_compat_agent", "rar_sha256": "284c111aa88d5588b9873c97f04d44676223ea37a80240a5e7b884bbdc7170c8", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["skills", "plugins", "claude-code", "copilot-cli", "agent-skills", "mcp", "hooks", "transcripts", "interop", "compat"]}
---

# Host Compat

Lets your Brainstem use your Claude Code and GitHub Copilot skills and search your past chats there.

- **Needs:** Claude Code or GitHub Copilot's command-line program already used on this computer; git to add a plugin from a link
- **Sends:** what you ask one of your own MCP servers (tools added to those programs), to that server
- **Keeps:** an index of your past coding chats and added plugins, in ~/.brainstem/host_compat

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list", "kind": "skills"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `host_compat_agent.py`: it is the whole skill.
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
        "list",
        "load",
        "read",
        "run",
        "hook",
        "mcp_tools",
        "mcp_call",
        "install",
        "uninstall",
        "promote",
        "export",
        "instructions",
        "transcripts",
        "transcript",
        "index",
        "doctor",
        "refresh"
      ],
      "type": "string"
    },
    "args": {
      "description": "For load ($ARGUMENTS), run (script args), or hook (matcher / tool name).",
      "type": "string"
    },
    "arguments": {
      "description": "For mcp_call: the tool's arguments object.",
      "type": "object"
    },
    "cwd": {
      "description": "For transcripts: only sessions whose working directory contains this text.",
      "type": "string"
    },
    "days": {
      "description": "For transcripts/index: how many days back to index (default 30).",
      "type": "integer"
    },
    "host": {
      "description": "Restrict to one host's catalog or transcripts (default all).",
      "enum": [
        "all",
        "claude-code",
        "copilot-cli",
        "agent-skills"
      ],
      "type": "string"
    },
    "kind": {
      "description": "For list: which catalog to show (default all).",
      "enum": [
        "all",
        "skills",
        "plugins",
        "commands",
        "agents",
        "hooks",
        "mcp",
        "instructions"
      ],
      "type": "string"
    },
    "limit": {
      "description": "For transcripts/transcript: max results (default 20 / 200).",
      "type": "integer"
    },
    "name": {
      "description": "Skill / command / persona / plugin / MCP server / agent / session id (plugin-qualified 'plugin:name' allowed).",
      "type": "string"
    },
    "path": {
      "description": "For read/run: file path relative to the skill or plugin directory. For export: output directory.",
      "type": "string"
    },
    "query": {
      "description": "For list: substring filter. For transcripts: the search terms (all must match).",
      "type": "string"
    },
    "role": {
      "description": "For transcripts: only messages from this role.",
      "enum": [
        "user",
        "assistant"
      ],
      "type": "string"
    },
    "source": {
      "description": "For install: local directory path or git URL of a plugin (or a bare skill folder).",
      "type": "string"
    },
    "stdin": {
      "description": "For run/hook: text (usually JSON) sent on stdin.",
      "type": "string"
    },
    "timeout": {
      "description": "Seconds to allow a script/hook/MCP call or an index pass (default 120).",
      "type": "integer"
    },
    "tool": {
      "description": "For mcp_call: the MCP tool name.",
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

HostCompat -- make the Brainstem speak every agent-host dialect (Claude Code,
GitHub Copilot CLI, and the open Agent Skills layout) from ONE agent file,
without teaching the kernel any of it.

Why an agent and not a kernel feature: the kernel stays "engine, not experience".
Everything host-shaped (skills, plugins, slash commands / prompts, subagent
personas, hooks, MCP servers, instruction files, session transcripts) is a
cartridge you can drop in, delete, or replace.

Hosts are data, not code: each adapter below is a table of where that host keeps
things. Adding a host is adding an entry (or a JSON file via HOST_COMPAT_HOSTS).

What it does better than the originals:
  * One catalog across hosts. A skill installed for Copilot CLI is usable from a
    Brainstem chat, and vice versa. Duplicates (same folder reachable from two
    hosts) are collapsed.
  * Progressive disclosure that fits: a capped, cached catalog goes into the
    system prompt each turn so skills auto-trigger; bodies load on demand; the
    catalog degrades (full -> short -> names-only) before it drops anything.
  * Skills are first-class tools: action="promote" compiles any SKILL.md into a
    native <slug>_agent.py; action="export" turns any agent into a SKILL.md
    folder every host can read.
  * MCP servers from every host config are callable directly (stdio and
    streamable-HTTP), no host process required.
  * Local transcript search across BOTH hosts' session history (Claude Code
    ~/.claude/projects/*.jsonl, Copilot CLI ~/.copilot/session-state/*/events.jsonl)
    through an incremental SQLite FTS index -- "what did I tell Copilot about X
    last week" answered from the Brainstem.

Everything is stdlib-only. Every subprocess has a timeout. Paths handed in by the
model are confined to the skill/plugin directory they belong to.

Environment (all optional):
  HOST_COMPAT_CLAUDE_HOME     default ~/.claude
  HOST_COMPAT_COPILOT_HOME    default ~/.copilot
  HOST_COMPAT_PROJECT         project dir scanned for .claude/ .github/ .agents/ (default cwd)
  HOST_COMPAT_ROOTS           extra colon-separated dirs containing */SKILL.md
  HOST_COMPAT_HOSTS           JSON file with extra/override host adapters
  HOST_COMPAT_STORE           installed plugins + transcript index (default ~/.brainstem/host_compat)
  HOST_COMPAT_CONTEXT_CHARS   cap on the per-turn catalog (default 6000; 0 disables)
  HOST_COMPAT_TIMEOUT         default subprocess timeout seconds (default 120)
  HOST_COMPAT_TRANSCRIPT_DAYS how far back transcripts are indexed (default 30)
  HOST_COMPAT_INDEX_BUDGET    seconds of indexing a search call may spend (default 15)

## In this folder

`host_compat_agent.py` is `@kody-w/host_compat_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
