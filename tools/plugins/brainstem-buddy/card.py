#!/usr/bin/env python3
"""card.py: a buddy travels like anything else in RAR, on its own card.

  egg    a rapp/1 egg (variant "organism", the buddy's rappid): its whole frame stream, its card, its soul (persona).
         Built and checked with rapp.py, so any rapp/1 host can verify and hatch it.
  card   a RAR made card (CARDS.md §9) carrying the egg: one offline .card.html with a seven-word chant and a seed
         that fingerprints exactly what it carries. Summon it into any Brainstem host.
  Rar    the creature on the card (CARDS.md §12): home, species, type, cry and shiny-for-its-owner, all from the card's
         seed by RAR's own rules. A buddy from Claude Code is one more species of Rar; nothing of Claude Code's
         recipe or art is used.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RAR = os.path.expanduser(os.environ.get("RAR_ROOT") or "~/src/RAR")


def _rar():
    p = os.path.join(RAR, "cards")
    if p not in sys.path:
        sys.path.insert(0, p)
    import rar_card
    return rar_card


def _mods():
    sys.path.insert(0, HERE)
    import buddy
    import frames
    return buddy, frames


def egg_bytes():
    buddy, frames = _mods()
    R = frames.R
    st = buddy.load()
    b = st.get("buddy")
    if not b:
        raise SystemExit("no buddy. Run: buddy.py pick")
    if not frames.frames():
        frames.append("buddy.card", frames.card_payload(b))
    ok, why = frames.verify()
    if not ok:
        raise SystemExit("the buddy's stream does not verify: " + why)
    with open(frames.stream_path(), "rb") as f:
        stream = f.read()
    rid = frames.stream_id().rsplit(":", 1)[0]
    files = {
        "rappid.json": R.canonical({"rappid": rid, "schema": "rapp/1"}) if isinstance(R.canonical({}), bytes) else R.canonical({"rappid": rid, "schema": "rapp/1"}).encode(),
        "soul.md": (buddy.persona(b) + "\n").encode(),
        "buddy/stream.jsonl": stream,
        "buddy/card.json": (json.dumps(frames.card_payload(b)["card"], ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode(),
    }
    blob = R.pack_egg("organism", rid, frames.utc_now(), files=files,
                      payload={"what": "a buddy", "name": b["name"], "species": b["species"]})
    R.verify_egg_static(blob)
    return b, rid, blob


def rar_of(seed, at, rappid):
    rc = _rar()
    c = rc.conditions(seed, at, "unknown")
    return {"home": rc.home(seed)["cell"], "world": c["world"], "species": rc.species(c),
            "type": rc.rar_type(feeling="first"), "shiny": rc.shiny(seed, rappid), "cry": rc.cry(seed)}


def make(out_dir=None):
    rc = _rar()
    b, rid, blob = egg_bytes()
    slug = rid.split("/", 1)[1].split(":", 1)[0]
    files = {slug + ".egg": blob}
    title = "%s the %s" % (b["name"], b["species"])
    what = "A buddy that travels on its own card: its rapp/1 egg carries its whole life. %s." % (
        "Came from Claude Code's buddy" if (b.get("origin") or {}).get("from") == "claude-code" else "Hatched in a Brainstem")
    card = rc.mint(title, what, "kody-w", files, made=time.strftime("%Y-%m-%d"))
    page = open(os.path.join(RAR, "cards", "index.html"), encoding="utf-8").read()
    html = rc.cartridge(page, card, files)
    out_dir = out_dir or _mods()[0].home()
    path = os.path.join(out_dir, slug + ".card.html")
    with open(path, "wb") as f:
        f.write(html)
    rar = rar_of(int(card["seed"]), (b.get("hatched") or time.strftime("%Y-%m-%d")) + "T00:00Z", rid)
    return path, card, rar, len(blob)


def hatch(card_path, home_dir):
    """The way back: a buddy's card, read and checked by RAR, its egg verified by rapp.py, hatched into a home.
    Writes buddy.json, buddy-frames.jsonl and buddy-rappid.txt there; the stream must verify after landing."""
    rc = _rar()
    _, frames = _mods()
    R = frames.R
    got = rc.read_cartridge(open(card_path, "rb").read())
    eggs = [b for p, b in got["files"].items() if p.endswith(".egg")]
    if len(eggs) != 1:
        raise SystemExit("that card carries no buddy egg")
    R.verify_egg_static(eggs[0])
    manifest, files = R.read_egg(eggs[0])
    if manifest["variant"] != "organism":
        raise SystemExit("not an organism egg")
    rid = R._strict_json(files["rappid.json"])["rappid"]
    card = json.loads(files["buddy/card.json"])
    os.makedirs(home_dir, exist_ok=True)
    with open(os.path.join(home_dir, "buddy-frames.jsonl"), "wb") as f:
        f.write(files["buddy/stream.jsonl"])
    with open(os.path.join(home_dir, "buddy-rappid.txt"), "w") as f:
        f.write(rid + "\n")
    with open(os.path.join(home_dir, "buddy.json"), "w") as f:
        json.dump({"active": True, "buddy": card, "voice": "canned"}, f, indent=2, ensure_ascii=False)
    return rid, card, manifest
