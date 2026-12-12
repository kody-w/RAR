# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/cards/press/card_press_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/card_press_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071 and say "make me a RAR card of ...".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/cards/press.html
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""CardPress: make your own RAR cards from your Brainstem.

It paints one sheet with the image model your Copilot account has, under RAR's seven-layer prompt (RAR's words, your
series, the genre and sub-genre, the card, the moment in UTC, the weather where you are), and stamps a numbered run
of cards out of it by RAR's fixed rules: centered cuts, rarity caught from the moment (an odd minute is full art),
set numbers, and a finished .card.html for each card that opens offline, can be shared through Messages or AirDrop,
and proves itself. Your cards say who made them; RAR's own cards stay official.

The rules are not copied here: this agent runs RAR's own card engine (cards/rar_card.py and the few files it reads),
fetched from RAR's site once and checked against fingerprints pinned below, so it does exactly what RAR's press does
and runs no code it wasn't written for. Stamping needs Pillow; 'setup' says how to add it, and adds it if asked.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/card_press_agent",
    "version": "1.0.0",
    "display_name": "CardPress",
    "description": "Make your own RAR cards: paints a sheet with your Copilot image model under RAR's seven-layer prompt and stamps a numbered run of offline .card.html cards from it, by RAR's own rules (centered cuts, moment rarity, set numbers).",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "MIT",
    "tags": ["cards", "images", "press", "rar", "creative"],
    "category": "creative",
    "genre": "graphics-design/general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "make", "title": "Night Ferry", "by": "Sam", "series": "a ferry carrying one glowing box across a night sea"}},
}

import base64, hashlib, importlib.util, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

SITE = os.environ.get("RAR_SITE", "https://kody-w.github.io/RAR/")   # RAR_SITE: a copy of the site, for testing
HOME = os.path.join(os.path.expanduser("~"), ".brainstem", "rar-press")
MODEL = "gpt-image-2.5-flare"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json", "Editor-Version": "vscode/1.95.0",
           "Editor-Plugin-Version": "copilot/1.0.0", "Copilot-Integration-Id": "vscode-chat",
           "User-Agent": "GitHubCopilotChat/0.22.2024"}

# RAR's card engine: every file it reads, with its SHA-256. `python cards/rar_card.py page` keeps these in step.
# ── engine pins ──
ENGINE = {
    "cards/rar_card.py": "55723de4341c69af62bbe624933d2a11e9567879c22724bdf3e724d565bc24c8",
    "cards/index.html": "04734b54f427f7ea0501187b7ffe1a0875c57ac2474f59547209614f6eba39c5",
    "cards/genres.json": "e0ebed147952ab3f56424b49c2264226feed129b8795917ae321caca815484e5",
    "cards/editions.json": "34d61285d754dc582d332572a7d4e63d31c928af594f5b9ad9bf8bc748c1c890",
    "cards/rars.json": "17bc025b326da7da2b19a90b742bb70dff6d23f28f119ee6f6c34a1b1605ecb4",
    "rapp_sdk.py": "32bfe2b27357269671c3f0856eeb7a860e65d6a74da36f4af8e7324681e62f47",
    "cards/vendor/rapp-1/rapp.py": "3c942991759fe2bc8b26ad3fe306040e0572e7847b7ba1e7e1035b15d350cd62",
    "cards/vendor/rapp-1/rapp_html.py": "5b96ccacad1929b2b20a72051c275bdf901b678777afc8049d79348c687bd654",
    "cards/vendor/rapp-1/protocols/rapp-html/1/orientation.txt": "96c79517deafb89c943ec3561288e7bf8c2a4aff32d0714fda522d40c67d5ab9",
    "cards/vendor/rapp-1/protocols/rapp-html/1/view.html": "52c50952e71f76935bb9141974e3b8ebf9000fce4c4f4fdb53aaeec257ec94ad",
}
# ── end engine pins ──


