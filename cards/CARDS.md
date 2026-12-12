# RAR Cards, version 2

A **card** is how anything in RAR is named, carried, spoken, proven and opened: an agent, a stack, an egg, a
brainstem, a backup archive, or a key. Every card has a **seed**, a seven-word **chant** that *is* the seed, and a
**link** (its QR code). There are two kinds of card:

- A **public card** is listed in a catalog (RAR, or a team's private catalog). Anyone can hear, prove and summon it.
- A **sealed card** is in no catalog. It holds a private key, locked by its chant. Only its holder can open it.

This document is the contract. `cards/rar_card.py` is the reference implementation, `cards/card.js` is the browser
implementation, `cards/index.html` is the card page, and `tests/rar_card_vectors.json` are test vectors both must reproduce byte for byte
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

A card's QR code is its link. The page is `https://kody-w.github.io/RAR/cards/` and the card is in the fragment,
the part after `#`, which browsers never send to a server:

| link | meaning |
|---|---|
| `cards/#p/FORGE-ANVIL-BLADE-RUNE-SHARD-SMELT-TEMPER` | a public card, by its chant |
| `cards/#t/owner/repo/FORGE-...` | a public card in a team catalog that is public on GitHub (`api/v1/cards.json` at its root) |
| `cards/#s/FORGE-.../<lock>/<title>` | a sealed card: its chant, its locked key (§5, base64url, no padding), and a percent-encoded title |

Old links keep working: `s.html#<seed>`, `s.html#stack=<name>`, `s.html#chant=<words>` and `s.html#pair=...`
hand their fragment to the card page.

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

## 7. Cartridges: a card you can hand to someone

A **cartridge** is one `.html` file that *is* the card: the card page, holding the card record, the word list and
every file the card lists. It opens in any browser, offline, and proves itself with no network at all. It is a
[rapp-html/1](https://rapp1.si/protocols/rapp-html/1/) container in the **in-place** form (that profile's §13), so
any rapp-html/1 reader can check it and a host can offer to add what it carries:

- The page outside the region is `cards/index.html` with two changes: `connect-src 'none'` in its
  Content-Security-Policy, and two data elements before its script, `<script type="application/json"
  id="rar-card">` (the card record) and `id="rar-words"` (the word list), each `canonical()` JSON with every `<`
  written `\u003c`.
- The region (before `</body>`) has one `application` part: `rar_card/manifest.json` (the store label,
  `rapp-application/1.0`, `ui` `index.html`), `page.json` (the page's fingerprint; `network` empty; `unused`
  `kody-w.github.io` and `raw.githubusercontent.com`, which the page names but a cartridge never contacts), and
  each card file at `rar_card/files/<catalog path>`. An agent card also carries its `.py` as an `agent` part, named
  by the label's `agent`. The orientation part is last, as the profile requires.
- The page proves the chant against the carried files: each must match both its rapp-html/1 fingerprint and the
  card's SHA-256. It never fetches, and it offers each carried file to save.
- `rar_card.py cartridge NAME` and the card page's **Download this card** button make the same bytes (tested).
  `cards/vendor/rapp-1/` is the rapp-html/1 reference producer and reader, pinned by SHA-256 (`PINS.json`); every
  cartridge is checked by that reader before it's written.

A cartridge's seed, chant and record are the card's; trading the file trades the card. It may also carry one
face (§8). A sealed card is never
put in a cartridge in this version: its link is its key.

## 8. Faces: artists' art on a card, never the card

A **face** is art and words an artist puts on a card: colors, a frame, a foil, a picture for the front and the
back, a subtitle, a type line, up to four lines of text, a flavor line, badges and a corner mark. A card can wear
many faces from many artists, or none. **A face never changes the card**: the card record, its seed, chant, files,
fingerprints and proof are the same with every face, and a reader that knows nothing about faces still reads the
card. Faces live beside the catalog, not in it:

    cards/faces/<pack>/pack.json             an artist's pack (source), plus its art files
    api/v1/faces.json                        which faces each card has, and who made each pack
    api/v1/faces/<pack>/<kind>__<name>.json  one face, resolved for one card (what a page loads and a cartridge carries)

`<name>` drops a leading `@` and writes `/` as `__`. A link may name a face after the chant
(`cards/#p/<words>/<pack>`); a reader that doesn't know the face shows the card plainly.

**A face is `rar-face/1`**, a JSON object with exactly these members (`check_face` in `rar_card.py` is the rule):
`face`, `pack` (lowercase words joined by hyphens), `card` (the card's name), `title`, `artist`, `license`,
`palette` (`ink`, `paper`, `accent`, `frame`; each `#rrggbb`), `frame` (`plain`, `gilt`, `holo`, `ink`),
`foil` (`none`, `holo`, `shimmer`), `front` (`subtitle`, `type_line`, `text` [{`keyword`, `text`}], `flavor`,
`corner`, `badges`, `art`) and `back` (`mark`, `art`). Text is plain text, always shown as text. `art` is exactly
one of `svg` (text) or `png`, `jpeg`, `webp` (base64), up to 200,000 characters.

**What the page keeps for itself**, so that art can't mislead anyone about which card this is or whether it's real:

- The card's title on the face is the catalog's title. A face adds a subtitle; it can't rename the card.
- The QR code on the back is drawn by the page, on the device, from the card's own link. A face can't supply one.
- The chant, the proof, the verified state, Summon and Download are drawn below the face, by the page, never on it.
- Art is shown only as an image (`<img src="data:...">`), so it can't run code or load anything. The checker also
  refuses SVG with scripts, event handlers, embedded documents or outside links, so a face is safe anywhere.

**A pack** (`rar-face-pack/1`, folder name = `id`) has `title`, `artist`, `license`, `about`, the face defaults
(`palette`, `frame`, `foil`, `front`, `back`), and either `cards` (`{card name: {front, back, palette, frame, foil,
artist}}`, where an `art` member may name an SVG, PNG, JPEG or WebP file in the pack folder) or `"content":
"holo_cards"`, which dresses every card in `cards/holo_cards.json` with its holo title, abilities, flavor and art.
`python cards/rar_card.py faces` builds the served files; CI checks them (`faces --check`). How to make a pack:
`cards/faces/README.md`.

**A cartridge carries its face** as `rar_card/face.json` (the served bytes, unchanged), so a traded card keeps its
art offline. Trading the file trades the card *and* the dress it wears.

## 9. Implementations

- `cards/rar_card.py`: Python. Chants, seeds, links and proofs use only the standard library. Locks and seals need
  `cryptography`.
- `cards/card.js`: the browser. Chants, seeds, links, public proof, unlocking a sealed card (scrypt in slices, so
  the page keeps responding), and making and reading cartridges, with no dependencies (scrypt and SHA-256 are in
  plain JavaScript; AES-GCM is WebCrypto). `cards/index.html` inlines it verbatim; `python cards/rar_card.py page`
  re-inlines it and pins the page's Content-Security-Policy to the exact script and style.
- `tests/rar_card_vectors.json` is generated by `python cards/rar_card.py vectors` and checked against both.
