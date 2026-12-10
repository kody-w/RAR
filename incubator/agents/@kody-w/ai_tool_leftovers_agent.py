"""AI tool leftovers: finds the copies and scratch folders that coding tools (Claude Code, Codex, Copilot, Aider,
Cursor, Gemini) leave in temp folders, and moves them to the Trash only with your yes.

Safety rules (each one is checked for each folder, and a folder that fails any rule is held back, never offered):
  * only folders in temp folders whose name shows a coding tool made them;
  * no app has the folder open now;
  * nobody changed anything in it for 3 days;
  * it is not on your keep list, and it has no ".tidy-keep" file in it;
  * if it is a git folder: nothing is unsaved and everything is already pushed upstream;
  * when the computer cannot tell, the answer is "keep it".
Clearing needs your own "yes" for the whole group, moves folders to the Trash or Recycle Bin (never deletes for
good), and re-checks every rule first. TIDY_OFFER_ONLY=1 makes it offer only and change nothing.

Standard library only. Run `python ai_tool_leftovers_agent.py` for its self-test. Made by KodySI.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/ai_tool_leftovers",
    "version": "1.0.0",
    "display_name": "AI tool leftovers",
    "description": "Finds folders that coding tools left in temp folders and moves them to the Trash, only with your yes.",
    "author": "KodySI",
    "tags": ["disk", "cleanup", "free_space", "coding_tools", "trash"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "platforms": ["rapp-brainstem"],
}

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name, self.metadata = name, metadata or {}

DAY = 86400
QUIET_DAYS = 3
TOOLS = (("claude", "Claude Code"), ("codex", "Codex"), ("copilot", "Copilot"), ("aider", "Aider"),
         ("cursor", "Cursor"), ("gemini", "Gemini"))


def _home():
    return os.environ.get("TIDY_ROOT") or os.path.expanduser("~")


def _state(name):
    d = os.path.join(_home(), ".tidy")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, name)


def _offer_only():
    return os.environ.get("TIDY_OFFER_ONLY") == "1"


def _temps():
    if os.environ.get("TIDY_TEMP"):
        return [os.environ["TIDY_TEMP"]]
    if os.name == "nt":
        return [os.path.join(_home(), "AppData", "Local", "Temp")]
    out = []
    for t in (tempfile.gettempdir(), "/private/tmp", "/tmp"):
        if os.path.isdir(t) and os.path.realpath(t) not in [os.path.realpath(x) for x in out]:
            out.append(t)
    return out


def tool_of(name):
    n = name.lower()
    for key, tool in TOOLS:
        if n.startswith(key) or ("-%s-" % key) in n or ("%s-" % key) in n:
            return tool
    return None


def _keep_list():
    try:
        return json.load(open(_state("keep.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return []


def kept(p):
    if os.path.exists(os.path.join(p, ".tidy-keep")):
        return True
    rp = os.path.realpath(p)
    return any(rp == os.path.realpath(k) or rp.startswith(os.path.realpath(k) + os.sep) for k in _keep_list())


def git_safe(p):
    """True: all saved and pushed. False: unsaved or unpushed work (or git cannot tell). None: not a git folder."""
    if not os.path.exists(os.path.join(p, ".git")):
        return None
    git = shutil.which("git")
    if not git:
        return False
    try:
        st = subprocess.run([git, "-C", p, "status", "--porcelain"], capture_output=True, text=True, timeout=30)
        if st.returncode != 0 or st.stdout.strip():
            return False
        ahead = subprocess.run([git, "-C", p, "rev-list", "@{u}..HEAD"], capture_output=True, text=True, timeout=30)
        return ahead.returncode == 0 and not ahead.stdout.strip()   # no upstream: its work is not pushed
    except (OSError, subprocess.SubprocessError):
        return False


def open_now(p):
    """True when an app has something in the folder open. When it cannot tell, it says True (keep it)."""
    if os.name == "nt":
        probe = p + ".tidy-check"
        try:
            os.rename(p, probe)
        except OSError:
            return True
        try:
            os.rename(probe, p)
        except OSError:
            return True
        return False
    lsof = shutil.which("lsof") or ("/usr/sbin/lsof" if os.path.exists("/usr/sbin/lsof") else None)
    if not lsof:
        return True
    try:
        out = subprocess.run([lsof, "-t", "+D", p], capture_output=True, text=True, timeout=60)
        return bool(out.stdout.strip())
    except (OSError, subprocess.SubprocessError):
        return True


def newest_change(p, limit=10.0):
    try:
        newest = os.lstat(p).st_mtime
    except OSError:
        return time.time()
    stop = time.time() + limit
    for dp, dns, fns in os.walk(p, onerror=lambda e: None):
        dns[:] = [d for d in dns if d != ".git" and not os.path.islink(os.path.join(dp, d))]
        for x in dns + fns:
            try:
                newest = max(newest, os.lstat(os.path.join(dp, x)).st_mtime)
            except OSError:
                pass
        if time.time() > stop:
            return time.time()   # too big to look at in time: treated as just changed
    return newest


def size_of(p, limit=20.0):
    total, stop = 0, time.time() + limit
    for dp, dns, fns in os.walk(p, onerror=lambda e: None):
        dns[:] = [d for d in dns if not os.path.islink(os.path.join(dp, d))]
        for f in fns:
            try:
                total += os.lstat(os.path.join(dp, f)).st_size
            except OSError:
                pass
        if time.time() > stop:
            break
    return total


def size_words(n):
    if n >= 1e8:
        return "%s gigabytes" % round(n / 1e9, 1)
    if n >= 1e6:
        return "%d megabytes" % round(n / 1e6)
    return "less than 1 megabyte"


def check(p, tool, quiet_days=QUIET_DAYS):
    """None when the folder is safe to offer, else the plain reason it is held back."""
    days = int((time.time() - newest_change(p)) / DAY)
    if days < quiet_days:
        return "changed in the last %d days" % quiet_days
    if kept(p):
        return "on your keep list"
    g = git_safe(p)
    if g is False:
        return "has unsaved or unpushed work"
    if open_now(p):
        return "an app has it open"
    return None


def find(quiet_days=QUIET_DAYS):
    items, held = [], []
    for t in _temps():
        try:
            names = os.listdir(t)
        except OSError:
            continue
        for name in names:
            p = os.path.join(t, name)
            tool = tool_of(name)
            if not tool or os.path.islink(p) or not os.path.isdir(p):
                continue
            why_not = check(p, tool, quiet_days)
            if why_not:
                held.append({"path": p, "tool": tool, "why": why_not})
                continue
            days = int((time.time() - newest_change(p)) / DAY)
            pushed = git_safe(p) is True
            why = ("A copy left by %s, unchanged for %d days. Everything in it is already pushed." if pushed
                   else "A scratch folder left by %s, unchanged for %d days. No app has it open.") % (tool, days)
            items.append({"path": p, "tool": tool, "bytes": size_of(p), "days": days, "why": why})
    items.sort(key=lambda i: -i["bytes"])
    by_tool = {}
    for i in items:
        by_tool[i["tool"]] = by_tool.get(i["tool"], 0) + i["bytes"]
    most = max(by_tool, key=by_tool.get) if by_tool else None
    return {"items": items, "bytes": sum(i["bytes"] for i in items), "held_back": held, "fills_most": most}


def offer(quiet_days=QUIET_DAYS):
    r = find(quiet_days)
    json.dump({"at": time.time(), "items": [i["path"] for i in r["items"]]}, open(_state("leftovers-offer.json"), "w"))
    if not r["items"]:
        line = "I found no coding tool leftovers that are safe to clear."
        if r["held_back"]:
            line += " I held back %d folders that are recent, kept, in use or not pushed." % len(r["held_back"])
        return dict(r, ok=True, line=line)
    rows = ["  %s (%s) %s" % (os.path.basename(i["path"]), size_words(i["bytes"]), i["why"]) for i in r["items"][:5]]
    bin_ = "the Recycle Bin" if os.name == "nt" else "the Trash"
    line = ("Coding tool leftovers: about %s.\n%s\n" % (size_words(r["bytes"]), "\n".join(rows)) +
            ("%s leaves the most of these. Its settings can stop it at the source.\n" % r["fills_most"]) +
            "Say yes, and I move them to %s, so you can put them back." % bin_)
    return dict(r, ok=True, line=line)


def to_trash(p):
    """Moves one folder to the Trash or Recycle Bin. Never deletes for good. True when it went."""
    if sys.platform == "darwin":
        t = os.path.join(_home(), ".Trash")
        os.makedirs(t, exist_ok=True)
        dst = os.path.join(t, os.path.basename(p))
        if os.path.exists(dst):
            dst += " %d" % int(time.time())
        try:
            shutil.move(p, dst)
            return True
        except OSError:
            return False
    if os.name == "nt":
        try:
            import ctypes
            from ctypes import wintypes

            class OP(ctypes.Structure):
                _fields_ = [("hwnd", wintypes.HWND), ("wFunc", wintypes.UINT), ("pFrom", wintypes.LPCWSTR),
                            ("pTo", wintypes.LPCWSTR), ("fFlags", ctypes.c_uint16),
                            ("fAnyOperationsAborted", wintypes.BOOL), ("hNameMappings", ctypes.c_void_p),
                            ("lpszProgressTitle", wintypes.LPCWSTR)]
            op = OP(None, 3, os.path.abspath(p) + "\0", None, 0x0040 | 0x0010 | 0x0004 | 0x0400, False, None, None)
            return ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op)) == 0 and not os.path.exists(p)
        except Exception:
            return False
    # Linux: the freedesktop Trash in the home folder
    t = os.path.join(os.environ.get("XDG_DATA_HOME") or os.path.join(_home(), ".local", "share"), "Trash")
    try:
        os.makedirs(os.path.join(t, "files"), exist_ok=True)
        os.makedirs(os.path.join(t, "info"), exist_ok=True)
        name = os.path.basename(p)
        if os.path.exists(os.path.join(t, "files", name)):
            name += ".%d" % int(time.time())
        with open(os.path.join(t, "info", name + ".trashinfo"), "w", encoding="utf-8") as f:
            f.write("[Trash Info]\nPath=%s\nDeletionDate=%s\n" % (os.path.abspath(p), time.strftime("%Y-%m-%dT%H:%M:%S")))
        shutil.move(p, os.path.join(t, "files", name))
        return True
    except OSError:
        return False


def clear(yes="", quiet_days=QUIET_DAYS):
    if _offer_only():
        return {"ok": False, "state": "offer_only", "line": "I only show what I could free here. I changed nothing."}
    if str(yes).strip().lower() != "yes":
        return {"ok": False, "state": "needs_yes", "line": "I need your own yes for this group first. I changed nothing."}
    try:
        o = json.load(open(_state("leftovers-offer.json"), encoding="utf-8"))
    except (OSError, ValueError):
        o = {}
    if not o.get("items") or time.time() - o.get("at", 0) > DAY:
        return {"ok": False, "state": "not_offered", "line": "Ask me to look first, then say yes. I changed nothing."}
    moved, left = 0, 0
    for p in o["items"]:
        if not os.path.isdir(p) or not tool_of(os.path.basename(p)) or check(p, tool_of(os.path.basename(p)), quiet_days):
            left += 1   # every rule is checked again right before the move
            continue
        if to_trash(p):
            moved += 1
        else:
            left += 1
    bin_ = "the Recycle Bin" if os.name == "nt" else "the Trash"
    with open(_state("log.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "what": "ai-leftovers", "moved": moved, "left": left}) + "\n")
    line = "I moved %d folders to %s, so you can put them back." % (moved, bin_)
    if left:
        line += " I left %d that changed, are kept or are in use now." % left
    return {"ok": moved > 0 or left == 0, "moved": moved, "left": left, "line": line}


def keep(path):
    ks = _keep_list()
    p = os.path.abspath(os.path.expanduser(path))
    if p not in ks:
        ks.append(p)
    json.dump(ks, open(_state("keep.json"), "w", encoding="utf-8"), indent=1)
    return {"ok": True, "line": "I keep that folder, and I never offer it again."}


class AIToolLeftoversAgent(BasicAgent):
    def __init__(self):
        self.name = "AIToolLeftovers"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"] + " look lists them; clear moves them after the person says yes; "
                           "keep never offers a folder again.",
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["look", "clear", "keep"]},
                "path": {"type": "string", "description": "keep: the folder to keep."},
                "yes": {"type": "string", "description": "clear: the person's own 'yes'. Never fill this in for them."}},
                "required": []},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, action="look", **kwargs):
        if action == "look":
            r = offer()
        elif action == "clear":
            r = clear(kwargs.get("yes", ""))
        elif action == "keep":
            r = keep(kwargs.get("path") or "")
        else:
            r = {"ok": False, "line": "Ask me to look for coding tool leftovers."}
        return json.dumps(r)


def self_test():
    """Builds a test home and temp folder, then checks every rule. Touches nothing else."""
    home = tempfile.mkdtemp(prefix="leftovers-home-")
    temp = os.path.join(home, "tmp")
    os.makedirs(temp)
    os.environ.update({"TIDY_ROOT": home, "TIDY_TEMP": temp})
    os.environ.pop("TIDY_OFFER_ONLY", None)
    old = time.time() - 10 * DAY

    def folder(name, age=old, marker=False):
        p = os.path.join(temp, name)
        os.makedirs(p)
        with open(os.path.join(p, "f.bin"), "wb") as f:
            f.write(b"\0" * 2_000_000)
        if marker:
            open(os.path.join(p, ".tidy-keep"), "w").close()
        for dp, dns, fns in os.walk(p):
            for x in dns + fns:
                os.utime(os.path.join(dp, x), (age, age))
        os.utime(p, (age, age))
        return p

    safe = folder("claude-scratch-1")
    recent = folder("codex-work", age=time.time())
    marked = folder("copilot-copy", marker=True)
    other = folder("photos-backup")
    listed = folder("aider-run")
    keep(listed)
    unpushed = None
    if shutil.which("git"):
        unpushed = folder("gemini-clone")
        q = lambda *a: subprocess.run(["git", "-C", unpushed] + list(a), capture_output=True)
        q("init", "-q"); q("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x")
        for dp, dns, fns in os.walk(unpushed):
            for x in dns + fns:
                os.utime(os.path.join(dp, x), (old, old))
        os.utime(unpushed, (old, old))
    a = AIToolLeftoversAgent()
    r = json.loads(a.perform("look"))
    paths = [i["path"] for i in r["items"]]
    can_lsof = os.name == "nt" or shutil.which("lsof") or os.path.exists("/usr/sbin/lsof")
    if can_lsof:
        assert paths == [safe], r
    else:
        assert paths == [], r   # cannot tell if in use: keep everything
    held = {os.path.basename(h["path"]): h["why"] for h in r["held_back"]}
    assert held["codex-work"].startswith("changed") and held["copilot-copy"] == "on your keep list", held
    assert held["aider-run"] == "on your keep list" and "photos-backup" not in held, held
    if unpushed:
        assert held["gemini-clone"] == "has unsaved or unpushed work", held
    assert json.loads(a.perform("clear", yes="no"))["state"] == "needs_yes" and os.path.isdir(safe)
    os.environ["TIDY_OFFER_ONLY"] = "1"
    assert json.loads(a.perform("clear", yes="yes"))["state"] == "offer_only" and os.path.isdir(safe)
    os.environ.pop("TIDY_OFFER_ONLY")
    c = json.loads(a.perform("clear", yes="yes"))
    if can_lsof:
        assert c["moved"] == 1 and not os.path.exists(safe), c
    for p in (recent, marked, other, listed) + ((unpushed,) if unpushed else ()):
        assert os.path.isdir(p), p
    shutil.rmtree(home, ignore_errors=True)
    return "ok: offered only the safe folder, held back recent and kept ones, cleared nothing without a yes"


if __name__ == "__main__":
    print(self_test())
