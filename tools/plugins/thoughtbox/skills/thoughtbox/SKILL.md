---
name: thoughtbox
description: "Local-first reflection journal — append, list, search, tag, export, import. Durable local storage by default, optional workspace-backed state, portable JSON blob you control."
---

# Thoughtbox

Local-first reflection journal — append, list, search, tag, export, import. Durable local storage by default, optional workspace-backed state, portable JSON blob you control.

This plugin is the RAR pack `thoughtbox`, unchanged. Its tools come from the `rar-thoughtbox` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/thoughtbox/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/thoughtbox
