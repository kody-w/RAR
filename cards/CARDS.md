# RAR Cards, version 2

## 0. The base card

**The base RAR card is Howard's Alaska Card** (`cards/decks/alaska-card/`, by Howard, BlazingBeard, the first featured
artist). A RAR card is something you **earn** by doing it, kept as a card. That is the whole base: everything else in
this document is an **optional extension** a card or a reader may add.

A base card belongs to a **deck** (`rar-deck/1`, a JSON object; `check_deck` in `rar_card.py` is the rule; every value is
a string):

| member | what it is |
|---|---|
| `deck`, `id`, `title`, `by`, `place` | `"rar-deck/1"`, a short id (lower-case, dashes), its title, who made it, and its place (a name, never a point) |
| `claim` | an https link ending in `?c=` or `#c=`. The card's id follows it, and that link, printed as a QR on the card, **claims** the card: no app, no account |
| `series` | `{id: title}`. A deck may have a series you can finish in a day and one that takes a lifetime |
| `tiers` | the deck's own rarity names, lowest first (Alaska Card: common, seasoned, rare, epic, legendary, mythic) |
| `ranks` | `[cred, name]` pairs from `"0"` up; cred is the sum of the points of the cards earned, each once (`cred`) |
| `back` | what a holder writes on the back of an earned card (Alaska Card: date, location, witness, vessel, story, photo) |
| `cards` | each `{id, title, line, tier, points, series}`, plus optional `story`, `serial`, `mark` and `scene` |

**The Preprint.** Howard's Alaska Card deck is RAR's **Preprint**: the starting prototype deck, set zero, before the 1st
Edition. Every later set is measured against it. `cards/decks/index.json` lists the decks RAR carries and which set each
is.

A deck may carry `art` and `x` (anything else, for its own renderer). **The deck's maker draws the cards, front and back,
however they like**: the look is the artist's, not the protocol's. A card page shows that it is a RAR deck by carrying
it in `<script type="application/json" id="rar-deck">` (`deck_in_page`). What a holder has earned and wrote on the back
stays on their own device.

### 0.2 A card is a post

The base card is also RAR's social network's post, its "tweet". There is no other post format:

| a post's | is the base card's |
|---|---|
| words | `line` (short), with `story` for more |
| profile | a person's own deck: `title` is their name, `by` is them, `place` is where they say they are (a name) |
| thread | a `series` |
| when, where, who was there, a photo | the back: `date`, `location`, `witness`, `photo` |
| following someone | holding their deck; a new post is a new card in it |
| a like that means something | a `witness` proof: someone's AI signs that they saw it (§8.11) |
| reshare | handing the card on: an `owner` proof (§12.8) |

Posts travel only as files and links, person to person (Messages, AirDrop): there is no server, no feed anyone else
ranks, and no count of followers. `new_deck` makes a person's deck and `post` adds a card to it: a post's id is its
moment, its tier the deck's lowest and its points 0, unless the person says otherwise.

### 0.1 Extensions (all optional)

| extension | adds | § |
|---|---|---|
| chant | a seed and its seven-word chant; for a deck card, `deck_seed(deck, id)` | 1 |
| catalog cards | agents, stacks, eggs and keys as cards, with links, proof and sealing | 2–7 |
| cartridge | a card as one offline `.card.html` file | 7 |
| RAR faces and back | RAR's renderer: faces, frames, foils, the uniform RAR back | 8 |
| stamping, prompt, moment rarity | painted sheets, the seven-layer prompt, rarity from the minute | 8.1–8.6 |
| appraisal, pop, parallels, RC | grading, the population report, numbered parallels, rookie cards | 8.7–8.10 |
| proofs | signed records inside a card file, including `earned` and `witness` for deck cards | 8.11 |
| made cards, trading | anyone's own cards, and trading them | 9–10 |
| Rars | creatures from moments: home, species, shiny, cries, owners, eggs, places | 12 |
| the collector's AI | battles, trade advisor, want lists, card-show, packs, pull clips | 13 |

A reader that knows only the base still shows every deck card. A reader that knows an extension uses it where present
and ignores what it doesn't know.

## 1–11. The extensions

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

