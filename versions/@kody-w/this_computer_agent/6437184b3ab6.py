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
