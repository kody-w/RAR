"""worlds.py: the herd. One buddy per world, each a different species for a different kind of work, each with its
own memory, kept apart.

  personal  -> a brontosaurus   your life: home, family, the things you build for fun
  work      -> a triceratops    the day job: steady, armored, guards what belongs to the employer
  venture   -> a T. rex         the side business: hunts, ships, sells

The herd lives in OpenRappter, not in Claude Code: it is an OpenRappter pack (herd/pack.json, schema
openrappter-pack/1.0) installed into OpenRappter's Synapse root (OPENRAPPTER_SYNAPSE, default ~/.openrappter/synapse)
exactly as OpenRappter's own pack.py installs its packs: one GUID room per world, R/homes/<guid>/ with card.json,
soul.md, agents/ and memory/, the index in R/packs/buddy-herd.json, events in R/synapse/synapse.log and each room's
book in R/synapse/books/<guid>.json. A chat with user_guid <guid> loads only that room's agents and memory (Synapse:
"the GUID is the address"), so one world's memory never loads in another. Each buddy's card is the room's buddy.json.

Which folder belongs to which world comes from the Two Worlds stack's own map (TWO_WORLDS_HOME, default
~/.two-worlds/map.json), the file its TwoWorlds agent reads: a folder sits in exactly one world, a folder nobody
placed belongs to no world, and nothing here guesses. Facts from unplaced folders stay in the person's own Brainstem
until the folder is placed; `sort` then moves them into the right room. Folders on the diet's exclude list are never
digested at all.
"""
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_HERD = {   # world -> (species, what the world is for); the pack's rooms use the same roles
    "personal": ("brontosaurus", "your life: home, family, the things you build for fun"),
    "work": ("triceratops", "the day job: steady, armored, guards what belongs to the employer"),
    "venture": ("trex", "the side business: hunts, ships, sells"),
    "claude-code": ("ghost", "Claude Code itself: its buddy and that buddy's twin, how Claude Code is set up and used"),
}


def tw_home():
    return os.path.expanduser(os.environ.get("TWO_WORLDS_HOME") or "~/.two-worlds")


def load_map():
    try:
        with open(os.path.join(tw_home(), "map.json")) as f:
            m = json.load(f)
    except (OSError, ValueError):
        m = {}
    for k, v in (("worlds", {}), ("placed", {}), ("marks", {}), ("allowed", []), ("history", [])):
        m.setdefault(k, v)
    return m


def save_map(m, did):
    """Exactly as the TwoWorlds agent saves: one step back in map.before.json, a history line, atomic write."""
    h = tw_home()
    os.makedirs(h, exist_ok=True)
    cur = os.path.join(h, "map.json")
    if os.path.exists(cur):
        os.replace(cur, os.path.join(h, "map.before.json"))
    m["history"] = (m.get("history", []) + [{"at": time.strftime("%Y-%m-%d %H:%M:%S"), "did": did}])[-200:]
    tmp = cur + ".tmp"
    with open(tmp, "w") as f:
        json.dump(m, f, indent=1, sort_keys=True)
    os.replace(tmp, cur)


def key(thing):
    """The TwoWorlds agent's key: trimmed, no trailing slash, lower case. ~ is expanded first so paths match."""
    t = os.path.expanduser(str(thing or "").strip())
    return re.sub(r"\s+", " ", t).rstrip("/").lower()


def slug(path):
    return re.sub(r"[^A-Za-z0-9]+", "-", path or "").strip("-").lower()


def world_of_path(path, m=None):
    m = m or load_map()
    k = key(path)
    best = None
    for placed in m["placed"]:
        if k == placed or k.startswith(placed + "/"):
            if best is None or len(placed) > len(best):
                best = placed
    return m["placed"][best] if best else None


