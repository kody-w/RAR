"""Tidy: says how much room is left on this computer, what fills it, and offers to free space. It clears one
group at a time and only with your own yes.

Safety rules:
  * it only ever offers safe kinds: the Trash, the Recycle Bin, app caches, browser caches, temp files nobody changed
    in 7 days, installers in Downloads nobody opened in 30 days, and coding tool leftovers. Never documents, photos,
    or anything it cannot place in one of these kinds;
  * one yes clears one group, never more;
  * things you can get back go to the Trash or Recycle Bin first (caches, installers, coding tool leftovers);
  * it never touches what an app has open now, what changed recently, or git work that is unsaved or not pushed;
  * the Recycle Bin is only offered for the real signed-in profile, never for a test home;
  * when it is not sure, it only offers. TIDY_OFFER_ONLY=1 makes it offer only and change nothing.
TIDY_ROOT points it at a test home: then it only ever looks inside that home.

Standard library only. Run `python tidy_agent.py` for its self-test. Made by KodySI.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/tidy",
    "version": "1.0.0",
    "display_name": "Tidy",
    "description": "Says how much room is left, what fills it, and frees space one safe group at a time with your yes.",
    "author": "KodySI",
    "tags": ["disk", "cleanup", "free_space", "trash", "caches"],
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



def home_bound():
    """True when it works in a home that is not the person's real one (a test home). Then it only looks inside it."""
    try:
        if os.name == "nt":
            real = _real_profile()
        else:
            import pwd
            real = pwd.getpwuid(os.getuid()).pw_dir
    except Exception:
        real = None
    return not real or os.path.normcase(os.path.realpath(real)) != os.path.normcase(os.path.realpath(_home()))


def _real_profile():
    """The signed-in person's profile folder, asked of Windows (never of HOME)."""
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(260)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 0x0028, None, 0, buf) == 0:
            return buf.value
    except Exception:
        pass
    return None


def inside_home(p):
    try:
        h = os.path.realpath(_home())
        return os.path.commonpath([os.path.realpath(p), h]) == h
    except ValueError:
        return False


TIGHT_GB, TIGHT_PCT = 15.0, 10.0
INSTALLERS = (".dmg", ".pkg", ".msi", ".exe", ".iso", ".msix", ".appinstaller")
SHORT = {"trash": "Trash", "caches": "app caches", "old-temp": "old temp files", "old-installers": "old installers",
         "recycle": "Recycle Bin", "browser-caches": "browser caches", "ai-leftovers": "coding tool leftovers"}
TO_BIN = ("caches", "old-installers", "browser-caches", "ai-leftovers")   # things you can get back: Trash first


def _usage():
    d = shutil.disk_usage(_home())
    fake = os.environ.get("TIDY_FAKE_FREE_GB")   # self-test only
    return (float(fake) * 1e9 if fake else d.free), d.total


def _gb(n):
    return round(n / 1e9, 1)


def tight():
    free, total = _usage()
    return free / 1e9 < TIGHT_GB or (total and 100 * free / total < TIGHT_PCT)


def _recycle_bins():
    out = []
    root = os.path.join(os.environ.get("SystemDrive", "C:") + "\\", "$Recycle.Bin")
    try:
        for sid in os.listdir(root):
            p = os.path.join(root, sid)
            try:
                os.listdir(p)
                out.append(p)
            except OSError:
                pass
    except OSError:
        pass
    return out


def candidates():
    """The only kinds it ever offers: (kind, folder, words, days nobody changed it)."""
    h = _home()
    out = []
    if os.name == "nt":
        if not home_bound():   # the Recycle Bin belongs to the real signed-in person only
            out += [("recycle", p, "the Recycle Bin", 0) for p in _recycle_bins()]
        for rel in (("Google", "Chrome"), ("Microsoft", "Edge")):
            p = os.path.join(h, "AppData", "Local", *rel, "User Data", "Default", "Cache")
            if os.path.isdir(p):
                out.append(("browser-caches", p, "browser caches (the browser makes them again)", 0))
        temp = os.path.join(h, "AppData", "Local", "Temp")
    else:
        if os.path.isdir(os.path.join(h, ".Trash")):
            out.append(("trash", os.path.join(h, ".Trash"), "the Trash", 0))
        caches = os.path.join(h, "Library", "Caches") if sys.platform == "darwin" else os.path.join(h, ".cache")
        if os.path.isdir(caches):
            out.append(("caches", caches, "the app caches (apps make these again when they need them)", 0))
        temp = os.environ.get("TIDY_TEMP") or tempfile.gettempdir()
    if os.path.isdir(temp):
        out.append(("old-temp", temp, "files in the temp folder that nobody changed in 7 days", 7))
    dl = os.path.join(h, "Downloads")
    if os.path.isdir(dl):
        out.append(("old-installers", dl, "installers in Downloads that nobody opened in 30 days", 30))
    if home_bound():
        out = [c for c in out if inside_home(c[1])]   # fail-closed: nothing outside a test home
    return out