def _engine():
    """RAR's card engine, imported from files that match the pins: a local RAR checkout (RAR_HOME), else fetched once."""
    root = os.environ.get("RAR_HOME") or os.path.join(HOME, "engine", hashlib.sha256(json.dumps(ENGINE, sort_keys=True).encode()).hexdigest()[:12])
    for path, want in ENGINE.items():
        local = os.path.join(root, path)
        if os.path.exists(local) and hashlib.sha256(open(local, "rb").read()).hexdigest() == want:
            continue
        if os.environ.get("RAR_HOME"):
            raise RuntimeError(f"{path} in RAR_HOME isn't the file this agent was written for")
        with urllib.request.urlopen(SITE + path, timeout=30) as r:
            data = r.read()
        if hashlib.sha256(data).hexdigest() != want:
            raise RuntimeError(f"{SITE}{path} isn't the file this agent was written for: update the agent")
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local + ".part", "wb") as f:
            f.write(data)
        os.replace(local + ".part", local)
    name = "rar_card_engine_" + hashlib.sha256(root.encode()).hexdigest()[:8]
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(root, "cards", "rar_card.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _brainstem():
    """The running Brainstem (this agent is loaded inside it), or, from the command line, the one installed here."""
    for name in ("__main__", "brainstem"):
        m = sys.modules.get(name)
        if m is not None and hasattr(m, "get_copilot_token"):
            return m
    root = os.path.join(os.path.expanduser("~"), ".brainstem", "src", "rapp_brainstem")
    if os.path.exists(os.path.join(root, "brainstem.py")):
        sys.path.insert(0, root)
        import brainstem
        return brainstem
    raise RuntimeError("no Brainstem here: install one (step 1 above)")


def _paint(prompt, size):
    """One picture from the account's image model, through the Brainstem's own Copilot sign-in. -> PNG bytes."""
    import requests
    bs = _brainstem()
    for attempt in (1, 2):
        token, endpoint = bs.get_copilot_token()
        r = requests.post(endpoint.rstrip("/") + "/images/generations", headers=dict(HEADERS, Authorization="Bearer " + token),
                          json={"model": MODEL, "prompt": prompt, "size": size, "n": 1}, timeout=(10, 240))
        if r.status_code == 401 and attempt == 1 and hasattr(bs, "_invalidate_copilot_token"):
            bs._invalidate_copilot_token()
            continue
        if r.status_code != 200:
            raise RuntimeError(f"the image model said {r.status_code}: {r.text[:200]}")
        return base64.b64decode(r.json()["data"][0]["b64_json"])


def _agents_folder():
    """The Brainstem's agents folder: where its cards live, beside the agents they carry."""
    for name in ("__main__", "brainstem"):
        m = sys.modules.get(name)
        if m is not None and getattr(m, "AGENTS_PATH", None):
            return m.AGENTS_PATH
    return os.path.join(os.path.expanduser("~"), ".brainstem", "src", "rapp_brainstem", "agents")


def _pillow():
    try:
        import PIL  # noqa: F401
        return True
    except Exception:
        return False


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:40] or "card"


def genres():
    g = _engine().genres()
    return {k: {"title": v["title"], "sub": {s: x["title"] for s, x in v["sub"].items()}} for k, v in g["list"].items()}


def paint(title, what, series, genre="productivity/general", agent_path=None):
    """Paint a sheet under the seven layers. -> {sheet, layers_file, prompt, rarity}. The moment is now (UTC)."""
    rc = _engine()
    rc.genre_title(genre)   # refuses a genre that isn't real
    card_words = f"{title.strip()}. {what.strip()}"
    if agent_path:
        import ast
        doc = ast.get_docstring(ast.parse(open(os.path.expanduser(agent_path), encoding="utf-8").read())) or ""
        para = " ".join(doc.split("\n\n")[0].split())
        if para:
            card_words += " " + para[:300]
    layers = rc.prompt_layers(series or "(none)", genre, card_words[:700], weather=rc.weather_here())
    png = _paint(rc.compose_prompt(layers), rc.STAMP["ask"])
    os.makedirs(os.path.join(HOME, "sheets"), exist_ok=True)
    base = os.path.join(HOME, "sheets", _slug(title) + "-" + layers["moment"].replace(":", ""))
    open(base + ".png", "wb").write(png)
    json.dump({"model": MODEL, "layers": layers}, open(base + ".layers.json", "w"), indent=1)
    return {"sheet": base + ".png", "layers_file": base + ".layers.json", "prompt": rc.compose_prompt(layers),
            "rarity": rc.time_rarity(layers["moment"], layers["weather"])}


