# The full stack, top to bottom

**Your AI lives on your device, follows you to every other, and eats whatever comes out next.**

He hatches on your phone. He is only files: who he is, what he can do, what he remembers. So he can come to life on any device that
runs a Brainstem, and a RAR card is enough to carry him there, without the internet. Other companions live in a company's cloud, and your
phone looks in. This is the other way round.

And you keep only one. A new AI comes out every day. Yours learns what is good about it, and you go on asking the same way.

**Already have an AI? Pip moves in and RAPPs it.** He wraps it, you talk to Pip, and he puts it to work. Nothing it knew is lost, and
you can always unwrap it.

| Floor | What it is | Open? | Its own deck |
|---|---|---|---|
| 🥚 **AI Raptr** | Where your AI hatches and lives: the friend on your phone. He leads everything below. | Closed | [ten promises](../ai-raptr-product/PRODUCT.md) |
| 🦖 **OpenRappter** | The node on your other devices. It keeps your RAR, does the work and asks first. RarKeeper is a part of it. | Open | [deck](../openrappter/deck.json) |
| 🧠 **The Brainstem** | The engine that brings an AI made of files to life. | Open | [deck](../brainstem/deck.json) |
| 🧩 **agent.py** | One file, one new skill. | Open | [deck](../agent-py/deck.json) |
| 📜 **RAPP** | How any two of them talk, prove what they are, and travel on a card. With RAR, the public catalog. | Open | [deck](../rapp-trinity/deck.json) |

**Your RAR is your AI.** It starts as an AI Raptr named Pip, and Pip is only data. "The RAR catalog" is something else: the public list
of skills. Say which one you mean.

## Eight cards are locked 🔐
| Locked | How far it is true on 25 December 2026 |
|---|---|
| **Your AI Lives on Your Device** | True for AI Raptr by default. What you connect yourself still gets your words. |
| **One AI, and It Is Only Files** | The files are real. OpenRappter still hatches a second one on each computer. Moving in with another AI isn't built. |
| **He Lights Up on Any Brainstem** | Works by hand, on two fresh ones. No product does it for you yet. |
| **He Travels on a Card, Without the Internet** | The card works with the network off. The buttons on both ends don't meet yet. |
| **Your AI Leads, Every Device Helps** | Not built. |
| **One Thing to Install** | Half done. RarKeeper is in OpenRappter's source, and not in the Mac app people download. |
| **The Top Is Closed, Your AI Is Not** | True for a made-up AI. Not tried with a card from a real phone. |
| **It Eats What Comes Out Next** | It uses the AI accounts you have, and says it learns new things. No rival has been taken in whole. |

**How it eats:** *swallow* it, so he can use it. *Check* ours against a deck of what it does well. *Digest* what holds up, so it is his own.
*Absorb* it, so it goes wherever he goes. Until ours does the job as well, it isn't called ours. That is what a deck about a rival is for.

`python3 prove_stack.py`, two folders up, tries the parts that can be tried on one computer.

**To change a locked card,** the owner decides. Then `ghostdeck.py lock DECK "why"`. The reason stays in the deck, and RAR's tests fail
when a locked card changed without one. How far a card is true may be updated by anybody who has looked.

## Where does an idea go?
1. **Read the eight.** An idea that bends one of them stops here.
2. **Start at the top.** Name a person, and say in the friend's words what gets better. No floor's name may be in that sentence.
3. **Name the promise it makes truer**, in the deck of the floor where the person meets it. None? It waits.
4. **Go down only as far as you must.** The friend's words, then an agent.py, then something built on top of the engine.
   The engine and the standard come last, and almost never.
5. **Leave the floor below as it is.** You may stand on it. You may not change it to suit you, and it never has to know your name.
6. **Break it low, look high.** Break the new thing at the bottom and read what the person sees at the top.

Each floor is whole without the ones above it. OpenRappter works with no phone, and the friend on the phone works with no computer.

## What else this deck holds
After the eight, [deck.json](deck.json) holds 15 promises that no floor can keep alone. One is kept, three are broken and eleven have not
been proven. What only one floor promises is in that floor's own deck.

- **Kept:** every floor that brings the standard's reader brings the same one, word for word.
- **Broken:** the same skill is a different file on different floors; nothing tells you that the friend on your phone and the one on
  your computer don't share what they know; the engine has the name of a product above it written inside.
- **New, from playing the deck:** You Can See What Left, and He Never Goes Backwards.

## What it does not say
Winning a match with it proves nothing, and locked does not mean built. A card closes only when its own test has passed on the real thing,
and that counts only for the exact version it was run on.
One that never ran is a fail, and somebody who didn't build the thing says whether it passed.

## How this deck gets better: the double jump
Play it against somebody who wants to win. Every question it can't answer goes into a card or its test. Then play the better deck again, so
that Ghost has to jump over it. Stop when a round brings only small things. **The score doesn't matter; it is mostly the shuffle.**

Eight duels were played on 25 December 2026, all between two AIs. [Watch them](https://kody-w.github.io/RAR/stacks/ghost-deck/match.html?deck=full-stack) step by
step, each with what it changed, or as films on [RAPP Vision](https://kody-w.github.io/rapp-vision/#/channel/ghost-deck-duels). The first one was lost to Grok Bot's side.

**The decks we play against:** [Grok Bot](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=grok-bot-rival) and
[Muse](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html?deck=muse-rival). Each strength is there with its public page, how we would do it our way, and whether we can today.
