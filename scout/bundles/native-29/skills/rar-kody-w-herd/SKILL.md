---
name: "rar-kody-w-herd"
description: "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini and more), run, watched and steered from OpenRappter. A digest of herdr."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/herd_agent", "rar_sha256": "191f55630cef394ccfbb51b08e4403a20f246a4e7ec39d203602d3a4583556e8", "source_kind": "rar-agent", "source_commit": "52fcea9e5c9345a1f8d00dab61fd7a4991988e4a", "version": "1.1.0", "author": "OpenRappter", "tags": ["digest", "herdr", "agents", "claude", "codex", "copilot"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/herd_agent`. The original RAPP
agent is preserved byte-for-byte in `herd_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
