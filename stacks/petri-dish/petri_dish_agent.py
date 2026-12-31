"""PetriDish: reads, checks and answers the Petri dish that carries it. Standard library only. It opens no network and never overwrites a file.

A Petri dish is one RAPP frame with cells within cells within cells in it, linked to each other. This agent is one of the cells.
In a Brainstem: save this text as petri_dish_agent.py in the agents folder. Anywhere else: see answer in the dish.
"""
import base64, hashlib, json, os, re, sys
from datetime import datetime, timezone
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name, self.metadata = name or self.name, metadata or self.metadata

__manifest__ = {
    "schema": "rapp-agent/1.0", "name": "@kody-w/petri_dish", "version": "1.0.0", "display_name": "PetriDish",
    "description": "Reads, checks and answers a Petri dish: one RAPP frame with linked cells within cells, and can pack it as a RAPP egg.",
    "author": "Kody Wildfeuer", "tags": ["rapp-1", "frame", "petri-dish", "egg", "handoff"], "category": "core",
    "quality_tier": "community", "requires_env": [], "dependencies": ["@rapp/basic_agent"],
}
KEYS = {"spec", "kind", "stream_id", "seq", "utc", "payload", "payload_hash", "frame_hash", "prev", "prev_wave", "sig"}
HEX = re.compile(r"[0-9a-f]{64}")
UTC = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z")
CELL = {"title", "about", "text", "links", "cells"}
DISH = {"schema", "read_me", "move", "how_they_connect", "answer", "what_it_proves", "agent", "cells", "story"}
MOVE = {"by", "did", "why", "saw", "said", "asks", "brings"}


