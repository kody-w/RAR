# Deck Builder

Build a deck of cards for the thing **you** want to get better: a project, a garden, a team, a habit. It asks one question at a
time: what is wrong, where, what you would change, and how anybody would know. It asks what really went wrong before, and who
helps you. An answer that proves nothing, like "it works better", is asked again.

You leave with a deck for the [Ghost Deck](../ghost-deck/README.md): cards an AI can work through one at a time, each closed only
with proof. It is made for [standard play](../ghost-deck/PLAY.md), so it can be played as a match too.

## Three ways in

- **In a browser:** [open the page](https://kody-w.github.io/RAR/stacks/deck-builder/builder.html). Your answers stay in your browser.
- **For a hatched AI Raptr:** open its page, tap Add an agent file, and choose `deck_builder_agent.py`; or browse RAR by link and take Deck Builder.
  Then say "build a deck". It is one agent file in that raptr's own folder: only that raptr has the decks, and taking the
  file away changes nothing else about it.
- **For a Brainstem or any AI:** put `deck_builder_agent.py` in the agents folder and say "build a deck". Python's own library is all it needs.

## What it does after

"What is my next card?" gives the worst open card you can start on now. "Done, I saw ..." closes it, and asks for what you
saw if you only say "it's better". Taking an answer back, and seeing your decks, work the same way.

**Tried on,** 24 and 25 December 2026, by talking to it. A strong AI took the right step in 13 of 13 messages. The small model inside
an iPhone, run on a Mac, took the right step in 4 of 13 with the first version, and in 37 of 38 with this one: the first 11 messages of
three chats, and the last 5 of one, up to a finished deck. The one miss was the model's own safety filter stopping a harmless reply; the
answer was kept. Later on 25 December three whole chats were played on it, from the first message to the last: all three ended in a finished
deck, with the right step in 83 of 85 messages, and the next question clearly asked in 74 of 85. It sometimes shortens what you said, so read
your cards. What helped: the person's words are the only input it must fill, a "next" that means "here is my answer" is taken as one,
and the reply holds the exact question to ask, once.

It checks that an answer could be tested. It can't tell whether it is true. You can. `test_deck_builder.py` holds the page and
the agent to the same answers, and every deck they make to the Ghost Deck's own check.
