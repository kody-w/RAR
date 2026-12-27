---
name: "rar-kody-w-herd"
description: "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini and more), run, watched and steered from OpenRappter. A digest of herdr."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/herd_agent", "rar_sha256": "191f55630cef394ccfbb51b08e4403a20f246a4e7ec39d203602d3a4583556e8", "source_kind": "rar-agent", "source_commit": "52fcea9e5c9345a1f8d00dab61fd7a4991988e4a", "version": "1.1.0", "author": "OpenRappter", "tags": ["digest", "herdr", "agents", "claude", "codex", "copilot"]}
---

herd_agent.py: the herdr digest. Every coding helper on this computer, seen and steered from OpenRappter.

One file. Drop it into a Brainstem (its agents/ folder, then ask it to set up; or ~/.openrappter/controllers/herd/,
then run it once with --setup, after which OpenRappter's controller shelf finds it):
it fetches herdr from scratch, checks it, starts its own server and its watcher, proves itself with its own tests,
and, in a controller folder, lays down the controller shape (controller.json, chain.jsonl, tests.json, proof/).
Everything it makes lives in .herd/ beside this file. Delete this file and herdr is disconnected: its server stops,
its open cards come down, and .herd/ is removed.

herdr (https://herdr.dev, Apache-2.0) runs Claude Code, Codex, Copilot CLI, Gemini CLI and about twenty others, each
in its own terminal, and knows whether each is working, done, idle, or blocked on a question. This one Brainstem
controller carries herdr (a pinned release, fetched once into this folder and checked against its fingerprint, never
patched) and runs it in its own session, apart from any herdr the person runs. OpenRappter itself is not changed:
it reaches this file only through its controller shelf, and deleting this folder disconnects herdr completely (the
watcher notices, stops this controller's herdr, and ends). See CONTROLLERS.md in OpenRappter.

Headless by default. The person never manages helpers: each moment that needs them (a question a helper asks, or a
helper that finished) reaches them as one card in OpenRappter's own card, one at a time, with its choices and a line
to type to it. A UI is made only when it helps: that one helper's screen, as one still page in the card (where this
OpenRappter shows pages); when a question can't be read, its screen comes with the card. This file opens no window.

Looking always runs. Changing things (start, tell, stop) only comes from the person's own words. A question a helper
asks (trust this folder? run this command?) becomes a card that shows the question and what it is about; only the
person answers it, and the key goes only if the helper is still waiting on that very question. Standard library only.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "setup",
        "check",
        "show",
        "read",
        "start",
        "tell",
        "stop"
      ],
      "type": "string"
    },
    "folder": {
      "description": "For start: the folder it works in, like ~/src/app.",
      "type": "string"
    },
    "kind": {
      "description": "For start: which helper.",
      "enum": [
        "amp",
        "claude",
        "cline",
        "codex",
        "copilot",
        "cursor",
        "devin",
        "droid",
        "gemini",
        "grok",
        "kilo",
        "kimi",
        "kiro",
        "opencode",
        "pi",
        "qwen"
      ],
      "type": "string"
    },
    "who": {
      "description": "For read and tell: the helper's name, like claude-1.",
      "type": "string"
    },
    "words": {
      "description": "For start (optional) and tell: the work, in the person's words.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `herd_agent.py` and embedded as the fenced Python below (sha256 191f55630cef394c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `herd_agent.py` first:

```bash
python3 herd_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 herd_agent.py   # or on stdin
python3 herd_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/herd_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/herd_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/herd_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""herd_agent.py: the herdr digest. Every coding helper on this computer, seen and steered from OpenRappter.

One file. Drop it into a Brainstem (its agents/ folder, then ask it to set up; or ~/.openrappter/controllers/herd/,
then run it once with --setup, after which OpenRappter's controller shelf finds it):
it fetches herdr from scratch, checks it, starts its own server and its watcher, proves itself with its own tests,
and, in a controller folder, lays down the controller shape (controller.json, chain.jsonl, tests.json, proof/).
Everything it makes lives in .herd/ beside this file. Delete this file and herdr is disconnected: its server stops,
its open cards come down, and .herd/ is removed.

herdr (https://herdr.dev, Apache-2.0) runs Claude Code, Codex, Copilot CLI, Gemini CLI and about twenty others, each
in its own terminal, and knows whether each is working, done, idle, or blocked on a question. This one Brainstem
controller carries herdr (a pinned release, fetched once into this folder and checked against its fingerprint, never
patched) and runs it in its own session, apart from any herdr the person runs. OpenRappter itself is not changed:
it reaches this file only through its controller shelf, and deleting this folder disconnects herdr completely (the
watcher notices, stops this controller's herdr, and ends). See CONTROLLERS.md in OpenRappter.

Headless by default. The person never manages helpers: each moment that needs them (a question a helper asks, or a
helper that finished) reaches them as one card in OpenRappter's own card, one at a time, with its choices and a line
to type to it. A UI is made only when it helps: that one helper's screen, as one still page in the card (where this
OpenRappter shows pages); when a question can't be read, its screen comes with the card. This file opens no window.

Looking always runs. Changing things (start, tell, stop) only comes from the person's own words. A question a helper
asks (trust this folder? run this command?) becomes a card that shows the question and what it is about; only the
person answers it, and the key goes only if the helper is still waiting on that very question. Standard library only.
"""
import json
import os
import signal
import subprocess
import sys
import time
import hashlib
import platform as _platform

try:
    from agents.basic_agent import BasicAgent
except Exception:  # comes up alone, with nothing around it
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            pass

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/herd_agent",
    "version": "1.1.0",
    "display_name": "Herd",
    "description": "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini and more), run, watched and steered from OpenRappter. A digest of herdr.",
    "author": "OpenRappter",
    "tags": ["digest", "herdr", "agents", "claude", "codex", "copilot"],
    "category": "core",
    "requires_env": [],
    "example_call": "Start Claude Code in ~/src/app and have it fix the failing test.",
    "digest": {"product": "herdr", "home": "https://herdr.dev", "license": "Apache-2.0", "session": "openrappter"},
}

# The herdr this digest carries. Never patched: move all three together, on purpose, then rerun the tests.
PIN = {
    "version": "0.9.5",
    "assets": {
        "linux-x86_64": "https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-x86_64",
        "linux-aarch64": "https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-aarch64",
        "macos-x86_64": "https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-x86_64",
        "macos-aarch64": "https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64",
        "windows-x86_64": "https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-windows-x86_64.zip",
    },
    "sha256": {
        "linux-x86_64": "14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d",
        "linux-aarch64": "17d7536f2da50859523680ef279dffcac8e4a235f4e46fe8da6c2ec44141897c",
        "macos-x86_64": "5fb0a908ec7f6745e3e245738b06bfad56c46391c391ab3c0955fbead01f1369",
        "macos-aarch64": "fb77c2232a05a8035421382c894392f4174e4e38a18e48af3dd0290157c3a7e2",
        "windows-x86_64": "d2c6c9c971c43a0bfdde8c692a9a1a7a45c3e4807cd01ae45662b4734fac1cbf",
    },
}
SESSION = "openrappter"
CARD_PREFIX = "herd-"
KINDS = {"claude": "Claude Code", "codex": "Codex", "copilot": "Copilot CLI", "gemini": "Gemini CLI", "cursor": "Cursor",
         "opencode": "OpenCode", "amp": "Amp", "grok": "Grok", "devin": "Devin", "qwen": "Qwen Code", "kiro": "Kiro",
         "droid": "Droid", "pi": "Pi", "kimi": "Kimi", "kilo": "Kilo Code", "cline": "Cline"}
PROGRAMS = {"claude": "claude", "codex": "codex", "copilot": "copilot", "gemini": "gemini", "opencode": "opencode",
            "amp": "amp", "grok": "grok", "qwen": "qwen"}

HERE = os.path.dirname(os.path.abspath(__file__))
OWN = os.path.join(HERE, ".herd")          # everything this digest makes: herdr itself, its state, its logs
STATE = os.path.join(OWN, "state")


def alive(pid):
    """Is that process running? Never signals it (on Windows os.kill would end it)."""
    if not pid:
        return False
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = k.GetExitCodeProcess(h, ctypes.byref(code))
        k.CloseHandle(h)
        return bool(ok) and code.value == 259  # STILL_ACTIVE
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError):
        return False


def command_of(pid):
    """The command line a process was started with, to be sure it is ours before touching it."""
    try:
        if os.name == "nt":
            q = "(Get-CimInstance Win32_Process -Filter 'ProcessId=%d').CommandLine" % int(pid)
            out = subprocess.run(["powershell", "-NoProfile", "-Command", q], capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL,
                                 creationflags=0x08000000)
        else:
            out = subprocess.run(["ps", "-p", str(int(pid)), "-o", "command="], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        return out.stdout.strip()
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return ""


def ours(pid, *words):
    return alive(pid) and all(w in command_of(pid) for w in words)


def read_int(path):
    try:
        return int(open(path).read().strip())
    except (OSError, ValueError):
        return None


def sess_dir():
    """What belongs to the herdr session itself (one per computer, whichever copy of this file runs it): its server's
    pid, its nonce, and which file owns it."""
    return os.path.join(needs_dir(), ".herd-" + SESSION)


def sess_read(name):
    try:
        with open(os.path.join(sess_dir(), name), encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return ""


def sess_write(name, text):
    os.makedirs(sess_dir(), exist_ok=True)
    p = os.path.join(sess_dir(), name)
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(p + ".tmp", p)


def nonce():
    """This session's current herdr server: every card and every press names it, so an answer meant for one server
    never presses a key on another (pane ids and question numbers start again with each server)."""
    return sess_read("server.nonce")


def canon(path):
    """One spelling per file: links followed, case folded where the computer ignores case."""
    return os.path.normcase(os.path.realpath(path)) if path else ""


def me():
    return canon(__file__)


def owner_conflict():
    """Another copy of this file, still there, already runs this session: this copy does not steer it."""
    owner = sess_read("owner")
    if owner and canon(owner) != me() and os.path.exists(owner):
        return "Another Herd already runs herdr here (%s). Use that one, or delete it to switch to this one." % owner
    return None


def o(word):
    """One of herdr's own options."""
    return "-" + "-" + word


def openrappter_home():
    return os.environ.get("OPENRAPPTER_HOME") or os.path.join(os.path.expanduser("~"), ".openrappter")


def needs_dir():
    return os.path.join(openrappter_home(), "needs")


def plat():
    s = sys.platform
    osn = "macos" if s == "darwin" else ("windows" if s.startswith("win") else "linux")
    arch = "aarch64" if _platform.machine().lower() in ("arm64", "aarch64") else "x86_64"
    return osn + "-" + arch


def own_bin():
    return os.path.join(OWN, "herdr", PIN["version"], "herdr.exe" if sys.platform.startswith("win") else "herdr")


def carry():
    """Fetch the carried herdr once into this folder, checked against its pinned fingerprint."""
    to = own_bin()
    if os.path.isfile(to):
        return to
    p = plat()
    url, want = PIN["assets"].get(p), PIN["sha256"].get(p)
    if not url:
        raise RuntimeError("herdr isn't made for this computer.")
    d = os.path.dirname(to)
    os.makedirs(d, exist_ok=True)
    part = os.path.join(d, ".download-%d" % os.getpid())
    ok = subprocess.run(["curl", "-fsSL", "-o", part, url], stdin=subprocess.DEVNULL, capture_output=True, timeout=300).returncode == 0
    got = hashlib.sha256(open(part, "rb").read()).hexdigest() if os.path.isfile(part) else ""
    if not ok or got != want:
        try:
            os.remove(part)
        except OSError:
            pass
        raise RuntimeError("I couldn't fetch herdr intact, so I left it alone. Try again later.")
    if url.endswith(".zip"):
        subprocess.run(["tar", "-xf", part, "-C", d], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        os.remove(part)
        for root, _, files in os.walk(d):
            if "herdr.exe" in files and os.path.join(root, "herdr.exe") != to:
                os.replace(os.path.join(root, "herdr.exe"), to)
        if not os.path.isfile(to):
            raise RuntimeError("herdr wasn't in its zip.")
    else:
        os.chmod(part, 0o755)
        os.replace(part, to)
    return to


def herdr(args, timeout=30):
    """One herdr command in this digest's own session: its JSON result, or an error in plain words."""
    b = own_bin()
    if not os.path.isfile(b):
        raise RuntimeError("herdr isn't here yet.")
    try:
        out = subprocess.run([b, o("session"), SESSION] + args, stdin=subprocess.DEVNULL, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError("herdr took too long to answer.")
    for raw in (out.stdout, out.stderr):
        try:
            v = json.loads(raw.decode("utf-8", "replace").strip())
        except ValueError:
            continue
        if "error" in v:
            e = v["error"]
            raise RuntimeError("herdr isn't running." if e.get("code") == "server_not_running" else e.get("message", "herdr said no."))
        return v.get("result", {})
    raise RuntimeError("herdr gave no answer I could read.")


def read_text(who, extra):
    b = own_bin()
    if not os.path.isfile(b):
        return None
    try:
        out = subprocess.run([b, o("session"), SESSION, "agent", "read", who] + extra, stdin=subprocess.DEVNULL, capture_output=True, timeout=30)
    except subprocess.TimeoutExpired:
        return None
    return out.stdout.decode("utf-8", "replace") if out.returncode == 0 else None


def agent_of(a):
    return {"kind": a.get("agent", ""), "name": a.get("name", ""), "status": a.get("agent_status", ""), "cwd": a.get("cwd", ""),
            "pane": a.get("pane_id", ""), "seq": int(a.get("state_change_seq") or 0)}


def listing():
    return [agent_of(a) for a in herdr(["agent", "list"], 10).get("agents", [])]


def get(who):
    return agent_of(herdr(["agent", "get", who], 10).get("agent", {}))


def label(kind):
    return KINDS.get(kind, kind or "A helper")


def short(cwd):
    home = os.path.expanduser("~")
    c = cwd[len("/private"):] if cwd.startswith("/private/") else cwd
    return "~" + c[len(home):] if home and c.startswith(home) else c


def describe(agents):
    if not agents:
        return "No helpers are running with me yet."
    state = {"working": "working", "blocked": "waiting on you", "done": "done", "idle": "ready"}
    each = ["%s in %s is %s%s" % (label(a["kind"]), short(a["cwd"]), state.get(a["status"], "running"), " (%s)" % a["name"] if a["name"] else "") for a in agents]
    waiting = any(a["status"] == "blocked" for a in agents)
    return "; ".join(each) + "." + (" I put a card up for each one waiting on you." if waiting else "")


def parse_dialog(screen):
    """The question at the bottom of a helper's screen, what it is about, and its numbered choices."""
    def clean(line):
        line = line.strip().strip("│┃|").strip()
        while line[:1] in ("❯", ">", "›", "●"):
            line = line[1:].strip()
        return line

    def choice(line):
        n, sep, rest = line.partition(". ")
        return (n, rest.strip()) if sep and len(n) == 1 and n.isdigit() and rest.strip() else None

    lines = [clean(l) for l in (screen or "").splitlines()]
    first = next((i for i, l in enumerate(lines) if choice(l)), None)
    if first is None:
        return None
    choices = []
    for l in lines[first:]:
        c = choice(l)
        if c:
            choices.append(c)
        elif l:
            break
    if len(choices) < 2:
        return None
    q = next((i for i in range(first - 1, -1, -1) if lines[i]), None)
    if q is None:
        return None
    border = lambda l: l[:1] in ("╭", "─", "━")
    top = next((i + 1 for i in range(q - 1, -1, -1) if border(lines[i])), max(0, q - 8))
    about = [l for l in lines[max(top, q - 8):q] if l and not all(ch in "─━╰╯╭╮" for ch in l)]
    return {"question": lines[q], "about": about, "choices": choices}


def card_id(a, n=None):
    return "%s%s-%s-%d" % (CARD_PREFIX, n if n is not None else nonce(), a["pane"].replace(":", "_"), a["seq"])


def program():
    """OpenRappter's own program, as it names itself to the agents it runs (never whatever else shares the name)."""
    p = os.environ.get("OPENRAPPTER_BIN")
    if p and os.path.isfile(p):
        return p
    try:
        with open(os.path.join(openrappter_home(), "program"), encoding="utf-8") as f:
            p = f.read().strip()
    except OSError:
        return None
    return p if os.path.isfile(p) else None


_SHOWS = {}


def can_show():
    """Does this OpenRappter put a page in its card (`--show`)? Asked once per program."""
    p = program()
    if not p:
        return False
    if p not in _SHOWS:
        try:
            out = subprocess.run([p, "--show"], capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
            _SHOWS[p] = "Say which file" in (out.stdout + out.stderr)
        except (OSError, subprocess.TimeoutExpired):
            _SHOWS[p] = False
    return _SHOWS[p]


def screen_page(a, title):
    """The one view made for this moment: that helper's screen, still, as one plain page (no script, no network)."""
    import html
    body = ansi_html(read_text(a["pane"], [o("source"), "visible", o("ansi")]) or "")
    d = os.path.join(STATE, "pages")
    os.makedirs(d, exist_ok=True)
    slug = "".join(ch if ch.isalnum() or ch in " -" else " " for ch in title).split()
    path = os.path.join(d, ("%s %s" % (" ".join(slug)[:60], a["seq"])).strip() + ".html")
    page = ("<!doctype html><html><head><meta charset=\"utf-8\"><title>%s</title><style>body{margin:0;background:#111;color:#eee;"
            "font:14px -apple-system,Segoe UI,sans-serif}h1{font-size:15px;margin:0;padding:12px 14px;background:#1d1d1d}"
            "pre{margin:0;padding:12px 14px;font:12px/1.35 Menlo,Consolas,monospace;white-space:pre;overflow:auto}</style></head>"
            "<body><h1>%s</h1><pre>%s</pre></body></html>") % (html.escape(title), html.escape(title), body)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)
    return path


def show_screen(a, title, fallback=False):
    """Put that helper's screen in OpenRappter's card. Where this OpenRappter has no pages in its card, and the
    person asked to see it, the same page opens in the browser instead."""
    if not can_show():
        if not fallback:
            return False
        import webbrowser
        return webbrowser.open("file://" + screen_page(a, title))
    path = screen_page(a, title)
    try:
        return subprocess.run([program(), "--show", path], capture_output=True, timeout=60, stdin=subprocess.DEVNULL).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def _write_card(card):
    d = needs_dir()
    tmp = os.path.join(d, "." + card["id"] + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(card, f)
    os.replace(tmp, os.path.join(d, card["id"] + ".json"))


def _last_words(screen, n=6):
    """What the helper said after the last thing it was asked: the lines after the last prompt with words in it,
    up to its empty prompt. Footers, rules and status lines are left out."""
    lines = [l.strip() for l in (screen or "").splitlines()]
    asked = [i for i, l in enumerate(lines) if l.startswith("\u276f ") and len(l) > 2]
    tail = lines[asked[-1] + 1:] if asked else lines
    out = []
    for l in tail:
        if l in ("\u276f", ">") or l.startswith("\u2190"):
            break
        if not l or all(ch in "\u2500\u2501\u2502\u256d\u256e\u2570\u256f " for ch in l) or "Session:" in l or l.startswith(("/", "~/")):
            continue
        out.append(l)
    return out[-n:]


def typed_in(before_count, after_screen, probe):
    """Did typing add the words to the screen (not merely: are they somewhere on it)?"""
    return bool(probe) and after_screen.count(probe) > before_count


def offer(agents, read):
    """One card per moment that needs the person, through OpenRappter's own card: a question a helper asks, or a
    helper that finished. No choice is ever recommended and each card has at least two, so none answers itself.
    When the question can't be read, the helper's own screen comes with the card (the UI fallback). Cards for
    moments that passed come down."""
    d = needs_dir()
    os.makedirs(d, exist_ok=True)
    made, open_ids, n = 0, set(), nonce()
    for a in agents:
        if a["status"] not in ("blocked", "done"):
            continue
        cid = card_id(a)
        open_ids.add(cid)
        if os.path.exists(os.path.join(d, cid + ".json")) or os.path.exists(os.path.join(d, "archive", cid + ".json")):
            continue
        tag = lambda verb: "herd:%s:%s:%s:%d" % (verb, n, a["pane"], a["seq"])
        who = "%s in %s" % (label(a["kind"]), short(a["cwd"]))
        screen_opt = {"label": "Show its screen", "action": tag("screen")}
        text = read(a)
        if a["status"] == "blocked":
            dlg = parse_dialog(text)
            if dlg:
                opts = [{"label": w, "action": tag("key") + ":" + k} for k, w in dlg["choices"]]
                card = {"id": cid, "title": "%s asks: %s" % (who, dlg["question"]), "opts": opts + [screen_opt, {"label": "Not now", "action": "herd:no:"}]}
                if dlg["about"]:
                    card["ctx"] = "\n".join(dlg["about"])
                # No typed line here: its choices are the answer. Typed keys in a choice box would pick for the person.
            else:
                # Not a question this file can read: the person sees the helper itself, in the card.
                card = {"id": cid, "title": "%s needs you." % who, "opts": [screen_opt, {"label": "Not now", "action": "herd:no:"}],
                        "ctx": "Show its screen to see what it asks, then type your answer here.", "steer": tag("say")}
                show_screen(a, who + " needs you")
        else:
            card = {"id": cid, "title": "%s finished." % who, "opts": [{"label": "Done", "action": tag("done")}, screen_opt],
                    "steer": tag("tell")}
            last = _last_words(text)
            if last:
                card["ctx"] = "\n".join(last)
        card.update({"source": "openrappter-herd", "created": time.time()})
        _write_card(card)
        made += 1
    for name in os.listdir(d):
        if name.startswith(CARD_PREFIX) and name.endswith(".json") and not name.endswith(".answer.json"):
            cid = name[:-5]
            moment = cid.split("-again")[0]   # a card put back after "Show its screen" belongs to the same moment
            if moment not in open_ids and not os.path.exists(os.path.join(d, cid + ".answer.json")):
                withdraw(cid)
    return made


def withdraw(cid):
    """A card whose moment passed (answered in herdr, the helper moved on, or it ended) comes down."""
    p = os.path.join(needs_dir(), cid + ".answer.json")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump({"id": cid, "label": "Answered elsewhere", "action": None, "answered": time.time(), "by": "herd"}, f)
    os.replace(p + ".tmp", p)


def press(action, words="", card=None, answered=None):
    """The person's answer on a herd card. It acts only for this digest's current herdr, for a card it put up, with
    one of that card's own choices (or its own typed line), and only while that helper is in the very moment shown."""
    if not action.startswith("herd:"):
        return None
    rest = action[len("herd:"):]
    if rest.startswith("no:"):
        return "Okay. It keeps waiting; ask me what my helpers are doing to see it again."
    parts = rest.split(":")
    verb = parts[0]
    if verb not in ("key", "say", "tell", "done", "screen") or len(parts) != (6 if verb == "key" else 5):
        return "That answer isn't one I can press." if verb == "key" else None
    n, pane, seq = parts[1], parts[2] + ":" + parts[3], parts[4]
    key = parts[5] if verb == "key" else ""
    if not seq.isdigit() or (verb == "key" and (len(key) != 1 or not key.isdigit())):
        return "That answer isn't one I can press."
    if not n or n != nonce():
        return "That answer was for a herdr that has since stopped, so I left it alone."
    moment = "%s%s-%s-%s" % (CARD_PREFIX, n, pane.replace(":", "_"), seq)
    if answered and not (answered == moment or answered.startswith(moment + "-again")):
        return "That answer isn't one I asked about, so I left it alone."   # filed under another moment's card
    cid = answered or moment
    if card is None:
        try:
            with open(os.path.join(needs_dir(), cid + ".json"), encoding="utf-8") as f:
                card = json.load(f)
        except (OSError, ValueError):
            card = None
    mine = card and card.get("id") == cid and (action in [x.get("action") for x in card.get("opts", [])] or action == card.get("steer"))
    if not mine:
        return "That answer isn't one I asked about, so I left it alone."
    if verb == "done":
        return "Okay."
    a = get(pane)
    if a["seq"] != int(seq):
        return "%s has moved on since, so I left it alone." % label(a["kind"])
    if verb == "screen":
        shown = show_screen(a, "%s in %s" % (label(a["kind"]), short(a["cwd"])), fallback=True)
        # The press closed the card; the moment still needs the person, so the same card comes back after the screen.
        again = dict(card, id="%s-again%d" % (moment, int(time.time() * 1000)), created=time.time())
        _write_card(again)
        return "It's in the card." if shown else "I couldn't show its screen."
    words = (words or "").strip()[:4000]
    if verb == "key":
        if a["status"] != "blocked":
            return "%s isn't waiting on that question any more, so I left it alone." % label(a["kind"])
        herdr(["agent", "send-keys", pane, key], 10)
        w = hand_over(a)
        return "Answered. %s is on it: %s" % (label(a["kind"]), w) if w else "Answered. %s goes on." % label(a["kind"])
    if not words:
        return "Say what to send it."
    if verb == "say":
        if a["status"] != "blocked":
            return "%s isn't waiting on you any more, so I left it alone." % label(a["kind"])
        if parse_dialog(read_text(pane, [o("source"), "visible"]) or ""):
            return "It's asking with choices now; answer with one of them."   # typed keys would pick for the person
        probe = words[-40:]
        before = (read_text(pane, [o("source"), "visible"]) or "").count(probe)
        herdr(["pane", "send-text", pane, words], 10)
        time.sleep(0.4)
        # Enter only if typing put the words on its screen (one more time than before): in a box of choices, a word
        # like "No" is already there, and Enter would take whatever is highlighted.
        if not typed_in(before, read_text(pane, [o("source"), "visible"]) or "", probe):
            return "I typed it, but it didn't show up as text there, so I didn't press Enter. Show its screen to look."
        herdr(["agent", "send-keys", pane, "enter"], 10)
        return "Sent."
    if a["status"] not in ("idle", "done"):
        return "%s is busy; tell it again when it is done." % label(a["kind"])
    herdr(["agent", "prompt", pane, words], 60)
    return "Told %s. I'll say when it needs you." % label(a["kind"])


def pending_path(name):
    return os.path.join(STATE, "pending", name + ".txt")


def hand_over(a):
    """After the person answered: once the helper is ready, it gets the work they already gave it."""
    p = pending_path(a["name"])
    if not os.path.isfile(p):
        return None
    work = open(p, encoding="utf-8").read()
    end = time.time() + 45
    while True:
        now = get(a["pane"])
        if now["seq"] > a["seq"] and now["status"] in ("idle", "done"):
            break
        if now["seq"] > a["seq"] and now["status"] == "blocked":
            return None
        if time.time() > end:
            return None
        time.sleep(0.5)
    herdr(["agent", "prompt", a["pane"], work], 60)
    os.remove(p)
    return work


def server_up():
    try:
        herdr(["agent", "list"], 10)
        return True
    except RuntimeError:
        return False


def up():
    """This digest's own herdr server, started if needed. It never starts or stops a herdr the person runs."""
    conflict = owner_conflict()
    if conflict:
        raise RuntimeError(conflict)
    if server_up():
        # Running already (this copy's, a removed copy's, or an older version's): this copy owns it from now on.
        sess_write("owner", me())
        if not nonce():
            sess_write("server.nonce", hashlib.sha256(os.urandom(16)).hexdigest()[:12])
        watch()
        return
    b = carry()
    os.makedirs(os.path.join(STATE, "logs"), exist_ok=True)
    log = open(os.path.join(STATE, "logs", "server.log"), "ab")
    kw = {"start_new_session": True} if os.name != "nt" else {"creationflags": 0x08000000 | 0x00000200}
    p = subprocess.Popen([b, o("session"), SESSION, "server"], stdin=subprocess.DEVNULL, stdout=log, stderr=log, **kw)
    sess_write("server.pid", str(p.pid))
    sess_write("server.nonce", hashlib.sha256(os.urandom(16)).hexdigest()[:12])
    sess_write("owner", me())
    for _ in range(40):
        time.sleep(0.25)
        if server_up():
            watch()
            return
    raise RuntimeError("herdr didn't come up. Its log is in .herd/state/logs beside this file.")


def watch_pid_path():
    # One watcher per session for the whole computer, not per copy of this file.
    return os.path.join(needs_dir(), ".herd-%s-watch.pid" % SESSION)


def watching():
    # Only a watcher of this very file counts; a watcher of a removed copy ends by itself.
    return ours(read_int(watch_pid_path()), os.path.realpath(__file__), "--watch")


def watch():
    """The watcher: cards while this folder is here; when it is deleted, it stops this digest's herdr and ends."""
    if watching():
        return
    os.makedirs(STATE, exist_ok=True)
    kw = {"start_new_session": True} if os.name != "nt" else {"creationflags": 0x08000000 | 0x00000200}
    p = subprocess.Popen([sys.executable, os.path.realpath(__file__), "--watch"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kw)
    os.makedirs(needs_dir(), exist_ok=True)
    with open(watch_pid_path(), "w") as f:
        f.write(str(p.pid))


def disconnect(server_pid):
    """Nothing is left behind: this digest's herdr stops, and every card it put up and nobody answered comes down.
    The server is signalled only if that process is still this digest's herdr (a pid can be reused)."""
    if server_pid and ours(server_pid, "herdr", SESSION, "server"):
        try:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(server_pid)], capture_output=True, timeout=20)
            else:
                os.kill(server_pid, signal.SIGTERM)
        except (OSError, subprocess.TimeoutExpired):
            pass
    d = needs_dir()
    for n in (os.listdir(d) if os.path.isdir(d) else []):
        if n.startswith(CARD_PREFIX) and n.endswith(".json") and not n.endswith(".answer.json") and not os.path.exists(os.path.join(d, n[:-5] + ".answer.json")):
            withdraw(n[:-5])
    if not os.path.exists(os.path.abspath(__file__)):
        import shutil
        time.sleep(1)
        shutil.rmtree(OWN, ignore_errors=True)  # the herdr it fetched goes too
        register("removed")


def claim(answer_name):
    """Take one answer for good, once, across watchers and restarts. Only the taker acts on it."""
    d = os.path.join(needs_dir(), ".herd-claims")
    os.makedirs(d, exist_ok=True)
    try:
        os.close(os.open(os.path.join(d, answer_name), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True
    except FileExistsError:
        return False


def _watch_loop():
    me = canon(__file__)
    server_pid = None
    while True:
        # The newest server this digest started; kept in memory, so it is known after the folder is gone.
        server_pid = read_int(os.path.join(sess_dir(), "server.pid")) or server_pid
        if not os.path.exists(me) or canon(sess_read("owner")) not in ("", me):
            # The controller was removed (or another copy took the session over): this watcher ends. Only the owner
            # being removed disconnects herdr.
            if not os.path.exists(me) and canon(sess_read("owner")) in ("", me):
                disconnect(server_pid)
                try:
                    os.remove(os.path.join(sess_dir(), "owner"))
                except OSError:
                    pass
            return
        try:
            agents = listing()
            offer(agents, lambda a: read_text(a["pane"], [o("source"), "visible"]))
            d = needs_dir()
            for n in sorted(os.listdir(d)):
                if not (n.startswith(CARD_PREFIX) and n.endswith(".answer.json")):
                    continue
                try:
                    with open(os.path.join(d, n), encoding="utf-8") as f:
                        ans = json.load(f)
                except (OSError, ValueError):
                    continue
                # Only the person's own press (never a default, never one this file wrote), taken once for good.
                act = ans.get("action") or ""
                if ans.get("by") is None and act.startswith("herd:") and not act.startswith("herd:no:") and claim(n):
                    # A typed line comes back as the answer's label, with the card's steer as its action.
                    press(act, words=ans.get("label", ""), answered=ans.get("id"))
        except Exception:
            pass
        time.sleep(3)


def start(kind, folder, work=""):
    if kind not in KINDS:
        return False, "Say which helper: " + ", ".join(KINDS) + "."
    d = os.path.realpath(os.path.expanduser(folder or ""))
    if not folder or not os.path.isdir(d):
        return False, "%s isn't a folder here." % (folder or "That")
    prog = PROGRAMS.get(kind)
    if prog and not shutil_which(prog):
        return False, "%s isn't on this computer yet, so I can't start it." % label(kind)
    up()
    live = {a["name"] for a in listing()}
    n = 1
    while "%s-%d" % (kind, n) in live:
        n += 1
    name = "%s-%d" % (kind, n)
    ws = herdr(["workspace", "create", o("cwd"), d, o("label"), name, o("no-focus")], 20)
    pane = ws["root_pane"]["pane_id"]
    try:
        herdr(["agent", "start", name, o("kind"), kind, o("pane"), pane], 60)
    except RuntimeError as e:
        if "blocked" in str(e):
            if work:
                os.makedirs(os.path.dirname(pending_path(name)), exist_ok=True)
                open(pending_path(name), "w", encoding="utf-8").write(work)
            offer(listing(), lambda a: read_text(a["pane"], [o("source"), "visible"]))
            return True, "%s started as %s and asks you something first; I put up a card.%s" % (label(kind), name, " Once you answer it, I give it the work." if work else "")
        try:
            herdr(["workspace", "close", ws["workspace"]["workspace_id"]], 10)
        except RuntimeError:
            pass
        return False, "%s didn't start: %s" % (label(kind), e)
    if work:
        herdr(["agent", "prompt", name, work], 60)
        return True, "%s started as %s in %s and is on it." % (label(kind), name, short(d))
    return True, "%s started as %s in %s." % (label(kind), name, short(d))


def shutil_which(prog):
    import shutil
    extra = [os.path.join(os.path.expanduser("~"), p) for p in (".local/bin", ".npm-global/bin", "bin")] + ["/opt/homebrew/bin", "/usr/local/bin"]
    return shutil.which(prog) or shutil.which(prog, path=os.pathsep.join(extra))


# ---- The helper's own screen, as HTML (for the one view made for a moment) ----

SGR = {30: "#3b3b3b", 31: "#c0392b", 32: "#2e9e44", 33: "#b8860b", 34: "#2f6fd6", 35: "#9b3fb5", 36: "#178a99", 37: "#8a8a8a",
       90: "#6b6b6b", 91: "#e5534b", 92: "#3fb950", 93: "#d4a72c", 94: "#539bf5", 95: "#c678dd", 96: "#39c5cf", 97: "#d0d0d0"}


def ansi_html(text):
    """A terminal screen's colours as HTML; anything else a terminal might send is dropped."""
    import html
    import re
    out, open_span = [], False
    for part in re.split(r"(\x1b\[[0-9;]*[A-Za-z])", text or ""):
        if not part.startswith("\x1b["):
            out.append(html.escape(re.sub(r"\x1b\][^\x07]*\x07|\x1b.", "", part)))
            continue
        if not part.endswith("m"):
            continue
        codes = [int(c) for c in part[2:-1].split(";") if c.isdigit()] or [0]
        style, i = [], 0
        while i < len(codes):
            c = codes[i]
            if c in SGR:
                style.append("color:" + SGR[c])
            elif c == 1:
                style.append("font-weight:bold")
            elif c == 7:
                style.append("background:#d0d0d0;color:#111")
            elif c in (38, 48) and i + 2 < len(codes) and codes[i + 1] == 5:
                n = codes[i + 2]
                hexv = SGR.get(30 + n if n < 8 else 82 + n) if n < 16 else None
                if hexv:
                    style.append(("color:" if c == 38 else "background:") + hexv)
                i += 2
            elif c in (38, 48) and i + 4 < len(codes) and codes[i + 1] == 2:
                style.append(("color:" if c == 38 else "background:") + "rgb(%d,%d,%d)" % tuple(codes[i + 2:i + 5]))
                i += 4
            i += 1
        if open_span:
            out.append("</span>")
            open_span = False
        if style:
            out.append('<span style="%s">' % ";".join(style))
            open_span = True
    if open_span:
        out.append("</span>")
    return "".join(out)


# ---- Its own tests: the frame carries them (The Brainstem Controller Pattern, part 5). No herdr is started. ----

SAMPLE_COPILOT = (
    ' [Current]  Sessions   Issues   Pull requests   Gists\n'
    '\n'
    '\u256d\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256e\n'
    '\u2502                                                                                                                   \u2502\n'
    '\u2502  \u256d\u2500\u256e\u256d\u2500\u256e                             \u2502  Getting started                                                            \u2502\n'
    '\u2502  \u2570\u2500\u256f\u2570\u2500\u256f  Copilot v1.0.124 uses AI.  \u2502  Use the tabs above to explore your sessions and pull requests              \u2502\n'
    '\u2502  \u2588 \u2598\u259d \u2588  Check for mistakes.        \u2502  /model \u2014 Switch models across providers, or use Copilot Fusion             \u2502\n'
    '\u2502   \u2594\u2594\u2594\u2594                              \u2502                                                                             \u2502\n'
    '\u2502                                                                                                                   \u2502\n'
    '\u2570\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256f\n'
    '\n'
    ' \u25cf An administrator-managed setting replaced model "claude-sonnet-5.5" with "gpt-6.1-sol" for this session. Contact\n'
    '   your administrator if this is unexpected.\n'
    '\n'
    '\n'
    '\n'
    '\n'
    '\n'
    '\n'
    '\u256d\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256e\n'
    '\u2502 Confirm folder trust                                                                                                \u2502\n'
    '\u2502 \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 \u2502\n'
    '\u2502 \u256d\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256e \u2502\n'
    '\u2502 \u2502 /tmp/app                                                                                                        \u2502 \u2502\n'
    '\u2502 \u2570\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256f \u2502\n'
    '\u2502                                                                                                                     \u2502\n'
    '\u2502 Copilot can read files in this folder and, with your permission, edit them or run code and shell commands. It will  \u2502\n'
    '\u2502 remember your permissions for the rest of this session.                                                             \u2502\n'
    '\u2502                                                                                                                     \u2502\n'
    '\u2502 Git commands run in this folder may use configuration from the enclosing repository and execute programs configured \u2502\n'
    '\u2502 by that repository.                                                                                                 \u2502\n'
    '\u2502                                                                                                                     \u2502\n'
    '\u2502 Do you trust the files in this folder?                                                                              \u2502\n'
    '\u2502                                                                                                                     \u2502\n'
    '\u2502 \u276f 1. Yes                                                                                                            \u2502\n'
    '\u2502   2. Yes, and remember this folder for future sessions                                                              \u2502\n'
    '\u2502   3. No (Esc)                                                                                                       \u2502\n'
    '\u2502                                                                                                                     \u2502\n'
    '\u2502 \u2191/\u2193 to navigate \xb7 enter to select \xb7 esc to cancel                                                                   \u2502\n'
    '\u2570\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u256f\n'
)
SAMPLE_CLAUDE = ("\u256d\u2500\u2500\u2500\u2500\u256e\n\u2502 Bash command \u2502\n\u2502   rm -rf build && make test \u2502\n"
                 "\u2502   Clean and rerun the tests \u2502\n\u2502 \u2502\n\u2502 Do you want to proceed? \u2502\n"
                 "\u2502 \u276f 1. Yes \u2502\n\u2502   2. Yes, and don't ask again for make \u2502\n"
                 "\u2502   3. No, and tell Claude what to do (esc) \u2502\n\u2570\u2500\u2500\u2500\u2500\u256f\n")


def self_check():
    """Every test this controller must pass. Returns (passed, total, lines)."""
    import re
    import shutil
    import tempfile
    global STATE
    saved = (os.environ.get("OPENRAPPTER_HOME"), STATE)
    home = tempfile.mkdtemp(prefix="herd-check-")
    os.environ["OPENRAPPTER_HOME"] = home
    STATE = os.path.join(home, "state")
    os.makedirs(STATE)
    sess_write("server.nonce", "n1")
    plain = lambda t: not any(w in ("AI", "AIs") for w in re.split(r"[^A-Za-z0-9]+", t))
    agent = lambda st, seq, kind="claude", pane="w1:p1": {"kind": kind, "name": kind + "-1", "status": st, "cwd": "/tmp/app", "pane": pane, "seq": seq}

    def card(cid):
        with open(os.path.join(home, "needs", cid + ".json"), encoding="utf-8") as f:
            return json.load(f)

    checks = []

    def reads_a_real_question():
        d = parse_dialog(SAMPLE_COPILOT)
        assert d["question"] == "Do you trust the files in this folder?", d["question"]
        assert [k for k, _ in d["choices"]] == ["1", "2", "3"]
        assert any("run code and shell commands" in l for l in d["about"]), d["about"]
        c = parse_dialog(SAMPLE_CLAUDE)
        assert c["question"] == "Do you want to proceed?" and any("rm -rf build" in l for l in c["about"]), c
        assert parse_dialog("\u276f write a test\n  thinking") is None

    def one_card_never_answers_itself():
        assert offer([agent("blocked", 7)], lambda a: SAMPLE_CLAUDE) == 1
        assert "steer" not in card("herd-n1-w1_p1-7"), "choices are the answer: no typed line that could pick for the person"
        assert offer([agent("blocked", 7)], lambda a: SAMPLE_CLAUDE) == 0
        c = card("herd-n1-w1_p1-7")
        assert c["title"].startswith("Claude Code in /tmp/app asks: Do you want to proceed?"), c["title"]
        assert "rm -rf build" in c.get("ctx", "") and c["opts"][-1]["label"] == "Not now"
        assert len(c["opts"]) >= 2 and all("rec" not in o for o in c["opts"]), "nothing recommended"
        assert c["opts"][0]["action"] == "herd:key:n1:w1:p1:7:1"

    def a_question_answered_elsewhere_comes_down():
        offer([agent("working", 8)], lambda a: None)
        with open(os.path.join(home, "needs", "herd-n1-w1_p1-7.answer.json"), encoding="utf-8") as f:
            assert json.load(f)["by"] == "herd", "never counted as the person's press"

    def presses_only_what_was_asked_on_this_server():
        offer([agent("blocked", 7)], lambda a: SAMPLE_CLAUDE)
        assert "isn't one I can press" in press("herd:key:n1:w1:p1:7:y")
        assert "isn't one I asked about" in press("herd:key:n1:w1:p1:7:9")
        assert "isn't one I asked about" in press("herd:key:n1:w2:p1:7:1")
        sess_write("server.nonce", "n2")
        assert "since stopped" in press("herd:key:n1:w1:p1:7:1")
        assert "keeps waiting" in press("herd:no:") and press("estate:no:") is None

    def takes_each_answer_once():
        assert claim("herd-n1-w1_p1-7.answer.json") and not claim("herd-n1-w1_p1-7.answer.json")

    def leaves_no_card_behind():
        offer([agent("blocked", 2, "codex", "w3:p1")], lambda a: SAMPLE_CLAUDE)
        disconnect(None)
        assert os.path.exists(os.path.join(home, "needs", "herd-n2-w3_p1-2.answer.json"))

    def plain_words():
        said = describe([agent("working", 1), agent("blocked", 3, "copilot", "w2:p1")])
        assert "Claude Code in /tmp/app is working" in said and "Copilot CLI in /tmp/app is waiting on you" in said, said
        assert plain(said) and plain(describe([])) and plain(HerdAgent().metadata["description"])

    def pinned_everywhere_and_kept_beside_this_file():
        for p in ("macos-aarch64", "macos-x86_64", "windows-x86_64", "linux-x86_64"):
            assert PIN["assets"][p].startswith("https://github.com/herdrdev/herdr/releases/download/v" + PIN["version"]), p
            assert len(PIN["sha256"][p]) == 64, p
        assert plat() in PIN["assets"] and own_bin().startswith(OWN)

    def one_copy_owns_the_session():
        other = os.path.join(home, "other_herd_agent.py")
        with open(other, "w") as f:
            f.write("# another copy")
        sess_write("owner", other)
        assert "Another Herd already runs herdr here" in (owner_conflict() or "")
        assert "Another Herd" in json.loads(HerdAgent().perform(action="start", kind="copilot", folder="/tmp"))["words"]
        os.remove(other)
        assert owner_conflict() is None, "a removed owner is taken over"
        link = os.path.join(home, "link_to_me")
        try:
            os.symlink(os.path.dirname(os.path.abspath(__file__)), link)
            sess_write("owner", os.path.join(link, os.path.basename(__file__)))
            assert owner_conflict() is None, "the same file by another path is still this copy"
        except (OSError, NotImplementedError):
            pass  # no symlinks here (some Windows accounts)
        os.remove(os.path.join(sess_dir(), "owner"))

    def every_moment_is_one_card_and_a_ui_only_when_it_helps():
        cards = lambda: {f[:-5]: card(f[:-5]) for f in os.listdir(os.path.join(home, "needs")) if f.startswith("herd-n2-") and f.endswith(".json") and not f.endswith(".answer.json")}
        offer([agent("done", 9, "codex", "w5:p1"), agent("blocked", 6, "copilot", "w6:p1")],
              lambda a: ("\u276f Fix the failing test\nFixed the test.\nAll 12 pass.\n /private/tmp/app    Session: 2.6 AIC used\n"
                         "\u2500\u2500\u2500\n\u276f\n\u2190 open sidebar") if a["status"] == "done" else "Press any key to continue")
        c = cards()
        fin, odd = c["herd-n2-w5_p1-9"], c["herd-n2-w6_p1-6"]
        assert fin["title"] == "Codex in /tmp/app finished." and fin["ctx"] == "Fixed the test.\nAll 12 pass.", fin
        assert [x["label"] for x in fin["opts"]] == ["Done", "Show its screen"] and fin["steer"] == "herd:tell:n2:w5:p1:9"
        assert odd["title"] == "Copilot CLI in /tmp/app needs you." and odd["steer"] == "herd:say:n2:w6:p1:6", odd
        assert all(o["action"].startswith("herd:") for x in (fin, odd) for o in x["opts"]), "every press comes back to this file"
        for x in (fin, odd):
            assert len(x["opts"]) >= 2 and all("rec" not in y for y in x["opts"]), "never answers itself"
        try:
            press("herd:tell:n2:w5:p1:9", "now the docs")
            raise AssertionError("a valid line goes on to herdr")
        except RuntimeError as e:
            assert "herdr" in str(e), e  # passed every check and reached herdr (not running here)
        assert "isn't one I asked about" in press("herd:tell:n2:w5:p1:8", "x")
        assert "isn't one I asked about" in press("herd:say:n2:w5:p1:9", "x"), "a typed line only through that card's own line"
        assert "since stopped" in press("herd:tell:n1:w5:p1:9", "x")
        box = "Do you want to proceed?\n\u276f 1. Yes\n  3. No (Esc)"
        assert not typed_in(box.count("No"), box, "No"), "a word already on a box of choices is not typed text"
        assert typed_in(0, "Commit message: fix the build", "fix the build")
        assert press("herd:done:n2:w5:p1:9") == "Okay."
        again = dict(fin, id="herd-n2-w5_p1-9-again1")
        with open(os.path.join(home, "needs", again["id"] + ".json"), "w") as f:
            json.dump(again, f)
        assert press("herd:done:n2:w5:p1:9", answered=again["id"]) == "Okay.", "a card put back answers for the same moment"
        assert "isn't one I asked about" in press("herd:done:n2:w5:p1:9", answered="herd-n2-w9_p9-1"), "never another moment's card"
        page = open(screen_page(agent("done", 9, "codex", "w5:p1"), "Codex <b>"), encoding="utf-8").read()
        assert "<script" not in page and "Codex &lt;b&gt;" in page, "one still page: no script, nothing unescaped"
        h = ansi_html("\x1b[31mred\x1b[0m <b> \x1b]0;title\x07ok")
        assert '<span style="color:#c0392b">red</span>' in h and "&lt;b&gt;" in h and "title" not in h, h

    def start_says_plainly_what_is_missing():
        assert "Say which helper" in start("notreal", "/tmp")[1]
        assert "isn't a folder here" in start("claude", "/no/such/folder")[1]

    try:
        for fn in (reads_a_real_question, one_card_never_answers_itself, a_question_answered_elsewhere_comes_down,
                   presses_only_what_was_asked_on_this_server, takes_each_answer_once, leaves_no_card_behind, plain_words,
                   pinned_everywhere_and_kept_beside_this_file, one_copy_owns_the_session, every_moment_is_one_card_and_a_ui_only_when_it_helps,
                   start_says_plainly_what_is_missing):
            try:
                fn()
                checks.append((True, fn.__name__.replace("_", " ")))
            except Exception as e:  # a failing check is a record, not a crash
                checks.append((False, "%s: %r" % (fn.__name__.replace("_", " "), e)))
    finally:
        if saved[0] is None:
            os.environ.pop("OPENRAPPTER_HOME", None)
        else:
            os.environ["OPENRAPPTER_HOME"] = saved[0]
        STATE = saved[1]
        shutil.rmtree(home, ignore_errors=True)
    passed = sum(1 for ok, _ in checks if ok)
    return passed, len(checks), ["%s %s" % ("PASS" if ok else "FAIL", n) for ok, n in checks]


def controller_shape():
    """In a controller folder (~/.openrappter/controllers/herd/), lay down what the controller shelf looks for.
    In a plain Brainstem agents/ folder nothing extra is written: the Brainstem loads this file as it is."""
    if os.path.basename(HERE) != "herd":
        return False
    import datetime
    now = datetime.datetime.now().isoformat(timespec="seconds")
    m = __manifest__

    def w(name, text, keep=False):
        p = os.path.join(HERE, name)
        if keep and os.path.exists(p):
            return
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    w("controller.json", json.dumps({"name": "herd", "line": m["description"], "status": "staging", "public": True, "digest": m["digest"], "version": m["version"]}, indent=1), keep=True)
    w("chain.jsonl", json.dumps({"kind": "born", "at": now, "name": "herd", "line": m["description"], "version": m["version"]}) + "\n", keep=True)
    w("tests.json", json.dumps([{"ask": {"action": "check"}, "expect": {"ok": True}}, {"ask": {"action": "show"}, "expect": {"ok": True}}], indent=1))
    w("index.html", "<!doctype html><meta charset=utf-8><title>Herd</title><h1>Herd</h1><p>%s</p><p>A digest of herdr. Delete herd_agent.py to disconnect it.</p>" % m["description"], keep=True)
    return True


def register(status):
    """The controllers registry beside this folder: herd is listed while it is set up, marked removed when it goes
    (a name once used never changes meaning)."""
    reg = os.path.join(os.path.dirname(HERE), "registry.json")
    if os.path.basename(HERE) != "herd" or not os.path.isfile(reg):
        return
    try:
        with open(reg, encoding="utf-8") as f:
            r = json.load(f)
        r.setdefault("controllers", {})["herd"] = {"alias_of": None, "line": __manifest__["description"], "public": True, "status": status}
        with open(reg + ".tmp", "w", encoding="utf-8") as f:
            json.dump(r, f, indent=1, sort_keys=True)
        os.replace(reg + ".tmp", reg)
    except (OSError, ValueError):
        pass


def setup():
    """herdr from scratch: prove this file, fetch and check herdr, start its server and watcher, take the shape."""
    passed, total, lines = self_check()
    if passed != total:
        return False, "My own checks failed (%d of %d), so I set nothing up:\n%s" % (passed, total, "\n".join(l for l in lines if l.startswith("FAIL")))
    if controller_shape():
        os.makedirs(os.path.join(HERE, "proof"), exist_ok=True)
        with open(os.path.join(HERE, "proof", "checks.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        register("staging")
    up()
    return True, "herdr %s is set up and running on its own (passed %d of %d checks). Ask me what your helpers are doing, or to start one in a folder." % (PIN["version"], passed, total)


class HerdAgent(BasicAgent):
    def __init__(self):
        self.name = "Herd"
        self.metadata = {
            "name": self.name,
            "description": (
                "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini CLI and more), run and "
                "watched for the person. action=setup sets up herdr from scratch (fetch, check, start) and proves this "
                "controller; action=check runs its own tests. action=show says what each is doing (working, done, ready, or waiting on the "
                "person) and puts up a card for each question one is waiting on. action=read gives what one last said "
                "(who=its name). action=start starts one (kind) in a folder, with its first work (words) if the person "
                "gave some. action=tell gives a running one more work in the person's words. action=stop stops this "
                "controller's own herdr. Never answer a helper's question (trust, approve, run a command) yourself: the "
                "person answers it on the card. Use start, tell and stop only for what the person asked in their own words."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["setup", "check", "show", "read", "start", "tell", "stop"]},
                    "who": {"type": "string", "description": "For read and tell: the helper's name, like claude-1."},
                    "kind": {"type": "string", "enum": sorted(KINDS), "description": "For start: which helper."},
                    "folder": {"type": "string", "description": "For start: the folder it works in, like ~/src/app."},
                    "words": {"type": "string", "description": "For start (optional) and tell: the work, in the person's words."},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, action="show", who="", kind="", folder="", words="", **kwargs):
        try:
            conflict = owner_conflict() if action not in ("check",) else None
            if conflict:
                return json.dumps({"ok": False, "words": conflict})
            if action == "setup":
                ok, said = setup()
            elif action == "check":
                passed, total, lines = self_check()
                ok, said = passed == total, "Passed %d of %d checks.\n%s" % (passed, total, "\n".join(lines))
            elif action == "show":
                if not server_up():
                    ok, said = True, "No helpers are running with me yet. Ask me to start one (Claude Code, Codex, Copilot CLI, Gemini CLI...) in a folder."
                else:
                    watch()
                    agents = listing()
                    offer(agents, lambda a: read_text(a["pane"], [o("source"), "visible"]))
                    ok, said = True, describe(agents)
            elif action == "read":
                t = read_text(who, [o("lines"), "40"]) if who else None
                ok, said = (True, t.rstrip()) if t else (False, "Say which helper." if not who else "I couldn't read %s." % who)
            elif action == "start":
                ok, said = start(kind, folder, words.strip())
            elif action == "tell":
                if not who or not words.strip():
                    ok, said = False, "Say which helper and what to tell it."
                else:
                    try:
                        herdr(["agent", "prompt", who, words], 60)
                        ok, said = True, "Told %s. I'll say when it needs you." % who
                    except RuntimeError as e:
                        ok, said = False, ("%s is waiting on a question first; answer its card, then tell it again." % who) if "blocked" in str(e) else str(e)
            elif action == "stop":
                try:
                    herdr(["server", "stop"], 20)
                except RuntimeError:
                    pass
                ok, said = True, "Stopped my herdr. Your own herdr, if you run one, is untouched."
            else:
                ok, said = False, "I don't know how to do that."
        except RuntimeError as e:
            ok, said = False, str(e)
        return json.dumps({"ok": ok, "words": said})


if __name__ == "__main__":
    if "--watch" in sys.argv:
        _watch_loop()
    elif "--setup" in sys.argv:
        ok, said = setup()
        print(said)
        sys.exit(0 if ok else 1)
    elif "--check" in sys.argv:
        p, n, ls = self_check()
        print("\n".join(ls))
        sys.exit(0 if p == n else 1)
    else:
        print(HerdAgent().perform(action="show"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
