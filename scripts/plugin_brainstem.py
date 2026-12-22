#!/usr/bin/env python3
"""The grail Brainstem inside a chat, with the chat's own AI as its model.

The kernel is the grail's, unchanged: fetched from a pinned commit, checked by sha256, never edited. Its own code reads the
soul, collects each agent's context, loads every agents/*_agent.py (fresh each time, quarantining what is malformed) and runs
the calls. What differs is the model: the AI in the chat reads what the kernel would have sent and calls the agents itself,
so there is no sign-in, no port and no server to host. Any agent or pack in RAR is hot-loaded the grail's way: its file, as
RAR lists it, goes into agents/ and is there from then on.

It lives in ~/.rapp/plugins/brainstem/ (RAPP_PLUGIN_HOME moves it). A Brainstem in ~/.brainstem is not read or changed
unless the person asks for its memories, or to give it these.
Where only github.com can be reached (the sandbox of a Claude chat, on a phone too), files come over git, with the same checks.

There is one Brainstem, and its memory is segmented by chat with the grail's own user_guid: each chat has a GUID, the memory
agents get it unless told another, and what they keep is in memory/<guid>/. What every chat should know goes in the global
memory, which is the grail's shared one. The AI classifies each memory as it calls ManageMemory, and that agent.py puts it there. A chat woken with an earlier one's GUID goes on from that one's memory.

It is interchangeable with any grail Brainstem. A chat is exported as the grail page's own transcript file and one from any
of them is imported; memories are the grail's own files, so they go both ways too, and only ever add to what is there.

Standard library only; what an agent itself imports is installed in that folder, not in the person's Python.

  python3 server.py                           serve MCP on stdin/stdout (what an AI's plugin host runs)
  python3 server.py --find 'split a bill'     the same three steps, for an AI that has a shell and no MCP
  python3 server.py --list <pack>             load it and give its tools
  python3 server.py --call <pack> <Tool> '<json>'     (a learned agent's pack is `learned`; '-' reads the json from stdin)
  python3 server.py --learn '<json>'          (alone, it prints the shape the code must have)
  python3 server.py --remove <pack or Tool>
  python3 server.py --wake [--chat GUID]      the soul, both memories and the agents, as the grail tells its model
  python3 server.py --export FILE.json --chat GUID    this chat as a grail transcript, with its memories. The turns come on stdin:
                                              [{"role": "user" or "assistant", "content": "...", "agents": ["the ones that ran"]}]
  python3 server.py --import PATH             a grail transcript, a memory file, or a Brainstem's folder
  python3 server.py --give FOLDER             add what is remembered here to the Brainstem in that folder
  python3 server.py --carry FILE.zip          this Brainstem in one file: soul, agents and memory
  python3 server.py --from FILE.zip           go on from such a file, in a Brainstem that is still new"""
import ast
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import uuid
import zipfile
from pathlib import Path

VERSION = "2.1.0"
RAW = (os.environ.get("RAR_PLUGIN_RAW") or "https://raw.githubusercontent.com").rstrip("/")
GIT = (os.environ.get("RAR_PLUGIN_GIT") or ("" if os.environ.get("RAR_PLUGIN_RAW") else "https://github.com")).rstrip("/")
RAR = ("kody-w/RAR", "main")
GRAIL = ("kody-w/rapp-installer", "542ad72fc6a0af9f83b9f7115f91ba4af804a71f")
KERNEL = {   # grail 0.6.16, the one pocket-grail pins
    "brainstem.py": "bd55a7f0bcf5efd3f7966ca39bb146da3c25fda9a0b1ce5ba587919d3c3775f4",
    "local_storage.py": "c38667c1f65a703174c1d4a8c42cbf36d499178ead41534d0086763e681b7ccb",
    "VERSION": "e94a7f87af28a51ae948939b0fc6f3d7b9853add0d06a4ffb6df7c67c68ffcc5",
    "agents/basic_agent.py": "701488bc00d536a7b23295e7da99c62f24e9b00f233daa325886430c736b78eb",
}
YOURS = {   # laid once, when it hatches; from then on they are the person's to change or remove
    "soul.md": "37d8138afdecebaa0d6216eaa3278637fe4cd2df5b946f402dcff5bc0b011d96",
    "agents/hacker_news_agent.py": "314cb08b0dc1167e3fc6799160fd178c54dfb0edc13d83c656b07b56a56620e9",
}
BESIDE = ("context_memory_agent.py", "learn_new_agent.py", "manage_memory_agent.py")   # laid once too, from this program's folder
HERE = """

## Where you are now

You are awake inside a chat: the AI in this chat is your model, so where the text above speaks of GitHub Copilot, a sign-in,
/health, a token or restarting, it does not apply here. Agents are added by asking you, not by dragging a file: search RAR
and load what fits. When RAR has none, write it with learn_new.

This chat's user_guid is %s. There are two memories: global, which every chat knows, and this chat's own.
ManageMemory asks you to classify each thing as you save it (scope global or chat) and puts it there; say in a few words where it went.
Never go into another chat's memory unless they ask."""
FRESH = 300        # seconds a read of RAR's lists is good for
BIGGEST = 8 << 20  # bytes in one file
SURE = 0.6         # how much of what is asked for a pack's own words must cover before it is called the same thing
FILLER = set("a an agent and any are as at be by can could do does for from get give have help how i in is it like me my need of on or pack "
             "please rar some something that the there thing this to tool up us use want what which will with would you your".split())


