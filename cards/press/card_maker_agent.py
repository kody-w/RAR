# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/cards/press/card_maker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/card_maker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071 and say "make me a RAR card for my agent ...".
# Can't run commands (a web chat AI)? Give your person these steps.
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""CardMaker: make a brand-new modern RAR card as one .card.html file you can share.

Give it a title, one line about the card and who made it, and optionally an agent.py for the card to carry. It writes a
single .card.html that opens offline in any browser and proves itself: the store's hologram art on the front (drawn
from the card's name, no image model, nothing painted), the store's card back with a QR code, the chant, the text card
and every file the card carries, readable as plain text. Share that one file through Messages, AirDrop or email.

It also keeps work: `keep` presses a whole deck (findings, screens, a piece of code, what is left to do) from a deck.json,
one card for each thing, and one more card that carries all the others. That one file is the deck. `check` proves it and
every card in it; `unpack` gives the cards and their files back, byte for byte (CARDS.md, "A deck that keeps work").

No image model, no Pillow, no network once the engine is here. The rules are not copied: this agent runs RAR's own
card engine (cards/rar_card.py and the few files it reads), from a local RAR checkout (RAR_HOME) or fetched once from
RAR's site, and only if every file matches the fingerprints pinned below. Your cards say who made them; RAR's own cards
stay official.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/card_maker_agent",
    "version": "1.2.0",
    "display_name": "CardMaker",
    "description": "Make a brand-new modern RAR card as one offline .card.html (store hologram art, store card back, chant, the agent.py it carries) to share as a single file, or keep a whole deck of work as one card.",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "MIT",
    "tags": ["cards", "rar", "share", "creative"],
    "category": "creative",
    "genre": "graphics-design/general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "make", "title": "Night Ferry", "what": "Carries one glowing box across a night sea.", "by": "Sam"}},
}

import ast, base64, hashlib, importlib.util, json, os, re, sys, urllib.request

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

# RAR's card engine: every file it reads, with its SHA-256. `python cards/rar_card.py page` keeps these in step.
# ── engine pins ──
ENGINE = {
    "cards/rar_card.py": "f347c17ba19e061e0cf2d6b310038825194153d313b21a9d9f486d0e33cd3520",
    "cards/index.html": "f74d3080dff17cb53c8cf4be34713ad391886f34b4bde9861b02803773fce419",
    "cards/genres.json": "e0ebed147952ab3f56424b49c2264226feed129b8795917ae321caca815484e5",
    "cards/editions.json": "34d61285d754dc582d332572a7d4e63d31c928af594f5b9ad9bf8bc748c1c890",
    "cards/rars.json": "17bc025b326da7da2b19a90b742bb70dff6d23f28f119ee6f6c34a1b1605ecb4",
    "rapp_sdk.py": "89144dfb541fc3d3558fb75908cacad96ac272c8da5e132865308b39dfea8901",
    "cards/vendor/rapp-1/rapp.py": "3c942991759fe2bc8b26ad3fe306040e0572e7847b7ba1e7e1035b15d350cd62",
    "cards/vendor/rapp-1/rapp_html.py": "5b96ccacad1929b2b20a72051c275bdf901b678777afc8049d79348c687bd654",
    "cards/vendor/rapp-1/protocols/rapp-html/1/orientation.txt": "96c79517deafb89c943ec3561288e7bf8c2a4aff32d0714fda522d40c67d5ab9",
    "cards/vendor/rapp-1/protocols/rapp-html/1/view.html": "52c50952e71f76935bb9141974e3b8ebf9000fce4c4f4fdb53aaeec257ec94ad",
}
# ── end engine pins ──


def _engine():
    """RAR's card engine, imported from files that match the pins: a local RAR checkout (RAR_HOME), else fetched once.
    (The same loader as CardPress.)"""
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


