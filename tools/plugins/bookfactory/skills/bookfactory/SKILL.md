---
name: bookfactory
description: "Five-persona content pipeline (Writer → Editor → CEO → Publisher → Reviewer). Writes with your Brainstem's AI; returns a chapter on success or an explicit incomplete report on failure."
---

# BookFactory

Five-persona content pipeline (Writer → Editor → CEO → Publisher → Reviewer). Writes with your Brainstem's AI; returns a chapter on success or an explicit incomplete report on failure.

This plugin is the RAR pack `bookfactory`, unchanged. Its tools come from the `rar-bookfactory` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/bookfactory/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/bookfactory
