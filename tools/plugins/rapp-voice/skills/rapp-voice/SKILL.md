---
name: rapp-voice
description: "Native macOS dictation with local whisper.cpp recognition, a weighted dictionary, app-aware cleanup, and safe insertion or manual-copy fallback. Optional cloud polish is off until explicitly consented."
---

# RAPP Voice

Native macOS dictation with local whisper.cpp recognition, a weighted dictionary, app-aware cleanup, and safe insertion or manual-copy fallback. Optional cloud polish is off until explicitly consented.

This plugin is the RAR pack `rapp-voice`, unchanged. Its tools come from the `rar-rapp-voice` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/rapp-voice/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/rapp-voice
