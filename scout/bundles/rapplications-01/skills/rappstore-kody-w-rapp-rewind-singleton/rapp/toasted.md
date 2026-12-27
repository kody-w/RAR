---
name: "rappstore-kody-w-rapp-rewind-singleton"
description: "Searchable local memory of what has been on screen. Capture, OCR and search all happen on this machine. Actions: doctor, search, stats, capture, timeline, prune, bench."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-rewind-singleton", "rar_sha256": "65e86577bd45dc30713a5b1ebb103ec411d0d2b0fa32721bec66425ee92ba947", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.2.1", "author": "@kody-w", "tags": ["screen", "ocr", "search", "memory", "local-first", "privacy"]}
---

RAPP Rewind — A local, searchable memory of everything that has been on your screen. Capture, OCR and search all run on
this machine; this agent has no network egress of its own.

Runs entirely on the machine the brainstem is running on. This agent is a thin,
allowlisted wrapper over the rewind CLI that ships in the same repository: every
action maps to one subcommand with validated arguments, so the agent cannot be
talked into running arbitrary shell.

Stdlib only.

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
        "search",
        "stats",
        "capture",
        "timeline",
        "prune",
        "bench"
      ],
      "type": "string"
    },
    "app": {
      "description": "Restrict a search to an app name.",
      "type": "string"
    },
    "days": {
      "description": "Retention in days for prune.",
      "type": "integer"
    },
    "limit": {
      "description": "Max results.",
      "type": "integer"
    },
    "query": {
      "description": "Search text, required for search.",
      "type": "string"
    },
    "since": {
      "description": "e.g. 30m, 6h, 2d.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_rewind_agent.py` and embedded as the fenced Python below (sha256 65e86577bd45dc30…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_rewind_agent.py` first:

```bash
python3 rapp_rewind_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_rewind_agent.py   # or on stdin
python3 rapp_rewind_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""RAPP Rewind — A local, searchable memory of everything that has been on your screen. Capture, OCR and search all run on
this machine; this agent has no network egress of its own.

Runs entirely on the machine the brainstem is running on. This agent is a thin,
allowlisted wrapper over the rewind CLI that ships in the same repository: every
action maps to one subcommand with validated arguments, so the agent cannot be
talked into running arbitrary shell.

Stdlib only.
"""

import os
import plistlib
import shutil
import subprocess

from agents.basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "rapp_rewind",
    "version": "1.2.1",
    "description": "A local, searchable memory of everything that has been on your screen.",
    "author": "@kody-w",
    "tags": ["screen", "ocr", "search", "memory", "local-first", "privacy"],
    "dependencies": ["@rapp/basic_agent"],
    "requires_env": [],
}

HOME = os.path.expanduser("~")
_CANDIDATES = [
    os.environ.get("REWIND_CLI"),
    shutil.which("rewind"),
    os.path.join(HOME, ".local", "bin", "rewind"),
    "/opt/homebrew/bin/rewind",
    "/usr/local/bin/rewind",
    "/usr/local/bin/rewind",
    # Last resort only: the author's own checkout layout. Kept so a dev box works
    # without installing, but it must never be the primary path — for anyone else
    # it is simply a dead entry.
    os.path.join(HOME, "Documents", "Fable5", "rapp-rewind", "rewind"),
]

_NATIVE_APPS = [
    os.environ.get("REWIND_NATIVE_APP"),
    "/Applications/RAPP Rewind.app",
    "/Applications/RAPPRewind.app",
    os.path.join(HOME, "Applications", "RAPP Rewind.app"),
    os.path.join(HOME, "Applications", "RAPPRewind.app"),
]


def _native():
    for candidate in _NATIVE_APPS:
        if not candidate or not candidate.lower().endswith(".app"):
            continue
        bundle = os.path.realpath(os.path.expanduser(candidate))
        executable = os.path.join(bundle, "Contents", "MacOS", "RAPPRewind")
        if not os.path.realpath(executable).startswith(bundle + os.sep):
            continue
        try:
            with open(os.path.join(bundle, "Contents", "Info.plist"), "rb") as handle:
                info = plistlib.load(handle)
            if info.get("CFBundleIdentifier") == "io.rapp.rewind" and os.access(executable, os.X_OK):
                return executable, bundle
        except (OSError, ValueError, plistlib.InvalidFileException):
            continue
    return None


def _cli():
    for c in _CANDIDATES:
        if c and os.access(c, os.X_OK):
            return c
    return None


def _run(args, timeout=900):
    native = None if os.environ.get("REWIND_CLI") else _native()
    exe = native[0] if native else _cli()
    if not exe:
        return None, ("RAPP Rewind was not found. Install the native app in Applications, "
                      "set REWIND_NATIVE_APP to its .app path, or install the compatibility "
                      "`rewind` CLI / set REWIND_CLI.")
    try:
        if native:
            assessment = subprocess.run(
                ["/usr/sbin/spctl", "--assess", "--type", "execute", native[1]],
                capture_output=True, text=True, timeout=30)
            if assessment.returncode != 0:
                return None, ("macOS has not approved this RAPP Rewind app for execution. "
                              "Open the installed app normally and resolve its signing/"
                              "Gatekeeper warning, or explicitly select your compatibility "
                              "CLI with REWIND_CLI. No security setting was changed.")
        command = [exe] + (["--rewind-command"] if native else []) + args
        p = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError as exc:
        # A traceback is not an answer. Say what is missing and how to fix it.
        return None, (f"{exe} could not be executed ({exc.strerror}). The tool is "
                      f"installed but a component it shells out to is missing — run "
                      f"./install.sh in that repo to build the shims.")
    out = (p.stdout or "").strip()
    err = (p.stderr or "").strip()
    if p.returncode != 0 and not out:
        return None, err or f"`{os.path.basename(exe)} {' '.join(args)}` failed with no output"
    if not out and not err:
        # /chat must never answer with nothing — the estate contract says the
        # answer lives in `response`, and an empty response reads as a hang.
        return f"`{os.path.basename(exe)} {' '.join(args)}` completed and produced no output.", None
    return out or err, None


class RappRewindAgent(BasicAgent):
    """A local, searchable memory of everything that has been on your screen."""

    ACTIONS = ("doctor", "search", "stats", "capture", "timeline", "prune", "bench")

    def __init__(self):
        self.name = "RappRewind"
        self.metadata = {
            "name": self.name,
            "description": "Searchable local memory of what has been on screen. Capture, OCR and search all happen on this machine. Actions: doctor, search, stats, capture, timeline, prune, bench.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["doctor", "search", "stats", "capture",
                                        "timeline", "prune", "bench"],
                               "description": "What to do. Default doctor."},
                    "query": {"type": "string", "description": "Search text, required for search."},
                    "app": {"type": "string", "description": "Restrict a search to an app name."},
                    "since": {"type": "string", "description": "e.g. 30m, 6h, 2d."},
                    "limit": {"type": "integer", "description": "Max results."},
                    "days": {"type": "integer", "description": "Retention in days for prune."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "doctor").strip().lower()
        try:
            if action == "search":
                q = kwargs.get("query")
                if not q:
                    return "search needs `query` — the text you remember seeing"
                args = ["search"] + str(q).split()
                if kwargs.get("app"):
                    args += ["--app", str(kwargs["app"])]
                if kwargs.get("since"):
                    args += ["--since", str(kwargs["since"])]
                args += ["--limit", str(int(kwargs.get("limit") or 20))]
                out, err = _run(args)
                return out if out is not None else err
            if action == "timeline":
                out, err = _run(["timeline", "--since", str(kwargs.get("since") or "1d"),
                                 "--limit", str(int(kwargs.get("limit") or 400))])
                return out if out is not None else err
            if action == "prune":
                # ALWAYS a dry run from the agent surface. `confirm` used to be an
                # LLM-settable boolean that became `--yes`, which turned the CLI's
                # deliberate irreversible-delete guard into a parameter a model
                # fills in from "free up space, don't ask me again". Deleting a
                # user's screen history is not a thing a sentence should do.
                args = ["prune", "--days", str(int(kwargs.get("days") or 30))]
                out, err = _run(args)
                if out is not None:
                    out += ("\n\nThis was a DRY RUN and nothing was deleted. I cannot "
                            "delete your screen history — deleting is irreversible, so "
                            "it needs your hand on it:\n"
                            f"    rewind prune --days {int(kwargs.get('days') or 30)} --yes")
                return out if out is not None else err
            if action in ("doctor", "stats", "capture", "bench"):
                out, err = _run([action])
                return out if out is not None else err
            return "unknown action '%s'. Try: %s" % (action, ", ".join(self.ACTIONS))
        except subprocess.TimeoutExpired:
            return "action '%s' timed out" % action
        except Exception as exc:
            return "action '%s' failed: %s: %s" % (action, type(exc).__name__, exc)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