def _agents_folder():
    """Cards live in the Brainstem's agents folder, with its other cards (CONSTITUTION, Art. XVI)."""
    for p in (os.environ.get("AGENTS_PATH"), os.path.join(os.path.expanduser("~"), ".brainstem", "src", "rapp_brainstem", "agents")):
        if p and os.path.isdir(p):
            return p
    return os.path.join(os.path.expanduser("~"), "Downloads")


def _manifest(path):
    """The carried agent's own __manifest__ (read, never run)."""
    try:
        for node in ast.parse(open(path, encoding="utf-8").read()).body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "__manifest__" for t in node.targets):
                return ast.literal_eval(node.value)
    except Exception:
        pass
    return {}


PRIVATE = "PRIVATE"            # this badge on a card: press_gist refuses it
_MARK = re.compile(rb"=== ([^\n|]+) \| (\d+) bytes ===")
_SECRET = re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}|\bgithub_pat_[A-Za-z0-9_]{60}"
                     rb"|\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{32}|\bAKIA[0-9A-Z]{16}\b|\bxox[abprs]-[A-Za-z0-9-]{20}")


def _carry(files):
    """What a card carries for `files` ({name: bytes}). Agents (*_agent.py) and .md ride as they are: a card shows those as
    text. Other text goes into CODE.md, each file announced with its length, so that an AI reads it on the card, nothing
    of it is hotloaded, and `_carried` gives it back to the byte. Card files, pictures and other bytes ride as they are."""
    out, code = {}, []
    for name in sorted(files):
        data = files[name]
        if not re.fullmatch(r"[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*", name) or ".." in name or name in ("CODE.md", "face.json"):
            raise ValueError(f"a card can't carry a file named {name!r}")
        if _SECRET.search(data):
            raise ValueError(f"{name} holds something that looks like a key or a token: a card is made to be handed on")
        try:
            text = not name.endswith(("_agent.py", ".md", ".card.html")) and b"\0" not in data and data.decode("utf-8") is not None
        except UnicodeDecodeError:
            text = False
        if text:
            code.append(b"=== %s | %d bytes ===\n%s\n" % (name.encode(), len(data), data))
        else:
            out[name] = data
    if code:
        out["CODE.md"] = b"".join(code)
    return out


def _carried(files):
    """The files that went into `_carry`, from a card that was read."""
    out = {n: b for n, b in files.items() if n not in ("CODE.md", "face.json")}
    data, at = files.get("CODE.md", b""), 0
    while at < len(data):
        end = data.find(b"\n", at)
        m = _MARK.fullmatch(data[at:end]) if end > 0 else None
        size = int(m[2]) if m else -1
        if not m or data[end + 1 + size:end + 2 + size] != b"\n":
            raise ValueError("its CODE.md isn't whole")
        out[m[1].decode()] = data[end + 1:end + 1 + size]
        at = end + 2 + size
    return out


def _picture(path):
    """A picture as a face's art: PNG, JPEG or WebP, small enough for a card (about 150 KB)."""
    data = open(os.path.expanduser(path), "rb").read()
    kind = "png" if data[:8] == b"\x89PNG\r\n\x1a\n" else "jpeg" if data[:3] == b"\xff\xd8\xff" else "webp" if data[8:12] == b"WEBP" else ""
    if not kind:
        raise ValueError(f"{path} isn't a PNG, JPEG or WebP")
    return {kind: base64.b64encode(data).decode()}