class Said(Exception):
    """Something the person can be told as it is."""


def home():
    return Path(os.environ.get("RAPP_PLUGIN_HOME") or Path.home() / ".rapp" / "plugins") / "brainstem"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(to, data):
    to.parent.mkdir(parents=True, exist_ok=True)
    tmp = to.with_name(".%s.%d.tmp" % (to.name, os.getpid()))
    tmp.write_bytes(data)
    os.replace(tmp, to)


# ---- files from GitHub ----------------------------------------------------------------------------------------------
_copies = {}


def git(folder, *args):
    p = subprocess.run(["git", "-C", folder] + list(args), capture_output=True, stdin=subprocess.DEVNULL, timeout=120,
                       env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    if p.returncode != 0:
        raise Said("GitHub could not be reached: %s" % p.stderr.decode("utf-8", "replace").strip()[-300:])
    return p.stdout


def over_git(repo, ref, path):
    """One file out of a shallow copy that brings only the files asked for. The copy lasts as long as this process."""
    if (repo, ref) not in _copies:
        d = tempfile.TemporaryDirectory(prefix="rar-git-")
        git(d.name, "init", "-q")
        git(d.name, "remote", "add", "origin", "%s/%s.git" % (GIT, repo))
        git(d.name, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", ref)
        _copies[repo, ref] = d
    return git(_copies[repo, ref].name, "show", "FETCH_HEAD:" + path)


def over_https(repo, ref, path):
    url = "%s/%s/%s/%s" % (RAW, repo, ref, urllib.parse.quote(path, safe="/@"))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "rar-brainstem"}), timeout=20) as r:
            return r.read(BIGGEST + 1)
    except OSError as e:
        # A Python with no certificates of its own (python.org's on a Mac) cannot open https; the system's curl can.
        if not url.startswith("https://") or not shutil.which("curl"):
            raise Said("GitHub could not be reached: %s" % e)
        p = subprocess.run(["curl", "-fsS", "--proto", "=https", "--max-time", "20", "--max-filesize", str(BIGGEST), url], capture_output=True)
        if p.returncode != 0:
            raise Said("GitHub could not be reached: %s" % (p.stderr.decode("utf-8", "replace").strip() or e))
        return p.stdout


def fetch(where, path, want=None):
    """The file, and only if it is the one listed."""
    if where in _copies:
        data = over_git(*where, path)
    else:
        try:
            data = over_https(*where, path)
        except Said:
            if not GIT or not shutil.which("git"):
                raise
            data = over_git(*where, path)
    if len(data) > BIGGEST:
        raise Said("%s is larger than an agent's file may be." % path)
    if want and sha(data) != want:
        raise Said("%s is not the file RAR lists, so nothing was added. If RAR was just updated, try again in five minutes." % path)
    return data


_lists = [0, None]


def lists():
    """{name: {about, kind, ...}}: every pack that runs here, and every single agent."""
    if _lists[1] is None or time.time() - _lists[0] > FRESH:
        old = _copies.pop(RAR, None)
        if old:
            old.cleanup()
        try:
            packs = json.loads(fetch(RAR, "tools/plugins/index.json"))
            agents = json.loads(fetch(RAR, "registry.json"))["agents"]
        except (Said, ValueError):
            if _lists[1] is None:   # offline later in a chat: the list it already has still stands
                raise
            return _lists[1]
        out = {n: dict(p, kind="pack") for n, p in packs["packs"].items()}
        for a in agents:
            if not a.get("_sha256"):
                continue   # a private one's stub: RAR lists it and does not hold it
            out[a["name"]] = {"kind": "agent", "title": a["display_name"], "about": " ".join(a["description"].split()), "version": a["version"],
                              "file": a["_file"], "as": a.get("_install_filename") or Path(a["_file"]).name, "sha256": a["_sha256"],
                              "needs": [d for d in a.get("dependencies") or [] if not d.endswith("/basic_agent")], "env": a.get("requires_env") or []}
        out.pop("@rapp/basic_agent", None)
        _lists[:] = [time.time(), (out, packs.get("left_out", {}))]
    return _lists[1]


def words(text):
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", str(text)).lower()
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in re.findall(r"[a-z0-9]+", text)} - FILLER


def find(ask, most=8, sure=0):
    """What shares the ask's words, rare words counting most and a name's own words twice. With `sure`, only what covers that
    share of the ask."""
    all_ = lists()[0]
    has = {n: (words(n.split("/")[-1] + " " + p["title"]), words(p["about"])) for n, p in all_.items()}
    seen = {}
    for name, about in has.values():
        for w in name | about:
            seen[w] = seen.get(w, 0) + 1
    score, rare = {}, lambda w: math.log(1 + len(has) / seen.get(w, 1))
    whole = sum(rare(w) for w in words(ask))
    for n, (name, about) in has.items():
        if sure and sum(rare(w) for w in words(ask) & (name | about)) < sure * whole:
            continue
        s = sum((2 if w in name else 1) * rare(w) for w in words(ask) & (name | about))
        if s:
            score[n] = s
    best = sorted(score, key=lambda n: (-score[n], n))
    return [n for n in best if score[n] >= score[best[0]] / 3][:most]


