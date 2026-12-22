---
name: paperwork-desk
description: "Drop in a lease, a policy or a warranty; it files the paper on this computer, finds every deadline (renewal, claim by, expiry) and tells you once before each one. Ask it anything about your papers later."
---

# Paperwork Desk

Drop in a lease, a policy or a warranty; it files the paper on this computer, finds every deadline (renewal, claim by, expiry) and tells you once before each one. Ask it anything about your papers later.

This plugin is the RAR pack `paperwork-desk`, unchanged. Its tools come from the `rar-paperwork-desk` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/paperwork-desk/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/paperwork-desk