def make(title, what, by, agent_path=None, abilities=None, flavor="", subtitle="", type_line="", out=None, category="", tags=None,
         files=None, picture=None, private=False, made=None):
    """One new made card -> {file, chant, title}. abilities: up to 4 {keyword, text}; without them the line about the
    card is its text. agent_path: an agent.py (or any file) the card carries, shown as text and offered from the card.
    files: more files it carries, a list of paths or {name on the card: path or bytes}. picture: its art, and
    shown with its text. private: it says
    so, and press_gist refuses it. made: its date (YYYY-MM-DD), so that the same card gets the same words again."""
    given = files
    rc = _engine()
    title, what, by = str(title or "").strip(), str(what or "").strip(), str(by or "").strip()
    if not title or not by:
        raise ValueError("a card needs a title and who made it")
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48].strip("-") or "card"
    text = [dict({"keyword": str(a.get("keyword", ""))[:24], "text": str(a.get("text", ""))[:240]},
                 **({"cost": str(a["cost"])[:12]} if a.get("cost") not in (None, "") else {}))
            for a in (abilities or []) if isinstance(a, dict)][:4]
    man = _manifest(os.path.expanduser(agent_path)) if agent_path else {}
    if picture:
        art = _picture(picture)
    category = category or man.get("category") or ""
    tags = tags if tags is not None else man.get("tags") or []
    front = {"badges": [PRIVATE] if private else ["MADE"], "type_line": (type_line or "Creature — Agent")[:80],
             "text": text or [{"keyword": "", "text": what[:240]}]}
    if flavor:
        front["flavor"] = str(flavor)[:rc.TEXT_MAX.get("flavor", 160)]
    if subtitle:
        front["subtitle"] = str(subtitle)[:rc.TEXT_MAX.get("subtitle", 80)]
    face = {"face": rc.FACE, "pack": "made", "card": name, "title": "Made", "artist": by[:80], "license": "the maker's",
            "palette": {"ink": "#efe6cf", "paper": "#1b1813", "accent": "#e3c15a", "frame": "#b8975a"},
            "frame": "gilt", "foil": "none", "front": front}   # no art: the engine draws the store's hologram from the name
    if isinstance(category, str) and re.fullmatch(r"[a-z0-9_-]{1,40}", category):   # the store's colours for this kind of agent
        face["category"] = category
    tags = [str(t)[:40] for t in (tags or []) if str(t).strip()][:16]
    if tags:
        face["tags"] = tags
    if picture:
        face["front"]["art"] = art
    rc.check_face(face)
    face_bytes = rc.canonical_json(face).encode("utf-8")
    files = {"face.json": face_bytes}
    if agent_path:
        p = os.path.expanduser(agent_path)
        files[re.sub(r"[^A-Za-z0-9._-]+", "_", os.path.basename(p))] = open(p, "rb").read()
    if given:
        given = {os.path.basename(p): p for p in given} if isinstance(given, (list, tuple)) else dict(given)
        more = _carry({n: v if isinstance(v, bytes) else open(os.path.expanduser(v), "rb").read() for n, v in given.items()})
        if set(more) & set(files):
            raise ValueError("two of its files have the same name")
        files.update(more)
    if picture and base64.b64decode(next(iter(art.values()))) not in files.values():   # shown as it is, whatever the reader's art setting
        files["picture." + {"jpeg": "jpg"}.get(next(iter(art)), next(iter(art)))] = base64.b64decode(next(iter(art.values())))
    card = rc.mint(title, what, by, files, made)
    page = (rc.HERE / "index.html").read_text(encoding="utf-8")
    html = rc.cartridge(page, card, files, face_bytes)
    out = os.path.expanduser(out or _agents_folder())
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, name + ".card.html")
    with open(path, "wb") as f:
        f.write(html)
    return {"file": path, "title": card["title"], "chant": card["chant"],
            "note": "One file: it opens offline in any browser and proves itself. Share it through Messages, AirDrop or "
                    "email. Not an official RAR card: it says who made it."}


def _read_card(rc, data):
    """One card file, proven by the engine: (record, files, face)."""
    got = rc.read_cartridge(data)
    return got["card"], got["files"], json.loads(got["face"]) if got["face"] else {}


