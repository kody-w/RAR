"""Stage 2 of the official run: stamp each painted sheet into a 1st Edition face, signed with RAR's edition key."""
import json, os, sys
RAR = sys.argv[1]; KEY = os.path.expanduser("~/.rar/keys/first-edition.pem")
sys.path.insert(0, os.path.join(RAR, "cards"))
import rar_card as rc
SHEETS = os.path.expanduser("~/.rar/sheets"); OUT = os.path.join(RAR, "cards/faces/first-edition/cards")
keys = json.load(open(os.path.join(RAR, "cards/editions.json")))["keys"]; kid = keys[0]["id"]
holo = json.load(open(os.path.join(RAR, "cards/holo_cards.json")))
reg = {a["name"]: a for a in json.load(open(os.path.join(RAR, "registry.json")))["agents"]}
aud = json.load(open(os.path.join(RAR, "api/v1/audience/map.json")))["map"]; G = rc.genres()
OFFICIAL = [c for c in json.load(open(os.path.join(RAR, "api/v1/cards.json")))["cards"] if c.get("verified")]
def gof(c): return rc.genre_of(reg.get(c["name"]) or {"name": c["name"], "title": c["title"], "tags": c.get("what", "").lower().split()}, aud.get(c["name"], "x"), G)
ORDER = {c["name"]: i + 1 for i, c in enumerate(sorted(OFFICIAL, key=lambda c: (gof(c), c["title"].lower(), c["name"])))}
def stats(c):   # true numbers from the agent itself (CARDS.md §8.8)
    e = reg.get(c["name"])
    if not e: return None
    st = {}
    if isinstance(e.get("_lines"), int) and e["_lines"] > 0: st["hp"] = str(max(10, min(990, round(e["_lines"] / 10) * 10)))
    deps = [d for d in e.get("dependencies") or [] if isinstance(d, str)]
    if deps: st["evolves"] = (reg.get(deps[0], {}).get("display_name") or deps[0])[:60]
    needs = [str(x)[:60] for x in (e.get("requires_env") or []) if x][:5]
    if needs: st["needs"] = needs
    return st or None
# Parallels are numbered across the set in painting order, so press after every sheet is painted (CARDS.md §8.9).
PAINTED = {}
for c in OFFICIAL:
    lp = os.path.join(SHEETS, rc.card_id(c) + ".layers.json")
    if os.path.exists(lp): PAINTED[c["name"]] = json.load(open(lp))["layers"]["moment"]
SERIAL = {}
for par in [n for n, _ in rc.PARALLELS]:
    names = sorted((m, nm) for nm, m in PAINTED.items() if rc.parallel_of(m) == par)
    for k, (_, nm) in enumerate(names, 1): SERIAL[nm] = (par, "%02d/%02d" % (k, len(names)) if len(names) > 1 else "1/1")
def rookie(c):   # never updated since it was first published: its rookie card (§8.9)
    e = reg.get(c["name"]) or {}
    return bool(e.get("_first_commit_sha")) and e.get("_first_commit_sha") == e.get("_latest_commit_sha")
n = 0
for c in json.load(open(os.path.join(RAR, "api/v1/cards.json")))["cards"]:
    sp = os.path.join(SHEETS, rc.card_id(c) + ".png"); out = os.path.join(OUT, rc.card_id(c) + ".json")
    if not c.get("verified") or not os.path.exists(sp) or os.path.exists(out):
        continue
    lp = sp[:-4] + ".layers.json"
    if not os.path.exists(lp):
        print("skipped (no layers: painted before §8.5):", c["name"]); continue
    painted = json.load(open(lp))
    st = rc.stamp_sheet(open(sp, "rb").read(), 1, 1)
    h = holo.get(c["name"], {})
    front = {"art": {"jpeg": __import__("base64").b64encode(st["jpeg"]).decode()}, "badges": []}
    rr = rc.time_rarity(painted["layers"]["moment"], painted["layers"]["weather"])
    front["badges"] = (["1ST EDITION"] + (["RC"] if rookie(c) else []) + [m for m in rr["marks"] if m != "FULL ART"])[:4]
    if "MIRROR" in rr["marks"]:   # lenticular: a second cut from the far side of the sheet
        front["art2"] = {"jpeg": __import__("base64").b64encode(rc.stamp_sheet(open(sp, "rb").read(), 1, 1, at=rc.lenticular_cut)["jpeg"]).decode()}
    sx = stats(c)
    if sx: front["stats"] = sx
    if h.get("title"): front["subtitle"] = h["title"][:80]
    gs = rc.genre_of(reg.get(c["name"]) or {"name": c["name"], "title": c["title"], "tags": c.get("what", "").lower().split()}, aud.get(c["name"], "x"), G)
    front["type_line"] = " — ".join(rc.genre_title(gs, G))[:80]
    ab = [{"keyword": a.get("keyword", "")[:24], "text": a.get("text", "")[:240]} for a in h.get("abilities", [])][:2]
    front["text"] = ab or [{"keyword": "", "text": c.get("what", "")[:240]}]
    if h.get("flavor_text"): front["flavor"] = h["flavor_text"][:200]
    if isinstance(h.get("power"), int) and isinstance(h.get("toughness"), int): front["corner"] = f"{h['power']}/{h['toughness']}"
    face = {"face": "rar-face/1", "pack": "first-edition", "card": c["name"], "title": "1st Edition", "artist": "RAR", "license": "MIT",
            "palette": st["palette"], "frame": rr["frame"], "foil": rr["foil"], "front": front,
            "genre": gs, "painted": painted,
            **({"parallel": {"name": SERIAL[c["name"]][0], "serial": SERIAL[c["name"]][1]}} if c["name"] in SERIAL else {}),
            "number": "%03d/%03d" % (ORDER[c["name"]] + (len(OFFICIAL) if rr["tier"] == "MYTHIC" else 0), len(OFFICIAL))}   # mythic: a secret rare, past the set
    face = rc.sign_edition(face, c["seed"], KEY, "1st", kid, pq_path=os.path.expanduser("~/.rar/keys/first-edition.mldsa.seed"),
                           sheet=st["stamp"]["sheet"], cut=st["stamp"]["cut"])
    rc.check_face(face); assert rc.check_edition(face, c["seed"], keys)
    open(out, "w").write(rc.canonical_json(face) + "\n"); n += 1
print("pressed", n)
