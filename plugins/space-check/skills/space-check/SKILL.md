---
name: space-check
description: "Tells you how much room is left on your computer, with no model and no sign-in. A saved chat names exactly which helper runs and asks you only which folder; any Brainstem can also use the helper on its own."
---

# OpenRappter: Space check

Tells you how much room is left on your computer, with no model and no sign-in. A saved chat names exactly which helper runs and asks you only which folder; any Brainstem can also use the helper on its own.

This plugin is the RAR pack `space-check`, unchanged. Its tools come from the `rar-space-check` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/space-check/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/space-check
