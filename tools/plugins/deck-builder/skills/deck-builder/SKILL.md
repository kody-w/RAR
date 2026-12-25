---
name: deck-builder
description: "Build a deck of cards for your own purpose, one question at a time, in a browser, a Brainstem or a hatched AI Raptr. Then it hands you the next card, and closes one only when you say what you saw."
---

# Deck Builder

Build a deck of cards for your own purpose, one question at a time, in a browser, a Brainstem or a hatched AI Raptr. Then it hands you the next card, and closes one only when you say what you saw.

This plugin is the RAR pack `deck-builder`, unchanged. Its tools come from the `rar-deck-builder` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): One agent file, Python's own library only. Or open builder.html in a browser.

What it remembers stays on this computer, in `~/.rapp/plugins/deck-builder/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/deck-builder
