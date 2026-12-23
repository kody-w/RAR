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

No image model, no Pillow, no network once the engine is here. The rules are not copied: this agent runs RAR's own
card engine (cards/rar_card.py and the few files it reads), from a local RAR checkout (RAR_HOME) or fetched once from
RAR's site, and only if every file matches the fingerprints pinned below. Your cards say who made them; RAR's own cards
stay official.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/card_maker_agent",
    "version": "1.1.0",
    "display_name": "CardMaker",
    "description": "Make a brand-new modern RAR card as one offline .card.html (store hologram art, store card back, chant, the agent.py it carries) to share as a single file.",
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

import ast, hashlib, importlib.util, json, os, re, sys, urllib.request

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
    "cards/rar_card.py": "10191c4efea9e1398cd209344bd8add4b09b90ce01a0d76279e42182ce415925",
    "cards/index.html": "bce39831e0f3ebd593816378c96a754a16819f5f50227dd27f1a0d26c66a3e6c",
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


def make(title, what, by, agent_path=None, abilities=None, flavor="", subtitle="", type_line="", out=None, category="", tags=None):
    """One new made card -> {file, chant, title}. abilities: up to 4 {keyword, text}; without them the line about the
    card is its text. agent_path: an agent.py (or any file) the card carries, shown as text and offered from the card."""
    rc = _engine()
    title, what, by = str(title or "").strip(), str(what or "").strip(), str(by or "").strip()
    if not title or not by:
        raise ValueError("a card needs a title and who made it")
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48].strip("-") or "card"
    text = [dict({"keyword": str(a.get("keyword", ""))[:24], "text": str(a.get("text", ""))[:240]},
                 **({"cost": str(a["cost"])[:12]} if a.get("cost") not in (None, "") else {}))
            for a in (abilities or []) if isinstance(a, dict)][:4]
    man = _manifest(os.path.expanduser(agent_path)) if agent_path else {}
    category = category or man.get("category") or ""
    tags = tags if tags is not None else man.get("tags") or []
    front = {"badges": ["MADE"], "type_line": (type_line or "Creature — Agent")[:80],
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
    rc.check_face(face)
    face_bytes = rc.canonical_json(face).encode("utf-8")
    files = {"face.json": face_bytes}
    if agent_path:
        p = os.path.expanduser(agent_path)
        files[re.sub(r"[^A-Za-z0-9._-]+", "_", os.path.basename(p))] = open(p, "rb").read()
    card = rc.mint(title, what, by, files)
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


def press_gist(file, public=True):
    """Press a finished card file into a GitHub gist of its own: a snapshot that anyone can open, and take the card back from."""
    path = os.path.expanduser(str(file or ""))
    with open(path, "rb") as f:
        return _engine().press_gist(f.read(), os.path.basename(path), public)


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
                           "'from_gist' takes a card back out of a gist's link (gist), checked.",
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["make", "press_gist", "from_gist"]},
                "file": {"type": "string", "description": "press_gist: the .card.html"}, "gist": {"type": "string", "description": "from_gist: its link or id"},
                "public": {"type": "boolean", "description": "press_gist: false for a secret gist"},
                "title": {"type": "string"}, "what": {"type": "string"}, "by": {"type": "string"},
                "agent_path": {"type": "string"}, "flavor": {"type": "string"}, "subtitle": {"type": "string"},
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
            if action != "make":
                return json.dumps({"error": "action must be make, press_gist or from_gist"})
            args = {k: kwargs.get(k) for k in ("title", "what", "by", "agent_path", "abilities", "flavor", "subtitle", "type_line", "out", "category")}
            return json.dumps(make(**{k: v for k, v in args.items() if v not in (None, "")}))
        except Exception as e:
            return json.dumps({"error": str(e)})


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Make a new RAR card as one .card.html")
    ap.add_argument("title"); ap.add_argument("what"); ap.add_argument("by")
    ap.add_argument("--agent"); ap.add_argument("--flavor", default=""); ap.add_argument("-o", "--out")
    a = ap.parse_args()
    print(json.dumps(make(a.title, a.what, a.by, agent_path=a.agent, flavor=a.flavor, out=a.out), indent=1))