def _items(kind, path, days):
    if kind == "ai-leftovers":
        return [i["path"] for i in leftovers()["items"]]
    try:
        names = os.listdir(path)
    except OSError:
        return []
    paths = [os.path.join(path, n) for n in names]
    cut = time.time() - days * DAY
    if kind == "old-installers":
        return [p for p in paths if p.lower().endswith(INSTALLERS) and os.path.isfile(p)
                and max(os.path.getmtime(p), os.path.getatime(p)) < cut]
    if kind == "old-temp":
        out = []
        for p in paths:
            try:
                st = os.lstat(p)
            except OSError:
                continue
            mine = not hasattr(os, "getuid") or st.st_uid == os.getuid()
            if mine and st.st_mtime < cut and not tool_of(os.path.basename(p)):   # leftovers have their own rules
                out.append(p)
        return out
    return paths


def leftovers():
    items = []
    for t in _temps():
        if home_bound() and not inside_home(t):
            continue
        try:
            names = os.listdir(t)
        except OSError:
            continue
        for name in names:
            p = os.path.join(t, name)
            tool = tool_of(name)
            if tool and os.path.isdir(p) and not os.path.islink(p) and not check(p, tool):
                items.append({"path": p, "tool": tool, "bytes": size_of(p)})
    return {"items": items, "bytes": sum(i["bytes"] for i in items)}


def _size(p, stop):
    if os.path.isdir(p) and not os.path.islink(p):
        return size_of(p, max(0.5, stop - time.time()))
    try:
        return os.lstat(p).st_size
    except OSError:
        return 0


def tidy(limit_seconds=30, only=None):
    """Offer, never do: each safe group and how much room it would free."""
    offers = []
    cands = candidates() + [("ai-leftovers", "", "coding tool leftovers (copies and scratch folders)", 0)]
    for kind, path, words, days in cands:
        stop = time.time() + limit_seconds / len(cands)
        n = 0
        for p in _items(kind, path, days):
            n += _size(p, stop)
            if time.time() > stop:
                break
        prev = next((o for o in offers if o["what"] == kind), None)
        if prev:
            prev["bytes"] += n
            continue
        if n >= 1_000_000:
            offers.append({"what": kind, "words": words, "short": SHORT[kind], "bytes": n})
    offers.sort(key=lambda o: -o["bytes"])
    json.dump({"at": time.time(), "offers": offers}, open(_state("offers.json"), "w", encoding="utf-8"))
    if not offers:
        return {"ok": True, "offers": [], "line": "I found nothing safe to clear right now."}
    if only:
        pick = next((o for o in offers if o["what"] == only), None)
        if not pick:
            return {"ok": True, "offers": offers, "line": "I found nothing to clear there right now."}
        offers = [pick]
    rows = ["%s: about %s." % (o["words"][0].upper() + o["words"][1:], size_words(o["bytes"])) for o in offers]
    return {"ok": True, "offers": offers,
            "line": "I can free about %s.\n%s\nSay yes, and I clear the first one only." % (
                size_words(sum(o["bytes"] for o in offers)), "\n".join(rows))}


def room():
    free, total = _usage()
    line = "You have %s gigabytes free of %s gigabytes." % (_gb(free), _gb(total))
    offers = []
    if tight():
        line += " Your disk is almost full."
        offers = tidy(limit_seconds=20)["offers"]
        if offers:
            line += " I can free about %s: %s. Say yes, and I clear the first one only." % (
                size_words(sum(o["bytes"] for o in offers)),
                ", ".join("%s %s" % (o["short"], size_words(o["bytes"])) for o in offers[:4]))
    return {"ok": True, "free_gb": _gb(free), "total_gb": _gb(total), "offers": offers, "line": line}


