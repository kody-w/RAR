---
name: claude-to-cowork
description: "Capture authorized Claude.ai text or read a local export, turn reviewed snapshots into portable Brainstem agents, then package them as Microsoft 365 Copilot Cowork skills. No automatic upload or installation."
---

# Claude to Cowork

Capture authorized Claude.ai text or read a local export, turn reviewed snapshots into portable Brainstem agents, then package them as Microsoft 365 Copilot Cowork skills. No automatic upload or installation.

This plugin is the RAR pack `claude-to-cowork`, unchanged. Its tools come from the `rar-claude-to-cowork` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/claude-to-cowork/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/claude-to-cowork
