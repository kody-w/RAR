# Cards and decks, redrawn for playing with real agents

A suggestion, from what the public RAR has on 25 December 2026. Nothing here is decided except the nine locked cards of
[this deck](deck.json). What is marked *tried* ran in a fresh Brainstem with `python3 prove_cards.py`.

## The idea in one line

**A deck is a folder of cards, any Brainstem is the table, and a played card does its work with its own agent.py.**

```mermaid
flowchart LR
  L["One list of every deck and card"] -->|"look up"| F["The file, on a GitHub release (counted)"]
  F -->|"drop it in"| D["Your deck folder"]
  D --> T["The table: one agent.py in any Brainstem"]
  T -->|"checks the fingerprint, asks once"| A["The played card's own agent.py"]
  A -->|"what it really found"| T
  T --> W["Any window: chat, phone or play.html"]
  T --> R["What really ran, written down"]
```

## What stays, what changes

| Piece | Today | Redrawn |
| --- | --- | --- |
| A card | One `.card.html` with an agent.py | The same. Its face says whether it is a **tool** (does work) or a **word** (a question, a promise) |
| The agent in it | Says what the card says, takes no input | A tool card carries the real agent from RAR, unchanged. 13 of the game's 17 helper cards already share their name with one |
| A deck | Five things with that name | One: cards that belong together, by fingerprint. Old files stay readable |
| The table | A web page that knows no agents | One agent.py. The page becomes a window to it |
| Loading | Every card into the agents folder | Only the table. *Tried: 27 cards loaded make each message 12,543 characters about tools, the table with 40 cards 3,180, none 2,361* |
| A hit | A number on the card | The same number, but a tool card only hits when its agent found something. The odds have to be counted again: that is standard play, version 3 |
| A battle | A model speaks for both cards | Both agents run on the task, and the judge sees what came back |
| Where files are | In the site, or nowhere, until 25 December | On releases, one file for each version. The site looks up which are there, and GitHub counts |
| Finding a deck | Nobody linked to them until 25 December | One word in the menu, one list made from the folders |

## How a turn goes

1. You say which card you play, and on what: “Log Detective, on shop.log”.
2. The table reads that card's file, checks its fingerprint, and the first time asks **you**: who made it, and what it will be given.
3. It runs the card's agent apart from the Brainstem, with only that. *Tried: it found the 12 time-outs in the log, in 0.1 seconds. A changed card was refused.*
4. What it found is on the table. The rules decide what that is worth, and Ghost answers.
5. What ran is written down: which agent, on what, with what result. Only that can close a real card, with its own test.

A match is still a match and mints no proof. A battle does, and only when both agents ran.

## In which order

1. **Right downloads, counted.** The store gave an old file or an error. **Done on 25 December.**
2. **One list and one door.** Made from the folders. Small, and everything after it is found by somebody. **Done on 25 December:** `decks/index.json` and RAR's page `cards/decks/`.
3. **Tool cards carry their real agent.** A change in how decks are pressed, about one line for each card in a deck.
4. **The table agent**, first without rules. **Built on 25 December:** the [Card Table](../../../card-table/README.md). It asks you on a page,
   shuts the card in on a Mac, and writes down what ran.
5. **The rules move in.** The table starts the `engine.js` that is there. No second copy. Then count the odds again.
6. **Two people, and a phone.** Only now, because it needs all the others.

## What the site can and can't do with files on a release

This is how the AIBAST library does it, and what was found when trying it here.

- A link to a file on a release works from every page, and GitHub counts it. No account, no cookie.
- A page can't *read* such a file: GitHub doesn't allow it for scripts. So a page that shows a card reads it from the repository, which isn't
  counted, and the download button goes to the release, which is.
- The count is the least it can be. It counts takes, not people.
- A release holds at most 1,000 files. RAR would start with 389 agents (10 MB) and 455 cards (145 MB), on two releases.
- A replaced file starts again at zero. So a file is never replaced: its name holds its fingerprint, and versions are added up.
- A page links only to what the list says is there. If it isn't, it gives the file from the repository. AIBAST doesn't have this step.

## What not to do

No app only for cards, no change to the Brainstem's engine, no second format, no binder, no money in packs, and no card that runs because it was opened.
