"""TwoWorlds: keeps a person's worlds apart (personal, a side business, a day job) inside one Brainstem.

Every thing (a folder, a repo, an account, a client, a file) is placed in exactly one world. Before anything goes
anywhere, ask may_go: same world is yes, another world is no, a thing nobody has placed is "ask the person".
The answer comes from the person's own map, never from a guess by the model, and never from the wording of a request.
A crossing happens only on the person's own yes for that one thing, it is written down, and it can be undone.

Prior art this follows: Android Work Profile, browser profiles, managed Apple IDs. Their lesson: separation has to be
a structure that says no by default, never only a classifier that is usually right.

Userland route 1: one agent file. Drop it into your brainstem's agents/ . The kernel is untouched. Standard library
only. Everything it keeps is in one folder on your own device (TWO_WORLDS_HOME, default ~/.two-worlds); nothing leaves.
"""
import json, os, re, time
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

HOME = Path(os.environ.get("TWO_WORLDS_HOME", str(Path.home() / ".two-worlds")))
ACTIONS = ["worlds", "add_world", "place", "where", "may_go", "check", "add_mark", "allow_once", "undo", "log"]


def _load():
    try: return json.load(open(HOME / "map.json"))
    except Exception: return {"worlds": {}, "placed": {}, "marks": {}, "allowed": [], "history": []}


def _save(m, did):
    HOME.mkdir(parents=True, exist_ok=True)
    if (HOME / "map.json").exists(): os.replace(HOME / "map.json", HOME / "map.before.json")      # one step back, always
    m["history"] = (m.get("history", []) + [{"at": time.strftime("%Y-%m-%d %H:%M:%S"), "did": did}])[-200:]
    tmp = HOME / "map.json.tmp"; json.dump(m, open(tmp, "w"), indent=1, sort_keys=True); os.replace(tmp, HOME / "map.json")


def _key(thing):
    return re.sub(r"\s+", " ", str(thing or "").strip()).rstrip("/").lower()


def _world_of(m, thing):
    """The world a thing was placed in. A thing inside a placed folder belongs to that folder's world (longest match)."""
    k = _key(thing)
    if not k: return None
    if k in m["worlds"]: return k
    best = None
    for placed in m["placed"]:
        if k == placed or k.startswith(placed + "/"):
            if best is None or len(placed) > len(best): best = placed
    return m["placed"][best] if best else None


def _no(summary, **more):
    return dict({"ok": False, "state": "refused", "summary": summary}, **more)


