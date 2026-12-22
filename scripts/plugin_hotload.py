#!/usr/bin/env python3
"""One plugin that hot-loads any RAR pack: find it, load it, use it, in the same chat, with nothing else to install.
When RAR has none that fits, the chat's own AI writes the agent and it is hot-loaded too.

It reads tools/plugins/index.json from RAR's main. Loading a pack fetches the files that list names, checks each one's
sha256, and starts the pack in a process of its own behind the same server every RAR plugin has (pack_server.py here,
scripts/plugin_server.py in RAR), so its agents run unchanged and one that breaks takes nothing with it. The host is told
its tools changed (notifications/tools/list_changed); for one that does not listen, use_pack_tool reaches every tool.

What a pack remembers is in ~/.rapp/plugins/<pack>/, the same place as when it is installed as a plugin of its own.
No pack is loaded until load_pack is called, and none stays loaded after the chat.

Where only github.com can be reached (the sandbox of a Claude chat, on a phone too), the same files come over git: RAR on
GitHub is the whole service, and there is no server to run. The checks are the same.

learn_new is RAR's own LearnNew (@rapp/learn_new, unchanged beside this file): the AI hands over the whole agent.py, one
test call and what its answer must contain, and the file is kept only when that call, run in a process of its own,
passes. Learned agents live in ~/.rapp/plugins/learned/agents/ and are there in every later chat. An agent.py a person
puts in that folder is loaded the same way, at the next call. Nothing learned leaves this computer. Standard library only.

  python3 server.py                                   serve MCP on stdin/stdout (what an AI's plugin host runs)
  python3 server.py --find 'split a bill'             the same three steps, for an AI that has a shell and no MCP
  python3 server.py --list <pack>
  python3 server.py --call <pack> <Tool> '<json>'     (a learned agent's pack is `learned`)
  python3 server.py --learn '<json>'"""
import ast
import hashlib
import json
import math
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROM = (os.environ.get("RAR_HOTLOAD_FROM") or "https://raw.githubusercontent.com/kody-w/RAR/main/tools/plugins").rstrip("/")
GIT = os.environ.get("RAR_HOTLOAD_GIT") or ("" if os.environ.get("RAR_HOTLOAD_FROM") else "https://github.com/kody-w/RAR.git")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FRESH = 300        # seconds a read of RAR's list is good for; GitHub serves a copy that old anyway
ANSWER = 600       # seconds a pack's tool may take
BIGGEST = 8 << 20  # bytes in one file
SURE = 0.6         # how much of what is asked for a pack's own words must cover before it is called the same thing
LEARNED = "learned"
OURS = ("learn_new_agent.py", "basic_agent.py")   # in the learned folder, and not learned
VERSION = "1.1.0"
FILLER = set("a an and any are as at be by can could do does for from get give have help how i in is it like me my need of on or pack "
             "please rar some something that the there thing this to tool up us use want what which will with would you your".split())


class Said(Exception):
    """Something the person can be told as it is."""


# ---- RAR ------------------------------------------------------------------------------------------------------------
_copy = [None]


