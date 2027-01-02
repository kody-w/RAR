# Creature sheets

A creature sheet is a printed page with a QR code and a paper creature, both pulled apart. Fold line A onto line B and both are whole.
Then [creatures.html](https://kody-w.github.io/RAR/cards/creatures.html), the decoder, wakes the creature on top of the camera picture.

## Two kinds, never mixed

| | Public sheet | Private sheet |
|---|---|---|
| Holds | a card's public link | a key, locked by a private chant |
| Show it | to anybody, to a whole crowd | to nobody |
| Its chant | the card's seven public words | seven words only you know |
| Scanned | the creature wakes, its card opens | the creature sleeps until it hears its chant |

**A public chant is never a PIN.** It is printed on a card and anybody can read it. A private chant is drawn by chance when the sheets are made, is
shown once and is kept nowhere.

## Open a private sheet

1. Fold A onto B from the left, then from the top. Press it flat.
2. Open the decoder and show it the sheet, or pick a photo. Use the decoder, not the phone's own camera app, which may keep what it scans.
3. Type the chant. Capitals and commas don't matter, and most one-letter slips are mended.

**Chant forgotten?** Any two of the three sheets open it without. So keep the three in different places, and keep no photos of them, folded or flat.

## What protects it

- **The chant**: seven words of 1,024, drawn by chance, are 70 bits. Each guess takes 2,000,000 rounds of PBKDF2.
- **The places**: one sheet without its chant says nothing useful. Two sheets are the key.
- **Not the fold**: it hides the code from a passing glance and makes the sheet a thing to keep. Who has the paper, or a good photo of it lying
  flat, can put it together. Photos of two sheets are as good as the two sheets.
- **The page sends nothing and stores nothing**: its content security policy refuses requests in the background, and the code makes none. Saved together with `card.js`, `creature.js`
  and `creature-page.js` from the same folder, it can be served from your own machine when this site is gone.

Two limits. Whoever can change any page at this address could read a key typed in here, so for a key that matters use your own saved copy. And the
key's checksum notices a wrong chant, not a forged sheet: after opening, compare the key's public half (`age-keygen -y`) with the one you know.

## The format

A public code is a card's link: `https://kody-w.github.io/RAR/cards/#p/<seven-words>`. Other links are refused.

A private code is `RAPPKEY 2 <mark> <n> <data>`:

- `mark`: 8 hex digits that say which sheets belong together. `n`: 1, 2 or 3.
- `data`: 82 bytes in base32 (RFC 4648, no padding): 37 bytes share, 8 bytes salt, 37 bytes locked key.
- The key is the 58 characters after `AGE-SECRET-KEY-1`, 5 bits each, with 6 zero bits in front: 37 bytes.
- Share `n` is `key XOR n*r` byte by byte in GF(256) (polynomial 0x11B), with the same 37 random bytes `r` for all three sheets.
- The locked key is `key XOR PBKDF2-HMAC-SHA256(chant, "rapp-paper-key" + salt, 2,000,000 rounds, 37 bytes)`. The chant is its seven words in
  capitals with single spaces. The key's own checksum (BIP-173) says whether the chant was right.

On paper, a strip of 12 modules filled by chance parts the code in the middle, from the left and, with two folds, from the top.

`tests/test_creature_sheets.py` opens sheets that another program made, folds, tilts and photographs sheets in the computer, and reads them back.
