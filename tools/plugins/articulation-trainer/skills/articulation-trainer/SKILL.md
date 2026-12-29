---
name: articulation-trainer
description: "A 3 minute speech game on one card you can hand to anyone. Tap the mouth, say the word, tap when it is clear. The card file holds the game and the agent, and works with no internet."
---

# Articulation Trainer

A 3 minute speech game on one card you can hand to anyone. Tap the mouth, say the word, tap when it is clear. The card file holds the game and the agent, and works with no internet.

This plugin is the RAR pack `articulation-trainer`, unchanged. Its tools come from the `rar-articulation-trainer` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/articulation-trainer/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/articulation-trainer
