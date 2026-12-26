# Card Table (RAR stack, staging)

> Play a RAR card, and the agent.py inside the card does the work.

Every RAR card carries a real agent. Until now you had to take it out and put it into your Brainstem to use it. The table
does that for you, one card at a time, and nothing of the card stays behind.

## Install (one file)

Copy `card_table_agent.py` into your Brainstem's `agents/`. It's there with your next message, no restart.

## Play

1. Put a `.card.html` file into `~/.rar/table`. The [store](https://kody-w.github.io/RAR/store.html) has one for each agent.
2. Ask your Brainstem: *What's in my hand?*
3. Say what to play, and on what: *Play Log Detective on /path/to/shop.log and summarise it.*
4. The first time you get a link. It opens a page on your own computer that says who made the card, what it is told and
   which files it is given. Say yes or no there. Then tell your Brainstem: *Play it.*

## What it promises

- **You see what will run.** The yes page shows the code itself, and it has to match the fingerprint on the card. Go by that page:
  the card's own page was made by whoever made the card, and can show something else.
- **You say yes, not the AI.** The agent has no input for a yes. Yours counts for this code and these files. Another file, or one
  changed letter in the code, and you are asked again.
- **On a Mac the card is shut in.** No network, no other program, and of your files only copies of the ones it was given. It can't
  see what else is running, or your keys. It uses macOS's own `sandbox-exec`.
- **Elsewhere it isn't shut in yet**, and the page says so. There only code that RAR lists can be played, a card from anybody
  else is refused, and every new input asks you again.
- **What ran is written down** in `~/.rar/table/played.jsonl`: the code's fingerprint, the input, the files' fingerprints and the
  answer. It stays on your computer.

## What it doesn't do yet

- No rules of a match. It plays cards; it doesn't count points.
- 438 of the 472 cards RAR has today can be read by it. The others carry no agent, or more than one.
- A card with more than one agent, or one that needs the network, a key or an extra Python package, won't work on it.
- A card gets at most 60 seconds, 20 files and 20 MB. In that time nothing limits its memory,
  or how much it writes into its own folder, which is deleted afterwards.
- What a card answers goes to your AI. Don't give a card a file whose content your AI shouldn't see.
- An AI that can also use your browser could press the button for you. The table can't tell.

The table looks at RAR's public list once a day to see whether it knows a card's code. It sends nothing about you or the card.
