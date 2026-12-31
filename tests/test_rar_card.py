"""RAR Cards v2 (CARDS.md): the Python reference, and card.js held to the same vectors.

Chant, seed, link and proof tests need only the standard library. Lock and seal tests need `cryptography` and
skip without it. card.js runs under node (full check) or, on a Mac, JavaScriptCore (all but AES-GCM, which
is then finished here with the key card.js derived).
"""
import hashlib
import base64
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cards"))
import rar_card as rc  # noqa: E402
from rapp_sdk import MNEMONIC_WORDS  # noqa: E402

V = json.loads((ROOT / "tests" / "rar_card_vectors.json").read_text())
try:
    import cryptography  # noqa: F401
    HAVE_CRYPTO = True
except ImportError:
    HAVE_CRYPTO = False
needs_crypto = pytest.mark.skipif(not HAVE_CRYPTO, reason="needs the cryptography package")


# ── chants and seeds ──────────────────────────────────────────────────────────────────────────────
def test_word_list_is_rapp_sdks_and_pinned():
    assert rc.WORDS == MNEMONIC_WORDS and len(set(rc.WORDS)) == 1024
    assert V["wordlist_sha256"] == rc.WORDLIST_SHA256
    assert rc.WORDLIST_SHA256 in (ROOT / "cards" / "card.js").read_text()
    assert rc.WORDLIST_SHA256 in (ROOT / "cards" / "CARDS.md").read_text()


def _node(prog, **kw):
    """Run a node program from a file: a whole card.js passed with -e can pass Linux's per-argument limit (128 KiB)."""
    import os, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "prog.js")
        with open(path, "w", encoding="utf-8") as f:
            f.write(prog)
        return subprocess.run(["node", path], **kw)


def test_vectors_chants():
    for c in V["chants"]:
        assert " ".join(rc.chant_of(int(c["seed"]))) == c["chant"]
        assert rc.seed_of(c["chant"]) == int(c["seed"])


def test_every_seed_round_trips():
    rnd = random.Random(7)
    for _ in range(2000):
        s = rnd.getrandbits(70)
        assert rc.seed_of(rc.chant_of(s)) == s
    for bad in (-1, 1 << 70):
        with pytest.raises(ValueError):
            rc.chant_of(bad)


def test_reading_is_forgiving_and_exact():
    for r in V["read"]:
        assert " ".join(rc.read_chant(r["said"])) == r["chant"]
    for b in V["bad_chants"]:
        with pytest.raises(ValueError):
            rc.seed_of(b)


def test_public_seeds_are_identity_only_and_namespaced():
    for p in V["public_seeds"]:
        assert str(rc.public_seed(p["kind"], p["name"], p.get("catalog"))) == p["seed"]
    a = rc.public_seed("agent", "x")
    assert a != rc.public_seed("stack", "x") != rc.public_seed("agent", "x", "o/r")
    assert a == int.from_bytes(hashlib.sha256(b"rar/2 public\0agent\0x").digest(), "big") >> 186
    with pytest.raises(ValueError):
        rc.public_seed("bogus", "x")


def test_public_seeds_dont_collide_across_rar():
    reg = json.loads((ROOT / "registry.json").read_text())
    names = [("agent", a["name"]) for a in reg["agents"]] + [("stack", s["name"]) for s in reg.get("stack_packs", [])]
    seeds = {rc.public_seed(k, n) for k, n in names}
    legacy = {int(x["_seed"]) for x in reg["agents"] + reg.get("stack_packs", []) if "_seed" in x}
    assert len(seeds) == len(names)
    assert not seeds & legacy, "a v2 seed must never equal some card's v1 alias"


def test_sealed_seeds_never_use_soundalikes():
    seq = iter([0] * 0 + [rc.seed_of("HEW ANVIL BLADE RUNE SHARD SMELT TEMPER"),
                          rc.seed_of("FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER")])
    assert rc.sealed_seed(lambda bits: next(seq)) == rc.seed_of("FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER")
    for _ in range(300):
        assert not rc.SOUNDALIKE & set(rc.chant_of(rc.sealed_seed()))


# ── links ─────────────────────────────────────────────────────────────────────────────────────────
def test_links():
    for l in V["links"]:
        r = rc.parse_link(l["link"])
        assert r["kind"] == l["kind"] and str(r["seed"]) == l["seed"]
        assert r.get("face") == l.get("face")
        if not l.get("legacy"):
            assert rc.public_link(int(l["seed"]), l.get("catalog"), l.get("face")) == l["link"]
    assert rc.parse_link("s.html#stack=moving-day") == {"kind": "public", "stack": "moving-day", "legacy": True}
    assert rc.parse_link("https://kody-w.github.io/RAR/s.html#chant=FORGE-ANVIL-BLADE-RUNE-SHARD-SMELT-TEMPER")["seed"] == \
        rc.seed_of("FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER")
    for bad in ("https://example.com/#hi", "c#s/SAGE-ZAP-SENTINEL-PIVOT-CRUX-EXTINGUISH-BIND/AAAA/x", "c#p/FORGE-ANVIL"):
        with pytest.raises(ValueError):
            rc.parse_link(bad)


def test_sealed_link_titles_survive_any_text():
    blob = bytes(range(76))
    for title in ("Vault", "Ma brainstem / été", "100% #1 ?&="):
        link = rc.sealed_link("forge anvil blade rune shard smelt temper", blob, title)
        assert link.count("#") == 1 and " " not in link
        r = rc.parse_link(link)
        assert (r["title"], r["lock"], " ".join(r["chant"])) == (title, blob, "FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER")


# ── public proof ──────────────────────────────────────────────────────────────────────────────────
def test_public_proof_needs_the_right_chant_and_every_file():
    files = {"a.py": b"one", "b/c.py": b"two"}
    card = rc.public_card("stack", "demo", "Demo", "A demo.", "kody-w", "1.0.0",
                          {p: hashlib.sha256(b).hexdigest() for p, b in files.items()}, aliases=[12345], verified=True)
    assert card["chant"] == " ".join(rc.chant_of(int(card["seed"])))
    assert rc.prove_public(card, card["chant"].lower().replace(" ", "-"), files.__getitem__)
    assert rc.prove_public(card, rc.chant_of(12345), files.__getitem__), "an old chant still proves its card"
    assert not rc.prove_public(card, rc.chant_of(54321), files.__getitem__)
    assert not rc.prove_public(card, "not a chant", files.__getitem__)
    assert not rc.prove_public(card, card["chant"], {**files, "a.py": b"evil"}.__getitem__)
    assert not rc.prove_public({**card, "files": {}}, card["chant"], files.__getitem__)


# ── sealed cards ──────────────────────────────────────────────────────────────────────────────────
@needs_crypto
def test_vectors_file_is_current():
    assert rc.vectors() == V, "run: python rar_card.py vectors"


@needs_crypto
def test_lock_opens_only_with_its_chant():
    for l in V["locks"]:
        blob = rc.unb64url(l["lock"])
        assert rc.unlock(blob, l["chant"].lower()).hex() == l["secret"]
        with pytest.raises(ValueError):
            rc.unlock(blob, "FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER")
        bent = bytearray(blob); bent[40] ^= 1
        with pytest.raises(ValueError):
            rc.unlock(bytes(bent), l["chant"])


@needs_crypto
def test_seal_is_bound_to_its_key_and_its_path():
    priv, pub = rc.keypair()
    other, _ = rc.keypair()
    content = b"brainstem soul " * 1000
    blob = rc.seal(pub, "cards/abc/20261212T000000Z.sealed", {"kind": "egg"}, content)
    assert blob[:3] == b"RC2" and len(blob) < len(content)
    assert rc.open_sealed(priv, "cards/abc/20261212T000000Z.sealed", blob) == ({"kind": "egg"}, content)
    for args in ((other, "cards/abc/20261212T000000Z.sealed", blob), (priv, "cards/xyz/20261212T000000Z.sealed", blob),
                 (priv, "cards/abc/20261212T000000Z.sealed", blob[:-1] + bytes([blob[-1] ^ 1]))):
        with pytest.raises(Exception):
            rc.open_sealed(*args)


# ── card.js ───────────────────────────────────────────────────────────────────────────────────────
def _run_js():
    lib, check = (ROOT / "cards" / "card.js").read_text(), (ROOT / "tests" / "rar_card_check.js").read_text()
    sdk = (ROOT / "rapp_sdk.py").read_text()
    if shutil.which("node"):
        prog = lib + "\n" + check + """
var fs = require("fs"), a = JSON.parse(fs.readFileSync(0, "utf8"));
Promise.resolve(checkCard(RarCard, a.V, a.sdk)).then(function (r) { process.stdout.write(JSON.stringify({engine: "node", r: r})); });"""
        r = _node(prog, input=json.dumps({"V": V, "sdk": sdk}), capture_output=True, text=True, timeout=600)
    elif sys.platform == "darwin" and shutil.which("osascript"):
        prog = lib + "\n" + check + """
function run(argv) { return JSON.stringify({engine: "jsc", r: checkCard(RarCard, JSON.parse(argv[0]), argv[1])}); }"""
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", prog, json.dumps(V), sdk], capture_output=True, text=True, timeout=600)
    else:
        pytest.skip("no JavaScript engine (node) here")
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout)


def test_card_js_matches_the_reference():
    res = _run_js()
    failed = [x for x in res["r"] if not x["ok"]]
    assert not failed, failed
    names = {x["name"] for x in res["r"]}
    assert sum(n.startswith("scrypt key") for n in names) == len(V["locks"])
    if res["engine"] == "node":
        assert {"unlock with the chant", "wrong chant refused", "public proof", "tampered file fails proof"} <= names
    elif HAVE_CRYPTO:   # JavaScriptCore has no WebCrypto: finish the unlock with the key card.js derived
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        for l in V["locks"]:
            blob = rc.unb64url(l["lock"])
            assert AESGCM(bytes.fromhex(l["scrypt_key"])).decrypt(blob[16:28], blob[28:], b"rar/2 lock").hex() == l["secret"]


# ── the catalog (api/v1/cards.json) ───────────────────────────────────────────────────────────────
def test_catalog_is_every_card_and_every_verified_file_is_real():
    reg = json.loads((ROOT / "registry.json").read_text())
    cat = rc.catalog_from_registry(reg)
    assert cat["count"] == len(reg["agents"]) + len(reg.get("stack_packs", []))
    for c in cat["cards"]:
        assert c["chant"] == " ".join(rc.chant_of(int(c["seed"])))
        assert int(c["seed"]) == rc.public_seed(c["kind"], c["name"])
        if c["verified"]:
            assert c["files"], c["name"]
            for path, digest in c["files"].items():
                assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    assert not any(c["verified"] for c in cat["cards"] if c.get("status") == "retired")


def test_served_catalog_matches_the_registry():
    served = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())
    built = rc.catalog_from_registry(json.loads((ROOT / "registry.json").read_text()))
    assert served["cards"] == built["cards"], "run: python scripts/build_static_api.py"
    assert served["wordlist_sha256"] == rc.WORDLIST_SHA256


def test_catalog_refuses_a_seed_that_names_two_cards():
    reg = {"agents": [{"name": "@a/x", "_file": "f", "_sha256": "0" * 64, "_seed": 5, "_lifecycle": "notarized"},
                      {"name": "@a/y", "_file": "g", "_sha256": "0" * 64, "_seed": 5, "_lifecycle": "notarized"}]}
    with pytest.raises(ValueError):
        rc.catalog_from_registry(reg)


# ── the page ──────────────────────────────────────────────────────────────────────────────────────
PAGE = ROOT / "cards" / "index.html"


def test_page_inlines_card_js_verbatim_and_pins_its_csp():
    page = PAGE.read_text()
    assert rc.build_page(page, (ROOT / "cards" / "card.js").read_text()) == page, "run: python cards/rar_card.py page"
    assert not re.search(r"<script[^>]+src=", page) and "<link" not in page, "no outside code or style"
    csp = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)"', page).group(1)
    assert "'unsafe-inline'" not in csp and "default-src 'none'" in csp, "the page's own CSP (a live face's frame has its own, §8.16)"


def test_sealed_cards_are_handled_before_anything_is_fetched():
    app = PAGE.read_text().split("// ── end card.js ──")[1]
    sealed_at = app.index('frag.indexOf("s/") === 0')
    assert sealed_at < app.index("fetch(") and sealed_at < app.index("getText(")
    branch = app[sealed_at:app.index("return;", sealed_at)]
    assert "history.replaceState" in branch, "the card leaves the address bar at once"
    body = app[app.index("function sealed("):app.index("// ── Public cards")]
    assert "fetch(" not in body and "getText(" not in body


def test_speech_never_cancels_right_before_speaking():
    """iPhone Safari drops speech queued right after cancel(): the card page and the chant sheet never do that."""
    page, sheet = PAGE.read_text(), (ROOT / "chants.html").read_text()
    for text in (page, sheet):
        assert not re.search(r"(?<!speaking\) )(speechSynthesis|synth)\.cancel\(\);\s*\n?\s*(var u|(speechSynthesis|synth)\.speak)", text)
    assert "speechSynthesis.resume(); speechSynthesis.speak(" in page and "synth.resume(); synth.speak(u)" in sheet


def test_vendored_rapp_html_reference_is_pinned():
    pins = json.loads((ROOT / "cards" / "vendor" / "rapp-1" / "PINS.json").read_text())
    for path, digest in pins["files"].items():
        assert hashlib.sha256((ROOT / "cards" / "vendor" / "rapp-1" / path).read_bytes()).hexdigest() == digest, path


# ── cartridges: one .html that is the card, offline ───────────────────────────────────────────────
def _cards(*names):
    cat = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())
    return [next(c for c in cat["cards"] if c["name"] == n) for n in names]


def _files(card):
    sample = json.loads((ROOT / "cards" / "eggs" / "sample.json").read_text())["record"]
    if card == sample:                           # the sample's agent, in the version that its egg holds
        rapp, _ = rc._reference()
        return {p: rapp.read_egg((ROOT / "cards" / "eggs" / "sample.egg").read_bytes())[1]["agent.py"] for p in card["files"]}
    return {p: (ROOT / p).read_bytes() for p in card["files"]}


def _samples():
    cat = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())
    stack = next(c for c in cat["cards"] if c["kind"] == "stack" and c["verified"] and len(c["files"]) > 1)
    agent = next(c for c in cat["cards"] if c["kind"] == "agent" and c["verified"])
    return [stack, agent]


