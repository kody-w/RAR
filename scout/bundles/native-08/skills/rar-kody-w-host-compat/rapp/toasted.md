---
name: "rar-kody-w-host-compat"
description: "Bridge to everything agent-host-shaped on this machine, across Claude Code, GitHub Copilot CLI and the open Agent Skills layout: skills (SKILL.md), plugins, slash commands / prompts, subagent personas, hooks, MCP servers, instruction files (CLAUDE.md, AGENTS.md, copilot-instructions.md) and local session transcripts. action='list' shows what exists; 'load' pulls a skill/command/persona's instructions into the conversation before doing that kind of work; 'read' returns a bundled file; 'run' executes a skill's bundled script; 'mcp_tools'/'mcp_call' use an MCP server; 'install' adds a plugin from a path or git URL; 'promote' compiles a skill into a native Brainstem agent; 'export' turns an agent into a SKILL.md; 'hook' fires a hook; 'instructions' returns the project's instruction files; 'transcripts' searches the user's own past CODING-ASSISTANT CHAT HISTORY \u2014 Claude Code and GitHub Copilot CLI session logs on this machine \u2014 across both hosts at once (query=...; this is the tool for 'what did I ask Claude/Copilot about X', 'find my earlier session where...', NOT for meeting or call transcripts); 'transcript' reads one session by id; 'index' backfills the session index; 'doctor' is a health report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/host_compat_agent", "rar_sha256": "284c111aa88d5588b9873c97f04d44676223ea37a80240a5e7b884bbdc7170c8", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["skills", "plugins", "claude-code", "copilot-cli", "agent-skills", "mcp", "hooks", "transcripts", "interop", "compat"]}
---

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

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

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

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `host_compat_agent.py` and embedded as the fenced Python below (sha256 284c111aa88d5588…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `host_compat_agent.py` first:

```bash
python3 host_compat_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 host_compat_agent.py   # or on stdin
python3 host_compat_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/host_compat_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/host_compat_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/host_compat_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""HostCompat -- make the Brainstem speak every agent-host dialect (Claude Code,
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
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/host_compat_agent",
    "version": "1.0.1",
    "display_name": "Host Compat",
    "description": "Makes a Brainstem speak every agent-host dialect from one file: Claude Code, GitHub Copilot CLI and open Agent Skills — skills, plugins, slash commands/prompts, subagent personas, hooks, MCP servers, instruction files — plus cross-host search of your local Claude Code and Copilot CLI session transcripts.",
    "author": "kody-w",
    "tags": ["skills", "plugins", "claude-code", "copilot-cli", "agent-skills", "mcp", "hooks", "transcripts", "interop", "compat"],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import ast
import glob
import hashlib
import json
import os
import re
import shlex
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover - standalone / registry contract use
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name = getattr(self, "name", name or "BasicAgent")
                self.metadata = getattr(self, "metadata", metadata or {})

            def perform(self, **kwargs):
                return "Not implemented."

            def system_context(self):
                return None

            def to_tool(self):
                return {"type": "function", "function": {"name": self.name,
                        "description": self.metadata.get("description", ""),
                        "parameters": self.metadata.get("parameters", {"type": "object", "properties": {}})}}

# ── configuration ───────────────────────────────────────────────────────────

def _env(name, default):
    v = os.getenv(name)
    return v if v not in (None, "") else default


def _int_env(name, default):
    try:
        return int(_env(name, str(default)))
    except ValueError:
        return default


def _project_dir():
    return os.path.abspath(_env("HOST_COMPAT_PROJECT", os.getcwd()))


def _store_dir():
    return os.path.expanduser(_env("HOST_COMPAT_STORE", "~/.brainstem/host_compat"))


# ── host adapters (data, not code) ─────────────────────────────────────────
# Path templates use {home} (that host's home) and {project}. Globs allowed.

HOSTS = {
    "claude-code": {
        "display": "Claude Code",
        "home_env": "HOST_COMPAT_CLAUDE_HOME", "home": "~/.claude",
        "skills": ["{project}/.claude/skills", "{home}/skills"],
        "commands": [{"dir": "{project}/.claude/commands", "suffix": ".md"},
                     {"dir": "{home}/commands", "suffix": ".md"}],
        "agents": [{"dir": "{project}/.claude/agents", "suffix": ".md"},
                   {"dir": "{home}/agents", "suffix": ".md"}],
        "plugins": {"installed_json": "{home}/plugins/installed_plugins.json",
                    "dirs": ["{home}/plugins/cache/*/*/*"],
                    "manifests": [".claude-plugin/plugin.json", "plugin.json"],
                    "skills_subdir": "skills", "commands_subdir": "commands", "agents_subdir": "agents",
                    "hooks_files": ["hooks/hooks.json", "hooks.json"], "mcp_file": ".mcp.json"},
        "hooks": ["{project}/.claude/settings.json", "{project}/.claude/settings.local.json"],
        "mcp": [{"file": "{project}/.mcp.json", "key": "mcpServers"},
                {"file": "{home}/../.claude.json", "key": "mcpServers"}],
        "instructions": ["{project}/CLAUDE.md", "{project}/.claude/CLAUDE.md", "{home}/CLAUDE.md"],
        "transcripts": {"glob": "{home}/projects/*/*.jsonl", "format": "claude-jsonl"},
    },
    "copilot-cli": {
        "display": "GitHub Copilot CLI",
        "home_env": "HOST_COMPAT_COPILOT_HOME", "home": "~/.copilot",
        "skills": ["{project}/.github/skills", "{home}/skills"],
        "commands": [{"dir": "{project}/.github/prompts", "suffix": ".prompt.md"}],
        "agents": [{"dir": "{project}/.github/agents", "suffix": ".agent.md"},
                   {"dir": "{project}/.github/agents", "suffix": ".md"},
                   {"dir": "{home}/agents", "suffix": ".md"}],
        "plugins": {"installed_json": None,
                    "dirs": ["{home}/installed-plugins/*/*", "{home}/installed-plugins/_direct/*"],
                    "manifests": ["plugin.json", ".claude-plugin/plugin.json"],
                    "skills_subdir": "skills", "commands_subdir": "prompts", "agents_subdir": "agents",
                    "hooks_files": ["hooks/hooks.json", "hooks.json"], "mcp_file": ".mcp.json"},
        "hooks": ["{project}/.github/hooks/*.json", "{home}/hooks/*.json"],
        "mcp": [{"file": "{home}/mcp-config.json", "key": "mcpServers"},
                {"file": "{project}/.copilot/mcp-config.json", "key": "mcpServers"},
                {"file": "{project}/.vscode/mcp.json", "key": "servers"}],
        "instructions": ["{project}/AGENTS.md", "{project}/.github/copilot-instructions.md",
                         "{project}/.github/instructions/*.instructions.md"],
        "transcripts": {"glob": "{home}/session-state/*/events.jsonl", "format": "copilot-events"},
    },
    "agent-skills": {
        "display": "Open Agent Skills layout",
        "home_env": "HOST_COMPAT_AGENTS_HOME", "home": "~/.agents",
        "skills": ["{project}/.agents/skills", "{home}/skills"],
        "commands": [], "agents": [], "plugins": None, "hooks": [], "mcp": [],
        "instructions": ["{project}/AGENTS.md"], "transcripts": None,
    },
}


def _hosts():
    hosts = {k: dict(v) for k, v in HOSTS.items()}
    extra = _env("HOST_COMPAT_HOSTS", "")
    if extra and os.path.isfile(os.path.expanduser(extra)):
        try:
            for k, v in json.loads(_safe_read(os.path.expanduser(extra))).items():
                hosts.setdefault(k, {}).update(v)
        except ValueError:
            pass
    return hosts


def _host_home(host):
    return os.path.expanduser(_env(host.get("home_env", ""), host.get("home", "")))


def _fill(tpl, host):
    return os.path.normpath(os.path.expanduser(tpl.replace("{home}", _host_home(host)).replace("{project}", _project_dir())))


def _expand_paths(tpl, host):
    p = _fill(tpl, host)
    return sorted(glob.glob(p)) if any(ch in p for ch in "*?[") else [p]


# ── tiny YAML-subset frontmatter parser (no PyYAML dependency) ──────────────

_FM_RE = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n?", re.S)


def _unquote(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        inner = s[1:-1]
        if s[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\n", "\n")
        return inner
    if s in ("true", "True"):
        return True
    if s in ("false", "False"):
        return False
    if s in ("null", "~", ""):
        return None
    if s.startswith("[") and s.endswith("]"):
        return [_unquote(x) for x in s[1:-1].split(",") if x.strip()]
    return s


def _parse_frontmatter(text):
    """Return (meta_dict, body). Scalars, one-level nested maps, block lists and
    folded/literal strings -- enough for SKILL.md, prompts, agents and commands."""
    m = _FM_RE.match(text)
    if not m:
        return {}, text
    block, body = m.group(1), text[m.end():]
    meta = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        km = re.match(r"^([A-Za-z0-9_\-\.]+)\s*:\s*(.*)$", line)
        if not km:
            i += 1
            continue
        key, rest = km.group(1), km.group(2)
        if rest in (">", "|", ">-", "|-"):
            buf = []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                buf.append(lines[i].strip())
                i += 1
            meta[key] = (" " if rest.startswith(">") else "\n").join(buf).strip()
            continue
        if rest == "":
            sub, lst = {}, []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or lines[i].startswith("\t")):
                s = lines[i].strip()
                if s.startswith("- "):
                    lst.append(_unquote(s[2:]))
                else:
                    sm = re.match(r"^([A-Za-z0-9_\-\.]+)\s*:\s*(.*)$", s)
                    if sm:
                        sub[sm.group(1)] = _unquote(sm.group(2))
                i += 1
            meta[key] = lst if lst else sub
            continue
        meta[key] = _unquote(rest)
        i += 1
    return meta, body


# ── helpers ────────────────────────────────────────────────────────────────

_SKILL_SUBDIRS = ("scripts", "references", "assets", "templates", "examples")


def _safe_read(path, limit=None):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read() if limit is None else f.read(limit)
    except OSError:
        return ""


def _one_line(s):
    return re.sub(r"\s+", " ", s or "").strip()


def _clip(s, n=12000):
    s = s or ""
    return s if len(s) <= n else s[:n] + f"\n... [{len(s) - n} more chars clipped]"


def _slug(name):
    s = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return s or "skill"


def _camel(slug):
    return "".join(p.capitalize() for p in slug.split("_")) or "Skill"


def _confine(base, rel):
    """Resolve rel inside base; refuse anything that escapes."""
    base = os.path.realpath(base)
    target = os.path.realpath(os.path.join(base, rel or ""))
    if target != base and not target.startswith(base + os.sep):
        raise ValueError(f"path {rel!r} escapes {base}")
    return target


def _resource_index(sdir, limit=60):
    out = []
    for sub in _SKILL_SUBDIRS:
        p = os.path.join(sdir, sub)
        if os.path.isdir(p):
            for path in sorted(glob.glob(os.path.join(p, "**", "*"), recursive=True)):
                if os.path.isfile(path):
                    out.append(os.path.relpath(path, sdir))
    for path in sorted(glob.glob(os.path.join(sdir, "*"))):
        if os.path.isfile(path) and os.path.basename(path) != "SKILL.md":
            out.append(os.path.relpath(path, sdir))
    return out[:limit], max(0, len(out) - limit)


def _substitute_arguments(body, args):
    """Slash-command / prompt substitution: $ARGUMENTS, $1..$9, ${input:name}."""
    if isinstance(args, (list, tuple)):
        parts = [str(a) for a in args]
    elif args is None:
        parts = []
    else:
        parts = shlex.split(str(args)) if str(args).strip() else []
    joined = " ".join(parts)
    out = body.replace("$ARGUMENTS", joined).replace("${input}", joined)
    out = re.sub(r"\$\{input:([^}:]+)(?::[^}]*)?\}", joined, out)
    for i in range(1, 10):
        out = out.replace(f"${i}", parts[i - 1] if len(parts) >= i else "")
    return out


def _expand_cmd(cmd, plugin_root):
    """Expand ${CLAUDE_PLUGIN_ROOT} / ${COPILOT_PLUGIN_ROOT} plus ${VAR} / ${VAR:-default}
    from the environment, the way hosts expand .mcp.json and hooks."""
    out = cmd
    for var in ("CLAUDE_PLUGIN_ROOT", "COPILOT_PLUGIN_ROOT", "PLUGIN_ROOT"):
        out = out.replace("${" + var + "}", plugin_root or "").replace("$" + var, plugin_root or "")

    def sub(m):
        var, default = m.group(1), m.group(3)
        return os.environ.get(var, default if default is not None else m.group(0))

    return re.sub(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-([^}]*))?\}", sub, out)


def _run_subprocess(argv, cwd, timeout, stdin_text=None, env_extra=None, shell=False):
    env = dict(os.environ)
    env.update({k: str(v) for k, v in (env_extra or {}).items()})
    started = time.time()
    try:
        proc = subprocess.run(argv, cwd=cwd, input=stdin_text, capture_output=True, text=True,
                              timeout=timeout, env=env, shell=shell)
        return {"exit": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr,
                "seconds": round(time.time() - started, 2)}
    except subprocess.TimeoutExpired as e:
        so = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        return {"exit": None, "stdout": so, "stderr": f"timed out after {timeout}s", "seconds": timeout}
    except FileNotFoundError as e:
        return {"exit": 127, "stdout": "", "stderr": str(e), "seconds": 0}


def _tree_mtime(paths):
    sig = 0.0
    for p in paths:
        try:
            sig = max(sig, os.stat(p).st_mtime)
            for child in os.listdir(p):
                try:
                    sig = max(sig, os.stat(os.path.join(p, child)).st_mtime)
                except OSError:
                    pass
        except OSError:
            pass
    return sig


# ── discovery ───────────────────────────────────────────────────────────────

class _Catalog:
    """Everything host-shaped reachable from this machine, across all hosts."""

    def __init__(self):
        self.skills, self.commands, self.agents, self.plugins = {}, {}, {}, {}
        self.hooks, self.mcp, self.instructions = [], {}, []
        self.errors, self.roots = [], []
        self._seen_paths = set()

    # -- generic item registration --------------------------------------------
    def _register(self, bucket, kind, path, host, source, plugin=None, name_hint=None):
        real = os.path.realpath(path)
        if real in self._seen_paths:
            return
        meta, body = _parse_frontmatter(_safe_read(path, 200_000))
        name = str(meta.get("name") or name_hint or os.path.basename(os.path.dirname(path))).strip()
        qualified = f"{plugin}:{name}" if plugin else name
        if qualified in bucket:
            # first wins (project > user > plugins, claude before copilot) -- mirror host precedence
            return
        self._seen_paths.add(real)
        desc = str(meta.get("description") or body.strip().split("\n", 1)[0][:200]).strip()
        bucket[qualified] = {"kind": kind, "name": qualified, "short": name, "path": path,
                             "dir": os.path.dirname(path), "description": desc, "meta": meta,
                             "source": source, "plugin": plugin, "host": host}

    def _scan_skill_root(self, root, host, source, plugin=None):
        if not os.path.isdir(root):
            return
        for depth in ("*", "*/*"):
            for skill_md in sorted(glob.glob(os.path.join(root, depth, "SKILL.md"))):
                self._register(self.skills, "skill", skill_md, host, source, plugin)

    def _scan_md_dir(self, root, suffix, bucket, kind, host, source, plugin=None):
        if not os.path.isdir(root):
            return
        for path in sorted(glob.glob(os.path.join(root, "**", "*" + suffix), recursive=True)):
            rel = os.path.relpath(path, root)[: -len(suffix)].replace(os.sep, ":")
            self._register(bucket, kind, path, host, source, plugin, name_hint=rel)

    def _scan_hooks(self, hooks_json, source, plugin_root, host):
        try:
            data = json.loads(_safe_read(hooks_json))
        except ValueError:
            self.errors.append(f"invalid JSON: {hooks_json}")
            return
        hooks = data.get("hooks", data) if isinstance(data, dict) else {}
        for event, groups in (hooks or {}).items():
            if not isinstance(groups, list):
                continue
            for g in groups:
                if not isinstance(g, dict):
                    continue
                inner = g.get("hooks") if isinstance(g.get("hooks"), list) else [g] if g.get("command") else []
                for h in inner:
                    if not isinstance(h, dict) or h.get("type", "command") != "command" or not h.get("command"):
                        continue
                    self.hooks.append({"host": host, "source": source, "event": event,
                                       "matcher": g.get("matcher", ""), "command": h["command"],
                                       "timeout": h.get("timeout"), "cwd": plugin_root, "file": hooks_json})

    def _scan_mcp(self, path, source, cwd, host, key="mcpServers"):
        try:
            data = json.loads(_safe_read(path))
        except ValueError:
            self.errors.append(f"invalid JSON: {path}")
            return
        servers = data.get(key) if isinstance(data, dict) else None
        if not isinstance(servers, dict):
            return
        for name, cfg in servers.items():
            if isinstance(cfg, dict) and name not in self.mcp:
                self.mcp[name] = {"config": cfg, "source": source, "cwd": cwd, "file": path, "host": host}

    def _scan_plugins(self, hkey, host):
        spec = host.get("plugins")
        if not spec:
            return
        found, seen = [], set()

        def add(d, src):
            d = os.path.abspath(d)
            if d in seen or not os.path.isdir(d):
                return
            seen.add(d)
            found.append((d, src))

        inst = spec.get("installed_json")
        if inst:
            inst = _fill(inst, host)
            if os.path.isfile(inst):
                try:
                    data = json.loads(_safe_read(inst))
                    for entries in (data.get("plugins") or {}).values():
                        for e in entries if isinstance(entries, list) else [entries]:
                            if isinstance(e, dict) and e.get("installPath"):
                                add(e["installPath"], f"installed:{e.get('scope', '?')}")
                except ValueError:
                    self.errors.append(f"invalid JSON: {inst}")
        for tpl in spec.get("dirs", []):
            for d in _expand_paths(tpl, host):
                if any(os.path.isfile(os.path.join(d, m)) for m in spec["manifests"]):
                    add(d, "cache")
        for d in sorted(glob.glob(os.path.join(_store_dir(), "plugins", "*"))):
            if any(os.path.isfile(os.path.join(d, m)) for m in ("plugin.json", ".claude-plugin/plugin.json")):
                add(d, "brainstem-store")

        for pdir, source in found:
            manifest, mpath = None, None
            for m in list(spec["manifests"]) + ["plugin.json", ".claude-plugin/plugin.json"]:
                cand = os.path.join(pdir, m)
                if os.path.isfile(cand):
                    try:
                        manifest, mpath = json.loads(_safe_read(cand)), cand
                    except ValueError:
                        manifest, mpath = {"_error": f"invalid JSON in {cand}"}, cand
                    break
            base = os.path.basename(pdir.rstrip(os.sep))
            if re.match(r"^[0-9a-f.\-]+$", base):  # <marketplace>/<plugin>/<version> layout
                base = os.path.basename(os.path.dirname(pdir.rstrip(os.sep)))
            if manifest is None:
                manifest = {"name": base, "_bare": True}
            if "_error" in manifest:
                self.errors.append(manifest["_error"])
            pname = str(manifest.get("name") or base)
            if pname in self.plugins:
                if os.path.realpath(pdir) != os.path.realpath(self.plugins[pname]["dir"]):
                    pname = f"{pname}@{hkey}"
                    if pname in self.plugins:
                        continue
                else:
                    continue
            entry = {"name": pname, "dir": pdir, "manifest": manifest, "manifest_path": mpath, "source": source,
                     "host": hkey, "skills": [], "commands": [], "agents": [], "hooks": 0, "mcp": []}
            self.plugins[pname] = entry
            before = set(self.skills)
            self._scan_skill_root(os.path.join(pdir, spec["skills_subdir"]), hkey, f"plugin:{source}", pname)
            entry["skills"] = sorted(set(self.skills) - before)
            before = set(self.commands)
            for sub, suf in ((spec["commands_subdir"], ".md"), ("commands", ".md"), ("prompts", ".prompt.md")):
                self._scan_md_dir(os.path.join(pdir, sub), suf, self.commands, "command", hkey, f"plugin:{source}", pname)
            entry["commands"] = sorted(set(self.commands) - before)
            before = set(self.agents)
            for suf in (".agent.md", ".md"):
                self._scan_md_dir(os.path.join(pdir, spec["agents_subdir"]), suf, self.agents, "agent", hkey, f"plugin:{source}", pname)
            entry["agents"] = sorted(set(self.agents) - before)
            nh = len(self.hooks)
            for hf in spec["hooks_files"]:
                if os.path.isfile(os.path.join(pdir, hf)):
                    self._scan_hooks(os.path.join(pdir, hf), f"plugin:{pname}", pdir, hkey)
                    break
            entry["hooks"] = len(self.hooks) - nh
            before = set(self.mcp)
            mcp_file = manifest.get("mcpServers") if isinstance(manifest.get("mcpServers"), str) else spec["mcp_file"]
            mp = os.path.join(pdir, mcp_file)
            if os.path.isfile(mp):
                self._scan_mcp(mp, f"plugin:{pname}", pdir, hkey)
            elif isinstance(manifest.get("mcpServers"), dict):
                for n, cfg in manifest["mcpServers"].items():
                    self.mcp.setdefault(n, {"config": cfg, "source": f"plugin:{pname}", "cwd": pdir, "file": mpath, "host": hkey})
            entry["mcp"] = sorted(set(self.mcp) - before)

    def scan(self):
        proj = _project_dir()
        for hkey, host in _hosts().items():
            for tpl in host.get("skills", []):
                root = _fill(tpl, host)
                if os.path.isdir(root):
                    self.roots.append(root)
                    self._scan_skill_root(root, hkey, "project" if root.startswith(proj) else "user")
            for spec in host.get("commands", []):
                root = _fill(spec["dir"], host)
                self._scan_md_dir(root, spec["suffix"], self.commands, "command", hkey, "project" if root.startswith(proj) else "user")
            for spec in host.get("agents", []):
                root = _fill(spec["dir"], host)
                self._scan_md_dir(root, spec["suffix"], self.agents, "agent", hkey, "project" if root.startswith(proj) else "user")
            self._scan_plugins(hkey, host)
            for tpl in host.get("hooks", []):
                for f in _expand_paths(tpl, host):
                    if os.path.isfile(f):
                        self._scan_hooks(f, f"{hkey}:{os.path.relpath(f, proj) if f.startswith(proj) else os.path.basename(f)}", os.path.dirname(f), hkey)
            for spec in host.get("mcp", []):
                f = _fill(spec["file"], host)
                if os.path.isfile(f):
                    self._scan_mcp(f, "project" if f.startswith(proj) else f"user:{hkey}", proj, hkey, spec.get("key", "mcpServers"))
            for tpl in host.get("instructions", []):
                for f in _expand_paths(tpl, host):
                    if os.path.isfile(f) and os.path.realpath(f) not in {os.path.realpath(x["path"]) for x in self.instructions}:
                        self.instructions.append({"host": hkey, "path": f, "size": os.path.getsize(f)})
        extra = _env("HOST_COMPAT_ROOTS", "")
        for r in [os.path.expanduser(r) for r in extra.split(os.pathsep) if r.strip()]:
            if os.path.isdir(r):
                self.roots.append(r)
                self._scan_skill_root(r, "extra", "extra")
        return self

    def find(self, name, host=None):
        if not name:
            return None
        n = name.strip().lstrip("/")
        buckets = (self.skills, self.commands, self.agents)
        for pred in (lambda k, it: k == n, lambda k, it: it["short"] == n,
                     lambda k, it: k.lower() == n.lower() or it["short"].lower() == n.lower()):
            for bucket in buckets:
                for key, item in bucket.items():
                    if pred(key, item) and (not host or item["host"] == host):
                        return item
        return None


_catalog_cache = {"sig": None, "catalog": None, "built": 0.0}
_catalog_lock = threading.Lock()


def _get_catalog(force=False):
    sig_paths = []
    for host in _hosts().values():
        home = _host_home(host)
        sig_paths += [home, os.path.join(home, "skills"), os.path.join(home, "plugins"), os.path.join(home, "installed-plugins")]
    proj = _project_dir()
    sig_paths += [os.path.join(proj, ".claude"), os.path.join(proj, ".github"), os.path.join(proj, ".agents"),
                  os.path.join(_store_dir(), "plugins")]
    sig = (proj, _env("HOST_COMPAT_ROOTS", ""), _tree_mtime(sig_paths))
    with _catalog_lock:
        if not force and _catalog_cache["catalog"] is not None and _catalog_cache["sig"] == sig \
                and time.time() - _catalog_cache["built"] < 300:
            return _catalog_cache["catalog"]
        cat = _Catalog().scan()
        _catalog_cache.update({"sig": sig, "catalog": cat, "built": time.time()})
        return cat


# ── MCP client (stdio + streamable HTTP) ───────────────────────────────────

_MCP_PROTOCOL = "2025-06-18"


class _McpClient:
    def __init__(self, name, entry, timeout):
        self.name, self.cfg, self.timeout = name, entry["config"], timeout
        self.cwd = entry.get("cwd") or None
        self.proc, self._id, self._lines, self._reader = None, 0, [], None
        self._lock = threading.Lock()
        kind = (self.cfg.get("type") or ("http" if self.cfg.get("url") else "stdio")).lower()
        self.kind = "stdio" if kind in ("local", "stdio") else "http"  # copilot says "local"
        self.session_id = None

    def _start_stdio(self):
        command = _expand_cmd(str(self.cfg.get("command", "")), self.cwd)
        args = [_expand_cmd(str(a), self.cwd) for a in (self.cfg.get("args") or [])]
        env = dict(os.environ)
        env.update({k: _expand_cmd(str(v), self.cwd) for k, v in (self.cfg.get("env") or {}).items()})
        self.proc = subprocess.Popen([command] + args, cwd=self.cwd, env=env, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)

        def pump():
            for line in self.proc.stdout:
                with self._lock:
                    self._lines.append(line)

        self._reader = threading.Thread(target=pump, daemon=True)
        self._reader.start()

    def _rpc(self, method, params=None, notify=False):
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        if not notify:
            self._id += 1
            msg["id"] = self._id
        return self._rpc_stdio(msg, notify) if self.kind == "stdio" else self._rpc_http(msg, notify)

    def _rpc_stdio(self, msg, notify):
        if self.proc is None:
            self._start_stdio()
        if self.proc.poll() is not None:
            raise RuntimeError(f"MCP server {self.name!r} exited early: {(self.proc.stderr.read() or '')[:500]}")
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        if notify:
            return None
        deadline = time.time() + self.timeout
        while time.time() < deadline:
            with self._lock:
                pending, self._lines = self._lines, []
            for line in pending:
                try:
                    obj = json.loads(line.strip()) if line.strip() else None
                except ValueError:
                    continue
                if obj and obj.get("id") == msg["id"]:
                    if "error" in obj:
                        raise RuntimeError(f"MCP error from {self.name!r}: {json.dumps(obj['error'])[:800]}")
                    return obj.get("result")
            if self.proc.poll() is not None:
                raise RuntimeError(f"MCP server {self.name!r} exited: {(self.proc.stderr.read() or '')[:500]}")
            time.sleep(0.02)
        raise RuntimeError(f"MCP server {self.name!r} did not answer {msg['method']} within {self.timeout}s")

    def _rpc_http(self, msg, notify):
        url = _expand_cmd(str(self.cfg.get("url", "")), self.cwd)
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        headers.update({k: _expand_cmd(str(v), self.cwd) for k, v in (self.cfg.get("headers") or {}).items()})
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        req = urllib.request.Request(url, data=json.dumps(msg).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            self.session_id = resp.headers.get("Mcp-Session-Id") or self.session_id
            raw = resp.read().decode("utf-8", "replace")
            ctype = resp.headers.get("Content-Type", "")
        if notify:
            return None
        payloads = [ln[5:].strip() for ln in raw.splitlines() if ln.startswith("data:")] if "text/event-stream" in ctype else [raw]
        for p in payloads:
            try:
                obj = json.loads(p)
            except ValueError:
                continue
            if obj.get("id") == msg["id"]:
                if "error" in obj:
                    raise RuntimeError(f"MCP error from {self.name!r}: {json.dumps(obj['error'])[:800]}")
                return obj.get("result")
        raise RuntimeError(f"MCP server {self.name!r}: no response for {msg['method']}")

    def initialize(self):
        res = self._rpc("initialize", {"protocolVersion": _MCP_PROTOCOL, "capabilities": {},
                                       "clientInfo": {"name": "rapp-brainstem-host-compat", "version": "1.0"}})
        self._rpc("notifications/initialized", {}, notify=True)
        return res or {}

    def list_tools(self):
        tools, cursor = [], None
        for _ in range(20):
            res = self._rpc("tools/list", {"cursor": cursor} if cursor else {}) or {}
            tools.extend(res.get("tools") or [])
            cursor = res.get("nextCursor")
            if not cursor:
                break
        return tools

    def call_tool(self, tool, arguments):
        return self._rpc("tools/call", {"name": tool, "arguments": arguments or {}}) or {}

    def close(self):
        if self.proc and self.proc.poll() is None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=3)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass


# ── transcript index (both hosts, incremental, FTS5 when available) ────────

_MSG_CAP = 6000


def _iter_claude_jsonl(path):
    """Yield (role, ts, cwd, text, title) from a Claude Code session file."""
    title = ""
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            # "type" is rarely the first key in Claude's lines; a whole-line substring test is
            # still far cheaper than json.loads on every tool-result line.
            if not any(k in line for k in ('"type":"user"', '"type":"assistant"', '"type":"summary"',
                                           '"type": "user"', '"type": "assistant"', '"type": "summary"')):
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            t = d.get("type")
            if t == "summary":
                title = str(d.get("summary") or title)
                continue
            if t not in ("user", "assistant") or d.get("isMeta"):
                continue
            content = (d.get("message") or {}).get("content")
            if isinstance(content, str):
                text = content
            elif isinstance(content, list):
                text = "\n".join(str(c.get("text", "")) for c in content
                                 if isinstance(c, dict) and c.get("type") == "text")
            else:
                text = ""
            text = text.strip()
            if not text or text.startswith("<command-name>") or text.startswith("<local-command-stdout>"):
                continue
            yield t, str(d.get("timestamp", "")), str(d.get("cwd", "")), text[:_MSG_CAP], title


def _iter_copilot_events(path):
    """Yield (role, ts, cwd, text, title) from a Copilot CLI events.jsonl."""
    cwd, title = "", ""
    ws = os.path.join(os.path.dirname(path), "workspace.yaml")
    for line in _safe_read(ws, 4000).splitlines():
        if line.startswith("cwd:"):
            cwd = line[4:].strip()
        elif line.startswith("name:"):
            title = line[5:].strip()
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            head = line[:60]
            if '"user.message"' not in head and '"assistant.message"' not in head and '"session.start"' not in head:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            t, data = d.get("type"), d.get("data") or {}
            if t == "session.start":
                cwd = cwd or str((data.get("context") or {}).get("cwd", ""))
                continue
            text = str(data.get("content") or "").strip()
            if not text:
                continue
            role = "user" if t == "user.message" else "assistant"
            yield role, str(d.get("timestamp", "")), cwd, text[:_MSG_CAP], title


_TRANSCRIPT_FORMATS = {"claude-jsonl": _iter_claude_jsonl, "copilot-events": _iter_copilot_events}


class _TranscriptIndex:
    def __init__(self, db_path):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db = sqlite3.connect(db_path, timeout=30)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS files (path TEXT PRIMARY KEY, host TEXT, session TEXT, mtime REAL, size INTEGER, cwd TEXT, title TEXT, messages INTEGER)")
        try:
            self.db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS msgs USING fts5(text, host UNINDEXED, session UNINDEXED, role UNINDEXED, ts UNINDEXED, cwd UNINDEXED, path UNINDEXED, title UNINDEXED)")
            self.fts = True
        except sqlite3.OperationalError:
            self.db.execute("CREATE TABLE IF NOT EXISTS msgs (text, host, session, role, ts, cwd, path, title)")
            self.fts = False
        self.db.commit()

    def candidates(self, days):
        """Newest-first list of (path, host, fmt, mtime, size) inside the window."""
        cutoff = time.time() - days * 86400
        out = []
        for hkey, host in _hosts().items():
            spec = host.get("transcripts")
            if not spec:
                continue
            fmt = spec["format"]
            for p in _expand_paths(spec["glob"], host):
                try:
                    st = os.stat(p)
                except OSError:
                    continue
                if st.st_mtime >= cutoff and st.st_size > 0:
                    out.append((p, hkey, fmt, st.st_mtime, st.st_size))
        # newest-first PER HOST, then interleaved, so a host with few large files (Claude Code)
        # is never starved by a host with tens of thousands of small ones (Copilot CLI).
        by_host = {}
        for r in sorted(out, key=lambda r: -r[3]):
            by_host.setdefault(r[1], []).append(r)
        merged, queues = [], list(by_host.values())
        while queues:
            for q in list(queues):
                merged.append(q.pop(0))
                if not q:
                    queues.remove(q)
        return merged

    def refresh(self, days, budget_seconds):
        """Index changed/new files newest-first until the time budget runs out."""
        started = time.time()
        cands = self.candidates(days)
        known = {r[0]: (r[1], r[2]) for r in self.db.execute("SELECT path, mtime, size FROM files")}
        todo = [c for c in cands if known.get(c[0]) != (c[3], c[4])]
        done = 0
        for path, hkey, fmt, mtime, size in todo:
            if time.time() - started > budget_seconds:
                break
            session = os.path.basename(os.path.dirname(path)) if fmt == "copilot-events" else os.path.basename(path)[:-6]
            rows, cwd, title = [], "", ""
            try:
                for role, ts, c, text, t in _TRANSCRIPT_FORMATS[fmt](path):
                    cwd, title = c or cwd, t or title
                    rows.append((text, hkey, session, role, ts, cwd, path, title))
            except OSError:
                continue
            rows = [(r[0], r[1], r[2], r[3], r[4], r[5] or cwd, r[6], title) for r in rows]
            with self.db:
                self.db.execute("DELETE FROM msgs WHERE path = ?", (path,))
                self.db.executemany("INSERT INTO msgs (text, host, session, role, ts, cwd, path, title) VALUES (?,?,?,?,?,?,?,?)", rows)
                self.db.execute("INSERT OR REPLACE INTO files VALUES (?,?,?,?,?,?,?,?)",
                                (path, hkey, session, mtime, size, cwd, title, len(rows)))
            done += 1
        return {"indexed_now": done, "pending": max(0, len(todo) - done), "in_window": len(cands),
                "seconds": round(time.time() - started, 1)}

    def stats(self):
        files = self.db.execute("SELECT host, COUNT(*), COALESCE(SUM(messages),0) FROM files GROUP BY host").fetchall()
        return {h: {"sessions": n, "messages": m} for h, n, m in files}

    def search(self, query, host=None, role=None, cwd=None, limit=20, since_iso=None):
        where, params = [], []
        if since_iso:
            where.append("ts >= ?")
            params.append(since_iso)
        if host:
            where.append("host = ?")
            params.append(host)
        if role:
            where.append("role = ?")
            params.append(role)
        if cwd:
            where.append("cwd LIKE ?")
            params.append(f"%{cwd}%")
        if self.fts:
            toks = [t for t in re.findall(r"[\w'\-]+", query) if t]
            match = " ".join('"' + t.replace('"', '""') + '"' for t in toks) or '""'
            sql = ("SELECT host, session, role, ts, cwd, path, title, snippet(msgs, 0, '>>', '<<', ' … ', 24) "
                   "FROM msgs WHERE msgs MATCH ? " + "".join(" AND " + w for w in where) + " ORDER BY ts DESC LIMIT ?")
            params = [match] + params + [limit]
        else:
            like = f"%{query}%"
            sql = ("SELECT host, session, role, ts, cwd, path, title, substr(text, 1, 240) FROM msgs WHERE text LIKE ? "
                   + "".join(" AND " + w for w in where) + " ORDER BY ts DESC LIMIT ?")
            params = [like] + params + [limit]
        return self.db.execute(sql, params).fetchall()

    def session(self, session, limit=200):
        rows = self.db.execute("SELECT role, ts, text, cwd, title, host, path FROM msgs WHERE session LIKE ? ORDER BY ts LIMIT ?",
                               (session + "%", limit)).fetchall()
        return rows

    def close(self):
        self.db.close()


# ── promoted-agent template (skill -> native brainstem tool) ───────────────

_PROMOTED_TEMPLATE = '''"""{class_name} -- skill {skill_name!r} promoted into a native RAPP agent.

Generated by HostCompat (action="promote"). Self-contained: the SKILL.md body is
embedded, and bundled scripts still run from the original skill directory when it
exists. Regenerate with HostCompat rather than editing the embedded body.
Skill sha256: {sha}
"""

import json
import os
import shlex
import subprocess

from agents.basic_agent import BasicAgent

SKILL_DIR = {skill_dir!r}
SKILL_BODY = {body!r}
SKILL_META = {meta!r}


class {class_name}(BasicAgent):
    def __init__(self):
        self.name = {tool_name!r}
        self.metadata = {{
            "name": self.name,
            "description": {description!r},
            "parameters": {{
                "type": "object",
                "properties": {{
                    "task": {{"type": "string", "description": "What the user wants done with this skill (free text)."}},
                    "script": {{"type": "string", "description": "Optional: relative path of a bundled script to run (e.g. scripts/x.py)."}},
                    "args": {{"type": "string", "description": "Optional shell-style arguments for the script."}},
                    "read": {{"type": "string", "description": "Optional: relative path of a bundled reference file to return."}}
                }},
                "required": []
            }}
        }}
        super().__init__(self.name, self.metadata)  # works with both BasicAgent signatures

    def _confine(self, rel):
        base = os.path.realpath(SKILL_DIR)
        target = os.path.realpath(os.path.join(base, rel))
        if target != base and not target.startswith(base + os.sep):
            raise ValueError("path escapes the skill directory")
        return target

    def perform(self, task="", script="", args="", read="", **_):
        if read:
            try:
                with open(self._confine(read), "r", encoding="utf-8", errors="replace") as f:
                    return f.read()[:40000]
            except (OSError, ValueError) as e:
                return "Cannot read " + read + ": " + str(e)
        if script:
            try:
                path = self._confine(script)
            except ValueError as e:
                return str(e)
            argv = [path] + shlex.split(args or "")
            if path.endswith(".py"):
                argv = ["python3"] + argv
            elif path.endswith(".sh"):
                argv = ["bash"] + argv
            try:
                p = subprocess.run(argv, cwd=SKILL_DIR, capture_output=True, text=True, timeout=120)
                return json.dumps({{"exit": p.returncode, "stdout": p.stdout[-8000:], "stderr": p.stderr[-2000:]}}, indent=2)
            except subprocess.TimeoutExpired:
                return "script timed out after 120s"
        resources = []
        if os.path.isdir(SKILL_DIR):
            for root, _dirs, files in os.walk(SKILL_DIR):
                for fn in files:
                    if fn != "SKILL.md":
                        resources.append(os.path.relpath(os.path.join(root, fn), SKILL_DIR))
        header = "# Skill: " + {skill_name!r} + "\\n"
        if task:
            header += "User task: " + task + "\\n"
        if resources:
            header += "Bundled files (pass read=<path> or script=<path>): " + ", ".join(sorted(resources)[:40]) + "\\n"
        return header + "\\n" + SKILL_BODY
'''


# ── the agent ──────────────────────────────────────────────────────────────

_ACTIONS = ["list", "load", "read", "run", "hook", "mcp_tools", "mcp_call", "install", "uninstall",
            "promote", "export", "instructions", "transcripts", "transcript", "index", "doctor", "refresh"]


class HostCompatAgent(BasicAgent):
    def __init__(self):
        self.name = "HostCompat"
        self.metadata = {
            "name": self.name,
            "description": (
                "Bridge to everything agent-host-shaped on this machine, across Claude Code, GitHub Copilot CLI and "
                "the open Agent Skills layout: skills (SKILL.md), plugins, slash commands / prompts, subagent personas, "
                "hooks, MCP servers, instruction files (CLAUDE.md, AGENTS.md, copilot-instructions.md) and local "
                "session transcripts. action='list' shows what exists; 'load' pulls a skill/command/persona's "
                "instructions into the conversation before doing that kind of work; 'read' returns a bundled file; "
                "'run' executes a skill's bundled script; 'mcp_tools'/'mcp_call' use an MCP server; 'install' adds a "
                "plugin from a path or git URL; 'promote' compiles a skill into a native Brainstem agent; 'export' "
                "turns an agent into a SKILL.md; 'hook' fires a hook; 'instructions' returns the project's instruction "
                "files; 'transcripts' searches the user's own past CODING-ASSISTANT CHAT HISTORY — Claude Code and "
                "GitHub Copilot CLI session logs on this machine — across both hosts at once (query=...; this is the "
                "tool for 'what did I ask Claude/Copilot about X', 'find my earlier session where...', NOT for meeting "
                "or call transcripts); 'transcript' reads one session by id; 'index' backfills the session index; "
                "'doctor' is a health report."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": _ACTIONS, "description": "What to do."},
                    "name": {"type": "string", "description": "Skill / command / persona / plugin / MCP server / agent / session id (plugin-qualified 'plugin:name' allowed)."},
                    "host": {"type": "string", "enum": ["all", "claude-code", "copilot-cli", "agent-skills"],
                             "description": "Restrict to one host's catalog or transcripts (default all)."},
                    "kind": {"type": "string", "enum": ["all", "skills", "plugins", "commands", "agents", "hooks", "mcp", "instructions"],
                             "description": "For list: which catalog to show (default all)."},
                    "query": {"type": "string", "description": "For list: substring filter. For transcripts: the search terms (all must match)."},
                    "path": {"type": "string", "description": "For read/run: file path relative to the skill or plugin directory. For export: output directory."},
                    "args": {"type": "string", "description": "For load ($ARGUMENTS), run (script args), or hook (matcher / tool name)."},
                    "stdin": {"type": "string", "description": "For run/hook: text (usually JSON) sent on stdin."},
                    "tool": {"type": "string", "description": "For mcp_call: the MCP tool name."},
                    "arguments": {"type": "object", "description": "For mcp_call: the tool's arguments object."},
                    "source": {"type": "string", "description": "For install: local directory path or git URL of a plugin (or a bare skill folder)."},
                    "role": {"type": "string", "enum": ["user", "assistant"], "description": "For transcripts: only messages from this role."},
                    "cwd": {"type": "string", "description": "For transcripts: only sessions whose working directory contains this text."},
                    "days": {"type": "integer", "description": "For transcripts/index: how many days back to index (default 30)."},
                    "limit": {"type": "integer", "description": "For transcripts/transcript: max results (default 20 / 200)."},
                    "timeout": {"type": "integer", "description": "Seconds to allow a script/hook/MCP call or an index pass (default 120)."},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)  # works with both BasicAgent signatures

    # -- system prompt catalog (progressive disclosure, capped, degrades gracefully)
    def system_context(self):
        cap = _int_env("HOST_COMPAT_CONTEXT_CHARS", 6000)
        if cap <= 0:
            return None
        try:
            cat = _get_catalog()
        except Exception as e:  # never break /chat
            return f"<host_compat>catalog unavailable: {e}</host_compat>"
        if not (cat.skills or cat.commands or cat.agents or cat.mcp):
            return None
        head = ("<host_compat>\nSkills, commands, personas and MCP servers from Claude Code and GitHub Copilot CLI are "
                "available through the HostCompat tool. When a task matches an entry below, call "
                "HostCompat(action=\"load\", name=...) FIRST and follow the returned instructions; action=\"list\" "
                "with a query shows the full catalog. For questions about the user's PAST CLAUDE CODE OR COPILOT CLI "
                "CHATS (\"what did I ask Copilot about X\", \"find my session where...\"), call "
                "HostCompat(action=\"transcripts\", query=...) — it searches both hosts' session logs at once.\n")
        tail = "</host_compat>"
        budget = cap - len(head) - len(tail) - 64

        def render(desc_len):
            lines = []

            def section(label, items):
                if not items:
                    return
                if desc_len == 0:
                    lines.append(f"{label} ({len(items)}): " + ", ".join(items))
                    return
                lines.append(f"{label} ({len(items)}):")
                for key, item in items.items():
                    d = _one_line(item.get("description", "")).split(". ")[0][:desc_len]
                    lines.append(f"- {key}: {d}" if d else f"- {key}")

            section("Skills", cat.skills)
            section("Slash commands / prompts", cat.commands)
            section("Subagent personas", cat.agents)
            if cat.mcp:
                lines.append(f"MCP servers ({len(cat.mcp)}): " + ", ".join(sorted(cat.mcp)) + "  (action=\"mcp_tools\" then \"mcp_call\")")
            return lines

        out = None
        for desc_len in (90, 50, 0):  # a dropped skill can never auto-trigger, so drop last
            lines = render(desc_len)
            if sum(len(ln) + 1 for ln in lines) <= budget:
                out = lines
                break
        if out is None:
            out, used, dropped = [], 0, 0
            for ln in lines:
                if used + len(ln) + 1 > budget:
                    dropped += 1
                    continue
                out.append(ln)
                used += len(ln) + 1
            if dropped:
                out.append(f"(+{dropped} more entries; use action=\"list\" to see them)")
        return head + "\n".join(out) + "\n" + tail

    # -- dispatch ------------------------------------------------------------
    def perform(self, action="list", operation=None, **kw):
        action = operation or action or "list"  # RAR convention is `operation`; both work
        handler = getattr(self, f"_do_{action}", None)
        if handler is None:
            return f"Unknown action {action!r}. Valid: {', '.join(_ACTIONS)}."
        try:
            return handler(**kw)
        except Exception as e:
            return f"HostCompat {action} failed: {type(e).__name__}: {e}"

    def _timeout(self, kw, cap=600):
        try:
            t = int(kw.get("timeout")) if kw.get("timeout") is not None else _int_env("HOST_COMPAT_TIMEOUT", 120)
        except (TypeError, ValueError):
            t = _int_env("HOST_COMPAT_TIMEOUT", 120)
        return max(1, min(t, cap))

    @staticmethod
    def _host_filter(host):
        return None if not host or host == "all" else host

    # -- list ----------------------------------------------------------------
    def _do_list(self, kind="all", query="", host="", **_):
        cat = _get_catalog()
        q, hf = (query or "").lower().strip(), self._host_filter(host)
        kind = (kind or "all").lower()

        def ok(item):
            if hf and item.get("host") != hf:
                return False
            return not q or q in item["name"].lower() or q in item.get("description", "").lower()

        def row(i, prefix=""):
            return f"- {prefix}{i['name']} [{i['host']}/{i['source']}] — {_one_line(i['description'])[:160]}"

        out = []
        if kind in ("all", "skills"):
            rows = [i for i in cat.skills.values() if ok(i)]
            out.append(f"## Skills ({len(rows)})")
            out += [row(i) for i in rows]
        if kind in ("all", "commands"):
            rows = [i for i in cat.commands.values() if ok(i)]
            out.append(f"\n## Slash commands / prompts ({len(rows)})")
            out += [row(i, "/") for i in rows]
        if kind in ("all", "agents"):
            rows = [i for i in cat.agents.values() if ok(i)]
            out.append(f"\n## Subagent personas ({len(rows)})")
            out += [row(i) for i in rows]
        if kind in ("all", "plugins"):
            rows = [p for p in cat.plugins.values() if (not hf or p["host"] == hf) and
                    (not q or q in p["name"].lower() or q in str(p["manifest"].get("description", "")).lower())]
            out.append(f"\n## Plugins ({len(rows)})")
            for p in rows:
                m = p["manifest"]
                out.append(f"- {p['name']} v{m.get('version', '?')} [{p['host']}/{p['source']}] — {str(m.get('description', ''))[:140]}"
                           f" | skills={len(p['skills'])} commands={len(p['commands'])} agents={len(p['agents'])} hooks={p['hooks']} mcp={len(p['mcp'])}")
        if kind in ("all", "hooks"):
            rows = [h for h in cat.hooks if (not hf or h["host"] == hf) and
                    (not q or q in h["event"].lower() or q in h["command"].lower() or q in h["source"].lower())]
            out.append(f"\n## Hooks ({len(rows)})")
            out += [f"- {h['event']}" + (f"[{h['matcher']}]" if h["matcher"] else "") + f" ({h['host']}/{h['source']}): {h['command'][:120]}" for h in rows]
        if kind in ("all", "mcp"):
            rows = {n: e for n, e in cat.mcp.items() if (not hf or e["host"] == hf) and (not q or q in n.lower())}
            out.append(f"\n## MCP servers ({len(rows)})")
            for n, e in rows.items():
                c = e["config"]
                what = c.get("url") or " ".join([str(c.get("command", ""))] + [str(a) for a in c.get("args", [])])
                out.append(f"- {n} [{e['host']}/{e['source']}] {c.get('type') or ('http' if c.get('url') else 'stdio')}: {what[:120]}")
        if kind in ("all", "instructions"):
            rows = [i for i in cat.instructions if (not hf or i["host"] == hf) and (not q or q in i["path"].lower())]
            out.append(f"\n## Instruction files ({len(rows)})")
            out += [f"- {i['path']} [{i['host']}] {i['size']} bytes" for i in rows]
        if cat.errors:
            out.append("\n## Parse errors")
            out += [f"- {e}" for e in cat.errors[:20]]
        return "\n".join(out).strip() or "Nothing host-shaped found."

    # -- load ----------------------------------------------------------------
    def _do_load(self, name="", args="", host="", **_):
        cat = _get_catalog()
        item = cat.find(name, self._host_filter(host))
        if item is None:
            near = [k for k in list(cat.skills) + list(cat.commands) + list(cat.agents)
                    if name and name.lower().replace("/", "") in k.lower()][:8]
            return f"No skill/command/persona named {name!r}." + (f" Close matches: {', '.join(near)}" if near else " Try action='list'.")
        meta, body = _parse_frontmatter(_safe_read(item["path"], 400_000))
        body = body.strip()
        if item["kind"] == "command":
            body = _substitute_arguments(body, args)
        lines = [f"# {item['kind'].capitalize()}: {item['name']}", f"Host: {item['host']}", f"Source: {item['path']}"]
        if item.get("plugin"):
            lines.append(f"Plugin: {item['plugin']}")
        for k in ("allowed-tools", "tools", "model", "argument-hint", "mode", "compatibility", "license"):
            if meta.get(k):
                lines.append(f"{k}: {meta[k]}")
        if item["kind"] == "agent":
            lines.append("Use this as a persona: adopt the instructions below for the current task, then answer as that agent.")
        elif item["kind"] == "command":
            lines.append("This is a slash-command / prompt file; treat the text below as the user's instruction.")
        else:
            files, extra = _resource_index(item["dir"])
            if files:
                lines.append("Bundled files (action='read' path=<file> for references, action='run' path=<script> to execute): "
                             + ", ".join(files) + (f", +{extra} more" if extra else ""))
        return "\n".join(lines) + "\n\n" + _clip(body, 60_000)

    # -- read / run ----------------------------------------------------------
    def _resolve_dir(self, name, host=""):
        cat = _get_catalog()
        item = cat.find(name, self._host_filter(host))
        if item is not None:
            return item["dir"], item
        p = cat.plugins.get((name or "").strip())
        if p:
            return p["dir"], p
        raise ValueError(f"unknown skill/command/persona/plugin {name!r}")

    def _do_read(self, name="", path="", host="", **_):
        base, _item = self._resolve_dir(name, host)
        target = _confine(base, path)
        if os.path.isdir(target):
            return f"Directory {path or '.'} in {name}:\n" + "\n".join(sorted(os.listdir(target))[:200])
        if not os.path.isfile(target):
            return f"No file {path!r} in {name}."
        return _clip(_safe_read(target, 400_000), 60_000)

    def _do_run(self, name="", path="", args="", stdin=None, host="", **kw):
        base, item = self._resolve_dir(name, host)
        if not path:
            files, _ = _resource_index(base)
            scripts = [f for f in files if f.startswith("scripts" + os.sep) or f.endswith((".py", ".sh", ".js", ".ts"))]
            return "Pass path=<script>. Runnable files: " + (", ".join(scripts) if scripts else "none found")
        target = _confine(base, path)
        if not os.path.isfile(target):
            return f"No script {path!r} in {name}."
        extra = shlex.split(args) if isinstance(args, str) and args.strip() else [str(a) for a in args] if isinstance(args, (list, tuple)) else []
        argv = [target] + extra
        if target.endswith(".py"):
            argv = [sys.executable] + argv
        elif target.endswith(".sh"):
            argv = ["bash"] + argv
        elif target.endswith((".js", ".mjs")):
            argv = ["node"] + argv
        elif not os.access(target, os.X_OK):
            argv = ["bash"] + argv
        plugin_root = base
        if isinstance(item, dict) and item.get("plugin"):
            plugin_root = _get_catalog().plugins.get(item["plugin"], {}).get("dir", base)
        res = _run_subprocess(argv, cwd=base, timeout=self._timeout(kw), stdin_text=stdin,
                              env_extra={"CLAUDE_PLUGIN_ROOT": plugin_root, "COPILOT_PLUGIN_ROOT": plugin_root,
                                         "CLAUDE_SKILL_DIR": base, "SKILL_DIR": base})
        return json.dumps({"command": " ".join(shlex.quote(a) for a in argv), "cwd": base, "exit": res["exit"],
                           "seconds": res["seconds"], "stdout": _clip(res["stdout"], 20_000),
                           "stderr": _clip(res["stderr"], 6_000)}, indent=2)

    # -- hooks ---------------------------------------------------------------
    def _do_hook(self, name="", args="", stdin=None, host="", **kw):
        cat = _get_catalog()
        event, hf = (name or "").strip(), self._host_filter(host)
        if not event:
            return "Pass name=<event> (e.g. Stop, PreToolUse, PostToolUse, UserPromptSubmit, SessionStart)."
        want = [h for h in cat.hooks if h["event"].lower() == event.lower() and (not hf or h["host"] == hf)]
        if args:
            want = [h for h in want if not h["matcher"] or re.search(h["matcher"], str(args))]
        if not want:
            return f"No hooks registered for event {event!r}" + (f" matching {args!r}" if args else "") + "."
        payload = stdin if stdin is not None else json.dumps({"hook_event_name": event, "session_id": "brainstem",
                                                              "cwd": _project_dir(), "tool_name": args or ""})
        results = []
        for h in want:
            cmd = _expand_cmd(h["command"], h["cwd"])
            t = h.get("timeout") or self._timeout(kw)
            res = _run_subprocess(cmd, cwd=h["cwd"], timeout=min(int(t), 600), stdin_text=payload,
                                  env_extra={"CLAUDE_PLUGIN_ROOT": h["cwd"], "COPILOT_PLUGIN_ROOT": h["cwd"]}, shell=True)
            results.append({"host": h["host"], "source": h["source"], "event": h["event"], "matcher": h["matcher"],
                            "command": cmd, "exit": res["exit"], "stdout": _clip(res["stdout"], 8000), "stderr": _clip(res["stderr"], 3000)})
        return json.dumps(results, indent=2)

    # -- MCP -----------------------------------------------------------------
    def _mcp(self, name, kw):
        cat = _get_catalog()
        entry = cat.mcp.get((name or "").strip())
        if entry is None:
            return None, f"No MCP server named {name!r}. Known: {', '.join(sorted(cat.mcp)) or 'none'}."
        return _McpClient(name, entry, self._timeout(kw)), None

    def _do_mcp_tools(self, name="", **kw):
        client, err = self._mcp(name, kw)
        if err:
            return err
        try:
            info = client.initialize()
            tools = client.list_tools()
        finally:
            client.close()
        si = info.get("serverInfo", {})
        lines = [f"MCP server {name} ({si.get('name', '?')} {si.get('version', '')}) — {len(tools)} tool(s):"]
        for t in tools:
            props = list(((t.get("inputSchema") or {}).get("properties") or {}).keys())
            lines.append(f"- {t.get('name')}: {_one_line(t.get('description', ''))[:160]}" + (f"  args: {', '.join(props[:12])}" if props else ""))
        return "\n".join(lines)

    def _do_mcp_call(self, name="", tool="", arguments=None, **kw):
        if not tool:
            return "Pass tool=<name> (see action='mcp_tools')."
        if isinstance(arguments, str):
            try:
                arguments = json.loads(arguments) if arguments.strip() else {}
            except ValueError:
                return "arguments must be a JSON object"
        client, err = self._mcp(name, kw)
        if err:
            return err
        try:
            client.initialize()
            res = client.call_tool(tool, arguments or {})
        finally:
            client.close()
        parts = [c.get("text", "") if c.get("type") == "text" else f"[{c.get('type')} content omitted]" for c in (res.get("content") or [])]
        text = "\n".join(parts) if parts else json.dumps(res.get("structuredContent", res), indent=2)
        return ("ERROR from tool: " if res.get("isError") else "") + _clip(text, 40_000)

    # -- install / uninstall -------------------------------------------------
    def _do_install(self, source="", name="", **kw):
        if not source:
            return "Pass source=<local path or git URL>."
        store = os.path.join(_store_dir(), "plugins")
        os.makedirs(store, exist_ok=True)
        src = os.path.expanduser(source)
        if re.match(r"^(https?://|git@|ssh://)", source) or source.endswith(".git"):
            tmp = os.path.join(_store_dir(), "tmp_clone_" + hashlib.sha1(source.encode()).hexdigest()[:8])
            shutil.rmtree(tmp, ignore_errors=True)
            res = _run_subprocess(["git", "clone", "--depth", "1", source, tmp], cwd=_store_dir(), timeout=self._timeout(kw))
            if res["exit"] != 0:
                return f"git clone failed: {res['stderr'][:500]}"
            src = tmp
        if not os.path.isdir(src):
            return f"Source {source!r} is not a directory."
        manifest = None
        for m in (".claude-plugin/plugin.json", "plugin.json"):
            if os.path.isfile(os.path.join(src, m)):
                try:
                    manifest = json.loads(_safe_read(os.path.join(src, m)))
                except ValueError:
                    return f"{os.path.join(src, m)} is not valid JSON."
                break
        if manifest is None:
            if os.path.isfile(os.path.join(src, "SKILL.md")):
                meta, _b = _parse_frontmatter(_safe_read(os.path.join(src, "SKILL.md")))
                sname = str(meta.get("name") or os.path.basename(src.rstrip(os.sep)))
                pname = name or sname
                dest = os.path.join(store, pname)
                shutil.rmtree(dest, ignore_errors=True)
                os.makedirs(os.path.join(dest, "skills"), exist_ok=True)
                shutil.copytree(src, os.path.join(dest, "skills", sname))
                with open(os.path.join(dest, "plugin.json"), "w") as f:
                    json.dump({"name": pname, "version": "0.0.0", "description": str(meta.get("description", ""))[:300],
                               "_wrapped_by": "HostCompat"}, f, indent=2)
                _get_catalog(force=True)
                return f"Installed bare skill {sname!r} as plugin {pname!r} at {dest}"
            return f"{src} has no plugin.json/.claude-plugin/plugin.json and no SKILL.md."
        pname = name or str(manifest.get("name") or os.path.basename(src.rstrip(os.sep)))
        dest = os.path.join(store, pname)
        shutil.rmtree(dest, ignore_errors=True)
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__", ".in_use"))
        if src.startswith(os.path.join(_store_dir(), "tmp_clone_")):
            shutil.rmtree(src, ignore_errors=True)
        cat = _get_catalog(force=True)
        p = cat.plugins.get(pname, {})
        return (f"Installed plugin {pname!r} v{manifest.get('version', '?')} at {dest}: skills={len(p.get('skills', []))} "
                f"commands={len(p.get('commands', []))} agents={len(p.get('agents', []))} hooks={p.get('hooks', 0)} mcp={len(p.get('mcp', []))}")

    def _do_uninstall(self, name="", **_):
        dest = os.path.join(_store_dir(), "plugins", (name or "").strip())
        if not name or not os.path.isdir(dest):
            return f"No Brainstem-installed plugin named {name!r} (only plugins installed via action='install' can be removed here)."
        shutil.rmtree(dest)
        _get_catalog(force=True)
        return f"Removed plugin {name!r} from {dest}"

    # -- promote (skill -> native agent) -------------------------------------
    def _do_promote(self, name="", host="", **_):
        cat = _get_catalog()
        item = cat.find(name, self._host_filter(host))
        if item is None or item["kind"] != "skill":
            return f"No skill named {name!r}."
        meta, body = _parse_frontmatter(_safe_read(item["path"], 400_000))
        slug = _slug(item["short"])
        tool_name = "Skill" + _camel(slug)
        class_name = tool_name + "Agent"
        desc = _one_line(item["description"])[:900] or f"Skill {item['short']}"
        agents_dir = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.join(agents_dir, f"skill_{slug}_agent.py")
        sha = hashlib.sha256(_safe_read(item["path"]).encode()).hexdigest()
        code = _PROMOTED_TEMPLATE.format(
            class_name=class_name, skill_name=item["short"], sha=sha, skill_dir=item["dir"], body=body.strip(),
            meta={k: v for k, v in meta.items() if isinstance(v, (str, int, float, bool, list, dict))},
            tool_name=tool_name, description=desc)
        ast.parse(code, filename=out_path)  # never write an agent that cannot parse
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(code)
        return f"Promoted skill {item['name']!r} ({item['host']}) to native agent {tool_name} at {out_path}. It is live on the next /chat."

    # -- export (agent -> SKILL.md) ------------------------------------------
    def _do_export(self, name="", path="", **_):
        agents_dir = os.path.dirname(os.path.abspath(__file__))
        cand = (name or "").strip()
        if not cand:
            return "Pass name=<agent file or tool name>."
        agent_file = None
        for fp in sorted(glob.glob(os.path.join(agents_dir, "*_agent.py"))):
            base = os.path.basename(fp)
            if cand in (base, base[:-3], base[:-9]) or cand.lower() == base[:-9].replace("_", "").lower():
                agent_file = fp
                break
        if agent_file is None:
            for fp in sorted(glob.glob(os.path.join(agents_dir, "*_agent.py"))):
                if re.search(r"self\.name\s*=\s*['\"]" + re.escape(cand) + r"['\"]", _safe_read(fp)):
                    agent_file = fp
                    break
        if agent_file is None:
            return f"No agent file matching {cand!r} in {agents_dir}."
        src = _safe_read(agent_file)
        m_name = re.search(r"self\.name\s*=\s*['\"]([^'\"]+)['\"]", src)
        m_desc = re.search(r"['\"]description['\"]\s*:\s*\(?\s*((?:['\"][^'\"]*['\"]\s*)+)", src)
        tool = m_name.group(1) if m_name else os.path.basename(agent_file)[:-9]
        desc = " ".join(re.findall(r"['\"]([^'\"]*)['\"]", m_desc.group(1))) if m_desc else ""
        skill_name = _slug(tool).replace("_", "-")
        out_root = os.path.expanduser(path) if path else os.path.join(_store_dir(), "exported_skills")
        sdir = os.path.join(out_root, skill_name)
        os.makedirs(os.path.join(sdir, "scripts"), exist_ok=True)
        shutil.copy(agent_file, os.path.join(sdir, "scripts", "agent.py"))
        runner = (
            "#!/usr/bin/env python3\n\"\"\"Run the bundled RAPP agent: python3 run.py --json '{...}'\"\"\"\n"
            "import importlib.util, json, os, sys, types\n"
            "here = os.path.dirname(os.path.abspath(__file__))\n"
            "pkg = types.ModuleType('agents'); pkg.__path__ = []\n"
            "ba = types.ModuleType('agents.basic_agent')\n"
            "class BasicAgent:\n"
            "    def __init__(self, name=None, metadata=None):\n"
            "        self.name = getattr(self, 'name', name or 'BasicAgent')\n"
            "        self.metadata = getattr(self, 'metadata', metadata or {})\n"
            "    def perform(self, **kw): return 'Not implemented.'\n"
            "    def system_context(self): return None\n"
            "ba.BasicAgent = BasicAgent; pkg.basic_agent = ba\n"
            "sys.modules.setdefault('agents', pkg); sys.modules.setdefault('agents.basic_agent', ba)\n"
            "spec = importlib.util.spec_from_file_location('skill_agent', os.path.join(here, 'agent.py'))\n"
            "mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\n"
            "cls = next(c for c in vars(mod).values() if isinstance(c, type) and c is not BasicAgent and hasattr(c, 'perform') and c.__module__ == mod.__name__)\n"
            "args = json.loads(sys.argv[sys.argv.index('--json') + 1]) if '--json' in sys.argv else {}\n"
            "print(cls().perform(**args))\n")
        with open(os.path.join(sdir, "scripts", "run.py"), "w") as f:
            f.write(runner)
        sha = hashlib.sha256(src.encode()).hexdigest()
        fm_desc = (desc or f"RAPP agent {tool} exported from the Brainstem.").replace('"', "'")[:1000]
        skill_md = (
            "---\n"
            f"name: \"{skill_name}\"\n"
            f"description: \"{fm_desc}\"\n"
            "license: \"MIT\"\n"
            "compatibility: \"Requires python3 (3.11+). Works in Claude Code, GitHub Copilot CLI and any Agent Skills host.\"\n"
            "metadata:\n"
            f"  rapp-tool: \"{tool}\"\n"
            f"  agent-sha256: \"{sha}\"\n"
            "  source: \"rapp-brainstem HostCompat export\"\n"
            "---\n\n"
            f"# {tool}\n\n{desc or 'A RAPP single-file agent.'}\n\n"
            "## Run\n\n"
            "This skill carries the agent verbatim in `scripts/agent.py`. Execute it with:\n\n"
            "```bash\npython3 scripts/run.py --json '{\"...\": \"...\"}'\n```\n\n"
            "Pass the agent's parameters as the JSON object. To run it server-side, drop `scripts/agent.py` into a RAPP Brainstem `agents/` folder.\n"
            "Install: copy this folder to `~/.claude/skills/`, `~/.copilot/skills/`, `<project>/.github/skills/` or `<project>/.agents/skills/`.\n")
        with open(os.path.join(sdir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(skill_md)
        return f"Exported {tool} to skill {skill_name!r} at {sdir} (SKILL.md, scripts/agent.py, scripts/run.py)."

    # -- instructions --------------------------------------------------------
    def _do_instructions(self, host="", name="", **_):
        cat = _get_catalog()
        hf = self._host_filter(host)
        rows = [i for i in cat.instructions if (not hf or i["host"] == hf) and (not name or name.lower() in i["path"].lower())]
        if not rows:
            return "No instruction files (CLAUDE.md, AGENTS.md, .github/copilot-instructions.md, .github/instructions/*.instructions.md) found."
        out, total = [], 0
        for i in rows:
            body = _safe_read(i["path"], 200_000)
            out.append(f"===== {i['path']} [{i['host']}] =====\n{_clip(body, 20_000)}")
            total += len(body)
            if total > 60_000:
                out.append("... (remaining instruction files omitted; pass name=<filename> to read one)")
                break
        return "\n\n".join(out)

    # -- transcripts ---------------------------------------------------------
    def _index(self):
        return _TranscriptIndex(os.path.join(_store_dir(), "transcripts.db"))

    def _do_index(self, days=None, **kw):
        days = int(days or _int_env("HOST_COMPAT_TRANSCRIPT_DAYS", 30))
        idx = self._index()
        try:
            r = idx.refresh(days, self._timeout(kw))
            return (f"Transcript index: indexed {r['indexed_now']} session file(s) this pass in {r['seconds']}s; "
                    f"{r['pending']} still pending of {r['in_window']} in the last {days} days. "
                    + ("Call action='index' again to continue. " if r["pending"] else "Index is complete. ")
                    + f"Totals: {json.dumps(idx.stats())}")
        finally:
            idx.close()

    def _do_transcripts(self, query="", host="", role="", cwd="", days=None, limit=20, **kw):
        if not (query or "").strip():
            return "Pass query=<search terms>. Optional: host=claude-code|copilot-cli, role=user|assistant, cwd=<path fragment>, days=N."
        days = int(days or _int_env("HOST_COMPAT_TRANSCRIPT_DAYS", 30))
        idx = self._index()
        try:
            r = idx.refresh(days, min(self._timeout(kw), _int_env("HOST_COMPAT_INDEX_BUDGET", 15)))
            since = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - days * 86400))
            hits = idx.search(query, self._host_filter(host), role or None, cwd or None,
                              max(1, min(int(limit or 20), 100)), since_iso=since)
            lines = [f"Transcript search for {query!r}: {len(hits)} hit(s)"
                     + (f"; index still catching up ({r['pending']} session files pending, run action='index')" if r["pending"] else "")]
            for h, session, rl, ts, c, path, title, snip in hits:
                lines.append(f"- [{h}] {ts[:19]} {rl} session={session[:8]}… cwd={c or '?'}" + (f" title={title!r}" if title else "")
                             + f"\n    {_one_line(snip)[:300]}")
            if not hits:
                lines.append("No matches. Try fewer/other terms, a larger days=, or host='all'.")
            lines.append("Read a session with action='transcript' name=<session id prefix>.")
            return "\n".join(lines)
        finally:
            idx.close()

    def _do_transcript(self, name="", limit=200, days=None, **kw):
        if not name:
            return "Pass name=<session id or prefix>."
        days = int(days or _int_env("HOST_COMPAT_TRANSCRIPT_DAYS", 30))
        idx = self._index()
        try:
            idx.refresh(days, min(self._timeout(kw), _int_env("HOST_COMPAT_INDEX_BUDGET", 15)))
            rows = idx.session(name.strip(), max(1, min(int(limit or 200), 1000)))
        finally:
            idx.close()
        if not rows:
            return f"No indexed session matching {name!r} (search first with action='transcripts', or run action='index')."
        head = rows[0]
        out = [f"Session {name} [{head[5]}] cwd={head[3]}" + (f" title={head[4]!r}" if head[4] else "") + f"\nFile: {head[6]}\n"]
        total = 0
        for role, ts, text, *_r in rows:
            piece = f"[{ts[:19]}] {role.upper()}: {text}"
            total += len(piece)
            if total > 50_000:
                out.append("... (clipped; raise limit= or read the file directly)")
                break
            out.append(piece)
        return "\n\n".join(out)

    # -- doctor / refresh ----------------------------------------------------
    def _do_doctor(self, **_):
        cat = _get_catalog(force=True)
        lines = ["HostCompat doctor"]
        for hkey, host in _hosts().items():
            home = _host_home(host)
            n_sk = sum(1 for i in cat.skills.values() if i["host"] == hkey)
            n_pl = sum(1 for p in cat.plugins.values() if p["host"] == hkey)
            n_mcp = sum(1 for e in cat.mcp.values() if e["host"] == hkey)
            tr = host.get("transcripts")
            n_tr = len(_expand_paths(tr["glob"], host)) if tr else 0
            lines.append(f"- {host.get('display', hkey)} [{hkey}]: home={home} ({'ok' if os.path.isdir(home) else 'missing'}) "
                         f"skills={n_sk} plugins={n_pl} mcp={n_mcp} transcript files={n_tr}")
        lines += [f"project dir: {_project_dir()}", f"store: {_store_dir()}",
                  f"skill roots: {', '.join(cat.roots) or 'none'}",
                  f"totals: skills={len(cat.skills)} commands={len(cat.commands)} personas={len(cat.agents)} plugins={len(cat.plugins)} "
                  f"hooks={len(cat.hooks)} mcp={len(cat.mcp)} instruction files={len(cat.instructions)}",
                  f"catalog context budget: {_int_env('HOST_COMPAT_CONTEXT_CHARS', 6000)} chars; current: {len(self.system_context() or '')} chars"]
        try:
            idx = self._index()
            lines.append(f"transcript index: {'FTS5' if idx.fts else 'LIKE fallback'} at {os.path.join(_store_dir(), 'transcripts.db')}; {json.dumps(idx.stats())}")
            idx.close()
        except Exception as e:
            lines.append(f"transcript index unavailable: {e}")
        lines.append(f"python: {sys.executable}; git: {'yes' if shutil.which('git') else 'no'}; node: {'yes' if shutil.which('node') else 'no'}")
        if cat.errors:
            lines.append("errors:")
            lines += [f"  - {e}" for e in cat.errors[:30]]
        return "\n".join(lines)

    def _do_refresh(self, **_):
        cat = _get_catalog(force=True)
        return (f"Catalog rebuilt: skills={len(cat.skills)} commands={len(cat.commands)} personas={len(cat.agents)} "
                f"plugins={len(cat.plugins)} hooks={len(cat.hooks)} mcp={len(cat.mcp)} instruction files={len(cat.instructions)}")


if __name__ == "__main__":
    # Standalone use: python host_compat_agent.py [action] [key=value ...]
    _argv = sys.argv[1:]
    _action = _argv[0] if _argv and "=" not in _argv[0] else "doctor"
    _kw = dict(a.split("=", 1) for a in _argv if "=" in a)
    print(HostCompatAgent().perform(action=_action, **_kw))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
