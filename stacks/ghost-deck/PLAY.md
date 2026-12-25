# Standard play for RAR cards, version 1

How a deck of RAR cards is played against Ghost, so that every deck plays the same way and none is secretly broken.
`python3 ghostdeck.py fair DECK` decides. A deck that does not pass is not standard.

## The table
- You bring **40 cards**. No card more than **3 times**. Ghost brings the parts nobody cleared up, and the mistakes.
- You start with 5 cards and draw 1 each day. Focus grows by 1 a day, from 1 up to 10. Trust starts at the deck's number.
- A **helper** stays on the bench (5 places) and works once a day, for 5 days. A **move** hits once, at two and a half
  times its number, half that with nobody on the bench, and draws a card.
- Ghost's cards take Trust every day until they are cleared. No Trust left, or no days left: you lose. Every thing
  answered: you win.

## The three stages
| Stage | Costs | What its cards do |
|---|---|---|
| Early | 1 to 3 | See what is true |
| Mid | 4 to 6 | Change it safely |
| Late | 7 to 10 | Prove it and let it out |

A card's stage is its cost, nothing else.

## Building a deck
1. **You start with a full hand.** The 32 starter cards in `helpers.json` make 40 with their copies, and they work for any
   project. They are the **basics**.
2. **Your own cards take their places.** A card in the deck's `hand` names the starter card it replaces, and takes over its
   cost and strength: `{"in": "s-look", "id": "rosa", "name": "Rosa", "what": "Reads it like a stranger."}`. You choose what
   it is about, never its numbers, so a new deck can't be broken by accident.
3. **Name real things:** a command to run (`"play": "..."`), a person, or a habit with a check. At least 10 of the 40 stay basics.
4. **Ghost's mistakes really happened.** Each says when, and what was seen. An invented one is not allowed. Yours push out his
   16 basics in `ghost.json`, which happened too.
5. **Trust comes from every stage.** If only early cards give it back, the middle of the game stops mattering.

## Is it fair?
Played by a plain player on shuffles that were **not** used to set the numbers:

| Question | Must be |
|---|---|
| How often do I win? | 50 to 65% |
| Something to play on day one? | at least 80%, and at least 9 cards cost 1 |
| One stage only, 40 cards of it? | wins under 25% |
| One stage left out? | wins at least 5 points less than the whole deck |
| When do wins come, in the middle? | after 60% of the days |
| The quarter furthest behind at half time? | still wins 20 to 60% |
| Any one card made blank? | costs at most 15 points, and never helps by more than 4 |

A fair win rate alone says nothing. Before these rules, one deck here was won 91 times in 100 with its early cards only.
Now and then a sound deck misses one rule by a point. `fair` names it: move one card to another place and ask again.

## What a match is worth
- A match finds questions. **Winning closes nothing.** A thing to improve closes only with its test seen failing, then
  passing.
- Playing a card with a command does not run it. Running it is real work, and is written down.
- Ghost doubts, and admits a good answer. Ghost never makes up facts.
- Lore, jokes and pictures are free. Costs, numbers and mistakes are not.

## Words
**Match**, not battle: in RAR a battle is two cards on one real task, judged (CARDS.md), and it mints a proof. A match mints none.
**Basics**, not base cards: in RAR a base card is a card of a collected set. The power and toughness on a card's face are
looks, made from its name. The numbers for play live in the deck.

## Changing these rules
Give them a new version. Old decks keep the version they were checked with. The matches kept beside the first three example
decks were played before version 1; the decks themselves pass it now.
