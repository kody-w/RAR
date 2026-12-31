---
name: petri-dish
description: "The eight RAPP papers on one card, as cells within cells, linked to each other. Hand the one file to a person or an AI: it can be read with no internet, and an answer is the next frame in the chain."
---

# Petri Dish

The eight RAPP papers on one card, as cells within cells, linked to each other. Hand the one file to a person or an AI: it can be read with no internet, and an answer is the next frame in the chain.

This plugin is the RAR pack `petri-dish`, unchanged. Its tools come from the `rar-petri-dish` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/petri-dish/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/petri-dish
