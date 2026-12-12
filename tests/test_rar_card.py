"""RAR Cards v2 (CARDS.md): the Python reference, and card.js held to the same vectors.

Chant, seed, link and proof tests need only the standard library. Lock and seal tests need `cryptography` and
skip without it. card.js runs under node (full check) or, on a Mac, JavaScriptCore (all but AES-GCM, which
is then finished here with the key card.js derived).
"""
import hashlib
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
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
    assert rc.WORDLIST_SHA256 in (ROOT / "card.js").read_text()
    assert rc.WORDLIST_SHA256 in (ROOT / "CARDS.md").read_text()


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
        if not l.get("legacy"):
            assert rc.public_link(int(l["seed"]), l.get("catalog")) == l["link"]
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
    lib, check = (ROOT / "card.js").read_text(), (ROOT / "tests" / "rar_card_check.js").read_text()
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
