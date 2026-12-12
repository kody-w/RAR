"""RAR Cards v2 (CARDS.md): the Python reference, and card.js held to the same vectors.

Chant, seed, link and proof tests need only the standard library. Lock and seal tests need `cryptography` and
skip without it. card.js runs under node (full check) or, on a Mac, JavaScriptCore (all but AES-GCM, which
is then finished here with the key card.js derived).
"""
import hashlib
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
        r = subprocess.run(["node", "-e", prog], input=json.dumps({"V": V, "sdk": sdk}), capture_output=True, text=True, timeout=600)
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
    assert "'unsafe-inline'" not in page and "default-src 'none'" in page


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
        assert H.strip(out) == rc.offline_page(page, card).encode()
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
            r = subprocess.run(["node", "-e", prog], input=args, capture_output=True, text=True, timeout=300)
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
         "front": {"subtitle": "x", "art": {"svg": "<svg xmlns='http://www.w3.org/2000/svg'><circle r='4'/></svg>"}}, "back": {"mark": "RAR"}}
    f.update(over)
    return f


def test_published_faces_are_built_from_their_packs_and_all_pass_the_checker():
    cat = json.loads((ROOT / "api" / "v1" / "cards.json").read_text())
    built = rc.build_faces(cat)
    served = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in (ROOT / "api" / "v1" / "faces").rglob("*.json")}
    served["api/v1/faces.json"] = (ROOT / "api" / "v1" / "faces.json").read_bytes()
    assert built == served, "run: python cards/rar_card.py faces"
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
        r = subprocess.run(["node", "-e", lib + body + "\nprocess.stdout.write(make(JSON.parse(require('fs').readFileSync(0, 'utf8'))));"],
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
        r = subprocess.run(["node", "-e", lib + body + "\nprocess.stdout.write(grids(JSON.parse(require('fs').readFileSync(0, 'utf8'))));"],
                           input=json.dumps(cases), capture_output=True, text=True, timeout=120)
    elif sys.platform == "darwin" and shutil.which("osascript"):
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", lib + body + "\nfunction run(argv) { return grids(JSON.parse(argv[0])); }",
                            json.dumps(cases)], capture_output=True, text=True, timeout=120)
    else:
        pytest.skip("no JavaScript engine (node) here")
    assert r.returncode == 0, r.stderr[-2000:]
    assert json.loads(r.stdout) == want
