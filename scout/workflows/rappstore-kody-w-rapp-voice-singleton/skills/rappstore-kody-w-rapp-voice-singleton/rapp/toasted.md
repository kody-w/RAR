---
name: "rappstore-kody-w-rapp-voice-singleton"
description: "Local hold-to-talk dictation. Speech recognition runs on-device via whisper.cpp; audio never leaves the machine. Actions: doctor, dictionary, add_term, stats, process."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-voice-singleton", "rar_sha256": "39028adae65b34b524fc615ca4bb7a135d4bf5720c7a5bccb51328891f52b398", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.1.1", "author": "@kody-w", "tags": ["dictation", "speech", "whisper", "local-first", "privacy"]}
---

RAPP Voice: native typed actions first, legacy Hammerspoon fallback.

The native executable accepts the existing five actions as JSON on stdin. None
can record audio, inject keys, or invoke a polish provider. When no native app
is installed, the legacy hs / localhost backend remains available. A native
failure is reported, not retried through a second backend with side effects.
Stdlib only; no protocol, manifest identity, or egg changes.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default doctor.",
      "enum": [
        "doctor",
        "dictionary",
        "add_term",
        "stats",
        "process"
      ],
      "type": "string"
    },
    "app": {
      "description": "Frontmost app to format for; terminals and editors get unformatted text.",
      "type": "string"
    },
    "term": {
      "description": "Vocabulary entry for add_term. Either a bare term, or 'heard text => Canonical Term'.",
      "type": "string"
    },
    "text": {
      "description": "Text to run through post-processing.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_voice_agent.py` and embedded as the fenced Python below (sha256 39028adae65b34b5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_voice_agent.py` first:

```bash
python3 rapp_voice_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_voice_agent.py   # or on stdin
python3 rapp_voice_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""RAPP Voice: native typed actions first, legacy Hammerspoon fallback.

The native executable accepts the existing five actions as JSON on stdin. None
can record audio, inject keys, or invoke a polish provider. When no native app
is installed, the legacy hs / localhost backend remains available. A native
failure is reported, not retried through a second backend with side effects.
Stdlib only; no protocol, manifest identity, or egg changes.
"""

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request

from agents.basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "rapp_voice",
    "version": "1.1.1",
    "description": ("Local hold-to-talk dictation. whisper.cpp on-device, filler "
                    "stripping, app-aware formatting, weighted personal dictionary."),
    "author": "@kody-w",
    "tags": ["dictation", "speech", "whisper", "local-first", "privacy"],
    "dependencies": ["@rapp/basic_agent"],
    "requires_env": [],
}

HOME = os.path.expanduser("~")
VOICE_HOME = os.environ.get("RAPPVOICE_HOME", os.path.join(HOME, ".rappvoice"))
DICT = os.path.join(VOICE_HOME, "dictionary.txt")
LOG = os.path.join(VOICE_HOME, "logs", "rappvoice.log")
ASR_PORT = int(os.environ.get("ASR_PORT", "8765"))


def _native():
    override = os.environ.get("RAPPVOICE_NATIVE_CLI")
    if override:
        return override if os.path.isfile(override) and os.access(override, os.X_OK) else None
    candidates = [
        "/Applications/RAPPVoice.app/Contents/MacOS/RAPPVoice",
        "/Applications/RAPP Voice.app/Contents/MacOS/RAPPVoice",
        os.path.join(HOME, "Applications/RAPPVoice.app/Contents/MacOS/RAPPVoice"),
        os.path.join(HOME, "Applications/RAPP Voice.app/Contents/MacOS/RAPPVoice"),
        shutil.which("RAPPVoice"),
    ]
    return next((path for path in candidates if path and os.path.isfile(path)
                 and os.access(path, os.X_OK)), None)


def _native_action(action, kwargs):
    executable = _native()
    if not executable:
        if os.environ.get("RAPPVOICE_NATIVE_CLI"):
            return "Native RAPP Voice override is not executable; legacy fallback was not invoked."
        return None
    request = {"action": action}
    if action == "process":
        request["text"] = kwargs.get("text")
        request["app"] = kwargs.get("app") or "TextEdit"
    elif action == "add_term":
        request["term"] = kwargs.get("term")
    try:
        encoded = json.dumps(request)
        if len(encoded.encode("utf-8")) > 65536:
            return "Native action refused: request exceeds 64 KiB."
        result = subprocess.run(
            [executable, "--action"], input=encoded, capture_output=True,
            text=True, timeout=30,
        )
        response = json.loads(result.stdout)
        if (not isinstance(response, dict) or response.get("runtime") != "native"
                or response.get("action") != action
                or not isinstance(response.get("text"), str)
                or not isinstance(response.get("ok"), bool)):
            return "Invalid native response; legacy fallback was not invoked."
        if result.returncode != 0 or not response["ok"]:
            return "Native RAPP Voice action failed: " + response["text"]
        return response["text"]
    except (OSError, subprocess.SubprocessError, ValueError, TypeError) as exc:
        return f"Native RAPP Voice action failed: {type(exc).__name__}: {exc}. Legacy fallback was not invoked."


def _hs():
    for c in (os.environ.get("HS_CLI"), shutil.which("hs"),
              "/opt/homebrew/bin/hs", "/usr/local/bin/hs"):
        if c and os.access(c, os.X_OK):
            return c
    return None


# Allowlist: name -> the exact Lua expression. Nothing here interpolates input.
_LUA = {
    "healthy": 'print(require("rappvoice")._serverHealthy())',
    "hotkey": 'print(require("rappvoice").CONFIG.hotkey)',
    "dictpath": 'print(require("rappvoice").CONFIG.dictionary)',
    "accessibility": "print(hs.accessibilityState())",
    "mode": 'print(require("rappvoice")._stateMode())',
}


def _lua(key, timeout=30):
    exe = _hs()
    if not exe or key not in _LUA:
        return None
    try:
        p = subprocess.run([exe, "-c", _LUA[key]], capture_output=True,
                           text=True, timeout=timeout)
    except Exception:
        return None
    out = (p.stdout or "").strip().splitlines()
    return out[-1].strip() if out else None


def _asr_up():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{ASR_PORT}/", timeout=3) as r:
            return 200 <= r.status < 500
    except urllib.error.HTTPError:
        return True
    except Exception:
        return False


def _read_dict():
    if not os.path.exists(DICT):
        return [], []
    terms, subs = [], []
    for raw in open(DICT, encoding="utf-8", errors="replace").read().splitlines():
        t = raw.strip()
        if not t or t.startswith("#"):
            continue
        (subs if "=>" in t else terms).append(t)
    return terms, subs


class RappVoiceAgent(BasicAgent):
    """Local dictation actions, preferring the native app over legacy hs."""

    ACTIONS = ("doctor", "dictionary", "add_term", "stats", "process")

    def __init__(self):
        self.name = "RappVoice"
        self.metadata = {
            "name": self.name,
            "description": ("Local hold-to-talk dictation. Speech recognition runs "
                            "on-device via whisper.cpp; audio never leaves the machine. "
                            "Actions: doctor, dictionary, add_term, stats, process."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["doctor", "dictionary", "add_term",
                                        "stats", "process"],
                               "description": "What to do. Default doctor."},
                    "term": {"type": "string",
                             "description": "Vocabulary entry for add_term. Either a bare "
                                            "term, or 'heard text => Canonical Term'."},
                    "text": {"type": "string",
                             "description": "Text to run through post-processing."},
                    "app": {"type": "string",
                            "description": "Frontmost app to format for; terminals and "
                                           "editors get unformatted text."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    # ------------------------------------------------------------------ actions
    def _doctor(self):
        terms, subs = _read_dict()
        hs_present = _hs() is not None
        lines = [
            "RAPP Voice environment",
            f"  Hammerspoon CLI    {'yes' if hs_present else 'MISSING — hotkey state unknown'}",
        ]
        if hs_present:
            acc = _lua("accessibility")
            lines += [
                f"  Accessibility      {acc or 'unknown'}"
                f"{'' if acc == 'true' else '  <- hotkey and paste will NOT work'}",
                f"  hotkey             {_lua('hotkey') or 'unknown'}",
                f"  state              {_lua('mode') or 'unknown'}",
            ]
        lines += [
            f"  speech server      {'up' if _asr_up() else 'DOWN'} on 127.0.0.1:{ASR_PORT}",
            f"  dictionary         {len(terms)} term(s), {len(subs)} rewrite(s) — {DICT}",
            "",
            "Audio is captured to a temp file, transcribed locally and discarded. "
            "The opt-in polish hook is the one path off this machine: its default "
            "implementation calls `claude -p`.",
        ]
        return "\n".join(lines)

    def _dictionary(self):
        terms, subs = _read_dict()
        if not terms and not subs:
            return f"no dictionary at {DICT} — add one with action=add_term"
        out = [f"{DICT}", ""]
        if terms:
            out += ["terms (bias + enforced spelling):"] + [f"  {t}" for t in terms]
        if subs:
            out += ["", "rewrites (for homophones bias cannot fix):"] + [f"  {s}" for s in subs]
        out += ["", "Biasing alone cannot fix a word that is a homophone of a real one, "
                    "and the mis-hearing shifts with context — so a rewrite is per "
                    "mis-hearing. There is deliberately no fuzzy matching: it would "
                    "corrupt genuine uses of the real word."]
        return "\n".join(out)

    def _add_term(self, term):
        if not term or not term.strip():
            return "add_term needs `term`"
        term = term.strip()
        if "\n" in term:
            return "one term per call"
        terms, subs = _read_dict()
        if term in terms or term in subs:
            return f"{term!r} is already in the dictionary"
        os.makedirs(os.path.dirname(DICT), exist_ok=True)
        with open(DICT, "a", encoding="utf-8") as fh:
            if os.path.getsize(DICT) if os.path.exists(DICT) else 0:
                fh.write("\n" if not open(DICT).read().endswith("\n") else "")
            fh.write(term + "\n")
        return (f"added {term!r} to {DICT}\n"
                "It takes effect on your next dictation — no reload needed.")

    def _stats(self):
        if not os.path.exists(LOG):
            return f"no log at {LOG} yet"
        dictations, total_ms, engines = 0, [], {}
        for line in open(LOG, encoding="utf-8", errors="replace"):
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("event") == "dictation":
                dictations += 1
                if isinstance(d.get("total_ms"), int):
                    total_ms.append(d["total_ms"])
                engines[d.get("engine") or "?"] = engines.get(d.get("engine") or "?", 0) + 1
        if not dictations:
            return "no dictations recorded yet"
        total_ms.sort()
        med = total_ms[len(total_ms) // 2] if total_ms else 0
        return (f"{dictations} dictation(s)\n"
                f"  median total_ms   {med}   (key release -> text ready)\n"
                f"  fastest / slowest {total_ms[0]} / {total_ms[-1]}\n"
                f"  engines           {engines}")

    def _process(self, text, app):
        if not text:
            return "process needs `text`"
        exe = _hs()
        if not exe:
            return "Hammerspoon CLI not found — cannot reach the post-processing pipeline"
        # The one call that must carry data. Passed as a Lua long-bracket literal
        # so quotes and backslashes in the text cannot terminate the string, and
        # the payload is refused outright if it contains the closing delimiter.
        payload, appname = str(text), str(app or "TextEdit")
        if "]==]" in payload or "]==]" in appname:
            return "text contains the Lua long-bracket delimiter and was refused"
        lua = ('print(require("rappvoice")._processFor([==[%s]==], [==[%s]==]))'
               % (payload, appname))
        try:
            p = subprocess.run([exe, "-c", lua], capture_output=True, text=True, timeout=60)
        except Exception as exc:
            return f"post-processing failed: {type(exc).__name__}: {exc}"
        out = (p.stdout or "").strip().splitlines()
        return out[-1].strip() if out else (p.stderr or "no output").strip()

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "doctor").strip().lower()
        try:
            if action not in self.ACTIONS:
                return "unknown action '%s'. Try: %s" % (action, ", ".join(self.ACTIONS))
            native = _native_action(action, kwargs)
            if native is not None:
                return native
            if action == "doctor":
                return self._doctor()
            if action == "dictionary":
                return self._dictionary()
            if action == "add_term":
                return self._add_term(kwargs.get("term"))
            if action == "stats":
                return self._stats()
            if action == "process":
                return self._process(kwargs.get("text"), kwargs.get("app"))
            return "unknown action '%s'. Try: %s" % (action, ", ".join(self.ACTIONS))
        except Exception as exc:
            return "action '%s' failed: %s: %s" % (action, type(exc).__name__, exc)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
