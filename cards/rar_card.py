#!/usr/bin/env python3
"""rar_card: the reference implementation of RAR Cards v2 (CARDS.md is the contract).

Chants, seeds, links and public proofs use only the standard library. Locks and seals (sealed cards) need the
`cryptography` package and import it only when used.

    python rar_card.py chant SEED            the seven words for a seed
    python rar_card.py seed WORD x7          the seed for a chant
    python rar_card.py public KIND NAME      a public card's seed, chant and link (team: --catalog owner/repo)
    python rar_card.py page                  re-inline card.js into cards/index.html and re-pin its CSP
    python rar_card.py press SHEET --title T --by NAME [--what LINE] [--run 6] [--agent F.py] [-o DIR]
                                             make your own cards: a run stamped from one sheet (needs Pillow)
    python rar_card.py agent CARD.card.html [-o DIR]   load a card's agent into a Brainstem (checked first)
    python rar_card.py faces [--check]       build (or check) api/v1/faces.json and api/v1/faces/<pack>/<card>.json
    python rar_card.py cartridge NAME|LINK   one .html that holds the card and its files, verifiable and offline
    python rar_card.py gist NAME|LINK|CARD.card.html [--secret]   press a card into a gist of its own (needs gh, signed in)
                                             open, agent and gist also take a gist's link instead of a file
    python rar_card.py vectors               regenerate tests/rar_card_vectors.json (Python and card.js must match)
"""
import base64
import calendar, hashlib, math, time, urllib.request
import json
import os
import re
import secrets
import sys
import urllib.parse
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent          # cards/
REPO = HERE.parent
VENDOR = HERE / "vendor" / "rapp-1"            # rapp-html/1 reference producer and reader, pinned (PINS.json)
CARD = "rar/2"
PAGE = "https://kody-w.github.io/RAR/cards/"
SEED_BITS = 70
WORDLIST_SHA256 = "b0c95bc1a1264ab2e3173c38a0c2c21815523009e609d4274c5fe28c94989fed"
SOUNDALIKE = frozenset({"HEW", "HUE", "KNIGHT", "MOAT", "MOTE", "NIGHT"})
SCRYPT_N, SCRYPT_R, SCRYPT_P = 2 ** 17, 8, 1
LOCK_AAD = b"rar/2 lock"
SEAL_INFO = b"rar/2 seal"
SEAL_MAGIC = b"RC2"
SEAL_MAGIC_PQ = b"RC3"            # hybrid: X25519 and ML-KEM-768 (CARDS.md §5, §8.12)
SEAL_INFO_PQ = b"rar/2 seal pq"
KINDS = ("agent", "stack", "egg", "brainstem", "archive", "key")
MADE_FIELDS = ("card", "kind", "name", "title", "what", "by", "version", "made", "stamp", "files")


# ── 1. seeds and chants ──────────────────────────────────────────────────────────────────────────
def _load_words():
    src = (REPO / "rapp_sdk.py").read_text(encoding="utf-8")
    words = re.search(r'MNEMONIC_WORDS = """(.*?)"""', src, re.S).group(1).split()
    if hashlib.sha256(("\n".join(words) + "\n").encode()).hexdigest() != WORDLIST_SHA256:
        raise RuntimeError("rapp_sdk.MNEMONIC_WORDS changed: the chant word list is the protocol")
    return words


WORDS = _load_words()
INDEX = {w: i for i, w in enumerate(WORDS)}


def chant_of(seed):
    seed = int(seed)
    if not 0 <= seed < 1 << SEED_BITS:
        raise ValueError("a seed is an integer in [0, 2^70)")
    return [WORDS[(seed >> (10 * i)) & 1023] for i in range(7)]


def read_chant(text):
    """Seven words, in any case, separated by spaces, hyphens, dots or commas. Nothing is guessed."""
    words = [w for w in re.split(r"[\s,.\-]+", str(text).upper()) if w] if isinstance(text, str) else [str(w).upper() for w in text]
    if len(words) != 7:
        raise ValueError(f"a chant is exactly seven words, not {len(words)}")
    unknown = [w for w in words if w not in INDEX]
    if unknown:
        raise ValueError(f"not chant words: {', '.join(unknown)}")
    return words


def seed_of(chant):
    return sum(INDEX[w] << (10 * i) for i, w in enumerate(read_chant(chant)))


def _first70(data):
    return int.from_bytes(hashlib.sha256(data).digest(), "big") >> (256 - SEED_BITS)


def public_seed(kind, name, catalog=None):
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if catalog:
        return _first70(f"rar/2 team\0{catalog}\0{kind}\0{name}".encode())
    return _first70(f"rar/2 public\0{kind}\0{name}".encode())


def made_seed(card):
    """A made card's seed: a fingerprint of its own record (files included), so its words name exactly its content."""
    core = {k: card[k] for k in MADE_FIELDS if k in card}
    return _first70(("rar/2 made\0" + canonical_json(core)).encode("utf-8"))


def stamp_cut(w, h, sheet_hex, n):
    """Where card n of a print run is cut from a w×h sheet whose bytes hash to sheet_hex (CARDS.md §8.1)."""
    if not re.fullmatch(r"[0-9a-f]{64}", sheet_hex) or n < 1:
        raise ValueError("a cut needs the sheet's fingerprint and the card's number")
    d = hashlib.sha256(f"rar/2 stamp\0{sheet_hex}\0{n}".encode()).digest()
    u = lambda i: (d[i] * 256 + d[i + 1]) / 65536
    zoom = 1 + u(0) * 0.06                     # 1.00 to 1.06: always the heart of the picture
    ch = int(min(h, w * 7 / 5) / zoom)
    cw = int(ch * 5 / 7)
    at = lambda room, size, v: max(0, min(room, math.floor(room / 2 + (v * 2 - 1) * 0.02 * size)))
    return {"x": at(w - cw, cw, u(2)), "y": at(h - ch, ch, u(4)), "w": cw, "h": ch}   # centered, give or take 2%


STAMP = {"width": 750, "height": 1050, "ask": "1536x1024", "max": 120000, "run": 6}


# ── The prompt (CARDS.md §8.5). Every sheet is painted under one prompt built from seven layers, always in this
# order: RAR's own words, the series (the pack or run), the card's genre and sub-genre, the card itself (from its
# agent.py or record), the moment it was painted (UTC) and the weather where it was painted. The layers are kept in
# the card's face, so anyone can see exactly what was asked for. card.js composePrompt is the same, word for word.
PROMPT_ORDER = ("rar", "series", "genre", "subgenre", "card", "moment", "weather")
PROMPT_LABELS = {"series": "Series", "genre": "Genre", "subgenre": "Sub-genre", "card": "This card",
                 "moment": "Painted at", "weather": "Weather where it was painted"}
RAR_PROMPT = ("A wide, richly detailed illustration for a set of RAR trading cards, full bleed edge to edge, with "
              "interesting details spread across the whole picture so any part of it could be a card. No text, no "
              "letters, no numbers, no logos, no border, no frame.")
GENRES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "genres.json")


def compose_prompt(layers):
    """The one prompt a sheet is painted under, from its layers (all seven, each a short string)."""
    if not isinstance(layers, dict) or set(layers) != set(PROMPT_ORDER) or not all(isinstance(layers[k], str) and 0 < len(layers[k]) <= 700 for k in PROMPT_ORDER):
        raise ValueError("a prompt needs all seven layers: " + ", ".join(PROMPT_ORDER))
    return "\n".join(layers[k] if k == "rar" else PROMPT_LABELS[k] + ": " + layers[k] for k in PROMPT_ORDER)


def genres():
    with open(GENRES_PATH, encoding="utf-8") as f:
        return json.load(f)


def genre_of(entry, audience="x", g=None):
    """'genre/subgenre' for a catalog entry (registry agent or stack): its own `genre` if it names a real one, else the
    first rule one of its words matches, else the fallback for its audience (b, c or x)."""
    g = g or genres()
    own = str(entry.get("genre") or "")
    if "/" in own and own.split("/")[1] in g["list"].get(own.split("/")[0], {}).get("sub", {}):
        return own
    words = set()
    for t in list(entry.get("tags") or []) + [entry.get("category") or "", entry.get("name") or "", entry.get("display_name") or entry.get("title") or ""]:
        t = str(t).lower(); words.add(t)
        words.update(w for w in re.split(r"[^a-z0-9]+", t) if w)
    up = str((entry.get("industry_context") or {}).get("upstream_path") or "").split("/")
    if len(up) > 2: words.add(up[2])
    words -= {"agent", "agents"}
    for r in g["rules"]:
        if words & set(r["any"]):
            return r["to"]
    return g["fallback"].get(audience, g["fallback"]["x"])


def genre_title(gs, g=None):
    g = g or genres(); a, b = gs.split("/")
    return g["list"][a]["title"], g["list"][a]["sub"][b]["title"]


WMO = ((0, 1, "clear skies"), (2, 3, "clouds"), (45, 48, "fog"), (51, 57, "drizzle"), (61, 67, "rain"), (71, 77, "snow"),
       (80, 82, "rain showers"), (85, 86, "snow showers"), (95, 99, "a thunderstorm"))


def weather_words(code, temp_c):
    """A weather reading in words (card.js weatherWords, the same): '<conditions>, <n>°C', or 'unknown'."""
    try:
        code = int(code)
    except (TypeError, ValueError):
        return "unknown"
    cond = next((w for lo, hi, w in WMO if lo <= code <= hi), None)
    if cond is None:
        return "unknown"
    return cond + (", %d\u00b0C" % round(float(temp_c)) if isinstance(temp_c, (int, float)) else "")


def weather_here():
    """The weather where this press is, as rapp_dogg reads it: the coordinates come only from RAPP_AMBIENT_LATLON or
    ~/.rapp-ambient on this computer; nothing geolocates. Only the words are kept, never the coordinates."""
    latlon = os.getenv("RAPP_AMBIENT_LATLON")
    local = os.path.expanduser("~/.rapp-ambient")
    if not latlon and os.path.exists(local):
        latlon = open(local).read().strip()
    if not latlon:
        return "unknown"
    try:
        lat, lon = [round(float(x), 1) for x in latlon.split(",")[:2]]
        url = "https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s&current=weather_code,temperature_2m" % (lat, lon)
        with urllib.request.urlopen(url, timeout=10) as r:
            cur = json.loads(r.read().decode()).get("current", {})
        return weather_words(cur.get("weather_code"), cur.get("temperature_2m"))
    except Exception:
        return "unknown"


def moment(t=None):
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t))


# ── Rarity from the moment (CARDS.md §8.6). A painted card's look comes from when it was painted (its `moment`
# layer, UTC) and the weather, by fixed rules, so it can't be chosen, only caught. On an edition the moment is
# signed, so its rarity is proven; on a made card it is the maker's word. card.js timeRarity is the same.
SYNODIC = 29.530588853          # days from one new moon to the next
NEW_MOON = 947182440            # 2000-01-06T18:14Z, a new moon, in Unix seconds
TIERS = ("COMMON", "UNCOMMON", "RARE", "MYTHIC")


def time_rarity(at, weather="unknown"):
    """-> {tier, marks, frame, foil} for a moment 'YYYY-MM-DDTHH:MMZ'. Marks, in order:
    FULL ART (an odd minute: the art runs edge to edge), ON THE HOUR (minute 00), MIRROR (HH:MM reads the same both
    ways), MIDNIGHT (hour 00), TWIN DATE (day = month), FULL MOON (within 18 hours of one), STORM (thunder or snow).
    Tier: no marks common, one uncommon, two rare, three or more mythic. Foil: mythic and rare holo, uncommon
    shimmer, common none."""
    m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)Z", str(at))
    if not m:
        raise ValueError("a moment is YYYY-MM-DDTHH:MMZ")
    y, mo, d, hh, mm = (int(x) for x in m.groups())
    import calendar
    days = (calendar.timegm((y, mo, d, hh, mm, 0)) - NEW_MOON) / 86400
    phase = (days % SYNODIC) / SYNODIC
    hhmm = "%02d%02d" % (hh, mm)
    marks = [k for k, on in (("FULL ART", mm % 2 == 1), ("ON THE HOUR", mm == 0), ("MIRROR", hhmm == hhmm[::-1]),
                             ("MIDNIGHT", hh == 0), ("TWIN DATE", d == mo), ("FULL MOON", abs(phase - 0.5) * SYNODIC <= 0.75),
                             ("STORM", "thunderstorm" in str(weather) or "snow" in str(weather))) if on]
    tier = TIERS[min(len(marks), 3)]
    return {"tier": tier, "marks": marks, "frame": "full" if "FULL ART" in marks else "gilt",
            "foil": {"MYTHIC": "holo", "RARE": "holo", "UNCOMMON": "shimmer"}.get(tier, "none")}


# ── Numbered parallels (CARDS.md §8.9): a few minutes of each hour print a parallel. The set's cards that landed in
# one are numbered in the order they were painted, so "07/25" means the 7th of 25, and a lone one is 1/1.
PARALLELS = (("BLACK", lambda m: m == 59), ("GOLD", lambda m: m % 15 == 7), ("SILVER", lambda m: m % 10 == 3))