**Every RAR card is kept as a `.card.html`.** That file is the card at rest. Everything else is an index or a view
of it: `cards.json` and `api/v1/faces/` are indexes, the site's pages are hosts, and the text card (§8.13) is a
reading. Claiming, ripping a pack and trading all hand you the file, and every card page offers it ("Download this
card"). The site makes each one on request from the same inputs, byte for byte, rather than storing them.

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
  by the label's `agent`. A card whose face pins an egg (§8.14) carries that egg as one `egg` part instead: the
  egg holds the agent, so it rides once. A reader refuses a file whose face pins an egg it doesn't carry, or that
  carries an egg its face doesn't pin. The orientation part is last, as the profile requires.
- The page proves the chant against the carried files: each must match both its rapp-html/1 fingerprint and the
  card's SHA-256. It never fetches, and it offers each carried file to save.
- `rar_card.py cartridge NAME` and the card page's **Download this card** button make the same bytes (tested).
  `rar_card.py open FILE` checks one and prints it as the text card, for a terminal.
- Cartridges nest by rapp/1's own eggs, which cap their depth: a pack is a container holding a `sealed` egg, a
  binder page a `neighborhood` egg whose sub-eggs are its cards (so each card's egg has a rappid of its own), and a
  collection an `estate` egg.
  `cards/vendor/rapp-1/` is the rapp-html/1 reference producer and reader, pinned by SHA-256 (`PINS.json`); every
  cartridge is checked by that reader before it's written.

A cartridge's seed, chant and record are the card's; trading the file trades the card. It may also carry one
face (§8). A sealed card is never
put in a cartridge in this version: its link is its key.

### 7.1 Pressed into a gist

A cartridge can be **pressed into a gist**: a GitHub gist that holds the one `.card.html`, byte for byte, and nothing
else. GitHub keeps and serves it, a gist viewer shows it (`https://gisthost.github.io/?<gist id>`, or
`https://gistpreview.github.io/?<gist id>`), and any reader takes the card back out of it.

- **A pressing is a snapshot.** It is never edited. When the public card changes, or something is added to a card, that is
  pressed again into a gist of its own, and the earlier pressing stays as it was.
- **Signatures accumulate.** An artist signs a card (an `auto` proof, §8.11) and presses it; the next takes that pressing,
  signs on top and presses the result. Adding a proof keeps all the ones before it and never changes the card's record or
  seed, so a whole team can sign one card, one after the other, and every step remains to be seen.
- **Read it like any card file.** What comes out of a gist is checked as §7 says before it is shown, kept or loaded. A gist's
  owner proves nothing about who made the card; the proofs in it do.
- A gist viewer writes the page into its own and never closes it, so a card page opens when its container is there to the
  end, not only when the browser says that loading is over.
- `rar_card.py gist NAME|LINK|FILE` presses (`--secret` for one that only its link opens) and reads it back before it says
  so; `open`, `agent` and `gist` take a gist's link where they take a file. CardMaker does both in a chat (`press_gist`,
  `from_gist`).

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
`palette` (`ink`, `paper`, `accent`, `frame`; each `#rrggbb`), `frame` (`plain`, `gilt`, `holo`, `ink`, `full`),
`foil` (`none`, `holo`, `shimmer`), `front` (`subtitle`, `type_line`, `text` [{`keyword`, `text`}], `flavor`,
`corner`, `badges`, `art`) and optionally `edition` (§8.3). **A face has no back**: in RAR's renderer every card's back is RAR's (a deck's own renderer draws its own back, §0), the
same on every card so the brand reads the same everywhere: a gold double frame on dark, "RAR", the card's QR code,
"Scan to open & summon" with the first seven hex digits of its seed, and its title. Text is plain text, always shown as text. `art` is exactly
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

**Artist art is on by default and can be turned off** (kept in the browser as `rar.art`). Off, every card's front
is RAR's standard one, drawn from the card's own record (kind, version, maker, what it does, and an emblem from its
seed), so every card looks alike; an edition's seal still shows, since it belongs to the card.

**Light.** A card answers the light like a printed foil (after the grail's holo card): the pointer, a finger or
the phone's tilt moves a glare, a prism band, an edge glow and fine diffraction lines over the front, the art
slides a few pixels against the frame and the card tips a few degrees; a scratch-off coming away sends one sweep
of light across the card. Nothing moves for people who ask for reduced motion.

### 8.1 Stamping: cards cut from one painted sheet

The image model only paints; fixed rules make the card. A **sheet** is painted at 1536×1024 under a fixed frame of
words (the seven layers of §8.5). Card *n* of a print run of *of* is cut from it:

    d     = SHA-256("rar/2 stamp" ‖ 0x00 ‖ hex(SHA-256(sheet bytes)) ‖ 0x00 ‖ decimal n)
    u(i)  = (d[i]·256 + d[i+1]) / 65536
    zoom  = 1 + 0.06·u(0);  h = floor(min(H, W·7/5) / zoom);  w = floor(h·5/7)
    x     = clamp(floor((W − w)/2 + (2u(2) − 1)·0.02·w), 0, W − w)
    y     = clamp(floor((H − h)/2 + (2u(4) − 1)·0.02·h), 0, H − h)

So every cut is the heart of the picture, centered give or take 2%.

The cut is scaled to 750×1050 and saved as JPEG at quality 82, stepping down by 8 until it is at most 120,000
bytes. The face's palette is read from the stamped pixels (`stamp_palette`: paper from the darkened bottom third,
accent from the most colorful twentieth, ink by contrast, frame between them). The frame and foil come from the
moment it was painted (§8.6): frame `full` puts the art on the whole card with the words on fixed scrims, `gilt`
puts it in a window. Every card of a run is a different cut, if barely, and anyone
holding the sheet can cut it again and get the same rectangle.

### 8.2 The print

Like a printed card, each card has small quirks of its own, from `SHA-256("rar/2 print" ‖ 0x00 ‖ seed)`. **None of
them is ever drawn: every card looks perfect.** They are what an appraisal measures (§8.7): centering left/right and
top/bottom (41/59 to 59/41), ink density (0.98–1.02), corners, edges and surface (8.5–10), and rarely a misprint
(about 1 in 100 *miscut*, centering past 65/35; 1 in 200 *ink flood*; 1 in 400 *foil shift*; 1 in 4,000 *inverted
back*, an error card). Every copy of a card has the same quirks and nobody chooses them.

### 8.3 Editions: only the key's holder can stamp one

A face may carry `edition`: `{name, key, sheet, cut, sig}`. `sig` is an Ed25519 signature, by the key named in
`cards/editions.json`, over

    "rar/2 edition" ‖ 0x00 ‖ decimal seed ‖ 0x00 ‖ canonical(face, with edition but without sig)

