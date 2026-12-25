# Ghost Deck

Turn "make it better" into cards, and play them against somebody who doubts you.

"Improve the app" is too loose a job for an AI. It changes something, scores itself, and goes round again. A Ghost Deck
makes the work small and honest first. Each thing to improve is a card, and a card needs a place, a fix and a test. Then
Ghost, a second AI, holds the parts nobody has cleared up and the mistakes that really happened, and doubts every fix.
What is left at the end is a list you can start on.

**For an AI:** give it [SKILL.md](SKILL.md). It carries the whole way of working, from the first look to the last proof.

**See one:** serve this folder (`python3 -m http.server`) and open `match.html?deck=lemonade-stand`. The stand is invented.

## Make your own

You need Python 3.9 or later, and Node if you want to play. Nothing is installed.

1. Copy `decks/lemonade-stand/deck.json` to a folder of your own and write your cards. Look at the real thing before
   you write each one: the place must exist, and a mistake card must be something that happened.
2. `python3 ghostdeck.py check DECK` refuses a card without a place or a test.
3. `python3 ghostdeck.py attack DECK`: Ghost asks one hard question about every card. Go and look at each, then keep it:
   `ghostdeck.py doubt DECK CARD "what he asked" "what you found" "what changes in the fix" "the better test"`.
4. `ghostdeck.py next DECK` gives one card at a time. `red DECK CARD -- command` shows its test failing before the change,
   and `done DECK CARD "proof" -- command` closes it when the same test passes. `slip` keeps a new mistake.
5. Want to play it? `deal DECK`, then `day DECK "your words"` until it ends. `page DECK` makes the match to watch.
6. `press DECK` makes one RAR card for each thing to improve, with a small agent.py inside that tells any Brainstem the
   fix, the place and the test.

**Ghost's voice** is any command that reads words and answers with words: `export GHOST_CMD='claude -p'`, or your own
Brainstem. Your cards and words go to that command. Without one, Ghost can only play, silently.

## What the game does and doesn't do

The game picks which helper card hits what, so winning proves nothing about your project. The worth is in writing the
cards and in Ghost's doubts. It builds nothing and changes none of your code. After it, each card is still real work,
and it is done only when its test says so.

## Does it help?

Too early to say for big jobs. For a small one, no. On 24 December 2026 the same model got the same 33-line Python tool,
with ten checks written beforehand:

| | Checks passed | 30 people adding at once |
|---|---|---|
| The tool as it was | 2 of 10 | 9 entries kept |
| Plain "make this better", one run | 10 of 10, in 1 minute | 6 kept (its report named the risk and left it) |
| With a deck, first version of this skill | 9 of 10, in 6 minutes | 30 kept |
| With a deck, this version | 8 of 10, in 4 minutes | 30 kept |

The last column was not one of the ten: it was added after Ghost's question led the first deck run to that fault, so it
favours the decks. In both deck runs one of the missed checks was a cent left for a person to decide.

## Share a deck here

Put it in `decks/<name>/` with its `deck.json` and `match.json`, and open a pull request. Your real deck may hold private
things: costs, unfixed bugs, names. Share only what you would tell a stranger. `ghostdeck.py check DECK --public` finds
common private things by pattern. It can't know a secret when it reads one, so read the deck yourself too.

`python3 test_ghostdeck.py` runs the whole way round. MIT, like the rest of RAR.
