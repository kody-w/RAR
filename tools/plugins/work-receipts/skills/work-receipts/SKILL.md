---
name: work-receipts
description: "A plain record of what your AI did and when, from the journal on this computer: a report for any range of days, a CSV export with its fingerprint, and search."
---

# Work Receipts

A plain record of what your AI did and when, from the journal on this computer: a report for any range of days, a CSV export with its fingerprint, and search.

This plugin is the RAR pack `work-receipts`, unchanged. Its tools come from the `rar-work-receipts` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/work-receipts/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/work-receipts