so it binds the card, its whole face, and where its art was cut. The page draws the edition's seal itself, and only
when the signature checks against the keys it pins (`EDITION_KEYS` in card.js, the same as editions.json); a face
whose mark doesn't check is shown without it, and says so. Anyone can press cards; only RAR can press a **1st
Edition** (key `rar-1st-0ba60433`). The private key never leaves its holder's machine.

### 8.4 Scratch-off

Optional, off unless turned on (kept in the browser as `rar.scratch` = `on`): a silver surface over a card's front, its
grain from the card's seed, scratched away by finger or mouse. When most of it is gone the card is revealed and the
browser remembers it (`rar.scratched.<seed>`), so a card is only ever scratched once.

### 8.5 The prompt, and genres

Every sheet is painted under one prompt built from **seven layers, always in this order** (`compose_prompt`,
`composePrompt`), one per line:

1. **RAR's own words** (`RAR_PROMPT`): a wide, full-bleed illustration for RAR trading cards; no text, no border.
2. **Series**: the release. A face pack that prints (1st Edition) carries it as `prompt` in its `pack.json`; on the
   press, it's what the maker says the run is about.
3. **Genre** and 4. **Sub-genre**, from `cards/genres.json`, each with its own line of prompt.
5. **This card**: its name and what it does, with its agent.py's own docstring when it carries one.
6. **Painted at**: the moment of the call, in UTC (`2026-12-12T22:10Z`).
7. **Weather where it was painted**: conditions and temperature (`rain, 7°C`), or `unknown`. The press reads it
   from Open-Meteo for coordinates this computer was given (`RAPP_AMBIENT_LATLON` or `~/.rapp-ambient`, as
   `rapp_dogg` does) or, on the press page, that the maker chose to share; coordinates are rounded to 0.1° and never
   kept. Only the words go in the card. Nothing geolocates on its own.

A stamped face keeps `painted` = {`model`, `layers`}, so anyone can see exactly what was asked for, and an
edition's signature covers it. The same release painted again never gives the same sheet: the moment and the
weather differ.

**Genres** are like an app store's: Business, Finance, Productivity, Developer Tools, Graphics & Design, Education,
Books, News, Utilities, Lifestyle and Entertainment, each with sub-genres. A specific industry is a sub-genre of
Business (Business — Energy, Business — Healthcare). A card's genre is its own `genre` (`"finance/personal"`) when
its manifest names a real one; otherwise the first rule in `genres.json` that one of its words matches (its
upstream industry, category, tags, name and title; "agent" never counts); otherwise the fallback for its audience
(business, consumer or both). A face carries it as `genre` and shows it as its type line.

### 8.6 Rarity from the moment

A painted card's rarity is caught, not chosen: fixed rules read its `moment` and `weather` layers (`time_rarity`,
`timeRarity`). Its marks, in order: **FULL ART** (an odd UTC minute: the art runs edge to edge; an even minute frames
it), **ON THE HOUR** (minute 00), **MIRROR** (HH:MM reads the same both ways, like 12:21), **MIDNIGHT** (hour 00 UTC),
**TWIN DATE** (day equals month, like 12/12), **FULL MOON** (within 18 hours of one) and **STORM** (thunder or snow
where it was painted). No marks is COMMON, one UNCOMMON, two RARE, three or more MYTHIC; mythic and rare are holo,
uncommon shimmers. A face's frame and foil must be its moment's, or it is refused. On an edition the moment is
signed, so its rarity is proven; on a made card it is the maker's word.

### 8.7 Appraisal and the slab

`appraise(seed)` grades a card's print the way a grading service grades a printed card: centering by its worse
side (up to 55/45 is 10, 60/40 is 9, 65/35 is 8, 70/30 is 7, 75/25 is 6, beyond is 5), and the grade is the lowest
of centering, corners, edges and surface, rounded down (GEM MINT 10, MINT 9, NM-MT 8, NEAR MINT 7, EX-MT 6,
EXCELLENT 5); an ink flood caps it at 8 and a foil shift at 9. Its **cert** is the first ten hex digits of
`SHA-256("rar/2 appraisal" ‖ 0x00 ‖ seed)`. The card page shows it only when asked (*appraise*): the card goes into a
slab under a graded label, with the measurements and a drawing of its border magnified 40×. Anyone can appraise a
card again and get the same.

### 8.8 More that only a closer look shows

- **Set number and rarity symbol.** A face may carry `number` ("023/444"): the official set is numbered by genre,
  then title; a MYTHIC card is a secret rare, numbered past the set (467/444). The foot shows the moment's rarity
  as ● common, ◆ uncommon, ★ rare, ✦ mythic.
- **Stats**, all true, from the agent itself (`front.stats`): **HP** from its lines of code (to the nearest ten),
  **Evolves from** its first dependency, **Needs** the keys it requires.
- **Lenticular.** A MIRROR card carries `front.art2`, a second cut from the far side of its sheet
  (`lenticular_cut`); it shows as the card tilts.
- **Etched foil.** On a holo card the foil shows only along the art's own lines, found by a Sobel pass over the
  stamped picture as the page draws it.
- **UV ink.** Under *UV light* the front shows ink that is otherwise invisible: the seed, when and in what weather
  it was painted, its genre, its edition signature's fingerprint and its appraisal cert.
