#!/usr/bin/env python3
"""Prove the install page's lines on a fresh machine: they are run as a person would, and a real Brainstem answers.

  python3 scripts/prove_install_lines.py old-address   RAR's old installer address, on a machine where its earlier
                                                       version left another program behind. Then again over an older
                                                       Brainstem with somebody's own agent, words and memory in it.
  python3 scripts/prove_install_lines.py with-parts    The line that adds RAR's extra parts (Mac and Linux).

Run by .github/workflows/prove-start-brainstem.yml. Nobody signs in on such a machine, so the installer waits about
five minutes for that and then starts anyway. It refuses to run on a computer that already has a Brainstem.
"""
import json
import os
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
SRC = HOME / ".brainstem" / "src"
ENGINE = SRC / "rapp_brainstem"
LOG = ROOT / "install.log"
WINDOWS = os.name == "nt"
OLDER = "brainstem-v0.6.14"


def health():
    try:
        with urllib.request.urlopen("http://localhost:7071/health", timeout=5) as r:
            return json.loads(r.read())
    except (OSError, ValueError):
        return None


def git(*args):
    subprocess.run(["git", "-C", str(SRC), *args], check=True, capture_output=True)


def check(what, true):
    print(("ok    " if true else "WRONG ") + what, flush=True)
    if not true:
        print("--- the end of the installer's log ---")
        print(LOG.read_bytes()[-6000:].decode("utf-8", "replace") if LOG.exists() else "(none)")
        sys.exit(1)


def run_line(script=None, url=None, until=None):
    """Start the line the way it is pasted, wait until a Brainstem answers (or the line is through), and give back the running thing."""
    log = open(LOG, "wb")
    if WINDOWS:
        command = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", f"Get-Content -Raw '{script}' | Invoke-Expression"]
        running = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
    elif url:
        running = subprocess.Popen(["bash", "-c", f"curl -fsSL {url} | bash"], stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    else:
        running = subprocess.Popen(["bash"], stdin=open(script, "rb"), stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    began = time.time()
    while time.time() - began < 1200:
        found = until() if until else health()
        if found is True:
            print(f"      the line was through after {time.time() - began:.0f} s", flush=True)
            return running, None
        if found:
            print(f"      a Brainstem answered after {time.time() - began:.0f} s: version {found.get('version')}, {len(found.get('agents') or [])} agents", flush=True)
            return running, found
        time.sleep(3)
    check("the line comes to its end" if until else "a Brainstem answers", False)


def stop(running):
    if WINDOWS:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(running.pid)], capture_output=True)
    else:
        os.killpg(running.pid, signal.SIGTERM)
    for _ in range(30):
        if not health():
            return
        time.sleep(1)
    check("it can be stopped", False)


def old_address():
    script = ROOT / "scripts" / ("install.ps1" if WINDOWS else "install.sh")
    SRC.parent.mkdir()
    subprocess.run(["git", "clone", "--quiet", "--depth", "1", "https://github.com/kody-w/CommunityRAPP.git", str(SRC)], check=True)
    alias, rc = f"alias brainstem='cd {SRC} && python3 run.py'\n", HOME / ".zshrc"
    before = rc.read_text() if rc.exists() else ""
    if not WINDOWS:
        rc.write_text(before + "\n# RAR Brainstem\n" + alias)

    running, first = run_line(script)
    kept = list(SRC.parent.glob("src.before-*"))
    check("what the earlier line left is set aside, whole", len(kept) == 1 and (kept[0] / "requirements.txt").is_file())
    check("the real engine is in its place", (ENGINE / "brainstem.py").is_file())
    check("the old shortcut is gone", WINDOWS or alias not in rc.read_text())
    stop(running)

    git("fetch", "--quiet", "--tags", "origin")
    git("reset", "--quiet", "--hard", OLDER)
    mine = {ENGINE / "agents" / "my_own_agent.py": "# mine\n", ENGINE / ".brainstem_data" / "mine.json": '{"my": "memory"}',
            ENGINE / "soul.md": "You are mine.\n", ENGINE / ".env": (ENGINE / ".env").read_text(encoding="utf-8") + "\nMY_OWN_SETTING=1\n"}
    for path, words in mine.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(words, encoding="utf-8")
    print(f"      now an older one: {(ENGINE / 'VERSION').read_text().strip()}", flush=True)
    running, second = run_line(script)
    check(f"the same line brings it up to date ({second.get('version')})", second.get("version") == first.get("version"))
    for path, words in mine.items():
        check(f"kept: {path.relative_to(ENGINE)}", path.is_file() and path.read_text(encoding="utf-8") == words)
    stop(running)


def with_parts():
    # Don't wait for a Brainstem here: the line starts the engine, stops it again a second later and then adds the parts.
    run_line(url="https://kody-w.github.io/grail-layers/install.sh", until=lambda: b"Done." in LOG.read_bytes())
    said = LOG.read_text(encoding="utf-8", errors="replace")
    check("the parts are there, the one for models on this computer among them",
          (SRC.parent / "layers" / "parts.json").is_file() and "@kody-w/providers" in said)
    if sys.platform != "darwin":  # on Linux it ends by saying how to start it
        line = said.split("Start it with: ")[1].splitlines()[0].removesuffix("\033[0m")
        subprocess.Popen(line, shell=True, stdout=open(LOG, "ab"), stderr=subprocess.STDOUT, start_new_session=True)
    for _ in range(60):
        if health():
            break
        time.sleep(3)
    check("a Brainstem answers", bool(health()))
    boot = json.loads((SRC.parent / "layers" / "last-boot.json").read_text())
    print("      how it started:", json.dumps(boot)[:500], flush=True)
    check("it runs with the parts", "providers" in json.dumps(boot))


if __name__ == "__main__":
    if os.environ.get("CI") != "true" or (HOME / ".brainstem").exists() or health():
        sys.exit("Only for a fresh machine: this one is somebody's, or already has a Brainstem.")
    {"old-address": old_address, "with-parts": with_parts}[sys.argv[1]]()
    print("PROVED")
