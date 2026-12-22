---
name: markdown-medic
description: "Check a markdown file or docs folder for broken relative links and images, skipped heading levels and duplicate anchors, or generate a table of contents. Never makes network calls."
---

# Markdown Medic

Check a markdown file or docs folder for broken relative links and images, skipped heading levels and duplicate anchors, or generate a table of contents. Never makes network calls.

This plugin is the RAR pack `markdown-medic`, unchanged. Its tools come from the `rar-markdown-medic` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/markdown-medic/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/markdown-medic