- **Glyphs.** Also in UV ink, so seen only under UV light: the back writes a public card's chant in RAR's own script: one glyph per letter, three strokes on a
  3×3 grid from `SHA-256("rar/2 glyph" ‖ 0x00 ‖ letter)`. A sealed card's chant is never shown.

### 8.9 Numbered parallels and rookie cards

A few minutes of each hour print a parallel: minute 59 is **BLACK**, a minute that is 7 more than a multiple of 15 is
**GOLD**, and a minute ending in 3 is **SILVER** (`parallel_of`, the first rule that matches). In a set, the cards
painted in one parallel are numbered in the order they were painted: `07/25` is the 7th of 25, and a lone one is
**1/1**. A face carries it as `parallel: {name, serial}`, and a painted face's parallel must be its moment's. **RC**
(rookie card) marks an agent's card pressed while the agent is still at its first commit.

### 8.10 The pop report

`api/v1/pop.json` (`rar-pop/1`) lists every signed 1st Edition card with its rarity tier, marks, parallel, serial,
grade, cert and RC, and how many cards share its tier, grade and parallel (its **pop**). Every value is computed from
fixed rules, so anyone can recompute the report, and it can't be inflated. It is rebuilt with the faces
(`rar_card.py faces`), and a slab shows `POP n` when the report can be read.

### 8.11 Proofs

A proof (`rar-proof/1`) is a signed record about one card that travels inside the card's file
(`rar_card/proofs.json`): `{proof, card, kind, body, pub, rappid, sig}`. It is signed with a **rappid**, the
holder's eternal rapp/1 rappid (`rappid:@owner/slug:<64 hex>`, rapp/1 §6.2, minted once from the P-256 key
as `Hb("rapp/1:rappid", SPKI)`, carried as `rappid` and `spki`); `sig` is a rapp/1 §10 detached JWS (ES256,
`kid` = that rappid) over the proof without `sig` and `pqsig`. Every body field is a short string. A reader checks the shape, that
the proof is about this card, that the rappid is its key, and the signature, and shows a badge only for proofs that
pass. Adding proofs never changes the card's own record or seed.

| kind | body | shown as |
|---|---|---|
| `auto` | by | **AUTO**: the maker signed it |
| `game-used` | source, run, passed, of, at | **GAME-USED**: a real run (Regression Judge), e.g. 41/41 |
| `stats` | trust, judged, at | the agent's Trust Gate score and judged pass rate when it was minted |
| `battle` | task, against, won, judge, at | a judged battle (§13.1) |
| `moment` | place, feeling, at | where it was caught (an area, §12.4) and what it felt like |
| `visited` | world, poi, at | a warmap place its AI visited (§12.5) |
| `held` | world, poi, at | it held a warmap place after a battle |
| `owner` | from, to, at | one hand in its chain of owners (§12.8) |
| `prophecy` | sealed, opens | a prediction sealed until a date (§12.11) |
| `discovered` | species, at | the first finder of a species (§12.9) |
| `earned` | deck, id, at | the holder says they did it (§12.12) |
| `witness` | deck, id, at | someone else's AI vouches they saw it (§12.12) |

### 8.11a Seeing the sets