class Refused(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


def plain(v, depth=1):
    """The part of rapp/1 section 4 that this frame uses: text, whole numbers, true, false, null, lists and objects with ASCII names."""
    need(depth <= 64, "nested too deep")
    if isinstance(v, str):
        need(not any(0xD800 <= ord(c) <= 0xDFFF or 0xFDD0 <= ord(c) <= 0xFDEF or ord(c) & 0xFFFE == 0xFFFE for c in v), "a character that rapp/1 refuses")
    elif isinstance(v, dict):
        for k, x in v.items():
            need(isinstance(k, str) and k.isascii(), "names must be plain ASCII")
            plain(x, depth + 1)
    elif isinstance(v, list):
        for x in v:
            plain(x, depth + 1)
    else:
        need(v is None or isinstance(v, bool) or (isinstance(v, int) and abs(v) < 2 ** 53), "only whole numbers, please")


def canonical(v):
    return json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def H(space, v):
    return hashlib.sha256(space.encode() + b"\n" + canonical(v)).hexdigest()


def seal(kind, stream, utc, payload, head):
    f = {"spec": "rapp/1", "kind": kind, "stream_id": stream, "seq": head["seq"] + 1 if head else 0, "utc": utc, "payload": payload,
         "payload_hash": H("rapp/1:particle", payload), "prev": head["payload_hash"] if head else None, "prev_wave": None}
    f["frame_hash"] = H("rapp/1:wave", f)
    f["sig"] = None
    plain(f)
    need(len(canonical(f)) <= 2 ** 20, "over the 1 MiB that one frame may have. Start a new one")
    return f


def check(f, head, where):
    """One frame, and its place after the one before it."""
    need(isinstance(f, dict) and set(f) == KEYS and f["spec"] == "rapp/1" and isinstance(f["payload"], dict), where + ": not a rapp/1 frame")
    need(isinstance(f["utc"], str) and UTC.fullmatch(f["utc"]) and type(f["seq"]) is int, where + ": time or number is not in order")
    need(f["prev_wave"] is None and f["sig"] is None, where + ": this reader knows only unsigned frames")
    need(f["payload_hash"] == H("rapp/1:particle", f["payload"]), where + ": what is in it was changed")
    need(f["frame_hash"] == H("rapp/1:wave", {k: v for k, v in f.items() if k not in ("frame_hash", "sig")}), where + ": its envelope was changed")
    if head is None:
        need(f["seq"] == 0 and f["prev"] is None, where + ": this is not a first frame")
    else:
        need(f["stream_id"] == head["stream_id"] and f["seq"] == head["seq"] + 1 and f["prev"] == head["payload_hash"] and f["utc"] >= head["utc"], where + ": it does not follow the one before it")


def move_ok(m):
    """The one rule for every turn, a person's or an AI's, when it is written and when it is read."""
    need(isinstance(m, dict) and set(m) == MOVE, "a turn has exactly: " + ", ".join(sorted(MOVE)))
    need(isinstance(m["by"], dict) and set(m["by"]) == {"kind", "name", "written_by"} and m["by"]["kind"] in ("person", "ai"), "by says kind (person or ai), name, and written_by")
    need(isinstance(m["did"], list) and all(isinstance(x, str) and x.strip() for x in m["did"]), "did is a list of what was done, in order")
    need(all(isinstance(m[k], str) for k in ("why", "saw", "said", "asks")) and isinstance(m["brings"], list), "why, saw, said and asks are text; brings is a list of cells")
    need(m["did"] or m["said"].strip() or m["brings"], "nothing was done or said, so it is not a turn")


def cells(chain, seen, inside=""):
    """Cells within cells, all of one form: each is a frame, follows the one before it, and links only to cells that were there before it."""
    last = None
    for i, x in enumerate(chain):
        at = inside + str(i)
        check(x, last, "cell " + at)
        p = x["payload"]
        need(set(p) == CELL and isinstance(p["title"], str) and isinstance(p["about"], dict) and all(isinstance(p[k], list) for k in ("text", "links", "cells")), "cell " + at + ": it does not have the form of a cell")
        need(all(isinstance(t, str) for t in p["text"]), "cell " + at + ": text is a list of paragraphs")
        cells(p["cells"], seen, at + ".")
        for k in p["links"]:
            need(isinstance(k, dict) and set(k) == {"cell", "frame_hash"} and seen.get(k["cell"]) == k["frame_hash"], "cell " + at + ": a link in it leads nowhere")
        seen[at] = x["frame_hash"]
        last = x
    return seen


def grow(new, last, stream, utc, seen, at):
    """One new cell from {title, about, text, links, cells}, and the cells in it the same way. links are the numbers of earlier cells, such as 3 or 3.2."""
    need(isinstance(new, dict) and set(new) == CELL, "a new cell has: " + ", ".join(sorted(CELL)))
    inner = []
    for i, c in enumerate(new["cells"]):
        inner.append(grow(c, inner[-1] if inner else None, stream.rpartition(":")[0] + ":cell-" + at.replace(".", "-"), utc, seen, at + "." + str(i)))
    need(all(n in seen for n in new["links"]), "cell " + at + ": it links to a cell that is not before it")
    x = seal("memory.save", stream, utc, {**new, "links": [{"cell": n, "frame_hash": seen[n]} for n in new["links"]], "cells": inner}, last)
    seen[at] = x["frame_hash"]
    return x


def culture(f):
    """Every cell of the first layer: those it began with, and those that came with a turn."""
    p = f["payload"]
    return [*p["cells"], *(x for m in [*(s["move"] for s in p["story"]), p["move"]] for x in m["brings"])]


def whole(f):
    """Every frame before this one is built again from this one alone, and all of them are checked."""
    plain(f)
    p = f.get("payload") if isinstance(f, dict) else None
    need(isinstance(p, dict) and isinstance(p.get("story"), list) and type(f.get("seq")) is int and len(p["story"]) == f["seq"], "the story and the number of this frame do not fit")
    need(set(p) == DISH and p["schema"] == "petri-dish/1", "this is a frame, but not a Petri dish")
    fixed = {k: v for k, v in p.items() if k not in ("story", "move")}
    head = None
    for i, s in enumerate(p["story"]):
        need(isinstance(s, dict) and set(s) == {"utc", "payload_hash", "frame_hash", "move"}, "turn %d is not in order" % i)
        old = {"spec": "rapp/1", "kind": f["kind"], "stream_id": f["stream_id"], "seq": i, "utc": s["utc"], "payload": {**fixed, "story": p["story"][:i], "move": s["move"]},
               "payload_hash": s["payload_hash"], "frame_hash": s["frame_hash"], "prev": head["payload_hash"] if head else None, "prev_wave": None, "sig": None}
        check(old, head, "turn %d" % i)
        move_ok(s["move"])
        head = old
    check(f, head, "turn %d" % f["seq"])
    move_ok(p["move"])
    need(len(p["agent"]) == 1, "a dish has one agent")
    cells(p["agent"], {}, "agent.")
    cells(culture(f), {})
    return f


def load(path):
    def once(pairs):
        d = dict(pairs)
        need(len(d) == len(pairs), "the same name twice in one object")
        return d
    with open(path, encoding="utf-8") as h:
        text = h.read()
    if not text.lstrip().startswith("{"):                       # a RAR card (.card.html) with the egg in it
        eggs = {b for b in map(base64.b64decode, re.findall(r'<script type="application/octet-stream" id="rapp-html-file-[0-9]+-[0-9]+">([A-Za-z0-9+/=\s]+)</script>', text)) if b.startswith(b"{") and b'"petri-dish/1"' in b and b'"rapp/1-egg"' in b}
        need(len(eggs) == 1, "there is no Petri dish in this file, or more than one")
        text = eggs.pop().decode("utf-8")
    got = json.loads(text, object_pairs_hook=once)
    return whole(out_of_egg(got) if isinstance(got, dict) and got.get("schema") == "rapp/1-egg" else got)


def beside(path, end):
    return os.path.join(os.path.dirname(os.path.abspath(path)), re.sub(r"(\.turn-[0-9]+)?\.(petri\.json|petri\.egg|card\.html|json)$", "", os.path.basename(path)) + end)


def now(head):
    t = datetime.now(timezone.utc)
    return max(t.strftime("%Y-%m-%dT%H:%M:%S.") + "%03dZ" % (t.microsecond // 1000), head["utc"])


def answer(f, on, by, did=(), why="", saw="", said="", asks="", brings=()):
    """The next frame. on is the frame_hash you read: if somebody was quicker, yours is refused and nothing is added."""
    need(on == f["frame_hash"], "stale: your turn was thought out for another frame. Read this one first (" + f["frame_hash"][:12] + ")")
    made = []
    for b in brings:
        have = culture(f) + made
        last = have[-1]
        made.append(grow(b, last, last["stream_id"], now(last), cells(have, {}), str(len(have))))
    m = {"by": by, "did": list(did), "why": why, "saw": saw, "said": said, "asks": asks, "brings": made}
    move_ok(m)
    p = f["payload"]
    story = [*p["story"], {"utc": f["utc"], "payload_hash": f["payload_hash"], "frame_hash": f["frame_hash"], "move": p["move"]}]
    return whole(seal(f["kind"], f["stream_id"], now(f), {**p, "story": story, "move": m}, f))


def egg(f):
    """The dish as a RAPP egg, by rapp/1 section 9: variant session, with this frame in its transcript, unchanged."""
    m = {"schema": "rapp/1-egg", "variant": "session", "rappid": f["stream_id"].rpartition(":")[0], "created_utc": f["utc"], "contents": [],
         "payload": {"runtime": "petri-dish/1", "transcript": [f]}, "sig": None}
    need(len(canonical(m)) <= 2 ** 20, "over the 1 MiB that one egg of this kind may have")
    return canonical(m)


def out_of_egg(m):
    need(set(m) == {"schema", "variant", "rappid", "created_utc", "contents", "payload", "sig"} and m["variant"] == "session" and m["contents"] == [] and m["sig"] is None, "this reader knows only unsigned session eggs")
    p = m["payload"]
    need(isinstance(p, dict) and p.get("runtime") == "petri-dish/1" and isinstance(p.get("transcript"), list) and len(p["transcript"]) == 1, "there is no Petri dish in this egg")
    need(m["rappid"] == p["transcript"][0]["stream_id"].rpartition(":")[0], "the egg names another dish")
    return p["transcript"][0]


def self_test(f):
    """The tests it carries. Each one breaks something on purpose, and it must be refused."""
    me = {"kind": "ai", "name": "test", "written_by": "test"}
    def refused(go):
        try:
            go()
        except Refused:
            return True
        return False
    def broken(change):
        g = json.loads(canonical(f))
        change(g)
        return refused(lambda: whole(g))
    def resealed(change):
        g = json.loads(canonical(one))
        change(g["payload"])
        return refused(lambda: whole(seal(g["kind"], g["stream_id"], g["utc"], g["payload"], {"seq": g["seq"] - 1, "payload_hash": g["prev"]})))
    one = answer(f, f["frame_hash"], me, did=["one"])
    two = answer(one, one["frame_hash"], {"kind": "person", "name": "test", "written_by": "test"}, said="two")
    def deep():
        g = json.loads(canonical(f))
        g["payload"]["cells"][2]["payload"]["cells"][1]["payload"]["title"] = "x"
        try:
            cells(culture(g), {})
        except Refused as e:
            return "cell 2.1:" in str(e) or "cell 2:" in str(e)
        return False
    return {
        "a changed word is refused": broken(lambda g: g["payload"]["cells"][0]["payload"]["text"].__setitem__(0, "x")),
        "a cell taken out is refused": broken(lambda g: g["payload"]["cells"].pop(1)),
        "a changed cell is refused even when the dish is sealed again": resealed(lambda p: p["cells"][2]["payload"].__setitem__("title", "x")),
        "a link that leads nowhere is refused": broken(lambda g: next(k for x in g["payload"]["cells"] for c in x["payload"]["cells"] for k in c["payload"]["links"]).__setitem__("frame_hash", "0" * 64)),
        "a changed word deep inside is refused, with its place": deep(),
        "a rewritten earlier turn is refused even when the last frame is sealed again": resealed(lambda p: p["story"][-1]["move"].__setitem__("why", "x")),
        "put in an egg and taken out, it is the same": out_of_egg(json.loads(egg(f))) == f,
        "a turn for an older frame is refused": refused(lambda: answer(one, f["frame_hash"], me, did=["late"])),
        "an empty turn is refused": refused(lambda: answer(f, f["frame_hash"], me)),
        "a person and an AI pass the same door, one after the other": two["seq"] == f["seq"] + 2 and whole(two) is two,
    }


class PetriDishAgent(BasicAgent):
    def __init__(self):
        self.name = "PetriDish"
        self.metadata = {"name": self.name, "description": "Use this when somebody hands over a Petri dish, a file that ends in .petri.json or .petri.egg, or a RAR card (.card.html) that holds one. Read it before you answer, and record your turn in it, or the next one does not know what you did.",
            "parameters": {"type": "object", "properties": {
                "file": {"type": "string", "description": "Path of the dish."},
                "action": {"type": "string", "enum": ["status", "map", "read", "turn", "egg", "test"], "description": "status: checks all of it, shows the last turn and what it asks, and lists the cells of the first layer. map: every cell and the cells it links to. read: one cell with all that is in it. turn: writes your turn as the next frame, in a new file beside this one. egg: packs the dish as a RAPP egg. test: runs the tests it carries."},
                "cell": {"type": "string", "description": "For read: the number of a cell, such as 3, or of one in it, such as 3.2. They are in map."},
                "turn": {"type": "object", "description": "For turn: on (the frame_hash you read), by {kind: person or ai, name, written_by}, did (list of what was done, in order), why, saw, said (your answer goes here), asks, brings (new cells, each with title, about, text, links, cells, or leave it out). Say only what really happened."}},
                "required": ["file", "action"]}}
        super().__init__(self.name, self.metadata)

    def perform(self, **kw):
        try:
            f, action = load(kw["file"]), kw.get("action", "status")
            if action == "status":
                m = f["payload"]["move"]
                out = {"checked": "%d turns, %d cells in the first layer, %d in all, every link holds" % (f["seq"] + 1, len(culture(f)), len(cells(culture(f), {}))), "frame_hash": f["frame_hash"], "last_turn": {**m, "brings": len(m["brings"])},
                       "cells": [{"cell": str(x["seq"]), "title": x["payload"]["title"], **x["payload"]["about"]} for x in culture(f)]}
            elif action == "read":
                way = [int(n) for n in str(kw["cell"]).split(".")]
                need(min(way) >= 0, "there is no such cell")
                x = culture(f)[way[0]]["payload"]
                for n in way[1:]:
                    x = x["cells"][n]["payload"]
                def words(p, deep):
                    return ["#" * min(deep, 6) + " " + p["title"], *p["text"], *(y for c in p["cells"] for y in ["", *words(c["payload"], deep + 1)])]
                return "\n".join(words(x, 1))
            elif action == "map":
                def names(chain, inside=""):
                    return [y for i, x in enumerate(chain) for at in [inside + str(i)] for y in [
                        "  " * at.count(".") + at + "  " + x["payload"]["title"] + ("  -> " + ", ".join(k["cell"] for k in x["payload"]["links"]) if x["payload"]["links"] else ""),
                        *names(x["payload"]["cells"], at + ".")]]
                return "\n".join(names(culture(f)))
            elif action == "turn":
                g = answer(f, **kw["turn"])
                path = beside(kw["file"], ".turn-%d.petri.json" % g["seq"])
                with open(path, "x", encoding="utf-8") as h:
                    json.dump(g, h, ensure_ascii=False, indent=1)
                out = {"file": path, "frame_hash": g["frame_hash"], "say": "Hand this new file on. It has everything the old one had, and your turn."}
            elif action == "egg":
                path = beside(kw["file"], (".turn-%d" % f["seq"] if f["seq"] else "") + ".petri.egg")
                with open(path, "xb") as h:
                    h.write(egg(f))
                out = {"file": path, "say": "The same dish as a RAPP egg. This agent reads it as it is."}
            elif action == "test":
                out = self_test(f)
            else:
                raise Refused("action is status, map, read, turn, egg or test")
            return json.dumps(out, ensure_ascii=False, indent=1)
        except Refused as e:
            return json.dumps({"refused": str(e)}, ensure_ascii=False)
        except FileExistsError as e:
            return json.dumps({"refused": "this file is there already: " + str(e.filename) + ". If it is a turn, somebody has answered this frame, and two answers are a fork. Ask the person which one goes on."}, ensure_ascii=False)
        except (KeyError, TypeError, ValueError, IndexError, AttributeError, OSError) as e:
            return json.dumps({"refused": "this does not fit: " + type(e).__name__ + " " + str(e)}, ensure_ascii=False)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print("PetriDish: FILE status | FILE map | FILE read CELL | FILE turn TURN.json (or - to type it in) | FILE egg | FILE test")
    else:
        act, kw = a[1] if len(a) > 1 else "status", {}
        if act == "read":
            kw["cell"] = a[2] if len(a) > 2 else "0"
        if act == "turn":
            given = a[2] if len(a) > 2 else "-"
            kw["turn"] = json.loads(given if given.lstrip().startswith("{") else sys.stdin.read() if given == "-" else open(given, encoding="utf-8").read())
        told = PetriDishAgent().perform(file=a[0], action=act, **kw)
        print(told)
        sys.exit(1 if told.startswith('{"refused"') else 0)