def over_git(path):
    """The same file out of a shallow copy of RAR that holds only tools/plugins. Reading the list takes a new copy."""
    if path == "index.json" and _copy[0]:
        _copy.pop().cleanup()
        _copy.append(None)
    if not _copy[0]:
        d = tempfile.TemporaryDirectory(prefix="rar-git-")
        for args in (["clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", GIT, d.name],
                     ["-C", d.name, "sparse-checkout", "set", "--no-cone", "/tools/plugins/"], ["-C", d.name, "checkout", "-q"]):
            p = subprocess.run(["git"] + args, capture_output=True, stdin=subprocess.DEVNULL, timeout=120, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
            if p.returncode != 0:
                d.cleanup()
                raise Said("RAR could not be reached over git either: %s" % p.stderr.decode("utf-8", "replace").strip()[-300:])
        _copy[0] = d
    f = Path(_copy[0].name) / "tools" / "plugins" / path
    if f.is_symlink() or not f.is_file() or f.stat().st_size > BIGGEST:
        raise Said("RAR has no file %s a pack may have." % path)
    return f.read_bytes()


def fetch(path):
    if _copy[0]:
        return over_git(path)
    try:
        return over_https(path)
    except Said:
        if not GIT or not shutil.which("git"):
            raise
        return over_git(path)


def over_https(path):
    url = FROM + "/" + path
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "rar-hotload"}), timeout=20) as r:
            data = r.read(BIGGEST + 1)
    except OSError as e:
        # A Python with no certificates of its own (python.org's on a Mac) cannot open https; the system's curl can.
        if not url.startswith("https://") or not shutil.which("curl"):
            raise Said("RAR could not be reached: %s" % e)
        p = subprocess.run(["curl", "-fsS", "--proto", "=https", "--max-time", "20", "--max-filesize", str(BIGGEST), url], capture_output=True)
        if p.returncode != 0:
            raise Said("RAR could not be reached: %s" % (p.stderr.decode("utf-8", "replace").strip() or e))
        data = p.stdout
    if len(data) > BIGGEST:
        raise Said("%s is larger than a pack's file may be." % path)
    return data


_index = [0, None]


def index():
    if _index[1] is None or time.time() - _index[0] > FRESH:
        try:
            _index[:] = [time.time(), json.loads(fetch("index.json").decode("utf-8"))]
        except (Said, ValueError):
            if _index[1] is None:   # offline later in a chat: the list it already has still stands
                raise
    return _index[1]


def words(text):
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", str(text)).lower()
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in re.findall(r"[a-z0-9]+", text)} - FILLER


def find(ask, most=6, sure=0):
    """The packs whose words the ask shares, rare words counting most and a pack's own name twice. With `sure`, only
    those that cover that share of the ask."""
    packs = index()["packs"]
    has = {n: (words(n + " " + p["title"]), words(p["about"])) for n, p in packs.items()}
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


def inside(name):
    """A file's name in a pack: it stays in the pack's folder."""
    p = Path(name)
    if not name or p.is_absolute() or ".." in p.parts or "\\" in name:
        raise Said("%r is not a name a pack's file may have." % name)
    return name


def bring(pack, into):
    """The pack's files as RAR lists them, each checked, laid beside the server that runs them."""
    row = index()["packs"][pack]
    card = fetch("%s/rar.json" % row["folder"])
    if hashlib.sha256(card).hexdigest() != row["sha256"]:
        _index[0] = 0   # RAR changed between the two reads
        raise Said("%s is being updated in RAR right now. Try again in five minutes." % pack)
    listed = json.loads(card.decode("utf-8"))
    files = dict(listed["agents"], **{x["file"]: x["sha256"] for x in listed["also"].values()})
    for to in listed["also"]:
        inside(to)
    for f, sha in files.items():
        data = fetch("%s/%s" % (row["folder"], inside(f)))
        if hashlib.sha256(data).hexdigest() != sha:
            raise Said("%s is not the file RAR lists; nothing was run." % f)
        (into / f).parent.mkdir(parents=True, exist_ok=True)
        (into / f).write_bytes(data)
    (into / "rar.json").write_bytes(card)
    shutil.copyfile(HERE / "pack_server.py", into / "server.py")


# ---- learned here ---------------------------------------------------------------------------------------------------
BASIC = '''"""The Brainstem's base class, for agents learned in a chat."""


class BasicAgent:
    def __init__(self, name=None, metadata=None):
        if name is not None:
            self.name = name
        if metadata is not None:
            self.metadata = metadata

    def perform(self, **kwargs):
        return "Not implemented."

    def system_context(self):
        return None
'''


def learned_folder():
    return Path(os.environ.get("RAPP_PLUGIN_HOME") or Path.home() / ".rapp" / "plugins") / LEARNED / "agents"