def test_cartridge_is_a_conforming_rapp_html_container_that_is_the_card_page():
    _, H = rc._reference()
    page = PAGE.read_text()
    for card in _samples():
        files = _files(card)
        out = rc.cartridge(page, card, files)
        manifest, parts = H.read(out)                          # the reference reader accepts it
        app = H.application(out)
        assert app and app["in_place"] and app["network"] == [] and app["undeclared"] == []
        assert H.strip(out) == rc.offline_page(page, card, None, rc.card_text(card, files)).encode()
        rc.check_card_text(out.decode(), card, files)                   # it shows its code, once, exactly as it runs
        with pytest.raises(ValueError):
            rc.check_card_text(out.decode().replace("</pre>", " </pre>"), card, files)    # text that isn't the code
        kinds = [p["kind"] for p in manifest["parts"]]
        assert kinds[0] == "application" and kinds[-1] == "orientation"
        assert ("agent" in kinds) == (card["kind"] == "agent")
        carried = {p[len("rar_card/files/"):]: b for p, b in parts[0].items() if p.startswith("rar_card/files/")}
        assert carried == files
        text = out.decode()
        csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"', text).group(1)
        assert "connect-src 'none'" in csp and "'self'" not in csp.split("connect-src")[1].split(";")[0], "never the network"
        with pytest.raises(ValueError):
            rc.cartridge(page, card, {**files, next(iter(files)): b"tampered"})


def test_a_tampered_cartridge_is_refused_by_the_reference_reader():
    _, H = rc._reference()
    card = _samples()[1]
    out = rc.cartridge(PAGE.read_text(), card, _files(card))

    def accepted(page):
        try:
            H.read(page)
            return H.application(page) is not None
        except ValueError:
            return False

    assert accepted(out)
    assert not accepted(out.replace(b"Prove it", b"Prove It", 1)), "a changed page no longer matches page.json"
    assert not accepted(out.replace(b'-file-0-0">', b'-file-0-0">AAAA', 1)), "a changed carried file is refused"


def test_card_js_makes_the_same_cartridge_byte_for_byte():
    """The page's "Download this card" button and the reference produce identical files."""
    page = PAGE.read_text()
    orientation = (ROOT / "cards" / "vendor" / "rapp-1" / "protocols" / "rapp-html" / "1" / "orientation.txt").read_bytes()
    lib = (ROOT / "cards" / "card.js").read_text()
    sdk = (ROOT / "rapp_sdk.py").read_text()
    for card in _samples():
        files = {p: list(b) for p, b in _files(card).items()}
        args = json.dumps({"page": page, "card": card, "files": files, "orientation": list(orientation), "sdk": sdk})
        body = """
function make(a) {
  RarCard.setWords(a.sdk);
  var f = {}; Object.keys(a.files).forEach(function (p) { f[p] = new Uint8Array(a.files[p]); });
  return RarCard.cartridge(a.page, a.card, f, new Uint8Array(a.orientation));
}"""
        if shutil.which("node"):
            prog = lib + body + "\nprocess.stdout.write(make(JSON.parse(require('fs').readFileSync(0, 'utf8'))));"
            r = _node(prog, input=args, capture_output=True, text=True, timeout=300)
        elif sys.platform == "darwin" and shutil.which("osascript"):
            prog = lib + body + "\nfunction run(argv) { return make(JSON.parse(argv[0])); }"
            r = subprocess.run(["osascript", "-l", "JavaScript", "-e", prog, args], capture_output=True, text=True, timeout=300)
        else:
            pytest.skip("no JavaScript engine (node) here")
        assert r.returncode == 0, r.stderr[-2000:]
        want = rc.cartridge(page, card, _files(card)).decode()
        assert r.stdout.rstrip("\n") == want.rstrip("\n"), card["name"]


# ── faces: art on a card, never the card (CARDS.md §8) ────────────────────────────────────────────
def _face(**over):
    f = {"face": "rar-face/1", "pack": "demo", "card": "moving-day", "title": "Demo", "artist": "Someone", "license": "CC0",
         "palette": {"ink": "#ffffff"}, "frame": "gilt", "foil": "none",
         "front": {"subtitle": "x", "art": {"svg": "<svg xmlns='http://www.w3.org/2000/svg'><circle r='4'/></svg>"}}}
    f.update(over)
    return f


def test_published_faces_are_built_from_their_packs_and_all_pass_the_checker():
    cat = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())
    built = rc.build_faces(cat)
    served = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in (ROOT / "api" / "v1" / "faces").rglob("*.json")}
    served["api/v1/faces.json"] = (ROOT / "api" / "v1" / "faces.json").read_bytes()
    served["api/v1/pop.json"] = (ROOT / "api" / "v1" / "pop.json").read_bytes()
    assert built == served, "run: python cards/rar_card.py faces"
    built = {k: v for k, v in built.items() if k != "api/v1/pop.json"}
    index = json.loads(served["api/v1/faces.json"])
    names = {c["name"] for c in cat["cards"]}
    for path, raw in built.items():
        if path != "api/v1/faces.json":
            f = rc.check_face(json.loads(raw))
            assert f["card"] in names and f["pack"] in index["packs"] and f["pack"] in index["cards"][f["card"]]
    assert "night-ferry" in index["cards"]["moving-day"], "the example artist pack dresses Moving Day"


def test_faces_never_change_a_card():
    """A face lives beside the catalog: the card records, their seeds and their fingerprints are the same with or without art."""
    reg = json.loads((ROOT / "registry.json").read_text())
    assert rc.catalog_from_registry(reg)["cards"] == json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"]
    assert all("face" not in c for c in json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"])


@pytest.mark.parametrize("bad", [
    {"front": {"art": {"svg": "<svg><script>alert(1)</script></svg>"}}},
    {"front": {"art": {"svg": "<svg onload='x()'></svg>"}}},
    {"front": {"art": {"svg": "<svg><image href='https://tracker.example/p.png'/></svg>"}}},
    {"front": {"art": {"svg": "<svg><rect style='fill:url(https://x.example/a)'/></svg>"}}},
    {"front": {"art": {"svg": "<svg><foreignObject><div/></foreignObject></svg>"}}},
    {"front": {"art": {"png": "not base64!"}}},
    {"palette": {"ink": "red"}},
    {"frame": "neon"},
    {"foil": "laser"},
    {"front": {"title": "a face can't rename the card"}},
    {"qr": "a face can't bring its own QR code"},
    {"back": {"mark": "NOT RAR"}},
    {"front": {"subtitle": "x" * 81}},
    {"pack": "Not A Name"},
])
def test_face_checker_refuses_anything_that_could_run_fetch_or_impersonate(bad):
    with pytest.raises(ValueError):
        rc.check_face(_face(**bad))


def test_face_checker_accepts_internal_svg_references():
    ok = "<svg xmlns='http://www.w3.org/2000/svg'><defs><linearGradient id='g'/></defs><rect fill='url(#g)'/><use href='#g'/></svg>"
    assert rc.check_face(_face(front={"art": {"svg": ok}}))


def test_links_can_name_a_face_and_still_open_the_card():
    seed = rc.public_seed("stack", "moving-day")
    link = rc.public_link(seed, face="night-ferry")
    assert link.endswith("/night-ferry") and rc.parse_link(link) == {"kind": "public", "seed": seed, "face": "night-ferry"}
    with pytest.raises(ValueError):
        rc.public_link(seed, face="Bad Face")


def test_a_cartridge_carries_its_face_and_stays_a_conforming_container():
    _, H = rc._reference()
    card = _cards("moving-day")[0]
    face = (ROOT / "api" / "v1" / "faces" / "night-ferry" / f"{rc.card_id(card)}.json").read_bytes()
    out = rc.cartridge(PAGE.read_text(), card, _files(card), face)
    manifest, parts = H.read(out)
    assert parts[0]["rar_card/face.json"] == face and H.application(out)["undeclared"] == []
    other = json.loads(face); other["card"] = "@kody-w/something_else"
    with pytest.raises(ValueError):
        rc.cartridge(PAGE.read_text(), card, _files(card), json.dumps(other).encode())


def test_card_js_makes_the_same_cartridge_with_a_face():
    card = _cards("moving-day")[0]
    face = (ROOT / "api" / "v1" / "faces" / "night-ferry" / f"{rc.card_id(card)}.json").read_bytes()
    page = PAGE.read_text()
    orientation = (ROOT / "cards" / "vendor" / "rapp-1" / "protocols" / "rapp-html" / "1" / "orientation.txt").read_bytes()
    args = json.dumps({"page": page, "card": card, "files": {p: list(b) for p, b in _files(card).items()},
                       "orientation": list(orientation), "face": list(face), "sdk": (ROOT / "rapp_sdk.py").read_text()})
    body = """
function make(a) {
  RarCard.setWords(a.sdk);
  var f = {}; Object.keys(a.files).forEach(function (p) { f[p] = new Uint8Array(a.files[p]); });
  return RarCard.cartridge(a.page, a.card, f, new Uint8Array(a.orientation), new Uint8Array(a.face));
}"""
    lib = (ROOT / "cards" / "card.js").read_text()
    if shutil.which("node"):
        r = _node(lib + body + "\nprocess.stdout.write(make(JSON.parse(require('fs').readFileSync(0, 'utf8'))));",
                           input=args, capture_output=True, text=True, timeout=300)
    elif sys.platform == "darwin" and shutil.which("osascript"):
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", lib + body + "\nfunction run(argv) { return make(JSON.parse(argv[0])); }", args],
                           capture_output=True, text=True, timeout=300)
    else:
        pytest.skip("no JavaScript engine (node) here")
    assert r.returncode == 0, r.stderr[-2000:]
    assert r.stdout.rstrip("\n") == rc.cartridge(page, card, _files(card), face).decode().rstrip("\n")


def test_card_js_qr_matches_the_python_qrcode_library():
    qrcode = pytest.importorskip("qrcode")
    from qrcode import constants, util
    ecl = {"L": constants.ERROR_CORRECT_L, "M": constants.ERROR_CORRECT_M, "Q": constants.ERROR_CORRECT_Q, "H": constants.ERROR_CORRECT_H}
    rnd = random.Random(3)
    cases = [("".join(rnd.choice("abcXYZ0129-_/#:.~é") for _ in range(n)), e, rnd.randrange(8))
             for n in (1, 17, 60, 150, 260, 420) for e in "LMQH"]
    cases.append((rc.public_link(rc.public_seed("stack", "moving-day"), face="night-ferry"), "M", 2))
    want = []
    for text, e, mask in cases:
        q = qrcode.QRCode(error_correction=ecl[e], mask_pattern=mask, border=0)
        q.add_data(util.QRData(text.encode("utf-8"), mode=util.MODE_8BIT_BYTE)); q.make(fit=True)
        want.append(["".join("1" if c else "0" for c in row) for row in q.modules])
    body = """
function grids(cs) { return JSON.stringify(cs.map(function (c) { var q = RarCard.qr(c[0], c[1], c[2]), rows = [];
  for (var y = 0; y < q.size; y++) { var r = ""; for (var x = 0; x < q.size; x++) r += q.dark(x, y) ? "1" : "0"; rows.push(r); } return rows; })); }"""
    lib = (ROOT / "cards" / "card.js").read_text()
    if shutil.which("node"):
        r = _node(lib + body + "\nprocess.stdout.write(grids(JSON.parse(require('fs').readFileSync(0, 'utf8'))));",
                           input=json.dumps(cases), capture_output=True, text=True, timeout=120)
    elif sys.platform == "darwin" and shutil.which("osascript"):
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", lib + body + "\nfunction run(argv) { return grids(JSON.parse(argv[0])); }",
                            json.dumps(cases)], capture_output=True, text=True, timeout=120)
    else:
        pytest.skip("no JavaScript engine (node) here")
    assert r.returncode == 0, r.stderr[-2000:]
    assert json.loads(r.stdout) == want


# ── the press: made cards, stamping, prints, editions (CARDS.md §8.1-8.4, §10) ─────────────────────────
def _js_go(body, arg):
    """Run card.js plus `body` (which defines go(arg) -> JSON-able) in node, or JXA on a Mac."""
    lib = (ROOT / "cards" / "card.js").read_text() + "\nfunction go0(x) { RarCard.setWords(x.sdk); return go(x.arg); }\n"
    data = json.dumps({"arg": arg, "sdk": (ROOT / "rapp_sdk.py").read_text()})
    if shutil.which("node"):
        r = _node(lib + body + "\nprocess.stdout.write(JSON.stringify(go0(JSON.parse(require('fs').readFileSync(0, 'utf8')))));",
                           input=data, capture_output=True, text=True, timeout=300)
    elif sys.platform == "darwin" and shutil.which("osascript"):
        import os, tempfile
        with tempfile.TemporaryDirectory() as tmp:     # data and program go by file: argv has a size limit
            dp, pp = os.path.join(tmp, "data.json"), os.path.join(tmp, "prog.js")
            with open(dp, "w") as f:
                f.write(data)
            with open(pp, "w") as f:
                f.write(lib + body + "\nfunction run(argv) { var s = $.NSString.stringWithContentsOfFileEncodingError(argv[0], 4, null).js;"
                        " return JSON.stringify(go0(JSON.parse(s))); }")
            r = subprocess.run(["osascript", "-l", "JavaScript", pp, dp], capture_output=True, text=True, timeout=300)
    else:
        pytest.skip("no JavaScript engine (node) here")
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout)


def test_made_cards_prove_themselves_and_match_in_both_implementations():
    files = {"face.json": b'{"x":"y"}', "night_ferry_agent.py": b"print('hi')\n"}
    stamp = {"sheet": "ab" * 32, "n": "2", "of": "6", "cut": "10,20,300,420"}
    card = rc.mint("Night Ferry", "Moves a Mac's life to the next one.", "Someone", files, made="2026-12-12", stamp=stamp)
    assert card["kind"] == "made" and rc.made_seed(card) == int(card["seed"]) and not card["verified"]
    assert rc.prove_public(card, card["chant"], lambda p: files[p])
    forged = dict(card, by="Someone Else")                       # change the record: the words no longer name it
    assert not rc.prove_public(forged, card["chant"], lambda p: files[p])
    assert not rc.prove_public(card, card["chant"], lambda p: files[p] + b" ")
    js = _js_go("""function go(a) { var f = {}; Object.keys(a.files).forEach(function (p) { f[p] = RarCard.utf8(a.files[p]); });
      return RarCard.mint({ title: a.title, what: a.what, by: a.by, made: a.made, stamp: a.stamp }, f); }""",
                 {"title": "Night Ferry", "what": "Moves a Mac's life to the next one.", "by": "Someone", "made": "2026-12-12",
                  "stamp": stamp, "files": {p: b.decode() for p, b in files.items()}})
    assert js == card