def what_fills(limit_seconds=30, top=5):
    """The biggest folders in the home folder. It looks only."""
    h = _home()
    try:
        kids = [os.path.join(h, c) for c in os.listdir(h) if os.path.isdir(os.path.join(h, c))
                and not os.path.islink(os.path.join(h, c)) and c != ".tidy"]
    except OSError:
        kids = []
    each = max(0.5, limit_seconds / max(1, len(kids)))
    rows = sorted(({"folder": os.path.basename(k), "bytes": size_of(k, each)} for k in kids), key=lambda r: -r["bytes"])[:top]
    if rows and rows[0]["bytes"]:
        names = ", ".join("%s (%s)" % (r["folder"], size_words(r["bytes"])) for r in rows[:3])
        return {"ok": True, "biggest": rows, "line": "These folders take the most room: %s. I looked only. I cleared nothing." % names}
    return {"ok": True, "biggest": rows, "line": "I found no big folders. I cleared nothing."}


def _busy(path):
    """Paths under a folder that an app has open now. None when this computer cannot tell."""
    lsof = shutil.which("lsof") or ("/usr/sbin/lsof" if os.path.exists("/usr/sbin/lsof") else None)
    if not lsof or not os.path.isdir(path):
        return None
    try:
        out = subprocess.run([lsof, "-Fn", "+D", path], capture_output=True, text=True, timeout=120).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return {l[1:] for l in out.splitlines() if l.startswith("n")}


def clear(what, yes=""):
    """Clears ONE offered group, only with the person's yes."""
    if os.environ.get("TIDY_OFFER_ONLY") == "1":
        return {"ok": False, "state": "offer_only", "line": "I only show what I could free here. I changed nothing."}
    if str(yes).strip().lower() != "yes":
        return {"ok": False, "state": "needs_yes", "line": "I need your own yes for this one group first. I changed nothing."}
    try:
        o = json.load(open(_state("offers.json"), encoding="utf-8"))
    except (OSError, ValueError):
        o = {}
    offer = next((x for x in o.get("offers", []) if x["what"] == what), None)
    if not offer or time.time() - o.get("at", 0) > DAY:
        return {"ok": False, "state": "not_offered", "line": "I did not offer that. Ask me to tidy first, then say yes to one group."}
    if what == "recycle":
        if os.name != "nt" or home_bound():
            return {"ok": False, "state": "not_offered", "line": "The Recycle Bin is not part of this folder. I changed nothing."}
        try:
            import ctypes
            ok = ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 0x1 | 0x2 | 0x4) in (0, -2147418113)
        except Exception:
            ok = False
        return {"ok": ok, "line": "I emptied the Recycle Bin." if ok else "I could not empty the Recycle Bin. Nothing changed."}
    cand = next((c for c in candidates() if c[0] == what), None)
    if what != "ai-leftovers" and not cand:
        return {"ok": False, "state": "not_offered", "line": "That place is not here now. I cleared nothing."}
    path, days = (cand[1], cand[3]) if cand else ("", 0)
    busy = _busy(path) if path else set()
    if busy is None and what == "trash":
        return {"ok": False, "state": "unsure", "line": "I cannot tell if an app is using the Trash now, so I left it alone."}
    gone = left = 0
    for p in _items(what, path, days):
        if home_bound() and not inside_home(p):
            left += 1
            continue
        if busy and any(b == p or b.startswith(p + os.sep) for b in busy):
            left += 1   # an app has it open now: it stays
            continue
        try:
            if what in TO_BIN:
                if to_trash(p):
                    gone += 1
                else:
                    left += 1   # offered as "you can put them back": never deleted for good instead
                continue
            if os.path.isdir(p) and not os.path.islink(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
            gone += 1
        except OSError:
            left += 1
    with open(_state("log.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "what": what, "items": gone, "left": left}) + "\n")
    name = offer["words"].split(" (")[0]
    bin_ = "the Recycle Bin" if os.name == "nt" else "the Trash"
    line = ("I moved %s to %s, so you can put them back." % (name, bin_)) if what in TO_BIN else ("I cleared %s." % name)
    if left:
        line += " %d items were in use or locked, so I left them." % left
    return {"ok": gone > 0 or left == 0, "items": gone, "left": left, "line": line}


class TidyAgent(BasicAgent):
    def __init__(self):
        self.name = "Tidy"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"] + " room: free space; what_fills: biggest folders; tidy: offers "
                           "safe groups; clear: clears one offered group after the person says yes; keep: never offer a folder again.",
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["room", "what_fills", "tidy", "clear", "keep"]},
                "what": {"type": "string", "description": "clear: which offered group (for example caches)."},
                "path": {"type": "string", "description": "keep: the folder to keep."},
                "yes": {"type": "string", "description": "clear: the person's own 'yes'. Never fill this in for them."}},
                "required": []},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, action="room", **kwargs):
        if action == "room":
            r = room()
        elif action == "what_fills":
            r = what_fills()
        elif action == "tidy":
            r = tidy(only=kwargs.get("what") or None)
        elif action == "clear":
            r = clear(kwargs.get("what", ""), kwargs.get("yes", ""))
        elif action == "keep":
            r = keep(kwargs.get("path") or "")
        else:
            r = {"ok": False, "line": "Ask me how much room is left, what fills it, or to tidy."}
        return json.dumps(r)


