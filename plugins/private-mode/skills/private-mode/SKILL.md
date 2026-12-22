---
name: private-mode
description: "Edit private topic substrings. Requires the active providers layer to route matching chats locally or refuse; unreadable or invalid policies refuse chat. The editor cannot verify host enforcement."
---

# Private Mode

Edit private topic substrings. Requires the active providers layer to route matching chats locally or refuse; unreadable or invalid policies refuse chat. The editor cannot verify host enforcement.

This plugin is the RAR pack `private-mode`, unchanged. Its tools come from the `rar-private-mode` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/private-mode/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/private-mode
