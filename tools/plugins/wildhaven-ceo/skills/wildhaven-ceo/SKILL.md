---
name: wildhaven-ceo
description: "CEO prompt wrapper for relevant text supplied in workspace_context on each call. No retrieval: no file reads, URL fetching, vault indexing or retained documents. Without context, responses are generic operator-style inferences. Answers with your Brainstem's AI."
---

# WildhavenCEO

CEO prompt wrapper for relevant text supplied in workspace_context on each call. No retrieval: no file reads, URL fetching, vault indexing or retained documents. Without context, responses are generic operator-style inferences. Answers with your Brainstem's AI.

This plugin is the RAR pack `wildhaven-ceo`, unchanged. Its tools come from the `rar-wildhaven-ceo` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/wildhaven-ceo/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/wildhaven-ceo
