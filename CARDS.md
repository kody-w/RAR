# RAR Cards, version 2

A **card** is how anything in RAR is named, carried, spoken, proven and opened: an agent, a stack, an egg, a
brainstem, a backup archive, or a key. Every card has a **seed**, a seven-word **chant** that *is* the seed, and a
**link** (its QR code). There are two kinds of card:

- A **public card** is listed in a catalog (RAR, or a team's private catalog). Anyone can hear, prove and summon it.
- A **sealed card** is in no catalog. It holds a private key, locked by its chant. Only its holder can open it.

This document is the contract. `rar_card.py` is the reference implementation, `card.js` is the browser
implementation, and `tests/rar_card_vectors.json` are test vectors both must reproduce byte for byte
(`tests/test_rar_card.py`). If the code and this document disagree, the document wins and the code is a bug.

## 1. Seed and chant

A **seed** is an integer in [0, 2^70). It is written in JSON as a **decimal string**, never a JSON number
(JavaScript can't hold 70-bit integers exactly).

A **chant** is seven words from RAR's word list, `rapp_sdk.MNEMONIC_WORDS` (1,024 words; 10 bits each; the list
is the protocol: its SHA-256, over the words joined by `\n` plus a final `\n`, is
`b0c95bc1a1264ab2e3173c38a0c2c21815523009e609d4274c5fe28c94989fed`). Word *i* (0-based) carries bits `10i .. 10i+9`, low bits first:

    chant[i] = WORDS[(seed >> 10*i) & 1023]
    seed     = Σ index(chant[i]) << 10*i

Reading a chant is forgiving and exact: case is ignored, and words may be separated by spaces, hyphens, dots
or commas. Exactly seven known words are required. Nothing is guessed.

### Where seeds come from

| card | seed |
|---|---|
| public, in RAR | the first 70 bits of `SHA-256("rar/2 public\0" ‖ kind ‖ "\0" ‖ name)` |
| public, in a team catalog | the first 70 bits of `SHA-256("rar/2 team\0" ‖ catalog ‖ "\0" ‖ kind ‖ "\0" ‖ name)`, where `catalog` is `owner/repo` |
| sealed | 70 random bits from a CSPRNG, drawn again while the chant would contain a sound-alike word (§1.1) |

`name` is the catalog's name for the card (`@publisher/slug` for an agent, the folder name for a stack), and
strings are UTF-8. "The first 70 bits" means the SHA-256 digest read as a big-endian integer, shifted right by 186.

A seed names a card for good: new versions of an agent keep its seed and chant. **Identity only.** Version-1
seeds packed game stats beside a 32-bit name hash, and at catalog scale a 32-bit hash collides. Every v1 seed
stays valid forever as an **alias** of its card (`seed_aliases`), so every chant ever printed still works.
Holo-card art and stats keep reading a card's v1 seed (its first alias) where it has one, so no card changes
how it looks.
A catalog refuses to publish a card whose seed or alias equals another card's.

### 1.1 Sound-alike words

A chant is meant to be said out loud, so a **sealed** chant never contains a word that sounds like another
word in the list: `HEW HUE KNIGHT MOAT MOTE NIGHT` (`SOUNDALIKE` in `rar_card.py`). Public seeds are derived,
so they can contain them; a listener resolves the ambiguity by proving the card (§4), not by guessing.

## 2. The card record

A catalog lists each public card as one JSON object:

```json
{"card": "rar/2", "kind": "agent", "seed": "804567312906155219201", "chant": "FORGE ANVIL ...",
 "name": "@kody-w/moving_day", "title": "Moving Day", "what": "One sentence a person understands.",
 "by": "kody-w", "version": "1.2.0",
 "files": {"stacks/moving-day/moving_day_agent.py": "41c6...a3b"},
 "seed_aliases": ["1870861920299393024"], "verified": true}
```

- `kind`: `agent`, `stack`, `egg`, `brainstem`, `archive` or `key`.
- `files`: every file the card installs, by its catalog path, with its lowercase hex SHA-256. **Proof and
  summoning use exactly these files and these fingerprints.**
- `verified`: the catalog vouches for the bytes. An unverified card can be heard and proven but never summoned.
- `chant` is redundant with `seed` and must equal `chant_of(seed)`. It's there so a page can read it aloud
  without loading the word list.

## 3. Links

A card's QR code is its link. The page is `https://kody-w.github.io/RAR/c` and the card is in the fragment, the
part after `#`, which browsers never send to a server:

| link | meaning |
|---|---|
| `c#p/FORGE-ANVIL-BLADE-RUNE-SHARD-SMELT-TEMPER` | a public card, by its chant |
| `c#t/owner/repo/FORGE-...` | a public card in a team catalog (read with the viewer's own GitHub sign-in) |
| `c#s/FORGE-.../<lock>/<title>` | a sealed card: its chant, its locked key (§5, base64url, no padding), and a percent-encoded title |

Old links keep working: `s.html#<seed>`, `s.html#stack=<name>` and `s.html#chant=<words>` open the same card.

**A sealed link is the key.** Anyone holding it, or its QR code, can open the card. The page removes the
fragment from the address bar as soon as it opens, makes no network request for a sealed card, and loads no
third-party code.

## 4. Proof

A page or tool must show a card as **proven** only after:

- **Public card:** the chant the person said decodes to the card's seed, **and** every file in `files` was
  downloaded and its SHA-256 equals the catalog's. If any file is missing or differs, the result is a failure
  and the card must not be summoned.
- **Sealed card:** the chant the person said **unlocks the card's lock** (§5): AES-GCM authentication succeeds.
  That's cryptographic proof that these seven words open this card.

A proof is never "the words match the words on the card": that would prove only that the person can read.

## 5. Sealed cards

A sealed card has an X25519 key pair. Its private key is stored in two places, and only there:

1. **Locked by its chant** (the `lock`, 76 bytes): `salt (16) ‖ nonce (12) ‖ AES-256-GCM(key, nonce, private key, aad)`,
   where `key = scrypt(chant, salt, N=2^17, r=8, p=1, 32 bytes)`, `chant` is the seven words in capitals
   joined by single spaces (UTF-8), and `aad = "rar/2 lock"`.
2. **Sealed to its owner's key**, when it has an owner (§6), so the owner's one card opens every card they own.

Anything a sealed card holds (an egg, an archive's pieces) is **sealed to its public key**:

    sealed = "RC2" ‖ ephemeral X25519 public key (32) ‖ nonce (12) ‖ AES-256-GCM(k, nonce, payload, aad)
    k      = HKDF-SHA256(ikm = X25519(ephemeral, card public key), salt = ephemeral public key,
                         info = "rar/2 seal", 32 bytes)
    aad    = "rar/2 seal\0" ‖ the sealed object's path in its catalog

`payload` is `JSON header ‖ 0x00 ‖ zlib(content)`. Binding the path into `aad` means a sealed object can't be
moved to stand in for another. Anyone with the public key can seal, so a machine backing up needs no secret.

## 6. Private catalogs

A private catalog is a private git repository with this layout. It holds nothing readable without a card:

    owner.json                    {"card": "rar/2", "kind": "key", "pub": "<base64 X25519 public key>", "lock": "<base64url lock>"}
    cards/<id>/card.json          {"card": "rar/2", "kind": "brainstem", "id": "<id>", "pub": "...", "owner": "<sealed private key>", "lock": "...?"}
    cards/<id>/<time>.sealed      sealed contents, newest last (UTC, YYYYmmddTHHMMSSZ)

- `owner.json` is the owner's card. Its `lock` is the private key locked by the owner's chant, so **losing a
  keychain never loses anything**: the chant opens it from the repository on any machine.
- `<id>` is the card's stable identity. For a brainstem, it's the hash part of its rappid (its GUID).
- `owner` is the card's private key sealed to the owner's public key (§5). `lock` is present only when the card
  has its own chant, so it can be handed to someone without handing over everything else.
- Nothing in a private catalog is ever deleted.

The vault stack (`stacks/vault`) is a timer that seals brainstems (as rapp/1 eggs, never the engine or secrets)
and Claude Code sessions (as archives) into the owner's private catalog.

## 7. Implementations

- `rar_card.py`: Python. Chants, seeds, links and proofs use only the standard library. Locks and seals need
  `cryptography`.
- `card.js`: the browser. Chants, seeds, links, public proof, and unlocking a sealed card, with no
  dependencies (scrypt and SHA-256 are in plain JavaScript; AES-GCM is WebCrypto).
- `tests/rar_card_vectors.json` is generated by `python rar_card.py vectors` and checked against both.
