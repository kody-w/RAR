---
name: "rar-kody-w-self-compact"
description: "The brainstem compacts its own context: a gauge on every chat, hints as it fills, and at the cutoff every other tool waits until the model writes a note to itself that survives when old turns drop out."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/self_compact_agent", "rar_sha256": "4e3d29f41ac869e4eaf99a8c499d27f37a811bd019d61c1551d8c5adb98585a8", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "@kody-w", "tags": ["context", "memory", "compaction", "handoff", "long-conversations", "pi"]}
---

self_compact_agent.py — the brainstem compacts its own context. One agent file; the grail is untouched.

Drop into a brainstem's ``agents/`` folder. It works on a stock (grail) brainstem with no restart:
agents are discovered on every request.

Ported from the Pi "self-compact" extension. A chat client resends the conversation on every
turn, and the web UI silently drops the oldest turns past its budget (40 messages / 60k
characters). This agent lets the model see that coming and write its own handoff first:

  gauge     Every /chat request is measured: the conversation added since the last saved note,
            against a budget. Phases: ok, notice, warning, cutoff.
  hints     Past the notice and warning lines, a short hint joins the system prompt for that
            request only (never the history).
  cutoff    Past the cutoff, every tool except SelfCompact is withheld from the model until it
            writes its note. Tools come back the moment the note is saved.
  handoff   SelfCompact(note_to_self) saves the note per session; it returns in the system prompt
            on every later turn, so it survives when the client drops the old turns.
  view      SelfCompact(action="view") reports how full the conversation is.

The cutoff works because an agent runs inside the kernel process: on load, this file wraps the
running kernel's ``call_copilot`` and ``call_copilot_stream`` in memory (once per process), the
same way agents already extend the running brainstem. No file is changed; delete this file and
restart to remove it completely.

