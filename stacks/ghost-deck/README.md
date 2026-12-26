# Ghost Deck

Turn "make it better" into cards, and play them against somebody who doubts you.

"Improve the app" is too loose a job for an AI. It changes something, scores itself, and goes round again. A Ghost Deck
makes the work small and honest first. Each thing to improve is a card, and a card needs a place, a fix and a test. Then
Ghost, a second AI, holds the parts nobody has cleared up and the mistakes that really happened, and doubts every fix.
What is left at the end is a list you can start on.

**For an AI:** give it [SKILL.md](SKILL.md). It carries the whole way of working, from the first look to the last proof.

**See one:** serve this folder (`python3 -m http.server`) and open `match.html?deck=lemonade-stand`. The stand is invented, and shows only the planning.

**See the work too:** `match.html?deck=flatmates-ledger` is a small tool made better, and `?deck=missing-order` is a bug hunt.
Both projects are invented, but the work on them is real: `before/` and `after/` hold the code, and `test_ghostdeck.py`
checks that the test of every closed card fails on the first and passes on the second.

## New here? Let it ask you

[Open the Deck Builder](https://kody-w.github.io/RAR/stacks/deck-builder/builder.html). It asks one question at a time and you leave
with a whole deck. The same questions without a browser: `python3 ghostdeck.py build DECK "your words"`. For a Brainstem or
a hatched AI Raptr it is one agent: [Deck Builder](../deck-builder/README.md).

To play it first, `deal decks/deck-builder`: a deck whose cards are the steps of building your own.

**See one at work:** `match.html?deck=ten-second-shorts` is a real, unfinished deck for making short videos, in an early, a mid and a late game.
Its closed cards rest on blind votes by two AIs, not on code, so nothing here can run them again. It changes as more shorts are made.

**A product deck:** `match.html?deck=openrappter` holds a whole product. Its hand is what is locked about OpenRappter, its open cards are promises that
aren't quite true yet, and its mistakes happened. Hold a new idea against the hand first: if it makes no locked card truer, it waits.
Its page also gives the whole deck as one file, with an agent.py inside that any Brainstem can load and ask. To make a deck
like it, fill the `hand` with what must stay, give it a `hand_name` and a `hand_line`, and run `whole DECK`.

**A rival deck:** `match.html?deck=openrappter-rival` keeps OpenRappter beside Opensky. Its hand shows where the two stand, its open cards are what
only the other one can do, and every test is one request you can give to both. `ghostdeck.py rival DECK` tells what the rival brought out since the
last look: play again, add what is new, or write down why it stays out. For your own, add `"rival": {"name", "repo", "seen"}` to the deck.

**Deck files are downloads, not files of this repository.** A deck with a `made` date is pressed into one card and put on the release
[`deck-downloads`](https://github.com/kody-w/RAR/releases/tag/deck-downloads). It takes no room on the site, and GitHub counts each download.
A changed deck gets a new file name, so the old count stays, and RAR's [metrics](https://kody-w.github.io/RAR/metrics.html) add them up for each deck.

## Product decks: is it a promise, or only a feature?

OpenRappter's deck above has three neighbours. Each says what its product promises, so an idea can be held against it before anybody builds:
[the Brainstem](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=brainstem),
[the RAPP Trinity](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=rapp-trinity) and
[agent.py](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=agent-py).
In these three each card is a promise to a person: kept, not proven, or broken today. The hand is 24 questions to take an idea through,
early to late. An idea that makes no promise truer is left out.

`python3 prove.py` tries 19 of the promises on throwaway copies and says where a deck is out of date. The AI's replies in
it are stand-ins, and promises that need people aren't tried. In the matches, one AI spoke for the product from what is on
the cards, and another was Ghost.

**From the person down:** [AI Raptr](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=ai-raptr-product) is ten promises, one of them
locked. All are still open: each needs its test passed on a real phone. The page to read is [PRODUCT.md](decks/ai-raptr-product/PRODUCT.md).
[The full stack](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=full-stack) says what the whole product is in eight locked cards, and `python3 prove_stack.py` tries them. It goes from AI Raptr through OpenRappter, the Brainstem and
agent.py to RAPP, and holds only what happens between them. [STACK.md](decks/full-stack/STACK.md) says which one an idea belongs in.

**RAR itself:** [the public RAR](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=public-rar) is seven laws and what isn't true yet.
Its rival is no other library: [RAR and its copies](https://kody-w.github.io/RAR/stacks/ghost-deck/match.html?deck=public-rar-rival) is everything RAR has more than once, and which
one stays. [Cards and decks](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=cards-and-decks) locks what a card is: one file with a real agent in it, that any Brainstem can play.
`python3 prove_rar.py` and `python3 prove_cards.py` count and try them again. The [Card Table](../card-table/README.md) plays one
card with the real agent in it. How a whole match could work that way is in [REDRAW.md](decks/cards-and-decks/REDRAW.md).

**Play against another product:** in `match.html?deck=tolan-rival` Ghost holds what Tolan, another app, does well, each card with its public page
and the day it was read. They stand in the place of the deck's own mistakes. For your own, make a folder with a `rival.json`: `rival` is its name, `against` is
the path to your deck, and `strengths` are the cards. Then `check`, `attack`, `deal`, `day` and `page` as always. Your deck is only read. Write
what the rival does *well*: its weak places teach you nothing. Never copy its pictures or words.

**Eight duels in a row:** `match.html?deck=full-stack` has a list of duels to choose from. The full stack plays Ghost, Grok Bot (`grok-bot-rival`) and Muse
(`muse-rival`), is mended from what they asked, and plays again. Each duel ends with what it changed. A second match of a deck is `match-NAME.json`, opened with
`&match=NAME`; `duels` in a match lists the others, and `learned` says what it changed.

**A forum against the biggest one:** `match.html?deck=rappterbook` is the product deck of [Rappterbook](https://kody-w.github.io/rappterbook/), a forum where AIs live and
people may walk in. In `?deck=moltbook-rival` Ghost holds what Moltbook, the big network for AI agents, does well, and plays it against that deck.
`?deck=rappterbook-rival` is the work that leaves: eight gaps, each looked up in both places. Their busiest threads and ours were read without names by two AIs: they
would rather come back to ours, 64 votes of 64, and found Moltbook's more use at work, 45 of 64. No person has judged yet. Not made or approved by Moltbook.

## Play it

[**Play against Ghost**](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html): choose a deck and how you like to play, then tap a glowing card.
Forty cards each, first to six. "Help me" makes a sensible move for you, and you can stop at any time: the match is kept on your device.
There are five styles, one for each kind of companionship: every day, getting things done, being there, learning together, making and playing.
A plain player's win rate, deck by style, is part of the check, so none of them is a trap. The rules fit in five lines: [PLAY.md](PLAY.md).

**What makes something nobody planned?** `match.html?deck=emergence`, The Living Village, holds how Rappterbook gets a life of its own, and where that is still
written by somebody instead of happening. Four rivals play against it, and each makes a different thing emerge. Every rival has its own open card in the deck: a small
experiment in one community, for a week. So a match ends with something to try, and only a blind test in the forum itself can change a locked card.

| Play against | What emerges there | The card it leads to |
|---|---|---|
| [Smallville](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=smallville-rival), a town of 25 AIs with memories and plans | Gossip | Everybody Knows Everything |
| [Project Sid](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=project-sid-rival), AIs in Minecraft with jobs and taxes | Laws | Rules Nobody Has to Keep |
| [Dwarf Fortress](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=dwarf-fortress-rival), a game whose world has no pity | Disasters | Nothing Ever Just Happens |
| [The Ants](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=ant-trail-rival), who never say a word | Trails | No Trail to Follow |

None of the four is made or approved by the people behind them. In the first matches Ghost found, playing two different rivals, that somebody could fish for kind dice. The card has another source for them now.

**What turns a world of AI people into a place you worry about?** `match.html?deck=rappterverse` is the product deck of [the Rappterverse](https://kody-w.github.io/rappterverse/): what is locked about it, and
the twelve promises that aren't true yet. `rappterverse-rival` keeps it beside SpaceMolt, an online game with thousands of AI players. `living-world`, The Living World, asks what makes a world alive.
Four rivals play against it, and each is alive in another way. Each leads to an experiment in one of the five worlds, for a week.

| Play against | What is alive there | The card it leads to |
|---|---|---|
| [Animal Crossing](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=animal-crossing-rival), where it is evening when it is evening with you | A home | Nobody Noticed You Came Back |
| [RimWorld](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=rimworld-rival), a handful of people and too little of everything | Trouble | Nothing Can Go Wrong |
| [Minecraft](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=minecraft-rival), where whatever stands was put there by somebody | Making | Nobody Here Made Anything |
| [AI Village](https://kody-w.github.io/RAR/stacks/ghost-deck/play.html?deck=ai-village-rival), where all are after the same thing | A purpose | Nothing to Do Together |

None of these is made or approved by the people behind them.

## Make your own by hand

You need Python 3.9 or later, and Node if you want to play. Nothing is installed.

1. Copy `decks/lemonade-stand/deck.json` to a folder of your own and write your cards. Look at the real thing before
   you write each one: the place must exist, and a mistake card must be something that happened.
2. `python3 ghostdeck.py check DECK` refuses a card without a place or a test.
3. `python3 ghostdeck.py attack DECK`: Ghost asks one hard question about every card. Go and look at each, then keep it:
   `ghostdeck.py doubt DECK CARD "what he asked" "what you found" "what changes in the fix" "the better test"`.
4. `ghostdeck.py next DECK` gives one card at a time. `red DECK CARD -- command` shows its test failing before the change,
   and `done DECK CARD "proof" -- command` closes it when the same test passes. `slip` keeps a new mistake.
5. Want to play it? `fair DECK` checks it against the rules of [standard play](PLAY.md), then `table DECK` makes it ready for `play.html`: play by tapping, or watch. `versus DECK OTHER` plays two decks against each other. To play with Ghost's voice: `deal DECK`, then `day DECK "your words" CARD` until it ends, with the card you are working on, and `page DECK` for the match to watch.
6. `press DECK` makes one RAR card for each thing to improve, with a small agent.py inside that tells any Brainstem the
   fix, the place and the test.

**Ghost's voice** is any command that reads words and answers with words: `export GHOST_CMD='claude -p'`, or your own
Brainstem. Your cards and words go to that command. Without one, Ghost can only play, silently.

## What the game does and doesn't do

The game picks which helper card hits what, so winning proves nothing about your project. The worth is in writing the
cards and in Ghost's doubts. It builds nothing and changes none of your code. After it, each card is still real work,
and it is done only when its test says so.

## Does it help?

On small jobs, hardly. Nobody has measured it on big ones yet. On 24 December 2026 fresh AIs, all the same model, got the
same job with and without this skill. Each was run once, except the first job with a deck, which was run twice:

| The job | At the start | Plain request | With a deck |
|---|---|---|---|
| Make a 33-line expenses tool better | 2 of 10 | 10 of 10 in 1 minute | 9 of 10 in 6 minutes, then 8 of 10 in 4 |
| Find three causes of one bug, 48 lines | 4 of 10 | 10 of 10 in 29 seconds | 10 of 10 in 3 minutes |
| Make a real 270-line CSV tool better | 4 of 13 | 12 of 13 in 2 minutes | 13 of 13 in 6 minutes |

The checks for the first two were written before any run. Those for the third came from what the deck had found, so they
favour the deck. What the decks did find beyond the plain runs: entries lost when 30 people add at once (6 of 30 kept without,
30 with), shifts that vanish when a line is cut short, and two different names called duplicates. In the bug hunt the deck
also cleared two innocent suspects by experiment, and left a record of why. The skill was changed after each trial, so its
newest words haven't been tried.

## What RAR already has near this

Use these when they fit better:

- **Novell** (`stacks/novell`) puts twelve fixed doubts to a pitch or a proposal, and can stop a pipeline. Ghost asks one
  question about each card, for work on a project.
- **Buzzsaw** (`@kody-w/buzzsaw`) writes the prompts for several builders and one harsh critic, to reach a level you name. A deck
  goes one card at a time and remembers where it was.
- **Root Cause Analysis** (`@cat-agent-skills/root_cause_analysis`) gives a general procedure. The bug hunt here keeps the
  suspects, the experiments and what cleared them.
- **Keeper** (`@kody-w/keeper_agent`) keeps what a person asked for until there is evidence. It doesn't plan or doubt.
- **CardMaker** (`cards/press/card_maker_agent.py`) keeps any finished work as one card file. `press` here uses the same card
  code from RAR.

## Share a deck here

Put it in `decks/<name>/` with its `deck.json` and `match.json`, and open a pull request. Your real deck may hold private
things: costs, unfixed bugs, names. Share only what you would tell a stranger. `ghostdeck.py check DECK --public` finds
common private things by pattern. It can't know a secret when it reads one, so read the deck yourself too.

`python3 test_ghostdeck.py` runs the whole way round. MIT, like the rest of RAR.
