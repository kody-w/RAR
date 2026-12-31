# Petri Dish

The eight papers of the RAPP series on one card: cells within cells within cells, linked to each other. You share one
file and never paste the papers again.

**Somebody handed you this card?**

1. **Read it:** open `petri-dish.card.html` in any browser, on a phone too. It needs no network.
2. **Give it to your AI:** hand over the same file. Everything is in it as plain text: the papers, how they connect, and
   how to answer.
3. **Add it to your Brainstem:** drop `petri_dish_agent.py` onto its page. It reads and checks a dish, and writes the next turn.

**Pass it on:** send the card itself. An answer is the next frame, in a new file that carries the whole story. The card
never changes, so every chain starts from the same one.

The card is not signed. Its checks show that nothing was changed, not who made it. A picture or a live proof of a paper
is on the paper's own page, not in here.

Papers (c) 2026 RapterBox LLC, all rights reserved unless the owner chooses otherwise.

For maintainers: never edit the card. Other bytes are another card. The agent is the one on the card, byte for byte;
`tests/test_petri_dish.py` compares them.
