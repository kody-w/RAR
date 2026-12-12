#!/usr/bin/env python3
"""rar_card: the reference implementation of RAR Cards v2 (CARDS.md is the contract).

Chants, seeds, links and public proofs use only the standard library. Locks and seals (sealed cards) need the
`cryptography` package and import it only when used.

    python rar_card.py chant SEED            the seven words for a seed
    python rar_card.py seed WORD x7          the seed for a chant
    python rar_card.py public KIND NAME      a public card's seed, chant and link (team: --catalog owner/repo)
    python rar_card.py vectors               regenerate tests/rar_card_vectors.json (Python and card.js must match)
"""
import base64
import hashlib
import json
import os
import re
import secrets
import sys
import urllib.parse
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARD = "rar/2"
PAGE = "https://kody-w.github.io/RAR/c"
SEED_BITS = 70
WORDLIST_SHA256 = "b0c95bc1a1264ab2e3173c38a0c2c21815523009e609d4274c5fe28c94989fed"
SOUNDALIKE = frozenset({"HEW", "HUE", "KNIGHT", "MOAT", "MOTE", "NIGHT"})
SCRYPT_N, SCRYPT_R, SCRYPT_P = 2 ** 17, 8, 1
LOCK_AAD = b"rar/2 lock"
SEAL_INFO = b"rar/2 seal"
SEAL_MAGIC = b"RC2"
KINDS = ("agent", "stack", "egg", "brainstem", "archive", "key")


# ── 1. seeds and chants ──────────────────────────────────────────────────────────────────────────
def _load_words():
    src = (HERE / "rapp_sdk.py").read_text(encoding="utf-8")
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


# ── 3. links ─────────────────────────────────────────────────────────────────────────────────────
def b64url(b):
    return base64.urlsafe_b64encode(b).decode().rstrip("=")


def unb64url(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def public_link(seed, catalog=None):
    words = "-".join(chant_of(seed))
    return f"{PAGE}#t/{catalog}/{words}" if catalog else f"{PAGE}#p/{words}"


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
    if head == "p":
        return {"kind": "public", "seed": seed_of(rest)}
    if head == "t":
        owner, repo, words = rest.split("/", 2)
        return {"kind": "team", "catalog": f"{owner}/{repo}", "seed": seed_of(words)}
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


def seal(pub, path, header, content, eph=None, nonce=None):
    """Seal content to a card's public key, bound to its catalog path. Needs no secret."""
    _, _, X25519PrivateKey, X25519PublicKey, AESGCM, _, _ = _crypto()
    eph_priv, eph_pub = keypair(eph)
    shared = X25519PrivateKey.from_private_bytes(eph_priv).exchange(X25519PublicKey.from_public_bytes(pub))
    nonce = nonce or os.urandom(12)
    payload = json.dumps(header, sort_keys=True, separators=(",", ":")).encode() + b"\0" + zlib.compress(content, 6)
    ct = AESGCM(_seal_key(shared, eph_pub)).encrypt(nonce, payload, SEAL_INFO + b"\0" + path.encode())
    return SEAL_MAGIC + eph_pub + nonce + ct


def open_sealed(priv, path, blob):
    """-> (header, content). Fails if the key is wrong, the bytes changed, or the object was moved."""
    _, _, X25519PrivateKey, X25519PublicKey, AESGCM, _, _ = _crypto()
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
    for i, chant in enumerate(["SAGE ZAP SENTINEL PIVOT CRUX EXTINGUISH BIND", "FORGE CHISEL PANTHER SHARD SLED BLISS ANVIL"]):
        secret = hashlib.sha256(b"vector secret %d" % i).digest()
        salt, nonce = hashlib.sha256(b"salt %d" % i).digest()[:16], hashlib.sha256(b"nonce %d" % i).digest()[:12]
        blob = lock(secret, chant, salt, nonce)
        *_, Scrypt = _crypto()
        key = Scrypt(salt=salt, length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P).derive(_chant_bytes(chant))
        out["locks"].append({"chant": chant, "secret": secret.hex(), "lock": b64url(blob), "scrypt_key": key.hex(),
                             "link": sealed_link(chant, blob, f"Vector card {i}"), "title": f"Vector card {i}"})
    for text in ["", "abc", "rar/2 public\0agent\0@kody-w/moving_day", "x" * 1000]:
        out["sha256"].append({"utf8": text, "hex": hashlib.sha256(text.encode()).hexdigest()})
    return out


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
    elif cmd == "vectors":
        path = HERE / "tests" / "rar_card_vectors.json"
        path.write_text(json.dumps(vectors(), indent=1) + "\n")
        print(f"wrote {path.relative_to(HERE)}")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
