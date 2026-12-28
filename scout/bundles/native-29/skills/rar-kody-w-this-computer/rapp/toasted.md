---
name: "rar-kody-w-this-computer"
description: "What this computer itself is and has, on a Mac and on a Windows PC: system, chip, cores, memory, graphics, free disk space, its clock with seconds, how long it is up, which well-known programs are there, and the versions of git and Xcode. Use it for every such question, also from another computer: it only looks and needs no yes. `programs` is a list of known names, so a program that isn't in it may still be there. What is missing in the answer could not be found out: say that, and guess nothing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/this_computer_agent", "rar_sha256": "6437184b3ab601d6678cb5f690ce68032657335972c8b3bee28a86ee2f48e21a", "source_kind": "rar-agent", "source_commit": "8b399ce58c0934d8d26abcd58c5ef38a54d49faf", "version": "1.1.0", "author": "kody-w", "tags": ["computer", "hardware", "pack", "look-only"]}
---

This computer: what it is and has, looked up and never guessed. All of it is in this one file, so any Brainstem on any of the person's
computers can use it, with or without OpenRappter. It only looks, and names no person and no file, so it needs no yes.
Standard library only.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "only": {
      "description": "Only these facts, when the question is about them alone. Left out: all of them.",
      "items": {
        "enum": [
          "system",
          "chip",
          "cores",
          "memory_gb",
          "graphics",
          "programs",
          "tools",
          "up_minutes",
          "free_gb",
          "clock"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `this_computer_agent.py` and embedded as the fenced Python below (sha256 6437184b3ab601d6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `this_computer_agent.py` first:

```bash
python3 this_computer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 this_computer_agent.py   # or on stdin
python3 this_computer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/this_computer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/this_computer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/this_computer_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""This computer: what it is and has, looked up and never guessed. All of it is in this one file, so any Brainstem on any of the person's
computers can use it, with or without OpenRappter. It only looks, and names no person and no file, so it needs no yes.
Standard library only.
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:  # quite alone
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name, self.metadata = name, metadata

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/this_computer_agent",
    "version": "1.1.0",
    "display_name": "This computer",
    "description": "Says what this computer is and has: system, chip, memory, graphics, free space, clock, how long it is up, known programs and tools.",
    "author": "kody-w",
    "tags": ["computer", "hardware", "pack", "look-only"],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": "Which of my computers has the most memory?",
}

FACTS = ["system", "chip", "cores", "memory_gb", "graphics", "programs", "tools", "up_minutes", "free_gb", "clock"]
# Programs people know by name. What isn't on this list isn't said.
PROGRAMS = ["Xcode", "Visual Studio Code", "Docker", "Blender", "Microsoft Excel", "Microsoft Word", "Microsoft PowerPoint", "Microsoft Outlook", "Microsoft Teams", "Final Cut Pro", "Logic Pro", "Keynote", "Numbers", "Pages", "Google Chrome", "Microsoft Edge", "Firefox", "Screen Studio", "OBS", "DaVinci Resolve", "Figma", "Slack", "Steam", "Unity Hub", "Tailscale"]
# One look for all of it: each start of PowerShell takes a second.
LOOK = r"""$ErrorActionPreference='SilentlyContinue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$o=Get-CimInstance Win32_OperatingSystem; $c=@(Get-CimInstance Win32_Processor)[0]
$n=@(Get-ItemProperty 'HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*','HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*','HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*' | ForEach-Object { $_.DisplayName } | Where-Object { $_ })
$g=if (Get-Command git) { "$(git --version)" } else { '' }
@{system=$o.Caption; build=$o.Version; chip=$c.Name; cores=[int]$env:NUMBER_OF_PROCESSORS; memory=[double]$o.TotalVisibleMemorySize; graphics=@(Get-CimInstance Win32_VideoController | ForEach-Object { $_.Name }); names=$n; git=$g} | ConvertTo-Json -Compress -Depth 3"""


def ask(*command, secs=5):
    """What it answers, or "" when there is none, it fails or takes too long."""
    try:
        r = subprocess.run(command, capture_output=True, timeout=secs, stdin=subprocess.DEVNULL, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return r.stdout.decode("utf-8", "replace").strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def version(said):
    """The first number: "git version 2.50.1 (Apple Git-155)" is 2.50.1."""
    m = re.search(r"\d+(?:\.\d+)+", said) or (re.match(r"Xcode (\d+)", said))
    return (m.group(1) if m.lastindex else m.group(0)) if m else None


def number(said):
    try:
        return float(said)
    except (TypeError, ValueError):
        return None


def of_a_mac():
    sysctl = lambda k: ask("/usr/sbin/sysctl", "-n", k)
    memory, cores = number(sysctl("hw.memsize")), number(sysctl("hw.ncpu"))
    chip, tools = sysctl("machdep.cpu.brand_string"), {}
    homes = ["/Applications", os.path.expanduser("~/Applications")]
    if ask("/usr/bin/xcode-select", "-p"):   # without the developer tools these names only open a question of macOS
        # The one a Terminal would take: Homebrew's own comes before that of macOS.
        git = next((p for p in ("/opt/homebrew/bin/git", "/usr/local/bin/git") if os.path.exists(p)), "/usr/bin/git")
        tools = {"git": version(ask(git, "--version", secs=15)), "Xcode": version(ask("/usr/bin/xcodebuild", "-version", secs=15))}
    boot = re.search(r"sec = (\d+)", sysctl("kern.boottime"))
    return {
        "system": ("macOS " + ask("/usr/bin/sw_vers", "-productVersion")).strip(), "chip": chip, "cores": cores and int(cores),
        "memory_gb": memory and round(memory / 2 ** 30), "graphics": "part of the chip" if chip.startswith("Apple") else None,
        "programs": [p for p in PROGRAMS if any(os.path.exists(os.path.join(h, p + ".app")) for h in homes)],
        "tools": {k: v for k, v in tools.items() if v}, "up_minutes": int((time.time() - int(boot.group(1))) // 60) if boot else None}


def of_windows(said):
    """What PowerShell said, in the same words as on a Mac."""
    word = lambda k: " ".join(str(said.get(k) or "").split())
    many = lambda k: [str(x) for x in (said.get(k) if isinstance(said.get(k), list) else [said.get(k)]) if x]
    names = [n.lower() for n in many("names")]
    names += [n[len("microsoft "):] for n in names if n.startswith("microsoft ")]
    office = any(n.startswith(("microsoft 365", "microsoft office")) for n in names)

    def has(p):
        p = p.lower()
        return any(n == p or n.startswith(p + " ") for n in names) or office and p in ("microsoft excel", "microsoft word", "microsoft powerpoint", "microsoft outlook")
    system, memory, git = word("system"), number(said.get("memory")), version(word("git"))
    return {
        "system": "%s (%s)" % (re.sub(r"^Microsoft ", "", system), word("build")) if system else None, "chip": word("chip"), "cores": said.get("cores"),
        # It names what is left over for Windows, a little less than what is built in.
        "memory_gb": memory and -int(-memory // 1048576), "graphics": ", ".join(many("graphics")),
        "programs": [p for p in PROGRAMS if has(p)], "tools": {"git": git} if git else {}}


def look():
    if sys.platform == "darwin":
        it = of_a_mac()
    elif os.name == "nt":
        import ctypes
        try:
            said = json.loads(ask("powershell", "-NoProfile", "-NonInteractive", "-Command", LOOK, secs=40))
        except ValueError:
            said = {}
        it = of_windows(said if isinstance(said, dict) else {})
        up = ctypes.windll.kernel32.GetTickCount64
        up.restype = ctypes.c_ulonglong
        it["up_minutes"] = up() // 60000
    else:
        it = {"system": sys.platform}
    try:
        it["free_gb"] = round(shutil.disk_usage(os.path.expanduser("~")).free / 1e9)
    except OSError:
        pass
    it["clock"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    # Without what could not be found out: an empty place would be read as "none".
    return {k: v for k, v in it.items() if v not in (None, "", [], {})}


class ThisComputerAgent(BasicAgent):
    def __init__(self):
        self.name = "ThisComputer"
        self.metadata = {
            "name": self.name,
            "description": (
                "What this computer itself is and has, on a Mac and on a Windows PC: system, chip, cores, memory, graphics, free disk space, its clock with seconds, how long it is up, "
                "which well-known programs are there, and the versions of git and Xcode. Use it for every such question, also from another computer: it only looks and needs no yes. "
                "`programs` is a list of known names, so a program that isn't in it may still be there. What is missing in the answer could not be found out: say that, and guess nothing."),
            "parameters": {"type": "object", "properties": {
                "only": {"type": "array", "items": {"type": "string", "enum": FACTS}, "description": "Only these facts, when the question is about them alone. Left out: all of them."},
            }, "required": []},
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, only=None, **kwargs):
        it, only = look(), [only] if isinstance(only, str) else [k for k in only if isinstance(k, str)] if isinstance(only, (list, tuple)) else []
        wanted = [k for k in only if k in FACTS]
        said = {"status": "success", "this_computer": {k: v for k, v in it.items() if k in wanted} if wanted else it}
        missing = [k for k in wanted if k not in it]
        if missing:
            said["not_found_out"] = missing
        return json.dumps(said, ensure_ascii=False)


if __name__ == "__main__":
    print(ThisComputerAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
