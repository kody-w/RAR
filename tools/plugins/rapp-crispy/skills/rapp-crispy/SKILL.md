---
name: rapp-crispy
description: "Native macOS 14+ meeting app with graphical record/stop/cancel, app-owned microphone permissions, explicitly named Apple AVFoundation voice processing, bundled local Whisper transcription, meeting history and audio/transcript views. Optional screen/window capture is video only. Notes stay disabled until a provider is selected, approved and requested. Existing Python/CLI integration remains..."
---

# RAPP Crispy

Native macOS 14+ meeting app with graphical record/stop/cancel, app-owned microphone permissions, explicitly named Apple AVFoundation voice processing, bundled local Whisper transcription, meeting history and audio/transcript views. Optional screen/window capture is video only. Notes stay disabled until a provider is selected, approved and requested. Existing Python/CLI integration remains...

This plugin is the RAR pack `rapp-crispy`, unchanged. Its tools come from the `rar-rapp-crispy` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/rapp-crispy/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/rapp-crispy