def world_of_project(project, m=None):
    """project is the slug of a session's folder (how carry/digest tag facts). Longest placed folder wins."""
    m = m or load_map()
    p = slug(project)
    best = None
    for placed in m["placed"]:
        s = slug(placed)
        if s and (p == s or p.startswith(s + "-")):
            if best is None or len(s) > len(slug(best)):
                best = placed
    return m["placed"][best] if best else None


PACK = os.path.join(HERE, "herd")


def or_root():
    return os.path.expanduser(os.environ.get("OPENRAPPTER_SYNAPSE") or "~/.openrappter/synapse")


def all_rooms():
    """Every room of the herd in OpenRappter: the worlds, and any Rar that lives beside them (role -> GUID)."""
    try:
        with open(os.path.join(or_root(), "packs", "buddy-herd.json")) as f:
            return json.load(f).get("rooms") or {}
    except (OSError, ValueError):
        return {}


def rooms():
    """The herd's rooms, one per world (role -> GUID). Every room is a Rar the same way."""
    return all_rooms()


def room_home(world):
    g = all_rooms().get(world)
    return os.path.join(or_root(), "homes", g) if g else None


def _now_iso():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _log(event, **fields):
    st = os.path.join(or_root(), "synapse")
    os.makedirs(st, exist_ok=True)
    fields.update(t=int(time.time()), event=event)
    with open(os.path.join(st, "synapse.log"), "a") as f:
        f.write(json.dumps(fields) + "\n")


