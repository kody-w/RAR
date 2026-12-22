---
name: csv-surgeon
description: "Profile a CSV — per-column types, null rate, cardinality, min/max — or find ragged rows, duplicate and whitespace-padded headers, duplicate records, or slice rows. Stdlib only, no network."
---

# CSV Surgeon

Profile a CSV — per-column types, null rate, cardinality, min/max — or find ragged rows, duplicate and whitespace-padded headers, duplicate records, or slice rows. Stdlib only, no network.

This plugin is the RAR pack `csv-surgeon`, unchanged. Its tools come from the `rar-csv-surgeon` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/csv-surgeon/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/csv-surgeon
