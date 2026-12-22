---
name: summon
description: "Scan a RAR card's QR code with your phone and it installs into your own Brainstem. One agent starts a small sidecar beside the unchanged kernel; it listens only on this Mac and its Tailscale address, and installs through the Brainstem's own /agents/import, which checks every fingerprint."
---

# Summon (scan to install)

Scan a RAR card's QR code with your phone and it installs into your own Brainstem. One agent starts a small sidecar beside the unchanged kernel; it listens only on this Mac and its Tailscale address, and installs through the Brainstem's own /agents/import, which checks every fingerprint.

This plugin is the RAR pack `summon`, unchanged. Its tools come from the `rar-summon` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Drop summon_agent.py into agents/, then say 'start summon'. Requires Tailscale for phones; qrencode for the pairing QR (otherwise a link is shown).

What it remembers stays on this computer, in `~/.rapp/plugins/summon/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/summon