# ---- this Brainstem's folder ----------------------------------------------------------------------------------------
def hatch():
    """The kernel as pinned, and the grail's own soul and first agents the first time."""
    h, hatched = home(), home() / ".hatched"
    for f, want in list(KERNEL.items()) + ([] if hatched.exists() else list(YOURS.items())):
        to = h / f
        if to.is_file() and (f in YOURS or sha(to.read_bytes()) == want):
            continue
        write(to, fetch(GRAIL, "rapp_brainstem/" + f, want))
    try:
        laid = json.loads(hatched.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        laid = None
    new = {f: (Path(__file__).resolve().parent / f).read_bytes() for f in BESIDE}
    if laid != {f: sha(d) for f, d in new.items()}:   # new, or this plugin was updated: what the person changed or removed stays so
        for f, d in new.items():
            at = h / "agents" / f
            if laid is None or (at.is_file() and sha(at.read_bytes()) == laid.get(f)):
                write(at, d)
        write(hatched, json.dumps({f: sha(d) for f, d in new.items()}).encode())


def came():
    """{pack or agent: {file: sha256 as it was laid}}: what was added from RAR."""
    try:
        return json.loads((home() / ".from_rar.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def inside(name):
    p = Path(name)
    if not name or p.is_absolute() or ".." in p.parts or "\\" in name or p.parts[0].startswith("."):
        raise Said("%r is not a name an agent's file may have." % name)
    return name


def files_of(name):
    """{where it goes: its bytes}, each checked against RAR's fingerprint."""
    all_, left = lists()
    if name not in all_:
        raise Said("%s cannot be added: %s." % (name, left[name]) if name in left else "RAR has nothing called %r. Search it first." % name)
    row = all_[name]
    if row["kind"] == "agent":
        out = {}
        for n in [name] + row["needs"]:
            if n not in all_:
                raise Said("%s needs %s, which RAR does not have." % (name, n))
            out["agents/" + inside(all_[n]["as"])] = fetch(RAR, all_[n]["file"], all_[n]["sha256"])
        return out
    base = "tools/plugins/%s/" % row["folder"]
    card = json.loads(fetch(RAR, base + "rar.json", row["sha256"]))
    out = {"agents/" + inside(f): fetch(RAR, base + inside(f), s) for f, s in card["agents"].items()}
    out.update({inside(to): fetch(RAR, base + inside(x["file"]), x["sha256"]) for to, x in card["also"].items()})
    return out


def add(name):
    hatch()
    new, have = files_of(name), came()
    laid = {f: s for fs in have.values() for f, s in fs.items()}
    for f, data in new.items():
        at = home() / f
        if f in KERNEL or (at.is_file() and at.read_bytes() != data and sha(at.read_bytes()) != laid.get(f)):
            if f == "agents/basic_agent.py":
                continue   # the grail's own is the one every agent gets
            raise Said("Nothing was added: %s is already here and is not RAR's copy (changed here, or somebody else's). Remove or rename it first." % f)
    before = run({"do": "tools"})
    for f, data in new.items():
        if f != "agents/basic_agent.py":
            write(home() / f, data)
    have[name] = {f: sha(d) for f, d in new.items() if f != "agents/basic_agent.py"}
    write(home() / ".from_rar.json", json.dumps(have, indent=1).encode())
    after = run({"do": "tools"})
    mine = [t for t in after["tools"] if t["file"] in new]
    if not mine:
        why = "; ".join(q for q in after["not_loaded"]) or after["log"][-400:]
        remove(name)
        raise Said("%s does not load here, so it was taken out again. %s" % (name, why))
    row = lists()[0][name]
    note = "" if not row.get("env") else "\nIt needs these set first: %s." % ", ".join(row["env"])
    was = {t["name"] for t in before["tools"]}
    return "%s %s is in this Brainstem%s and stays.%s\n%s" % (name, row["version"], "" if {t["name"] for t in mine} - was else " already", note, shown(mine))


def remove(name):
    hatch()
    have = came()
    if name in have:
        gone = have.pop(name)
        still = {f for fs in have.values() for f in fs}
        kept = []
        for f, s in gone.items():
            at = home() / f
            if f in still or not at.is_file():
                continue
            if sha(at.read_bytes()) != s:
                kept.append(f)   # it holds something of the person's
                continue
            at.unlink()
        write(home() / ".from_rar.json", json.dumps(have, indent=1).encode())
        return "%s is out. What it remembered stays.%s" % (name, " Left in place because it changed since it was added: %s." % ", ".join(kept) if kept else "")
    for t in run({"do": "tools"})["tools"]:
        if t["name"] == name:
            for whole, fs in have.items():
                if t["file"] in fs:
                    raise Said("%s came with %s. Remove that." % (name, whole))
            (home() / t["file"]).unlink()
            return "%s is deleted. What it remembered stays." % name
    raise Said("Nothing called %r is in this Brainstem." % name)


SECRET = re.compile(r"(^|/)(\.env|\.copilot|\.brainstem_(secret|book|model)|\.hatched|__pycache__|packages/|\..*\.tmp$)")


def carry(to, chat=None):
    """Soul, agents, memory and what agents keep beside them, in one file. Never the kernel, a token or a setting."""
    hatch()
    with zipfile.ZipFile(to, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(home().rglob("*")):
            name = f.relative_to(home()).as_posix()
            if f.is_file() and not f.is_symlink() and name not in KERNEL and not SECRET.search(name):
                z.write(f, name)
        n = len(z.namelist())
        if chat:
            z.writestr(".chat", chat)
    return "%s holds this Brainstem: %d files. Keep it private: it has what the person told it." % (Path(to).resolve(), n)


def come_from(path):
    if came() or (home() / ".brainstem_data").exists():
        raise Said("This Brainstem already has a life of its own; the file was not used. Set RAPP_PLUGIN_HOME to an empty folder to wake it there.")
    try:
        with zipfile.ZipFile(path) as z:
            rows = [i for i in z.infolist() if not i.is_dir()]
            if sum(i.file_size for i in rows) > 200 << 20 or "soul.md" not in [i.filename for i in rows]:
                raise Said("%s is not a Brainstem that --carry made." % path)
            for i in rows:
                p = Path(i.filename)
                if p.is_absolute() or ".." in p.parts or "\\" in i.filename or i.filename in KERNEL or SECRET.search(i.filename):
                    raise Said("%s has a file it may not have (%s); nothing was used." % (path, i.filename))
            files = {i.filename: z.read(i) for i in rows}
            chat = files.pop(".chat", b"").decode("utf-8", "replace")
    except (OSError, zipfile.BadZipFile) as e:
        raise Said("%s could not be read: %s" % (path, e))
    hatch()
    for f in list(YOURS) + ["agents/" + b for b in BESIDE]:   # one the person had removed stays removed
        if f not in files:
            (home() / f).unlink()
    for f, data in files.items():
        write(home() / f, data)
    return "It is back, with %d files from %s.%s" % (len(files), path, " To go on from the chat it left, wake it with --chat %s" % this_chat(chat) if chat else "")


# ---- the same files as any grail Brainstem --------------------------------------------------------------------------
def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime())


def kept(chat, what):
    """This chat's agent calls, or the turns it was imported with."""
    try:
        return json.loads((home() / ".chats" / ("%s.%s.json" % (chat, what))).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []


def keep(chat, what, rows):
    write(home() / ".chats" / ("%s.%s.json" % (chat, what)), json.dumps(rows, ensure_ascii=False).encode("utf-8"))


def memories(folder, chat=None):
    """{file: what it holds}: a Brainstem's global memory and its chats' (only one chat's, when given)."""
    data, out = Path(folder) / ".brainstem_data", {}
    for f in sorted(data.glob("shared_memories/*.json")) + sorted(data.glob("memory/*/*.json")):
        if f.is_symlink() or (chat and f.parent.parent.name == "memory" and f.parent.name != chat):
            continue
        try:
            held = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(held, dict) and held:
            out[f.relative_to(data).as_posix()] = held
    return out


def merge(folder, incoming):
    """Adds memories to a Brainstem. One that is there is never changed or removed, and a file that is touched is copied first.
    Any .json in its data folder may come along, as in a chat file brainfreeze wrote."""
    base, added = (Path(folder) / ".brainstem_data").resolve(), 0
    for rel, held in (incoming if isinstance(incoming, dict) else {}).items():
        to = (base / rel).resolve()
        if base not in to.parents or not rel.endswith(".json") or not isinstance(held, dict):
            continue
        try:
            have = json.loads(to.read_text(encoding="utf-8")) if to.is_file() else {}
        except ValueError:
            raise Said("%s cannot be read, so nothing was added to it." % to)
        new = {k: v for k, v in held.items() if isinstance(have, dict) and k not in have}
        if new:
            if to.is_file():
                shutil.copy2(to, to.with_name("%s.before-%s" % (to.name, time.strftime("%Y%m%d-%H%M%S"))))
            write(to, json.dumps(dict(have, **new), indent=2).encode("utf-8"))
            added += len(new)
    return added


def turns_of(data):
    """The turns of a transcript, held to the grail page's own rules."""
    turns = data.get("turns") if isinstance(data, dict) else data
    if not isinstance(turns, list) or not turns:
        raise Said("There are no turns in it.")
    for n, t in enumerate(turns, 1):
        if not isinstance(t, dict) or t.get("role") not in ("user", "assistant") or not isinstance(t.get("content"), str) or not isinstance(t.get("agent_logs"), (str, type(None))):
            raise Said("Turn %d is not a chat turn: it needs a role (user or assistant) and its content as text." % n)
    if isinstance(data, dict) and not all(isinstance(data.get(k), (str, type(None))) for k in ("session_id", "model")):
        raise Said("Its session_id and model must be text.")
    return turns


def export(to, turns, chat):
    if not chat:
        raise Said("Which chat? Add --chat with the user_guid that --wake gave.")
    hatch()
    calls, stamp, out = kept(chat, "calls"), now(), []
    for t in turns_of(turns):
        row = {"role": t["role"], "content": t["content"], "timestamp": t.get("timestamp") or stamp}
        logs = []
        for name in t.get("agents") or [] if t["role"] == "assistant" else []:   # only what really ran, in its own words
            at = next((c for c in calls if c["agent"] == name), None)
            if at:
                calls.remove(at)
                logs.append(at["log"])
                row["timestamp"] = at["at"]
        if t["role"] == "assistant":
            row.update(agent_logs="\n".join(logs) or None, session_id=chat)
        out.append(row)
    out = kept(chat, "turns") + out
    payload = {"exported_at": stamp, "session_id": chat, "brainstem_version": (home() / "VERSION").read_text().strip(), "model": "unknown",
               "turns": out, "memory": memories(home(), chat)}
    write(Path(to), json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8"))
    os.chmod(to, 0o600)
    return ("%s holds this chat: %d turns, and the memories it could see. Any grail Brainstem's page takes it with its import button; that brings the chat. "
            "For the memories as well, use --import here, or --give to add them to a Brainstem on that computer." % (Path(to).resolve(), len(out)))


def bring_in(path, chat=None):
    hatch()
    at = Path(path).expanduser()
    if at.is_dir():
        if not (at / "soul.md").is_file():
            raise Said("There is no Brainstem in %s (no soul.md)." % at)
        return "%d memories added from the Brainstem in %s, which was only read. Wake again to know them." % (merge(home(), memories(at)), at)
    try:
        if at.stat().st_size > 16 << 20:
            raise Said("%s is larger than a transcript may be." % at)
        data = json.loads(at.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Said("%s could not be read: %s" % (at, e))
    if isinstance(data, dict) and data and "turns" not in data and all(isinstance(v, dict) and "message" in v for v in data.values()):
        where = "shared_memories/memory.json"   # a grail's own memory file: its name says which kind
        if at.name == "user_memory.json":
            if not chat:
                raise Said("That is one chat's memory. Add --chat with the user_guid of the chat it is for.")
            where = "memory/%s/user_memory.json" % chat
        return "%d memories added to %s. Wake again to know them." % (merge(home(), {where: data}), "this chat" if chat and at.name == "user_memory.json" else "the global memory")
    turns = turns_of(data)
    try:
        guid = this_chat(data.get("session_id"))
    except Said:
        guid = str(uuid.uuid4())
    if not data.get("session_id"):
        guid = str(uuid.uuid4())
    added = merge(home(), data.get("memory"))
    keep(guid, "turns", turns)
    shown_ = turns[-40:]   # what the grail's page sends along
    while len(shown_) > 1 and sum(len(t["content"]) for t in shown_) > 60000:
        shown_ = shown_[1:]
    return "Imported %d turns and %d memories. Wake with this chat's user_guid, %s, and go on from here:\n\n%s" % (
        len(turns), added, guid, "\n\n".join("%s: %s%s" % (t["role"].upper(), t["content"], "\n(agents: %s)" % t["agent_logs"][:600] if t.get("agent_logs") else "") for t in shown_))


def give(folder):
    hatch()
    to = Path(folder).expanduser()
    if not (to / "soul.md").is_file():
        raise Said("There is no Brainstem in %s (no soul.md)." % to)
    return "%d memories added to the Brainstem in %s. Nothing there was changed or removed." % (merge(to, memories(home())), to)


# ---- the kernel, in a process of its own ----------------------------------------------------------------------------
def run(what, wait=180):
    """One step of the unchanged kernel. It reads soul, agents and memory from disk every time, as the grail does on every message."""
    env = {k: v for k, v in os.environ.items() if k not in ("SOUL_PATH", "AGENTS_PATH", "VOICE_MODE", "PORT", "GITHUB_MODEL") and not k.startswith("BRAINSTEM_")}
    packages = str(home() / "packages")   # where the kernel's own auto-install puts what an agent imports
    env.update(PIP_TARGET=packages, PIP_DISABLE_PIP_VERSION_CHECK="1", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=os.pathsep.join(x for x in (packages, os.environ.get("PYTHONPATH")) if x))
    try:
        p = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--kernel"], input=json.dumps(what).encode("utf-8"), capture_output=True, env=env, cwd=str(home()), timeout=wait)
    except subprocess.TimeoutExpired:
        raise Said("It gave no answer in %d seconds and was stopped." % wait)
    log = p.stderr.decode("utf-8", "replace")
    try:
        return dict(json.loads(p.stdout), log=log)
    except ValueError:
        raise Said("It stopped before it answered. %s" % log.strip()[-600:])


def kernel():
    """Imports brainstem.py as it is. It asks for a web server and a model client that are never used here, so where those
    packages are missing something empty stands in while it is imported, and is gone before any agent loads."""
    import types

    class Nothing:
        config = {}
        def __init__(self, *a, **k): pass
        def __call__(self, *a, **k): return a[0] if len(a) == 1 and callable(a[0]) else self
        def __getattr__(self, name):
            if name.startswith("__"):
                raise AttributeError(name)
            return Nothing()

    stand_ins = {"flask": ("Flask", "request", "jsonify", "redirect", "send_from_directory", "Response"), "flask_cors": ("CORS",),
                 "dotenv": ("load_dotenv",), "requests": ("exceptions", "get", "post")}
    kept = {n: sys.modules.get(n) for n in stand_ins}
    for n, names in stand_ins.items():
        m = types.ModuleType(n)
        for x in names:
            setattr(m, x, Nothing())
        sys.modules[n] = m
    sys.path.insert(0, str(home()))
    try:
        import brainstem
    finally:
        for n, m in kept.items():
            sys.modules.pop(n) if m is None else sys.modules.update({n: m})
    return brainstem


def step(what):
    b = kernel()
    agents = b.load_agents()
    chat = what.get("chat")
    if what["do"] == "call":
        if what["agent"] not in agents:
            return {"missing": sorted(agents)}
        if "user_guid" in ((agents[what["agent"]].metadata.get("parameters") or {}).get("properties") or {}):
            if chat and not what["arguments"].get("user_guid"):
                what["arguments"]["user_guid"] = chat   # which chat this is; what the agent does with it is the agent's own business
        results, logs = b.run_tool_calls([{"id": "call_1", "type": "function", "function": {"name": what["agent"], "arguments": json.dumps(what["arguments"])}}], agents)
        return {"said": results[0]["content"], "logs": logs}
    out = {"tools": [], "not_loaded": ["%s: %s" % (Path(f).name, q["reason"]) for f, q in b._quarantined_agents.items()]}
    for a in agents.values():
        t = a.to_tool()["function"]
        f = Path(type(a).perform.__code__.co_filename)
        out["tools"].append({"name": t["name"], "description": t["description"], "parameters": t["parameters"],
                             "file": "agents/" + f.name})
    if what["do"] == "wake":
        context = ""
        for a in agents.values():   # as /chat does it
            try:
                more = a.system_context()
                if more:
                    context += "\n" + more
            except Exception as e:
                print("system_context failed for %s: %s" % (a.name, e))
        if "ContextMemory" in agents:   # the same agent's own words for this chat's segment
            mine = str(agents["ContextMemory"].perform(scope="chat", user_guid=chat, max_messages=50, full_recall=True))
            if "Memory content" in mine:
                context += "\n<memory_of_this_chat>\n%s\n</memory_of_this_chat>" % mine[:12000]
        out["system"] = b.load_soul() + HERE % chat + context
    return out


def shown(tools):
    return "\n".join(json.dumps({"agent": t["name"], "description": t["description"], "arguments": t["parameters"]}, ensure_ascii=False) for t in tools)


# ---- the chat's side ------------------------------------------------------------------------------------------------
def this_chat(given=None):
    """A chat's GUID: the one given, the host's own, or a new one."""
    if given and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", given):
        raise Said("%r cannot be a chat's GUID." % given)
    return given or os.environ.get("CLAUDE_CODE_SESSION_ID") or str(uuid.uuid4())


def wake(chat):
    hatch()
    r = run({"do": "wake", "chat": chat})
    bad = "\n\nThese did not load: %s" % "; ".join(r["not_loaded"]) if r["not_loaded"] else ""
    return "%s\n\n## Your agents now\n\n%s%s" % (r["system"], shown(r["tools"]), bad)


def search(ask=""):
    all_ = lists()[0]
    if not words(ask):
        packs = [n for n in sorted(all_) if all_[n]["kind"] == "pack"]
        return "RAR has %d packs and %d single agents. The packs:\n%s\nSearch in the person's words to find single agents too." % (
            len(packs), len(all_) - len(packs), "\n".join("%s: %s" % (n, all_[n]["about"][:90]) for n in packs))
    best, have = find(ask), came()
    return "\n".join("%s%s: %s" % (n, " (here already)" if n in have else "", all_[n]["about"][:300]) for n in best) or "Nothing in RAR matches that. Try other words."


def use(agent, arguments=None, chat=None):
    hatch()
    if not isinstance(arguments or {}, dict):
        raise Said("The arguments must be a JSON object.")
    r = run({"do": "call", "agent": agent, "arguments": arguments or {}, "chat": chat}, 600)
    if "missing" in r:
        raise Said("There is no agent called %s here. There are: %s." % (agent, ", ".join(r["missing"])))
    if chat:
        keep(chat, "calls", kept(chat, "calls") + [{"agent": agent, "at": now(), "log": "\n".join(r["logs"])}])
    return r["said"]


def learn(chat=None, name="", description="", code="", test_args=None, expect="", anyway=False, **_):
    if not anyway:
        try:
            same = find(description, 3, SURE)
        except Said:
            same = []   # offline: learning needs no network
        if same:
            raise Said("RAR already has what looks like this, so nothing was written: %s. Load it with load_pack; if it does not do the job, call learn_new again with anyway true."
                       % "; ".join("%s (%s)" % (n, lists()[0][n]["about"][:200]) for n in same))
    said = use("LearnNew", {"action": "create", "source": "chat", "name": name, "description": description, "code": code, "test_args": test_args, "expect": expect}, chat)
    try:
        d = json.loads(said)
    except ValueError:
        raise Said(said)
    if d.get("status") != "success":
        raise Said(str(d.get("message") or d).replace("call LearnNew again with source='chat'", "call learn_new again"))
    return "Learned %s. Its test answered: %s\nCall it directly if it is in your list now; if not, use_pack_tool with pack 'learned'. It stays in this Brainstem." % (name, d["test"]["returned"])


def use_from(pack, tool, arguments=None, chat=None):
    """A pack's tool, loading the pack first if it is not here."""
    if pack != "learned" and pack not in came():
        add(pack)
    return use(tool, arguments, chat)


def shape():
    """The file LearnNew asks for, in LearnNew's own words."""
    f = Path(__file__).resolve().parent / "learn_new_agent.py"
    for node in ast.parse(f.read_text(encoding="utf-8")).body if f.is_file() else []:   # beside it in the plugin, not in scripts/
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "CHAT_TEMPLATE":
            return ast.literal_eval(node.value)
    return ""


PACK = {"type": "string", "description": "The name find_pack gives: a pack (wish-tip-splitter) or a single agent (@publisher/name)."}
BASE = [
    ("find_pack", "Search RAR, a registry of small ready-made AI agents, for a pack that does something you cannot do yet. Say what the person needs. "
     "Returns pack names and what each does. Nothing is downloaded or run.", {"ask": {"type": "string", "description": "What is needed, in plain words. Empty lists every pack."}}, [],
     {"readOnlyHint": True, "openWorldHint": True}, search),
    ("load_pack", "Hot-load one RAR pack into this chat: downloads its agents from RAR, checks them against RAR's fingerprints, and runs them on this computer with the person's own rights. "
     "Its tools are usable at once, with no restart, and in later chats. Load only what the person's request needs.", {"pack": PACK}, ["pack"], {"readOnlyHint": False, "openWorldHint": True}, lambda pack: add(pack)),
    ("use_pack_tool", "Call a tool of a pack that load_pack loaded, when that tool is not in your own list of tools.",
     {"pack": PACK, "tool": {"type": "string"}, "arguments": {"type": "object", "description": "As that tool's own schema says (load_pack returns it)."}}, ["pack", "tool"], {}, None),
    ("unload_pack", "Take a loaded pack and its tools away. What it remembers stays on this computer.", {"pack": PACK}, ["pack"], {}, lambda pack: remove(pack)),
    ("learn_new", "Teach this computer a new ability by writing its agent yourself. Only when the person wants something that no loaded tool does and find_pack found nothing for. "
     "You send the whole Python file, one test call and what its right answer contains; it is saved only if that call passes, then hot-loaded, and it is there in every later chat. "
     "It runs on this computer with the person's own rights: tell them what you are adding.", {
         "name": {"type": "string", "description": "CamelCase, the same as self.name in the code, e.g. TipSplitter."},
         "description": {"type": "string", "description": "What it does, in the person's own words."},
         "code": {"type": "string", "description": "The complete Python file, standard library only, real logic and no placeholders, in exactly this shape:\n" + shape()},
         "test_args": {"type": "object", "description": "One realistic call: the arguments perform() gets."},
         "expect": {"type": "string", "description": "Text the right answer to test_args contains, worked out by you beforehand."},
         "anyway": {"type": "boolean", "description": "Write it even though RAR has a pack that looks the same. Only after looking at that pack."}},
     ["name", "description", "code", "test_args", "expect"], {}, None),
    ("forget_learned", "Delete one ability that learn_new saved. Only when the person asks, or to replace one you are mending in this chat.",
     {"name": {"type": "string", "description": "Its tool name, exactly."}}, ["name"], {"destructiveHint": True}, lambda name: remove(name)),
    ("wake_brainstem", "The person's Brainstem as a whole: its soul, both its memories, and its agents. Only when they speak to it, ask what it is, or go on from an earlier chat.",
     {"chat": {"type": "string", "description": "Only to go on from an earlier chat: that chat's user_guid."}}, [], {"readOnlyHint": True}, None),
    ("export_chat", "Write this chat to a file any grail Brainstem imports, with the memories it could see. Only when the person asks.",
     {"file": {"type": "string", "description": "Where to write it, ending in .json."},
      "turns": {"type": "array", "description": "This chat's messages, word for word and in order, without any you imported.", "items": {"type": "object", "required": ["role", "content"], "properties": {
          "role": {"type": "string", "enum": ["user", "assistant"]}, "content": {"type": "string"},
          "agents": {"type": "array", "items": {"type": "string"}, "description": "On an assistant message: the agents that ran for it, in order."}}}}}, ["file", "turns"], {}, None),
    ("import_from", "Bring in a transcript or a memory file from any grail Brainstem, or the memories of the Brainstem in a folder (a local one is usually ~/.brainstem/src/rapp_brainstem). "
     "Only adds; the source is only read. Only when the person asks.", {"path": {"type": "string"}}, ["path"], {}, None),
    ("give_memories", "Add what is remembered here to another Brainstem on this computer. Only adds. Only when the person asks, and names it.",
     {"folder": {"type": "string", "description": "That Brainstem's folder, the one with soul.md."}}, ["folder"], {}, lambda folder: give(folder)),
]


def listed():
    hatch()
    base = [{"name": n, "description": d, "inputSchema": {"type": "object", "properties": p, "required": need}, "annotations": notes} for n, d, p, need, notes, _ in BASE]
    names = {t["name"] for t in base} | {"LearnNew"}   # learn_new is the way to it
    return base + [{"name": t["name"], "description": t["description"], "inputSchema": t["parameters"] if (t["parameters"] or {}).get("type") == "object" else {"type": "object", "properties": {}}}
                   for t in run({"do": "tools"})["tools"] if t["name"] not in names and len(t["name"]) <= 64]


def folder_now():
    return {f.name: f.stat().st_mtime_ns for f in (home() / "agents").glob("*_agent.py")}


def serve(out):
    def send(m):
        out.write((json.dumps(dict({"jsonrpc": "2.0"}, **m), ensure_ascii=False) + "\n").encode("utf-8"))
        out.flush()

    def text(said, bad=False):
        return dict({"content": [{"type": "text", "text": said}]}, **({"isError": True} if bad else {}))

    seen, chat = {}, [this_chat()]

    def waking(**k):
        chat[0] = this_chat(k.get("chat") or chat[0])
        return wake(chat[0])

    base = dict({b[0]: b[5] for b in BASE}, wake_brainstem=waking, use_pack_tool=lambda pack, tool, arguments=None: use_from(pack, tool, arguments, chat[0]),
                learn_new=lambda **k: learn(chat[0], **k),
                export_chat=lambda file, turns: export(file, turns, chat[0]), import_from=lambda path: bring_in(path, chat[0]))
    for line in sys.stdin.buffer:
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if not isinstance(m, dict) or "id" not in m or "method" not in m:
            continue
        p, id_ = m.get("params") or {}, m["id"]
        if m["method"] == "initialize":
            send({"id": id_, "result": {"protocolVersion": p.get("protocolVersion") or "2025-06-18", "capabilities": {"tools": {"listChanged": True}},
                                        "serverInfo": {"name": "rar-brainstem", "version": VERSION},
                                        "instructions": "When the person needs something you have no tool for, find_pack searches RAR and load_pack loads what fits. Only if nothing fits, learn_new. "
                                                        "ManageMemory and ContextMemory keep and recall what they want remembered."}})
        elif m["method"] == "ping":
            send({"id": id_, "result": {}})
        elif m["method"] == "tools/list":
            try:
                tools = listed()
            except Said as e:   # not hatched and offline: the steps that say so are still there
                print(e, file=sys.stderr)
                tools = [{"name": b[0], "description": b[1], "inputSchema": {"type": "object", "properties": b[2], "required": b[3]}} for b in BASE]
            seen = folder_now()
            send({"id": id_, "result": {"tools": tools}})
        elif m["method"] == "tools/call":
            name, args = p.get("name"), p.get("arguments") if isinstance(p.get("arguments"), dict) else {}
            try:
                r = text(base[name](**args) if name in base else use(name, args, chat[0]))
            except Said as e:
                r = text(str(e), True)
            except Exception as e:
                r = text("%s could not do that: %s: %s" % (name, type(e).__name__, str(e)[:300]), True)
            if folder_now() != seen:   # added, learned, removed, or dropped in by hand
                seen = folder_now()
                send({"method": "notifications/tools/list_changed"})
            send({"id": id_, "result": r})
        else:
            send({"id": id_, "error": {"code": -32601, "message": "no such method"}})


def main(argv):
    if argv[:1] == ["--kernel"]:
        # What an agent prints must never land in the answer: stdout is kept aside, and 1 is 2.
        out = os.fdopen(os.dup(1), "wb")
        os.dup2(2, 1)
        out.write(json.dumps(step(json.loads(sys.stdin.buffer.read())), ensure_ascii=False, default=str).encode("utf-8"))
        return 0
    if not argv:
        serve(sys.stdout.buffer)
        return 0
    try:
        chat = os.environ.get("CLAUDE_CODE_SESSION_ID")
        if "--chat" in argv[:-1]:
            at = argv.index("--chat")
            chat, argv = this_chat(argv[at + 1]), argv[:at] + argv[at + 2:]
        do, rest = argv[0], argv[1:]
        if do == "--wake":
            said = wake(this_chat(chat))
        elif do == "--find":
            said = search(" ".join(rest))
        elif do == "--list" and len(rest) == 1:
            said = add(rest[0])
        elif do == "--learn" and not rest:
            said = "The code, in exactly this shape:\n" + shape()
        elif do == "--learn" and len(rest) == 1:
            said = learn(chat, **json.loads(sys.stdin.read() if rest[0] == "-" else rest[0]))
        elif do == "--call" and rest:
            pack = rest.pop(0) if len(rest) > 1 and not rest[1].lstrip().startswith(("{", "-")) else "learned"   # its name may be left out
            given = rest[1] if len(rest) > 1 else "{}"
            said = use_from(pack, rest[0], json.loads(sys.stdin.read() if given == "-" else given), chat)
        elif do == "--export" and len(rest) == 1:
            said = export(rest[0], json.loads(sys.stdin.read()), chat)
        elif do == "--import" and len(rest) == 1:
            said = bring_in(rest[0], chat)
        elif do == "--give" and len(rest) == 1:
            said = give(rest[0])
        elif do == "--carry" and len(rest) == 1:
            said = carry(rest[0], chat)
        elif do in ("--add", "--remove", "--from") and len(rest) == 1:
            said = {"--add": add, "--remove": remove, "--from": come_from}[do](rest[0])
        else:
            print(__doc__)
            return 2
    except Said as e:
        print(e)
        return 1
    except ValueError as e:
        print("That is not JSON: %s" % e)
        return 1
    print(said)
    return 0


if __name__ == "__main__":
    for s in (sys.stdin, sys.stdout):
        if isinstance(s, io.TextIOWrapper):
            s.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