def book(guid, kind, data):
    p = os.path.join(or_root(), "synapse", "books", guid + ".json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    try:
        with open(p) as f:
            entries = json.load(f)
    except (OSError, ValueError):
        entries = []
    entries.append({"ts": _now_iso(), "type": kind, "data": data})
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(entries, f, indent=1, ensure_ascii=False)
    os.replace(tmp, p)


def _kernel():
    return os.path.expanduser(os.environ.get("BUDDY_BRAINSTEM") or "~/.brainstem/src/rapp_brainstem")


def install(hatch_new):
    """OpenRappter's pack.py install, for the herd: one GUID room per world, reused on reinstall (souls and agents
    refreshed, memory and buddy kept). A room with no buddy.json gets a fresh buddy of its world's species."""
    import shutil
    import uuid
    with open(os.path.join(PACK, "pack.json")) as f:
        m = json.load(f)
    root = or_root()
    have = all_rooms()
    for room in m["rooms"]:
        guid = have.get(room["role"]) or str(uuid.uuid4())
        have[room["role"]] = guid
        h = os.path.join(root, "homes", guid)
        os.makedirs(os.path.join(h, "agents"), exist_ok=True)
        os.makedirs(os.path.join(h, "memory"), exist_ok=True)
        with open(os.path.join(h, "card.json"), "w") as f:
            json.dump({"name": guid}, f)
        shutil.copyfile(os.path.join(PACK, room["soul"]), os.path.join(h, "soul.md"))
        for a in room["agents"]:
            # The rooms' memory agents come from the person's own Brainstem kernel, so they match its version.
            src = os.path.join(PACK, "agents", a)
            if not os.path.isfile(src):
                src = os.path.join(_kernel(), "agents", a)
            if os.path.isfile(src):
                shutil.copyfile(src, os.path.join(h, "agents", a))
        if room.get("arrives") == "card":          # this room's buddy comes on its RAR card (any Rar can)
            arrive(room, h)
        bj = os.path.join(h, "buddy.json")
        try:
            with open(bj) as f:
                b = json.load(f)
        except (OSError, ValueError):
            b = hatch_new()
            b.update(species=room["species"], world=room["role"])
        b["color"] = room.get("color", b.get("color"))          # the Pip color the iOS app draws this world in
        b["world"] = room["role"]
        with open(bj, "w") as f:
            json.dump(b, f, indent=2, ensure_ascii=False)
        rar(h)
    idx = os.path.join(root, "packs", "buddy-herd.json")
    os.makedirs(os.path.dirname(idx), exist_ok=True)
    with open(idx, "w") as f:
        json.dump({"pack": m["id"], "rooms": have, "installed": _now_iso(), "tend": tend()}, f, indent=1)
    _log("pack.installed", pack=m["id"])
    for role, guid in have.items():
        book(guid, "installed", {"pack": m["name"]})
    return have


def arrive(room, h):
    """A Rar room: the buddy that lives in the person's Brainstem rides its own RAR card (travel) and hatches into
    this room (arrive): same rappid, its stream continuing. The room keeps the card it came on. The Brainstem stays
    the one place its stream is written; the room is refreshed from a new card whenever that stream moved on."""
    import card
    import buddy
    src = os.path.join(buddy.home(), "buddy-frames.jsonl")
    dst = os.path.join(h, "buddy-frames.jsonl")
    if not os.path.isfile(src):
        return "no buddy in the Brainstem to carry"
    if os.path.isfile(dst) and open(src, "rb").read() == open(dst, "rb").read():
        return "same"
    cpath, c, rar, n = card.make(h)                            # the card is made in the room itself
    rid, b, _ = card.hatch(cpath, h)
    b = dict(b, world=room["role"], color=room.get("color"))   # the room's buddy.json is a plain buddy, like the others
    with open(os.path.join(h, "buddy.json"), "w") as f:
        json.dump(b, f, indent=2, ensure_ascii=False)
    book(os.path.basename(h), "arrived", {"rappid": rid, "card": os.path.basename(cpath), "chant": c["chant"]})
    _log("rar.arrived", room=room["role"], rappid=rid)
    return "arrived"


def rar(h):
    """Every room's buddy is a Rar: its own rappid and rapp/1 stream in the room, and its own RAR card there.
    Minted once (rapp/1 6.2: never derived), then only read. -> the card's path."""
    import glob
    have = sorted(glob.glob(os.path.join(h, "*.card.html")))
    if have:
        return have[-1]
    import card
    was = os.environ.get("BUDDY_HOME")
    os.environ["BUDDY_HOME"] = h
    try:
        return card.make(h)[0]
    finally:
        if was is None:
            os.environ.pop("BUDDY_HOME", None)
        else:
            os.environ["BUDDY_HOME"] = was


def carry_rars():
    """Refreshes every Rar room from its buddy's latest card when its stream moved on. -> {role: same|arrived|why}"""
    try:
        with open(os.path.join(PACK, "pack.json")) as f:
            m = json.load(f)
    except (OSError, ValueError):
        return {}
    out, have = {}, all_rooms()
    for room in m["rooms"]:
        if room.get("arrives") == "card" and have.get(room["role"]):
            out[room["role"]] = arrive(room, os.path.join(or_root(), "homes", have[room["role"]]))
    return out


def tend():
    """The herd's healer, as OpenRappter's homeostasis runs it (Heal, hourly, in its sandbox): the command, what it may
    read, and what beyond its own rooms it may write (the Synapse log, and the phone's Herd folder)."""
    home = os.path.expanduser("~")
    phone = os.path.expanduser(os.environ.get("HERD_PHONE_SYNC") or "~/src/ai-raptr/tools/herd_to_icloud.py")
    reads = [HERE, os.path.expanduser(os.environ.get("RAR_ROOT") or "~/src/RAR"), _kernel(), os.path.dirname(phone),
             os.path.join(home, ".two-worlds")]
    writes = [or_root(),
              os.path.join(home, "Library/Mobile Documents/iCloud~com~airaptr~raptr/Documents/Herd")]
    return {"command": [sys.executable, os.path.join(HERE, "herd", "heal.py")],
            "reads": [p for p in reads if os.path.isdir(p)], "writes": [p for p in writes if os.path.isdir(p)]}


PHONE_RARS = os.path.expanduser("~/Library/Mobile Documents/iCloud~com~airaptr~raptr/Documents/Herd/rars")


def send_rars(folder=None):
    """Every Rar's card, and the rapp/1 egg inside it, to the AI Raptr app's iCloud folder Herd/rars/ (<world>.card.html,
    <world>.egg), where the Pocket Herd agent (RAR stacks/pocket-herd) hatches them. Kody, 2026-12-21: the cards may go
    to the phone; each world's memory stays on the Mac (never memory/, never buddy.json). Each egg is taken out by RAR's
    own reader, which checks every fingerprint. A file is written only when its bytes changed. -> [names written]."""
    folder = folder or os.environ.get("HERD_RARS") or PHONE_RARS
    if not os.path.isdir(os.path.dirname(os.path.dirname(folder))):
        return []                                                # the app's iCloud folder is not on this Mac
    rar = os.path.expanduser(os.environ.get("RAR_ROOT") or "~/src/RAR")
    sys.path.insert(0, os.path.join(rar, "cards"))
    import glob, rar_card
    rooms = all_rooms()
    if not rooms:                                                # never read as "no herd": that would clear the phone
        raise ValueError("no rooms could be read, so nothing was sent and nothing removed")
    os.makedirs(folder, exist_ok=True)
    wrote, keep = [], set()
    for world, guid in sorted(rooms.items()):
        if not re.match(r"^[a-z0-9][a-z0-9-]{0,39}$", world):
            continue
        cards = sorted(glob.glob(os.path.join(or_root(), "homes", guid, "*.card.html")), key=os.path.getmtime)
        if not cards:
            continue
        with open(cards[-1], "rb") as f:
            raw = f.read()
        got = rar_card.read_cartridge(raw)                       # raises unless every fingerprint matches
        eggs = [b for n, b in got["files"].items() if n.endswith(".egg")] or ([got["egg"]] if got.get("egg") else [])
        if len(eggs) != 1:
            raise ValueError("%s carries no single buddy egg" % cards[-1])
        for name, data in ((world + ".card.html", raw), (world + ".egg", eggs[0])):
            keep.add(name)
            dest = os.path.join(folder, name)
            if os.path.isfile(dest) and open(dest, "rb").read() == data:
                continue
            tmp = dest + ".tmp"
            with open(tmp, "wb") as f:
                f.write(data)
            os.replace(tmp, dest)
            wrote.append(name)
    gone = set(rooms) - {n.rsplit(".", 2)[0] for n in keep}       # a world with no card right now keeps its old files
    for name in os.listdir(folder):
        world = name[:-len(".card.html")] if name.endswith(".card.html") else name[:-len(".egg")] if name.endswith(".egg") else None
        if world and name not in keep and world not in rooms and world not in gone and not name.startswith("."):
            os.remove(os.path.join(folder, name))
            wrote.append("-" + name)
    return wrote


def sync_phone():
    """Sends the herd's name, world, species and color (only those) to the AI Raptr app on the phone, through the
    app's own sync script in ai-raptr (it refuses any other key). Skipped when that script is not on this Mac."""
    import subprocess
    script = os.path.expanduser(os.environ.get("HERD_PHONE_SYNC") or "~/src/ai-raptr/tools/herd_to_icloud.py")
    if not os.path.isfile(script):
        return "phone sync skipped: %s is not here" % script
    r = subprocess.run([sys.executable, "-I", script], capture_output=True, text=True, timeout=60)
    return (r.stderr.strip().splitlines() or ["phone sync exit %d" % r.returncode])[-1]


def buddy_of(world):
    h = room_home(world)
    try:
        with open(os.path.join(h, "buddy.json")) as f:
            return json.load(f)
    except (OSError, ValueError, TypeError):
        return None


def save_buddy(world, b):
    h = room_home(world)
    if h:
        tmp = os.path.join(h, "buddy.json.tmp")
        with open(tmp, "w") as f:
            json.dump(b, f, indent=2)
        os.replace(tmp, os.path.join(h, "buddy.json"))


class Store:
    """local_storage reads its data folder (_DATA_DIR) at each call, so one module serves many folders only if the
    folder is set right before every read and write. This holds one folder and sets it each time."""

    def __init__(self, LS, data_dir):
        self.LS, self.data_dir = LS, data_dir

    def _m(self):
        self.LS._DATA_DIR = self.data_dir
        s = self.LS.AzureFileStorageManager()
        s.set_memory_context(None)
        return s

    def read_json(self):
        return self._m().read_json()

    def update_json(self, fn):
        return self._m().update_json(fn)

    def set_memory_context(self, _=None):
        return True


def _ls(brainstem):
    if not os.path.isdir(brainstem):
        return None
    sys.path.insert(0, brainstem)
    try:
        import local_storage as LS
        return LS
    except Exception:
        return None
    finally:
        sys.path.remove(brainstem)


def room_storage(world, brainstem):
    """The room's memory, opened the way the Synapse worker opens it: local_storage with its data folder pointed
    at <home>/memory. None when the room or the Brainstem's local_storage is missing."""
    h, LS = room_home(world), _ls(brainstem)
    return Store(LS, os.path.join(h, "memory")) if h and LS else None


def ensure_worlds():
    """Adds the herd's worlds to the Two Worlds map if they are missing. Adding a world places nothing in it."""
    m = load_map()
    added = [w for w in DEFAULT_HERD if w not in m["worlds"]]
    for w in added:
        m["worlds"][w] = DEFAULT_HERD[w][1]
    if added:
        save_map(m, "the buddy herd added the worlds " + ", ".join(added))
    return added


def place(folder, world, yes=False):
    m = load_map()
    world = key(world)
    if world not in m["worlds"]:
        return {"ok": False, "summary": "No world called %s. Worlds: %s" % (world, ", ".join(sorted(m["worlds"])))}
    k = key(folder)
    now = m["placed"].get(k)
    if now and now != world and not yes:
        return {"ok": False, "state": "ask",
                "summary": "%s is already in %s. Moving it to %s needs your own yes (--yes)." % (k, now, world)}
    m["placed"][k] = world
    save_map(m, "placed %s in %s" % (k, world))
    return {"ok": True, "summary": "%s is in %s." % (k, world)}


def world_prompt():
    """What the digest model is told so it can name each fact's world; '' when there is no herd."""
    r = rooms()
    if not r:
        return ""
    m = load_map()
    lines = ["%s = %s" % (w, m["worlds"].get(w) or DEFAULT_HERD.get(w, ("", ""))[1]) for w in r]
    by = {}
    for word, w in (m.get("marks") or {}).items():
        by.setdefault(w, []).append(word)
    marks = "".join(" Words that always mean %s: %s." % (w, ", ".join(sorted(ws))) for w, ws in sorted(by.items()))
    return (" Also give each fact a \"world\": one of " + ", ".join(r) + ", or \"unsure\". The worlds: "
            + "; ".join(lines) + "." + marks + " Pick a world only when the fact itself shows it; otherwise \"unsure\".")


def route(fact, project, m=None):
    """The world one fact goes to. A placed folder is a hard rule; otherwise the model's pick, if it is a world
    with a room; otherwise None (stays in the person's own Brainstem)."""
    m = m or load_map()
    placed = world_of_project(project, m) if project else None
    if placed:
        return placed if placed in rooms() else None
    w = str(fact.get("world") or "").strip().lower()
    if w in rooms():
        return w
    text = str(fact.get("fact") or fact.get("message") or "").lower()
    for word, mw in (m.get("marks") or {}).items():        # the person's marks: a word that always means one world
        if mw in rooms() and re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", text):
            return mw
    return None


def for_cwd(cwd):
    """(buddy, world) for the world this folder is in; (None, None) when it is in no world or has no room."""
    w = world_of_path(cwd) if cwd else None
    return (buddy_of(w), w) if w else (None, None)


def _shared(brainstem):
    LS = _ls(brainstem)
    if LS is None:
        raise RuntimeError("no Brainstem at " + brainstem)
    return Store(LS, os.path.join(brainstem, ".brainstem_data"))


def sort_memories(brainstem, picks=None):
    """Moves buddy-digested facts from the person's Brainstem into their world's room, for placed folders only.
    Each room's copy is written first, then the shared copy removed: a crash leaves a duplicate, never a loss."""
    m = load_map()
    snapshot = _shared(brainstem).read_json()
    if not isinstance(snapshot, dict):
        raise ValueError("Memory store is not a JSON object; refusing to change it.")
    moving = {}
    for k, v in snapshot.items():
        if isinstance(v, dict) and "buddy-digest" in (v.get("tags") or []):
            proj = next((t[8:] for t in v["tags"] if t.startswith("project:")), "")
            w = route({"world": (picks or {}).get(k), "fact": v.get("message")}, proj, m)
            if w and room_home(w):
                v = dict(v, tags=[t for t in v["tags"] if not t.startswith("world:")] + ["world:" + w])
                moving.setdefault(w, {})[k] = v
    for w, facts in moving.items():
        room_storage(w, brainstem).update_json(lambda mem, f=facts: dict(mem if isinstance(mem, dict) else {}, **f))
        book(rooms()[w], "said", {"agent": "buddy", "said": "took in %d fact%s from the person's Brainstem" % (len(facts), "" if len(facts) == 1 else "s")})
    retag({v["message"]: w for w, f in moving.items() for v in f.values()})
    gone = {k for f in moving.values() for k in f}
    if gone:
        _shared(brainstem).update_json(lambda mem: {k: v for k, v in mem.items() if k not in gone})
    return {w: len(f) for w, f in moving.items()}


def retag(by_text):
    """Marks digested facts in the recall index with their world, so recall in one world never shows another's."""
    if not by_text:
        return 0
    sys.path.insert(0, HERE)
    import carry
    import sqlite3
    db = sqlite3.connect(os.path.join(carry.home(), "index.db"))
    n = 0
    for text, w in by_text.items():
        n += db.execute("update turns set project = ? where role = 'digested' and text = ?", ("world:" + w, text)).rowcount
    db.commit()
    db.close()
    return n


def retag_all(brainstem):
    """Re-marks every room's facts in the recall index (after an install, or once for facts indexed before 0.7)."""
    by = {}
    for w in rooms():
        s = room_storage(w, brainstem)
        for v in ((s.read_json() if s else None) or {}).values():
            if isinstance(v, dict) and v.get("message"):
                by[v["message"]] = w
    return retag(by)


def add_mark(word, world):
    """The TwoWorlds agent's add_mark: a word (3+ letters) that always means one world, like a client or a channel."""
    m = load_map()
    word, world = str(word).strip().lower(), key(world)
    if len(word) < 3 or world not in m["worlds"]:
        return {"ok": False, "summary": "Give a word of 3+ letters and one of: " + ", ".join(sorted(m["worlds"]))}
    m["marks"][word] = world
    save_map(m, "a new mark for " + world)
    return {"ok": True, "summary": "From now on %s means %s." % (word, world)}


def unplaced(brainstem):
    """Folders whose buddy facts sit in the person's Brainstem because no world holds them: (slug, count)."""
    m = load_map()
    mem = _shared(brainstem).read_json() or {}
    count = {}
    for v in mem.values():
        if isinstance(v, dict) and "buddy-digest" in (v.get("tags") or []):
            proj = next((t[8:] for t in v["tags"] if t.startswith("project:")), "")
            if proj and not world_of_project(proj, m):
                count[proj] = count.get(proj, 0) + 1
    return sorted(count.items(), key=lambda kv: -kv[1])


def counts(brainstem):
    out = {}
    for w in rooms():
        s = room_storage(w, brainstem)
        mem = (s.read_json() if s else None) or {}
        out[w] = len(mem) if isinstance(mem, dict) else 0
    return out
