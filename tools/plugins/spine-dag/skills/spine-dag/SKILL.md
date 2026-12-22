---
name: spine-dag
description: "Universal Directed-Acyclic-Graph analyser. Point it at any folder, code project, Excel workbook, JSON/YAML config, or block of prose; it builds the dependency graph, finds hubs, leaves, orphans, cycles, and the critical path, scores Spine Health 0-100, and returns Markdown with a Mermaid diagram, ASCII tree, and a <spine-dag-json> envelope a UI can render."
---

# SpineDAG

Universal Directed-Acyclic-Graph analyser. Point it at any folder, code project, Excel workbook, JSON/YAML config, or block of prose; it builds the dependency graph, finds hubs, leaves, orphans, cycles, and the critical path, scores Spine Health 0-100, and returns Markdown with a Mermaid diagram, ASCII tree, and a <spine-dag-json> envelope a UI can render.

This plugin is the RAR pack `spine-dag`, unchanged. Its tools come from the `rar-spine-dag` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/spine-dag/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/spine-dag
