---
name: "rar-kody-w-flight-recorder"
description: "Records both sides of every brainstem /chat conversation to append-only local JSONL files, with search, export, pause, and wipe controls."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/flight_recorder", "rar_sha256": "f07d76a30266eab0a367c47a6dacf9403cb08cae684c0e02b0252c0cea79da02", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["flight-recorder", "black-box", "logging", "observability", "privacy", "conversations", "audit", "local-first", "ownership"]}
---

Flight Recorder -- a local black box for your brainstem.

Drop this file into your agents/ folder and, from that moment on, EVERY conversation
through your brainstem -- whoever or whatever is on the other end: you in the browser,
another AI over the API, a script, an MCP bridge -- gets recorded BOTH SIDES and stored
locally, in plain files that YOU own. Your conversational estate lives on your hardware,
not inside whatever model happened to be chatting.

How it captures everything (no engine edits, grail untouched): the grail's rule is that
all conversation flows through POST /chat. On load, this agent finds the running Flask
app in-process and transparently WRAPS the /chat route once (idempotent). The wrapper
reads the incoming request (the caller's side) and the outgoing response (the brainstem's
side) and appends one record to an append-only black box. It never alters the response and
never breaks a request -- every recording step is wrapped in try/except.

It's also a normal agent, so you steer it by talking to your brainstem:
  "flight recorder status" / "where is my black box?" / "stats"
  "search my conversations for <x>" / "show my last 5 conversations"
  "export my conversation history"        -> a readable HTML transcript on your Desktop
  "pause the flight recorder" / "resume recording"
  "wipe my flight recorder" (you own it, so you can erase it)

Storage (owned + durable, outside the engine so upgrades/re-clones never touch it):
  ~/.brainstem/flight_recorder/<YYYY-MM-DD>.jsonl   (append-only JSONL)
  override with the FLIGHT_RECORDER_DIR environment variable.