class TwoWorldsAgent(BasicAgent):
    def __init__(self):
        self.name = "TwoWorlds"
        self.metadata = {"name": self.name,
            "description": ("Keeps the person's worlds apart (for example personal, a side business, a day job). Use it BEFORE moving, copying, sending, "
                            "publishing or saving anything from one place to another: ask may_go, and do it only when the answer is yes. Also use it to say "
                            "which world a thing belongs to, to place a new thing in a world, and to check a piece of text before it goes somewhere. It decides "
                            "from the person's own map, never from a guess. A 'no' or an 'ask' from it is final until the person says yes themselves. "
                            "Say its answer back as it is."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ACTIONS, "description": (
                    "worlds = the worlds and how many things are in each. add_world = a new world (world = its name, text = one line on what it is for). "
                    "place = put a thing in a world (thing, world); a thing already placed elsewhere is not moved without the person's yes (yes=true). "
                    "where = which world a thing is in (thing). may_go = may this thing go to that place (thing, to = a world or another placed thing): "
                    "yes, no or ask. check = does this text carry another world's marks before it goes to a world (text, to). add_mark = a word that "
                    "always means one world, like a client's name (text = the word, world). allow_once = the person said yes to one crossing "
                    "(thing, to, yes=true; only when the person said so in their own words in this chat). undo = take back the last change. log = the last changes.")},
                "thing": {"type": "string", "description": "The thing: a folder path, a repo, an account, a client, a file name. Exactly as the person names it."},
                "world": {"type": "string", "description": "A world's name, like personal."},
                "to": {"type": "string", "description": "may_go, check, allow_once: where it would go, a world's name or another placed thing."},
                "text": {"type": "string", "description": "add_world: what the world is for. check: the text about to go. add_mark: the word."},
                "yes": {"type": "boolean", "description": "True only when the person themselves said yes to this exact step in this chat. Never set it on your own."}},
                "required": ["action"]}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kw):
        try:
            a = str(kw.get("action") or "worlds").strip().lower(); m = _load()
            thing, world, to, text, yes = _key(kw.get("thing")), _key(kw.get("world")), _key(kw.get("to")), str(kw.get("text") or "").strip(), kw.get("yes") is True
            ready = lambda summary, **more: json.dumps(dict({"ok": True, "state": "ready", "summary": summary}, **more))
            if a == "worlds":
                count = {w: 0 for w in m["worlds"]}
                for w in m["placed"].values(): count[w] = count.get(w, 0) + 1
                if not count: return ready("No worlds yet. Add the first with add_world, for example personal.", worlds=[])
                return ready("%d worlds: %s" % (len(count), ", ".join("%s (%d)" % kv for kv in sorted(count.items()))),
                             worlds=[{"world": w, "for": m["worlds"][w], "things": n} for w, n in sorted(count.items())])
            if a == "add_world":
                if not world: return json.dumps(_no("Give the new world a name."))
                if world in m["worlds"]: return ready("%s is already a world." % world, world=world)
                m["worlds"][world] = text[:200]; _save(m, "added the world " + world)
                return ready("Added the world %s." % world, world=world)
            if a == "place":
                if not thing or world not in m["worlds"]: return json.dumps(_no("Name the thing and one of the worlds.", worlds=sorted(m["worlds"])))
                now = m["placed"].get(thing)
                if now and now != world and not yes:
                    return json.dumps({"ok": False, "state": "ask", "in_world": now, "summary": "%s is already in %s. Moving it to %s needs the person's own yes." % (thing, now, world)})
                m["placed"][thing] = world; _save(m, "placed %s in %s" % (thing, world))
                return ready("%s is in %s." % (thing, world), thing=thing, world=world)
            if a == "where":
                w = _world_of(m, thing)
                if not w: return json.dumps({"ok": True, "state": "not_placed", "thing": thing, "summary": "Nobody has placed %s in a world yet. Ask the person; do not guess." % (thing or "that")})
                return ready("%s is in %s." % (thing, w), thing=thing, world=w)
            if a in ("may_go", "allow_once"):
                src, dst = _world_of(m, thing), _world_of(m, to)
                if not thing or not to: return json.dumps(_no("Name the thing and where it would go."))
                if a == "allow_once":
                    if not yes: return json.dumps(_no("A crossing is allowed only on the person's own yes for this one thing."))
                    m["allowed"].append({"thing": thing, "to": to, "at": time.strftime("%Y-%m-%d %H:%M:%S")}); _save(m, "the person allowed %s to go to %s, once" % (thing, to))
                    return ready("Written down: the person allowed %s to go to %s, this once." % (thing, to), answer="yes")
                if not src or not dst:
                    which = thing if not src else to
                    return json.dumps({"ok": True, "state": "ask", "answer": "ask", "summary": "%s is not placed in any world, so this needs the person's say. Do not do it yet." % which})
                if src == dst: return ready("Yes. Both are in %s." % src, answer="yes", world=src)
                if any(x["thing"] == thing and x["to"] == to for x in m["allowed"]):
                    return ready("Yes, this once: the person allowed %s to go to %s." % (thing, to), answer="yes", allowed_by_the_person=True)
                return json.dumps({"ok": True, "state": "refused", "answer": "no", "from_world": src, "to_world": dst,
                                   "summary": "No. %s is in %s and %s is in %s. It stays unless the person says yes themselves." % (thing, src, to, dst)})
            if a == "add_mark":
                if len(text) < 3 or world not in m["worlds"]: return json.dumps(_no("Give the word (three letters or more) and one of the worlds.", worlds=sorted(m["worlds"])))
                m["marks"][text.lower()] = world; _save(m, "a new mark for " + world)
                return ready("From now on that word means %s." % world, world=world, marks_in_all=len(m["marks"]))
            if a == "check":
                dst = _world_of(m, to)
                if not text or not dst: return json.dumps(_no("Give the text and the world it would go to.", worlds=sorted(m["worlds"])))
                low = text.lower(); found = {}
                for mark, w in m["marks"].items():
                    if w != dst and re.search(r"(?<![a-z0-9])" + re.escape(mark) + r"(?![a-z0-9])", low): found[w] = found.get(w, 0) + 1
                if not found: return ready("Clean: nothing in this text is marked for another world.", answer="yes", to_world=dst, marks_checked=len(m["marks"]))
                return json.dumps({"ok": True, "state": "refused", "answer": "no", "to_world": dst, "carries": found,      # which world and how many, never the words themselves
                                   "summary": "No. This text carries %s. Take those out, or ask the person." % ", ".join("%d mark(s) of %s" % (n, w) for w, n in sorted(found.items()))})
            if a == "undo":
                if not (HOME / "map.before.json").exists(): return json.dumps(_no("There is nothing to take back."))
                last = (m.get("history") or [{}])[-1].get("did", "the last change"); os.replace(HOME / "map.before.json", HOME / "map.json")
                return ready("Took back: %s." % last, took_back=last)
            if a == "log":
                h = m.get("history", [])[-15:]
                return ready("%d changes written down; the last: %s" % (len(m.get("history", [])), h[-1]["did"] if h else "none"), last=h)
            return json.dumps(_no("action must be one of: " + ", ".join(ACTIONS)))
        except Exception as e:
            return json.dumps({"ok": False, "state": "error", "summary": "TwoWorlds could not do that: %s" % str(e)[:200]})
