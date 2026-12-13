# Make a face for a RAR card

A **face** is your art on a card. The card stays the card: the same chant, the same files, the same proof. Anyone
who meets the card can still read it, check it and summon it, with or without your art. (Spec: `../CARDS.md` §8.)

1. Make a folder here named for your pack: lowercase words and hyphens, for example `cards/faces/paper-moons/`.
2. Put your art beside it: SVG, PNG, JPEG or WebP, up to about 150 KB each. SVG must be self-contained (no
   scripts, no event handlers, no outside links or fonts; internal `#id` references are fine).
3. Write `pack.json`. `night-ferry/` is a complete example to copy:

   ```json
   {
    "pack": "rar-face-pack/1", "id": "paper-moons", "title": "Paper Moons", "artist": "Your name",
    "license": "CC-BY-4.0", "about": "One line about the pack.",
    "frame": "gilt", "foil": "shimmer",
    "palette": {"ink": "#f4efe6", "paper": "#1d1a2b", "accent": "#f2b880", "frame": "#a58fd6"},
    "back": {"mark": "RAR"},
    "cards": {
     "moving-day": {"front": {"art": "moving.svg", "subtitle": "…", "type_line": "…",
                              "text": [{"keyword": "…", "text": "…"}], "flavor": "…", "badges": ["…"], "corner": "…"}}
    }
   }
   ```

   Card names are the catalog's: `@publisher/slug` for an agent, the folder name for a stack. Frames: `plain`,
   `gilt`, `holo`, `ink`. Foils: `none`, `holo`, `shimmer`.
4. Run `python cards/rar_card.py faces` and open `cards/#p/<the card's chant>/<your pack>` to see it. Then open a
   pull request with your folder and the built `api/v1/faces/` files.

What the page always draws itself: the card's real title, the QR code on the back (made on the device, to that exact
card), and everything below the card. That's what lets every artist dress a card without anyone mistaking one
card for another.