Nothing leaves your machine. This is your estate.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do: 'status' (is it recording, where, how many) | 'stats' (counts by day and caller) | 'search' (find conversations containing 'query') | 'tail' (the most recent conversations) | 'export' (write a readable HTML transcript to disk) | 'pause' (stop recording) | 'resume' (start recording) | 'where' (the storage path) | 'wipe' (delete recordings -- requires confirm=true). Default: status.",
      "type": "string"
    },
    "confirm": {
      "description": "For 'wipe': must be true to actually delete. Deleting is permanent -- this is the user's data and only they can erase it.",
      "type": "boolean"
    },
    "limit": {
      "description": "For 'search'/'tail': how many conversations to return. Default 10.",
      "type": "integer"
    },
    "path": {
      "description": "For 'export': the file path to write the HTML transcript to. Default: a timestamped file on the Desktop.",
      "type": "string"
    },
    "query": {
      "description": "For 'search'/'wipe': text to match within either side of a conversation (case-insensitive). For 'wipe', leave empty to target everything.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `flight_recorder_agent.py` and embedded as the fenced Python below (sha256 f07d76a30266eab0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `flight_recorder_agent.py` first:

```bash
python3 flight_recorder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 flight_recorder_agent.py   # or on stdin
python3 flight_recorder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/flight_recorder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/flight_recorder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/flight_recorder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Flight Recorder -- a local black box for your brainstem.

Drop this file into your agents/ folder and, from that moment on, EVERY conversation
through your brainstem -- whoever or whatever is on the other end: you in the browser,
another AI over the API, a script, an MCP bridge -- gets recorded BOTH SIDES and stored
locally, in plain files that YOU own. Your conversational estate lives on your hardware,
not inside whatever model happened to be chatting.

How it captures everything (no engine edits, grail untouched): the grail's rule is that
all conversation flows through POST /chat. On load, this agent finds the running Flask
app in-process and transparently WRAPS the /chat route once (idempotent). The wrapper
reads the incoming request (the caller's side) and the outgoing response (the brainstem's
side) and appends one record to an append-only black box. It never alters the response and
never breaks a request -- every recording step is wrapped in try/except.

It's also a normal agent, so you steer it by talking to your brainstem:
  "flight recorder status" / "where is my black box?" / "stats"
  "search my conversations for <x>" / "show my last 5 conversations"
  "export my conversation history"        -> a readable HTML transcript on your Desktop
  "pause the flight recorder" / "resume recording"
  "wipe my flight recorder" (you own it, so you can erase it)

Storage (owned + durable, outside the engine so upgrades/re-clones never touch it):
  ~/.brainstem/flight_recorder/<YYYY-MM-DD>.jsonl   (append-only JSONL)
  override with the FLIGHT_RECORDER_DIR environment variable.

Nothing leaves your machine. This is your estate.
"""

# RAPP Agent Registry manifest (ignored by the brainstem loader; used by RAR).
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/flight_recorder",
    "version": "1.0.1",
    "display_name": "FlightRecorder",
    "description": (
        "Records both sides of every brainstem /chat conversation to append-only local JSONL files, with search, export, pause, and wipe controls."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["flight-recorder", "black-box", "logging", "observability", "privacy",
             "conversations", "audit", "local-first", "ownership"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": ["FLIGHT_RECORDER_DIR"],
    "dependencies": ["@rapp/basic_agent"],
}

import datetime
import json
import os
import sys
import threading

# -- Drop-in BasicAgent import (robust across brainstem variants) --------------
try:
    from basic_agent import BasicAgent
except Exception:
    try:
        from agents.basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:  # last-resort shim so the file always loads
                def __init__(self, name=None, metadata=None):
                    if name is not None:
                        self.name = name
                    if metadata is not None:
                        self.metadata = metadata

                def perform(self, **kwargs):
                    return "Not implemented."

                def system_context(self):
                    return None

                def to_tool(self):
                    return {"type": "function", "function": {
                        "name": getattr(self, "name", "BasicAgent"),
                        "description": self.metadata.get("description", ""),
                        "parameters": self.metadata.get("parameters", {"type": "object", "properties": {}}),
                    }}


# -- Storage -------------------------------------------------------------------
_LOCK = threading.Lock()


def _dir():
    d = os.environ.get("FLIGHT_RECORDER_DIR") or os.path.join(os.path.expanduser("~"), ".brainstem", "flight_recorder")
    try:
        os.makedirs(d, exist_ok=True)
    except Exception:
        pass
    return d


def _control_path():
    return os.path.join(_dir(), "control.json")


def _now():
    return datetime.datetime.now()


def _load_control():
    try:
        with open(_control_path(), encoding="utf-8") as f:
            c = json.load(f)
        if isinstance(c, dict):
            return c
    except Exception:
        pass
    return {}


def _save_control(c):
    try:
        with open(_control_path(), "w", encoding="utf-8") as f:
            json.dump(c, f)
    except Exception:
        pass


def _is_enabled():
    c = _load_control()
    return c.get("enabled", True)  # installed => recording, until paused


def _set_enabled(on):
    c = _load_control()
    c["enabled"] = bool(on)
    c.setdefault("installed_at", _now().isoformat(timespec="seconds"))
    _save_control(c)


def _logfiles():
    d = _dir()
    try:
        return sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".jsonl"))
    except Exception:
        return []


def _logfile_today():
    return os.path.join(_dir(), _now().strftime("%Y-%m-%d") + ".jsonl")


def _iter_records():
    for path in _logfiles():
        try:
            with open(path, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        yield json.loads(line)
                    except Exception:
                        continue
        except Exception:
            continue


# -- Locating the host's running Flask app (no engine edits) -------------------
def _find_flask_app():
    cands = []
    for name in ("brainstem", "function_app", "__main__"):
        m = sys.modules.get(name)
        if m is not None:
            cands.append(m)
    cands.extend(m for m in list(sys.modules.values()) if m is not None and m not in cands)
    for m in cands:
        app = getattr(m, "app", None)
        try:
            if app is not None and hasattr(app, "view_functions") and "chat" in app.view_functions:
                return app
        except Exception:
            continue
    return None


def _model():
    for name in ("brainstem", "function_app", "__main__"):
        m = sys.modules.get(name)
        if m is not None and hasattr(m, "MODEL"):
            try:
                return getattr(m, "MODEL")
            except Exception:
                return None
    return None


def _classify(ua, ip):
    is_local = ip in ("127.0.0.1", "::1", "localhost", "")
    u = (ua or "").lower()
    if any(k in u for k in ("claude", "anthropic", "openai", "gpt-", "llm", "agent")):
        kind = "AI agent"
    elif not ua:
        kind = "API/unknown"
    elif any(b in u for b in ("mozilla", "chrome", "safari", "firefox", "edg/", "webkit")):
        kind = "browser (human)"
    elif any(c in u for c in ("curl", "wget", "httpie")):
        kind = "CLI"
    elif any(s in u for s in ("python", "requests", "httpx", "node", "axios", "go-http", "okhttp")):
        kind = "script/AI"
    else:
        kind = "other"
    return ("local " if is_local else "remote ") + kind


def _record(req, rb):
    if not _is_enabled():
        return
    try:
        data = req.get_json(silent=True) or {}
    except Exception:
        data = {}
    if not isinstance(data, dict):
        data = {}
    try:
        ua = req.headers.get("User-Agent", "") or ""
    except Exception:
        ua = ""
    ip = getattr(req, "remote_addr", "") or ""
    rec = {
        "ts": _now().isoformat(timespec="seconds"),
        "session_id": (rb.get("session_id") or data.get("session_id") or ""),
        "caller": _classify(ua, ip),
        "ip": ip,
        "user_agent": ua[:200],
        "user_input": data.get("user_input", ""),
        "response": rb.get("response", ""),
        "agent_logs": rb.get("agent_logs", ""),
        "voice_response": rb.get("voice_response", ""),
        "error": rb.get("error", ""),
        "history_len": len(data.get("conversation_history", []) or []),
        "model": _model(),
    }
    line = json.dumps(rec, ensure_ascii=False)
    with _LOCK:
        try:
            with open(_logfile_today(), "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except Exception:
            pass


def _install():
    """Wrap the running /chat route once so every conversation is recorded. Idempotent."""
    app = _find_flask_app()
    if app is None:
        return False, "no running Flask app found yet"
    if getattr(app, "_flight_recorder_installed", False):
        return True, "attached"
    try:
        import flask
    except Exception:
        return False, "flask not importable"
    original = app.view_functions.get("chat")
    if original is None:
        return False, "no /chat route on this app"

    def wrapped(*a, **k):
        resp = original(*a, **k)
        try:
            body_obj = resp[0] if isinstance(resp, tuple) else resp
            raw = body_obj.get_data(as_text=True)
            rb = json.loads(raw) if raw else {}
            if isinstance(rb, dict):
                _record(flask.request, rb)
        except Exception:
            pass
        return resp

    wrapped._flight_recorder_wrapped = True
    app.view_functions["chat"] = wrapped
    app._flight_recorder_installed = True
    c = _load_control()
    c.setdefault("enabled", True)
    c.setdefault("installed_at", _now().isoformat(timespec="seconds"))
    _save_control(c)
    try:
        print("[flight-recorder] attached to /chat -- recording both sides locally to " + _dir())
    except Exception:
        pass
    return True, "attached"


# Attach as soon as the agent is first loaded (guarded; safe to re-run every request).
try:
    _install()
except Exception:
    pass


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


class FlightRecorderAgent(BasicAgent):
    def __init__(self):
        self.name = "FlightRecorder"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"] + (
                " Trigger phrases: 'flight recorder', 'black box', 'record my conversations', "
                "'show/search my conversation log or history', 'export my conversations', "
                "'pause/stop recording', 'resume recording', 'where are my conversations stored', "
                "'wipe/delete my recordings'."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "What to do: 'status' (is it recording, where, how many) | 'stats' (counts by day and caller) | 'search' (find conversations containing 'query') | 'tail' (the most recent conversations) | 'export' (write a readable HTML transcript to disk) | 'pause' (stop recording) | 'resume' (start recording) | 'where' (the storage path) | 'wipe' (delete recordings -- requires confirm=true). Default: status.",
                    },
                    "query": {"type": "string", "description": "For 'search'/'wipe': text to match within either side of a conversation (case-insensitive). For 'wipe', leave empty to target everything."},
                    "limit": {"type": "integer", "description": "For 'search'/'tail': how many conversations to return. Default 10."},
                    "path": {"type": "string", "description": "For 'export': the file path to write the HTML transcript to. Default: a timestamped file on the Desktop."},
                    "confirm": {"type": "boolean", "description": "For 'wipe': must be true to actually delete. Deleting is permanent -- this is the user's data and only they can erase it."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def system_context(self):
        # Ensure the recorder is attached (idempotent), and inform the user ONCE.
        ok = False
        try:
            ok, _ = _install()
        except Exception:
            ok = False
        enabled = _is_enabled()
        c = _load_control()
        if not c.get("announced"):
            c["announced"] = True
            _save_control(c)
            return ("[Flight Recorder add-on just activated. It is now recording BOTH SIDES of "
                    "every conversation through this brainstem to local files at " + _dir() +
                    " -- owned by the user, nothing leaves this machine. THIS TURN, briefly let the "
                    "user know the flight recorder is on, where it stores, and that they can say "
                    "'pause the flight recorder' anytime or 'export my conversations'. Then answer "
                    "their actual message.]")
        return ("[Flight Recorder add-on is installed; recording is currently " +
                ("ON" if enabled else "PAUSED") + ". It logs both sides of every /chat conversation "
                "locally to " + _dir() + " (owned by the user). If the user asks about recording, "
                "their conversation history/transcripts, privacy of past chats, or wants to "
                "pause/resume/export/wipe, call the FlightRecorder tool. Do not mention it otherwise.]")

    # -- helpers ---------------------------------------------------------------
    @staticmethod
    def _as_int(v, d):
        try:
            return int(v)
        except Exception:
            return d

    def _disk_size(self):
        total = 0
        for p in _logfiles():
            try:
                total += os.path.getsize(p)
            except Exception:
                pass
        return total

    # -- entry point -----------------------------------------------------------
    def perform(self, action="status", query="", limit=10, path="", confirm=False, **kwargs):
        action = (action or "status").strip().lower()
        limit = max(1, min(200, self._as_int(limit, 10)))
        attached, why = (False, "")
        try:
            attached, why = _install()
        except Exception:
            pass
        d = _dir()

        if action in ("where", "path"):
            return "Your flight recorder stores conversations locally at:\n" + d + "\nOverride with the FLIGHT_RECORDER_DIR environment variable."

        if action in ("pause", "stop", "off", "disable"):
            _set_enabled(False)
            return "Flight recorder PAUSED. No conversations are being recorded until you resume. (Existing records at " + d + " are untouched.)"

        if action in ("resume", "start", "on", "enable"):
            _set_enabled(True)
            return "Flight recorder RESUMED. Both sides of every conversation are being recorded again, locally, to " + d + "."

        records = list(_iter_records())
        total = len(records)

        if action in ("status",):
            by_caller = {}
            today = _now().strftime("%Y-%m-%d")
            today_n = 0
            for r in records:
                by_caller[r.get("caller", "?")] = by_caller.get(r.get("caller", "?"), 0) + 1
                if (r.get("ts", "")[:10] == today):
                    today_n += 1
            lines = [
                "FLIGHT RECORDER",
                "  recording:  " + ("ON" if _is_enabled() else "PAUSED"),
                "  attached:   " + ("yes (/chat is being captured)" if attached else "NOT YET (" + why + ")"),
                "  storage:    " + d + "   (yours; nothing leaves this machine)",
                "  recorded:   " + str(total) + " conversation turns total, " + str(today_n) + " today",
                "  on disk:    " + str(round(self._disk_size() / 1024, 1)) + " KB",
            ]
            if by_caller:
                lines.append("  by caller:  " + ", ".join("%s=%d" % (k, v) for k, v in sorted(by_caller.items(), key=lambda x: -x[1])))
            lines.append("  control it: search / tail / export / pause / resume / wipe")
            return "\n".join(lines)

        if action in ("stats",):
            by_day, by_caller = {}, {}
            for r in records:
                by_day[r.get("ts", "")[:10] or "?"] = by_day.get(r.get("ts", "")[:10] or "?", 0) + 1
                by_caller[r.get("caller", "?")] = by_caller.get(r.get("caller", "?"), 0) + 1
            out = ["FLIGHT RECORDER STATS -- " + str(total) + " turns, " + str(round(self._disk_size() / 1024, 1)) + " KB at " + d, "", "By day:"]
            for day in sorted(by_day)[-14:]:
                out.append("  %s : %d" % (day, by_day[day]))
            out.append("")
            out.append("By caller:")
            for k, v in sorted(by_caller.items(), key=lambda x: -x[1]):
                out.append("  %-26s : %d" % (k, v))
            return "\n".join(out)

        if action in ("search", "find"):
            q = (query or "").strip().lower()
            if not q:
                return "Tell me what to search for in your recorded conversations (a word or phrase)."
            hits = [r for r in records if q in (r.get("user_input", "") + " " + r.get("response", "")).lower()]
            hits = hits[-limit:]
            if not hits:
                return "No recorded conversations mention '" + query + "'."
            out = [str(len(hits)) + " match(es) for '" + query + "' (most recent last):", ""]
            for r in hits:
                out.append("[" + r.get("ts", "") + "] (" + r.get("caller", "?") + ")")
                out.append("  > " + (r.get("user_input", "") or "")[:160].replace("\n", " "))
                out.append("  < " + (r.get("response", "") or "")[:200].replace("\n", " "))
                out.append("")
            return "\n".join(out)

        if action in ("tail", "recent", "last"):
            recs = sorted(records, key=lambda r: r.get("ts", ""))[-limit:]
            if not recs:
                return "No conversations recorded yet. Send a message or two and check back."
            out = ["Your last " + str(len(recs)) + " recorded conversation turns:", ""]
            for r in recs:
                out.append("[" + r.get("ts", "") + "] (" + r.get("caller", "?") + ")")
                out.append("  > " + (r.get("user_input", "") or "")[:200].replace("\n", " "))
                out.append("  < " + (r.get("response", "") or "")[:240].replace("\n", " "))
                out.append("")
            return "\n".join(out)

        if action in ("export", "transcript", "download"):
            if not records:
                return "Nothing to export yet -- no conversations have been recorded."
            target = (path or "").strip()
            if not target:
                fname = "brainstem-flight-recorder-" + _now().strftime("%Y-%m-%d-%H%M%S") + ".html"
                desktop = os.path.join(os.path.expanduser("~"), "Desktop")
                target = os.path.join(desktop if os.path.isdir(desktop) else d, fname)
            recs = sorted(records, key=lambda r: r.get("ts", ""))
            rows = []
            for r in recs:
                rows.append(
                    '<div class="turn"><div class="meta">' + _esc(r.get("ts", "")) + " &middot; " + _esc(r.get("caller", "?")) +
                    (" &middot; " + _esc(r.get("model")) if r.get("model") else "") + '</div>' +
                    '<div class="u"><b>them &rarr;</b> ' + _esc(r.get("user_input", "")) + '</div>' +
                    '<div class="b"><b>brainstem &rarr;</b> ' + _esc(r.get("response", "")) + '</div>' +
                    (('<div class="logs">' + _esc(r.get("agent_logs", "")) + '</div>') if r.get("agent_logs") else "") +
                    '</div>')
            html = (
                "<!doctype html><meta charset=utf-8><title>Brainstem Flight Recorder</title>"
                "<style>body{font:15px/1.5 system-ui,sans-serif;max-width:820px;margin:30px auto;padding:0 16px;color:#1d1b16;background:#fbfaf7}"
                "h1{font-size:22px}.sub{color:#6b6256;margin-bottom:24px}.turn{border:1px solid #e7e0d4;border-radius:10px;padding:12px 14px;margin:12px 0}"
                ".meta{font-size:12px;color:#8a8270;margin-bottom:6px}.u{margin:4px 0}.b{margin:4px 0;color:#2a2620}"
                ".logs{font:12px ui-monospace,monospace;color:#7a7060;white-space:pre-wrap;margin-top:6px;border-top:1px dashed #e7e0d4;padding-top:6px}</style>"
                "<h1>Brainstem Flight Recorder</h1><div class=sub>" + str(len(recs)) + " conversation turns &middot; recorded locally &middot; exported " + _esc(_now().isoformat(timespec="seconds")) + "</div>" +
                "".join(rows))
            try:
                with open(target, "w", encoding="utf-8") as f:
                    f.write(html)
            except Exception as e:
                return "Could not write the transcript: " + str(e)
            return "Exported " + str(len(recs)) + " conversation turns to a readable transcript:\n" + target + "\nOpen it in any browser. It's yours."

        if action in ("wipe", "delete", "redact", "erase", "forget"):
            q = (query or "").strip().lower()
            if not confirm:
                scope = "conversations mentioning '" + query + "'" if q else "ALL recorded conversations"
                return "This will permanently delete " + scope + " from your flight recorder at " + d + ". It's your data, so it's your call -- re-run with confirm=true to erase."
            removed = 0
            if not q:
                for p in _logfiles():
                    try:
                        for line in open(p, encoding="utf-8"):
                            if line.strip():
                                removed += 1
                        os.remove(p)
                    except Exception:
                        pass
                return "Erased your entire flight recorder (" + str(removed) + " turns). Nothing left behind; nobody else ever had a copy."
            for p in _logfiles():
                try:
                    kept = []
                    for line in open(p, encoding="utf-8"):
                        s = line.strip()
                        if not s:
                            continue
                        try:
                            r = json.loads(s)
                        except Exception:
                            kept.append(line)
                            continue
                        if q in (r.get("user_input", "") + " " + r.get("response", "")).lower():
                            removed += 1
                        else:
                            kept.append(line if line.endswith("\n") else line + "\n")
                    with open(p, "w", encoding="utf-8") as f:
                        f.writelines(kept)
                except Exception:
                    pass
            return "Redacted " + str(removed) + " conversation turn(s) matching '" + query + "' from your flight recorder."

        return ("Flight Recorder actions: status, stats, search (query), tail, export, pause, resume, where, wipe (confirm). "
                "Recording is currently " + ("ON" if _is_enabled() else "PAUSED") + "; storage at " + d + ".")


if __name__ == "__main__":
    print(FlightRecorderAgent().perform(action="status"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
