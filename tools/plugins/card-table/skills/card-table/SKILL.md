---
name: card-table
description: "Play a RAR card, and the agent.py inside the card does the work. One agent in your Brainstem, however many cards lie on the table. You say yes before a card's code first runs, on a page on your own computer. On a Mac the card runs shut in, with no network and only copies of the files it was given."
---

# Card Table

Play a RAR card, and the agent.py inside the card does the work. One agent in your Brainstem, however many cards lie on the table. You say yes before a card's code first runs, on a page on your own computer. On a Mac the card runs shut in, with no network and only copies of the files it was given.

This plugin is the RAR pack `card-table`, unchanged. Its tools come from the `rar-card-table` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): One agent file, Python's own library only. Cards go into ~/.rar/table.

What it remembers stays on this computer, in `~/.rapp/plugins/card-table/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/card-table