def stamp(sheet, title, by, what="", run=6, genre="productivity/general", agent_path=None, out=None):
    """Stamp a run of cards from a sheet (its .layers.json beside it, if the press painted it). -> the card files."""
    if not _pillow():
        raise RuntimeError("stamping needs Pillow: run action 'setup' with install=true, or "
                           + sys.executable + " -m pip install pillow")
    rc = _engine()
    sheet = os.path.expanduser(sheet)
    lf = re.sub(r"\.[A-Za-z]+$", "", sheet) + ".layers.json"
    painted = json.load(open(lf)) if os.path.exists(lf) else None
    agent = open(os.path.expanduser(agent_path), "rb").read() if agent_path else None
    out = os.path.expanduser(out or _agents_folder())   # cards live in the agents folder (CONSTITUTION, Art. XVI)
    os.makedirs(out, exist_ok=True)
    made = []
    for fname, html, card in rc.press_run(open(sheet, "rb").read(), title, by, what, run, genre, painted, agent,
                                          os.path.basename(agent_path) if agent_path else None):
        path = os.path.join(out, fname)
        open(path, "wb").write(html)
        made.append({"file": path, "chant": card["chant"], "stamp": card["stamp"]["n"] + " of " + card["stamp"]["of"]})
    r = rc.time_rarity(painted["layers"]["moment"], painted["layers"]["weather"]) if painted else None
    return {"cards": made, "folder": out, "rarity": r,
            "note": "Kept in the Brainstem's agents folder with its other cards. Each file opens offline in any browser; "
                    "share it through Messages, AirDrop or email. "
                    "Not an official RAR card: it says who made it."}


# ── The collector's AI (CARDS.md §0.2, §8.11, §12, §13): decks, posts, wants, trades, card shows, battles, places, dreams.
WORDS_MODEL = "claude-opus-5.5"
DECK_PAGE = "https://kody-w.github.io/RAR/cards/deck.html"   # claim and share links are always the public page
POI = "https://raw.githubusercontent.com/kody-w/rappterbook/main/state/poke_pins.json"   # the warmap's places, read as a snapshot


def _rappid():
    """You, as one eternal rapp/1 identity (SPEC §6.2). The key is the P-256 key rapp-commons keeps in
    ~/.rapp-commons/identity.json; its rapp/1 rappid is minted from that key once, written to rappid.json beside it,
    and reused as stored from then on (never minted again). identity.pq.json holds the ML-DSA-65 half that makes
    your signatures quantum-safe (CARDS.md §8.12). Each file is made once, 0600, only when first needed.
    -> (holder, rappid)."""
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ec, mldsa
    rc = _engine()
    d = os.path.join(os.path.expanduser("~"), ".rapp-commons")
    os.makedirs(d, exist_ok=True)
    b64u = lambda b: base64.urlsafe_b64encode(b).decode().rstrip("=")
    def make(path, obj):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            json.dump(obj, f, indent=1)
    path = os.path.join(d, "identity.json")
    if os.path.exists(path):
        ecd = serialization.load_pem_private_key(json.load(open(path))["priv_pem"].encode(), password=None)
    else:   # the same file rapp-commons makes, in its own format
        ecd = ec.generate_private_key(ec.SECP256R1())
        raw = ecd.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
        make(path, {"priv_pem": ecd.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode(),
                    "pub_b64": b64u(raw), "rappid": "rappid:v3:" + b64u(hashlib.sha256(raw).digest())})
    pqp = os.path.join(d, "identity.pq.json")
    if os.path.exists(pqp):
        pq = mldsa.MLDSA65PrivateKey.from_seed_bytes(base64.urlsafe_b64decode(json.load(open(pqp))["mldsa65_seed"] + "=="))
    else:
        seed = os.urandom(32)
        pq = mldsa.MLDSA65PrivateKey.from_seed_bytes(seed)
        make(pqp, {"mldsa65_seed": b64u(seed), "note": "The ML-DSA-65 half of your rappid's signatures (quantum-safe). Never share."})
    rj = os.path.join(d, "rappid.json")
    stored = json.load(open(rj))["rappid"] if os.path.exists(rj) else None
    me = rc.holder(ecd, pq, rappid=stored, owner=os.environ.get("RAPP_OWNER", rc.HOLDER_OWNER), slug="holder")
    if not stored:
        make(rj, {"rappid": me["rappid"], "spki_der_b64": base64.b64encode(rc._spki(ecd.public_key())).decode(),
                  "minted": "once, from identity.json's key (rapp/1 §6.2); reuse it, never mint again"})
    return me, me["rappid"]


