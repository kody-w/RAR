---
name: pii-scout
description: "Scan a folder for what must not be published — secrets, credential files, captured sessions, emails, home paths and any names you supply. Reports file and count, never the value."
---

# PII Scout

Scan a folder for what must not be published — secrets, credential files, captured sessions, emails, home paths and any names you supply. Reports file and count, never the value.

This plugin is the RAR pack `pii-scout`, unchanged. Its tools come from the `rar-pii-scout` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/pii-scout/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/pii-scout