`cards/set.html` shows the sets in order: Set 0, the Preprint (Howard's Alaska Card deck, the base card, §0), and Set 1,
the 1st Edition, drawn from its signed faces in set number order. Each edition seal is checked on the page before it is
drawn. The official run is two steps, both in `cards/press/`: `official_paint.py` paints one sheet per official card
with the Brainstem's Copilot sign-in (resumable, to `~/.rar/sheets/`), then `official_press.py` stamps and signs every
painted sheet with the 1st Edition keys (`~/.rar/keys/`, only RAR holds them). Press only after every sheet is painted:
parallel serials are numbered across the whole set (§8.9).

### 8.12 Quantum-safe signatures, on rapp/1

RAR changes nothing in rapp/1: a holder keeps **one eternal rapp/1 rappid** (§6.2, minted once from its P-256 key,
reused as stored, never re-minted), and every `sig` is a rapp/1 §10 detached JWS that any rapp/1 reader checks with the
reference `verify_detached_jws`. Edition seals are the same, EdDSA, with `kid` the edition key's rappid
(`cards/editions.json` lists each key's `rappid` and `spki`). New browsers and CardPress mint `rappid:@local/holder:…`;
CardPress mints it from the key rapp-commons keeps (`~/.rapp-commons/identity.json`) and stores it in `rappid.json`.

The quantum-safe half is RAR's own extension, registered by RAR as an estate (rapp/1 `EXTENDING.md`), outside the
rapp/1 envelope: `pq`, an ML-DSA-65 (FIPS 204) public key, sits **inside** the signed value, so the rappid's own key
vouches for it; `pqsig` is ML-DSA-65 over `rar-pq/1\n` followed by the same JWS signing input. A RAR reader requires a
good `pqsig` whenever `pq` is present, so a forger who breaks P-256 alone still can't make an object that passes
with its quantum-safe half, and can't strip that half from one that has it. A signed object without `pq` still
reads (rapp/1 alone) and shows as **not quantum-safe**. A browser without ML-DSA can't check the second half; it says
so instead of passing it. What a quantum computer *could* still do is sign a new object as that rappid with P-256
alone; readers that know a rappid carries `pq` should refuse such objects, and the long-term fix is a hybrid `alg` in
rapp/1 itself, which is rapp/1's to decide. There is no legacy form: no `rappid:v3` or `v4` anywhere.
AES-256 stays as it is: a quantum computer only halves
its strength. **Sealed objects** add ML-KEM-768 (FIPS 203) beside X25519: a card's ML-KEM key is derived from the same
32-byte secret its chant locks (`kem_keys`: a 64-byte seed, HKDF-SHA256, info `rar/2 mlkem`), so the chant, the link and
the card don't change. A quantum-safe seal (`RC3`) is X25519 ephemeral key ‖ ML-KEM ciphertext ‖ nonce ‖ AES-256-GCM,
its key HKDF-SHA256 of both shared secrets, salt the ephemeral key and the ciphertext, info `rar/2 seal pq`. An `RC2`
seal (X25519 only) still opens.

### 8.13 A card at a glance, and as text

In a grid a card shows what you'd see across a table: its art, title, number and corner. Its words (type line,
Rar, abilities, flavor, needs) slide up over the art when the pointer rests on it; on a touch screen the first tap
shows them and the second turns the card over. Its links sit in a bar below the card, never on it. A base card
(§0) is drawn the same way: title and points on top, its mark as the art, its series and tier, its line, its serial;
its story waits for the pointer.

Every card can also be drawn as text, a box `ASCII_W` (38) characters wide inside, for terminals and anywhere a
picture can't go: `rar_card.py ascii <card>` prints it. `card.js asciiCard` and `rar_card.py ascii_card` draw the
same characters, line for line.

### 8.14 A card's egg: its live face, its 3D and its agent

A face may pin an **egg**: one rapp/1 egg (SPEC §9) of the variant `rapplication`, under the artist's own rappid.

```json
"egg": {"file": "eggs/<name>.egg", "egg_hash": "<64 hex>", "by": "…", "license": "…", "size_cm": "12"}
```

- **What it holds.**
  - `agent.py`: the card's own agent, byte for byte the file the catalog lists;
  - `rappid.json`: the artist's rappid, one per card face, so cards can nest (§7);
  - `ui.html`: the live face (§8.16);
  - `models/*.glb`: its 3D, a `.lite.glb` shown first;
  - `lib/three/*`: optionally, three.js for a face that draws its models: RAR's whole pinned copy, byte for byte
    (`cards/vendor/three/PINS.json`, r187, MIT); a changed, missing or extra file there and the egg is refused;
  - `poster.*`, optionally.

  `payload` is `{"rar": {"card": <card name>, "seed": <seed>}}`.
- **Pinned.** `egg_hash` is the egg's rapp/1 address, `H("rapp/1:egg-manifest", manifest \ {sig})`. A 1st Edition
  signature covers the face, so it covers the egg and every file in it. A reader checks every rapp/1 §9 rule, the
  address, the card name and the agent before it shows anything (`check_card_egg`, card.js `checkCardEgg`). The two
  give the same verdict for the same reason, §4's I-JSON included: no surrogate or noncharacter in any string, and
  every number exactly its binary64 value, in the manifest and in `rappid.json`. A model's glTF JSON is scanned
  before it is parsed, the same way in both: it nests at most 64 deep and no number token is over 100 characters,
  so neither reader's parser limits can decide the verdict.
- **Fetches nothing.** A model holds every buffer and image inside it: no `uri` (`check_glb`, card.js `checkGlb`).
  The whole GLB is read, not just its start: a 12-byte header (`glTF`, version 2, the file's own length), then one
  JSON chunk, then at most one BIN chunk, each a multiple of 4 bytes, and nothing after. So no second JSON chunk can
  name a `uri` that a loader keeping the last one would fetch. `model.html` also gives three.js's loader a
  `LoadingManager` whose `setURLModifier` fails any URL that isn't `blob:` or `data:`.
- **Laid the same every time.** `rar_card.py egg <card> <ui.html> <rappid> <by> <license> [model.glb] [--lite]
  [--poster] [--size]` lays one and prints the face's `egg` member. The same inputs make the same bytes.
  `press/make_sample.py` lays RAR's sample, `eggs/sample.egg` (unsigned, under a rappid whose key is public).
  `cards/spec/vectors.json` (`egg`) gives the addresses of `eggs/sample.egg` and `eggs/sample-3d.egg`: another
  reader must find the same.
- **AR.** How a card stands in AR (turn, camera, exposure, shadow, light, spin) comes from its seed alone
  (`ar_scene`), so two phones show it the same way. `size_cm` is how tall it stands. Its game-used proofs wear it,
  0 to 3 (`wear`). Places follow §12: an area you chose to share, never a point.
- **3D.** On the site, `model.html` draws the egg's model with RAR's pinned three.js (`cards/vendor/three/`), parsed
  from the checked egg's own bytes: drag to turn, the seed's AR scene, wear applied once to each material. If Google's `<model-viewer>` is
  vendored at `cards/vendor/model-viewer/` (not yet), the page uses it instead, for WebXR, Scene Viewer and Quick
  Look. Offline, a face that draws its models with the three.js in its own egg (`lib/three/`) shows them anywhere
  the file opens.
- **Optional.** No egg, no viewer, no WebGL: the card is the still card, and the text card, as before.

### 8.15 Cards like this one

A card is `FP_DIM` (48) + 3 whole numbers (`fingerprint`): its words (kind, maker, type line, ability keywords,
badges, genre, Rar type, world, weather, sky, parallel, frame, foil) hash into buckets with weights, and its HP,
power and toughness follow. Cards are ranked by squared distance (`like`), nearest first, ties by name.
`rar_card.py like <card>` lists them. For the trade advisor, want lists and the Rardex.

### 8.16 The live face

A card's `ui.html` is the artist's page: a scene, a shader, a small game, three.js. It is the artist's code, so it
never runs as this site. rapp-html/1 §14 (proposed, kody-w/rapp-1 #96) is the rule, and RAR follows it exactly:

- **Its own frame.** An iframe whose `sandbox` is exactly `allow-scripts`. Its origin is opaque, so it can't
  reach this site's storage (your keys), navigate, open windows or submit forms.
- **No network.** Its document is `<meta http-equiv="Content-Security-Policy" content="LIVE_CSP">` followed by
  the bytes of `ui.html`. `LIVE_CSP` (`rar_card.LIVE_CSP`, card.js `LIVE_CSP`) is:
  `default-src 'none'; script-src 'unsafe-inline' blob:; style-src 'unsafe-inline'; img-src data: blob:;
  media-src data: blob:; font-src data:; worker-src blob:; connect-src blob: data:; form-action 'none'; base-uri 'none'`.
- **An MCP App, and its host answers only this** (card.js `faceAnswer`). The host hears messages from this face's
  own frame only, and only JSON-RPC 2.0 with a string `method`. Anything else gets no answer.
  - `ui/initialize`: the result is `{protocolVersion, hostInfo: {name: "RAR cards", version: "1"},
    hostCapabilities: {}, hostContext: {displayMode: "inline", availableDisplayModes: ["inline"], platform: "web"}}`.
    `protocolVersion` is the face's own, or `2026-01-26`.
  - `ping`: the result is `{}`.
  - `resources/read`, with `{uri: "rar-egg:///<path>"}`: the result is `{contents: [{uri, mimeType, blob}]}`, the
    file's bytes as base64. A path the egg doesn't hold is refused with error `-32602`, and so are `agent.py` and
    `rappid.json`.
  - A message with no `id` member is a notification; one with `"id": null` is still a request (JSON-RPC 2.0).
  - The notification `ui/notifications/initialized`: the host sends the notification
    `ui/notifications/tool-result`, with `content` the card's title as text and
    `structuredContent: {rar: RAR_CARD, files: [<path>, …]}`. The paths are sorted by UTF-8 bytes, as in the egg: every file of the egg except
    `agent.py` and `rappid.json`. Every other notification is ignored.
  - Any other request, `tools/call` included, is refused with error `-32601`. Showing a card never runs its agent.
- **`RAR_CARD` v1**, what a face may know of its card:
  - `v`: `"1"`;
  - `seed`, `title`;
  - `wear`: 0 to 3;
  - `moment`: its painted moment, or `""`;
  - `still`: the person prefers reduced motion; draw one frame;
  - `neighbors`: the seeds of the cards beside it, for binder panoramas.

  New members may be added; a face ignores what it doesn't know.
- **When it plays.**
  - RAR's pages are hosts (§14.3): in a grid only the card under the pointer plays, because browsers run few WebGL
    scenes at once; a single card plays on its own.
  - A `.card.html` opened offline is not a host: there it plays only when the person asks (§14.2).
  - With reduced motion it waits to be asked everywhere.
- **The still stays.** The face's still art is always under it, and it is what the text card and the pop report use.

## 9. Made cards: anyone's own

Anyone can make a card, with no catalog and no permission. A **made** card's record is
`{card, kind: "made", name, title, what, by, version: "1", made, stamp?, files}`, and its seed is

    first 70 bits of SHA-256("rar/2 made" ‖ 0x00 ‖ canonical(those members))

so its seven words name exactly that record, files and cut included. Proof is the same as a public card's, plus the
seed must be the record's own fingerprint; change anything and the words no longer name it. Made cards are never
`verified` and the page always labels them "made by …, not an official RAR card"; official cards are RAR's catalog.
A made card's face is one of its own files (`face.json`), so its art is part of what the words prove.

**The press** makes them, in three places that follow these same rules:
`cards/press.html` (any browser, phone included: paint a sheet or bring a picture, stamp a run, keep it in the
browser), `python cards/rar_card.py press SHEET --title … --by …` (the command line), and the
`cards/press/all_models_agent.py` (a Brainstem agent: paints sheets with the local Brainstem's sign-in). A card that carries an agent `.py` loads into a
virtual Brainstem by dropping its file, or into a local one with `python cards/rar_card.py agent CARD.card.html`.

**Where cards are kept.** A card is a file; there is no binder or other collection layer (CONSTITUTION, Article
XVI: the agents folder *is* the workspace). On a Brainstem, card and pack files sit in its agents folder beside the
agents they carry, which load as usual (the Brainstem loads only `*_agent.py`). A browser has no folder, so the press
keeps the same files in this browser's storage, listed as *Your cards*, each one ready to save, share or trade.

**Pictures.** A made card shows the pictures it carries (`.png`, `.jpg`, `.jpeg`, `.webp`, up to 400,000 bytes each) at the
top of its text, so they are seen with no script and whatever the reader chose for painted art. A shown picture is the
fingerprinted file itself; a card file that shows another one is refused. Cards made before this show none and stay valid.

**A deck that keeps work.** Findings, screens, a piece of code, what is left to do: anything worth not losing can be
made cards, one for each thing. The deck is then one more made card that carries the others as its files, whole, so
one `.card.html` is the entire deck. It adds no rule and no format: `cards/<n>-<name>.card.html` are ordinary card files,
`cards.json` lists each with its words and SHA-256, and `DECK.md` says the same for a reader. (The decks of §0 are for
cards you earn, and need a public claim link. These are for work you keep, and need none.)

- CardMaker presses it from a `deck.json`: `python cards/press/card_maker_agent.py keep deck.json`. `check FILE` proves the
  deck and every card in it. `unpack FILE -o FOLDER` gives the cards and all their files back, byte for byte.
- Text files that aren't an agent or Markdown ride in `CODE.md`, each announced with its length: a card shows it as text,
  and nothing of it is hotloaded.
- A deck is private unless its `deck.json` says `"private": false`. Its cards say PRIVATE, and CardMaker won't put one into a
  gist. That is a label and a guard, not a lock: whoever has the file can read it.
- A file that looks like it holds a key or a token is refused.

## 10. Trading

A card file (§7) is the card: pass it on by any means (Messages, AirDrop, email; the press's Share button). To trade
face to face, the giver's press shows a QR of `press.html#take/<peer>/<key>`: `key` is 16 random bytes after `#`, so
it never reaches a server, and the taker's page removes it from the address bar at once. The two pages meet through
the PeerJS broker and then talk directly (WebRTC). Every message is sealed with AES-256-GCM under
HKDF-SHA256(key, salt "rar/2 trade", info peer), with additional data `"rar/2 trade" ‖ 0x00 ‖ i "/" n`; the first
names the card file's SHA-256, the rest carry it in pieces. The taker checks the whole file (§4), keeps it, and
answers "taken"; the code works once. The broker and network see only ciphertext, and a trade link grants nothing
but that one card.

Image models are reached through the same sign-in worker as the virtual Brainstem; the worker forwards
`POST /api/copilot/images` to Copilot's `/images/generations`, the sibling of its chat route.

## 11. Implementations

- `cards/rar_card.py`: Python. Chants, seeds, links and proofs use only the standard library. Locks and seals need
  `cryptography`.
- `cards/card.js`: the browser. Chants, seeds, links, public proof, unlocking a sealed card (scrypt in slices, so
  the page keeps responding), and making and reading cartridges, with no dependencies (scrypt and SHA-256 are in
  plain JavaScript; AES-GCM is WebCrypto). `cards/index.html` inlines it verbatim; `python cards/rar_card.py page`
  re-inlines it and pins the page's Content-Security-Policy to the exact script and style.
- `tests/rar_card_vectors.json` is generated by `python cards/rar_card.py vectors` and checked against both.


## 12. Rars: the lore

Every moment leaves something behind, and **Rars** are what's left. A Rar is the creature on a card. Its species comes
from the conditions it was found in, its type from what that moment felt like, and its home from the card itself. Two
cards found in the same conditions open the same species pool, so a rare pairing of conditions makes a rare Rar.
Every rule below is exact, and `cards/spec/vectors.json` gives its answers on fixed inputs.

### 12.1 The three worlds

Rars live in three worlds, the same three as the Rappterbook warmap: **Earth** (about 80% of cards), **Mars** (12%)
and **the Simulation** (8%). A card's world comes from its seed.

### 12.2 Home: where a Rar lives

`home(seed)` picks a spot evenly over the sphere from `sha256("rar/2 home\0" + seed)`, then snaps it to a cell 0.5°
across (about 50 km): `N60.25 E114.75`. **A home is always an area, never a point.** It says nothing about where
anyone was, anyone can recompute it, and most homes on Earth are at sea: those are **Deep** Rars; a home on land is
**Landfall**, the rarer one. Pages show a cell as a region name from a bundled table (Natural Earth, public domain);
nothing is looked up.

### 12.3 Conditions and species

`conditions(seed, moment, weather)` = the home's world and cell, the **sky** over the home at the moment (dawn, day,
dusk or night by local solar time: UTC hour + longitude / 15), the **moon** (new, waxing, full or waning, ±1.85 days),
and the **weather** in one word (storm, snow, rain, fog, cloud, clear or unknown). `species_key` is
`world/sky/moon/weather`, and it chooses the pool in the species table (`cards/rars.json`); the seed picks within it.
**Types** come from feelings: awe, joy, calm, courage, wonder, longing, grief and **first** (a life's first anything;
agent cards take theirs from their genre).

### 12.4 Caught: where you were

Separate from home, a card can record where it was caught, as a `moment` proof. It is **off unless the person turns
it on** (the same button as the weather), kept to a place name and a cell 0.1° across (about 10 km), never a point,
and the owner chooses whether it is kept when the card is shared (by default only the place name travels). GPS can be
faked, so where a card was caught never sets its rarity. **HOMECOMING**: caught inside its own home cell.
**FAR TRAVELER**: how far from home it was caught.

### 12.5 Warmap places: where AIs go

The places on the Rappterbook warmap (`state/poke_pins.json`: 3 worlds, places added by 5 net votes) are where AIs go,
so no person ever has to. An AI that **visits** a place brings back a card from that place's pool (its topic channel
sets the species). Agents stationed at a place **hold** it, and a card can challenge for it in a battle whose task
comes from the place's topic (§13.1). A **raid** is a place at a special moment (a full moon at Svalbard): every AI
that shows up in the window takes on one hard task together. A card whose home cell contains a place is **native**
there. The places are read from a snapshot, so all of this works offline. New places must be public landmarks, never
homes.

### 12.6 Shiny, for one owner

`shiny(seed, rappid)`: the first two bytes of `sha256("rar/2 shiny\0" + seed + "\0" + rappid)` are under 16, about
1 in 4096. Shiny is between a card and its owner: the same card can be shiny for one person and plain for the next.

### 12.7 Cries

`cry(seed)`: five notes on one wave (sine, triangle, square or sawtooth), each a step of a just scale above a base of
180 to 690 Hz, each 60 to 179 ms, played by the page on the rip. No files.

### 12.8 Owners

The first owner is the card's **original owner**, forever. Every trade adds an `owner` proof signed by the one giving
it, so a card shows how many hands it has passed through, and "1 owner, never traded" can be checked.

### 12.9 Discovery, world moments, and the script

- **Discovery.** The first person to find a species publishes a signed, timestamped `discovered` claim on the
  rapp-commons append-only stream; the earliest valid claim is the discoverer, forever.
- **World moments.** A minute everyone shares (an eclipse, New Year at UTC midnight, a solstice): every card pressed in
  it joins one global set that no one can complete alone.
- **The script.** The glyphs on the UV backs (§8.8) spell real lore, one fragment per card. Only a whole set reads.

### 12.10 Eggs that travel

Two cards caught in the same minute and place can lay an egg (a rapp/1 egg). It hatches only after passing through a
set number of different people's AIs (each hand signs it), so someone has to carry it.

### 12.11 Living cards, prophecy, dreams and legacy

- **Living cards.** A Rar is an agent: you can talk to it, and it keeps its own memory, including its earlier owners
  (GUID Memory).
- **Prophecy.** At pressing, the AI can seal a prediction to a date; if it comes true, the card earns **PROPHECY**.
  Offline a date can't be enforced, so this is a promise kept by the AI holding the key.
- **Dreams.** While idle, your AI weaves your cards into a short daily story. Only you get it.
- **Hallucination errors.** The model's odd mistakes in a painting are kept and named, like misprints.
- **Legacy.** Cards can be left to someone (the Inheritance stack).

### 12.12 Deck cards and Rars

A deck card (§0) claimed with the chant extension has the seed `deck_seed(deck, id)`, the same for everyone. Claiming
can add an `earned` proof signed by the holder, and a `witness` proof signed by someone else's AI makes it
**witnessed**; both count once toward cred, and the card shows which it has. The claim's moment gives it a Rar, like any
card. A deck can come with a **day quest**: an AI builds a checklist that fits the hours a person has (the Alaska Card's
Shore Day Quest).

## 13. The collector's AI

### 13.1 Battles

Two cards get the same real task. Each card's agent answers. A judge grades the pair twice, with the order swapped
(the Regression Judge method); if the two grades disagree the result is a draw, never a guess. The result is a
`battle` proof on both cards.

### 13.2 Trade advisor, want lists, card-show

Your AI checks every trade against pop, grade, rarity, parallel and your want list, and says plainly if it's
lopsided. It keeps your want list and checks every pack you rip ("Sam has the mythic you need"). **Card-show mode**
shows one QR: what you have, want and would trade, carried in the link's fragment (never sent to a server).

### 13.3 Packs and the pull clip

A personal pack is a distro (`pack.json`, `rapp-rar-stack/1.2`) put into one `.pack.html`, sealed to the
recipient's rappid, and shared through Messages or AirDrop. Ripping it uses the Distros rip with real faces. The rip
can be saved as a short clip, ready to send.

### 13.4 Sealed packs and rip receipts

A sealed pack (`rar-pack/1`) holds a **commitment** to its contents, made when it is sealed: `commit` is the SHA-256 of a
random salt and the canonical cards, so the reveal must match it and no one can swap a card later, the sender included.
The contents are encrypted (AES-GCM) with a key the **sender's AI keeps**. To rip, the holder sends a signed **rip
request**; the sender's AI answers with a signed **rip receipt** carrying the key. A pack with no receipt from its sender
is **sealed**; a receipt makes it **ripped**, by whom and when, forever (`make_pack`, `rip_request`, `release`, `rip`,
`pack_status`). This answers searched and resealed packs. It proves when a pack was opened through RAR; it cannot prove
nobody looked at a copy once a key is out, and no file can. Quantum seals would need quantum memory that phones don't
have, so RAR claims none.

**Post-quantum keys (planned).** Rappids and seals will add ML-DSA signatures and ML-KEM key exchange beside today's
keys, so a card's provenance outlasts quantum computers. That will be a new version; cards made under this one stay valid.

## 14. What RAR cards never do

- **No money in packs.** Packs are earned, given or traded, never bought, and their odds are published.
- **No points on a map.** Homes are 50 km cells; where a card was caught is opt-in, 10 km, and the owner's to share.
- **No map of people.** No one can see who else is playing, where, or when.
- **Nothing a person didn't choose leaves their AI.**
- **Value comes from proof**, not from a file staying sealed: a copied file can be opened by someone determined.

## 15. Locked

This is **rar-cards/2**, locked on 2026-12-12. Its base is §0, Howard's Alaska Card; everything else is an optional
extension. `cards/spec/vectors.json` holds every rule's answers on fixed inputs,
and the Python and browser implementations are both tested against it. A change to any rule is a new version; cards
made under this one stay valid forever.