def _words(prompt, max_tokens=500):
    """A few words from the words model, through the Brainstem's own sign-in."""
    import requests
    bs = _brainstem()
    token, endpoint = bs.get_copilot_token()
    r = requests.post(endpoint.rstrip("/") + "/chat/completions", headers=dict(HEADERS, Authorization="Bearer " + token),
                      json={"model": WORDS_MODEL, "messages": [{"role": "user", "content": prompt}], "max_tokens": max(max_tokens, 1200)}, timeout=(10, 180))   # it thinks first
    if r.status_code != 200:
        raise RuntimeError(f"the words model said {r.status_code}: {r.text[:200]}")
    ch = r.json().get("choices") or []
    if not ch or not (ch[0].get("message") or {}).get("content"):
        raise RuntimeError("the words model gave no answer")
    return ch[0]["message"]["content"].strip()


def _dir(*p):
    d = os.path.join(HOME, *p)
    os.makedirs(d, exist_ok=True)
    return d


def _deck_link(d):
    return DECK_PAGE + "#d=" + base64.urlsafe_b64encode(json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()).decode().rstrip("=")


def _read_deck(src):
    """A deck from a file (deck.json, or any page carrying rar-deck) or a deck.html#d= link."""
    rc = _engine()
    src = str(src).strip()
    if "#d=" in src:
        t = urllib.parse.unquote(src.split("#d=", 1)[1].split("&", 1)[0])
        return rc.check_deck(json.loads(base64.urlsafe_b64decode(t + "=" * (-len(t) % 4))))
    text = open(os.path.expanduser(src), encoding="utf-8").read()
    return rc.deck_in_page(text) if "rar-deck" in text and src.endswith(".html") else rc.check_deck(json.loads(text))


def my_deck(title=None, by=None, place=None):
    rc, path = _engine(), os.path.join(_dir("decks"), "mine.json")
    if os.path.exists(path) and not title:
        return rc.check_deck(json.load(open(path)))
    if not (title and by and place):
        raise KeyError("title, by and place (a town or region, never an address)")
    d = rc.new_deck(title, by, place, DECK_PAGE + "#c=")
    json.dump(d, open(path, "w"), indent=1, ensure_ascii=False)
    return d


def post_card(line, title=None, story=None):
    d = _engine().post(my_deck(), line, title, story)
    json.dump(d, open(os.path.join(_dir("decks"), "mine.json"), "w"), indent=1, ensure_ascii=False)
    return {"card": d["cards"][-1], "share": _deck_link(d), "note": "Send the share link in Messages or AirDrop: the deck rides inside it."}


def wants(add=None, remove=None):
    path = os.path.join(HOME, "want.json")
    w = json.load(open(path)) if os.path.exists(path) else []
    if add and add not in w:
        w.append(add)
    if remove in w:
        w.remove(remove)
    _dir(); json.dump(w, open(path, "w"), indent=1)
    return w


def open_deck(src):
    """Keep someone's deck (following them), and say which of its cards are on the want list."""
    d = _read_deck(src)
    json.dump(d, open(os.path.join(_dir("decks"), d["id"] + ".json"), "w"), indent=1, ensure_ascii=False)
    hits = [c["title"] for c in d["cards"] for w in wants() if w.lower() in (c["title"] + " " + c["line"]).lower()]
    return {"deck": d["title"], "by": d["by"], "cards": len(d["cards"]),
            "wanted": hits, "say": (f"{d['by']} has {', '.join(hits[:3])}, which you want." if hits else "")}


