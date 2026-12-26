# Standard play for RAR cards, version 2

How a deck of RAR cards is played against Ghost, so that every deck plays the same way, is fun to watch, and none is
secretly broken. `python3 ghostdeck.py fair DECK` decides. A deck that does not pass is not standard.

## The game in five lines
1. Both sides have **40 cards**. No card more than 3 times. Lay six of your own aside, face down: they are your **Trust**.
2. Each round you draw a card and get Focus: 2 in round one, one more every round, 10 at most. Cards cost Focus.
3. **Helpers** stay on the table (five at most). Each round a helper can work once **or** stand guard. A **move** hits once.
4. Then Ghost attacks with one card. A guard stops it. If nobody stands guard he takes a Trust card, or two if it bites 4 or more.
5. **First to six wins:** you answer six things, or Ghost takes six Trust cards. No card left to draw: you lose.

What keeps it close: a Trust card you lose comes to your hand, and when you answer something Ghost draws a card. What was
hurt stays hurt. A part of the project stands in front of its thing until it is cleared. The sixth thing opens last.

## Five ways to play
A deck names its style (`"style": "there"`), and a player may choose another. Same cards, other copies, and one rule of its own.

| Style | Kind of companionship | Its rule |
|---|---|---|
| `everyday` Every Day | A bit of everything | None |
| `done` Getting It Done | Productivity: takes work off your hands | When a thing is answered, you draw a card |
| `there` Being There | Emotional support: listens, stays, guards the Trust | Down to two Trust cards, a helper that worked can still stand guard, then rests a round |
| `learn` Learning Together | Curiosity: slow first, then it grows | With three cards or fewer in hand, you draw one more |
| `play` Making and Playing | Creativity: many small tries | Your first card each round costs 1 less |

These are ways to play a card game. They are not advice, and "Being There" is no replacement for a person or for help in an emergency.

## Numbers come from the world
A number is what somebody counted: `"real": {"n": 4, "unit": "cups that came back", "from": "the Saturday it happened"}`.
**One of anything is 3, and each doubling is one more**: 2 is 4, 4 is 5, 8 is 6, up to 8. A card without a count keeps a guess,
and says so. A tool or person in your hand earns its strength: `ghostdeck.py used DECK CARD yes|no` after real work. From ten uses
on, helping nine times in ten makes it 1 stronger, under six in ten 1 weaker. Never invent a count.
Two numbers are set by the computer for each deck, so that it is a fair game: how much the things weigh, and how hard Ghost bites.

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

## Is it fair, and worth watching?
Played by a plain player on shuffles that were **not** used to set the numbers:

| Question | Must be |
|---|---|
| How often do I win? | 50 to 65% |
| A card played in round one? | at least 80%, and at least 9 cards cost 1 |
| How long is a match? | 9 to 15 rounds, the middle one |
| Won from two or more behind? | at least 40% |
| One-sided, the loser has 0 or 1? | at most 15% |
| Ended because the cards ran out? | at most 15% |
| Rounds that end with something about to happen? | at least 85% |
| The five styles? | three or more win 35 to 80%, none under 20 or over 90% |
| One stage only, 40 cards of it? | at least 10 points under the whole deck |
| Any one card made blank? | costs at most 15 points, and never helps by more than 5 |
| **Staying on the one card you name** (`deal`, `day`)? | 50 to 65% too, and 9 to 15 rounds |

`ghostdeck.py versus DECK OTHER` plays two decks against each other in two legs: your forty against their Ghost, then theirs
against yours. `play.html` is the table: tap to play, or watch.

## What a match is worth
- A match finds questions. **Winning closes nothing.** A thing to improve closes only with its test seen failing, then
  passing.
- **At the keyboard you name the card you are really working on**, and only that one can be answered that round
  (`ghostdeck.py day DECK "your words" CARD`). `deal DECK CARD ...` puts your cards among the six. A match dealt this way is tuned for
  somebody who stays on one card. When nothing is answered, he tells how much is left, and what would prove it.
- **Built is not done.** `ghostdeck.py built DECK CARD "what was built"` keeps it open until somebody has looked at it. It is half as heavy.
- **Somebody looks.** `ghostdeck.py looked DECK CARD yes|no "what I saw"`: yes closes the card, no puts it back at its full weight, and what was
  seen stays on it for Ghost and for whoever builds it next.
- Playing a card with a command does not run it. Running it is real work, and is written down.
- Ghost doubts, and admits a good answer. Ghost never makes up facts.
- Lore, jokes and pictures are free. Costs, numbers and mistakes are not.

## Words
**Match**, not battle: in RAR a battle is two cards on one real task, judged (CARDS.md), and it mints a proof. A match mints none.
**Basics**, not base cards: in RAR a base card is a card of a collected set. The power and toughness on a card's face are
looks, made from its name. The numbers for play live in the deck.

## Changing these rules
Give them a new version. The matches kept beside some decks (`match.json` without `"play": 2`) were played under version 1 or before, and stay as they were played.
Version 2 came because version 1 was fair but dull to watch: Ghost never hit back, and the end was a clock. Why 40 and not 60: there are
no cards here that only pay for others, so 60 brings only more copies. In a test of 1,500 matches each, 40 had more comebacks (47% against 38%).
The 60 had not been tuned separately.
