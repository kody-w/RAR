---
name: organism-lifecycle
description: "Two agents that turn a vanilla brainstem into a full organism host: Twin (summon/hatch/boot/stop/list/inspect — full digital-twin lifecycle) + EggHatcher (universal .egg cartridge router that introspects manifest.schema/type and dispatches to organism / rapplication / session / neighborhood / estate). Both were kernel-shipped through 2026-05-10; relocated to RAR so the base install stays..."
---

# Organism Lifecycle

Two agents that turn a vanilla brainstem into a full organism host: Twin (summon/hatch/boot/stop/list/inspect — full digital-twin lifecycle) + EggHatcher (universal .egg cartridge router that introspects manifest.schema/type and dispatches to organism / rapplication / session / neighborhood / estate). Both were kernel-shipped through 2026-05-10; relocated to RAR so the base install stays...

This plugin is the RAR pack `organism-lifecycle`, unchanged. Its tools come from the `rar-organism-lifecycle` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Drop both files into your brainstem's agents/ directory and restart. The LLM picks up Twin(...) and HatchEgg(...) as tools on the next /chat request.

What it remembers stays on this computer, in `~/.rapp/plugins/organism-lifecycle/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/organism-lifecycle