def _value(rc, src):
    """What a card is worth on the honest factors: a deck card's tier and points; a card file's rarity, grade and parallel."""
    if isinstance(src, dict):
        return {"what": src["title"], "score": int(src["points"]) + 10 * src.get("_tier", 0), "why": f'{src["tier"]}, {src["points"]} pts'}
    got = rc.read_cartridge(open(os.path.expanduser(src), "rb").read())
    c, face = got["card"], json.loads(got["face"]) if got["face"] else {}
    score, why = 10, []
    a = rc.appraise(c["seed"]); score += 3 * a["grade"]; why.append(f'grade {a["grade"]} {a["label"]}')
    lay = (face.get("painted") or {}).get("layers")
    if lay:
        r = rc.time_rarity(lay["moment"], lay["weather"]); score += {"COMMON": 0, "UNCOMMON": 15, "RARE": 45, "MYTHIC": 150}[r["tier"]]; why.append(r["tier"].lower())
        par = rc.parallel_of(lay["moment"])
        if par:
            score += {"SILVER": 20, "GOLD": 60, "BLACK": 200}[par]; why.append(par.lower() + " parallel")
    if face.get("edition"):
        score += 40; why.append("1st Edition")
    _, me = _rappid()
    if rc.shiny(c["seed"], me):
        why.append("shiny for you (only for you: it changes hands with the owner)")
    return {"what": c["title"], "score": score, "why": ", ".join(why)}


def advise(give, get):
    """Is a trade fair? Each side's cards on the same honest factors, and a plain answer."""
    rc = _engine()
    g, t = [_value(rc, x) for x in give], [_value(rc, x) for x in get]
    a, b = sum(x["score"] for x in g), sum(x["score"] for x in t)
    verdict = "about even" if max(a, b) <= 1.25 * max(1, min(a, b)) else ("you'd give more than you get" if a > b else "you'd get more than you give: check they know")
    return {"give": g, "get": t, "verdict": verdict}


def card_show(have, want_list=None, trade=None, by="me", place="the card show"):
    """Card-show mode: one deck (one link, one QR) of what you have, want and would trade."""
    rc = _engine()
    d = {"deck": rc.DECK, "id": "show", "title": f"{by} at {place}", "by": by, "place": place, "claim": DECK_PAGE + "#c=",
         "series": {"have": "Have", "want": "Want", "trade": "Would trade"}, "tiers": ["common"], "ranks": [["0", "Collector"]], "back": [], "cards": []}
    for series, items in (("have", have), ("want", want_list or wants()), ("trade", trade or [])):
        for i, x in enumerate(items):
            d["cards"].append({"id": f"{series}-{i + 1}", "title": str(x)[:60], "line": str(x)[:280], "tier": "common", "points": "0", "series": series})
    rc.check_deck(d)
    return {"link": _deck_link(d), "note": "Show this link's QR at the table. Nothing is sent anywhere: the list rides in the link."}


def _add(rc, path, kind, body):
    priv, _ = _rappid()
    data = open(os.path.expanduser(path), "rb").read()
    seed = rc.read_cartridge(data)["card"]["seed"]
    p = rc.sign_proof(priv, seed, kind, body)
    page = open(os.path.join(os.path.dirname(rc.__file__), "index.html"), encoding="utf-8").read()
    open(os.path.expanduser(path), "wb").write(rc.add_proofs(data, page, [p]))
    return p


def sign_auto(path, by):
    rc = _engine()
    return {"proof": _add(rc, path, "auto", {"by": by})["kind"], "file": path}


def visit(place, path=None):
    """Your AI visits a warmap place (no person goes anywhere). With a card file, it carries a 'visited' proof."""
    import requests
    snap = os.path.join(_dir(), "poke_pins.json")
    try:
        r = requests.get(POI, timeout=20); r.raise_for_status(); open(snap, "wb").write(r.content)
    except Exception:
        if not os.path.exists(snap):
            raise RuntimeError("couldn't read the warmap, and there's no copy yet")
    pins = [p for p in json.load(open(snap))["pins"] if p.get("status") == "active"]
    hit = next((p for p in pins if place.lower() in p["name"].lower() or place.lower() == p["id"]), None)
    if not hit:
        return {"places": sorted(p["name"] for p in pins)[:60]}
    out = {"place": hit["name"], "world": hit["world"], "about": hit.get("description", ""), "channel": hit.get("channel", "")}
    if path:
        rc = _engine()
        _add(rc, path, "visited", {"world": hit["world"], "poi": hit["name"], "at": rc.moment()})
        out["file"] = path
    return out