def test_stamp_cuts_palettes_and_prints_are_the_same_rules_in_both_implementations():
    sheet = "5f" * 32
    cuts = [rc.stamp_cut(1536, 1024, sheet, n) for n in range(1, 13)]
    assert len({(c["x"], c["y"], c["w"]) for c in cuts}) == 12, "every card of a run is a different cut, if barely"
    for c in cuts:
        assert abs(c["w"] / c["h"] - 5 / 7) < 0.01 and c["x"] + c["w"] <= 1536 and c["y"] + c["h"] <= 1024
    rnd = random.Random(7)
    w, h = 40, 56
    px = [rnd.randrange(256) if i % 4 != 3 else 255 for i in range(w * h * 4)]
    layers = rc.prompt_layers("a ferry \u2014 night crossings", "utilities/backup", "Moving Day. Moves a Mac's whole life.",
                              at="2026-12-12T22:10Z", weather=rc.weather_words(61, 6.5))
    js = _js_go("""function go(a) {
      var cuts = []; for (var n = 1; n <= 12; n++) cuts.push(RarCard.stampCut(1536, 1024, a.sheet, n));
      return { cuts: cuts, palette: RarCard.stampPalette(a.px, a.w, a.h), prompt: RarCard.composePrompt(a.layers), wx: [RarCard.weatherWords(61, 6.5), RarCard.weatherWords(0, 7.5), RarCard.weatherWords(3), RarCard.weatherWords(42, 1), RarCard.weatherWords("x", 1)],
               prints: a.seeds.map(function (s) { return RarCard.print(s); }) }; }""",
                 {"sheet": sheet, "px": px, "w": w, "h": h, "seeds": [str(rc.public_seed("stack", "moving-day")), "1", "12345678901234567890"], "layers": layers})
    assert js["cuts"] == cuts and js["palette"] == rc.stamp_palette(px, w, h) and js["prompt"] == rc.compose_prompt(layers) and js["wx"] == [rc.weather_words(61, 6.5), rc.weather_words(0, 7.5), rc.weather_words(3, None), rc.weather_words(42, 1), rc.weather_words("x", 1)]
    assert all(41 <= p["lr"] <= 59 and 41 <= p["tb"] <= 59 or p["misprint"] == "miscut" for p in js["prints"])
    assert all(abs(c["x"] + c["w"] / 2 - 768) <= 0.03 * c["w"] and abs(c["y"] + c["h"] / 2 - 512) <= 0.03 * c["h"] for c in cuts), "every cut is the sheet's heart"


def test_a_stamped_sheet_gives_a_full_card_within_the_size_cap():
    pytest.importorskip("PIL")
    from PIL import Image
    import io
    img = Image.new("RGB", (1536, 1024))
    img.putdata([((x * 7) % 256, (y * 3) % 256, (x * y) % 256) for y in range(1024) for x in range(1536)])
    buf = io.BytesIO(); img.save(buf, "PNG")
    st = rc.stamp_sheet(buf.getvalue(), 3, 6)
    out = Image.open(io.BytesIO(st["jpeg"]))
    assert out.size == (750, 1050) and len(st["jpeg"]) <= rc.STAMP["max"]
    assert st["stamp"]["n"] == "3" and st["stamp"]["sheet"] == hashlib.sha256(buf.getvalue()).hexdigest()


def test_only_the_edition_key_can_stamp_an_edition_and_card_js_agrees():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    sk = Ed25519PrivateKey.generate()
    spki = rc._spki(sk.public_key())
    rapp, _ = rc._reference()
    rid = rapp.mint_rappid("test", "edition", spki)
    keys = [{"id": "test-key", "name": "1st", "title": "1st Edition", "rappid": rid, "spki": rc._b64u(spki)}]
    seed = str(rc.public_seed("stack", "moving-day"))
    face = _face(card="moving-day")
    face["edition"] = {"name": "1st", "key": "test-key", "sheet": "ab" * 32, "cut": "1,2,3,4"}
    face["edition"]["sig"] = rc._jws(sk, rid, rc.edition_value(seed, face))[0]
    rc.check_face(face)
    assert rc.check_edition(face, seed, keys)
    assert rapp.parse_detached_jws(face["edition"]["sig"])[0] == {"alg": "EdDSA", "b64": False, "crit": ["b64"], "kid": rid}   # rapp/1 §10
    assert not rc.check_edition(face, str(int(seed) + 1), keys), "an edition can't move to another card"
    assert not rc.check_edition(dict(face, front={"subtitle": "changed"}), seed, keys), "nor survive a changed face"
    fake = json.loads(json.dumps(face)); fake["edition"]["sig"] = rc._jws(Ed25519PrivateKey.generate(), rid, rc.edition_value(seed, fake))[0]
    assert not rc.check_edition(fake, seed, keys), "anyone else's key makes no edition"
    v = _js_go("function go(a) { return RarCard.canonical(RarCard.editionValue(a.seed, a.face)); }", {"seed": seed, "face": face})
    assert v == rapp.canonical(rc.edition_value(seed, face))