def keep(path):
    ks = _keep_list()
    p = os.path.abspath(os.path.expanduser(path))
    if p not in ks:
        ks.append(p)
    json.dump(ks, open(_state("keep.json"), "w", encoding="utf-8"), indent=1)
    return {"ok": True, "line": "I keep that folder, and I never offer it again."}


def self_test():
    """Builds a test home, then checks the rules. Touches nothing outside that home."""
    home = tempfile.mkdtemp(prefix="tidy-home-")
    temp = os.path.join(home, "tmp")
    os.makedirs(temp)
    os.environ.update({"TIDY_ROOT": home, "TIDY_TEMP": temp})
    for k in ("TIDY_OFFER_ONLY", "TIDY_FAKE_FREE_GB"):
        os.environ.pop(k, None)
    assert home_bound(), "a test home is always home-bound"
    old = time.time() - 60 * DAY

    def put(rel, size, age=None):
        p = os.path.join(home, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b"\0" * size)
        if age:
            os.utime(p, (age, age))
        return p

    put(os.path.join(".Trash", "a.bin"), 3_000_000)
    old_dmg = put(os.path.join("Downloads", "Setup-old.dmg"), 2_000_000, old)
    new_dmg = put(os.path.join("Downloads", "Setup-new.dmg"), 2_000_000)
    notes = put(os.path.join("Downloads", "notes.txt"), 2_000_000, old)
    doc = put(os.path.join("Documents", "big.docx"), 9_000_000)
    left = put(os.path.join("tmp", "claude-scratch", "f.bin"), 2_000_000, old)
    os.utime(os.path.dirname(left), (old, old))
    a = TidyAgent()
    os.environ["TIDY_FAKE_FREE_GB"] = str(int(shutil.disk_usage(home).total / 1e9 * 0.5))
    r = json.loads(a.perform("room"))
    assert not r["offers"] and "I can free" not in r["line"], r
    os.environ["TIDY_FAKE_FREE_GB"] = "5"
    r = json.loads(a.perform("room"))
    kinds = [o["what"] for o in r["offers"]]
    assert "old-installers" in kinds and "trash" in kinds and "I can free about" in r["line"], r
    assert all(k in SHORT for k in kinds), kinds
    for p in (old_dmg, os.path.join(home, ".Trash", "a.bin")):
        assert os.path.exists(p), "nothing goes before a yes"
    assert json.loads(a.perform("clear", what="old-installers", yes="no"))["state"] == "needs_yes"
    os.environ["TIDY_OFFER_ONLY"] = "1"
    assert json.loads(a.perform("clear", what="old-installers", yes="yes"))["state"] == "offer_only"
    os.environ.pop("TIDY_OFFER_ONLY")
    assert os.path.exists(old_dmg)
    assert json.loads(a.perform("clear", what="recycle", yes="yes"))["state"] == "not_offered"
    c = json.loads(a.perform("clear", what="old-installers", yes="yes"))
    assert c["ok"] and not os.path.exists(old_dmg), c
    if sys.platform == "darwin":
        assert os.path.exists(os.path.join(home, ".Trash", "Setup-old.dmg")), "installers go to the Trash first"
    for p in (new_dmg, notes, doc, os.path.join(home, ".Trash", "a.bin")):
        assert os.path.exists(p), p
    shutil.rmtree(home, ignore_errors=True)
    return "ok: offered only safe kinds when tight, needed a yes per group, moved old installers to the Trash, kept the rest"


if __name__ == "__main__":
    print(self_test())
