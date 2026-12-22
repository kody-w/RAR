---
name: json-doctor
description: "Inspect, validate, schema/shape diff or query JSON and JSONL. Diff compares inferred top-level field names, types and coverage, not values or nested structure; validation locates syntax errors."
---

# JSON Doctor

Inspect, validate, schema/shape diff or query JSON and JSONL. Diff compares inferred top-level field names, types and coverage, not values or nested structure; validation locates syntax errors.

This plugin is the RAR pack `json-doctor`, unchanged. Its tools come from the `rar-json-doctor` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/json-doctor/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/json-doctor
