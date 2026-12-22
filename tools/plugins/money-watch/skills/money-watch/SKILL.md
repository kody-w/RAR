---
name: money-watch
description: "Read your bank and card exports on this computer only: it catches price rises, duplicate charges and renewals coming up, and tells you once. Nothing is ever sent anywhere."
---

# Money Watch

Read your bank and card exports on this computer only: it catches price rises, duplicate charges and renewals coming up, and tells you once. Nothing is ever sent anywhere.

This plugin is the RAR pack `money-watch`, unchanged. Its tools come from the `rar-money-watch` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/money-watch/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/money-watch
