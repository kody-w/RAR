# The full stack, top to bottom

**Your AI lives on your device, and follows you to every other.**

He hatches on your phone. He is only files: who he is, what he can do, what he remembers. So he can come to life on any device that
runs a Brainstem, and a RAR card is enough to carry him there, without the internet. Other companions live in a company's cloud, and your
phone looks in. This is the other way round.

| Floor | What it is | Open? | Its own deck |
|---|---|---|---|
| 🥚 **AI Raptr** | Where your AI hatches and lives: the friend on your phone. He leads everything below. | Closed | [ten promises](../ai-raptr-product/PRODUCT.md) |
| 🦖 **OpenRappter** | The node on your other devices. It keeps your RAR, does the work and asks first. RarKeeper is a part of it. | Open | [deck](../openrappter/deck.json) |
| 🧠 **The Brainstem** | The engine that brings an AI made of files to life. | Open | [deck](../brainstem/deck.json) |
| 🧩 **agent.py** | One file, one new skill. | Open | [deck](../agent-py/deck.json) |
| 📜 **RAPP** | How any two of them talk, prove what they are, and travel on a card. With RAR, the public catalog. | Open | [deck](../rapp-trinity/deck.json) |

**Your RAR is your AI.** It starts as an AI Raptr named Pip, and Pip is only data. "The RAR catalog" is something else: the public list
of skills. Say which one you mean.

## Seven cards are locked 🔐
| Locked | How far it is true on 25 December 2026 |
|---|---|
| **Your AI Lives on Your Device** | True for AI Raptr by default. What you connect yourself still gets your words. |
| **One AI, and It Is Only Files** | The files are real. OpenRappter still hatches a second one on each computer. |
| **He Lights Up on Any Brainstem** | Works by hand, on two fresh ones. No product does it for you yet. |
| **He Travels on a Card, Without the Internet** | The card works with the network off. The buttons on both ends don't meet yet. |
| **Your AI Leads, Every Device Helps** | Not built. |
| **One Thing to Install** | Half done. RarKeeper is in OpenRappter's source, and not in the Mac app people download. |
| **The Top Is Closed, Your AI Is Not** | True for a made-up AI. Not tried with a card from a real phone. |

`python3 prove_stack.py`, two folders up, tries the parts that can be tried on one computer.

**To change a locked card,** the owner decides. Then `ghostdeck.py lock DECK "why"`. The reason stays in the deck, and RAR's tests fail
when a locked card changed without one. How far a card is true may be updated by anybody who has looked.

## Where does an idea go?
1. **Read the seven.** An idea that bends one of them stops here.
2. **Start at the top.** Name a person, and say in the friend's words what gets better. No floor's name may be in that sentence.
3. **Name the promise it makes truer**, in the deck of the floor where the person meets it. None? It waits.
4. **Go down only as far as you must.** The friend's words, then an agent.py, then something built on top of the engine.
   The engine and the standard come last, and almost never.
5. **Leave the floor below as it is.** You may stand on it. You may not change it to suit you, and it never has to know your name.
6. **Break it low, look high.** Break the new thing at the bottom and read what the person sees at the top.

Each floor is whole without the ones above it. OpenRappter works with no phone, and the friend on the phone works with no computer.

## What else this deck holds
After the seven, [deck.json](deck.json) holds 13 promises that no floor can keep alone. One is kept, three are broken and nine have not
been proven. What only one floor promises is in that floor's own deck.

- **Kept:** every floor that brings the standard's reader brings the same one, word for word.
- **Broken:** the same skill is a different file on different floors; nothing tells you that the friend on your phone and the one on
  your computer don't share what they know; the engine has the name of a product above it written inside.

## What it does not say
Winning a match with it proves nothing, and locked does not mean built. A card closes only when its own test has passed on the real thing.
The match beside it was played before the seven were added.
