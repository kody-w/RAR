---
name: "rappstore-kody-w-rapp-shot-singleton"
description: "Screenshots for review before sharing. Native capture/edit/OCR requests are staged in an installed RAPP Shot app; a user starts capture and approves the final preview before copy/export. Local OCR and opaque redaction can miss credentials. Explicit SHOT_CLI keeps the legacy backend. Actions: doctor, capture, ocr, redact, annotate, list."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-shot-singleton", "rar_sha256": "bc817f0fdf172cb4e16bbba507e8381838f444033cc0b277d0f55c679d72f61d", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.3.1", "author": "@kody-w", "tags": ["screenshot", "ocr", "redaction", "privacy", "local-first"]}
---

RAPP Shot — Capture, annotate and redact screenshots on-device. Finds credentials with OCR and paints them out opaquely.

Optional integration for an already-installed RAPP Shot app or legacy shot CLI.
Native capture/edit/OCR requests are staged for user review, never silently
captured or copied. Legacy CLI actions remain allowlisted subcommands; no shell
is used. Installing this Python file does not install the native application.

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
        "capture",
        "ocr",
        "redact",
        "annotate",
        "list"
      ],
      "type": "string"
    },
    "auto": {
      "description": "Redaction: find secrets by OCR.",
      "type": "boolean"
    },
    "box": {
      "description": "Manual region as x,y,w,h.",
      "type": "string"
    },
    "copy": {
      "description": "Request clipboard output. Native mode requires final preview approval; the legacy CLI retains its copy behavior.",
      "type": "boolean"
    },
    "dry_run": {
      "description": "Redaction: report without painting.",
      "type": "boolean"
    },
    "image": {
      "description": "Shot name or path; defaults to the most recent.",
      "type": "string"
    },
    "limit": {
      "description": "Max rows for list.",
      "type": "integer"
    },
    "mode": {
      "description": "Native app: all modes require user confirmation. Legacy CLI: only screen works headlessly.",
      "enum": [
        "region",
        "window",
        "screen"
      ],
      "type": "string"
    },
    "name": {
      "description": "Label for the capture.",
      "type": "string"
    },
    "text": {
      "description": "Annotation text as x,y,message.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_shot_agent.py` and embedded as the fenced Python below (sha256 bc817f0fdf172cb4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_shot_agent.py` first:

```bash
python3 rapp_shot_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_shot_agent.py   # or on stdin
python3 rapp_shot_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""RAPP Shot — Capture, annotate and redact screenshots on-device. Finds credentials with OCR and paints them out opaquely.

Optional integration for an already-installed RAPP Shot app or legacy shot CLI.
Native capture/edit/OCR requests are staged for user review, never silently
captured or copied. Legacy CLI actions remain allowlisted subcommands; no shell
is used. Installing this Python file does not install the native application.

Stdlib only.
"""

import os
import plistlib
import shutil
import subprocess
from urllib.parse import quote, urlencode

from agents.basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "rapp_shot",
    "version": "1.3.1",
    "description": "Capture and edit screenshots locally, with opaque credential redaction and preview review. Native requests require user confirmation; detection is not an all-clear.",
    "author": "@kody-w",
    "tags": ["screenshot", "ocr", "redaction", "privacy", "local-first"],
    "dependencies": ["@rapp/basic_agent"],
    "requires_env": [],
}

HOME = os.path.expanduser("~")
_CANDIDATES = [
    os.environ.get("SHOT_CLI"),
    shutil.which("shot"),
    os.path.join(HOME, ".local", "bin", "shot"),
    "/opt/homebrew/bin/shot",
    "/usr/local/bin/shot",
    "/usr/local/bin/shot",
    # Last resort only: the author's own checkout layout. Kept so a dev box works
    # without installing, but it must never be the primary path — for anyone else
    # it is simply a dead entry.
    os.path.join(HOME, "Documents", "Fable5", "rapp-shot", "shot"),
]


def _cli():
    for c in _CANDIDATES:
        if c and os.access(c, os.X_OK):
            return c
    return None


def _native_app():
    if os.environ.get("SHOT_CLI"):
        return None
    candidates = [
        os.environ.get("RAPP_SHOT_APP"),
        "/Applications/RAPPShot.app",
        "/Applications/RAPP Shot.app",
        os.path.join(HOME, "Applications", "RAPPShot.app"),
        os.path.join(HOME, "Applications", "RAPP Shot.app"),
    ]
    for app in candidates:
        if not app:
            continue
        executable = os.path.join(app, "Contents", "MacOS", "RAPPShot")
        if not os.access(executable, os.X_OK):
            continue
        try:
            with open(os.path.join(app, "Contents", "Info.plist"), "rb") as stream:
                info = plistlib.load(stream)
                if isinstance(info, dict) and info.get("CFBundleIdentifier") == "io.rapp.shot":
                    return app
        except (OSError, ValueError, plistlib.InvalidFileException):
            continue
    return None


def _native_command(app, args):
    action = args[0]
    executable = os.path.join(app, "Contents", "MacOS", "RAPPShot")
    if action == "doctor":
        return [executable, "--diagnose"], None
    if action == "list":
        limit = int(args[2]) if len(args) == 3 and args[1] == "--limit" else 20
        if not 1 <= limit <= 100:
            raise ValueError("native list limit must be 1 through 100")
        return [executable, "--agent-list", "--limit", str(limit)], None
    if action not in ("capture", "ocr", "redact", "annotate"):
        raise ValueError("unsupported native action")
    values = {"auto": "false"}
    value_flags = {"--mode": "mode", "--name": "name", "--box": "box",
                   "--arrow": "arrow", "--crop": "crop", "--text": "text"}
    flags = {"--auto": "auto", "--auto-redact": "auto",
             "--copy": "copy", "--dry-run": "dry_run"}
    index = 1
    while index < len(args):
        argument = args[index]
        if argument in flags:
            values[flags[argument]] = "true"
        elif argument in value_flags:
            index += 1
            if index >= len(args):
                raise ValueError("missing value for " + argument)
            values[value_flags[argument]] = args[index]
        elif not argument.startswith("-") and "image" not in values:
            path = os.path.expanduser(argument)
            if not os.path.isabs(path) and not os.path.exists(path):
                root = os.path.expanduser(os.environ.get("SHOT_HOME") or "~/.rappshot")
                path = os.path.join(root, "shots", path if path.endswith(".png") else path + ".png")
            values["image"] = os.path.abspath(path)
        else:
            raise ValueError("unsupported native argument: " + argument)
        index += 1
    url = "rappshot://action/" + action + "?" + urlencode(values, quote_via=quote)
    if len(url.encode("utf-8")) > 16384:
        raise ValueError("native action exceeds the 16 KB limit")
    return ["/usr/bin/open", "-a", app, url], (
        "Opened RAPP Shot with a staged " + action + " request. "
        "Review & Apply in the app; capture requires clicking Capture, and "
        "copy/export requires reviewing the final preview. "
        "No capture, clipboard write, or export was performed by this request.")


def _run(args, timeout=900):
    app = _native_app()
    notice = None
    if app:
        command, notice = _native_command(app, args)
        exe = command[0]
    else:
        exe = _cli()
        command = [exe] + args if exe else []
    if not exe:
        return None, ("RAPP Shot not found. Install RAPPShot.app in /Applications "
                      "(or set RAPP_SHOT_APP), or install the legacy shot CLI / set SHOT_CLI.")
    try:
        p = subprocess.run(command, capture_output=True, text=True,
                           timeout=min(timeout, 30) if app else timeout)
    except FileNotFoundError as exc:
        # A traceback is not an answer. Say what is missing and how to fix it.
        return None, (f"{exe} could not be executed ({exc.strerror}). The tool is "
                      f"installed but a component it shells out to is missing — run "
                      f"./install.sh in that repo to build the shims.")
    out = (p.stdout or "").strip()
    err = (p.stderr or "").strip()
    if p.returncode != 0:
        return None, f"{os.path.basename(exe)} exited {p.returncode}: " + (err or out or "no output")
    if notice:
        return notice, None
    if not out and not err:
        # /chat must never answer with nothing — the estate contract says the
        # answer lives in `response`, and an empty response reads as a hang.
        return f"`{os.path.basename(exe)} {' '.join(args)}` completed and produced no output.", None
    return out or err, None


class RappShotAgent(BasicAgent):
    """Capture, annotate and redact screenshots on-device. Finds credentials with OCR and paints them out opaquely."""

    ACTIONS = ("doctor", "capture", "ocr", "redact", "annotate", "list")

    def __init__(self):
        self.name = "RappShot"
        self.metadata = {
            "name": self.name,
            "description": "Screenshots for review before sharing. Native capture/edit/OCR requests are staged in an installed RAPP Shot app; a user starts capture and approves the final preview before copy/export. Local OCR and opaque redaction can miss credentials. Explicit SHOT_CLI keeps the legacy backend. Actions: doctor, capture, ocr, redact, annotate, list.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["doctor", "capture", "ocr", "redact",
                                        "annotate", "list"],
                               "description": "What to do. Default doctor."},
                    "image": {"type": "string", "description": "Shot name or path; defaults to the most recent."},
                    "mode": {"type": "string", "enum": ["region", "window", "screen"],
                             "description": "Native app: all modes require user confirmation. Legacy CLI: only screen works headlessly."},
                    "name": {"type": "string", "description": "Label for the capture."},
                    "auto": {"type": "boolean", "description": "Redaction: find secrets by OCR."},
                    "dry_run": {"type": "boolean", "description": "Redaction: report without painting."},
                    "copy": {"type": "boolean", "description": "Request clipboard output. Native mode requires final preview approval; the legacy CLI retains its copy behavior."},
                    "box": {"type": "string", "description": "Manual region as x,y,w,h."},
                    "text": {"type": "string", "description": "Annotation text as x,y,message."},
                    "limit": {"type": "integer", "description": "Max rows for list."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "doctor").strip().lower()
        try:
            if action == "capture":
                mode = kwargs.get("mode") or "screen"
                if mode not in ("region", "window", "screen"):
                    return "mode must be region, window or screen"
                if mode in ("region", "window") and not _native_app():
                    return ("region and window capture open an interactive picker, so they cannot "
                            "run headlessly with the CLI. Install the native RAPP Shot app, "
                            "use mode='screen', or use the legacy Hammerspoon hotkeys.")
                args = ["capture", "--mode", mode]
                if kwargs.get("name"):
                    args += ["--name", str(kwargs["name"])]
                if kwargs.get("auto"):
                    args.append("--auto-redact")
                if kwargs.get("copy"):
                    args.append("--copy")
                out, err = _run(args)
                return out if out is not None else err
            if action == "ocr":
                args = ["ocr"]
                if kwargs.get("image"):
                    args.append(str(kwargs["image"]))
                if kwargs.get("copy"):
                    args.append("--copy")
                out, err = _run(args)
                return out if out is not None else err
            if action == "redact":
                args = ["redact"]
                if kwargs.get("image"):
                    args.append(str(kwargs["image"]))
                if kwargs.get("auto", True):
                    args.append("--auto")
                if kwargs.get("box"):
                    args += ["--box", str(kwargs["box"])]
                if kwargs.get("dry_run"):
                    args.append("--dry-run")
                if kwargs.get("copy"):
                    args.append("--copy")
                out, err = _run(args)
                return out if out is not None else err
            if action == "annotate":
                args = ["annotate"]
                if kwargs.get("image"):
                    args.append(str(kwargs["image"]))
                for k, flag in (("box", "--box"), ("crop", "--crop"), ("arrow", "--arrow")):
                    if kwargs.get(k):
                        args += [flag, str(kwargs[k])]
                if kwargs.get("text"):
                    args += ["--text", str(kwargs["text"])]
                if not any(kwargs.get(k) for k in ("box", "crop", "arrow", "text")):
                    return "annotate needs at least one of box, crop, arrow or text"
                if kwargs.get("copy"):
                    args.append("--copy")
                out, err = _run(args)
                return out if out is not None else err
            if action == "list":
                out, err = _run(["list", "--limit", str(int(kwargs.get("limit") or 20))])
                return out if out is not None else err
            if action == "doctor":
                out, err = _run(["doctor"])
                return out if out is not None else err
            return "unknown action '%s'. Try: %s" % (action, ", ".join(self.ACTIONS))
        except subprocess.TimeoutExpired:
            return "action '%s' timed out" % action
        except Exception as exc:
            return "action '%s' failed: %s: %s" % (action, type(exc).__name__, exc)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