def parallel_of(at):
    """The parallel a moment prints, or None (card.js parallelOf, the same)."""
    m = int(re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:(\d\d)Z", str(at)).group(1))
    return next((n for n, on in PARALLELS if on(m)), None)


def _jsround(x):   # JavaScript's Math.round, so the appraisal is the same number in both
    return math.floor(x + 0.5)


def print_quirks(seed):
    """What an appraisal measures (card.js print, the same). Never drawn."""
    h = hashlib.sha256(("rar/2 print\0" + str(seed)).encode()).digest(); i = [0]
    def u():
        v = h[i[0]] / 255; i[0] += 1; return v
    pm = lambda mx: _jsround((u() * 2 - 1) * mx * 10) / 10
    sub = lambda v: 8.5 if v < 0.06 else 9 if v < 0.2 else 9.5 if v < 0.45 else 10
    p = {"lr": _jsround((50 + pm(9)) * 10) / 10}
    p["tb"] = _jsround((50 + pm(9)) * 10) / 10
    p["ink"] = _jsround((0.98 + u() * 0.04) * 1000) / 1000
    p["corners"], p["edges"], p["surface"], p["misprint"] = sub(u()), sub(u()), sub(u()), None
    roll = h[i[0]] * 256 + h[i[0] + 1]; i[0] += 2
    if roll < 655:
        side = -1 if u() < 0.5 else 1
        p["misprint"], p["lr"] = "miscut", _jsround((50 + side * (15 + u() * 12)) * 10) / 10
    elif roll < 983:
        p["misprint"], p["ink"] = "ink flood", 1.12
    elif roll < 1147:
        p["misprint"] = "foil shift"
    elif roll < 1163:
        p["misprint"] = "inverted back"
    return p


GRADES = {10: "GEM MINT", 9: "MINT", 8: "NM-MT", 7: "NEAR MINT", 6: "EX-MT", 5: "EXCELLENT"}


def appraise(seed):
    """A card's grade, from its seed (card.js appraise, the same): what a grading service would find (§8.7)."""
    p = print_quirks(seed)
    worst = max(p["lr"], 100 - p["lr"], p["tb"], 100 - p["tb"])
    cg = 10 if worst <= 55 else 9 if worst <= 60 else 8 if worst <= 65 else 7 if worst <= 70 else 6 if worst <= 75 else 5
    g = math.floor(min(cg, p["corners"], p["edges"], p["surface"]))
    if p["misprint"] == "ink flood": g = min(g, 8)
    if p["misprint"] == "foil shift": g = min(g, 9)
    return {"grade": g, "label": GRADES[g], "cert": hashlib.sha256(("rar/2 appraisal\0" + str(seed)).encode()).hexdigest()[:10].upper(),
            "misprint": p["misprint"]}


def pop_report(faces, by_name):
    """The population report (§8.10): every signed card's rarity, parallel and grade, and how many share each."""
    rows = []
    for f in faces:
        c = by_name[f["card"]]; L = f["painted"]["layers"]; r = time_rarity(L["moment"], L["weather"]); a = appraise(c["seed"])
        par = f.get("parallel") or {}
        rows.append({"card": c["name"], "title": c["title"], "number": f.get("number", ""), "tier": r["tier"], "marks": r["marks"],
                     "parallel": par.get("name", ""), "serial": par.get("serial", ""), "grade": str(a["grade"]), "label": a["label"],
                     "cert": a["cert"], "rookie": "RC" if "RC" in (f.get("front") or {}).get("badges", []) else ""})
    pop = {}
    for r in rows:
        k = f'{r["tier"]} {r["label"]} {r["grade"]}' + (f' {r["parallel"]}' if r["parallel"] else "")
        pop[k] = pop.get(k, 0) + 1
    for r in rows:
        r["pop"] = str(pop[f'{r["tier"]} {r["label"]} {r["grade"]}' + (f' {r["parallel"]}' if r["parallel"] else "")])
    return {"pop": "rar-pop/1", "set": "1st Edition", "cards": sorted(rows, key=lambda r: r["number"]),
            "totals": {k: str(v) for k, v in sorted(pop.items())}}


# ── Rars (CARDS.md §12): what lives on a card. Every rule here is fixed by cards/spec/vectors.json.
def _h(tag, *parts):
    return hashlib.sha256(("rar/2 " + tag + "\0" + "\0".join(str(x) for x in parts)).encode()).digest()


WORLDS = (("earth", 205), ("mars", 30), ("simulation", 21))          # out of 256: about 80%, 12%, 8%


def home(seed):
    """A card's home: a world and a cell 0.5 degrees across (about 50 km), even over the sphere. Never a point (§12.2)."""
    h = _h("home", seed)
    u1, u2 = int.from_bytes(h[0:4], "big") / 2 ** 32, int.from_bytes(h[4:8], "big") / 2 ** 32
    lat, lng = math.degrees(math.asin(2 * u1 - 1)), u2 * 360 - 180
    clat, clng = math.floor(lat * 2) / 2 + 0.25, math.floor(lng * 2) / 2 + 0.25
    world, n = None, h[8]
    for w, share in WORLDS:
        if n < share:
            world = w; break
        n -= share
    return {"world": world, "cell": "%s%05.2f %s%06.2f" % ("N" if clat >= 0 else "S", abs(clat), "E" if clng >= 0 else "W", abs(clng)),
            "lat": "%.2f" % clat, "lng": "%.2f" % clng}


def sky(at, lng):
    """The sky over a place at a moment: dawn, day, dusk or night, by local solar time (§12.3)."""
    m = re.fullmatch(r"\d{4}-\d\d-\d\dT(\d\d):(\d\d)Z", at)
    hour = (int(m.group(1)) + int(m.group(2)) / 60 + float(lng) / 15) % 24
    return "dawn" if 5 <= hour < 7 else "day" if 7 <= hour < 17 else "dusk" if 17 <= hour < 19 else "night"


def moon(at):
    """The moon at a moment: new, waxing, full or waning (§12.3)."""
    t = calendar.timegm(time.strptime(at, "%Y-%m-%dT%H:%MZ"))
    age = ((t - NEW_MOON) / 86400) % SYNODIC
    return "new" if age < 1.85 or age > SYNODIC - 1.85 else "full" if abs(age - SYNODIC / 2) < 1.85 else "waxing" if age < SYNODIC / 2 else "waning"


WEATHER_BUCKETS = (("storm", ("thunder", "hail")), ("snow", ("snow",)), ("rain", ("rain", "drizzle", "shower")),
                   ("fog", ("fog", "mist")), ("cloud", ("cloud", "overcast")), ("clear", ("clear", "sun", "fair")))


def weather_bucket(words):
    w = str(words).lower()
    return next((b for b, keys in WEATHER_BUCKETS if any(k in w for k in keys)), "unknown")


TYPES = ("awe", "joy", "calm", "courage", "wonder", "longing", "grief", "first")


def conditions(seed, at, weather):
    """Everything a Rar's species comes from: its home, and the sky, moon and weather at its moment (§12.3)."""
    hm = home(seed)
    return {"world": hm["world"], "cell": hm["cell"], "sky": sky(at, hm["lng"]), "moon": moon(at), "weather": weather_bucket(weather)}


def species_key(c):
    """The species pool a set of conditions opens: the same conditions always open the same pool (§12.3)."""
    return "/".join((c["world"], c["sky"], c["moon"], c["weather"]))


def shiny(seed, rappid):
    """Shiny for this owner: about 1 in 4096, from the card and the owner's rappid together (§12.6)."""
    h = _h("shiny", seed, rappid)
    return int.from_bytes(h[:2], "big") < 16


CRY_STEPS = ("1", "9/8", "5/4", "4/3", "3/2", "5/3", "15/8", "2")
CRY_WAVES = ("sine", "triangle", "square", "sawtooth")


def cry(seed):
    """A Rar's cry: five notes from its seed, played by the page (§12.7). Strings only."""
    h = _h("cry", seed)
    base = 180 + h[0] * 2
    notes = []
    for i in range(5):
        a, b = CRY_STEPS[h[1 + i] % 8].split("/") if "/" in CRY_STEPS[h[1 + i] % 8] else (CRY_STEPS[h[1 + i] % 8], "1")
        notes.append({"hz": str(base * int(a) // int(b)), "ms": str(60 + h[6 + i] % 120)})
    return {"wave": CRY_WAVES[h[11] % 4], "notes": notes}


# ── The base card (CARDS.md §0): a deck of cards you earn, as Howard's Alaska Card made them. Everything else is optional.
DECK = "rar-deck/1"
DECK_KEYS = {"deck", "id", "title", "by", "place", "claim", "series", "tiers", "ranks", "back", "cards"}
CARD_KEYS = {"id", "title", "line", "story", "tier", "points", "series", "serial", "mark", "scene"}
SLUG = r"[a-z0-9][a-z0-9-]{0,47}"


def check_deck(d):
    """A deck (rar-deck/1), checked. Strings only; a place is a name, never a point; a claim link ends in ?c= or #c=."""
    if not isinstance(d, dict) or d.get("deck") != DECK or not DECK_KEYS <= set(d) or set(d) - DECK_KEYS - {"art", "x"}:
        raise ValueError("not a rar-deck/1")
    if not re.fullmatch(SLUG, str(d["id"])) or not all(isinstance(d[k], str) and d[k].strip() for k in ("title", "by", "place")):
        raise ValueError("a deck has an id (lower-case, dashes), a title, a maker and a place (a name, never a point)")
    if not (isinstance(d["claim"], str) and re.fullmatch(r"https://[^\s?#]+[?#]c=", d["claim"])):
        raise ValueError("a deck's claim link is https and ends in ?c= or #c=: the card's id follows it")
    if not (isinstance(d["series"], dict) and d["series"] and all(re.fullmatch(SLUG, k) and isinstance(v, str) for k, v in d["series"].items())):
        raise ValueError("a deck has at least one series")
    if not (isinstance(d["tiers"], list) and d["tiers"] and all(isinstance(t, str) and re.fullmatch(SLUG, t) for t in d["tiers"]) and len(set(d["tiers"])) == len(d["tiers"])):
        raise ValueError("a deck's tiers are its own names, lowest first")
    rk = d["ranks"]
    if not (isinstance(rk, list) and rk and all(isinstance(r, list) and len(r) == 2 and isinstance(r[0], str) and re.fullmatch(r"\d{1,6}", r[0]) and isinstance(r[1], str) for r in rk)
            and rk[0][0] == "0" and [int(r[0]) for r in rk] == sorted(int(r[0]) for r in rk)):
        raise ValueError("ranks are [cred, name] pairs, from 0 up")
    if not (isinstance(d["back"], list) and all(isinstance(b, str) and re.fullmatch(SLUG, b) for b in d["back"])):
        raise ValueError("a deck's back is the list of things a holder writes on a card")
    ids = set()
    for c in d["cards"]:
        if not isinstance(c, dict) or not {"id", "title", "line", "tier", "points", "series"} <= set(c) or set(c) - CARD_KEYS:
            raise ValueError("a card has id, title, line, tier, points and series (story, serial, mark and scene are optional)")
        if c["id"] in ids or not re.fullmatch(SLUG, c["id"]) or c["tier"] not in d["tiers"] or c["series"] not in d["series"] \
                or not (isinstance(c["points"], str) and re.fullmatch(r"\d{1,5}", c["points"])) or not all(isinstance(v, str) for v in c.values()):
            raise ValueError("card " + str(c.get("id")) + " isn't well formed")
        ids.add(c["id"])
    if not ids:
        raise ValueError("a deck has at least one card")
    return d


def deck_in_page(html):
    """The deck a card page carries in <script type="application/json" id="rar-deck">, checked."""
    m = re.search(r'<script type="application/json" id="rar-deck">(.*?)</script>', html, re.S)
    if not m:
        raise ValueError("that page carries no rar-deck")
    return check_deck(json.loads(m.group(1)))


def new_deck(title, by, place, claim, deck_id=None):
    """A person's own deck: their profile, which their posts are cards in (§0.2)."""
    did = deck_id or (re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40].strip("-") or "deck")
    return check_deck({"deck": DECK, "id": did, "title": title, "by": by, "place": place, "claim": claim,
                       "series": {"posts": "Posts"}, "tiers": ["common", "uncommon", "rare", "mythic"], "ranks": [["0", "New"]],
                       "back": ["date", "location", "witness", "story", "photo"], "cards": [{"id": "hello", "title": "Hello", "line": "My first card.",
                       "tier": "common", "points": "0", "series": "posts"}]})


def post(d, line, title=None, story=None, at=None, series="posts", tier=None, points="0"):
    """A post: a new card in a person's deck, its id its moment (§0.2). Returns the deck, checked."""
    at = at or moment()
    cid = re.sub(r"[^a-z0-9]+", "-", at.lower()).strip("-")
    n, base = 2, cid
    while any(c["id"] == cid for c in d["cards"]):
        cid, n = base + "-" + str(n), n + 1
    line = " ".join(str(line).split())
    if not line or len(line) > 280:
        raise ValueError("a post's line is 1 to 280 characters; more goes in its story")
    if series not in d["series"]:
        d = dict(d, series=dict(d["series"], **{series: series.replace("-", " ").title()}))
    card = {"id": cid, "title": title or line[:40], "line": line, "tier": tier or d["tiers"][0], "points": str(points), "series": series}
    if story:
        card["story"] = str(story)
    return check_deck(dict(d, cards=d["cards"] + [card]))


def claim_link(d, card_id):
    return d["claim"] + card_id


def deck_seed(deck_id, card_id):
    """Optional (the chant extension): a deck card's own seed, the same for everyone."""
    return int.from_bytes(_h("deck", deck_id, card_id)[:8], "big")


def cred(d, earned):
    """Points and rank from the cards earned (ids); each card counts once."""
    pts = sum(int(c["points"]) for c in d["cards"] if c["id"] in set(earned))
    return {"cred": str(pts), "rank": [r[1] for r in d["ranks"] if int(r[0]) <= pts][-1]}


RARS_PATH = HERE / "rars.json"


def rars():
    return json.loads(RARS_PATH.read_text(encoding="utf-8"))


def species(c, table=None):
    """A Rar's species from its conditions: the family is its world and weather, the form its sky and moon. Its Rardex
    number counts families in table order, 16 forms each (§12.3)."""
    t = table or rars()
    worlds = list(t["worlds"])
    fams = [f for w in worlds for f in t["worlds"][w]["families"]]
    fi = next(i for i, f in enumerate(fams) if worlds[i // 7] == c["world"] and f["weather"] == c["weather"])
    forms = list(t["forms"])
    oi = forms.index(c["sky"] + "/" + c["moon"])
    return {"no": "%03d" % (fi * len(forms) + oi + 1), "name": t["forms"][forms[oi]] + " " + fams[fi]["name"],
            "family": fams[fi]["name"], "lore": fams[fi]["lore"]}


def rar_type(genre=None, feeling=None, table=None):
    """A Rar's type: from the feeling a person gave its moment, else from the card's genre (§12.3)."""
    t = table or rars()
    f = str(feeling or "").lower()
    hit = next((x for x in t["types"] if x in f), None)
    return hit or t["genre_type"].get(str(genre or "").split("/")[0], "wonder")


# ── The card as text (CARDS.md §8.13): for terminals. card.js asciiCard draws the same characters, line for line.
ASCII_W = 38


def wrap_text(t, w):
    out, line = [], ""
    for word in str(t or "").split():
        while len(word) > w:
            if line:
                out.append(line); line = ""
            out.append(word[:w]); word = word[w:]
        if not word:
            continue
        if not line:
            line = word
        elif len(line) + 1 + len(word) <= w:
            line += " " + word
        else:
            out.append(line); line = word
    if line:
        out.append(line)
    return out


# The card's robot (store.html genAsciiArt and ASCII_PARTS, copied as is): six lines picked from the agent's name.
ASCII_PARTS = {
    "heads":  ["  .---.", "  /===\\", "  {===}", "  <===>", "  [===]", "  (===)", "  |===|", "  #===#"],
    "eyes":   [" |o  o|", " |*  *|", " |@  @|", " |>  <|", " |^  ^|", " |-  -|", " |.  .|", " |0  0|"],
    "mouths": [" | -- |", " | \\/ |", " | .. |", " | == |", " | <> |", " | ~~ |", " | :: |", " | ## |"],
    "bodies": [" |####|", " |/\\/\\|", " |++++|", " |~~~~|", " |::::|", " |<><>|", " |%%%%|", " |xxxx|"],
    "legs":   ["  /||\\", "  /  \\", "  |  |", "  \\  /", "  _/\\_", "  ][  ", "  {  }", "  \\||/"],
    "bases":  [" /    \\", " ======", " ------", " ~~~~~~", " ######", " ||||||", " <<<>>>", " ......"],
}


def ascii_robot(name):
    """The store's genAsciiArt: a 32-bit string hash of the name (UTF-16 code units, as JavaScript reads them)."""
    acc = 0
    for ch in str(name):
        o = ord(ch)
        u = o if o < 0x10000 else 0xD800 + ((o - 0x10000) >> 10)
        acc = ((acc << 5) - acc + u) & 0xFFFFFFFF
        if acc >= 0x80000000:
            acc -= 0x100000000
    h = abs(acc)
    keys = ["heads", "eyes", "mouths", "bodies", "legs", "bases"]
    return [ASCII_PARTS[k][abs((h * (i + 4)) % len(ASCII_PARTS[k]))] for i, k in enumerate(keys)]


def ascii_card(c, f=None):
    """A card (its catalog record c, and its face f if it has one) as a box of text, ASCII_W characters inside."""
    W, rows = ASCII_W, []
    front = (f or {}).get("front") or {}
    st = front.get("stats") if isinstance(front.get("stats"), dict) else {}
    def row(t):
        rows.append("\u2502 " + str(t).ljust(W)[:W] + " \u2502")
    def both(l, r):
        l, r = str(l), str(r or "")
        if len(l) + 1 + len(r) > W:
            l = l[:max(0, W - len(r) - 2)] + "\u2026"
        row(l + " " * max(0, W - len(l) - len(r)) + r)
    def rule():
        rows.append("\u251c" + "\u2500" * (W + 2) + "\u2524")
    rows.append("\u256d" + "\u2500" * (W + 2) + "\u256e")
    both(c["title"], "HP " + st["hp"] if st.get("hp") else "")
    if front.get("subtitle"):
        row(front["subtitle"])
    if st.get("evolves"):
        row("Evolves from " + st["evolves"])
    rule()
    mid = []
    if front.get("type_line"):
        mid.append(front["type_line"])
    try:
        if f and f.get("painted"):
            L = f["painted"]["layers"]
            r = species(conditions(c["seed"], L["moment"], L["weather"]))
            mid.append("\u2116" + r["no"] + " " + r["name"] + " \u00b7 " + rar_type(f.get("genre")).upper())
    except Exception:
        pass
    for t in mid:
        for x in wrap_text(t, W):
            row(x)
    if mid:
        rule()
    text = front.get("text") if isinstance(front.get("text"), list) else []
    if not f:
        text = [{"keyword": "", "text": c.get("what") or ""}]
    for t in text[:4]:
        for x in wrap_text(((t.get("keyword") + ": ") if t and t.get("keyword") else "") + ((t or {}).get("text") or ""), W):
            row(x)
    if front.get("flavor"):
        for x in wrap_text("\u201c" + str(front["flavor"]).strip("\"\u201c\u201d") + "\u201d", W):
            row(x)
    if isinstance(st.get("needs"), list) and st["needs"]:
        for x in wrap_text("Needs " + ", ".join(st["needs"][:3]), W):
            row(x)
    rule()
    foot = []
    if f and isinstance(f.get("number"), str):
        foot.append(f["number"])
    if f and isinstance(f.get("parallel"), dict) and f["parallel"].get("serial"):
        foot.append(f["parallel"]["name"] + " " + f["parallel"]["serial"])
    foot += (front.get("badges") or [])[:4] if isinstance(front.get("badges"), list) else []
    if not f:
        foot.append("#" + format(int(c["seed"]), "x")[:7])
    both(" \u00b7 ".join(foot), front.get("corner") or "")
    rows.append("\u2570" + "\u2500" * (W + 2) + "\u256f")
    return "\n".join(rows)


def spec_vectors():
    """The golden values that lock rar-cards/2: every rule, on fixed inputs (cards/spec/vectors.json)."""
    seeds = ["1", "42", "9007199254740993", str(public_seed("stack", "moving-day")), "18446744073709551615"]
    moments = ["2026-12-12T19:18Z", "2026-06-21T00:00Z", "2027-01-01T11:59Z", "2026-12-24T23:07Z"]
    out = {"spec": "rar-cards/2", "home": {}, "sky": {}, "moon": {}, "weather": {}, "shiny": {}, "cry": {},
           "time_rarity": {}, "parallel": {}, "appraise": {}, "chant": {}, "conditions": {}}
    for sd in seeds:
        out["home"][sd] = home(sd)
        out["cry"][sd] = cry(sd)
        out["appraise"][sd] = appraise(sd)
        out["chant"][sd] = " ".join(chant_of(int(sd)))
        out["shiny"][sd] = str(shiny(sd, "rappid:@local/example:abababababababababababababababababababababababababababababababab")).lower()
        for m in moments:
            c = conditions(sd, m, "light rain")
            out["conditions"][sd + " " + m] = dict(c, key=species_key(c), species=species(c)["no"] + " " + species(c)["name"])
    for m in moments:
        out["sky"][m + " 0"] = sky(m, "0")
        out["moon"][m] = moon(m)
        out["time_rarity"][m] = time_rarity(m, "clear sky")
        out["parallel"][m] = parallel_of(m) or ""
    for w in ("thunderstorm, 12 C", "heavy snow", "drizzle", "fog", "overcast", "clear sky", "unknown"):
        out["weather"][w] = weather_bucket(w)
    out["deck_seed"] = {"alaska-card eagle-theft": str(deck_seed("alaska-card", "eagle-theft"))}
    rare = next(str(i) for i in range(100000) if shiny(str(i), "rappid:@local/example:abababababababababababababababababababababababababababababababab"))
    out["shiny"]["first shiny seed for the example rappid"] = rare
    # §8.13-8.16: the text card, the AR scene, wear, cards-like-this and the live face's CSP
    ex_card = {"kind": "agent", "by": "Example", "name": "@example/night_ferry", "title": "Night Ferry Agent", "seed": "42", "files": {}}
    ex_face = {"front": {"subtitle": "The Ferryman", "type_line": "Productivity \u2014 Moving", "flavor": "\"Every Mac has a next one.\"",
                         "text": [{"keyword": "Carry", "text": "Moves a Mac's whole life to the next one, files and settings and all."}],
                         "corner": "3/5", "badges": ["1ST EDITION", "RC"], "stats": {"hp": "120", "needs": ["Moving Day"]}},
               "number": "007/444", "frame": "gilt", "foil": "shimmer"}
    out["ascii"] = {"night ferry": ascii_card(ex_card, ex_face), "night ferry, no face": ascii_card(ex_card)}
    out["ar_scene"] = {sd: ar_scene(sd) for sd in seeds}
    out["wear"] = {str(n): wear([{"kind": "game-used", "body": {"passed": str(n)}}]) for n in (0, 1, 9, 10, 49, 50)}
    out["fingerprint"] = {"night ferry": fingerprint(ex_card, ex_face), "night ferry, no face": fingerprint(ex_card)}
    out["live_csp"] = LIVE_CSP
    # §8.14: an egg's rapp/1 address, on RAR's sample eggs (the bytes a face pins)
    rapp, _ = _reference()
    out["egg"] = {n: rapp.egg_address(rapp.read_egg((HERE / "eggs" / n).read_bytes())[0]) for n in ("sample.egg", "sample-3d.egg")}
    return out


def prompt_layers(series, gs, card_words, at=None, weather=None, g=None):
    """The seven layers for one sheet. series: the pack's or run's prompt; gs: 'genre/subgenre'; card_words: the card."""
    g = g or genres(); a, b = gs.split("/")
    ga, gb = g["list"][a], g["list"][a]["sub"][b]
    return {"rar": RAR_PROMPT, "series": str(series)[:700], "genre": ga["title"] + ". " + ga["prompt"],
            "subgenre": gb["title"] + ". " + gb["prompt"], "card": str(card_words)[:700],
            "moment": at or moment(), "weather": weather or "unknown"}


def stamp_palette(rgba, w, h):
    """The card's colors, read from its stamped pixels (card.js stampPalette, rule for rule)."""
    low, best = [0, 0, 0, 0], []
    for y in range(0, h, 4):
        for x in range(0, w, 4):
            i = (y * w + x) * 4
            r, g, b = rgba[i], rgba[i + 1], rgba[i + 2]
            if y >= h * 2 / 3:
                low[0] += r; low[1] += g; low[2] += b; low[3] += 1
            mx, mn = max(r, g, b), min(r, g, b)
            best.append(((mx - mn) * 1000 + mx, r, g, b))
    best.sort(key=lambda t: (-t[0], -t[1], -t[2], -t[3]))
    top = best[:max(1, len(best) // 20)]
    n = len(top)
    paper = [low[k] / low[3] * 0.45 for k in range(3)]
    accent = [sum(t[k + 1] for t in top) / n for k in range(3)]
    lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    if lum(accent) < 110:
        accent = [v + (255 - v) * 0.45 for v in accent]
    h6 = lambda c: "#" + "".join(f"{max(0, min(255, int(v + 0.5) if v >= 0 else 0)):02x}" for v in c)
    return {"paper": h6(paper), "ink": "#f4f1ea" if lum(paper) < 120 else "#16130f", "accent": h6(accent),
            "frame": h6([(accent[k] + paper[k]) / 2 for k in range(3)])}


def lenticular_cut(w, h, cut):
    """A lenticular card's second cut: the same size, from the far side of the sheet (card.js lenticularCut)."""
    return {"x": 0 if cut["x"] >= (w - cut["w"]) / 2 else w - cut["w"], "y": cut["y"], "w": cut["w"], "h": cut["h"]}


def stamp_sheet(sheet, n, of, at=None):
    """Card n of a run, stamped out of a sheet (its bytes): {jpeg, palette, stamp}. Needs Pillow."""
    import io
    from PIL import Image
    img = Image.open(io.BytesIO(sheet)).convert("RGB")
    sheet_hex = hashlib.sha256(sheet).hexdigest()
    cut = stamp_cut(img.width, img.height, sheet_hex, n)
    if at:
        cut = at(img.width, img.height, cut)
    card = img.crop((cut["x"], cut["y"], cut["x"] + cut["w"], cut["y"] + cut["h"])).resize((STAMP["width"], STAMP["height"]), Image.LANCZOS)
    rgba = card.convert("RGBA").tobytes()
    palette = stamp_palette(rgba, STAMP["width"], STAMP["height"])
    q = 82
    while True:
        out = io.BytesIO()
        card.save(out, "JPEG", quality=q, optimize=True, progressive=True)
        if out.tell() <= STAMP["max"] or q <= 40:
            break
        q -= 8
    return {"jpeg": out.getvalue(), "palette": palette,
            "stamp": {"sheet": sheet_hex, "n": str(n), "of": str(of), "cut": f"{cut['x']},{cut['y']},{cut['w']},{cut['h']}"}}


PRESS_ENGINE = ("cards/rar_card.py", "cards/index.html", "cards/genres.json", "cards/editions.json", "cards/rars.json", "rapp_sdk.py",
                "cards/vendor/rapp-1/rapp.py", "cards/vendor/rapp-1/rapp_html.py",
                "cards/vendor/rapp-1/protocols/rapp-html/1/orientation.txt", "cards/vendor/rapp-1/protocols/rapp-html/1/view.html")
PRESS_AGENT = HERE / "press" / "card_press_agent.py"


def pin_press():
    """Pin the CardPress agent to these exact engine files (it fetches them and runs nothing else)."""
    pins = {p: hashlib.sha256((REPO / p).read_bytes()).hexdigest() for p in PRESS_ENGINE}
    for agent in (PRESS_AGENT, PRESS_AGENT.parent / "card_maker_agent.py"):   # CardPress and CardMaker
        src = agent.read_text(encoding="utf-8")
        a, b = src.index("# ── engine pins ──\n"), src.index("# ── end engine pins ──")
        body = "ENGINE = {\n" + "".join(f'    "{p}": "{h}",\n' for p, h in pins.items()) + "}\n"
        agent.write_text(src[:a] + "# ── engine pins ──\n" + body + src[b:], encoding="utf-8")
        print(f"pinned {agent.relative_to(REPO)} to {len(pins)} engine files")


def press_run(sheet, title, by, what="", run=6, genre="productivity/general", painted=None, agent=None, agent_name=None,
              page_html=None, words=None, made=None):
    """Make your own: a numbered run of cards stamped from one sheet (CARDS.md §9), by the same rules as the press page.
    sheet: the picture's bytes. painted: {model, layers} when the press painted it (then the moment sets the rarity:
    frame, foil, marks, a lenticular second cut for MIRROR). words: optional {subtitle, type_line, text, flavor, corner}.
    -> [(file name, .card.html bytes, card)]. Needs Pillow."""
    if not title or not by:
        raise ValueError("a card needs a title and a maker")
    run = max(1, min(12, int(run)))
    g = genres(); ga, gb = genre_title(genre, g)
    rr = time_rarity(painted["layers"]["moment"], painted["layers"]["weather"]) if painted else None
    page = page_html if page_html is not None else (HERE / "index.html").read_text(encoding="utf-8")
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48].strip("-") or "card"
    words = words or {}
    out = []
    for n in range(1, run + 1):
        st = stamp_sheet(sheet, n, run)
        front = {"art": {"jpeg": base64.b64encode(st["jpeg"]).decode()},
                 "badges": ["MADE"] + ([m for m in rr["marks"] if m != "FULL ART"][:2] if rr else []),
                 "type_line": (words.get("type_line") or f"{ga} \u2014 {gb}")[:80]}
        for k in ("subtitle", "flavor", "corner"):
            if words.get(k):
                front[k] = str(words[k])[:TEXT_MAX.get(k, 80)]
        if words.get("text"):
            front["text"] = [{"keyword": str(t.get("keyword", ""))[:24], "text": str(t.get("text", ""))[:240]} for t in words["text"]][:4]
        if rr and "MIRROR" in rr["marks"]:
            front["art2"] = {"jpeg": base64.b64encode(stamp_sheet(sheet, n, run, at=lenticular_cut)["jpeg"]).decode()}
        face = {"face": FACE, "pack": "made", "card": name, "title": "Made", "artist": by[:80], "license": "the maker's",
                "palette": st["palette"], "frame": rr["frame"] if rr else "full",
                "foil": rr["foil"] if rr else ("holo" if n == 1 else "none"), "front": front,
                "genre": genre, "number": "%03d/%03d" % (n, run)}
        if painted:
            face["painted"] = painted
        check_face(face)
        face_bytes = canonical_json(face).encode("utf-8")
        files = {"face.json": face_bytes}
        if agent:
            files[re.sub(r"[^A-Za-z0-9._-]+", "_", agent_name or "agent.py")] = agent
        card = mint(title, what, by, files, made=made, stamp=st["stamp"])
        out.append((f"{name}-{n}-of-{run}.card.html", cartridge(page, card, files, face_bytes), card))
    return out


# ── editions: only the key's holder can stamp one (CARDS.md §8.3) ──
EDITION_KEYS = HERE / "editions.json"


def edition_value(seed, face):
    """What an edition's signatures cover: the card's seed and its whole face, edition included but for its signatures."""
    ed = {k: v for k, v in face["edition"].items() if k not in ("sig", "pqsig")}
    body = dict({k: v for k, v in face.items() if k != "edition"}, edition=ed)
    def no_numbers(v):   # card.js canonical refuses numbers, so a signed face must hold none
        if isinstance(v, bool) or isinstance(v, (int, float)):
            raise ValueError("a card holds no numbers: carry them as strings")
        for x in (v.values() if isinstance(v, dict) else v if isinstance(v, list) else ()):
            no_numbers(x)
    no_numbers(body)
    return {"seed": str(seed), "face": body}


def _edition_record(key_id, keys=None):
    keys = keys if keys is not None else json.loads(EDITION_KEYS.read_text(encoding="utf-8"))["keys"]
    return next((k for k in keys if k["id"] == key_id), None)


def sign_edition(face, seed, key_path, name, key_id, pq_path=None, **extra):
    """The face with an edition signed by the key at key_path (a §10 JWS, kid = the key's eternal rappid in
    editions.json), co-signed with the ML-DSA-65 key at pq_path (a 32-byte seed): quantum-safe (§8.12). extra: sheet, cut."""
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import mldsa
    key = serialization.load_pem_private_key(Path(key_path).read_bytes(), password=None)
    rec = _edition_record(key_id)
    if not rec or rec["spki"] != _b64u(_spki(key.public_key())):
        raise ValueError("that key isn't the edition key " + key_id + " in editions.json")
    face = dict(face, edition=dict({"name": name, "key": key_id}, **extra))
    sig, si = _jws(key, rec["rappid"], edition_value(seed, face))
    face["edition"]["sig"] = sig
    if pq_path:
        face["edition"]["pqsig"] = _b64u(mldsa.MLDSA65PrivateKey.from_seed_bytes(Path(pq_path).read_bytes()).sign(PQ_TAG + si))
    return face


def check_edition(face, seed, keys=None):
    """True only if the face's edition is signed by one of RAR's edition keys (cards/editions.json), both halves when
    the key has an ML-DSA half."""
    ed = face.get("edition")
    if not isinstance(ed, dict):
        return False
    rec = _edition_record(ed.get("key"), keys)
    if not rec or rec.get("name") != ed.get("name"):
        return False
    try:
        return _verify(edition_value(seed, face), ed["sig"], unb64url(rec["spki"]), rec["rappid"],
                       rec.get("pq"), ed.get("pqsig") if rec.get("pq") else None) and (not rec.get("pq") or "pqsig" in ed)
    except Exception:
        return False


def mint(title, what, by, files, made=None, stamp=None):
    """A made card for `files` ({path: bytes}). Anyone can make one; it proves itself (CARDS.md §9)."""
    title, what, by = title.strip(), what.strip(), by.strip()
    if not title or len(title) > 80 or len(what) > 300 or not by or len(by) > 80:
        raise ValueError("a made card has a title (up to 80 characters), a line about it and a maker")
    if not files or any(not re.fullmatch(r"[A-Za-z0-9._-]+(/[A-Za-z0-9._@-]+)*", p) or ".." in p for p in files):
        raise ValueError("a made card holds at least one file, with plain names")
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48].strip("-") or "card"
    card = {"card": CARD, "kind": "made", "name": name, "title": title, "what": what, "by": by, "version": "1",
            "made": made or time.strftime("%Y-%m-%d"), "files": {p: hashlib.sha256(b).hexdigest() for p, b in sorted(files.items())}}
    if stamp:
        if not (re.fullmatch(r"[0-9a-f]{64}", stamp["sheet"]) and re.fullmatch(r"[1-9]\d{0,3}", stamp["n"]) and re.fullmatch(r"[1-9]\d{0,3}", stamp["of"])
                and int(stamp["n"]) <= int(stamp["of"]) and re.fullmatch(r"\d+,\d+,\d+,\d+", stamp["cut"])):
            raise ValueError("not a stamp")
        card["stamp"] = {k: stamp[k] for k in ("sheet", "n", "of", "cut")}
    seed = made_seed(card)
    return dict(card, seed=str(seed), chant=" ".join(chant_of(seed)), seed_aliases=[], verified=False)


def sealed_seed(rand=secrets.randbits):
    while True:
        seed = rand(SEED_BITS)
        if not SOUNDALIKE & set(chant_of(seed)):
            return seed


# ── 2. records ───────────────────────────────────────────────────────────────────────────────────
def public_card(kind, name, title, what, by, version, files, catalog=None, aliases=(), verified=False):
    seed = public_seed(kind, name, catalog)
    return {"card": CARD, "kind": kind, "seed": str(seed), "chant": " ".join(chant_of(seed)), "name": name,
            "title": title, "what": what, "by": by, "version": version,
            "files": {p: h.lower() for p, h in sorted(files.items())},
            "seed_aliases": [str(a) for a in aliases], "verified": bool(verified)}


def catalog_from_registry(registry, catalog="kody-w/RAR"):
    """RAR's registry.json projected into the v2 card catalog (api/v1/cards.json): one small record per card.

    An agent is verified only when notarized; a stack only when every file matches and it isn't retired. A card
    with no files (a private stub) is listed but can never be proven or summoned.
    """
    cards = []
    for a in registry.get("agents", []):
        files = {a["_file"]: a["_sha256"]} if a.get("_file") and a.get("_sha256") else {}
        aliases = [x for x in [a.get("_seed"), *a.get("_seed_aliases", [])] if isinstance(x, int)]
        cards.append(public_card("agent", a["name"], a.get("display_name") or a["name"], (a.get("description") or "")[:300],
                                 a.get("author") or a["name"].split("/")[0].lstrip("@"), a.get("version", ""), files,
                                 aliases=aliases, verified=a.get("_lifecycle") == "notarized" and bool(files)))
    for p in registry.get("stack_packs", []):
        files = {f"{p['path']}/{n}": m["sha256"] for n, m in sorted(p.get("files", {}).items())}
        card = public_card("stack", p["name"], p.get("display_name") or p["name"], p.get("purpose") or "",
                           p.get("author") or "RAR", p.get("version", ""), files,
                           aliases=[p["_seed"]] if isinstance(p.get("_seed"), int) else [],
                           verified=p.get("_verified") is True and p.get("status", "current") != "retired")
        if p.get("status", "current") != "current":
            card["status"] = p["status"]
        cards.append(card)
    seen = {}
    for c in cards:
        for x in [c["seed"], *c["seed_aliases"]]:
            if seen.setdefault(x, c["name"]) != c["name"]:
                raise ValueError(f"seed {x} names both {seen[x]} and {c['name']}")
    cards.sort(key=lambda c: (c["kind"], c["name"]))
    return {"card": CARD, "catalog": catalog, "wordlist_sha256": WORDLIST_SHA256, "count": len(cards), "cards": cards}


# ── faces: art on a card, never the card (CARDS.md §8) ──────────────────────────────────────────────────
FACE = "rar-face/1"
FACES_DIR = HERE / "faces"
FRAMES = ("plain", "gilt", "holo", "ink", "full")
FOILS = ("none", "holo", "shimmer")
_COLOR = re.compile(r"#[0-9a-fA-F]{6}")
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")
_FACE_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_SVG_BANNED = re.compile(r"<script|<foreignObject|<iframe|<object|<embed|\bon[a-z]+\s*=|(?:href|src)\s*=\s*[\"']?\s*(?!#)[a-z]+:|url\(\s*[\"']?\s*(?!#)[a-z]+:|@import", re.I)
TEXT_MAX = {"subtitle": 80, "type_line": 80, "flavor": 200, "corner": 12, "mark": 12, "keyword": 24, "text": 240, "badge": 16}
ART_MAX = 200_000


def card_id(card):
    """A card's file name in the faces API: kind, then its name with '@' dropped and '/' as '__'."""
    return card["kind"] + "__" + card["name"].lstrip("@").replace("/", "__")


def _text(v, field):
    if not isinstance(v, str) or len(v) > TEXT_MAX[field] or _CONTROL.search(v):
        raise ValueError(f"face {field} must be plain text up to {TEXT_MAX[field]} characters (it's always shown as text)")
    return v


def check_art(art):
    """Art is an SVG (text) or a PNG/JPEG/WebP (base64). It's only ever shown as an <img>, so it can't run or
    fetch anything; this also refuses anything that would try, so a face is safe wherever it's shown."""
    if not isinstance(art, dict) or len(art) != 1:
        raise ValueError("art is exactly one of svg, png, jpeg, webp")
    (kind, data), = art.items()
    if kind not in ("svg", "png", "jpeg", "webp") or not isinstance(data, str) or len(data) > ART_MAX:
        raise ValueError(f"art is svg text or base64 png/jpeg/webp, at most {ART_MAX} characters")
    if kind == "svg":
        if not data.lstrip().startswith("<svg") or _SVG_BANNED.search(data):
            raise ValueError("an SVG face has no scripts, no event handlers, no embedded documents and no outside links")
    else:
        base64.b64decode(data, validate=True)
    return art


# ── A card's egg (CARDS.md §8.14): its live face, its 3D and its agent, in one rapp/1 egg (§9, variant
# "rapplication") under the artist's own rappid. A face pins it by its one rapp/1 address, egg_hash, so a 1st Edition
# signature covers all of it. The live face is the artist's code: it runs only in an iframe sandboxed to scripts alone
# (an origin of its own: no storage, no keys, no network, no navigation), under LIVE_CSP.
EGG_KEYS = {"file", "egg_hash", "by", "license", "size_cm"}
_EGG_FILE = re.compile(r"eggs/[a-z0-9][a-z0-9_.-]{0,120}\.egg")
EGG_MAX = 24 * 1024 * 1024
UI_MAX = 4 * 1024 * 1024
MODEL_MAX = 24 * 1024 * 1024
LIVE_CSP = ("default-src 'none'; script-src 'unsafe-inline' blob:; style-src 'unsafe-inline'; "
            "img-src data: blob:; media-src data: blob:; font-src data:; worker-src blob:; connect-src blob: data:; "
            "form-action 'none'; base-uri 'none'")


def check_egg_ref(e):
    if (not isinstance(e, dict) or set(e) - EGG_KEYS or not {"file", "egg_hash", "by", "license"} <= set(e) or
            not (isinstance(e["file"], str) and _EGG_FILE.fullmatch(e["file"])) or
            not (isinstance(e["egg_hash"], str) and re.fullmatch(r"[0-9a-f]{64}", e["egg_hash"]))):
        raise ValueError("a face's egg is {file: eggs/<name>.egg, egg_hash, by, license} and optionally size_cm")
    if "size_cm" in e and not (isinstance(e["size_cm"], str) and re.fullmatch(r"[1-9]\d?", e["size_cm"])):
        raise ValueError("size_cm is how tall the card's model stands in AR: 1 to 99, as a string")
    for k in ("by", "license"):
        if not isinstance(e[k], str) or not 0 < len(e[k]) <= 80 or _CONTROL.search(e[k]):
            raise ValueError(f"an egg's {k}: plain text up to 80 characters")
    return e


def _agent_path(card):
    ps = [p for p in card.get("files", {}) if p.endswith("_agent.py")]
    if len(ps) != 1:
        raise ValueError("a card's egg holds its one agent: this card has %d" % len(ps))
    return ps[0]


THREE_DIR = HERE / "vendor" / "three"


def three_files():
    """three.js as a face carries it (lib/three/*), checked against cards/vendor/three/PINS.json."""
    pins = json.loads((THREE_DIR / "PINS.json").read_text())["files"]
    out = {}
    for name, sha in pins.items():
        b = (THREE_DIR / name).read_bytes()
        if hashlib.sha256(b).hexdigest() != sha:
            raise ValueError(f"cards/vendor/three/{name} is not the pinned three.js")
        out["lib/three/" + name] = b
    return out


def card_egg(card, ui, rappid, created_utc, models=None, poster=None, root=None, extra=None):
    """Lay a card's egg: agent.py (the card's own agent, byte for byte), rappid.json (the artist's), ui.html (its live
    face), models/* (its 3D) and poster.* (its still). Unsigned (sig null); the edition signs the face that pins it."""
    rapp, _ = _reference()
    base = Path(root) if root else REPO
    files = {"agent.py": (base / _agent_path(card)).read_bytes(),
             "rappid.json": rapp.canonical({"rappid": rappid, "schema": "rapp/1"}).encode(), "ui.html": ui}
    for name, b in (models or {}).items():
        files["models/" + name] = b
    if poster:
        files["poster." + poster[0]] = poster[1]
    for path, b in (extra or {}).items():
        if path in files:
            raise ValueError(f"{path} is already in the egg")
        files[path] = b
    blob = rapp.pack_egg("rapplication", rappid, created_utc, files, payload={"rar": {"card": card["name"], "seed": card["seed"]}})
    check_card_egg(blob, card, None)
    return blob


def check_card_egg(blob, card, ref=None):
    """A card's egg, checked: rapp/1 §9 (every rule, every hash), its address is the one its face pinned, it names
    this card, it holds this card's own agent, its face fits, and its models fetch nothing. -> (manifest, files)."""
    rapp, _ = _reference()
    if len(blob) > EGG_MAX:
        raise ValueError("a card's egg is at most %d bytes" % EGG_MAX)
    ok, step, why = rapp.verify_egg_static(blob)
    if not ok:
        raise ValueError(f"not a rapp/1 egg ({step}: {why})")
    man, files = rapp.read_egg(blob)
    if man["variant"] != "rapplication" or man["payload"].get("rar", {}).get("card") != card["name"]:
        raise ValueError("a card's egg is a rapplication egg naming its card")
    if ref is not None and rapp.egg_address(man) != ref["egg_hash"]:
        raise ValueError("not the egg this face signed")
    if hashlib.sha256(files["agent.py"]).hexdigest() != card["files"][_agent_path(card)]:
        raise ValueError("a card's egg holds the card's own agent, byte for byte")
    if "ui.html" not in files or len(files["ui.html"]) > UI_MAX:
        raise ValueError("a card's egg has its live face, ui.html, at most %d bytes" % UI_MAX)
    for path, b in files.items():
        if path.endswith(".glb"):
            check_glb(b)
    three = {p: b for p, b in files.items() if p.startswith("lib/three/")}
    if three and three != three_files():
        raise ValueError("a face that carries three.js carries the pinned copy, whole (cards/vendor/three)")
    return man, files


def egg_file(face, card, root=None):
    """The egg a face pins, read from this site and checked."""
    ref = face["egg"]
    blob = ((Path(root) if root else REPO / "cards") / ref["file"]).read_bytes()
    check_card_egg(blob, card, ref)
    return blob


GLB_JSON_DEPTH, GLB_JSON_NUMBER = 64, 100


def _glb_json_shape(text):
    """Before parsing: nesting and number tokens bounded, read the same in every reader (card.js glbJsonShape)."""
    depth, run, inside, esc = 0, 0, False, False
    for ch in text:
        if inside:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                inside = False
            continue
        if ch == '"':
            inside, run = True, 0
        elif ch in "[{":
            depth, run = depth + 1, 0
            if depth > GLB_JSON_DEPTH:
                break
        elif ch in "]}":
            depth, run = depth - 1, 0
        elif ch in "0123456789+-.eE":
            run += 1
            if run > GLB_JSON_NUMBER:
                break
        else:
            run = 0
    else:
        return
    raise ValueError("a GLB's JSON nests at most %d deep, with numbers of at most %d characters" % (GLB_JSON_DEPTH, GLB_JSON_NUMBER))


def check_glb(data):
    """A GLB a card may carry: glTF 2.0, one file, nothing outside it. Like art, a model fetches nothing: every buffer
    and image is inside the file, so what was signed is all that's shown. Returns its glTF JSON.

    The whole file is walked, not just its first chunk: a 12-byte header (glTF, version 2, the file's own length),
    then one JSON chunk, then at most one BIN chunk, each a multiple of 4 bytes, and nothing after. A loader that kept
    a second JSON chunk (three.js keeps the last) would read a model nobody checked."""
    import struct
    if len(data) > MODEL_MAX or len(data) < 20 or data[:4] != b"glTF":
        raise ValueError("not a GLB (binary glTF)")
    ver, total = struct.unpack_from("<II", data, 4)
    if ver != 2 or total != len(data):
        raise ValueError("a GLB is glTF 2.0, and its length is its own")
    chunks, at = [], 12
    while at < len(data):
        if at + 8 > len(data):
            raise ValueError("a GLB is its chunks, whole, and nothing after them")
        n, kind = struct.unpack_from("<II", data, at)
        if n % 4 or at + 8 + n > len(data):
            raise ValueError("a GLB is its chunks, whole, and nothing after them")
        if kind != (0x4E4F534A, 0x004E4942)[min(len(chunks), 1)] or len(chunks) > 1:
            if not chunks:
                raise ValueError("a GLB starts with its JSON")
            raise ValueError("a GLB is one JSON chunk, then at most one BIN chunk: nothing else")
        chunks.append(data[at + 8:at + 8 + n])
        at += 8 + n

    def constant(token):
        raise ValueError(token)
    try:
        text = chunks[0].decode("utf-8")
    except ValueError:
        raise ValueError("a GLB's JSON chunk is not JSON") from None
    _glb_json_shape(text)
    try:
        g = json.loads(text, parse_constant=constant)
    except (ValueError, RecursionError):
        raise ValueError("a GLB's JSON chunk is not JSON") from None
    if not isinstance(g, dict) or not isinstance(g.get("asset"), dict) or g["asset"].get("version") != "2.0":
        raise ValueError("glTF 2.0 only")
    for part in ("buffers", "images"):
        if part not in g:
            continue
        if not isinstance(g[part], list):
            raise ValueError(f"a card's model's {part} are a list of objects")
        for x in g[part]:
            if not isinstance(x, dict):
                raise ValueError(f"a card's model's {part} are a list of objects")
            if "uri" in x:
                raise ValueError(f"a card's model holds all its {part} inside it: no uri")
    return g


def ar_scene(seed):
    """How a card stands in AR, from its seed alone, so two phones show the same card the same way (§8.14).
    Strings, by integer arithmetic, so card.js arScene gives the same characters."""
    h = hashlib.sha256(("rar/ar-scene\n" + str(seed)).encode()).digest()
    exposure = 80 + h[1] * 60 // 255
    shadow = 40 + h[2] * 50 // 255
    return {"yaw": str(h[0] * 360 // 256) + "deg", "orbit": str(h[0] * 360 // 256) + "deg " + str(60 + h[3] % 25) + "deg auto",
            "exposure": "%d.%02d" % (exposure // 100, exposure % 100), "shadow": "0.%02d" % shadow,
            "spin": "-" if h[4] & 1 else "", "light": ("neutral", "legacy")[h[5] & 1]}


def wear(proofs):
    """How worn a card's model looks: from its game-used proofs (§8.11), the runs it passed. 0 mint to 3 battle-worn."""
    n = 0
    for p in proofs or []:
        if isinstance(p, dict) and p.get("kind") == "game-used":
            b = p.get("body") or {}
            if isinstance(b.get("passed"), str) and b["passed"].isdigit():
                n += int(b["passed"])
    return 3 if n >= 50 else 2 if n >= 10 else 1 if n >= 1 else 0


# ── Cards like this one (CARDS.md §8.15): a card as FP_DIM whole numbers. Its words (kind, maker, type line, ability
# keywords, badges, genre, Rar type, world and weather) hash into buckets; its HP, power and toughness are numbers.
FP_DIM = 48
_FP_WEIGHT = {"kind": 2, "by": 2, "type": 3, "kw": 3, "badge": 1, "genre": 3, "rtype": 2, "world": 2, "weather": 2,
              "sky": 1, "parallel": 1, "frame": 1, "foil": 1}


def fp_tokens(c, f=None):
    f = f or {}
    front = f.get("front") or {}
    st = front.get("stats") if isinstance(front.get("stats"), dict) else {}
    t = ["kind:" + str(c.get("kind", "")), "by:" + str(c.get("by", "")).lower()]
    t += ["type:" + w for w in re.findall(r"[a-z0-9]+", str(front.get("type_line", "")).lower())]
    t += ["kw:" + str(x.get("keyword", "")).lower() for x in (front.get("text") or []) if isinstance(x, dict) and x.get("keyword")]
    t += ["badge:" + str(b).lower() for b in (front.get("badges") or [])]
    if f.get("genre"):
        t += ["genre:" + f["genre"].split("/")[0], "genre:" + f["genre"]]
        t.append("rtype:" + rar_type(f["genre"]))
    if f.get("painted"):
        L = f["painted"]["layers"]
        k = conditions(c["seed"], L["moment"], L["weather"])
        t += ["world:" + k["world"], "weather:" + k["weather"], "sky:" + k["sky"]]
    if isinstance(f.get("parallel"), dict):
        t.append("parallel:" + f["parallel"]["name"])
    t += ["frame:" + str(f.get("frame", "plain")), "foil:" + str(f.get("foil", "none"))]
    return t


def fingerprint(c, f=None):
    v = [0] * (FP_DIM + 3)
    for tok in fp_tokens(c, f):
        h = hashlib.sha256(("rar/fp\n" + tok).encode()).digest()
        v[int.from_bytes(h[:4], "big") % FP_DIM] += _FP_WEIGHT.get(tok.split(":")[0], 1)
    front = (f or {}).get("front") or {}
    st = front.get("stats") if isinstance(front.get("stats"), dict) else {}
    if str(st.get("hp", "")).isdigit():
        v[FP_DIM] = int(st["hp"]) // 30
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})", str(front.get("corner", "")))
    if m:
        v[FP_DIM + 1], v[FP_DIM + 2] = int(m.group(1)), int(m.group(2))
    return v


def like(target, items, n=10):
    """items [(card, face)] ranked by closeness to target (card, face): [(distance, card name)], nearest first."""
    a = fingerprint(*target)
    out = []
    for c, f in items:
        if c["name"] == target[0]["name"]:
            continue
        b = fingerprint(c, f)
        out.append((sum((x - y) ** 2 for x, y in zip(a, b)), c["name"]))
    return sorted(out)[:n]


def check_face(face):
    """A face, resolved for one card. Returns it, or raises ValueError. Unknown members are refused, so a face
    means the same thing in every reader."""
    allowed = {"face", "pack", "card", "title", "artist", "license", "palette", "frame", "foil", "front", "edition",
               "genre", "painted", "number", "parallel", "egg", "category", "tags"}   # no back: it's RAR's
    if not isinstance(face, dict) or face.get("face") != FACE or set(face) - allowed:
        raise ValueError(f"not a {FACE} face")
    if not _FACE_ID.fullmatch(face.get("pack", "")) or not isinstance(face.get("card"), str):
        raise ValueError("a face names its pack (lowercase words and hyphens) and its card")
    for f in ("title", "artist", "license"):
        if not isinstance(face.get(f), str) or not 0 < len(face[f]) <= 80 or _CONTROL.search(face[f]):
            raise ValueError(f"a face has a {f}: plain text up to 80 characters")
    pal = face.get("palette", {})
    if set(pal) - {"ink", "paper", "accent", "frame"} or not all(isinstance(c, str) and _COLOR.fullmatch(c) for c in pal.values()):
        raise ValueError("palette colors are ink, paper, accent and frame, each #rrggbb")
    ed = face.get("edition")
    if ed is not None and (not isinstance(ed, dict) or set(ed) - {"name", "key", "sheet", "cut", "sig", "pqsig"} or
                           not all(isinstance(v, str) and len(v) <= {"pqsig": 4500, "sig": 512}.get(k, 128) for k, v in ed.items())):
        raise ValueError("an edition is {name, key, sheet, cut, sig, pqsig}, all strings (pqsig: an ML-DSA-65 signature)")
    if "number" in face and not (isinstance(face["number"], str) and re.fullmatch(r"\d{3}/\d{3}", face["number"])):
        raise ValueError("a face's set number is like 023/444")
    if "parallel" in face:
        par = face["parallel"]
        if (not isinstance(par, dict) or set(par) != {"name", "serial"} or par["name"] not in [n for n, _ in PARALLELS]
                or not (isinstance(par["serial"], str) and re.fullmatch(r"\d{1,3}/\d{1,3}", par["serial"])
                     and 0 < int(par["serial"].split("/")[0]) <= int(par["serial"].split("/")[1]))):
            raise ValueError("a parallel is {name: BLACK, GOLD or SILVER, serial: like 07/25}")
        if "painted" in face and parallel_of(face["painted"]["layers"]["moment"]) != par["name"]:
            raise ValueError("a painted card's parallel is its moment's")
    if "genre" in face:
        g = genres()["list"]; gs = face["genre"]
        if not isinstance(gs, str) or gs.count("/") != 1 or gs.split("/")[1] not in g.get(gs.split("/")[0], {}).get("sub", {}):
            raise ValueError("a face's genre is 'genre/sub-genre', one of cards/genres.json")
    if "painted" in face:   # how its sheet was painted: the model and the prompt's seven layers (§8.5)
        pt = face["painted"]
        if not isinstance(pt, dict) or set(pt) != {"model", "layers"} or not isinstance(pt["model"], str) or not 0 < len(pt["model"]) <= 60:
            raise ValueError("painted is {model, layers}")
        compose_prompt(pt["layers"])
        if pt["layers"]["rar"] != RAR_PROMPT:
            raise ValueError("a painted card's first layer is RAR's own words")
        r = time_rarity(pt["layers"]["moment"], pt["layers"]["weather"])
        if face.get("frame") != r["frame"] or face.get("foil") != r["foil"]:
            raise ValueError("a painted card's frame and foil are its moment's (%s: %s, %s)" % (r["tier"], r["frame"], r["foil"]))
    if face.get("frame", "plain") not in FRAMES or face.get("foil", "none") not in FOILS:
        raise ValueError(f"frame is one of {FRAMES}; foil is one of {FOILS}")
    if "egg" in face:
        check_egg_ref(face["egg"])
    if "category" in face and not (isinstance(face["category"], str) and re.fullmatch(r"[a-z0-9_-]{1,40}", face["category"])):
        raise ValueError("a face's category is a catalog category: lowercase, up to 40 characters")
    if "tags" in face and not (isinstance(face["tags"], list) and len(face["tags"]) <= 16 and
                               all(isinstance(t, str) and 0 < len(t) <= 40 and not _CONTROL.search(t) for t in face["tags"])):
        raise ValueError("a face's tags are up to 16 short words")
    front = face.get("front", {})
    if set(front) - {"subtitle", "type_line", "text", "flavor", "corner", "badges", "art", "art2", "stats", "game"}:
        raise ValueError("a face's front holds only the documented members")
    for f in ("subtitle", "type_line", "flavor", "corner"):
        if f in front:
            _text(front[f], f)
    for t in front.get("text", []):
        if not isinstance(t, dict) or set(t) - {"keyword", "text", "cost"}:
            raise ValueError("front text lines are {keyword, text, cost}")
        _text(t.get("keyword", ""), "keyword"), _text(t.get("text", ""), "text")
        if "cost" in t:
            _text(t["cost"], "mark")
    if len(front.get("text", [])) > 4 or len(front.get("badges", [])) > 4:
        raise ValueError("at most four text lines and four badges")
    for b in front.get("badges", []):
        _text(b, "badge")
    if "art" in front:
        check_art(front["art"])
    if "art2" in front:   # a lenticular card's second cut (§8.6 MIRROR)
        check_art(front["art2"])
    if "stats" in front:   # true numbers from the agent itself (§8.8)
        st = front["stats"]
        if (not isinstance(st, dict) or set(st) - {"hp", "evolves", "needs"} or
                ("hp" in st and not (isinstance(st["hp"], str) and re.fullmatch(r"[1-9]\d?0", st["hp"]))) or   # a card holds no numbers
                ("evolves" in st and not (isinstance(st["evolves"], str) and 0 < len(st["evolves"]) <= 60 and not _CONTROL.search(st["evolves"]))) or
                ("needs" in st and not (isinstance(st["needs"], list) and len(st["needs"]) <= 5 and
                                        all(isinstance(n, str) and 0 < len(n) <= 60 and not _CONTROL.search(n) for n in st["needs"])))):
            raise ValueError("stats are {hp: 10-990, evolves: a name, needs: up to five names}")
    if "game" in front:
        check_game(front["game"])
    return face


# The store's game numbers (store.html holo cards): kept with the card so a .card.html shows all the store shows.
# Numbers are written as text, like every number on a card.
_GAME_NUM = re.compile(r"\d{1,4}")
_GAME_WORD = re.compile(r"[A-Za-z][A-Za-z0-9 _&'-]{0,31}")


def check_game(g):
    def word(v): return isinstance(v, str) and _GAME_WORD.fullmatch(v)
    def num(v): return isinstance(v, str) and _GAME_NUM.fullmatch(v)
    ok = isinstance(g, dict) and not set(g) - {"mana_cost", "colors", "set_code", "promo", "rarity_tier", "rarity_label",
                                               "tier", "stats", "types", "type_colors", "weakness", "weakness_label",
                                               "resistance", "resistance_label", "retreat", "evolution", "moves"}
    ok = ok and ("mana_cost" not in g or (isinstance(g["mana_cost"], str) and re.fullmatch(r"(\{[0-9A-Z]{1,2}\}){1,8}", g["mana_cost"])))
    ok = ok and ("colors" not in g or (isinstance(g["colors"], list) and len(g["colors"]) <= 6 and all(c in ("W", "U", "B", "R", "G", "N") for c in g["colors"])))
    ok = ok and all(k not in g or word(g[k]) for k in ("set_code", "rarity_tier", "rarity_label", "tier", "weakness",
                                                         "weakness_label", "resistance", "resistance_label"))
    ok = ok and ("promo" not in g or g["promo"] == "yes") and ("retreat" not in g or num(g["retreat"]))
    ok = ok and ("stats" not in g or (isinstance(g["stats"], dict) and not set(g["stats"]) - {"hp", "atk", "def", "spd", "int"}
                                      and all(num(v) for v in g["stats"].values())))
    ok = ok and ("types" not in g or (isinstance(g["types"], list) and len(g["types"]) <= 4 and all(word(t) for t in g["types"])))
    ok = ok and ("type_colors" not in g or (isinstance(g["type_colors"], list) and len(g["type_colors"]) <= 4
                                            and all(isinstance(c, str) and _COLOR.fullmatch(c) for c in g["type_colors"])))
    ev = g.get("evolution")
    ok = ok and (ev is None or (isinstance(ev, dict) and not set(ev) - {"stage", "label", "icon"} and num(ev.get("stage", "0"))
                                and all(word(ev[k]) for k in ("label", "icon") if k in ev)))
    mv = g.get("moves")
    ok = ok and (mv is None or (isinstance(mv, list) and len(mv) <= 4 and all(
        isinstance(m, dict) and not set(m) - {"name", "text", "cost", "damage"} and word(m.get("name", "x"))
        and isinstance(m.get("text", ""), str) and len(m.get("text", "")) <= 240 and not _CONTROL.search(m.get("text", ""))
        and all(num(m[k]) for k in ("cost", "damage") if k in m) for m in mv)))
    if not ok:
        raise ValueError("a face's game block holds the store's documented numbers and words only")
    return g


def _game(entry):
    """The store's game data for one holo card, as a face's front.game (numbers as text)."""
    n = lambda v: str(int(v)) if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v < 10000 else None
    g = {}
    for k in ("mana_cost", "set_code", "rarity_tier", "rarity_label", "tier", "weakness", "weakness_label", "resistance", "resistance_label"):
        if isinstance(entry.get(k), str) and entry[k]:
            g[k] = entry[k]
    for k, src in (("colors", "colors"), ("types", "agent_types"), ("type_colors", "type_colors")):
        if isinstance(entry.get(src), list) and entry[src]:
            g[k] = list(entry[src])
    if entry.get("promo"):
        g["promo"] = "yes"
    if n(entry.get("retreat_cost")) is not None:
        g["retreat"] = n(entry["retreat_cost"])
    st = {k: n(v) for k, v in (entry.get("stats") or {}).items() if k in ("hp", "atk", "def", "spd", "int") and n(v) is not None}
    if st:
        g["stats"] = st
    ev = entry.get("evolution")
    if isinstance(ev, dict):
        g["evolution"] = {k: (n(v) if k == "stage" else v) for k, v in ev.items() if k in ("stage", "label", "icon") and v not in (None, "")}
    mv = [{k: (n(m[k]) if k in ("cost", "damage") else str(m[k])[:240]) for k in ("name", "text", "cost", "damage")
           if k in m and m[k] not in (None, "") and (k not in ("cost", "damage") or n(m[k]) is not None)}
          for m in (entry.get("typed_abilities") or [])[:4] if isinstance(m, dict)]
    if mv:
        g["moves"] = mv
    return g


def _catalog_agents(repo=None):
    p = (repo or REPO) / "api" / "v1" / "catalog.json"
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return {a["name"]: a for a in (doc.get("agents", doc) if isinstance(doc, dict) else doc) if isinstance(a, dict) and a.get("name")}


def _holo_face(pack, card, entry, agent=None):
    front = {"subtitle": entry.get("title", ""), "type_line": entry.get("type_line", ""),
             "text": [dict({"keyword": a.get("keyword", ""), "text": a.get("text", "")}, **({"cost": str(a["cost"])[:12]} if a.get("cost") not in (None, "") else {}))
                      for a in entry.get("abilities", [])][:4],
             "flavor": entry.get("flavor_text", ""), "badges": [b for b in ("HOLO", str(entry.get("rarity", "")).upper()) if b],
             "art": {"svg": entry["avatar_svg"]}}
    if isinstance(entry.get("power"), int) and isinstance(entry.get("toughness"), int):
        front["corner"] = f"{entry['power']}/{entry['toughness']}"
    front = {k: (v[:TEXT_MAX.get(k, 10**6)] if isinstance(v, str) else v) for k, v in front.items() if v not in ("", [])}
    front["text"] = [dict({"keyword": t["keyword"][:24], "text": t["text"][:240]}, **({"cost": t["cost"]} if "cost" in t else {}))
                     for t in front.get("text", [])]
    game = _game(entry)
    if game:
        front["game"] = game
    face = {"face": FACE, "pack": pack["id"], "card": card["name"], "title": pack["title"],
            "artist": entry.get("artist") or pack["artist"], "license": pack["license"], "palette": pack.get("palette", {}),
            "frame": pack.get("frame", "plain"), "foil": pack.get("foil", "none"), "front": front}
    agent = agent or {}
    if isinstance(agent.get("category"), str) and re.fullmatch(r"[a-z0-9_-]{1,40}", agent["category"]):
        face["category"] = agent["category"]
    tags = [t for t in (agent.get("tags") or []) if isinstance(t, str) and 0 < len(t) <= 40 and not _CONTROL.search(t)][:16]
    if tags:
        face["tags"] = tags
    return face


def build_faces(catalog, repo=REPO):
    """Every face of every card, resolved, as {served path: bytes}: api/v1/faces.json (which faces each card has)
    and api/v1/faces/<pack>/<card id>.json (one face). Sources are cards/faces/<pack>/pack.json."""
    by_name = {c["name"]: c for c in catalog["cards"]}
    out, index, packs = {}, {}, {}
    for pack_file in sorted((repo / "cards" / "faces").glob("*/pack.json")):
        pack = json.loads(pack_file.read_text(encoding="utf-8"))
        if pack.get("pack") != "rar-face-pack/1" or pack.get("id") != pack_file.parent.name or not _FACE_ID.fullmatch(pack["id"]):
            raise ValueError(f"{pack_file}: a pack is rar-face-pack/1 and its id is its folder name")
        faces = []
        if pack.get("content") == "holo_cards":       # the catalog's holo cards (cards/holo_cards.json)
            holo = json.loads((repo / "cards" / "holo_cards.json").read_text(encoding="utf-8"))
            agents = _catalog_agents(repo)
            faces = [_holo_face(pack, by_name[n], e, agents.get(n)) for n, e in sorted(holo.items()) if n in by_name and e.get("avatar_svg")]
        if pack.get("content") == "signed":           # faces made and signed by the press: cards/faces/<pack>/cards/*.json
            for fp in sorted((pack_file.parent / "cards").glob("*.json")):
                f = json.loads(fp.read_text(encoding="utf-8"))
                if f.get("card") not in by_name or not check_edition(f, by_name[f["card"]]["seed"]):
                    raise ValueError(f"{fp}: not a signed face of a card in the catalog")
                faces.append(f)
        for name, spec in sorted(pack.get("cards", {}).items()):
            if name not in by_name:
                raise ValueError(f"{pack_file}: no card named {name}")
            spec = dict(spec)
            for side in ("front",):
                part = dict(pack.get(side, {}), **spec.get(side, {}))
                if isinstance(part.get("art"), str):  # a file in the pack folder
                    art_path = pack_file.parent / part["art"]
                    ext = art_path.suffix.lower().lstrip(".").replace("jpg", "jpeg")
                    data = art_path.read_bytes()
                    part["art"] = {"svg": data.decode("utf-8")} if ext == "svg" else {ext: base64.b64encode(data).decode()}
                spec[side] = part
            faces.append({"face": FACE, "pack": pack["id"], "card": name, "title": pack["title"],
                          "artist": spec.get("artist", pack["artist"]), "license": pack["license"],
                          "palette": dict(pack.get("palette", {}), **spec.get("palette", {})),
                          "frame": spec.get("frame", pack.get("frame", "plain")), "foil": spec.get("foil", pack.get("foil", "none")),
                          "front": spec["front"]})
        for f in faces:
            check_face(f)
            out[f"api/v1/faces/{pack['id']}/{card_id(by_name[f['card']])}.json"] = (canonical_json(f) + "\n").encode("utf-8")
            index.setdefault(f["card"], []).append(pack["id"])
        packs[pack["id"]] = {"title": pack["title"], "artist": pack["artist"], "license": pack["license"], "about": pack.get("about", "")}
    doc = {"face": FACE, "packs": packs, "cards": {n: sorted(v) for n, v in sorted(index.items())}}
    out["api/v1/faces.json"] = (canonical_json(doc) + "\n").encode("utf-8")
    signed = [json.loads(v) for k, v in out.items() if k.startswith("api/v1/faces/first-edition/")]
    out["api/v1/pop.json"] = (canonical_json(pop_report(signed, by_name)) + "\n").encode("utf-8")
    return out


def canonical_json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


# ── 3. links ─────────────────────────────────────────────────────────────────────────────────────
def b64url(b):
    return base64.urlsafe_b64encode(b).decode().rstrip("=")


def unb64url(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def public_link(seed, catalog=None, face=None):
    words = "-".join(chant_of(seed)) + (f"/{_face_name(face)}" if face else "")
    return f"{PAGE}#t/{catalog}/{words}" if catalog else f"{PAGE}#p/{words}"


def _face_name(face):
    if face is not None and not _FACE_ID.fullmatch(face):
        raise ValueError(f"not a face name: {face}")
    return face


def sealed_link(chant, lock_blob, title):
    if len(lock_blob) != 76:
        raise ValueError("a lock is 76 bytes")
    return f"{PAGE}#s/{'-'.join(read_chant(chant))}/{b64url(lock_blob)}/{urllib.parse.quote(title, safe='')}"


def parse_link(link):
    """-> {"kind": "public"|"team"|"sealed", ...}. Accepts a full link or just its fragment. Old s.html links too."""
    frag = link.split("#", 1)[1] if "#" in link else link
    if "s.html" in link.split("#", 1)[0] or re.fullmatch(r"\d+|stack=.+|chant=.+", frag):
        if frag.isdigit():
            return {"kind": "public", "seed": int(frag), "legacy": True}
        if frag.startswith("chant="):
            return {"kind": "public", "seed": seed_of(frag[6:]), "legacy": True}
        if frag.startswith("stack="):
            return {"kind": "public", "stack": urllib.parse.unquote(frag[6:]), "legacy": True}
    head, _, rest = frag.partition("/")
    if head == "p" and rest.count("/") <= 1:
        words, _, face = rest.partition("/")
        return {"kind": "public", "seed": seed_of(words), "face": _face_name(face or None)}
    if head == "t" and rest.count("/") in (2, 3):
        owner, repo, words, *face = rest.split("/")
        return {"kind": "team", "catalog": f"{owner}/{repo}", "seed": seed_of(words), "face": _face_name(face[0] if face else None)}
    if head == "s":
        words, lock, title = rest.split("/", 2)
        blob = unb64url(lock)
        if len(blob) != 76:
            raise ValueError("this sealed card's lock is damaged")
        return {"kind": "sealed", "chant": read_chant(words), "lock": blob, "title": urllib.parse.unquote(title)}
    raise ValueError("not a RAR card link")


# ── 4. proof (public) ────────────────────────────────────────────────────────────────────────────
def prove_public(card, said, fetch):
    """True only if `said` decodes to the card's seed and every file's SHA-256 matches. `fetch(path) -> bytes`."""
    try:
        if seed_of(said) not in {int(card["seed"]), *map(int, card.get("seed_aliases", []))}:
            return False
    except ValueError:
        return False
    if card.get("kind") == "made" and made_seed(card) != int(card["seed"]):
        return False
    files = card.get("files") or {}
    return bool(files) and all(hashlib.sha256(fetch(p)).hexdigest() == h for p, h in files.items())


# ── 5. sealed cards ──────────────────────────────────────────────────────────────────────────────
def _crypto():
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hashes, serialization, X25519PrivateKey, X25519PublicKey, AESGCM, HKDF, Scrypt


def _chant_bytes(chant):
    return " ".join(read_chant(chant)).encode()


def lock(secret, chant, salt=None, nonce=None):
    """Lock 32 secret bytes with a chant -> 76 bytes: salt ‖ nonce ‖ AES-256-GCM(scrypt(chant)), aad "rar/2 lock"."""
    *_, AESGCM, _, Scrypt = _crypto()
    if len(secret) != 32:
        raise ValueError("a card's secret is 32 bytes")
    salt, nonce = salt or os.urandom(16), nonce or os.urandom(12)
    key = Scrypt(salt=salt, length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P).derive(_chant_bytes(chant))
    return salt + nonce + AESGCM(key).encrypt(nonce, secret, LOCK_AAD)


def unlock(blob, chant):
    """The 32 secret bytes, or ValueError if the chant doesn't open this lock."""
    *_, AESGCM, _, Scrypt = _crypto()
    from cryptography.exceptions import InvalidTag
    key = Scrypt(salt=blob[:16], length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P).derive(_chant_bytes(chant))
    try:
        return AESGCM(key).decrypt(blob[16:28], blob[28:], LOCK_AAD)
    except InvalidTag:
        raise ValueError("this chant doesn't open this card") from None


def keypair(raw=None):
    _, serialization, X25519PrivateKey, *_ = _crypto()
    priv = X25519PrivateKey.from_private_bytes(raw) if raw else X25519PrivateKey.generate()
    raw_priv = priv.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
    raw_pub = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return raw_priv, raw_pub


def _seal_key(shared, eph_pub):
    hashes, _, _, _, _, HKDF, _ = _crypto()
    return HKDF(hashes.SHA256(), 32, salt=eph_pub, info=SEAL_INFO).derive(shared)


def kem_keys(priv):
    """The ML-KEM-768 key a card's secret also holds: its 64-byte seed is HKDF(secret, "rar/2 mlkem"). -> (private, public bytes)."""
    hashes, _, _, _, _, HKDF, _ = _crypto()
    from cryptography.hazmat.primitives.asymmetric import mlkem
    k = mlkem.MLKEM768PrivateKey.from_seed_bytes(HKDF(hashes.SHA256(), 64, salt=None, info=b"rar/2 mlkem").derive(priv))
    return k, k.public_key().public_bytes_raw()


def seal(pub, path, header, content, eph=None, nonce=None, kem_pub=None):
    """Seal content to a card's public key, bound to its catalog path. Needs no secret. With the card's ML-KEM-768 public
    key (kem_keys) the seal is quantum-safe: the key comes from both X25519 and ML-KEM, so breaking one opens nothing."""
    hashes, _, X25519PrivateKey, X25519PublicKey, AESGCM, HKDF, _ = _crypto()
    eph_priv, eph_pub = keypair(eph)
    shared = X25519PrivateKey.from_private_bytes(eph_priv).exchange(X25519PublicKey.from_public_bytes(pub))
    nonce = nonce or os.urandom(12)
    payload = json.dumps(header, sort_keys=True, separators=(",", ":")).encode() + b"\0" + zlib.compress(content, 6)
    if kem_pub is None:
        ct = AESGCM(_seal_key(shared, eph_pub)).encrypt(nonce, payload, SEAL_INFO + b"\0" + path.encode())
        return SEAL_MAGIC + eph_pub + nonce + ct
    from cryptography.hazmat.primitives.asymmetric import mlkem
    kss, kct = mlkem.MLKEM768PublicKey.from_public_bytes(kem_pub).encapsulate()
    key = HKDF(hashes.SHA256(), 32, salt=eph_pub + kct, info=SEAL_INFO_PQ).derive(shared + kss)
    return SEAL_MAGIC_PQ + eph_pub + kct + nonce + AESGCM(key).encrypt(nonce, payload, SEAL_INFO_PQ + b"\0" + path.encode())


def open_sealed(priv, path, blob):
    """-> (header, content). Fails if the key is wrong, the bytes changed, or the object was moved. Opens both kinds."""
    hashes, _, X25519PrivateKey, X25519PublicKey, AESGCM, HKDF, _ = _crypto()
    if blob[:3] == SEAL_MAGIC_PQ:
        eph_pub, kct, nonce, ct = blob[3:35], blob[35:1123], blob[1123:1135], blob[1135:]
        shared = X25519PrivateKey.from_private_bytes(priv).exchange(X25519PublicKey.from_public_bytes(eph_pub))
        kss = kem_keys(priv)[0].decapsulate(kct)
        key = HKDF(hashes.SHA256(), 32, salt=eph_pub + kct, info=SEAL_INFO_PQ).derive(shared + kss)
        payload = AESGCM(key).decrypt(nonce, ct, SEAL_INFO_PQ + b"\0" + path.encode())
        header, content = payload.split(b"\0", 1)
        return json.loads(header), zlib.decompress(content)
    if blob[:3] != SEAL_MAGIC:
        raise ValueError("not a sealed RAR object")
    eph_pub, nonce, ct = blob[3:35], blob[35:47], blob[47:]
    shared = X25519PrivateKey.from_private_bytes(priv).exchange(X25519PublicKey.from_public_bytes(eph_pub))
    payload = AESGCM(_seal_key(shared, eph_pub)).decrypt(nonce, ct, SEAL_INFO + b"\0" + path.encode())
    header, content = payload.split(b"\0", 1)
    return json.loads(header), zlib.decompress(content)


# ── vectors ──────────────────────────────────────────────────────────────────────────────────────
def vectors():
    """Deterministic vectors for Python and card.js. Locks use fixed salts and nonces here only."""
    seeds = [0, 1, 1023, 1024, (1 << 70) - 1, 1870861920299393024, 36439487470426006862,
             public_seed("agent", "@kody-w/moving_day"), public_seed("agent", "@acme/hello", "acme/catalog")]
    out = {
        "card": CARD, "wordlist_sha256": WORDLIST_SHA256,
        "chants": [{"seed": str(s), "chant": " ".join(chant_of(s))} for s in seeds],
        "read": [{"said": "forge-anvil, blade  rune.shard smelt TEMPER", "chant": "FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER"}],
        "bad_chants": ["FORGE ANVIL", "FORGE ANVIL BLADE RUNE SHARD SMELT TEMPERED", "FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER WELD"],
        "public_seeds": [{"kind": "agent", "name": "@kody-w/moving_day", "seed": str(public_seed("agent", "@kody-w/moving_day"))},
                         {"kind": "stack", "name": "moving-day", "seed": str(public_seed("stack", "moving-day"))},
                         {"kind": "agent", "name": "@acme/hello", "catalog": "acme/catalog",
                          "seed": str(public_seed("agent", "@acme/hello", "acme/catalog"))}],
        "links": [], "locks": [], "sha256": [],
    }
    for s in seeds[:4]:
        out["links"].append({"link": public_link(s), "kind": "public", "seed": str(s)})
    out["links"].append({"link": public_link(seeds[-1], "acme/catalog"), "kind": "team", "catalog": "acme/catalog", "seed": str(seeds[-1])})
    out["links"].append({"link": "https://kody-w.github.io/RAR/s.html#1870861920299393024", "kind": "public", "seed": "1870861920299393024", "legacy": True})
    out["links"].append({"link": public_link(seeds[3], None, "holo"), "kind": "public", "seed": str(seeds[3]), "face": "holo"})
    out["links"].append({"link": public_link(seeds[-1], "acme/catalog", "night-ferry"), "kind": "team", "catalog": "acme/catalog",
                         "seed": str(seeds[-1]), "face": "night-ferry"})
    for i, chant in enumerate(["SAGE ZAP SENTINEL PIVOT CRUX EXTINGUISH BIND", "FORGE CHISEL PANTHER SHARD SLED BLISS ANVIL"]):
        secret = bytes([0x11 * (i + 1)]) * 32          # synthetic, plainly not a key
        salt, nonce = bytes([0x20 + i]) * 16, bytes([0x30 + i]) * 12
        blob = lock(secret, chant, salt, nonce)
        *_, Scrypt = _crypto()
        key = Scrypt(salt=salt, length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P).derive(_chant_bytes(chant))
        out["locks"].append({"chant": chant, "secret": secret.hex(), "lock": b64url(blob), "scrypt_key": key.hex(),
                             "link": sealed_link(chant, blob, f"Vector card {i}"), "title": f"Vector card {i}"})
    for text in ["", "abc", "rar/2 public\0agent\0@kody-w/moving_day", "x" * 1000]:
        out["sha256"].append({"utf8": text, "hex": hashlib.sha256(text.encode()).hexdigest()})
    return out


PAGE_CSP = ("default-src 'none'; script-src '{script}'; style-src '{style}'; "
            "connect-src 'self' https://raw.githubusercontent.com; img-src 'self' data:; base-uri 'none'; form-action 'none'")
JS_BEGIN, JS_END = "// ── card.js ──\n", "// ── end card.js ──\n"
CSS_BEGIN, CSS_END = "/* ── card.css ── */\n", "/* ── end card.css ── */\n"


def _csp_hash(text):
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()


PRESS_CSP = ("default-src 'none'; script-src '{script}' https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js; style-src '{style}'; "
             "connect-src 'self' https://rapp-auth.kwildfeuer.workers.dev https://0.peerjs.com wss://0.peerjs.com https://api.open-meteo.com; "
             "img-src 'self' data: blob:; base-uri 'none'; form-action 'none'")
PAGES = {"index.html": "PAGE_CSP", "press.html": "PRESS_CSP"}   # each page inlines card.js (and card.css) and pins its CSP


def build_page(html, card_js, csp_template=None):
    """A card page with card.js (and card.css) inlined verbatim and its Content-Security-Policy pinned to the
    exact script and style."""
    a, b = html.index(JS_BEGIN) + len(JS_BEGIN), html.index(JS_END)
    html = html[:a] + card_js + html[b:]
    if CSS_BEGIN in html:
        a, b = html.index(CSS_BEGIN) + len(CSS_BEGIN), html.index(CSS_END)
        html = html[:a] + (HERE / "card.css").read_text(encoding="utf-8") + html[b:]
    script = html[html.index("<script>") + 8:html.index("</script>")]
    style = html[html.index("<style>") + 7:html.index("</style>")]
    csp = (csp_template or PAGE_CSP).format(script=_csp_hash(script), style=_csp_hash(style))
    return re.sub(r'(<meta http-equiv="Content-Security-Policy" content=")[^"]*(">)', lambda m: m.group(1) + csp + m.group(2), html, count=1)


# ── 7. cartridges: one .html that is the card, with its files, for trading offline (rapp-html/1, in place) ──
CARTRIDGE_ID = "rar_card"
CARTRIDGE_UNUSED = ("kody-w.github.io", "raw.githubusercontent.com")   # named in the page, never contacted offline
ONLINE_CONNECT = "connect-src 'self' https://raw.githubusercontent.com"
OFFLINE_CONNECT = "connect-src 'none'"
DATA_AT = "<script>\n// ── card.js ──"


def _reference():
    sys.path.insert(0, str(VENDOR))
    import rapp
    import rapp_html
    return rapp, rapp_html


def _data_json(value):
    rapp, _ = _reference()
    return rapp.canonical(value).replace("<", "\\u003c")   # never a '<' outside the region: no tag can open


_FACE_SCRIPT = re.compile(r"<script(?![^>]*\bsrc\s*=)[^>]*>([\s\S]*?)</script>", re.I)
_FACE_STYLE = re.compile(r"<style[^>]*>([\s\S]*?)</style>", re.I)


def face_csp_hashes(ui):
    """A live face's inline scripts and styles, as CSP hashes. Its frame inherits the card file's CSP (a srcdoc frame
    does), so a card file allows exactly its own face's code, and nothing else, by these (§8.16)."""
    text = ui.decode("utf-8")
    h = lambda t: "'sha256-" + base64.b64encode(hashlib.sha256(t.encode("utf-8")).digest()).decode() + "'"
    return sorted({h(m) for m in _FACE_SCRIPT.findall(text)}), sorted({h(m) for m in _FACE_STYLE.findall(text)})


TEXT_ID = "rar-card-text"


def _text_esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text_paths(card):
    """The files a card shows as text in its file: its code and its words (.py, .md)."""
    return sorted((p for p in card["files"] if p.endswith((".py", ".md"))), key=lambda p: p.encode("utf-8"))


PICTURES = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp"}
PICTURE_MAX = 400_000          # bytes; a bigger one is only offered to save


def card_pictures(card, files):
    """The pictures a made card shows in its text: [(path, <img> tag)]. What is shown is the fingerprinted file itself."""
    out = []
    for p in sorted(card["files"], key=lambda p: p.encode("utf-8")) if card.get("kind") == "made" else ():
        mime = PICTURES.get(p.rsplit(".", 1)[-1]) if "." in p else None
        if mime and len(files[p]) <= PICTURE_MAX:
            out.append((p, '<img data-file="%s" data-sha256="%s" alt="%s" src="data:%s;base64,%s">' % (
                _text_esc(p), card["files"][p], _text_esc(p), mime, base64.b64encode(files[p]).decode())))
    return out


def card_text(card, files, face=None):
    """The card as plain HTML, readable with no script: in any browser, a sandboxed frame, a phone's preview, or by an
    AI reading the page. The text card, then every .py and .md file exactly as it runs (CARDS.md §7.2)."""
    out = ['<section id="%s" aria-label="This card as text">' % TEXT_ID,
           "<h2>" + _text_esc(card["title"]) + "</h2>", *[tag for _, tag in card_pictures(card, files)],
           '<pre class="robot">' + _text_esc("\n".join(l.rstrip() for l in ascii_robot(card.get("name") or card["title"]))) + "</pre>",
           "<pre>" + _text_esc(ascii_card(card, face)) + "</pre>",
           "<p>Below is every file this card carries that reads as text, exactly as it runs. Each one is checked against "
           "the card's own sha256 fingerprint, and a card file whose text and code differ is refused.</p>"]
    for p in text_paths(card):
        out.append("<h3>" + _text_esc(p) + "</h3>")
        out.append('<pre data-file="%s" data-sha256="%s">' % (_text_esc(p), card["files"][p]) + _text_esc(files[p].decode("utf-8")) + "</pre>")
    return "\n".join(out + ["</section>"]) + "\n"


def check_card_text(text, card, files):
    """A card file shows each of its text files once, exactly as the fingerprinted bytes (rule: what you read runs)."""
    if text.count('<section id="%s"' % TEXT_ID) != 1:
        raise ValueError("a card file shows itself as text")
    for p in text_paths(card):
        opener = '<pre data-file="%s" data-sha256="%s">' % (_text_esc(p), card["files"][p])
        if text.count(opener) != 1 or (opener + _text_esc(files[p].decode("utf-8")) + "</pre>") not in text:
            raise ValueError(f"its text of {p} isn't the code it runs")
    shown = re.findall(r'<img data-file="[^>]*>', text)
    if shown and shown != [tag for _, tag in card_pictures(card, files)]:      # a card made before pictures were shown has none
        raise ValueError("a picture it shows isn't the file it carries")


def offline_page(page_html, card, ui=None, text=""):
    """The card page with this card and the word list inside it, and no network at all. With a live face (ui), its CSP
    also allows that face's own scripts and styles, and blob: (a face's modules and pictures), and nothing more."""
    if page_html.count(ONLINE_CONNECT) != 1 or page_html.count(DATA_AT) != 1:
        raise ValueError("not the RAR card page")
    data = ('<script type="application/json" id="rar-card">' + _data_json(card) + "</script>\n"
            '<script type="application/json" id="rar-words">' + _data_json(WORDS) + "</script>\n")
    out = page_html.replace(ONLINE_CONNECT, OFFLINE_CONNECT).replace(DATA_AT, text + data + DATA_AT)
    if ui is not None:
        sc, st = face_csp_hashes(ui)
        m = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', out)
        csp = m.group(1) if m else ""
        k = re.search(r"script-src ('sha256-[A-Za-z0-9+/=]+'); style-src ('sha256-[A-Za-z0-9+/=]+'); ", csp)
        if not k or csp.count("img-src 'self' data:;") != 1:
            raise ValueError("not the RAR card page")
        csp2 = csp.replace(k.group(0), "script-src " + " ".join([k.group(1)] + sc + ["blob:"]) + "; style-src " + " ".join([k.group(2)] + st) + "; ", 1)
        csp2 = csp2.replace("img-src 'self' data:;", "img-src 'self' data: blob:;", 1)
        out = out[:m.start(1)] + csp2 + out[m.end(1):]
    return out


# ── Identity and signatures: rapp/1 (SPEC §6.2, §10), made quantum-safe by RAR's registered extension (CARDS.md §8.12).
# A holder has ONE eternal rapp/1 rappid, `rappid:@owner/slug:Hb("rapp/1:rappid", SPKI)`, minted once from its P-256
# key and never re-minted. Every `sig` is a §10 detached JWS (ES256 or EdDSA, kid = that rappid), checked with the
# vendored rapp/1 reference. The quantum-safe half is RAR's: an ML-DSA-65 key `pq` inside the signed value (so the
# rappid's own key vouches for it) and `pqsig`, ML-DSA-65 over PQ_TAG + the same JWS signing input. rapp/1 readers
# check `sig` as always; RAR readers also require `pqsig` whenever `pq` is present.
HOLDER_OWNER = "local"          # the rapp/1 owner label for an identity minted on one's own device (as brainstems' @local/…)
PQ_TAG = b"rar-pq/1\n"


def _spki(pub):
    from cryptography.hazmat.primitives import serialization
    return pub.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)


def holder(ec_key, pq_key=None, rappid=None, owner=HOLDER_OWNER, slug="holder"):
    """An identity. Pass the stored rappid to reuse it (rapp/1 canonicalize-on-read); without one it is minted, once."""
    rapp, _ = _reference()
    spki = _spki(ec_key.public_key())
    rid = rappid or rapp.mint_rappid(owner, slug, spki)
    if not rapp.rappid_valid(rid) or rapp.rappid_parts(rid)["hash"] != rapp.Hb("rapp/1:rappid", spki):
        raise ValueError("that rappid wasn't minted from this key")
    return {"ec": ec_key, "pq": pq_key, "rappid": rid}


def new_key(owner=HOLDER_OWNER, slug="holder", pq=True):
    """A fresh holder: a P-256 key, its eternal rappid, and (unless pq=False) its ML-DSA-65 key."""
    from cryptography.hazmat.primitives.asymmetric import ec, mldsa
    return holder(ec.generate_private_key(ec.SECP256R1()), mldsa.MLDSA65PrivateKey.generate() if pq else None, owner=owner, slug=slug)


def _identity(k):
    """The public half of a holder: {rappid, spki, pq?}."""
    out = {"rappid": k["rappid"], "spki": _b64u(_spki(k["ec"].public_key()))}
    if k.get("pq") is not None:
        out["pq"] = _b64u(k["pq"].public_key().public_bytes_raw())
    return out


def _jws(key, kid, value):
    """(sig, signing input): a rapp/1 §10 detached JWS over canonical(value); ES256 (deterministic) or EdDSA by key type."""
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature
    rapp, _ = _reference()
    es = isinstance(key, ec.EllipticCurvePrivateKey)
    prot = _b64u(rapp.canonical({"alg": "ES256" if es else "EdDSA", "b64": False, "crit": ["b64"], "kid": kid}).encode("utf-8"))
    si = prot.encode("ascii") + b"." + rapp.canonical(value).encode("utf-8")
    if es:
        r, s_ = decode_dss_signature(key.sign(si, ec.ECDSA(hashes.SHA256(), deterministic_signing=True)))
        raw = r.to_bytes(32, "big") + s_.to_bytes(32, "big")
    else:
        raw = key.sign(si)
    return prot + ".." + _b64u(raw), si


def _unsigned(obj):
    return {k: v for k, v in obj.items() if k not in ("sig", "pqsig")}


def _hsign(k, obj):
    """obj signed by holder k: a §10 `sig`, and with an ML-DSA key, `pqsig` over the same signing input."""
    value = _unsigned(obj)
    sig, si = _jws(k["ec"], k["rappid"], value)
    out = dict(value, sig=sig)
    if k.get("pq") is not None:
        out["pqsig"] = _b64u(k["pq"].sign(PQ_TAG + si))
    return out


def _verify(value, sig, spki, kid, pq=None, pqsig=None):
    """rapp/1 §10 check of sig (kid's tail must be Hb(spki)), then, if pq is given, the ML-DSA-65 half too."""
    from cryptography.hazmat.primitives.asymmetric import mldsa
    rapp, _ = _reference()
    try:
        ok, _why = rapp.verify_detached_jws(value, sig, spki, expected_kid=kid)
        if not ok:
            return False
        if pq is not None:
            si = sig.split(".")[0].encode("ascii") + b"." + rapp.canonical(value).encode("utf-8")
            mldsa.MLDSA65PublicKey.from_public_bytes(unb64url(pq)).verify(unb64url(pqsig), PQ_TAG + si)
        return True
    except Exception:
        return False


def _hcheck(obj, who):
    """Both halves of obj's signature, by the rappid at obj[who]. An object carrying `pq` must carry a good `pqsig`."""
    if ("pq" in obj) != ("pqsig" in obj) or not isinstance(obj.get("spki"), str):
        return False
    try:
        spki = unb64url(obj["spki"])
    except Exception:
        return False
    return _verify(_unsigned(obj), obj.get("sig"), spki, obj.get(who), obj.get("pq"), obj.get("pqsig"))


# ── Proofs (CARDS.md §8.11): signed records that ride inside a card file, each signed by its holder's eternal rapp/1
# rappid (§10 JWS), so anyone can check who said it, and quantum-safe when it carries pq/pqsig (§8.12).
PROOF = "rar-proof/1"
PROOF_KINDS = {"auto": {"by"}, "game-used": {"source", "run", "passed", "of", "at"},
               "stats": {"trust", "judged", "at"}, "battle": {"task", "against", "won", "judge", "at"},
               "moment": {"place", "feeling", "at"}, "visited": {"world", "poi", "at"}, "held": {"world", "poi", "at"},
               "owner": {"from", "to", "at"}, "prophecy": {"sealed", "opens"}, "discovered": {"species", "at"},
               "witness": {"deck", "id", "at"}, "earned": {"deck", "id", "at"}}


def _b64u(b):
    return base64.urlsafe_b64encode(b).decode().rstrip("=")


def proof_message(p):
    """The JWS signing input of a signed object (what both of its signatures cover, but for PQ_TAG)."""
    rapp, _ = _reference()
    return p["sig"].split(".")[0].encode("ascii") + b"." + rapp.canonical(_unsigned(p)).encode("utf-8")


def sign_proof(k, seed, kind, body):
    """A proof about the card `seed`, signed by holder k (new_key / holder). Strings only."""
    p = dict({"proof": PROOF, "card": str(seed), "kind": kind, "body": body}, **_identity(k))
    _shape(p, seed)
    return _hsign(k, p)


def _shape(p, seed):
    rapp, _ = _reference()
    base = {"proof", "card", "kind", "body", "rappid", "spki"}
    if not isinstance(p, dict) or set(p) - {"sig", "pqsig"} not in (base, base | {"pq"}) or p["proof"] != PROOF:
        raise ValueError("not a rar-proof/1")
    if p["card"] != str(seed):
        raise ValueError("that proof is about another card")
    if p["kind"] not in PROOF_KINDS or not isinstance(p["body"], dict) or set(p["body"]) != PROOF_KINDS[p["kind"]]:
        raise ValueError("a proof is one of " + ", ".join(PROOF_KINDS) + ", with its own fields")
    if not all(isinstance(v, str) and 0 < len(v) <= 300 for v in p["body"].values()):
        raise ValueError("a proof's fields are short strings")
    if not rapp.rappid_valid(p["rappid"]) or rapp.rappid_parts(p["rappid"])["hash"] != rapp.Hb("rapp/1:rappid", unb64url(p["spki"])):
        raise ValueError("that proof's rappid isn't its key (rapp/1 §6.2)")


def check_proof(p, seed, verify=True):
    """A proof, checked: its shape, that it is about this card, that its rappid is its key, and its signatures."""
    _shape(p, seed)
    if set(p) & {"sig", "pqsig"} != ({"sig", "pqsig"} if "pq" in p else {"sig"}):
        raise ValueError("that proof isn't signed (a proof with pq needs pqsig too)")
    if verify and not _hcheck(p, "rappid"):
        raise ValueError("that proof's signature doesn't check")
    return p


def quantum_safe(p):
    """True for a signed object whose ML-DSA-65 half is present (check it with check_proof / check_pack first)."""
    return "pq" in p and "pqsig" in p


# ── Sealed packs and rip receipts (CARDS.md §13.4). A pack proves what it held from the moment it was sealed, and
# whether it has been ripped: "sealed" means its key was never released; "ripped" has a signed receipt. It can't prove
# nobody copied a key once released, and it doesn't pretend to (no file can).
PACK = "rar-pack/1"


def make_pack(priv, title, cards, to="anyone", at=None):
    """Seal a pack of cards (any JSON list, e.g. base cards). -> (pack, key): the sender's AI keeps `key`, never sends it unasked."""
    _, _, _, _, AESGCM, _, _ = _crypto()
    me = _identity(priv)
    key, nonce, salt = os.urandom(32), os.urandom(12), os.urandom(16)
    inner = canonical_json({"cards": cards, "salt": _b64u(salt)}).encode("utf-8")
    body = {"pack": PACK, "title": str(title)[:80], "from": me["rappid"], **{k: v for k, v in me.items() if k != "rappid"}, "to": to, "count": str(len(cards)),
            "commit": hashlib.sha256(salt + canonical_json(cards).encode("utf-8")).hexdigest(),
            "nonce": _b64u(nonce), "box": _b64u(AESGCM(key).encrypt(nonce, inner, PACK.encode())), "sealed": at or moment()}
    body["id"] = hashlib.sha256(canonical_json(body).encode("utf-8")).hexdigest()[:16]
    return _hsign(priv, body), _b64u(key)


def check_pack(pk):
    if pk.get("pack") != PACK or not _hcheck(pk, "from"):
        raise ValueError("that pack isn't signed by who it says it's from")
    if hashlib.sha256(canonical_json({k: v for k, v in pk.items() if k not in ("id", "sig", "pqsig")}).encode("utf-8")).hexdigest()[:16] != pk["id"]:
        raise ValueError("that pack was changed after it was sealed")
    return pk


def rip_request(priv, pk, at=None):
    """The holder asks to rip: signed, so the sender knows who ripped it and when."""
    check_pack(pk)
    me = _identity(priv)
    if pk["to"] not in ("anyone", me["rappid"]):
        raise ValueError("that pack is sealed to someone else")
    body = dict({"rip": "request", "pack": pk["id"], "commit": pk["commit"], "by": me["rappid"], "at": at or moment()}, **{k: v for k, v in me.items() if k != "rappid"})
    return _hsign(priv, body)


def release(priv, pk, req, key, at=None):
    """The sender's AI answers a good request with the key, in a signed rip receipt. The receipt is the pack's 'ripped' mark."""
    check_pack(pk)
    if req.get("pack") != pk["id"] or req.get("commit") != pk["commit"] or not _hcheck(req, "by"):
        raise ValueError("that isn't a good rip request for this pack")
    if pk["to"] not in ("anyone", req["by"]):
        raise ValueError("that pack is sealed to someone else")
    me = _identity(priv)
    if me["rappid"] != pk["from"]:
        raise ValueError("only the pack's sender can release its key")
    rb = dict({"rip": "receipt", "pack": pk["id"], "commit": pk["commit"], "ripped_by": req["by"], "asked": req["at"], "at": at or moment(), "key": key},
              **{k: v for k, v in me.items() if k != "rappid"}, by=me["rappid"])
    return _hsign(priv, rb)


def rip(pk, receipt):
    """Open a pack with its receipt: checks the receipt is the sender's, and that what's inside is what was sealed."""
    _, _, _, _, AESGCM, _, _ = _crypto()
    check_pack(pk)
    if receipt.get("pack") != pk["id"] or receipt.get("by") != pk["from"] or not _hcheck(receipt, "by"):
        raise ValueError("that receipt isn't from this pack's sender")
    inner = json.loads(AESGCM(unb64url(receipt["key"])).decrypt(unb64url(pk["nonce"]), unb64url(pk["box"]), PACK.encode()))
    if hashlib.sha256(unb64url(inner["salt"]) + canonical_json(inner["cards"]).encode("utf-8")).hexdigest() != pk["commit"]:
        raise ValueError("what's inside isn't what was sealed")
    return inner["cards"]


def pack_status(pk, receipts=()):
    """'sealed' (no receipt from its sender), or 'ripped by … at …'."""
    check_pack(pk)
    for r in receipts:
        if r.get("pack") == pk["id"] and r.get("by") == pk["from"] and _hcheck(r, "by"):
            return {"status": "ripped", "by": r["ripped_by"], "at": r["at"]}
    return {"status": "sealed"}


def cartridge(page_html, card, files, face=None, proofs=None, egg=None):
    """One self-contained .html: the card page (in-place rapp-html/1 application) carrying the card's files.

    Any rapp-html/1 reader can check it; the page itself proves and offers the files with no network."""
    if set(files) != set(card["files"]) or any(hashlib.sha256(b).hexdigest() != card["files"][p] for p, b in files.items()):
        raise ValueError("the files don't match the card's fingerprints")
    rapp, H = _reference()
    fe0 = json.loads(face).get("egg") if face is not None else None
    ui = check_card_egg(egg, card, fe0)[1]["ui.html"] if fe0 and egg is not None else None
    fd = json.loads(face) if face is not None else (json.loads(files["face.json"]) if "face.json" in files else None)
    page = offline_page(page_html, card, ui, card_text(card, files, fd)).encode("utf-8")
    label = {"schema": "rapp-application/1.0", "id": CARTRIDGE_ID, "name": card["title"], "ui": "index.html"}
    parts = []
    agent_py = [p for p in files if p.endswith(".py")] if card["kind"] in ("agent", "made") else []
    fe = json.loads(face).get("egg") if face is not None else None
    names = [p.rsplit("/", 1)[-1] for p in agent_py]
    if len(set(names)) != len(names):
        raise ValueError("two of its agent files have the same name")
    if len(agent_py) == 1:
        label["agent"] = names[0]
    for p in sorted(agent_py):   # each agent rides as its own `agent` part, so any rapp-html/1 host (a Brainstem) can load it
        parts.append(("agent", card["title"], {p.rsplit("/", 1)[-1]: files[p]}))
    if "SKILL.md" in files:     # a card that carries a skill (a factory card's spec, bar and evidence) shows it as a skill part
        parts.append(("skill", card["title"], {"SKILL.md": files["SKILL.md"]}))
    if fe:                   # the card's egg (§8.14) rides beside it: its face, models and the artist's rappid
        if egg is None:
            raise ValueError("this face pins an egg: bring it")
        check_card_egg(egg, card, fe)
        parts.append(("egg", card["title"], {fe["file"].rsplit("/", 1)[-1]: egg}))
    elif egg is not None:
        raise ValueError("this face pins no egg")
    app = {CARTRIDGE_ID + "/manifest.json": rapp.canonical(label).encode("utf-8"),
           H.PAGE_PATH: H.page_octets(rapp.Hb("rapp/1:egg", page), (), False, sorted(set(CARTRIDGE_UNUSED) | set(H.sites(page))))}   # every site it names: never contacted
    for p, b in files.items():
        app[f"{CARTRIDGE_ID}/files/{p}"] = b
    if face is not None and files.get("face.json") == face:
        face = None                                   # a made card's face is already one of its files: carry it once
    if face is not None:                              # the card travels with its art: one face file, as served
        f = check_face(json.loads(face))
        if f["card"] != card["name"]:
            raise ValueError("that face is for another card")
        app[f"{CARTRIDGE_ID}/face.json"] = face
    if proofs:                                        # signed proofs ride with the card (§8.11)
        for pr in proofs:
            check_proof(pr, card["seed"])
        app[f"{CARTRIDGE_ID}/proofs.json"] = (canonical_json(proofs) + "\n").encode("utf-8")
    facts, why = H._application(app, page)
    if why or facts["undeclared"]:
        raise ValueError(why or "the page names undeclared sites: " + ", ".join(facts["undeclared"]))
    manifest, blocks, orientation, _ = H._compose(card["title"], [("application", card["title"], app)] + parts)
    region = "\n".join([H.INPLACE_BEGIN, H.ORIENTATION_OPEN + orientation.decode("ascii") + H.CLOSE,
                        H.MANIFEST_OPEN + manifest + H.CLOSE] + blocks + [H.INPLACE_END])
    text = page.decode("utf-8")
    at = text.rindex("</body>")
    out = (text[:at] + region + text[at:]).encode("utf-8")
    H.read(out)                                          # the reference reader must accept it
    if H.strip(out) != page or not H.application(out):
        raise ValueError("the cartridge doesn't give its page back")
    return out


# ── Apple Wallet (CARDS.md §7.1): a pass made from a .card.html. The pass is a still picture of the card that points back
# to it; the .card.html stays the card. Without a Pass Type ID certificate the pass is written unsigned, complete
# otherwise, and `wallet ... --cert --key --wwdr` (or Apple's signpass) signs it later.
WALLET_PASS_TYPE = "pass.rar.cards"
WALLET_TEAM = "UNSIGNED00"


def _png(img):
    import io
    b = io.BytesIO(); img.save(b, "PNG", optimize=True); return b.getvalue()


def wallet_pass(data, pass_type=WALLET_PASS_TYPE, team=WALLET_TEAM, signer=None):
    """A .pkpass (bytes) for a card file. signer: (cert_pem, key_pem, wwdr_pem) to sign it, or None to leave it unsigned."""
    import io, zipfile
    from PIL import Image, ImageDraw
    got = read_cartridge(data)
    card = got["card"]
    f = json.loads(got["face"]) if got["face"] else {}
    front = f.get("front") or {}
    st = front.get("stats") if isinstance(front.get("stats"), dict) else {}
    signed = bool(f.get("edition")) and check_edition(f, card["seed"])
    files = {}
    for scale, sz in (("", 29), ("@2x", 58), ("@3x", 87)):                  # the icon: RAR's gold R
        im = Image.new("RGBA", (sz, sz), (22, 27, 34, 255)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([1, 1, sz - 2, sz - 2], radius=sz // 5, outline=(201, 168, 76, 255), width=max(1, sz // 20))
        d.text((sz * 0.34, sz * 0.18), "R", fill=(240, 230, 208, 255), font_size=int(sz * 0.6)) if hasattr(d, "text") else None
        files[f"icon{scale}.png"] = _png(im)
    art = front.get("art") or {}
    kind = next(iter(art), None)
    if kind in ("png", "jpeg", "webp"):                                    # the thumbnail: the face's own art
        src = Image.open(io.BytesIO(base64.b64decode(art[kind]))).convert("RGB")
        for scale, w in (("", 90), ("@2x", 180), ("@3x", 270)):
            h = round(w * 4 / 3)
            files[f"thumbnail{scale}.png"] = _png(src.resize((w, round(w * src.height / src.width))).crop((0, 0, w, h)) if src.height / src.width >= 4 / 3
                                                  else src.resize((w, round(w * src.height / src.width))))
    seed = card["seed"]
    link = public_link(int(seed), face=f.get("pack")) if f.get("pack") else public_link(int(seed))
    back = [{"key": "t%d" % i, "label": (t.get("keyword") or "ABILITY").upper(), "value": t.get("text", "")}
            for i, t in enumerate(front.get("text") or []) if isinstance(t, dict)]
    if front.get("flavor"):
        back.append({"key": "flavor", "label": "FLAVOR", "value": front["flavor"]})
    back += [{"key": "file", "label": "THE CARD", "value": "This pass is a picture of the card. The card is its .card.html file: keep that file; it works offline."},
             {"key": "seed", "label": "SEED", "value": seed}, {"key": "link", "label": "OPEN IT", "value": link}]
    if f.get("egg"):
        back.append({"key": "egg", "label": "EGG (rapp/1)", "value": f["egg"]["egg_hash"]})
    if got["proofs"]:
        back.append({"key": "proofs", "label": "PROOFS", "value": ", ".join(sorted({p["kind"] for p in got["proofs"]}))})
    sec = [x for x in ({"key": "number", "label": "NUMBER", "value": f.get("number", "")},
                       {"key": "edition", "label": "EDITION", "value": ("1st Edition, signed by RAR \u2713" if signed else "")}) if x["value"]]
    aux = [x for x in ({"key": "hp", "label": "HP", "value": st.get("hp", "")}, {"key": "corner", "label": "P/T", "value": front.get("corner", "")},
                       {"key": "parallel", "label": "PARALLEL", "value": (f.get("parallel") or {}).get("name", "")}) if x["value"]]
    pas = {"formatVersion": 1, "passTypeIdentifier": pass_type, "teamIdentifier": team, "serialNumber": card_id(card) + "." + (f.get("pack") or "card"),
           "organizationName": "RAR", "description": "RAR card: " + card["title"], "logoText": "RAR",
           "foregroundColor": "rgb(240, 230, 208)", "backgroundColor": "rgb(22, 27, 34)", "labelColor": "rgb(201, 168, 76)",
           "generic": {"primaryFields": [{"key": "title", "label": front.get("subtitle", "CARD").upper(), "value": card["title"]}],
                       "secondaryFields": sec, "auxiliaryFields": aux, "backFields": back},
           "barcodes": [{"format": "PKBarcodeFormatQR", "message": link, "messageEncoding": "iso-8859-1", "altText": f.get("number") or card["title"][:20]}]}
    files["pass.json"] = (json.dumps(pas, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    files["manifest.json"] = (json.dumps({k: hashlib.sha1(v).hexdigest() for k, v in sorted(files.items())}, indent=1) + "\n").encode()
    if signer:
        from cryptography import x509
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.serialization import pkcs7
        cert, key, wwdr = (x509.load_pem_x509_certificate(signer[0]), serialization.load_pem_private_key(signer[1], None),
                           x509.load_pem_x509_certificate(signer[2]))
        files["signature"] = (pkcs7.PKCS7SignatureBuilder().set_data(files["manifest.json"]).add_signer(cert, key, hashes.SHA256())
                              .add_certificate(wwdr).sign(serialization.Encoding.DER, [pkcs7.PKCS7Options.DetachedSignature, pkcs7.PKCS7Options.Binary]))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            zi = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, files[name])
    return out.getvalue()


def read_cartridge(data):
    """A .card.html, read and checked: {card, files, face}. Raises ValueError unless every fingerprint matches."""
    _, H = _reference()
    text = data.decode("utf-8")
    m = re.search(r'<script type="application/json" id="rar-card">(.*?)</script>', text, re.S)
    if not m:
        raise ValueError("that isn't a RAR card file")
    card = json.loads(m.group(1))
    manifest, parts = H.read(data)                    # the rapp-html/1 reader checks every file's own fingerprint
    app = next((p for p, e in zip(parts, manifest["parts"]) if e["kind"] == "application"), {})
    files = {p[len("rar_card/files/"):]: b for p, b in app.items() if p.startswith("rar_card/files/")}
    if set(files) != set(card.get("files", {})) or any(hashlib.sha256(b).hexdigest() != card["files"][p] for p, b in files.items()):
        raise ValueError("its files don't match its own fingerprints")
    if card.get("kind") == "made" and made_seed(card) != int(card["seed"]):
        raise ValueError("its record was changed after it was made")
    check_card_text(text, card, files)
    proofs = json.loads(app["rar_card/proofs.json"]) if "rar_card/proofs.json" in app else []
    for pr in proofs:
        check_proof(pr, card["seed"])
    face = app.get("rar_card/face.json") or files.get("face.json")
    eggs = [b for p, e in zip(parts, manifest["parts"]) if e["kind"] == "egg" for b in p.values()]
    fe = json.loads(face).get("egg") if face else None
    if len(eggs) > 1 or bool(fe) != bool(eggs):
        raise ValueError("a card file carries its face's egg, and only that")
    if fe:
        check_card_egg(eggs[0], card, fe)
    return {"card": card, "files": files, "face": face, "proofs": proofs, "egg": eggs[0] if eggs else None}


def load_cartridge(data, agents_dir, replace=False):
    """Put a card file's agent into a Brainstem's agents folder, which it hotloads on the next message. Checked first:
    every file against its fingerprint, the egg against its pin. A different file of that name is kept unless replace."""
    got = read_cartridge(data)
    pys = [p for p in got["files"] if p.endswith(".py")]
    if not pys:
        raise ValueError("that card carries no agent")
    agents_dir = Path(agents_dir)
    if not agents_dir.is_dir():
        raise ValueError(f"{agents_dir} is not a Brainstem agents folder")
    done = []
    for p in pys:
        target, octets = agents_dir / p.rsplit("/", 1)[-1], got["files"][p]
        if target.exists() and target.read_bytes() == octets:
            done.append((target.name, "already there"))
            continue
        if target.exists() and not replace:
            raise ValueError(f"{target.name} is already in {agents_dir} and is different; say --replace to put this card's in its place")
        target.write_bytes(octets)
        done.append((target.name, "loaded"))
    return done


def add_proofs(data, page_html, new):
    """A card file again, carrying its proofs and `new` ones (a proof already there is kept once)."""
    got = read_cartridge(data)
    keep = got["proofs"] + [p for p in new if p not in got["proofs"]]
    face = got["face"] if got["face"] is not None and got["files"].get("face.json") != got["face"] else None
    return cartridge(page_html, got["card"], got["files"], face, keep, got["egg"])


# ── Pressed into a gist (CARDS.md §7.1) ──────────────────────────────────────────────────────────────────

GIST_VIEW = "https://gisthost.github.io/?"
_GIST = re.compile(r"(?:https://(?:gist\.github\.com/(?:[A-Za-z0-9-]+/)?|gisthost\.github\.io/\?|gistpreview\.github\.io/\?))?([0-9a-f]{20,40})(?:[/=&#?].*)?")


def gist_id(ref):
    """The gist a link or a bare id names, or None."""
    m = _GIST.fullmatch(str(ref).strip())
    return m.group(1) if m else None


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "rar-card"}), timeout=30) as r:
        return r.read()


def from_gist(ref, get=_get):
    """The card pressed into a gist: the very bytes, read as a card and checked before anyone uses them."""
    gid = gist_id(ref)
    if not gid:
        raise ValueError("that isn't a gist's link or id")
    files = json.loads(get("https://api.github.com/gists/" + gid))["files"]
    f = next((f for n, f in sorted(files.items()) if n.endswith(".card.html")), None)
    if not f:
        raise ValueError("that gist holds no .card.html")
    raw = f["raw_url"]
    if not raw.startswith("https://gist.githubusercontent.com/"):
        raise ValueError("that gist's file isn't on GitHub")
    data = get(raw)
    read_cartridge(data)
    return data


def _gh(args, data=None):
    import subprocess
    r = subprocess.run(["gh", *args], input=data, capture_output=True, timeout=120)
    if r.returncode:
        raise RuntimeError("GitHub said: " + r.stderr.decode("utf-8", "replace").strip()[:300])
    return r.stdout


def press_gist(data, name, public=True, gh=_gh, get=_get):
    """Press a card file into a new gist. Always a new one: a pressing is a snapshot, so a card that changed, or that one
    more artist signed, is pressed again and the earlier pressing stays as it was. -> {id, gist, view, sha256}"""
    got = read_cartridge(data)                       # only a card that checks is pressed
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", re.sub(r"\.card\.html$", "", name)).strip("-.") + ".card.html"
    made = json.loads(gh(["api", "gists", "--input", "-"], json.dumps({
        "description": f"{got['card']['title']}: a RAR card", "public": bool(public),
        "files": {name: {"content": data.decode("utf-8")}}}).encode("utf-8")))
    if get(made["files"][name]["raw_url"]) != data:
        raise RuntimeError(f"what GitHub gives back isn't the card that was pressed: {made['html_url']}")
    return {"id": made["id"], "gist": made["html_url"], "view": GIST_VIEW + made["id"], "sha256": hashlib.sha256(data).hexdigest()}


def card_bytes(ref):
    """A card file's bytes, from a file or from the gist it was pressed into."""
    return Path(ref).read_bytes() if Path(ref).exists() else from_gist(ref) if gist_id(ref) else Path(ref).read_bytes()


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    if cmd == "chant":
        print(" ".join(chant_of(int(args[0]))))
    elif cmd == "seed":
        print(seed_of(" ".join(args)))
    elif cmd == "public":
        cat = args[args.index("--catalog") + 1] if "--catalog" in args else None
        s = public_seed(args[0], args[1], cat)
        print(json.dumps({"seed": str(s), "chant": " ".join(chant_of(s)), "link": public_link(s, cat)}, indent=1))
    elif cmd == "page":
        for name, csp in PAGES.items():
            path = HERE / name
            path.write_text(build_page(path.read_text(encoding="utf-8"), (HERE / "card.js").read_text(encoding="utf-8"), globals()[csp]), encoding="utf-8")
            print(f"wrote cards/{name} (card.js and card.css inlined, CSP pinned)")
        pin_press()
    elif cmd in ("cartridge", "gist") and not (cmd == "gist" and args and (args[0].endswith(".html") or gist_id(args[0]))):
        cat = json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))
        want = args[0]
        try:
            want_seed = str(parse_link(want)["seed"]) if ("#" in want or "/" in want and want[:2] in ("p/", "t/")) else None
        except ValueError:
            want_seed = None
        card = next((c for c in cat["cards"] if c["name"] == want or c["seed"] == want or c["seed"] == want_seed
                     or want_seed in c.get("seed_aliases", [])), None)
        if not card:
            print(f"no card {want!r} in RAR")
            return 1
        face_name = args[args.index("--face") + 1] if "--face" in args else (parse_link(want).get("face") if want_seed else None)
        face = (REPO / "api" / "v1" / "faces" / face_name / f"{card_id(card)}.json").read_bytes() if face_name else None
        out = Path(args[args.index("-o") + 1]) if "-o" in args else Path(re.sub(r"[^A-Za-z0-9._-]+", "-", card["name"]).strip("-") + ".card.html")
        files = {p: (REPO / p).read_bytes() for p in card["files"]}
        fe = json.loads(face).get("egg") if face else None
        egg = (HERE / fe["file"]).read_bytes() if fe else None
        html = cartridge((HERE / "index.html").read_text(encoding="utf-8"), card, files, face, egg=egg)
        if cmd == "gist":
            print(json.dumps(press_gist(html, out.name, "--secret" not in args), indent=1))
            return 0
        out.write_bytes(html)
        print(f"wrote {out}: {card['title']}{' (' + face_name + ' face)' if face else ''}, {len(files)} file(s), works offline, a rapp-html/1 container")
    elif cmd == "gist":                              # a card file, or a card pressed before, into a gist of its own
        data = card_bytes(args[0])
        name = Path(args[0]).name if args[0].endswith(".html") else re.sub(r"[^a-z0-9]+", "-", read_cartridge(data)["card"]["title"].lower())
        print(json.dumps(press_gist(data, name, "--secret" not in args), indent=1))
    elif cmd == "faces":
        cat = json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))
        want = build_faces(cat)
        have = {p.relative_to(REPO).as_posix(): p.read_bytes() for p in (REPO / "api" / "v1" / "faces").rglob("*.json")}
        for extra in ("api/v1/faces.json", "api/v1/pop.json"):
            if (REPO / extra).exists():
                have[extra] = (REPO / extra).read_bytes()
        if "--check" in args:
            drift = sorted(p for p in set(want) | set(have) if want.get(p) != have.get(p))
            print(f"faces: {len(want) - 2} faces" + (f"; drift in {len(drift)} files, e.g. {drift[:3]}" if drift else ", in step"))
            return 1 if drift else 0
        for p in set(have) - set(want):
            (REPO / p).unlink()
        for p, b in want.items():
            (REPO / p).parent.mkdir(parents=True, exist_ok=True)
            if have.get(p) != b:
                (REPO / p).write_bytes(b)
        print(f"wrote {len(want) - 2} faces, api/v1/faces.json and api/v1/pop.json")
    elif cmd == "wallet":                            # a card file as an Apple Wallet pass: wallet <x.card.html> [-o x.pkpass] [--pass-type id --team id --cert c.pem --key k.pem --wwdr w.pem]
        opt = {k: args[args.index(k) + 1] for k in ("-o", "--pass-type", "--team", "--cert", "--key", "--wwdr") if k in args}
        signer = tuple(Path(opt[k]).read_bytes() for k in ("--cert", "--key", "--wwdr")) if "--cert" in opt else None
        b = wallet_pass(Path(args[0]).read_bytes(), opt.get("--pass-type", WALLET_PASS_TYPE), opt.get("--team", WALLET_TEAM), signer)
        out = Path(opt.get("-o") or re.sub(r"\.card\.html$", "", Path(args[0]).name) + ".pkpass")
        out.write_bytes(b)
        print(f"wrote {out}: an Apple Wallet pass, " + ("signed" if signer else
              "unsigned (Wallet adds only signed passes: sign it with a Pass Type ID certificate, --cert --key --wwdr, or Apple's signpass)"))
    elif cmd == "open":                              # read a .card.html in a terminal: checked, then drawn as text
        got = read_cartridge(card_bytes(args[0]))
        f = json.loads(got["face"]) if got["face"] else None
        print(ascii_card(got["card"], f))
        ok = check_edition(f, got["card"]["seed"]) if f and f.get("edition") else None
        print("checked: every file matches its fingerprint" + (", its egg is the one its face pins" if got["egg"] else "") +
              ("; 1st Edition seal " + ("verified" if ok else "NOT verified") if ok is not None else "") +
              (f"; {len(got['proofs'])} proof(s)" if got["proofs"] else ""))
    elif cmd in ("load", "agent"):                   # the cartridge: a card file's agent, checked, into a Brainstem's agents folder
        out = Path(args[args.index("-o") + 1]) if "-o" in args else Path.home() / ".brainstem" / "src" / "rapp_brainstem" / "agents"
        try:
            done = load_cartridge(card_bytes(args[0]), out, replace="--replace" in args)
        except ValueError as e:
            print(e)
            return 1
        for name, what in done:
            print(f"{what}: {name} in {out} (checked against the card's fingerprint); the next chat message can use it")
    elif cmd == "press":                             # make your own: a run of cards stamped from one sheet
        sheet = Path(args[0]).read_bytes()
        opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
        run, title, by = int(opt("--run", "6")), opt("--title"), opt("--by")
        if not title or not by:
            print("usage: rar_card.py press SHEET --title T --by NAME [--what LINE] [--run 6] [--genre G/SUB] [--layers SHEET.layers.json] [--agent FILE.py] [-o DIR]")
            return 2
        agent = Path(opt("--agent")).read_bytes() if opt("--agent") else None
        out = Path(opt("-o", ".")); out.mkdir(parents=True, exist_ok=True)
        layers = json.loads(Path(opt("--layers")).read_text()) if opt("--layers") else None   # {model, layers}, from the painter
        for fname, html, card in press_run(sheet, title, by, opt("--what", ""), run, opt("--genre", "productivity/general"),
                                           layers, agent, Path(opt("--agent")).name if opt("--agent") else None):
            (out / fname).write_bytes(html)
            print(f"{out / fname}: {card['chant']}")
    elif cmd == "egg":                               # the artist's kit: egg <card> <ui.html> <rappid> <by> <license> [model.glb ...] [--lite x.glb] [--poster p.webp] [--size 12] [--three]
        cat = {c["name"]: c for c in json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))["cards"]}
        a, opt = list(argv[1:]), {}
        three = "--three" in a
        if three:
            a.remove("--three")
        for k in ("--lite", "--poster", "--size"):
            if k in a:
                i = a.index(k); opt[k] = a[i + 1]; del a[i:i + 2]
        name, ui, rid, by, lic, *glbs = a
        c = cat[name]
        models = {Path(g).name: Path(g).read_bytes() for g in glbs}
        if "--lite" in opt:
            models[Path(opt["--lite"]).stem.split(".")[0] + ".lite.glb"] = Path(opt["--lite"]).read_bytes()
        poster = (Path(opt["--poster"]).suffix[1:], Path(opt["--poster"]).read_bytes()) if "--poster" in opt else None
        blob = card_egg(c, Path(ui).read_bytes(), rid, time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime()), models, poster,
                        extra=three_files() if three else None)
        out = REPO / "cards" / "eggs" / (card_id(c) + ".egg")
        out.parent.mkdir(exist_ok=True); out.write_bytes(blob)
        rapp, _ = _reference()
        ref = {"file": "eggs/" + out.name, "egg_hash": rapp.egg_address(rapp.read_egg(blob)[0]), "by": by, "license": lic}
        if "--size" in opt:
            ref["size_cm"] = opt["--size"]
        check_egg_ref(ref)
        print("wrote", out.relative_to(REPO), len(blob), "bytes. Put this in the card's face as \"egg\":")
        print(json.dumps(ref, indent=1))
    elif cmd == "like":                              # cards like this one: like <card name> [n]
        cat = {c["name"]: c for c in json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))["cards"]}
        items = {}
        for pk in ("holo", "first-edition"):
            for fp in sorted((REPO / "api" / "v1" / "faces" / pk).glob("*.json")):
                f = json.loads(fp.read_text(encoding="utf-8"))
                if f["card"] in cat:
                    items[f["card"]] = (cat[f["card"]], f)
        for c in cat.values():
            items.setdefault(c["name"], (c, None))
        q = argv[1] if len(argv) > 1 else ""
        if q not in items:
            print("no such card: " + q); return 1
        for d, name in like(items[q], list(items.values()), int(argv[2]) if len(argv) > 2 else 10):
            print("%6d  %s" % (d, name))
    elif cmd == "ascii":                             # a card as text, for a terminal: ascii <name, chant or seed> [face pack]
        cat = json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))["cards"]
        q = " ".join(argv[1:2]).strip()
        try:
            sd = str(seed_of(q.replace("-", " ")))
        except Exception:
            sd = q
        c = next((x for x in cat if q in (x["name"], x.get("title")) or x["seed"] == sd), None)
        if not c:
            print("no such card: " + q); return 1
        packs = [argv[2]] if len(argv) > 2 else ["first-edition", "holo"]
        f = None
        for pk in packs:
            fp = REPO / "api" / "v1" / "faces" / pk / (card_id(c) + ".json")
            if fp.exists():
                f = json.loads(fp.read_text(encoding="utf-8")); break
        print(ascii_card(c, f))
    elif cmd == "vectors":
        path = REPO / "tests" / "rar_card_vectors.json"
        path.write_text(json.dumps(vectors(), indent=1) + "\n")
        print(f"wrote {path.relative_to(REPO)}")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