def keep(deck, out=None):
    """Press a deck that keeps work. `deck` is a deck.json (paths in it start from its folder):
    {title, what, by, made, private?, picture?, flavor?, notes?, cards: [{title, what, text: [{keyword, text}], picture?,
    flavor?, files?: {name: path} or [path], notes?: path of a .md}]}. Writes one .card.html for each card, and
    <deck>.card.html, which carries all of them and a list (DECK.md) -> {file, cards, bytes}."""
    rc = _engine()
    path = os.path.expanduser(str(deck or ""))
    root = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if not isinstance(d.get("cards"), list) or not d["cards"] or not all(str(d.get(k) or "").strip() for k in ("title", "what", "by")):
        raise ValueError("a deck has a title, a line about it (what), who made it (by) and at least one card")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(d.get("made") or "")):
        raise ValueError("a deck has the day it was made (made, YYYY-MM-DD)")
    at = lambda p: os.path.join(root, os.path.expanduser(p))
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:48].strip("-") or "card"
    names = [slug(str(c.get("title") or "")) for c in d["cards"]]
    if len(set(names)) != len(names) or slug(d["title"]) in names:
        raise ValueError("two of its cards have the same title")
    out = os.path.expanduser(out or os.path.join(root, "cards"))
    private, rows, inside = bool(d.get("private", True)), [], {}   # private unless the deck says otherwise
    common = {"by": d["by"], "private": private, "made": d["made"], "out": out, "subtitle": d["title"]}

    def files_of(c):
        f = c.get("files") or {}
        f = {n: at(p) for n, p in f.items()} if isinstance(f, dict) else {os.path.basename(p): at(p) for p in f}
        return {**f, **({"CARD.md": at(c["notes"])} if c.get("notes") else {})}
    for i, c in enumerate(d["cards"], 1):
        r = make(c["title"], c["what"], abilities=c.get("text"), flavor=c.get("flavor", ""), type_line=c.get("type", "Kept work"), tags=c.get("tags"),
                 files=files_of(c), picture=at(c["picture"]) if c.get("picture") else None, **common)
        with open(r["file"], "rb") as f:
            data = f.read()
        name = "cards/%03d-%s.card.html" % (i, names[i - 1])
        inside[name] = data
        rows.append({"file": name, "title": r["title"], "what": str(c["what"]).strip(), "chant": r["chant"], "sha256": hashlib.sha256(data).hexdigest()})
    lines = [f"# {d['title']}", "", d["what"], "", f"{len(rows)} cards, made {d['made']} by {d['by']}." + (" Private: not to be published." if private else ""), ""]
    lines += [f"{i}. **{r['title']}**: {r['what']} Its words: {r['chant']}." for i, r in enumerate(rows, 1)]
    lines += ["", "Take them out: `card_maker_agent.py unpack THIS.card.html -o FOLDER`, or save each one from this card's page.", ""]
    inside["DECK.md"] = "\n".join(lines).encode("utf-8")
    inside["cards.json"] = (json.dumps(rows, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    whole = _press_deck(rc, d, inside, common, at)
    return {"file": whole["file"], "title": d["title"], "chant": whole["chant"], "bytes": os.path.getsize(whole["file"]),
            "private": private, "cards": [{k: r[k] for k in ("title", "chant")} for r in rows],
            "note": "That one file is the whole deck. Nothing was sent anywhere."}


def _press_deck(rc, d, inside, common, at):
    text = d.get("text") or [{"keyword": "Holds", "text": f"{len(d['cards'])} cards, each whole, with its files."}]
    more = d.get("files") or {}
    more = {n: at(p) for n, p in more.items()} if isinstance(more, dict) else {os.path.basename(p): at(p) for p in more}
    if d.get("notes"):
        more["CARD.md"] = at(d["notes"])
    if set(more) & set(inside):
        raise ValueError("two of its files have the same name")
    return make(d["title"], d["what"], abilities=text, flavor=d.get("flavor", ""), type_line=f"Deck — {len(d['cards'])} cards", tags=d.get("tags"),
                files={**more, **inside}, picture=at(d["picture"]) if d.get("picture") else None, **dict(common, subtitle="A deck in one card"))


def _deck(file):
    """A deck card and every card in it, proven: (record, its files, [(row, bytes, record, files)])."""
    rc = _engine()
    card, files, _ = _read_card(rc, rc.card_bytes(os.path.expanduser(str(file or ""))))
    files = _carried(files)
    if "cards.json" not in files:
        raise ValueError("that card isn't a deck: it carries no cards.json")
    rows = json.loads(files["cards.json"])
    if {r["file"] for r in rows} != {n for n in files if n.startswith("cards/")}:
        raise ValueError("its list and its cards differ")
    got = []
    for r in rows:
        data = files[r["file"]]
        c, f, _ = _read_card(rc, data)
        if hashlib.sha256(data).hexdigest() != r["sha256"] or c["chant"] != r["chant"]:
            raise ValueError(f"{r['title']} isn't the card its list names")
        got.append((r, data, c, _carried(f)))
    return card, files, got


def check(file):
    """Prove a deck card and every card in it, and say what they hold."""
    card, files, got = _deck(file)
    return {"title": card["title"], "what": card["what"], "by": card["by"], "made": card["made"], "chant": card["chant"], "checked": True,
            "files": sorted(n for n in files if not n.startswith("cards/")),
            "cards": [{"title": r["title"], "what": r["what"], "chant": r["chant"], "files": sorted(f)} for r, _, _, f in got]}


def unpack(file, out):
    """Give a deck back: every card file, and every file those cards carry, into a new or empty folder."""
    card, files, got = _deck(file)
    out = os.path.realpath(os.path.expanduser(out or ""))
    if os.path.isdir(out) and os.listdir(out):
        raise ValueError(f"{out} isn't empty: choose a new folder")
    todo = {n: b for n, b in files.items()}
    for r, _, _, f in got:
        stem = "files/" + os.path.basename(r["file"])[:-len(".card.html")] + "/"
        todo.update({stem + n: b for n, b in f.items()})
    for n, b in todo.items():
        p = os.path.realpath(os.path.join(out, n))
        if not p.startswith(out + os.sep):
            raise ValueError(f"{n} would land outside the folder")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b)
    return {"folder": out, "title": card["title"], "cards": len(got), "files": len(todo)}


def press_gist(file, public=True):
    """Press a finished card file into a GitHub gist of its own: a snapshot that anyone can open, and take the card back from."""
    path = os.path.expanduser(str(file or ""))
    rc = _engine()
    with open(path, "rb") as f:
        data = f.read()
    if PRIVATE in ((_read_card(rc, data)[2].get("front") or {}).get("badges") or []):
        raise ValueError("that card says it is private, so it isn't put on GitHub, not even in a secret gist")
    return rc.press_gist(data, os.path.basename(path), public)


def from_gist(gist, out=None):
    """The card pressed into a gist, checked, saved as its .card.html again."""
    rc = _engine()
    data = rc.from_gist(gist)
    card = rc.read_cartridge(data)["card"]
    out = os.path.expanduser(out or _agents_folder())
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, (re.sub(r"[^a-z0-9]+", "-", card["title"].lower()).strip("-") or "card") + ".card.html")
    if os.path.exists(path) and open(path, "rb").read() != data:
        raise ValueError(f"{path} is another pressing of that card: move it first, or give another folder (out)")
    with open(path, "wb") as f:
        f.write(data)
    return {"file": path, "title": card["title"], "chant": card["chant"]}


