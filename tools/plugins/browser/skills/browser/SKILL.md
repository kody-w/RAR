---
name: browser
description: "Staging (proven on one Mac). Use your own signed-in browser by page labels: open, search, read, outline, click, type, back, new tabs. Refuses pay/delete/allow/sign-in buttons and never types passwords; writes a plain-words receipt of every step. Needs the rapp-copilot-in-chrome browser link."
---

# Browser

Staging (proven on one Mac). Use your own signed-in browser by page labels: open, search, read, outline, click, type, back, new tabs. Refuses pay/delete/allow/sign-in buttons and never types passwords; writes a plain-words receipt of every step. Needs the rapp-copilot-in-chrome browser link.

This plugin is the RAR pack `browser`, unchanged. Its tools come from the `rar-browser` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/browser/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/browser