def test_the_page_pins_the_same_edition_keys_as_editions_json_and_every_published_edition_checks():
    keys = json.loads((ROOT / "cards" / "editions.json").read_text())["keys"]
    js = _js_go("function go() { return RarCard.EDITION_KEYS; }", None)
    assert [{k: x[k] for k in ("id", "name", "title", "rappid", "spki", "pq")} for x in keys] == js
    rapp, _ = rc._reference()
    assert all(rapp.rappid_parts(k["rappid"])["hash"] == rapp.Hb("rapp/1:rappid", rc.unb64url(k["spki"])) for k in keys), "rapp/1 keyed rappids"
    assert all(k.get("pq_alg") == "ML-DSA-65" for k in keys), "every edition key is quantum-safe (§8.12)"
    cards = {c["name"]: c for c in json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"]}
    for p in (ROOT / "api" / "v1" / "faces" / "first-edition").glob("*.json"):
        f = json.loads(p.read_text())
        assert rc.check_edition(f, cards[f["card"]]["seed"]), p.name
        assert "pqsig" in f["edition"], p.name + ": an edition seal is co-signed with ML-DSA-65"
        no_pq = dict(f, edition={k: v for k, v in f["edition"].items() if k != "pqsig"})
        assert not rc.check_edition(no_pq, cards[f["card"]]["seed"]), "a seal can't drop its quantum-safe half"


def test_the_press_page_is_built_and_only_reaches_the_sign_in_worker_the_trading_broker_and_the_weather():
    html = (ROOT / "cards" / "press.html").read_text()
    lib = (ROOT / "cards" / "card.js").read_text()
    assert lib in html and (ROOT / "cards" / "card.css").read_text() in html
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"', html).group(1)
    assert "connect-src 'self' https://rapp-auth.kwildfeuer.workers.dev https://0.peerjs.com wss://0.peerjs.com https://api.open-meteo.com;" in csp
    assert "unsafe" not in csp and "script-src 'sha256-" in csp
    assert 'PEERJS_SRI = "sha384-' in html, "the trading library is pinned by its hash"
    assert "history.replaceState" in html.split("function take(")[1].split("\n")[2], "a trade key leaves the address bar at once"


def test_with_artist_art_off_every_card_gets_the_same_valid_standard_front():
    cards = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"][:25]
    faces = _js_go("function go(a) { return a.map(function (c) { return RarCard.standardFace(c, null); }); }", cards)
    for c, f in zip(cards, faces):
        f = {k: v for k, v in f.items() if v is not None}
        rc.check_face(f)
        assert f["card"] == c["name"] and f["pack"] == "standard" and f["frame"] == "gilt"
    assert len({json.dumps({k: v for k, v in f.items() if k not in ("card", "front")}, sort_keys=True) for f in faces}) == 1, "one look for all"


def test_every_official_card_has_a_real_genre_and_every_prompt_has_all_seven_layers_in_order():
    g = rc.genres()
    for r in g["rules"] + [{"to": v} for v in g["fallback"].values()]:
        a, b = r["to"].split("/")
        assert b in g["list"][a]["sub"], r["to"]
    reg = {a["name"]: a for a in json.loads((ROOT / "registry.json").read_text())["agents"]}
    aud = json.loads((ROOT / "api" / "v1" / "audience" / "map.json").read_text())["map"]
    for c in json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"]:
        e = reg.get(c["name"]) or {"name": c["name"], "title": c["title"], "tags": c.get("what", "").lower().split()}
        gs = rc.genre_of(e, aud.get(c["name"], "x"), g)
        assert all(rc.genre_title(gs, g))
    assert rc.genre_of({"genre": "finance/personal", "tags": ["sales"]}, "b", g) == "finance/personal", "an agent may name its own"
    assert rc.genre_of({"tags": ["agent"], "name": "x/agents"}, "c", g) == "lifestyle/general", "'agent' never decides a genre"
    L = rc.prompt_layers("s", "business/energy", "c", at="2026-12-12T00:00Z", weather="unknown", g=g)
    p = rc.compose_prompt(L).split("\n")
    assert p[0] == rc.RAR_PROMPT and [x.split(":")[0] for x in p[1:]] == ["Series", "Genre", "Sub-genre", "This card", "Painted at", "Weather where it was painted"]
    for bad in ({k: v for k, v in L.items() if k != "weather"}, dict(L, moment="")):
        with pytest.raises(ValueError):
            rc.compose_prompt(bad)
    r = rc.time_rarity(L["moment"], L["weather"])
    face = dict(_face(), frame=r["frame"], foil=r["foil"], genre="business/energy", painted={"model": "gpt-image-2.5-flare", "layers": L})
    rc.check_face(face)
    for bad in (dict(face, genre="business/nowhere"), dict(face, painted={"model": "m", "layers": dict(L, rar="anything")})):
        with pytest.raises(ValueError):
            rc.check_face(bad)


def test_rarity_comes_from_the_moment_by_the_same_rules_in_both_implementations():
    moments = ["2026-12-12T19:18Z", "2026-12-12T19:19Z", "2026-12-12T12:21Z", "2026-12-24T00:00Z", "2027-01-09T05:07Z",
               "2027-03-03T03:03Z", "2030-06-15T23:59Z", "2026-12-12T10:01Z"]
    weathers = ["unknown", "a thunderstorm, 20°C", "snow, -3°C", "rain, 6°C"]
    cases = [[m, w] for m in moments for w in weathers]
    js = _js_go("function go(a) { return a.map(function (x) { return RarCard.timeRarity(x[0], x[1]); }); }", cases)
    assert js == [rc.time_rarity(m, w) for m, w in cases]
    assert rc.time_rarity("2027-01-09T05:07Z")["frame"] == "full" and rc.time_rarity("2027-01-09T05:08Z")["frame"] == "gilt", "odd minutes are full art"
    assert rc.time_rarity("2026-12-24T00:00Z")["tier"] == "MYTHIC"
    L = rc.prompt_layers("s", "business/energy", "c", at="2027-01-09T05:08Z", weather="unknown")
    face = dict(_face(), frame="gilt", foil="none", painted={"model": "m", "layers": L})
    rc.check_face(face)
    with pytest.raises(ValueError):
        rc.check_face(dict(face, frame="full"))   # full art can't be claimed for an even minute



def test_a_card_always_looks_perfect_and_only_an_appraisal_measures_its_print():
    seeds = [str(rc.public_seed("stack", "moving-day"))] + [str(i * 7919 + 13) for i in range(700)]
    a = _js_go("function go(s) { return s.map(function (x) { return RarCard.appraise(x); }); }", seeds)
    grades = [x["grade"] for x in a]
    assert set(grades) <= {5, 6, 7, 8, 9, 10} and 0.01 < grades.count(10) / len(grades) < 0.2, "gem mint is uncommon"
    assert any(x["misprint"] == "miscut" for x in a) and all(x["grade"] <= 8 for x in a if x["misprint"] == "miscut")
    assert len({x["cert"] for x in a}) == len(a)
    lib = (ROOT / "cards" / "card.js").read_text()
    draw = lib[lib.index("  function drawFace("):lib.index("  // ── Stamping cards out of one sheet")]
    assert "pr.dx" not in draw and "pr.misprint" not in draw and "misprint" not in draw, "nothing of the print is drawn"


def test_lenticular_cuts_and_glyphs_are_the_same_rules_in_both_implementations():
    cuts = [rc.stamp_cut(1536, 1024, "ab" * 32, n) for n in (1, 2, 3)]
    js = _js_go("function go(a) { return { l: a.map(function (c) { return RarCard.lenticularCut(1536, 1024, c); }), g: RarCard.glyphSvg(['MOSAIC', 'QUASAR']) }; }", cuts)
    assert js["l"] == [rc.lenticular_cut(1536, 1024, c) for c in cuts]
    assert all(abs(l["x"] - c["x"]) > 200 for l, c in zip(js["l"], cuts)), "the second cut is a different picture"
    assert js["g"].count("<path") == 12


def test_set_numbers_stats_and_lenticular_art_are_checked():
    f = dict(_face(), number="023/444")
    f["front"] = dict(f["front"], stats={"hp": "270", "evolves": "Basic Agent", "needs": ["AZURE_KEY"]})
    rc.check_face(f)
    for bad in (dict(f, number="23/444"), dict(f, front=dict(f["front"], stats={"hp": 270})),
                dict(f, front=dict(f["front"], stats={"evolves": "x\u0007"}))):
        with pytest.raises(ValueError):
            rc.check_face(bad)


def test_the_card_press_agent_is_pinned_to_these_exact_engine_files_and_presses_by_the_same_rules():
    src = (ROOT / "cards" / "press" / "card_press_agent.py").read_text()
    pins = dict(re.findall(r'"([^"]+)": "([0-9a-f]{64})"', src[src.index("# ── engine pins ──"):src.index("# ── end engine pins ──")]))
    assert set(pins) == set(rc.PRESS_ENGINE), "run: python cards/rar_card.py page"
    for p, h in pins.items():
        assert hashlib.sha256((ROOT / p).read_bytes()).hexdigest() == h, f"{p} changed: run python cards/rar_card.py page"
    pytest.importorskip("PIL")
    from PIL import Image
    import io
    buf = io.BytesIO(); Image.new("RGB", (1536, 1024), (40, 90, 160)).save(buf, "PNG")
    L = rc.prompt_layers("a harbor", "lifestyle/home", "Harbor Light. Keeps watch.", at="2026-12-12T12:21Z", weather="clear skies, 4°C")
    out = rc.press_run(buf.getvalue(), "Harbor Light", "Sam", "Keeps watch.", 2, "lifestyle/home", {"model": "m", "layers": L})
    assert [o[0] for o in out] == ["harbor-light-1-of-2.card.html", "harbor-light-2-of-2.card.html"]
    for _, html, card in out:
        got = rc.read_cartridge(html)
        face = json.loads(got["files"]["face.json"])
        rc.check_face(face)
        assert face["frame"] == "full" and face["foil"] == "holo" and "front" in face and "art2" in face["front"], "12:21 on 12/12: full art, mirror, lenticular"
        assert face["number"] in ("001/002", "002/002") and rc.made_seed(card) == int(card["seed"])



def test_appraisal_and_parallels_are_the_same_in_both_implementations_and_the_pop_report_is_in_step():
    seeds = [str(rc.public_seed("stack", "moving-day"))] + [str(i * 104729 + 7) for i in range(300)]
    js = _js_go("function go(s) { return s.map(function (x) { var a = RarCard.appraise(x); return [a.grade, a.cert, a.misprint]; }); }", seeds)
    assert js == [[rc.appraise(x)["grade"], rc.appraise(x)["cert"], rc.appraise(x)["misprint"]] for x in seeds]
    ms = ["2026-12-12T19:%02dZ" % m for m in range(60)]
    assert _js_go("function go(a) { return a.map(RarCard.parallelOf); }", ms) == [rc.parallel_of(m) for m in ms]
    assert [rc.parallel_of(m) for m in ("2026-01-01T00:59Z", "2026-01-01T00:07Z", "2026-01-01T00:13Z", "2026-01-01T00:14Z")] == ["BLACK", "GOLD", "SILVER", None]
    pop = json.loads((ROOT / "api" / "v1" / "pop.json").read_text())
    assert pop["pop"] == "rar-pop/1" and all(isinstance(v, str) for r in pop["cards"] for k, v in r.items() if k != "marks")



def test_proofs_ride_inside_a_card_file_and_a_forged_one_is_refused():
    from cryptography.hazmat.primitives.asymmetric import ec
    page = (ROOT / "cards" / "index.html").read_text()
    files = {"moment.txt": b"the first snow, with Sam"}
    card = rc.mint("First snow", "the first snow this year", "kw", files, made="2026-12-12")
    out = rc.cartridge(page, card, files)
    me = rc.new_key()
    auto = rc.sign_proof(me, card["seed"], "auto", {"by": "kw"})
    mom = rc.sign_proof(me, card["seed"], "moment", {"place": "Seattle", "feeling": "quiet, happy", "at": "2026-12-12T19:18Z"})
    out2 = rc.add_proofs(out, page, [auto, mom])
    got = rc.read_cartridge(out2)
    assert got["proofs"] == [auto, mom] and rc.read_cartridge(rc.add_proofs(out2, page, [auto]))["proofs"] == [auto, mom]
    for bad in (dict(auto, body={"by": "someone else"}), dict(auto, card="1"), dict(auto, kind="stats")):
        with pytest.raises(ValueError):
            rc.check_proof(bad, card["seed"])



def test_rar_cards_2_is_locked_by_its_vectors():
    want = json.loads((ROOT / "cards" / "spec" / "vectors.json").read_text())
    assert want["spec"] == "rar-cards/2"
    assert json.loads(json.dumps(rc.spec_vectors(), sort_keys=True)) == want, "a locked rule changed: that is a new version"



def test_the_browser_gives_the_locked_answers_too():
    v = json.loads((ROOT / "cards" / "spec" / "vectors.json").read_text())
    got = _js_go("""function go(v) { var o = {home: {}, cry: {}, shiny: {}, sky: {}, moon: {}, weather: {}, conditions: {}, parallel: {}};
      Object.keys(v.home).forEach(function (s) { o.home[s] = RarCard.home(s); o.cry[s] = RarCard.cry(s); o.shiny[s] = String(RarCard.shiny(s, "rappid:@local/example:abababababababababababababababababababababababababababababababab")); });
      Object.keys(v.sky).forEach(function (k) { o.sky[k] = RarCard.sky(k.split(" ")[0], k.split(" ")[1]); });
      Object.keys(v.moon).forEach(function (m) { o.moon[m] = RarCard.moon(m); o.parallel[m] = RarCard.parallelOf(m) || ""; });
      Object.keys(v.weather).forEach(function (w) { o.weather[w] = RarCard.weatherBucket(w); });
      Object.keys(v.conditions).forEach(function (k) { var c = RarCard.conditions(k.split(" ")[0], k.split(" ")[1], "light rain"); c.key = RarCard.speciesKey(c); var sp = RarCard.species(c); c.species = sp.no + " " + sp.name; o.conditions[k] = c; });
      o.rars = RarCard.RARS; o.deckSeed = RarCard.deckSeed("alaska-card", "eagle-theft");
      o.firstShiny = String(RarCard.shiny(v.shiny["first shiny seed for the example rappid"], "rappid:@local/example:abababababababababababababababababababababababababababababababab"));
      return o; }""", v)
    for k in ("home", "cry", "sky", "moon", "weather", "conditions", "parallel"):
        assert got[k] == v[k], k
    assert got["shiny"] == {s: v["shiny"][s] for s in v["home"]} and got["firstShiny"] == "true"
    assert got["rars"] == rc.rars(), "card.js carries cards/rars.json as it is"
    assert got["deckSeed"] == v["deck_seed"]["alaska-card eagle-theft"]
    ex_card = {"kind": "agent", "by": "Example", "name": "@example/night_ferry", "title": "Night Ferry Agent", "seed": "42", "files": {}}
    ex_face = {"front": {"subtitle": "The Ferryman", "type_line": "Productivity \u2014 Moving", "flavor": "\"Every Mac has a next one.\"",
                         "text": [{"keyword": "Carry", "text": "Moves a Mac's whole life to the next one, files and settings and all."}],
                         "corner": "3/5", "badges": ["1ST EDITION", "RC"], "stats": {"hp": "120", "needs": ["Moving Day"]}},
               "number": "007/444", "frame": "gilt", "foil": "shimmer"}
    more = _js_go("""function go(a) { var o = {ar: {}, wear: {}};
      Object.keys(a.v.ar_scene).forEach(function (s) { o.ar[s] = RarCard.arScene(s); });
      Object.keys(a.v.wear).forEach(function (n) { o.wear[n] = RarCard.wear([{ kind: "game-used", body: { passed: n } }]); });
      o.ascii = { "night ferry": RarCard.asciiCard(a.c, a.f), "night ferry, no face": RarCard.asciiCard(a.c) };
      o.fp = { "night ferry": RarCard.fingerprint(a.c, a.f), "night ferry, no face": RarCard.fingerprint(a.c) };
      o.csp = RarCard.LIVE_CSP; return o; }""", {"v": v, "c": ex_card, "f": ex_face})
    assert more["ar"] == v["ar_scene"] and more["wear"] == v["wear"] and more["ascii"] == v["ascii"]
    assert more["fp"] == v["fingerprint"] and more["csp"] == v["live_csp"]
    seen = {rc.species(dict(world=w, sky=a, moon=b, weather=x))["no"] for w in ("earth", "mars", "simulation") for a in ("dawn", "day", "dusk", "night")
            for b in ("new", "waxing", "full", "waning") for x in ("storm", "snow", "rain", "fog", "cloud", "clear", "unknown")}
    assert seen == {"%03d" % i for i in range(1, 337)}, "336 species, each once"


def test_the_sample_eggs_are_at_their_locked_addresses_in_python_and_the_browser():
    """§8.14: an egg's rapp/1 address is what a face pins. Another reader must find the sample eggs at these."""
    rapp, _ = rc._reference()
    v = json.loads((ROOT / "cards" / "spec" / "vectors.json").read_text())["egg"]
    assert sorted(v) == ["sample-3d.egg", "sample.egg"]
    eggs = {n: (ROOT / "cards" / "eggs" / n).read_bytes() for n in v}
    assert {n: rapp.egg_address(rapp.read_egg(b)[0]) for n, b in eggs.items()} == v
    sample = json.loads((ROOT / "cards" / "eggs" / "sample.json").read_text())
    assert {sample[k]["file"].split("/")[-1]: sample[k]["egg_hash"] for k in ("egg", "egg3d")} == v, "sample.json pins the same eggs"
    got = _js_go("""function go(a) { var o = {};
      Object.keys(a).forEach(function (n) { o[n] = RarCard.readEgg(RarCard.unb64url(a[n])).eggHash; });
      return o; }""", {n: _b64u(b) for n, b in eggs.items()})
    assert got == v


def test_the_base_card_is_howards_alaska_card_and_his_page_carries_its_deck():
    from cryptography.hazmat.primitives.asymmetric import ec
    d = json.loads((ROOT / "cards" / "decks" / "alaska-card" / "deck.json").read_text())
    assert rc.check_deck(d) is d and len(d["cards"]) == 34
    idx = json.loads((ROOT / "cards" / "decks" / "index.json").read_text())
    assert idx["decks"]["alaska-card"]["set"] == "preprint" and idx["sets"][0] == dict(idx["sets"][0], set="preprint", order="0")
    assert rc.deck_in_page((ROOT / "cards" / "decks" / "alaska-card" / "index.html").read_text()) == d
    assert rc.claim_link(d, "eagle-theft") == "https://blazingbeard.github.io/alaskacard/?c=eagle-theft"   # his printed QR contract
    assert rc.cred(d, ["stepped-ashore"])["rank"] == "Cheechako" and rc.cred(d, [c["id"] for c in d["cards"]])["rank"] == "Southeast Legend"
    bare = {"deck": "rar-deck/1", "id": "x", "title": "X", "by": "me", "place": "here", "claim": "https://e.example/?c=", "series": {"one": "One"},
            "tiers": ["common"], "ranks": [["0", "New"]], "back": [], "cards": [{"id": "a", "title": "A", "line": "Do it.", "tier": "common", "points": "1", "series": "one"}]}
    assert rc.check_deck(bare)   # the base needs nothing else
    for bad in (dict(bare, place=""), dict(bare, claim="http://e.example/?c="), dict(bare, ranks=[["5", "x"]]),
                dict(bare, cards=[dict(bare["cards"][0], tier="shiny")]), dict(bare, cards=[dict(bare["cards"][0], points=5)])):
        with pytest.raises(ValueError):
            rc.check_deck(bad)
    seed = rc.deck_seed("alaska-card", "storm-kayak")
    me, friend = rc.new_key(), rc.new_key(pq=False)
    e = rc.sign_proof(me, seed, "earned", {"deck": "alaska-card", "id": "storm-kayak", "at": "2026-12-12T19:18Z"})
    w = rc.sign_proof(friend, seed, "witness", {"deck": "alaska-card", "id": "storm-kayak", "at": "2026-12-12T19:18Z"})
    assert rc.check_proof(e, seed) and rc.check_proof(w, seed) and e["rappid"] != w["rappid"]



def test_a_post_is_a_base_card_in_a_persons_own_deck():
    d = rc.new_deck("Sam's cards", "Sam", "Seattle", "https://kody-w.github.io/RAR/cards/deck.html#c=")
    d = rc.post(d, "First snow of the year, and the dog lost his mind.", at="2026-12-12T19:18Z")
    d = rc.post(d, "Second take.", at="2026-12-12T19:18Z", series="winter")
    assert [c["id"] for c in d["cards"]][-2:] == ["2026-12-12t19-18z", "2026-12-12t19-18z-2"] and d["series"]["winter"] == "Winter"
    assert rc.check_deck(d) and d["cards"][-1]["points"] == "0" and d["cards"][-1]["tier"] == "common"
    with pytest.raises(ValueError):
        rc.post(d, "x" * 281)



def test_a_sealed_pack_proves_its_contents_and_whether_it_was_ripped():
    from cryptography.hazmat.primitives.asymmetric import ec
    sender, me, them = (rc.new_key() for _ in range(3))
    d = json.loads((ROOT / "cards" / "decks" / "alaska-card" / "deck.json").read_text())
    pk, key = rc.make_pack(sender, "A pack from Ketchikan", d["cards"][:5], to=me["rappid"])
    assert rc.pack_status(pk) == {"status": "sealed"} and key not in json.dumps(pk)
    with pytest.raises(ValueError):
        rc.rip_request(them, pk)                                   # sealed to someone else
    req = rc.rip_request(me, pk)
    receipt = rc.release(sender, pk, req, key)
    assert rc.rip(pk, receipt) == d["cards"][:5]
    assert rc.pack_status(pk, [receipt])["status"] == "ripped" and rc.pack_status(pk, [receipt])["by"] == me["rappid"]
    with pytest.raises(ValueError):
        rc.release(them, pk, req, key)                             # only the sender releases
    with pytest.raises(ValueError):
        rc.rip(pk, dict(receipt, key=rc._b64u(bytes(32))))        # a forged receipt doesn't check
    swapped = dict(pk, count="6")
    with pytest.raises(ValueError):
        rc.check_pack(swapped)                                     # changed after sealing



def test_every_signature_is_rapp1_with_one_eternal_rappid_and_a_quantum_safe_half():
    rapp, _ = rc._reference()
    k = rc.new_key()
    seed = rc.deck_seed("alaska-card", "storm-kayak")
    body = {"deck": "alaska-card", "id": "storm-kayak", "at": "2026-12-12T19:18Z"}
    p = rc.sign_proof(k, seed, "earned", body)
    # rapp/1: a §6.2 keyed rappid, and a §10 detached JWS the reference itself verifies
    assert rapp.rappid_valid(p["rappid"]) and p["rappid"].startswith("rappid:@local/holder:")
    assert rapp.verify_detached_jws(rc._unsigned(p), p["sig"], rc.unb64url(p["spki"]), expected_kid=p["rappid"]) == (True, "ok")
    assert rc.check_proof(p, seed) and rc.quantum_safe(p)
    # eternal: the same key reuses its stored rappid, and adding the quantum-safe half doesn't change it
    again = rc.holder(k["ec"], None, rappid=k["rappid"])
    assert again["rappid"] == k["rappid"] == rc.sign_proof(again, seed, "earned", body)["rappid"]
    with pytest.raises(ValueError):
        rc.holder(rc.new_key()["ec"], rappid=k["rappid"])                      # a rappid belongs to one key
    # both halves must check
    other = rc.new_key()
    with pytest.raises(ValueError):
        rc.check_proof(dict(p, pqsig=rc.sign_proof(dict(k, pq=other["pq"]), seed, "earned", body)["pqsig"]), seed)
    with pytest.raises(ValueError):
        rc.check_proof({x: v for x, v in p.items() if x != "pqsig"}, seed)      # can't drop its ML-DSA half
    with pytest.raises(ValueError):
        rc.check_proof(dict(p, pq=other["pq"] and rc._identity(other)["pq"]), seed)   # nor swap the ML-DSA key
    plain = rc.sign_proof(rc.holder(k["ec"], None, rappid=k["rappid"]), seed, "earned", body)
    assert rc.check_proof(plain, seed) and not rc.quantum_safe(plain)        # rapp/1 alone still reads, not quantum-safe
    pk, key = rc.make_pack(k, "pq pack", [{"id": "a"}])
    assert rc.quantum_safe(pk) and rc.rip(pk, rc.release(k, pk, rc.rip_request(other, pk), key)) == [{"id": "a"}]
    assert not any("rappid:v" in json.dumps(x) for x in (p, pk))              # no legacy form (rapp/1 §11)


def test_a_quantum_safe_seal_needs_both_keys_and_old_seals_still_open():
    priv, pub = rc.keypair()
    _, kem_pub = rc.kem_keys(priv)
    path, content = "cards/abc/20261212T000000Z.sealed", b"an egg" * 50
    blob = rc.seal(pub, path, {"kind": "egg"}, content, kem_pub=kem_pub)
    assert blob[:3] == b"RC3" and rc.open_sealed(priv, path, blob) == ({"kind": "egg"}, content)
    other, _ = rc.keypair()
    for bad in ((other, path, blob), (priv, "cards/abc/moved.sealed", blob), (priv, path, blob[:-1] + bytes([blob[-1] ^ 1]))):
        with pytest.raises(Exception):
            rc.open_sealed(*bad)
    old = rc.seal(pub, path, {"kind": "egg"}, content)
    assert old[:3] == b"RC2" and rc.open_sealed(priv, path, old)[1] == content
    assert rc.kem_keys(priv)[1] == kem_pub, "the ML-KEM key comes from the card's secret: nothing new to keep"



def test_the_set_page_shows_the_preprint_then_the_1st_edition_and_reaches_only_its_own_site():
    html = (ROOT / "cards" / "set.html").read_text()
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"', html).group(1)
    assert "connect-src 'self'" in csp and "https:" not in csp
    assert '<script src="card.js"></script>' in html and "decks/alaska-card/deck.json" in html
    assert html.index('id="preprint"') < html.index('id="first-edition"')
    assert "api/v1/faces/first-edition/" in html and "R.drawFace(" in html   # every face drawn by card.js, which checks its seal



def test_the_ascii_card_is_the_same_in_python_and_the_browser_and_fits_a_terminal():
    cat = {c["name"]: c for c in json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"]}
    cases = []
    for p in sorted((ROOT / "api" / "v1" / "faces" / "first-edition").glob("*.json"))[:3] + sorted((ROOT / "api" / "v1" / "faces" / "holo").glob("*.json"))[:3]:
        f = json.loads(p.read_text()); cases.append((cat[f["card"]], f))
    cases.append((next(iter(cat.values())), None))                         # a card with no face
    js = _js_go("function go(a) { return a.map(function (x) { return RarCard.asciiCard(x[0], x[1]); }); }", [[c, f] for c, f in cases])
    for (c, f), got in zip(cases, js):
        want = rc.ascii_card(c, f)
        assert got == want, c["name"]
        assert all(len(line) == rc.ASCII_W + 4 for line in want.split("\n")), "every line is the same width"
        assert c["title"][:20] in want


SAMPLE = ROOT / "cards" / "eggs"


def _sample():
    d = json.loads((SAMPLE / "sample.json").read_text())
    assert d["record"]["name"] == d["card"]      # the card as it was when the eggs were laid: its agent moves on
    return d["record"], d["egg"], (SAMPLE / "sample.egg").read_bytes()


def _b64u(b):
    import base64
    return base64.urlsafe_b64encode(b).decode().rstrip("=")


def test_a_cards_egg_is_a_rapp1_rapplication_holding_its_own_agent_its_face_and_its_models(tmp_path):
    rapp, _ = rc._reference()
    card, ref, blob = _sample()
    assert rapp.verify_egg_static(blob)[0]
    man, files = rc.check_card_egg(blob, card, ref)
    assert man["variant"] == "rapplication" and rapp.egg_address(man) == ref["egg_hash"]
    assert set(files) == {"agent.py", "rappid.json", "ui.html", "models/shard.glb", "models/shard.lite.glb"}
    assert json.loads(files["rappid.json"])["rappid"] == man["rappid"] and rapp.rappid_valid(man["rappid"])
    for p, b in _files(card).items():
        (tmp_path / p).parent.mkdir(parents=True)
        (tmp_path / p).write_bytes(b)
    again = rc.card_egg(card, files["ui.html"], man["rappid"], man["created_utc"],
                        {"shard.glb": files["models/shard.glb"], "shard.lite.glb": files["models/shard.lite.glb"]}, root=tmp_path)
    assert again == blob, "the same card, face and models lay the same egg, byte for byte"
    face = json.loads(sorted((ROOT / "api" / "v1" / "faces" / "holo").glob("*.json"))[0].read_text())
    rc.check_face(dict(face, egg=ref))                                   # a face pins it; an edition signs the face
    for bad in (dict(ref, file="https://x.example/a.egg"), dict(ref, file="eggs/../a.egg"), dict(ref, size_cm=12),
                dict(ref, extra="1"), {k: v for k, v in ref.items() if k != "egg_hash"}):
        with pytest.raises(ValueError):
            rc.check_egg_ref(bad)
    with pytest.raises(ValueError):
        rc.check_card_egg(blob, card, dict(ref, egg_hash="00" * 32))     # not the egg the face pinned
    with pytest.raises(ValueError):
        rc.check_card_egg(blob, dict(card, name="@kody-w/someone_else"))  # another card's egg
    other = rapp.pack_egg("rapplication", man["rappid"], man["created_utc"], dict(files, **{"agent.py": b"print('not this card')\n"}), man["payload"])
    with pytest.raises(ValueError):
        rc.check_card_egg(other, card)                                    # it must hold the card's own agent
    import struct
    glb = files["models/shard.glb"]; n = struct.unpack_from("<I", glb, 12)[0]
    g = json.loads(glb[20:20 + n]); g["images"] = [{"uri": "https://x.example/t.png"}]
    js = json.dumps(g).encode(); js += b" " * (-len(js) % 4); rest = glb[20 + n:]
    evil = b"glTF" + struct.pack("<II", 2, 20 + len(js) + len(rest)) + struct.pack("<II", len(js), 0x4E4F534A) + js + rest
    with pytest.raises(ValueError):
        rc.card_egg(card, files["ui.html"], man["rappid"], man["created_utc"], {"evil.glb": evil})   # a model that would fetch
    tampered = bytearray(blob); k = blob.index(b"RAR's sample live face"); tampered[k] ^= 1
    assert not rapp.verify_egg_static(bytes(tampered))[0]
    out = _js_go("""function go(a) {
        var b = RarCard.unb64url(a.egg), t = RarCard.unb64url(a.bad), e = RarCard.checkCardEgg(b, a.card, a.ref), r = [e.eggHash, Object.keys(e.files).sort()];
        try { RarCard.readEgg(t); r.push("took"); } catch (x) { r.push("refused"); }
        try { RarCard.checkCardEgg(b, a.card, { egg_hash: "00" }); r.push("took"); } catch (x) { r.push("refused"); }
        var o = { still: true, neighbors: ["7"] }, A = function (m) { return RarCard.faceAnswer(e, m, a.card, null, o); };
        var init = A({ jsonrpc: "2.0", id: 1, method: "ui/initialize", params: { protocolVersion: "2026-01-26" } });
        var told = A({ jsonrpc: "2.0", method: "ui/notifications/initialized" });
        var glb = A({ jsonrpc: "2.0", id: 2, method: "resources/read", params: { uri: "rar-egg:///models/shard.lite.glb" } });
        var agent = A({ jsonrpc: "2.0", id: 3, method: "resources/read", params: { uri: "rar-egg:///agent.py" } });
        var run = A({ jsonrpc: "2.0", id: 4, method: "tools/call", params: { name: "x" } });
        r.push(told.params.structuredContent.files, told.method, told.params.structuredContent.rar, init.result.hostInfo.name,
               glb.result.contents[0].mimeType, glb.result.contents[0].blob === RarCard.b64(e.files["models/shard.lite.glb"]),
               agent.error.code, run.error.code, A({ hello: 1 }));
        var nul = A({ jsonrpc: "2.0", id: null, method: "tools/call" });   // JSON-RPC 2.0: an id of null is still a request
        var odd = RarCard.faceAnswer({ files: { "\\ud83d\\ude00.txt": new Uint8Array(1), "\\ufffd.txt": new Uint8Array(1), "agent.py": new Uint8Array(1) } },
                                     { jsonrpc: "2.0", method: "ui/notifications/initialized" }, a.card, null, o);
        r.push(nul && nul.error.code, nul && nul.id, odd.params.structuredContent.files);   // the egg's order: UTF-8 bytes
        return r; }""", {"egg": _b64u(blob), "bad": _b64u(bytes(tampered)), "card": card, "ref": ref})
    assert out[0] == ref["egg_hash"] and out[1] == sorted(files) and out[2:4] == ["refused", "refused"]
    # the face is an MCP App: it starts, is told its card, reads its egg's files; never the agent, never a tool call
    assert out[4] == ["models/shard.glb", "models/shard.lite.glb", "ui.html"] and out[5] == "ui/notifications/tool-result"
    assert out[6] == {"v": "1", "seed": card["seed"], "title": card["title"], "wear": 0, "moment": "", "still": True, "neighbors": ["7"]}
    assert out[7:13] == ["RAR cards", "model/gltf-binary", True, -32602, -32601, None]
    assert out[13:15] == [-32601, None] and out[15] == ["\ufffd.txt", "\U0001F600.txt"]


def _egg_verdict(blob, card, ref):
    try:
        man, _ = rc.check_card_egg(blob, card, ref)
    except Exception as e:      # noqa: BLE001 - every refusal is a verdict, whatever raised it
        return str(e)
    return "ok " + rc._reference()[0].egg_address(man)


def _restored_crc(blob, path):
    """`blob` with the CRC-32 of entry `path` set to what its octets now are, in both headers: a tamper a ZIP reader misses."""
    import struct
    import zlib
    b = bytearray(blob)
    name = path.encode()
    at = struct.unpack_from("<I", b, len(b) - 6)[0]                 # the central directory, from the end record
    while at >= 0:
        n, x, c = struct.unpack_from("<HHH", b, at + 28)
        if bytes(b[at + 46:at + 46 + n]) == name:
            off, size = struct.unpack_from("<I", b, at + 42)[0], struct.unpack_from("<I", b, at + 24)[0]
            crc = zlib.crc32(bytes(b[off + 30 + n:off + 30 + n + size])) & 0xFFFFFFFF
            struct.pack_into("<I", b, at + 16, crc)
            struct.pack_into("<I", b, off + 14, crc)
            return bytes(b)
        at = b.find(b"PK\x01\x02", at + 46 + n + x + c)
    raise KeyError(path)


def test_a_cards_egg_is_refused_for_the_same_reasons_in_python_and_the_browser():
    """card.js checkCardEgg (readEgg under it) walks the stored ZIP itself and gives check_card_egg's verdict, reason
    for reason: a good egg; a tampered file (caught by its CRC-32, and by its rapp/1 hash when the CRC is patched to
    match); a wrong pin; another card's egg; an egg without the card's own agent; a model that fetches."""
    import io
    import struct
    import zipfile
    rapp, _ = rc._reference()
    card, ref, blob = _sample()
    man, files = rapp.read_egg(blob)
    pack = lambda fs, payload=None: rapp.pack_egg("rapplication", man["rappid"], man["created_utc"], fs, payload or man["payload"])  # noqa: E731
    k = blob.index(b"RAR's sample live face")
    flipped = bytearray(blob); flipped[k] ^= 1; flipped = bytes(flipped)
    glb = files["models/shard.glb"]; n = struct.unpack_from("<I", glb, 12)[0]
    g = json.loads(glb[20:20 + n]); g["images"] = [{"uri": "https://x.example/t.png"}]
    js = json.dumps(g).encode(); js += b" " * (-len(js) % 4); rest = glb[20 + n:]
    evil = b"glTF" + struct.pack("<II", 2, 20 + len(js) + len(rest)) + struct.pack("<II", len(js), 0x4E4F534A) + js + rest
    deflated = io.BytesIO()
    with zipfile.ZipFile(deflated, "w", zipfile.ZIP_DEFLATED) as z:
        for name, b in [("manifest.json", rapp.canonical(man).encode())] + list(files.items()):
            z.writestr(name, b)
    no_agent = {p: b for p, b in files.items() if p != "agent.py"}
    bare = dict(man, contents=rapp._egg_contents(no_agent))           # pack_egg won't lay it, so lay it by hand
    no_agent = rapp._zip_pack([("manifest.json", rapp.canonical(bare).encode())] + [(c["path"], no_agent[c["path"]]) for c in bare["contents"]])
    cases = [
        ("good", blob, ref),
        ("good, no pin", blob, None),
        ("tampered ui.html", flipped, ref),
        ("tampered ui.html, CRC patched", _restored_crc(flipped, "ui.html"), ref),
        ("wrong pin", blob, dict(ref, egg_hash="00" * 32)),
        ("another card's egg", pack(files, {"rar": {"card": "@kody-w/someone_else", "seed": card["seed"]}}), None),
        ("not the card's agent", pack(dict(files, **{"agent.py": b"print('not this card')\n"})), None),
        ("no agent at all", no_agent, None),
        ("a model that fetches", pack(dict(files, **{"models/evil.glb": evil})), None),
        ("deflated", deflated.getvalue(), None),
        ("a byte past the end", blob + b"\0", None),
        ("not a ZIP's end", b"PK hello", None),
        ("not JSON", b"hello", None),     # the parser's own words differ (json.loads, JSON.parse): only its step is held
    ]
    want = [_egg_verdict(b, card, r) for _, b, r in cases]
    assert want[0] == want[1] == "ok " + ref["egg_hash"]
    assert want[2:9] == [
        "not a rapp/1 egg (parse: ZIP entry CRC-32 mismatch)",
        "not a rapp/1 egg (§5: content hash mismatch: ui.html)",
        "not the egg this face signed",
        "a card's egg is a rapplication egg naming its card",
        "a card's egg holds the card's own agent, byte for byte",
        "not a rapp/1 egg (§9.2: rapplication MUST have exactly one root agent.py)",
        "a card's model holds all its images inside it: no uri"]
    assert all(not w.startswith("ok") for w in want[2:])
    got = _js_go("""function go(a) { return a.cases.map(function (c) {
        try { return "ok " + RarCard.checkCardEgg(RarCard.unb64url(c[0]), a.card, c[1]).eggHash; } catch (x) { return x.message; } }); }""",
                 {"card": card, "cases": [[_b64u(b), r] for _, b, r in cases]})
    assert want[-1].startswith("not a rapp/1 egg (parse: ") and got[-1].startswith("not a rapp/1 egg (parse: ")
    assert dict(zip([c[0] for c in cases[:-1]], got)) == dict(zip([c[0] for c in cases[:-1]], want[:-1]))


def test_a_cards_egg_carrying_three_js_is_held_to_the_pinned_copy_the_same_in_python_and_the_browser():
    rapp, _ = rc._reference()
    card, _, _ = _sample()
    ref = json.loads((SAMPLE / "sample.json").read_text())["egg3d"]
    blob = (SAMPLE / "sample-3d.egg").read_bytes()
    man, files = rapp.read_egg(blob)
    assert json.loads((ROOT / "cards" / "vendor" / "three" / "PINS.json").read_text())["files"] == \
        json.loads(re.search(r"var THREE_PINS = (\{[^}]*\})", (ROOT / "cards" / "card.js").read_text()).group(1)), "card.js pins the same three.js"
    changed = dict(files, **{"lib/three/LICENSE": files["lib/three/LICENSE"] + b"\n"})
    short = {p: b for p, b in files.items() if p != "lib/three/LICENSE"}
    cases = [("good", blob, ref)] + [(name, rapp.pack_egg("rapplication", man["rappid"], man["created_utc"], fs, man["payload"]), None)
                                     for name, fs in (("three.js changed", changed), ("three.js not whole", short))]
    want = [_egg_verdict(b, card, r) for _, b, r in cases]
    assert want == ["ok " + ref["egg_hash"]] + ["a face that carries three.js carries the pinned copy, whole (cards/vendor/three)"] * 2
    got = _js_go("""function go(a) { return a.cases.map(function (c) {
        try { return "ok " + RarCard.checkCardEgg(RarCard.unb64url(c[0]), a.card, c[1]).eggHash; } catch (x) { return x.message; } }); }""",
                 {"card": card, "cases": [[_b64u(b), r] for _, b, r in cases]})
    assert got == want


# ── Hostile eggs and models, laid by hand (a producer would refuse to lay them), checked the same way in both readers.
def _zip_stored(entries):
    """[(name, bytes)] -> a §9.1 stored ZIP, written field by field, with no check of what it holds."""
    import struct
    import zlib
    out, central = b"", b""
    for name, data in entries:
        nb = name.encode("utf-8")
        crc = zlib.crc32(data) & 0xFFFFFFFF
        off = len(out)
        out += struct.pack("<IHHHHHIIIHH", 0x04034b50, 20, 0x0800, 0, 0, 0x0021, crc, len(data), len(data), len(nb), 0) + nb + data
        central += struct.pack("<IHHHHHHIIIHHHHHII", 0x02014b50, 20, 20, 0x0800, 0, 0, 0x0021, crc, len(data), len(data), len(nb),
                               0, 0, 0, 0, 0, off) + nb
    return out + central + struct.pack("<IHHHHIIH", 0x06054b50, 0, 0, len(entries), len(entries), len(central), len(out), 0)


def _hand_egg(models=None, payload=None, rappid_json=None):
    """The sample card's egg, laid by hand: these models (in place of its own), payload JSON text, rappid.json bytes."""
    rapp, _ = rc._reference()
    card, _, blob = _sample()
    man, files = rapp.read_egg(blob)
    fs = {p: b for p, b in files.items() if not p.startswith("models/")} if models is not None else dict(files)
    fs.update({"models/" + n: b for n, b in (models or {}).items()})
    if rappid_json is not None:
        fs["rappid.json"] = rappid_json
    fs = dict(sorted(fs.items(), key=lambda kv: kv[0].encode()))
    contents = ",".join('{"hash":"%s","path":%s}' % (rapp.Hb("rapp/1:egg", b), json.dumps(p)) for p, b in fs.items())
    mb = ('{"contents":[%s],"created_utc":"%s","payload":%s,"rappid":"%s","schema":"rapp/1-egg","sig":null,"variant":"rapplication"}'
          % (contents, man["created_utc"], payload if payload is not None else rapp.canonical(man["payload"]), man["rappid"])).encode()
    return card, _zip_stored([("manifest.json", mb)] + list(fs.items()))


def _glb(chunks, bin_=b""):
    """A GLB of these JSON chunks (bytes), in order, then a BIN chunk if any."""
    import struct
    body = b""
    for js in chunks:
        js += b" " * (-len(js) % 4)
        body += struct.pack("<II", len(js), 0x4E4F534A) + js
    if bin_:
        bin_ += b"\0" * (-len(bin_) % 4)
        body += struct.pack("<II", len(bin_), 0x004E4942) + bin_
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body


def _verdicts(cases, card):
    """[(name, egg, ref)] -> ({name: check_card_egg's verdict}, {name: card.js checkCardEgg's}). Python refuses with ValueError only."""
    py = {}
    for name, blob, ref in cases:
        try:
            man, _ = rc.check_card_egg(blob, card, ref)
            py[name] = "ok " + rc._reference()[0].egg_address(man)
        except ValueError as e:
            py[name] = str(e)
    js = _js_go("""function go(a) { return a.cases.map(function (c) {
        try { return "ok " + RarCard.checkCardEgg(RarCard.unb64url(c[0]), a.card, c[1]).eggHash; } catch (x) { return x.message; } }); }""",
                {"card": card, "cases": [[_b64u(b), r] for _, b, r in cases]})
    return py, dict(zip([c[0] for c in cases], js))


def test_a_cards_model_is_read_whole_so_a_second_json_chunk_is_refused_the_same_in_python_and_the_browser():
    """three.js's GLTFLoader keeps a GLB's LAST JSON chunk. A reader that checked only the first would pass a model
    whose second chunk names a buffer by uri, and the page would fetch it. Both readers walk every chunk: one JSON,
    then at most one BIN, each a multiple of 4 bytes and inside the file, nothing after."""
    import struct
    rapp, _ = rc._reference()
    card, ref, blob = _sample()
    _, files = rapp.read_egg(blob)
    full = files["models/shard.glb"]
    n = struct.unpack_from("<I", full, 12)[0]
    g = json.loads(full[20:20 + n]); bin_ = full[28 + n:]
    sneak = json.loads(json.dumps(g)); sneak["buffers"] = [{"uri": "probe.bin", "byteLength": len(bin_)}]
    one, two = json.dumps(g).encode(), json.dumps(sneak).encode()

    def relen(b):
        return b[:8] + struct.pack("<I", len(b)) + b[12:]
    bin_first = b"glTF" + struct.pack("<II", 2, 12 + 8 + len(bin_)) + struct.pack("<II", len(bin_), 0x004E4942) + bin_
    odd = _glb([one], bin_)
    odd = odd[:20 + len(one) + (-len(one) % 4)] + struct.pack("<I", len(bin_) + 1) + odd[24 + len(one) + (-len(one) % 4):] + b"\0\0\0"
    models = {
        "second JSON chunk": _glb([one, two], bin_),
        "second JSON chunk, no BIN": _glb([one, two]),
        "JSON, BIN, then JSON": relen(_glb([one], bin_) + _glb([two])[12:]),
        "BIN first": bin_first,
        "a third chunk": relen(_glb([one], bin_) + struct.pack("<II", 4, 0x12345678) + b"\0" * 4),
        "4 bytes after": relen(_glb([one], bin_) + b"\0" * 4),
        "a chunk past the end": _glb([one], bin_)[:-4],
        "a chunk not a multiple of 4": relen(odd),
    }
    cases = [("good", blob, ref)] + [(k, _hand_egg(models={"shard.glb": v})[1], None) for k, v in models.items()]
    py, js = _verdicts(cases, card)
    assert py["good"] == "ok " + ref["egg_hash"], "the sample's address is unchanged"
    assert {k: v for k, v in py.items() if k != "good"} == {
        "second JSON chunk": "a GLB is one JSON chunk, then at most one BIN chunk: nothing else",
        "second JSON chunk, no BIN": "a GLB is one JSON chunk, then at most one BIN chunk: nothing else",
        "JSON, BIN, then JSON": "a GLB is one JSON chunk, then at most one BIN chunk: nothing else",
        "BIN first": "a GLB starts with its JSON",
        "a third chunk": "a GLB is one JSON chunk, then at most one BIN chunk: nothing else",
        "4 bytes after": "a GLB is its chunks, whole, and nothing after them",
        "a chunk past the end": "a GLB is glTF 2.0, and its length is its own",
        "a chunk not a multiple of 4": "a GLB is its chunks, whole, and nothing after them",
    }
    assert js == py
    with pytest.raises(ValueError, match="a GLB is its chunks"):
        rc.check_glb(relen(_glb([one], bin_)[:-4]))                         # a BIN chunk that runs past the file's end
    for name in ("sample.egg", "sample-3d.egg"):                           # the eggs RAR ships still pass, at the same addresses
        man, _ = rc.check_card_egg((SAMPLE / name).read_bytes(), card)
        assert rapp.egg_address(man) == json.loads((SAMPLE / "sample.json").read_text())["egg" if name == "sample.egg" else "egg3d"]["egg_hash"]


def test_a_malformed_gltf_json_is_refused_the_same_in_python_and_the_browser():
    """buffers and images, when present, are lists of objects; "has a uri" means the member uri; NaN and the
    infinities aren't JSON. Python refuses with ValueError, never TypeError, and card.js with the same words."""
    card, _, _ = _sample()
    A = '"asset":{"version":"2.0"}'
    rows = {
        "buffers: null": '{%s,"buffers":null}' % A, "images: false": '{%s,"images":false}' % A, "buffers: 0": '{%s,"buffers":0}' % A,
        'images: ["uri"]': '{%s,"images":["uri"]}' % A, 'buffers: [["uri"]]': '{%s,"buffers":[["uri"]]}' % A,
        'images: ["security"]': '{%s,"images":["security"]}' % A, "buffers: {}": '{%s,"buffers":{}}' % A,
        'buffers: "abc"': '{%s,"buffers":"abc"}' % A, "images: [null]": '{%s,"images":[null]}' % A,
        "NaN": '{%s,"extras":NaN}' % A, "Infinity": '{%s,"extras":Infinity}' % A, "-Infinity": '{%s,"extras":-Infinity}' % A,
        "not JSON": '{%s,' % A, "a list": '[1]', "asset: 2": '{"asset":2}', "asset.version 2": '{"asset":{"version":2}}',
        "buffers: []": '{%s,"buffers":[]}' % A, "a buffer with a uri": '{%s,"buffers":[{"uri":"x.bin","byteLength":4}]}' % A,
        "an image with a uri": '{%s,"images":[{"uri":"data:,"}]}' % A, "a buffer without": '{%s,"buffers":[{"byteLength":4}]}' % A,
    }
    cases = [(k, _hand_egg(models={"m.glb": _glb([v.encode()])})[1], None) for k, v in rows.items()]
    py, js = _verdicts(cases, card)
    listed = "a card's model's %s are a list of objects"
    assert py == dict(py, **{
        "buffers: null": listed % "buffers", "images: false": listed % "images", "buffers: 0": listed % "buffers",
        'images: ["uri"]': listed % "images", 'buffers: [["uri"]]': listed % "buffers", 'images: ["security"]': listed % "images",
        "buffers: {}": listed % "buffers", 'buffers: "abc"': listed % "buffers", "images: [null]": listed % "images",
        "NaN": "a GLB's JSON chunk is not JSON", "Infinity": "a GLB's JSON chunk is not JSON", "-Infinity": "a GLB's JSON chunk is not JSON",
        "not JSON": "a GLB's JSON chunk is not JSON", "a list": "glTF 2.0 only", "asset: 2": "glTF 2.0 only", "asset.version 2": "glTF 2.0 only",
        "a buffer with a uri": "a card's model holds all its buffers inside it: no uri",
        "an image with a uri": "a card's model holds all its images inside it: no uri"})
    assert py["buffers: []"].startswith("ok ") and py["a buffer without"].startswith("ok ")
    assert js == py


def test_a_models_json_is_bounded_before_it_is_parsed_so_python_and_the_browser_agree():
    """Python's json recurses (about 1000 levels) and refuses integers over 4300 digits; JSON.parse does neither.
    So both scan first: nesting at most 64, number tokens at most 100 characters, brackets in strings not counted."""
    card, _, _ = _sample()
    A = '"asset":{"version":"2.0"}'
    deep = lambda n: '{%s,"extras":%s1%s}' % (A, "[" * n, "]" * n)
    rows = {
        "nested 63 (64 with the root)": deep(63), "nested 64": deep(64), "nested 1200": deep(1200), "nested 3000": deep(3000),
        "number of 100 characters": '{%s,"extras":%s}' % (A, "1" * 100), "number of 101": '{%s,"extras":%s}' % (A, "1" * 101),
        "integer of 5000 digits": '{%s,"extras":%s}' % (A, "7" * 5000),
        "brackets inside a string": '{%s,"extras":"%s"}' % (A, "[{" * 500),
        "an escaped quote, then brackets in the string": '{%s,"extras":"\\"%s"}' % (A, "[" * 200),
        "a long string of digits": '{%s,"extras":"%s"}' % (A, "9" * 500),
    }
    cases = [(k, _hand_egg(models={"m.glb": _glb([v.encode()])})[1], None) for k, v in rows.items()]
    py, js = _verdicts(cases, card)
    bounded = "a GLB's JSON nests at most 64 deep, with numbers of at most 100 characters"
    for k in ("nested 64", "nested 1200", "nested 3000", "number of 101", "integer of 5000 digits"):
        assert py[k] == bounded, (k, py[k])
    for k in ("nested 63 (64 with the root)", "number of 100 characters", "brackets inside a string",
              "an escaped quote, then brackets in the string", "a long string of digits"):
        assert py[k].startswith("ok "), (k, py[k])
    assert js == py


def test_a_cards_egg_holds_to_ijson_strings_and_numbers_the_same_in_python_and_the_browser():
    """rapp/1 §4 (b) and (c), in the manifest and in rappid.json: no surrogate or noncharacter in any string or member
    name, escaped or raw, and every number token is exactly its binary64 value. card.js refuses what rapp.py refuses."""
    rapp, _ = rc._reference()
    card, _, blob = _sample()
    man, _ = rapp.read_egg(blob)
    inner = rapp.canonical(man["payload"])[len('{"rar":{'):-2]
    rid = man["rappid"]
    rows = {
        "payload U+FDD0, raw": dict(payload='{"rar":{%s},"x":"\ufdd0"}' % inner),
        "payload U+FFFE, raw": dict(payload='{"rar":{%s},"x":"\ufffe"}' % inner),
        "payload U+1FFFE, escaped": dict(payload='{"rar":{%s},"x":"\\ud83f\\udffe"}' % inner),
        "payload \\ud800, escaped": dict(payload='{"rar":{%s},"x":"\\ud800"}' % inner),
        "payload member name U+FDEF": dict(payload='{"rar":{%s},"\ufdef":1}' % inner),
        "payload a pair (U+1F600), raw": dict(payload='{"rar":{%s},"x":"\U0001F600"}' % inner),
        "rappid.json 0.10000000000000001": dict(rappid_json=('{"n":0.10000000000000001,"rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json 9007199254740993": dict(rappid_json=('{"n":9007199254740993,"rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json 1e400": dict(rappid_json=('{"n":1e400,"rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json 0.1 and 1E+2": dict(rappid_json=('{"n":[0.1,1E+2,-0,1e-7],"rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json \\ud800": dict(rappid_json=('{"n":"\\ud800","rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json U+FDD0": dict(rappid_json=('{"n":"\ufdd0","rappid":"%s","schema":"rapp/1"}' % rid).encode("utf-8")),
        "rappid.json a member twice": dict(rappid_json=('{"n":1,"n":2,"rappid":"%s","schema":"rapp/1"}' % rid).encode()),
        "rappid.json a bad number, then a member twice": dict(rappid_json=('{"m":{"n":1,"n":2},"k":0.10000000000000001,"rappid":"%s"}' % rid).encode()),
        "payload 1e+21": dict(payload='{"n":1e+21,"rar":{%s}}' % inner),
        "payload 1.0": dict(payload='{"n":1.0,"rar":{%s}}' % inner),
    }
    cases = [(k, _hand_egg(**v)[1], None) for k, v in rows.items()]
    py, js = _verdicts(cases, card)
    hold = "string holds U+%s, a surrogate or noncharacter outside I-JSON (§4 (b))"
    assert py == dict(py, **{
        "payload U+FDD0, raw": "not a rapp/1 egg (parse: " + hold % "FDD0" + ")",
        "payload U+FFFE, raw": "not a rapp/1 egg (parse: " + hold % "FFFE" + ")",
        "payload U+1FFFE, escaped": "not a rapp/1 egg (parse: " + hold % "1FFFE" + ")",
        "payload \\ud800, escaped": "not a rapp/1 egg (parse: " + hold % "D800" + ")",
        "payload member name U+FDEF": "not a rapp/1 egg (parse: " + hold % "FDEF" + ")",
        "rappid.json 0.10000000000000001": "not a rapp/1 egg (§9.2: rappid.json is invalid: number token 0.10000000000000001 does not survive the binary64 round trip (§4 (c)))",
        "rappid.json 9007199254740993": "not a rapp/1 egg (§9.2: rappid.json is invalid: number token 9007199254740993 does not survive the binary64 round trip (§4 (c)))",
        "rappid.json 1e400": "not a rapp/1 egg (§9.2: rappid.json is invalid: number token 1e400 is not a finite binary64 value (§4 (c)))",
        "rappid.json \\ud800": "not a rapp/1 egg (§9.2: rappid.json is invalid: " + hold % "D800" + ")",
        "rappid.json U+FDD0": "not a rapp/1 egg (§9.2: rappid.json is invalid: " + hold % "FDD0" + ")",
        "rappid.json a member twice": "not a rapp/1 egg (§9.2: rappid.json is invalid: duplicate JSON member: n)",
        "rappid.json a bad number, then a member twice": "not a rapp/1 egg (§9.2: rappid.json is invalid: duplicate JSON member: n)",
        "payload 1.0": "not a rapp/1 egg (parse: manifest.json bytes MUST equal canonical(manifest))"})
    for ok in ("payload a pair (U+1F600), raw", "rappid.json 0.1 and 1E+2", "payload 1e+21"):
        assert py[ok].startswith("ok "), (ok, py[ok])
    assert js == py


def test_hostile_eggs_take_bounded_time_in_the_browser_and_get_pythons_verdict():
    """A manifest object with ~325,000 members (a 3.9 MB egg) and a ZIP of 32,000 entries: card.js finds duplicates
    with sets, not indexOf, so it finishes in seconds with Python's verdict. Every egg read in the browser is held to
    the egg ceiling before it is parsed, carried ones included."""
    import time
    rapp, _ = rc._reference()
    card, _, blob = _sample()
    man, _ = rapp.read_egg(blob)
    inner = rapp.canonical(man["payload"])[len('{"rar":{'):-2]
    keys = ",".join('"k%06d":0' % i for i in range(325000))
    _, big = _hand_egg(payload='{"rar":{%s},"x":{%s}}' % (inner, keys))
    many = _zip_stored([("manifest.json", b"{}")] + [("f%05d" % i, b"") for i in range(32000)])
    assert len(big) > 3_900_000
    cases = [("members", big, None), ("entries", many, None)]
    py = {}
    for name, b, _r in cases:
        try:
            rc.check_card_egg(b, card)
            py[name] = "ok"
        except ValueError as e:
            py[name] = str(e)
    t = time.time()
    js = _js_go("""function go(a) {
        var out = a.cases.map(function (c) { try { RarCard.checkCardEgg(RarCard.unb64url(c[0]), a.card, c[1]); return "ok"; } catch (x) { return x.message; } });
        var huge = new Uint8Array(24 * 1024 * 1024 + 1); huge[0] = 0x50; huge[1] = 0x4b;
        try { RarCard.readEgg(huge); out.push("read"); } catch (x) { out.push(x.message); }
        var text = new Array(Math.ceil(24 * 1024 * 1024 / 3) * 4 + 9).join("A"), man = { parts: [{ kind: "egg", files: [{ path: "x.egg", hash: "00" }] }] };
        var doc = { getElementById: function (id) { return id === "rapp-html-manifest" ? { textContent: JSON.stringify(man) } : { textContent: text }; } };
        try { RarCard.carried(doc); out.push("read"); } catch (x) { out.push(x.message); }
        return out; }""", {"card": card, "cases": [[_b64u(b), r] for _, b, r in cases]})
    took = time.time() - t
    assert took < 5, f"card.js took {took:.1f}s on hostile eggs"
    assert js[:2] == [py["members"], py["entries"]]
    assert js[2:] == ["a card's egg is at most %d bytes" % rc.EGG_MAX] * 2


def test_a_card_file_carries_its_egg_as_an_egg_part_the_same_in_python_and_the_browser():
    _, H = rc._reference()
    card, ref, blob = _sample()
    face = json.loads((ROOT / "api" / "v1" / "faces" / "holo" / f"{rc.card_id(card)}.json").read_text())
    fb = rc.canonical_json(dict(face, egg=ref)).encode()
    page = PAGE.read_text()
    out = rc.cartridge(page, card, _files(card), fb, egg=blob)
    manifest, parts = H.read(out)
    kinds = [p["kind"] for p in manifest["parts"]]
    assert kinds.count("agent") == 1 and kinds.count("egg") == 1, "a card file is a cartridge: its agent, and its egg beside it"
    import tempfile
    with tempfile.TemporaryDirectory() as d:                             # any rapp-html/1 host cuts out the card's own agent
        H.export(out, d)
        py = [p for p in card["files"] if p.endswith(".py")][0]
        assert (Path(d) / "agents" / py.rsplit("/", 1)[-1]).read_bytes() == _files(card)[py]
        assert [p.name for p in (Path(d) / "agents").iterdir()] == [py.rsplit("/", 1)[-1]]
        (Path(d) / "brain").mkdir()
        assert rc.load_cartridge(out, Path(d) / "brain") == [(py.rsplit("/", 1)[-1], "loaded")]
        assert rc.load_cartridge(out, Path(d) / "brain") == [(py.rsplit("/", 1)[-1], "already there")]
        (Path(d) / "brain" / py.rsplit("/", 1)[-1]).write_text("# mine\n")
        with pytest.raises(ValueError):
            rc.load_cartridge(out, Path(d) / "brain")                    # never written over without asking
        bad = out.replace(base64.b64encode(_files(card)[py])[:40], base64.b64encode(b"x" * 30)[:40], 1)
        with pytest.raises(Exception):
            rc.load_cartridge(bad, Path(d) / "brain", replace=True)      # a changed agent is refused
    got = rc.read_cartridge(out)
    assert got["egg"] == blob and json.loads(got["face"])["egg"] == ref
    with pytest.raises(ValueError):
        rc.cartridge(page, card, _files(card), fb)                       # a face that pins an egg brings it
    with pytest.raises(ValueError):
        rc.cartridge(page, card, _files(card), None, egg=blob)           # and an egg comes only with its face
    orientation = (ROOT / "cards" / "vendor" / "rapp-1" / "protocols" / "rapp-html" / "1" / "orientation.txt").read_bytes()
    js = _js_go("""function go(a) { var f = {}; Object.keys(a.files).forEach(function (p) { f[p] = RarCard.unb64url(a.files[p]); });
        return RarCard.cartridge(a.page, a.card, f, RarCard.unb64url(a.orientation), RarCard.unb64url(a.face), RarCard.unb64url(a.egg)); }""",
        {"page": page, "card": card, "files": {p: _b64u(b) for p, b in _files(card).items()}, "orientation": _b64u(orientation),
         "face": _b64u(fb), "egg": _b64u(blob)})
    assert js.rstrip("\n") == out.decode().rstrip("\n")
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "x.card.html").write_bytes(out)
        r = subprocess.run([sys.executable, str(ROOT / "cards" / "rar_card.py"), "open", str(Path(d) / "x.card.html")], capture_output=True, text=True)
    assert r.returncode == 0 and rc.ascii_card(card, dict(face, egg=ref)) in r.stdout and "its egg is the one its face pins" in r.stdout


def test_a_live_face_runs_only_sandboxed_to_scripts_with_no_network():
    js = (ROOT / "cards" / "card.js").read_text()
    assert "allow-same-origin" not in js and "sandbox='allow-scripts'" in js
    assert "'unsafe-eval'" not in rc.LIVE_CSP and "connect-src blob: data:" in rc.LIVE_CSP and "default-src 'none'" in rc.LIVE_CSP
    card, ref, blob = _sample()
    _, files = rc.check_card_egg(blob, card, ref)
    got = _js_go("function go(a) { return [RarCard.LIVE_CSP, RarCard.liveDoc(RarCard.unb64url(a.ui))]; }", {"ui": _b64u(files["ui.html"])})
    assert got[0] == rc.LIVE_CSP, "one CSP in Python and the browser"
    assert got[1] == '<meta http-equiv="Content-Security-Policy" content="' + rc.LIVE_CSP + '">' + files["ui.html"].decode(), \
        "the frame's document is the CSP, then the face's own bytes (rapp-html/1 §14.2)"


def test_the_ar_scene_wear_and_cards_like_this_are_the_same_in_python_and_the_browser():
    cat = {c["name"]: c for c in json.loads((ROOT / "api" / "v1" / "cards.json").read_text())["cards"]}
    items = [(cat[f["card"]], f) for f in (json.loads(p.read_text()) for p in
             sorted((ROOT / "api" / "v1" / "faces" / "holo").glob("*.json"))[:40] + sorted((ROOT / "api" / "v1" / "faces" / "first-edition").glob("*.json")))]
    items.append((next(iter(cat.values())), None))
    proofs = [[], [{"kind": "game-used", "body": {"passed": "3"}}], [{"kind": "game-used", "body": {"passed": "40"}}, {"kind": "auto", "body": {}}],
              [{"kind": "game-used", "body": {"passed": "60"}}]]
    js = _js_go("""function go(a) { return { scene: a.seeds.map(RarCard.arScene), wear: a.proofs.map(RarCard.wear),
        fp: a.items.map(function (x) { return RarCard.fingerprint(x[0], x[1]); }), like: RarCard.like(a.items[0], a.items, 8) }; }""",
                {"seeds": [c["seed"] for c, _ in items[:10]], "proofs": proofs, "items": [[c, f] for c, f in items]})
    assert js["scene"] == [rc.ar_scene(c["seed"]) for c, _ in items[:10]]
    assert js["wear"] == [rc.wear(p) for p in proofs] == [0, 1, 2, 3]
    assert js["fp"] == [rc.fingerprint(c, f) for c, f in items]
    assert [tuple(x) for x in js["like"]] == rc.like(items[0], items, 8)
    s = rc.ar_scene("405815682015426480034")
    assert s == rc.ar_scene("405815682015426480034") and s != rc.ar_scene("1") and s["light"] in ("neutral", "legacy")


def test_the_3d_and_live_pages_reach_only_their_own_site():
    for name in ("model.html", "live.html"):
        page = (ROOT / "cards" / name).read_text()
        csp = re.search(r'Content-Security-Policy" content="([^"]+)"', page).group(1)
        assert "http" not in csp and "*" not in csp and "default-src 'self'" in csp, name
        assert not re.search(r'(src|href)="(https?:)?//', page), "no outside scripts, styles or models"
    assert "checkCardEgg" in (ROOT / "cards" / "model.html").read_text() and "checkEdition" in (ROOT / "cards" / "model.html").read_text()


def test_the_3d_page_draws_the_checked_egg_with_the_pinned_three_js():
    """model.html draws a card's model with RAR's own three.js when <model-viewer> isn't installed (CARDS.md §8.14):
    only the pinned files under cards/vendor/three, the GLB parsed from the checked egg's bytes, never fetched by URL."""
    page = (ROOT / "cards" / "model.html").read_text()
    pinned = set(json.loads((ROOT / "cards" / "vendor" / "three" / "PINS.json").read_text())["files"])
    used = re.findall(r"""["'](?:\./)?vendor/three/([^"']+)["']""", page)
    assert {"three.module.js", "GLTFLoader.js"} <= set(used), "it draws with the vendored three.js and GLTFLoader"
    assert set(used) <= pinned, f"only pinned three.js files: {set(used) - pinned}"
    for spec in re.findall(r"""\bimport\s*\(\s*["']([^"']+)["']""", page):
        assert re.fullmatch(r"\./vendor/three/[\w.]+\.js", spec) and spec.split("/")[-1] in pinned, spec
    m = re.search(r'<script type="importmap">(.*?)</script>', page, re.S)
    assert m, "three.js's own imports ('three', ../utils/*) are mapped onto the vendored files"
    for target in json.loads(m.group(1))["imports"].values():
        assert target.startswith("./vendor/three/") and target.split("/")[-1] in pinned, target
    assert "GLTFLoader" in page and re.search(r"\.parse(Async)?\(", page), "it parses the GLB from bytes"
    assert not re.search(r"\.load(Async)?\(", page), "it never hands the loader a URL to fetch"
    assert not re.search(r"""(fetch|get)\([^)]*glb""", page, re.I), "it never fetches a .glb by URL"
    assert "prefers-reduced-motion" in page and "pointerdown" in page, "drag turns it; reduced motion stops the spin"
    assert "toneMappingExposure" in page and "0.12 * wear" in page and "0.07 * wear" in page
    assert "AR" in page and "isn't installed yet" not in page, "3D works without the viewer; only AR needs it"


def _model_page_function(name):
    """One function of model.html's three.js path, cut out of the page as it ships."""
    page = (ROOT / "cards" / "model.html").read_text()
    m = re.search(r"\n( *)(function " + name + r"\(.*?\n\1\})", page, re.S)
    assert m, name
    return m.group(2)


def test_the_3d_page_wears_a_material_once_however_many_meshes_share_it():
    """model.html's worn(), as it ships, on meshes sharing one material at wear 2: roughness 0.2 + 0.24, once."""
    out = _js_go("var wear = 2;\n" + _model_page_function("worn") + """
        function go(a) {
          var n = 0, mat = { roughness: 0.2, color: { multiplyScalar: function () { n++; } } };
          var meshes = [{ isMesh: true, material: mat }, { isMesh: true, material: [mat] }, { isMesh: false, material: mat }];
          worn({ traverse: function (f) { meshes.forEach(f); } });
          return [Math.round(mat.roughness * 100), n, meshes[0].castShadow, meshes[1].castShadow]; }""", {})
    assert out == [44, 1, True, True], "a shared material is worn once"


def test_the_3d_page_fetches_nothing_and_lets_go_of_a_model_that_fails():
    """Behind check_glb, the three.js path's loader refuses any URL that isn't blob: or data:. drop() closes each
    texture's ImageBitmap. A model that fails, even after the light cut was drawn, stops the drawing, lets go of the
    renderer and models, and the page blames the model, not the browser."""
    page = (ROOT / "cards" / "model.html").read_text()
    m = re.search(r"setURLModifier\((function \(u\) \{.*?\})\);", page)
    assert m and "new m[1].GLTFLoader(net)" in page, "the GLTFLoader gets a LoadingManager that refuses URLs"
    out = _js_go("var scene = { remove: function () {} }, modifier = " + m.group(1) + ";\n" + _model_page_function("drop") + """
        function go(a) {
          var got = a.urls.map(function (u) { try { return modifier(u) === u ? "ok" : "changed"; } catch (x) { return "refused"; } });
          var closed = 0, disposed = 0, count = function () { disposed++; };
          var mat = { map: { isTexture: true, image: { close: function () { closed++; } }, dispose: count },
                      normalMap: { isTexture: true, image: {}, dispose: count }, dispose: count };
          drop({ traverse: function (cb) { cb({ geometry: { dispose: count }, material: mat }); } });
          return got.concat([closed, disposed]); }""",
        {"urls": ["blob:https://x.example/1", "data:application/octet-stream;base64,AAAA", "probe.bin", "./probe.bin",
                  "https://x.example/a.bin", "/eggs/a.bin", "javascript:1", "BLOB:x"]})
    assert out == ["ok", "ok", "refused", "refused", "refused", "refused", "refused", "ok", 1, 4]
    halt = _model_page_function("halt")
    for step in ("stopped = true", "cancelAnimationFrame(raf)", "drop(model)", "r.dispose()"):
        assert step in halt, step
    assert "if (stopped) return;" in _model_page_function("frame")
    assert re.search(r"function \(e\) \{ halt\(\); throw e; \}", page), "a model that fails halts the drawing"
    assert "This card's model couldn't be drawn" in page and "e.model ?" in page, "and the fallback blames the model"


def test_cards_md_says_what_the_live_face_host_answers():
    """CARDS.md §8.16 describes card.js faceAnswer as it is: an MCP Apps JSON-RPC host, not one message out."""
    doc = (ROOT / "cards" / "CARDS.md").read_text()
    live = doc[doc.index("### 8.16"):doc.index("## 9.")]
    for word in ("ui/initialize", "ping", "resources/read", "ui/notifications/initialized", "ui/notifications/tool-result",
                 "rar-egg:///", "-32601", "-32602"):
        assert word in live, word
    assert "rapp:face-files" not in doc and "Nothing the face sends is listened to" not in doc
    assert "Nothing it sends is listened to" not in (ROOT / "cards" / "card.js").read_text()
    egg = " ".join(doc[doc.index("### 8.14"):doc.index("### 8.15")].split())
    assert "setURLModifier" in egg and "one JSON chunk" in egg


def test_a_card_file_makes_an_apple_wallet_pass_unsigned_or_signed():
    import datetime, io, tempfile, zipfile
    from cryptography import x509
    from cryptography.x509.oid import NameOID
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    pytest.importorskip("PIL")
    card, ref, blob = _sample()
    face = json.loads((ROOT / "api" / "v1" / "faces" / "first-edition" / f"{rc.card_id(card)}.json").read_text())
    html = rc.cartridge(PAGE.read_text(), card, _files(card), rc.canonical_json(face).encode())
    z = zipfile.ZipFile(io.BytesIO(rc.wallet_pass(html)))
    names = set(z.namelist())
    assert {"pass.json", "manifest.json", "icon.png", "icon@2x.png", "thumbnail.png"} <= names and "signature" not in names
    man = json.loads(z.read("manifest.json"))
    assert set(man) == names - {"manifest.json"} and all(hashlib.sha1(z.read(n)).hexdigest() == h for n, h in man.items())
    p = json.loads(z.read("pass.json"))
    assert p["formatVersion"] == 1 and p["barcodes"][0]["format"] == "PKBarcodeFormatQR" and p["description"].endswith(card["title"])
    assert p["barcodes"][0]["message"] == rc.public_link(int(card["seed"]), face="first-edition")
    assert any(f["value"] == face["number"] for f in p["generic"]["secondaryFields"])
    assert any("signed by RAR" in f["value"] for f in p["generic"]["secondaryFields"]), "the seal checks, so the pass says so"
    k = ec.generate_private_key(ec.SECP256R1()); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "RAR test pass")])
    now = datetime.datetime(2026, 1, 1)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(k.public_key()).serial_number(1)
            .not_valid_before(now).not_valid_after(now + datetime.timedelta(days=3650)).sign(k, hashes.SHA256()))
    pem = cert.public_bytes(serialization.Encoding.PEM)
    kp = k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    z2 = zipfile.ZipFile(io.BytesIO(rc.wallet_pass(html, "pass.example.test", "ABCDE12345", (pem, kp, pem))))
    assert "signature" in z2.namelist() and json.loads(z2.read("pass.json"))["teamIdentifier"] == "ABCDE12345"
    if shutil.which("openssl"):
        with tempfile.TemporaryDirectory() as d:
            for n in ("signature", "manifest.json"):
                (Path(d) / n).write_bytes(z2.read(n))
            r = subprocess.run(["openssl", "smime", "-verify", "-noverify", "-binary", "-inform", "DER", "-in", str(Path(d) / "signature"),
                                "-content", str(Path(d) / "manifest.json"), "-out", "/dev/null"], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr


def test_every_store_holo_card_keeps_all_it_shows_in_the_store():
    """Parity with store.html: every holo card's face carries everything the store's holo card shows (its own drawn art,
    mana cost and colours, type, abilities with cost, flavor, rarity, power/toughness, artist, the game numbers) and the
    agent's catalog category and tags, so a .card.html shows all of it with no store around it."""
    holo = json.loads((ROOT / "cards" / "holo_cards.json").read_text(encoding="utf-8"))
    catalog = json.loads((ROOT / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))
    agents = rc._catalog_agents(ROOT)
    out = rc.build_faces(catalog)
    by_name = {c["name"]: c for c in catalog["cards"]}
    seen = 0
    for name, e in holo.items():
        if name not in by_name or not e.get("avatar_svg"):
            continue
        f = json.loads(out["api/v1/faces/holo/%s.json" % rc.card_id(by_name[name])])
        fr, g = f["front"], f["front"].get("game", {})
        assert fr["art"] == {"svg": e["avatar_svg"]}, name
        assert fr.get("type_line", "") == e.get("type_line", "")[:80], name
        assert [t["keyword"] for t in fr.get("text", [])] == [a.get("keyword", "")[:24] for a in e.get("abilities", [])][:4], name
        assert [t.get("cost", "") for t in fr.get("text", [])] == [str(a.get("cost") or "")[:12] for a in e.get("abilities", [])][:4], name
        if e.get("flavor_text"):
            assert fr["flavor"] == e["flavor_text"][:200], name
        if isinstance(e.get("power"), int) and isinstance(e.get("toughness"), int):
            assert fr["corner"] == "%d/%d" % (e["power"], e["toughness"]), name
        if e.get("rarity"):
            assert str(e["rarity"]).upper() in fr["badges"], name
        assert f["artist"] == (e.get("artist") or f["artist"]), name
        for k in ("mana_cost", "set_code", "rarity_tier", "rarity_label", "weakness", "resistance"):
            assert g.get(k) == (e.get(k) or None), (name, k)
        assert g.get("colors") == (e.get("colors") or None), name
        assert g.get("stats") == ({k: str(v) for k, v in e["stats"].items()} if e.get("stats") else None), name
        if e.get("retreat_cost") is not None:
            assert g["retreat"] == str(e["retreat_cost"]), name
        if e.get("evolution"):
            assert g["evolution"]["label"] == e["evolution"]["label"], name
        assert f.get("category") == agents[name]["category"], name
        seen += 1
    # Counted from the catalog, not a fixed number, so approving a new agent does not fail here.
    assert seen and seen == sum(name in by_name for name in holo)


def test_a_cards_drawn_art_shows_before_the_hologram_and_painted_art_only_when_turned_on():
    js = (ROOT / "cards" / "card.js").read_text(encoding="utf-8")
    assert "fa = frontArt(c, f, front.art) || holoUrl(c, f)" in js
    assert 'function paintedOn() { return ls(PAINTED) === "on"; }' in js


# ── pressed into a gist (CARDS.md §7.1) ───────────────────────────────────────────────────────────

class _GitHub:
    """GitHub's gists as rar_card.py uses them: a new one for each pressing, served back as raw bytes."""
    def __init__(self): self.gists = {}

    def gh(self, args, data=None):
        assert args == ["api", "gists", "--input", "-"]  # It only ever makes a new one.
        made = json.loads(data)
        ident = f"{len(self.gists) + 1:032x}"
        (name, body), = made["files"].items()
        raw = f"https://gist.githubusercontent.com/kw/{ident}/raw/{name}"
        self.gists[ident] = {"id": ident, "html_url": f"https://gist.github.com/kw/{ident}", "public": made["public"],
                             "files": {name: {"raw_url": raw, "body": body["content"].encode("utf-8")}}}
        return json.dumps(self.gists[ident], default=lambda b: "").encode()

    def get(self, url):
        ident = url.split("/")[4]
        if url.startswith("https://api.github.com/gists/"):
            return json.dumps(self.gists[ident], default=lambda b: "").encode()
        (f,), = [self.gists[ident]["files"].values()]
        return f["body"]


@needs_crypto
def test_a_whole_team_signs_one_card_one_pressing_after_the_other():
    page = (ROOT / "cards" / "index.html").read_text()
    files = {"moment.txt": b"a card for the whole team"}
    card = rc.mint("Team card", "signed one after the other", "kw", files, made="2026-12-23")
    hub, pressed = _GitHub(), []
    data = rc.cartridge(page, card, files)
    for who in (None, "ann", "bo", "cy"):
        if who:  # The next artist takes the last pressing out of its gist, signs on top and presses again.
            data = rc.from_gist(pressed[-1]["view"], get=hub.get)
            data = rc.add_proofs(data, page, [rc.sign_proof(rc.new_key(), card["seed"], "auto", {"by": who})])
        pressed.append(rc.press_gist(data, "Team card.card.html", gh=hub.gh, get=hub.get))
    assert len({p["id"] for p in pressed}) == len({p["sha256"] for p in pressed}) == 4
    for n, p in enumerate(pressed):  # Every step is still there, with the signatures that it had then.
        got = rc.read_cartridge(rc.from_gist(p["gist"], get=hub.get))
        assert got["card"] == card
        assert [x["body"]["by"] for x in got["proofs"]] == ["ann", "bo", "cy"][:n]


def test_a_gist_that_holds_no_whole_card_is_refused():
    hub = _GitHub()
    page = (ROOT / "cards" / "index.html").read_text()
    files = {"moment.txt": b"mine"}
    data = rc.cartridge(page, rc.mint("Mine", "a card", "kw", files, made="2026-12-23"), files)
    p = rc.press_gist(data, "mine", gh=hub.gh, get=hub.get)
    (f,) = hub.gists[p["id"]]["files"].values()
    f["body"] = f["body"].replace(b"Mine", b"Your")
    with pytest.raises(Exception):
        rc.from_gist(p["id"], get=hub.get)


def test_a_gist_is_named_by_its_link_or_its_id():
    ident = "0028a41fd5cca5656ece3342a83c876b"
    for said in (ident, f"https://gist.github.com/kody-w/{ident}", f"https://gisthost.github.io/?{ident}",
                 f"https://gistpreview.github.io/?{ident}"):
        assert rc.gist_id(said) == ident
    for wrong in ("cards/index.html", "https://example.com/?" + ident, ""):
        assert not rc.gist_id(wrong)


def test_a_card_page_opens_in_a_viewer_that_never_ends_its_document():
    assert "allHere" in (ROOT / "cards" / "index.html").read_text()