Settings (environment, optional):
  SELF_COMPACT_BUDGET_TOKENS  default 15000 (the web UI's 60k-char budget / 4)
  SELF_COMPACT_NOTICE_PCT     default 50
  SELF_COMPACT_WARN_PCT       default 70
  SELF_COMPACT_FORCE_PCT      default 85 (capped at 90)
  SELF_COMPACT_DIR            default <brainstem>/.brainstem_data/self_compact
                              (inside the data folder, so notes travel with snapshots)

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "save (default) or view",
      "enum": [
        "save",
        "view"
      ],
      "type": "string"
    },
    "note_to_self": {
      "description": "For save: up to 4000 characters. Merge your previous note (if any) and cover: the user's goal, what is DONE (exact names, values, results), what is IN PROGRESS, key decisions and preferences, and the exact NEXT step last.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `self_compact_agent.py` and embedded as the fenced Python below (sha256 4e3d29f41ac869e4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `self_compact_agent.py` first:

```bash
python3 self_compact_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 self_compact_agent.py   # or on stdin
python3 self_compact_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/self_compact_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/self_compact_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/self_compact_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""self_compact_agent.py — the brainstem compacts its own context. One agent file; the grail is untouched.

Drop into a brainstem's ``agents/`` folder. It works on a stock (grail) brainstem with no restart:
agents are discovered on every request.

Ported from the Pi "self-compact" extension. A chat client resends the conversation on every
turn, and the web UI silently drops the oldest turns past its budget (40 messages / 60k
characters). This agent lets the model see that coming and write its own handoff first:

  gauge     Every /chat request is measured: the conversation added since the last saved note,
            against a budget. Phases: ok, notice, warning, cutoff.
  hints     Past the notice and warning lines, a short hint joins the system prompt for that
            request only (never the history).
  cutoff    Past the cutoff, every tool except SelfCompact is withheld from the model until it
            writes its note. Tools come back the moment the note is saved.
  handoff   SelfCompact(note_to_self) saves the note per session; it returns in the system prompt
            on every later turn, so it survives when the client drops the old turns.
  view      SelfCompact(action="view") reports how full the conversation is.

The cutoff works because an agent runs inside the kernel process: on load, this file wraps the
running kernel's ``call_copilot`` and ``call_copilot_stream`` in memory (once per process), the
same way agents already extend the running brainstem. No file is changed; delete this file and
restart to remove it completely.

Settings (environment, optional):
  SELF_COMPACT_BUDGET_TOKENS  default 15000 (the web UI's 60k-char budget / 4)
  SELF_COMPACT_NOTICE_PCT     default 50
  SELF_COMPACT_WARN_PCT       default 70
  SELF_COMPACT_FORCE_PCT      default 85 (capped at 90)
  SELF_COMPACT_DIR            default <brainstem>/.brainstem_data/self_compact
                              (inside the data folder, so notes travel with snapshots)
"""

import hashlib
import json
import os
import re
import sys
import threading
import types
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover — standalone / other hosts
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:  # minimal stand-in so the file runs on its own
            def __init__(self, name=None, metadata=None):
                self.name, self.metadata = name, metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/self_compact_agent",
    "display_name": "SelfCompact",
    "version": "1.0.0",
    "description": (
        "The brainstem compacts its own context: a gauge on every chat, hints as it fills, and at the "
        "cutoff every other tool waits until the model writes a note to itself that survives when old "
        "turns drop out."
    ),
    "author": "@kody-w",
    "tags": ["context", "memory", "compaction", "handoff", "long-conversations", "pi"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "based_on": "disler/self-compact-pi-agent",
    "example_call": {"args": {"action": "view"}},
}

TOOL_NAME = "SelfCompact"
NOTE_MAX_CHARS = 4000
_BRAINSTEM_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The kernel re-imports agent files on every request, so anything that must outlive one
# request (the per-request state the tool filter reads, the "already wrapped" flag) lives in
# one stable module in sys.modules.
_SHARED = sys.modules.setdefault("_rapp_self_compact_shared", types.ModuleType("_rapp_self_compact_shared"))
if not hasattr(_SHARED, "local"):
    _SHARED.local = threading.local()
    _SHARED.hooks = []
    _SHARED.reason = "not attached yet"


def _env_int(key, default):
    try:
        return int((os.getenv(key) or str(default)).strip().rstrip("%"))
    except ValueError:
        return default


def _settings():
    return {
        "budget_tokens": max(_env_int("SELF_COMPACT_BUDGET_TOKENS", 15000), 1),
        "notice_pct": _env_int("SELF_COMPACT_NOTICE_PCT", 50),
        "warn_pct": _env_int("SELF_COMPACT_WARN_PCT", 70),
        "force_pct": min(_env_int("SELF_COMPACT_FORCE_PCT", 85), 90),
        "note_max_chars": NOTE_MAX_CHARS,
    }


def _dir():
    d = os.getenv("SELF_COMPACT_DIR") or os.path.join(_BRAINSTEM_DIR, ".brainstem_data", "self_compact")
    os.makedirs(d, exist_ok=True)
    return d


def _path(session_id):
    return os.path.join(_dir(), re.sub(r"[^A-Za-z0-9_.-]", "_", session_id or "default")[:120] + ".json")


def _load_note(session_id):
    try:
        with open(_path(session_id), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _fingerprint(text):
    return hashlib.sha256((text or "").strip().encode("utf-8")).hexdigest()[:16]


def _gauge(history, user_input, saved=None):
    """Measure the conversation added since the turn that wrote the saved note."""
    msgs = [m for m in (history or []) if isinstance(m, dict)]
    if saved and saved.get("checkpoint"):
        for i in range(len(msgs) - 1, -1, -1):
            if msgs[i].get("role") == "user" and _fingerprint(msgs[i].get("content")) == saved["checkpoint"]:
                msgs = msgs[i + 1:]
                break
    used = (sum(len(m.get("content") or "") for m in msgs) + len(user_input or "")) // 4
    s = _settings()
    pct = round(100 * used / s["budget_tokens"])
    phase = ("cutoff" if pct >= s["force_pct"] else "warning" if pct >= s["warn_pct"]
             else "notice" if pct >= s["notice_pct"] else "ok")
    return {"used_tokens": used, "pct": pct, "phase": phase, **s, "cycle": (saved or {}).get("cycle", 0)}


def _guidance(g):
    numbers = (f"{g['used_tokens']} tokens of new conversation since your last note ({g['pct']}% of a "
               f"{g['budget_tokens']}-token budget; warning at {g['warn_pct']}%, cutoff at {g['force_pct']}%)")
    if g["phase"] == "notice":
        return (f"[self-compact · notice] {numbers}. Heads-up only; nothing is required. When the moment is "
                f"right you can call {TOOL_NAME} with a note_to_self.")
    if g["phase"] == "warning":
        return (f"[self-compact · WARNING] {numbers}. Older messages will soon drop out of this conversation. "
                f"Finish the current step, then call {TOOL_NAME} with your note_to_self (goal, done, in "
                "progress, decisions, exact next step last), then answer the user.")
    if g["phase"] == "cutoff":
        return (f"[self-compact · CUTOFF] {numbers}. Every other tool is withheld until you call {TOOL_NAME} "
                "with your note_to_self. Call it first, then answer the user.")
    return None


def _filter_tools(tools):
    """At the cutoff, before the note is written, the model may only call SelfCompact."""
    req = getattr(_SHARED.local, "req", None)
    if not tools or not req or req["gauge"]["phase"] != "cutoff" or req["compacted"]:
        return tools
    only = [t for t in tools if (t.get("function") or {}).get("name") == TOOL_NAME]
    return only or tools


def _find_kernel():
    for mod in list(sys.modules.values()):
        d = getattr(mod, "__dict__", None)
        if d and all(k in d for k in ("app", "load_agents", "call_copilot")):
            return mod
    return None


def _attach():
    """Wrap the kernel's model calls in memory, once per process."""
    kernel = _find_kernel()
    if kernel is None:
        _SHARED.reason = "kernel module not found"
        return
    if getattr(kernel, "_self_compact_agent_attached", False):
        return
    orig_call = kernel.call_copilot

    def call_copilot(messages, tools=None, *a, **k):
        return orig_call(messages, _SHARED.filter(tools), *a, **k)
    kernel.call_copilot = call_copilot
    hooks = ["call_copilot"]
    if hasattr(kernel, "call_copilot_stream"):
        orig_stream = kernel.call_copilot_stream

        def call_copilot_stream(messages, tools=None, *a, **k):
            return orig_stream(messages, _SHARED.filter(tools), *a, **k)
        kernel.call_copilot_stream = call_copilot_stream
        hooks.append("call_copilot_stream")
    kernel._self_compact_agent_attached = True
    _SHARED.hooks, _SHARED.reason = hooks, ""


_SHARED.filter = _filter_tools        # the wrappers call whatever the newest import provides
try:
    _attach()
except Exception as _e:               # never break agent loading
    _SHARED.reason = f"attach failed: {_e}"


class SelfCompactAgent(BasicAgent):
    def __init__(self):
        self.name = "SelfCompact"
        self.metadata = {
            "name": "SelfCompact",
            "description": (
                "Your context gauge and handoff note. action='save' (default) saves a note_to_self so "
                "nothing is lost when older messages drop out of this conversation; call it when the "
                "[self-compact] guidance in your instructions asks you to, or when the user asks you to "
                "checkpoint. The note is shown back to you, word for word, on every later turn. "
                "action='view' returns how full the conversation is (use it when the user asks)."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["save", "view"], "description": "save (default) or view"},
                    "note_to_self": {"type": "string", "description": (
                        f"For save: up to {NOTE_MAX_CHARS} characters. Merge your previous note (if any) and "
                        "cover: the user's goal, what is DONE (exact names, values, results), what is IN "
                        "PROGRESS, key decisions and preferences, and the exact NEXT step last.")},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def system_context(self):
        """Runs inside every /chat request: measure, remember for this request, return the hint."""
        try:
            from flask import request
            data = request.get_json(force=True, silent=True)
        except Exception:
            return None
        if not isinstance(data, dict):
            return None
        session_id = data.get("session_id") or "default"
        user_input = data.get("user_input") if isinstance(data.get("user_input"), str) else ""
        history = data.get("conversation_history")
        saved = _load_note(session_id)
        g = _gauge(history if isinstance(history, list) else [], user_input, saved)
        _SHARED.local.req = {"session_id": session_id, "checkpoint": _fingerprint(user_input), "gauge": g,
                             "compacted": False}
        parts = []
        if saved and saved.get("note"):
            parts.append(
                f'<self_compact_note cycle="{saved.get("cycle", 1)}" saved="{saved.get("saved_at", "")}">\n'
                f'{saved["note"]}\n</self_compact_note>\n'
                "This is the note you wrote to yourself at your last checkpoint. Older messages may no "
                "longer be in this conversation; trust this note for what came before.")
        hint = _guidance(g)
        if hint:
            parts.append(hint)
        return "\n\n".join(parts) or None

    def perform(self, action="save", note_to_self="", **kwargs):
        req = getattr(_SHARED.local, "req", None)
        if action == "view":
            saved = _load_note(req["session_id"]) if req else None
            return json.dumps({
                "gauge": (req or {}).get("gauge") or _settings(),
                "note": ({"cycle": saved.get("cycle"), "saved_at": saved.get("saved_at"),
                          "chars": len(saved.get("note", ""))} if saved else None),
                "cutoff_enforced": bool(_SHARED.hooks), "reason": _SHARED.reason,
            })
        if action not in ("save", None, ""):
            return f"Error: unknown action {action!r}; use 'save' or 'view'."
        note = (note_to_self or "").strip()
        if not note:
            return f"Error: note_to_self is empty. Write the note, then call {TOOL_NAME} again."
        if len(note) > NOTE_MAX_CHARS:
            return (f"Error: note_to_self is {len(note)} characters; the limit is {NOTE_MAX_CHARS}. "
                    f"Shorten it and call {TOOL_NAME} again.")
        req = req or {"session_id": "default", "checkpoint": None, "gauge": {"cycle": 0}, "compacted": False}
        record = {"note": note, "checkpoint": req.get("checkpoint"), "cycle": req["gauge"].get("cycle", 0) + 1,
                  "saved_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        path = _path(req["session_id"])
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump(record, f, indent=2)
        os.replace(path + ".tmp", path)
        req["compacted"] = True       # tools come back for the rest of this request
        return (f"Note saved (cycle {record['cycle']}). It will be shown to you on every later turn of this "
                "session, even after older messages drop out. Now continue with the user's request.")


if __name__ == "__main__":
    # Standalone: show the gauge for an empty conversation (no brainstem needed).
    print(SelfCompactAgent().perform(action="view"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
