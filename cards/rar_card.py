#!/usr/bin/env python3
"""rar_card: the reference implementation of RAR Cards v2 (CARDS.md is the contract).

Chants, seeds, links and public proofs use only the standard library. Locks and seals (sealed cards) need the
`cryptography` package and import it only when used.

    python rar_card.py chant SEED            the seven words for a seed
    python rar_card.py seed WORD x7          the seed for a chant
    python rar_card.py public KIND NAME      a public card's seed, chant and link (team: --catalog owner/repo)
    python rar_card.py page                  re-inline card.js into cards/index.html and re-pin its CSP
    python rar_card.py faces [--check]       build (or check) api/v1/faces.json and api/v1/faces/<pack>/<card>.json
    python rar_card.py cartridge NAME|LINK   one .html that holds the card and its files, verifiable and offline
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
KINDS = ("agent", "stack", "egg", "brainstem", "archive", "key")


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
FRAMES = ("plain", "gilt", "holo", "ink")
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


def check_face(face):
    """A face, resolved for one card. Returns it, or raises ValueError. Unknown members are refused, so a face
    means the same thing in every reader."""
    allowed = {"face", "pack", "card", "title", "artist", "license", "palette", "frame", "foil", "front", "back"}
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
    if face.get("frame", "plain") not in FRAMES or face.get("foil", "none") not in FOILS:
        raise ValueError(f"frame is one of {FRAMES}; foil is one of {FOILS}")
    front, back = face.get("front", {}), face.get("back", {})
    if set(front) - {"subtitle", "type_line", "text", "flavor", "corner", "badges", "art"} or set(back) - {"mark", "art"}:
        raise ValueError("a face's front and back hold only the documented members")
    for f in ("subtitle", "type_line", "flavor", "corner"):
        if f in front:
            _text(front[f], f)
    for t in front.get("text", []):
        if not isinstance(t, dict) or set(t) - {"keyword", "text"}:
            raise ValueError("front text lines are {keyword, text}")
        _text(t.get("keyword", ""), "keyword"), _text(t.get("text", ""), "text")
    if len(front.get("text", [])) > 4 or len(front.get("badges", [])) > 4:
        raise ValueError("at most four text lines and four badges")
    for b in front.get("badges", []):
        _text(b, "badge")
    if "mark" in back:
        _text(back["mark"], "mark")
    for side in (front, back):
        if "art" in side:
            check_art(side["art"])
    return face


def _holo_face(pack, card, entry):
    front = {"subtitle": entry.get("title", ""), "type_line": entry.get("type_line", ""),
             "text": [{"keyword": a.get("keyword", ""), "text": a.get("text", "")} for a in entry.get("abilities", [])][:4],
             "flavor": entry.get("flavor_text", ""), "badges": [b for b in ("HOLO", str(entry.get("rarity", "")).upper()) if b],
             "art": {"svg": entry["avatar_svg"]}}
    if isinstance(entry.get("power"), int) and isinstance(entry.get("toughness"), int):
        front["corner"] = f"{entry['power']}/{entry['toughness']}"
    front = {k: (v[:TEXT_MAX.get(k, 10**6)] if isinstance(v, str) else v) for k, v in front.items() if v not in ("", [])}
    front["text"] = [{"keyword": t["keyword"][:24], "text": t["text"][:240]} for t in front.get("text", [])]
    return {"face": FACE, "pack": pack["id"], "card": card["name"], "title": pack["title"],
            "artist": entry.get("artist") or pack["artist"], "license": pack["license"], "palette": pack.get("palette", {}),
            "frame": pack.get("frame", "plain"), "foil": pack.get("foil", "none"), "front": front, "back": pack.get("back", {})}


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
            faces = [_holo_face(pack, by_name[n], e) for n, e in sorted(holo.items()) if n in by_name and e.get("avatar_svg")]
        for name, spec in sorted(pack.get("cards", {}).items()):
            if name not in by_name:
                raise ValueError(f"{pack_file}: no card named {name}")
            spec = dict(spec)
            for side in ("front", "back"):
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
                          "front": spec["front"], "back": spec["back"]})
        for f in faces:
            check_face(f)
            out[f"api/v1/faces/{pack['id']}/{card_id(by_name[f['card']])}.json"] = (canonical_json(f) + "\n").encode("utf-8")
            index.setdefault(f["card"], []).append(pack["id"])
        packs[pack["id"]] = {"title": pack["title"], "artist": pack["artist"], "license": pack["license"], "about": pack.get("about", "")}
    doc = {"face": FACE, "packs": packs, "cards": {n: sorted(v) for n, v in sorted(index.items())}}
    out["api/v1/faces.json"] = (canonical_json(doc) + "\n").encode("utf-8")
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


def _csp_hash(text):
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()


def build_page(html, card_js):
    """c.html with card.js inlined verbatim and its Content-Security-Policy pinned to the exact script and style."""
    a, b = html.index(JS_BEGIN) + len(JS_BEGIN), html.index(JS_END)
    html = html[:a] + card_js + html[b:]
    script = html[html.index("<script>") + 8:html.index("</script>")]
    style = html[html.index("<style>") + 7:html.index("</style>")]
    csp = PAGE_CSP.format(script=_csp_hash(script), style=_csp_hash(style))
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


def offline_page(page_html, card):
    """The card page with this card and the word list inside it, and no network at all."""
    if page_html.count(ONLINE_CONNECT) != 1 or page_html.count(DATA_AT) != 1:
        raise ValueError("not the RAR card page")
    data = ('<script type="application/json" id="rar-card">' + _data_json(card) + "</script>\n"
            '<script type="application/json" id="rar-words">' + _data_json(WORDS) + "</script>\n")
    return page_html.replace(ONLINE_CONNECT, OFFLINE_CONNECT).replace(DATA_AT, data + DATA_AT)


def cartridge(page_html, card, files, face=None):
    """One self-contained .html: the card page (in-place rapp-html/1 application) carrying the card's files.

    Any rapp-html/1 reader can check it; the page itself proves and offers the files with no network."""
    if set(files) != set(card["files"]) or any(hashlib.sha256(b).hexdigest() != card["files"][p] for p, b in files.items()):
        raise ValueError("the files don't match the card's fingerprints")
    rapp, H = _reference()
    page = offline_page(page_html, card).encode("utf-8")
    label = {"schema": "rapp-application/1.0", "id": CARTRIDGE_ID, "name": card["title"], "ui": "index.html"}
    parts = []
    agent_py = [p for p in files if p.endswith(".py")] if card["kind"] == "agent" else []
    if len(agent_py) == 1:   # an agent card also carries its agent as an `agent` part, so a host can offer to add it
        label["agent"] = agent_py[0].rsplit("/", 1)[-1]
        parts.append(("agent", card["title"], {label["agent"]: files[agent_py[0]]}))
    app = {CARTRIDGE_ID + "/manifest.json": rapp.canonical(label).encode("utf-8"),
           H.PAGE_PATH: H.page_octets(rapp.Hb("rapp/1:egg", page), (), False, CARTRIDGE_UNUSED)}
    for p, b in files.items():
        app[f"{CARTRIDGE_ID}/files/{p}"] = b
    if face is not None:                              # the card travels with its art: one face file, as served
        f = check_face(json.loads(face))
        if f["card"] != card["name"]:
            raise ValueError("that face is for another card")
        app[f"{CARTRIDGE_ID}/face.json"] = face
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
        path = HERE / "index.html"
        path.write_text(build_page(path.read_text(encoding="utf-8"), (HERE / "card.js").read_text(encoding="utf-8")), encoding="utf-8")
        print("wrote cards/index.html (card.js inlined, CSP pinned)")
    elif cmd == "cartridge":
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
        out.write_bytes(cartridge((HERE / "index.html").read_text(encoding="utf-8"), card, files, face))
        print(f"wrote {out}: {card['title']}{' (' + face_name + ' face)' if face else ''}, {len(files)} file(s), works offline, a rapp-html/1 container")
    elif cmd == "faces":
        cat = json.loads((REPO / "api" / "v1" / "cards.json").read_text(encoding="utf-8"))
        want = build_faces(cat)
        have = {p.relative_to(REPO).as_posix(): p.read_bytes() for p in (REPO / "api" / "v1" / "faces").rglob("*.json")}
        if (REPO / "api" / "v1" / "faces.json").exists():
            have["api/v1/faces.json"] = (REPO / "api" / "v1" / "faces.json").read_bytes()
        if "--check" in args:
            drift = sorted(p for p in set(want) | set(have) if want.get(p) != have.get(p))
            print(f"faces: {len(want) - 1} faces" + (f"; drift in {len(drift)} files, e.g. {drift[:3]}" if drift else ", in step"))
            return 1 if drift else 0
        for p in set(have) - set(want):
            (REPO / p).unlink()
        for p, b in want.items():
            (REPO / p).parent.mkdir(parents=True, exist_ok=True)
            if have.get(p) != b:
                (REPO / p).write_bytes(b)
        print(f"wrote {len(want) - 1} faces and api/v1/faces.json")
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