def battle(a, b, task, judge=True):
    """Two cards take the same task. A judge grades twice, order swapped; disagreement is a draw (Regression Judge)."""
    rc = _engine()
    cards = [rc.read_cartridge(open(os.path.expanduser(x), "rb").read()) for x in (a, b)]
    answers = []
    for got in cards:   # each card answers in the voice of what it carries; no carried code is run
        c = got["card"]
        answers.append(_words(f"You are {c['title']}: {c.get('what') or c.get('description', '')}. Do this task as well as you can, briefly:\n{task}", 600))
    if not judge:
        return {"answers": answers}
    def grade(x, y):
        v = _words("Two answers to one task. Reply with exactly FIRST or SECOND for the better one.\nTask: " + task +
                   "\n\nFIRST:\n" + x + "\n\nSECOND:\n" + y, 400).upper()
        return "FIRST" if "FIRST" in v else "SECOND"
    g1, g2 = grade(answers[0], answers[1]), grade(answers[1], answers[0])
    won = "a" if (g1, g2) == ("FIRST", "SECOND") else "b" if (g1, g2) == ("SECOND", "FIRST") else "draw"
    at = rc.moment()
    for i, path in enumerate((a, b)):
        res = "draw" if won == "draw" else ("yes" if won == "ab"[i] else "no")
        _add(rc, path, "battle", {"task": task[:300], "against": cards[1 - i]["card"]["title"][:300], "won": res, "judge": "graded twice, order swapped", "at": at})
    return {"winner": {"a": cards[0]["card"]["title"], "b": cards[1]["card"]["title"], "draw": "a draw: the judge disagreed with itself"}[won],
            "answers": answers}


def dream():
    """A short story weaving the person's cards together. Only they get it."""
    titles = []
    for f in sorted(os.listdir(_dir("decks"))):
        try:
            titles += [c["title"] for c in json.load(open(os.path.join(HOME, "decks", f)))["cards"]][-5:]
        except Exception:
            pass
    if not titles:
        return "No cards to dream about yet."
    return _words("Write a 120-word dream, gentle and strange, in which these cards meet: " + "; ".join(titles[:12]), 300)


