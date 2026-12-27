---
name: "rar-rapp-start-brainstem"
description: "Start the person's Brainstem on this computer. Use when they say 'start my Brainstem', 'install a Brainstem' or 'is my Brainstem up'. It reports one already running, starts an installed one, or installs one after the person says yes. Pass yes=true only after the person has agreed to the install."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/start_brainstem_agent", "rar_sha256": "d79d1b29cebde0efd3d59750fe7291cd5bb2e8b84a5b752eec86a045fc345dc5", "source_kind": "rar-agent", "source_commit": "a12ea00788f1f38a27375c04d8be93b7e62584be", "version": "1.0.2", "author": "RAPP", "tags": ["brainstem", "install", "start", "onboarding"]}
---

start_brainstem_agent — starts the person's Brainstem for them, so they never type the install line.

What it does, in order, and stops at the first that fits:
  1. A Brainstem already answers on this computer  -> says so. Changes nothing.
  2. Something else is using the Brainstem's port  -> says so and stops. It never stops another program.
  3. A Brainstem is installed but not running      -> starts it and waits until it answers.
  4. Nothing is installed                          -> asks for a yes, then downloads the whole installer to a
     file (never piped half-read into a shell), runs it, and waits until the Brainstem answers.

Ask it "status" at any time. It only talks to this computer and to the installer's public page.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "start (default) or status",
      "enum": [
        "start",
        "status"
      ],
      "type": "string"
    },
    "wait": {
      "description": "seconds to wait for it to answer (default 240)",
      "type": "integer"
    },
    "yes": {
      "description": "true only when the person agreed to install",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `start_brainstem_agent.py` and embedded as the fenced Python below (sha256 d79d1b29cebde0ef…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `start_brainstem_agent.py` first:

```bash
python3 start_brainstem_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 start_brainstem_agent.py   # or on stdin
python3 start_brainstem_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/start_brainstem_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/start_brainstem_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/start_brainstem_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""start_brainstem_agent — starts the person's Brainstem for them, so they never type the install line.

What it does, in order, and stops at the first that fits:
  1. A Brainstem already answers on this computer  -> says so. Changes nothing.
  2. Something else is using the Brainstem's port  -> says so and stops. It never stops another program.
  3. A Brainstem is installed but not running      -> starts it and waits until it answers.
  4. Nothing is installed                          -> asks for a yes, then downloads the whole installer to a
     file (never piped half-read into a shell), runs it, and waits until the Brainstem answers.

Ask it "status" at any time. It only talks to this computer and to the installer's public page.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/start_brainstem_agent",
    "version": "1.0.2",
    "display_name": "Start Brainstem",
    "description": "Starts the person's Brainstem for them: says if one is already up, starts an installed one, or (after a yes) installs and starts one. Never stops another program.",
    "author": "RAPP",
    "tags": ["brainstem", "install", "start", "onboarding"],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent

PORT = 7071
URL = f"http://localhost:{PORT}"
HOME = Path.home() / ".brainstem"
INSTALLER = "https://kody-w.github.io/rapp-installer/install." + ("ps1" if os.name == "nt" else "sh")
LOG = Path(tempfile.gettempdir()) / "start-brainstem.log"


def health():
    """The Brainstem's own health answer, or None."""
    try:
        with urllib.request.urlopen(f"{URL}/health", timeout=2) as r:
            got = json.loads(r.read().decode("utf-8", "replace"))
        return got if isinstance(got, dict) and "agents" in got else None
    except Exception:
        return None


def port_busy():
    s = socket.socket()
    s.settimeout(1)
    try:
        return s.connect_ex(("127.0.0.1", PORT)) == 0
    finally:
        s.close()


def installed():
    """(python, folder) of a whole installed Brainstem, or None. A half-finished install does not count."""
    src = HOME / "src" / "rapp_brainstem"
    for py in (HOME / "venv" / "bin" / "python", HOME / "venv" / "Scripts" / "python.exe"):
        if py.exists() and (src / "brainstem.py").exists():
            try:
                whole = subprocess.run([str(py), "-c", "import flask, requests"], capture_output=True, timeout=30)
            except Exception:
                return None
            return (py, src) if whole.returncode == 0 else None
    return None


def detached(cmd, cwd=None):
    """Run it on its own, so it keeps going after this agent has answered."""
    out = open(LOG, "ab")
    kw = {"stdin": subprocess.DEVNULL, "stdout": out, "stderr": out, "cwd": str(cwd) if cwd else None}
    if os.name == "nt":
        kw["creationflags"] = 0x08000000 | 0x00000200  # no window, own group
    else:
        kw["start_new_session"] = True
    return subprocess.Popen([str(c) for c in cmd], **kw)


def wait_up(seconds, proc=None):
    """The health answer, or None. Stops early when the thing we started has ended without one."""
    end = time.time() + seconds
    while time.time() < end:
        h = health()
        if h:
            return h
        if proc is not None and proc.poll() is not None:
            return health()
        time.sleep(2)
    return None


def log_tail(n=6):
    """The last few plain lines of the log, colour codes removed."""
    if not LOG.exists():
        return ""
    text = re.sub(r"\x1b\[[0-9;]*m", "", LOG.read_bytes()[-2000:].decode("utf-8", "replace"))
    return " | ".join([l.strip() for l in text.splitlines() if l.strip()][-n:])


def stopped(proc, what):
    return {"status": "failed", "say": f"{what} stopped before a Brainstem answered. Nothing else was changed. "
            f"Its last lines: {log_tail()}", "log": str(LOG)}


def fetch_installer():
    """Download the whole installer to a file first. Returns (path, sha256)."""
    with urllib.request.urlopen(INSTALLER, timeout=60) as r:
        body = r.read()
    if len(body) < 2000 or (os.name != "nt" and not body.startswith(b"#!")):
        raise ValueError("the installer did not download whole")
    path = Path(tempfile.mkdtemp(prefix="brainstem-install-")) / INSTALLER.rsplit("/", 1)[1]
    # Windows PowerShell reads a saved script without an encoding mark as the local code page and then
    # cannot parse it (9 errors, seen 2026-11-10). The mark is added to the saved copy only; the
    # fingerprint reported is of the bytes as downloaded.
    mark = b"\xef\xbb\xbf" if os.name == "nt" and not body.startswith(b"\xef\xbb\xbf") else b""
    path.write_bytes(mark + body)
    return path, hashlib.sha256(body).hexdigest()


def up(h, how):
    say = f"Your Brainstem is up ({how}). Open {URL}"
    if h.get("status") == "unauthenticated":
        say += f" . It still needs you to sign in once: {URL}/login"
    return {"status": "up", "say": say, "url": URL, "version": h.get("version"), "agents": len(h.get("agents") or [])}


def start(yes=False, wait=240):
    h = health()
    if h:
        return up(h, "it was already running; nothing changed")
    if port_busy():
        return {"status": "blocked", "say": f"Another program is using port {PORT} and it is not a Brainstem. "
                "I will not stop it. Close that program, then ask me again."}
    have = installed()
    if have:
        py, src = have
        proc = detached([py, "brainstem.py"], cwd=src)
        h = wait_up(wait, proc)
        if h:
            return up(h, "started the one already installed")
        if proc.poll() is not None:
            return stopped(proc, "The Brainstem")
        return {"status": "starting", "say": f"I started it but it has not answered yet. Ask me for status. Log: {LOG}"}
    if not yes:
        return {"status": "ask", "say": "No Brainstem is installed on this computer. I can install and start one: "
                f"I download the installer from {INSTALLER}, run it, and it puts everything in {HOME}. "
                "It can take a few minutes. Say yes and I will do it."}
    try:
        path, sha = fetch_installer()
    except Exception as e:
        return {"status": "failed", "say": f"I could not download the installer: {e}"}
    if os.name == "nt":
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", path]
    else:
        cmd = ["bash", path]
    proc = detached(cmd)
    h = wait_up(wait, proc)
    if h:
        out = up(h, "installed and started")
        out["installer_sha256"] = sha
        return out
    if proc.poll() is not None:
        out = stopped(proc, "The installer")
        out["installer_sha256"] = sha
        return out
    return {"status": "installing", "installer_sha256": sha,
            "say": f"The install is still running. Ask me for status in a minute. Log: {LOG}"}


def status():
    h = health()
    if h:
        return up(h, "running")
    if port_busy():
        return {"status": "blocked", "say": f"Port {PORT} is in use by something that is not a Brainstem."}
    return {"status": "installed-not-running" if installed() else "not-installed",
            "say": "No Brainstem is answering right now.", "log_tail": log_tail()}


class StartBrainstemAgent(BasicAgent):
    def __init__(self):
        self.name = "StartBrainstem"
        self.metadata = {
            "name": self.name,
            "description": "Start the person's Brainstem on this computer. Use when they say 'start my Brainstem', "
                           "'install a Brainstem' or 'is my Brainstem up'. It reports one already running, starts "
                           "an installed one, or installs one after the person says yes. Pass yes=true only after "
                           "the person has agreed to the install.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["start", "status"], "description": "start (default) or status"},
                    "yes": {"type": "boolean", "description": "true only when the person agreed to install"},
                    "wait": {"type": "integer", "description": "seconds to wait for it to answer (default 240)"},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        if kwargs.get("action") == "status":
            return json.dumps(status())
        return json.dumps(start(bool(kwargs.get("yes")), int(kwargs.get("wait") or 240)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