def learned_files():
    """{file: when and how large}: what the learned pack is made of right now."""
    try:
        return {f.name: (f.stat().st_mtime_ns, f.stat().st_size) for f in sorted(learned_folder().glob("*_agent.py")) if f.name not in OURS}
    except OSError:
        return {}


def bring_learned(into):
    """The learned agents and LearnNew, laid out as a pack, so they run behind the same server as any other."""
    (into / "learn_new_agent.py").write_bytes((HERE / "learn_new_agent.py").read_bytes())
    for f in learned_files():
        (into / f).write_bytes((learned_folder() / f).read_bytes())
    (into / "basic_agent.py").write_text(BASIC, encoding="utf-8")   # LearnNew's test call imports it from beside the agents
    sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
    (into / "rar.json").write_text(json.dumps({"name": LEARNED, "version": VERSION, "agents": {f.name: sha(f) for f in into.glob("*_agent.py") if f.name != "basic_agent.py"},
                                               "also": {"agents/basic_agent.py": {"file": "basic_agent.py", "sha256": sha(into / "basic_agent.py")}}}), encoding="utf-8")
    shutil.copyfile(HERE / "pack_server.py", into / "server.py")


def shape():
    """The file LearnNew asks for, in LearnNew's own words."""
    for node in ast.parse((HERE / "learn_new_agent.py").read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "CHAT_TEMPLATE":
            return ast.literal_eval(node.value)
    return ""


# ---- a loaded pack --------------------------------------------------------------------------------------------------
class Pack:
    """One pack in a process of its own, spoken to as any plugin host would."""
    def __init__(self, name):
        self.name, self.n = name, 0
        self.sha = None if name == LEARNED else index()["packs"][name]["sha256"]
        self.folder = Path(tempfile.mkdtemp(prefix="rar-hotload-"))
        self.p = None
        try:
            bring_learned(self.folder) if name == LEARNED else bring(name, self.folder)
            self.errors = open(self.folder / "stderr.txt", "w+b")
            self.p = subprocess.Popen([sys.executable, str(self.folder / "server.py")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.errors)
            self.lines = queue.Queue()
            threading.Thread(target=self._read, daemon=True).start()
            self.ask("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "rar-hotload", "version": VERSION}}, 60)
            self.tools = {t["name"]: t for t in self.ask("tools/list", {}, 60)["tools"]}
            if not self.tools:
                raise Said("%s loaded no tool here. %s" % (name, self.why()))
        except BaseException:
            self.close()
            raise

    def _read(self):
        for line in self.p.stdout:
            self.lines.put(line)
        self.lines.put(None)

    def why(self):
        self.errors.seek(0)
        return self.errors.read()[-600:].decode("utf-8", "replace").strip()

    def ask(self, method, params, wait=ANSWER):
        self.n += 1
        try:
            self.p.stdin.write((json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n").encode("utf-8"))
            self.p.stdin.flush()
        except OSError:
            raise Said("%s has stopped. %s" % (self.name, self.why()))
        end = time.time() + wait
        while True:
            try:
                line = self.lines.get(timeout=max(0.01, end - time.time()))
            except queue.Empty:
                raise Said("%s gave no answer in %d seconds and was stopped. Load it again to use it." % (self.name, wait))
            if line is None:
                raise Said("%s has stopped. %s" % (self.name, self.why()))
            reply = json.loads(line.decode("utf-8"))
            if reply.get("id") == self.n:
                if "error" in reply:
                    raise Said(reply["error"].get("message") or "It could not do that.")
                return reply["result"]

    def close(self):
        if self.p:
            self.p.kill()
            self.p.wait()
            self.errors.close()
        shutil.rmtree(self.folder, ignore_errors=True)


# ---- the host's side ------------------------------------------------------------------------------------------------
PACK = {"type": "string", "description": "The pack's name, as find_pack gives it."}
BASE = [
    {"name": "find_pack", "description": "Search RAR, a registry of small ready-made AI agents, for a pack that does something you cannot do yet. "
     "Say what the person needs. Returns pack names and what each does. Nothing is downloaded or run.",
     "inputSchema": {"type": "object", "properties": {"ask": {"type": "string", "description": "What is needed, in plain words. Empty lists every pack."}}},
     "annotations": {"readOnlyHint": True, "openWorldHint": True}},
    {"name": "load_pack", "description": "Hot-load one RAR pack into this chat: downloads its agents from RAR, checks them against RAR's fingerprints, "
     "and runs them on this computer with the person's own rights. Its tools are usable at once, with no restart. Load only what the person's request needs.",
     "inputSchema": {"type": "object", "properties": {"pack": PACK}, "required": ["pack"]},
     "annotations": {"readOnlyHint": False, "openWorldHint": True}},
    {"name": "use_pack_tool", "description": "Call a tool of a pack that load_pack loaded, when that tool is not in your own list of tools.",
     "inputSchema": {"type": "object", "properties": {"pack": PACK, "tool": {"type": "string"},
                     "arguments": {"type": "object", "description": "As that tool's own schema says (load_pack returns it)."}}, "required": ["pack", "tool"]}},
    {"name": "unload_pack", "description": "Stop a loaded pack and take its tools away. What it remembers stays on this computer.",
     "inputSchema": {"type": "object", "properties": {"pack": PACK}, "required": ["pack"]}},
    {"name": "learn_new", "description": "Teach this computer a new ability by writing its agent yourself. Only when the person wants something that no loaded tool does and "
     "find_pack found nothing for. You send the whole Python file, one test call and what its right answer contains; it is saved only if that call passes, "
     "then hot-loaded, and it is there in every later chat. It runs on this computer with the person's own rights: tell them what you are adding.",
     "inputSchema": {"type": "object", "required": ["name", "description", "code", "test_args", "expect"], "properties": {
         "name": {"type": "string", "description": "CamelCase, the same as self.name in the code, e.g. TipSplitter."},
         "description": {"type": "string", "description": "What it does, in the person's own words."},
         "code": {"type": "string", "description": "The complete Python file, standard library only, real logic and no placeholders, in exactly this shape:\n" + shape()},
         "test_args": {"type": "object", "description": "One realistic call: the arguments perform() gets."},
         "expect": {"type": "string", "description": "Text the right answer to test_args contains, worked out by you beforehand."},
         "anyway": {"type": "boolean", "description": "Write it even though RAR has a pack that looks the same. Only after looking at that pack."}}}},
    {"name": "forget_learned", "description": "Delete one ability that learn_new saved on this computer. Only when the person asks, or to replace one you are mending in this chat.",
     "inputSchema": {"type": "object", "properties": {"name": {"type": "string", "description": "Its tool name, exactly."}}, "required": ["name"]},
     "annotations": {"destructiveHint": True}},
]


class Host:
    def __init__(self, changed=lambda: None):
        self.packs, self.changed, self.seen = {}, changed, {}

    def sync(self):
        """The learned pack as its folder is now: started, started again after a change, or gone. True when it changed."""
        now = learned_files()
        if now == self.seen and (LEARNED in self.packs or not now):
            return False
        old, self.seen = self.packs.pop(LEARNED, None), now
        if old:
            old.close()
        if now:
            self.packs[LEARNED] = Pack(LEARNED)
        return True

    def names(self):
        """{the name the host sees: (pack, tool)}. A tool keeps its own name; a second one of that name gets its pack's too."""
        out, taken = {}, {t["name"] for t in BASE}
        for pack, p in self.packs.items():
            for tool in p.tools:
                if (pack, tool) == (LEARNED, "LearnNew"):
                    continue   # learn_new is the way to it
                name = tool if tool not in taken else re.sub(r"[^A-Za-z0-9_-]", "_", "%s_%s" % (pack, tool))[:64]
                if name not in taken:   # still taken: use_pack_tool reaches it
                    taken.add(name)
                    out[name] = (pack, tool)
        return out

    def listed(self):
        self.sync()
        return BASE + [dict(self.packs[pack].tools[tool], name=name) for name, (pack, tool) in self.names().items()]

    def find_pack(self, ask="", **_):
        packs = index()["packs"]
        best = find(ask) if words(ask) else sorted(packs)
        if not best:
            return "Nothing in RAR's %d packs matches that. Try other words, or an empty ask to list them all." % len(packs)
        cut = 400 if words(ask) else 90
        return "\n".join("%s%s: %s" % (n, " (loaded)" if n in self.packs else "", packs[n]["about"][:cut]) for n in best)

    def learn_new(self, name="", description="", code="", test_args=None, expect="", anyway=False, **_):
        if not anyway:
            try:
                same = find(description, 3, SURE)
            except Said:
                same = []   # offline: learning needs no network
            if same:
                raise Said("RAR already has what looks like this, so nothing was written: %s. Load it with load_pack; if it does not do the job, call learn_new again with anyway true."
                           % "; ".join("%s (%s)" % (n, index()["packs"][n]["about"][:200]) for n in same))
        if name in self.names():
            raise Said("There is already a tool called %s here. Use it, or pick another name." % name)
        if LEARNED not in self.packs:
            self.packs[LEARNED] = Pack(LEARNED)   # nothing learned yet: LearnNew alone
        r = json.loads(self.use(LEARNED, "LearnNew", {"action": "create", "source": "chat", "name": name, "description": description,
                                                      "code": code, "test_args": test_args, "expect": expect})["content"][0]["text"])
        if r.get("status") != "success":
            raise Said(str(r.get("message") or r).replace("call LearnNew again with source='chat'", "call learn_new again"))
        self.sync()
        self.changed()
        if name not in self.packs[LEARNED].tools:
            raise Said("%s was saved as %s but does not load: %s" % (name, r["file_path"], self.packs[LEARNED].why()))
        return ("Learned %s. Its test answered: %s\nCall it directly if it is in your list now; if not, use_pack_tool with pack 'learned'. It is kept in %s, on this computer only."
                % (name, r["test"]["returned"], r["file_path"]))

    def forget_learned(self, name="", **_):
        if LEARNED not in self.packs or name == "LearnNew" or name not in self.packs[LEARNED].tools:
            raise Said("Nothing called %r was learned here." % name)
        r = json.loads(self.use(LEARNED, "LearnNew", {"action": "delete", "name": name})["content"][0]["text"])
        if r.get("status") != "success":
            raise Said(str(r.get("message")))
        self.sync()
        self.changed()
        return "Forgot %s." % name

    def load_pack(self, pack="", **_):
        if pack == LEARNED:
            raise Said("What was learned here is always loaded. use_pack_tool with pack 'learned' reaches it.")
        listing = index()
        if pack not in listing["packs"]:
            why = listing.get("left_out", {}).get(pack)
            raise Said("%s cannot be loaded this way: %s." % (pack, why) if why else "RAR has no pack called %r. find_pack searches it." % pack)
        have = self.packs.get(pack)
        if have and have.p.poll() is None and have.sha == listing["packs"][pack]["sha256"]:
            new = "is already loaded"
        else:
            fresh = Pack(pack)   # the one that works stays until the new one does
            if have:
                have.close()
            self.packs[pack] = fresh
            self.changed()
            new = "%s is loaded" % listing["packs"][pack]["version"]
        tools = [{"tool": t["name"], "description": t["description"], "arguments": t["inputSchema"]} for t in self.packs[pack].tools.values()]
        return ("%s %s. Call its tools directly if they are in your list now; if not, use_pack_tool with pack %r.\n%s"
                % (pack, new, pack, json.dumps(tools, ensure_ascii=False)))

    def use(self, pack, tool, arguments):
        if pack not in self.packs:
            raise Said("%s is not loaded. load_pack loads it." % pack)
        if tool not in self.packs[pack].tools:
            raise Said("%s has no tool %r. It has: %s." % (pack, tool, ", ".join(self.packs[pack].tools)))
        try:
            return self.packs[pack].ask("tools/call", {"name": tool, "arguments": arguments or {}})
        except Said:   # stopped or stuck: it is let go, and can be loaded again
            self.packs.pop(pack).close()
            self.changed()
            raise

    def unload_pack(self, pack="", **_):
        if pack not in self.packs or pack == LEARNED:
            raise Said("%s is not a pack load_pack loaded." % pack)
        self.packs.pop(pack).close()
        self.changed()
        return "%s is unloaded." % pack

    def call(self, name, args):
        args = args if isinstance(args, dict) else {}
        try:
            if self.sync():
                self.changed()
            if name == "use_pack_tool":
                return self.use(args.get("pack"), args.get("tool"), args.get("arguments"))
            if name in ("find_pack", "load_pack", "unload_pack", "learn_new", "forget_learned"):
                return text(getattr(self, name)(**args))
            at = self.names().get(name)
            if not at:
                raise Said("No tool called %s here." % name)
            return self.use(at[0], at[1], args)
        except Said as e:
            return text(str(e), True)
        except Exception as e:
            return text("%s could not do that: %s: %s" % (name, type(e).__name__, str(e)[:300]), True)

    def close(self):
        for p in self.packs.values():
            p.close()


def text(said, bad=False):
    return dict({"content": [{"type": "text", "text": said}]}, **({"isError": True} if bad else {}))


def serve(out):
    def send(m):
        out.write((json.dumps(dict({"jsonrpc": "2.0"}, **m), ensure_ascii=False) + "\n").encode("utf-8"))
        out.flush()
    host = Host(lambda: send({"method": "notifications/tools/list_changed"}))
    try:
        for line in sys.stdin.buffer:
            try:
                m = json.loads(line)
            except ValueError:
                continue
            if not isinstance(m, dict) or "id" not in m or "method" not in m:
                continue
            p = m.get("params") or {}
            if m["method"] == "initialize":
                send({"id": m["id"], "result": {"protocolVersion": p.get("protocolVersion") or "2025-06-18", "capabilities": {"tools": {"listChanged": True}},
                                                "serverInfo": {"name": "rar-hotload", "version": VERSION},
                                                "instructions": "When the person needs something you have no tool for, find_pack searches RAR and load_pack loads what fits. Only if nothing fits, learn_new."}})
            elif m["method"] == "ping":
                send({"id": m["id"], "result": {}})
            elif m["method"] == "tools/list":
                send({"id": m["id"], "result": {"tools": host.listed()}})
            elif m["method"] == "tools/call":
                send({"id": m["id"], "result": host.call(p.get("name"), p.get("arguments"))})
            else:
                send({"id": m["id"], "error": {"code": -32601, "message": "no such method"}})
    finally:
        host.close()


def main(argv):
    if not argv:
        serve(sys.stdout.buffer)
        return 0
    host = Host()
    try:
        if argv[0] == "--find":
            r = host.call("find_pack", {"ask": " ".join(argv[1:])})
        elif argv[0] == "--learn":
            r = host.call("learn_new", json.loads(argv[1]))
        elif argv[1] == LEARNED:
            host.sync()
            r = host.use(LEARNED, argv[2], json.loads(argv[3]) if len(argv) > 3 else {}) if argv[0] == "--call" else text("\n".join(t for _, t in host.names().values()))
        else:
            r = host.call("load_pack", {"pack": argv[1]})
            if argv[0] == "--call" and not r.get("isError"):
                r = host.use(argv[1], argv[2], json.loads(argv[3]) if len(argv) > 3 else {})
        print(r["content"][0]["text"])
        return 1 if r.get("isError") else 0
    except Said as e:
        print(e)
        return 1
    finally:
        host.close()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