def make_pack_file(title, ids=None, to="anyone"):
    """Seal a pack of cards from the person's deck. The key stays here until the holder asks to rip."""
    rc, (priv, _) = _engine(), _rappid()
    d = my_deck()
    cards = [c for c in d["cards"] if not ids or c["id"] in ids]
    pk, key = rc.make_pack(priv, title, cards, to)
    path = os.path.join(_dir("packs"), pk["id"] + ".pack.json")
    json.dump(pk, open(path, "w"), indent=1, ensure_ascii=False)
    fd = os.open(os.path.join(_dir("keys"), pk["id"] + ".key"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(key)
    return {"pack": path, "cards": len(cards), "status": "sealed", "note": "Send the .pack.json in Messages or AirDrop. Its key stays here."}


def rip_pack(path, receipt=None):
    """Rip a pack: with its receipt, open it and check it; without one, make the signed request to send to its sender."""
    rc = _engine()
    pk = json.load(open(os.path.expanduser(path)))
    if receipt:
        r = json.load(open(os.path.expanduser(receipt))) if os.path.exists(os.path.expanduser(receipt)) else json.loads(receipt)
        cards = rc.rip(pk, r)
        return {"status": "ripped", "cards": cards, "note": "What's inside matches what was sealed."}
    priv, _ = _rappid()
    req = rc.rip_request(priv, pk)
    out = os.path.join(_dir("packs"), pk["id"] + ".rip-request.json")
    json.dump(req, open(out, "w"), indent=1)
    return {"status": "sealed", "request": out, "note": "Send this request to the pack's sender; their AI answers with the receipt that opens it."}


def release_key(request):
    """Answer a rip request for a pack this person sealed: the signed receipt (with the key) to send back."""
    rc, (priv, _) = _engine(), _rappid()
    req = json.load(open(os.path.expanduser(request)))
    pk = json.load(open(os.path.join(_dir("packs"), req["pack"] + ".pack.json")))
    key = open(os.path.join(_dir("keys"), req["pack"] + ".key")).read().strip()
    receipt = rc.release(priv, pk, req, key)
    out = os.path.join(_dir("packs"), req["pack"] + ".receipt.json")
    json.dump(receipt, open(out, "w"), indent=1)
    return {"receipt": out, "ripped_by": receipt["ripped_by"], "note": "Send the receipt back. The pack now counts as ripped, by them, now."}


class CardPressAgent(BasicAgent):
    def __init__(self):
        self.name = "CardPress"
        self.metadata = {
            "name": self.name,
            "description": ("Make the person's own RAR trading cards. 'make' paints a sheet with their image model and stamps "
                            "a run of cards from it (needs title, by, series); 'paint' and 'stamp' do one step each; "
                            "'genres' lists the genres; 'setup' checks Pillow and installs it only when install is true. "
                            "Cards are kept in the Brainstem's agents folder; tell the person, and that each opens offline and can be shared. "
                            "Collecting: 'deck' makes or shows the person's own deck (title, by, place: a town, never an address); 'post' adds a "
                            "card (line, optional story) and returns a link to send; 'open' keeps someone's deck (src: file or link) and names wanted cards; "
                            "'want' adds/removes/lists wants; 'advise' checks a trade (give, get: card files) and says plainly if it's lopsided; "
                            "'show' makes a card-show link (have, want, trade); 'sign' adds the maker's AUTO to a card file; 'visit' sends the AI "
                            "to a warmap place (place, optional card file); 'battle' runs two card files on one task, judged twice; 'dream' tells a short dream of their cards. "
                            "Packs: 'pack' seals cards from their deck (the key stays here); 'rip' (file: a .pack.json) makes the signed rip "
                            "request, or with receipt opens it and checks it; 'release' (request) answers someone's rip request with the receipt."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["make", "paint", "stamp", "genres", "setup", "deck", "post", "open", "want",
                                                      "advise", "show", "sign", "visit", "battle", "dream", "pack", "rip", "release"]},
                "ids": {"type": "array", "items": {"type": "string"}, "description": "for pack: which of the person's cards (default all)"},
                "to": {"type": "string", "description": "for pack: the recipient's rappid, or 'anyone'"},
                "receipt": {"type": "string", "description": "for rip: the receipt file the sender sent back"},
                "request": {"type": "string", "description": "for release: the rip request file someone sent"},
                "line": {"type": "string", "description": "for post: what happened, up to 280 characters"},
                "story": {"type": "string", "description": "for post: more, if there is more"},
                "place": {"type": "string", "description": "deck: where the person is (a town or region); visit: a warmap place's name"},
                "src": {"type": "string", "description": "for open: a deck file, a card page, or a deck link"},
                "add": {"type": "string", "description": "for want: something to add"}, "remove": {"type": "string", "description": "for want: something to remove"},
                "give": {"type": "array", "items": {"type": "string"}, "description": "for advise: card files the person would give"},
                "get": {"type": "array", "items": {"type": "string"}, "description": "for advise: card files they'd get"},
                "have": {"type": "array", "items": {"type": "string"}}, "trade": {"type": "array", "items": {"type": "string"}},
                "file": {"type": "string", "description": "a card file (.card.html) for sign or visit"},
                "a": {"type": "string", "description": "for battle: the first card file"}, "b": {"type": "string", "description": "for battle: the second card file"},
                "task": {"type": "string", "description": "for battle: the task both cards take on"},
                "title": {"type": "string", "description": "the card's name"},
                "what": {"type": "string", "description": "what it is, in one line"},
                "by": {"type": "string", "description": "who made it (the person's name)"},
                "series": {"type": "string", "description": "what this run is about: the picture to paint"},
                "genre": {"type": "string", "description": "genre/sub-genre from 'genres', e.g. lifestyle/home"},
                "run": {"type": "integer", "description": "cards in the run, 1 to 12 (default 6)"},
                "sheet": {"type": "string", "description": "for stamp: a sheet painted earlier, or any picture"},
                "agent_path": {"type": "string", "description": "optional: an agent .py for the cards to carry"},
                "install": {"type": "boolean", "description": "for setup: install Pillow into this Brainstem's Python"}},
                "required": ["action"]},
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **k):
        a = k.get("action", "make")
        try:
            if a == "genres":
                return json.dumps(genres())
            if a == "setup":
                if _pillow():
                    return "Ready: Pillow is installed, so this Brainstem can stamp cards."
                if not k.get("install"):
                    return ("Stamping needs Pillow, which this Brainstem's Python doesn't have. Ask the person, then run "
                            "setup with install=true (it runs: " + sys.executable + " -m pip install pillow).")
                r = subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "pillow"], capture_output=True, text=True, timeout=600)
                return "Pillow installed: ready to stamp." if r.returncode == 0 else "Couldn't install Pillow: " + r.stderr[-300:]
            if a == "deck":
                return json.dumps(my_deck(k.get("title"), k.get("by"), k.get("place")), ensure_ascii=False)
            if a == "post":
                return json.dumps(post_card(k["line"], k.get("title"), k.get("story")), ensure_ascii=False)
            if a == "open":
                return json.dumps(open_deck(k["src"]), ensure_ascii=False)
            if a == "want":
                return json.dumps(wants(k.get("add"), k.get("remove")))
            if a == "advise":
                return json.dumps(advise(k["give"], k["get"]), ensure_ascii=False)
            if a == "show":
                return json.dumps(card_show(k.get("have") or [], k.get("want_list"), k.get("trade"), k.get("by", "me"), k.get("place", "the card show")))
            if a == "sign":
                return json.dumps(sign_auto(k["file"], k["by"]))
            if a == "visit":
                return json.dumps(visit(k["place"], k.get("file")), ensure_ascii=False)
            if a == "battle":
                return json.dumps(battle(k["a"], k["b"], k["task"]), ensure_ascii=False)
            if a == "dream":
                return dream()
            if a == "pack":
                return json.dumps(make_pack_file(k.get("title") or "A pack", k.get("ids"), k.get("to") or "anyone"))
            if a == "rip":
                return json.dumps(rip_pack(k["file"], k.get("receipt")), ensure_ascii=False)
            if a == "release":
                return json.dumps(release_key(k["request"]))
            g = k.get("genre") or "productivity/general"
            if a == "paint":
                return json.dumps(paint(k["title"], k.get("what", ""), k.get("series", ""), g, k.get("agent_path")))
            if a == "stamp":
                return json.dumps(stamp(k["sheet"], k["title"], k["by"], k.get("what", ""), k.get("run", 6), g, k.get("agent_path")))
            if a == "make":
                if not _pillow():
                    return self.perform(action="setup")
                p = paint(k["title"], k.get("what", ""), k.get("series", ""), g, k.get("agent_path"))
                return json.dumps(dict(stamp(p["sheet"], k["title"], k["by"], k.get("what", ""), k.get("run", 6), g, k.get("agent_path")),
                                       prompt=p["prompt"]))
            return f"unknown action {a}"
        except KeyError as e:
            return f"CardPress needs {e.args[0]} for {a}"
        except Exception as e:
            return f"CardPress could not {a}: {e}"


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Make your own RAR cards.")
    ap.add_argument("action", choices=["make", "paint", "stamp", "genres", "setup", "deck", "post", "open", "want", "advise", "show",
                                       "sign", "visit", "battle", "dream", "pack", "rip", "release"])
    for f in ("title", "what", "by", "series", "genre", "sheet", "agent_path", "line", "story", "place", "src", "add", "remove", "file", "a", "b", "task",
              "to", "receipt", "request"):
        ap.add_argument("--" + f.replace("_", "-"), dest=f)
    ap.add_argument("--run", type=int, default=6)
    ap.add_argument("--install", action="store_true")
    for f in ("give", "get", "have", "trade"):
        ap.add_argument("--" + f, nargs="*")
    print(CardPressAgent().perform(**{k: v for k, v in vars(ap.parse_args()).items() if v is not None}))
