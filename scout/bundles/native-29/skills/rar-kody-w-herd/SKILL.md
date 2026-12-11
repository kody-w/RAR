---
name: "rar-kody-w-herd"
description: "Every coding helper on this computer (Claude Code, Codex, Copilot CLI, Gemini and more), run, watched and steered from OpenRappter. A digest of herdr."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/herd_agent", "rar_sha256": "5299a8423abb934e9b1675cb83cb8a6eacbd92a1e0049dcc8bf865d84b9d641d", "source_kind": "rar-agent", "source_commit": "151e7ad566d9780bdaab7c89d998c4d0f064db49", "author": "OpenRappter", "tags": ["digest", "herdr", "agents", "claude", "codex", "copilot"]}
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

Looking always runs. Changing things (start, tell, stop) only comes from the person's own words. A question a helper
asks (trust this folder? run this command?) becomes a card that shows the question and what it is about; only the
person answers it, and the key goes only if the helper is still waiting on that very question. Standard library only.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `herd_agent.py` and embedded as the fenced Python below (sha256 5299a8423abb934e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `herd_agent.py` first:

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
    "version": "1.0.0",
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


def offer(agents, read):
    """A card for each helper waiting on a question not shown yet; cards for questions gone meanwhile come down."""
    d = needs_dir()
    os.makedirs(d, exist_ok=True)
    made = 0
    open_ids = set()
    for a in agents:
        if a["status"] != "blocked":
            continue
        cid = card_id(a)
        open_ids.add(cid)
        if os.path.exists(os.path.join(d, cid + ".json")) or os.path.exists(os.path.join(d, "archive", cid + ".json")):
            continue
        dlg = parse_dialog(read(a))
        if not dlg:
            continue
        opts = [{"label": w, "action": "herd:key:%s:%s:%d:%s" % (nonce(), a["pane"], a["seq"], k)} for k, w in dlg["choices"]]
        opts.append({"label": "Not now", "action": "herd:no:"})
        card = {"id": cid, "title": "%s in %s asks: %s" % (label(a["kind"]), short(a["cwd"]), dlg["question"]), "opts": opts,
                "source": "openrappter-herd", "created": time.time()}
        if dlg["about"]:
            card["ctx"] = "\n".join(dlg["about"])
        tmp = os.path.join(d, "." + cid + ".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(card, f)
        os.replace(tmp, os.path.join(d, cid + ".json"))
        made += 1
    for n in os.listdir(d):
        if n.startswith(CARD_PREFIX) and n.endswith(".json") and not n.endswith(".answer.json"):
            cid = n[:-5]
            if cid not in open_ids and not os.path.exists(os.path.join(d, cid + ".answer.json")):
                withdraw(cid)
    return made


def withdraw(cid):
    """A card whose question is gone (answered in herdr, or its helper ended) comes down."""
    p = os.path.join(needs_dir(), cid + ".answer.json")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump({"id": cid, "label": "Answered elsewhere", "action": None, "answered": time.time(), "by": "herd"}, f)
    os.replace(p + ".tmp", p)


def press(action, card=None):
    """A person's press on a herd card. The key goes only for this digest's current herdr, for a card it put up, for
    one of that card's own choices, and only if that helper still waits on the very question shown."""
    if not action.startswith("herd:"):
        return None
    rest = action[len("herd:"):]
    if rest.startswith("no:"):
        return "Okay. It keeps waiting; ask me what my helpers are doing to see it again."
    if not rest.startswith("key:"):
        return None
    parts = rest[len("key:"):].split(":")
    if len(parts) != 5:
        return "That answer isn't one I can press."
    n, pane, seq, key = parts[0], parts[1] + ":" + parts[2], parts[3], parts[4]
    if len(key) != 1 or not key.isdigit() or not seq.isdigit():
        return "That answer isn't one I can press."
    if not n or n != nonce():
        return "That answer was for a herdr that has since stopped, so I left it alone."
    cid = "%s%s-%s-%s" % (CARD_PREFIX, n, pane.replace(":", "_"), seq)
    if card is None:
        try:
            with open(os.path.join(needs_dir(), cid + ".json"), encoding="utf-8") as f:
                card = json.load(f)
        except (OSError, ValueError):
            card = None
    if not card or card.get("id") != cid or action not in [x.get("action") for x in card.get("opts", [])]:
        return "That answer isn't one I asked about, so I left it alone."
    a = get(pane)
    if a["status"] != "blocked" or a["seq"] != int(seq):
        return "%s isn't waiting on that question any more, so I left it alone." % label(a["kind"])
    herdr(["agent", "send-keys", pane, key], 10)
    w = hand_over(a)
    return "Answered. %s is on it: %s" % (label(a["kind"]), w) if w else "Answered. %s goes on." % label(a["kind"])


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
            offer(listing(), lambda a: read_text(a["pane"], [o("source"), "visible"]))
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
                if ans.get("by") is None and (ans.get("action") or "").startswith("herd:key:") and claim(n):
                    press(ans["action"])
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

    def start_says_plainly_what_is_missing():
        assert "Say which helper" in start("notreal", "/tmp")[1]
        assert "isn't a folder here" in start("claude", "/no/such/folder")[1]

    try:
        for fn in (reads_a_real_question, one_card_never_answers_itself, a_question_answered_elsewhere_comes_down,
                   presses_only_what_was_asked_on_this_server, takes_each_answer_once, leaves_no_card_behind, plain_words,
                   pinned_everywhere_and_kept_beside_this_file, one_copy_owns_the_session, start_says_plainly_what_is_missing):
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