class CardMakerAgent(BasicAgent):
    def __init__(self):
        self.name = "CardMaker"
        self.metadata = {
            "name": self.name,
            "description": "Make a brand-new modern RAR card as one offline .card.html file to share. Use when someone "
                           "asks for a RAR card of something or of one of their agents. action 'make' needs title, what "
                           "(one line) and by (who made it); optional agent_path (an agent.py the card carries), "
                           "abilities (up to 4 {keyword, text}), flavor, subtitle, type_line, out (folder). action 'press_gist' "
                           "puts a finished card file (file) into a GitHub gist of its own, which publishes it: only when "
                           "the person asked for exactly that; public false makes one only its link opens. action "
                           "'from_gist' takes a card back out of a gist's link (gist), checked. To keep work so it isn't lost "
                           "(findings, screens, code, what is left to do): 'keep' presses a deck.json (deck) into one card "
                           "for each thing and one card that carries them all; 'check' proves such a deck card (file) and "
                           "lists it; 'unpack' gives its cards and files back into an empty folder (out). These stay on this "
                           "computer.",
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["make", "press_gist", "from_gist", "keep", "check", "unpack"]},
                "file": {"type": "string", "description": "press_gist, check, unpack: the .card.html"}, "deck": {"type": "string", "description": "keep: path of the deck.json"}, "gist": {"type": "string", "description": "from_gist: its link or id"},
                "public": {"type": "boolean", "description": "press_gist: false for a secret gist"},
                "title": {"type": "string"}, "what": {"type": "string"}, "by": {"type": "string"},
                "agent_path": {"type": "string"}, "picture": {"type": "string", "description": "make: a PNG, JPEG or WebP for its art"},
                "files": {"type": "array", "items": {"type": "string"}, "description": "make: paths of more files the card carries"},
                "private": {"type": "boolean", "description": "make: say PRIVATE on it, and never publish it"}, "flavor": {"type": "string"}, "subtitle": {"type": "string"},
                "type_line": {"type": "string"}, "out": {"type": "string"},
                "category": {"type": "string", "description": "the store category for its colours (else the agent's own)"},
                "abilities": {"type": "array", "items": {"type": "object", "properties": {
                    "keyword": {"type": "string"}, "text": {"type": "string"}}}}},
                "required": ["action"]},
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        try:
            action = kwargs.get("action", "make")
            if action == "press_gist":
                return json.dumps(press_gist(kwargs.get("file"), kwargs.get("public") is not False))
            if action == "from_gist":
                return json.dumps(from_gist(kwargs.get("gist"), kwargs.get("out")))
            if action == "keep":
                return json.dumps(keep(kwargs.get("deck"), kwargs.get("out")))
            if action == "check":
                return json.dumps(check(kwargs.get("file")))
            if action == "unpack":
                return json.dumps(unpack(kwargs.get("file"), kwargs.get("out")))
            if action != "make":
                return json.dumps({"error": "action must be make, press_gist, from_gist, keep, check or unpack"})
            args = {k: kwargs.get(k) for k in ("title", "what", "by", "agent_path", "abilities", "flavor", "subtitle", "type_line", "out", "category", "files", "picture", "private")}
            return json.dumps(make(**{k: v for k, v in args.items() if v not in (None, "")}))
        except Exception as e:
            return json.dumps({"error": str(e)})


if __name__ == "__main__":
    import argparse
    if len(sys.argv) > 2 and sys.argv[1] in ("keep", "check", "unpack"):   # keep DECK.json [-o DIR] | check X.card.html | unpack X.card.html -o DIR
        to = sys.argv[sys.argv.index("-o") + 1] if "-o" in sys.argv else None
        try:
            print(json.dumps({"keep": lambda: keep(sys.argv[2], to), "check": lambda: check(sys.argv[2]), "unpack": lambda: unpack(sys.argv[2], to)}[sys.argv[1]](), indent=1, ensure_ascii=False))
        except (OSError, ValueError, KeyError) as e:
            sys.exit(f"{type(e).__name__}: {e}")
        sys.exit(0)
    ap = argparse.ArgumentParser(description="Make a new RAR card as one .card.html")
    ap.add_argument("title"); ap.add_argument("what"); ap.add_argument("by")
    ap.add_argument("--agent"); ap.add_argument("--flavor", default=""); ap.add_argument("-o", "--out")
    a = ap.parse_args()
    print(json.dumps(make(a.title, a.what, a.by, agent_path=a.agent, flavor=a.flavor, out=a.out), indent=1))
