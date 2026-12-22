---
name: blackbox
description: "Ask your Brainstem what your computer did while you were not looking: what is using the most memory, why it restarted, what is frozen, what the guard did overnight, and let a frozen job carry on or stop it. A recorder that runs beside the Brainstem and one agent file that speaks for it; the kernel is untouched. STAGING: one install, one day of use; it moves down a layer only after real users..."
---

# Blackbox

Ask your Brainstem what your computer did while you were not looking: what is using the most memory, why it restarted, what is frozen, what the guard did overnight, and let a frozen job carry on or stop it. A recorder that runs beside the Brainstem and one agent file that speaks for it; the kernel is untouched. STAGING: one install, one day of use; it moves down a layer only after real users...

This plugin is the RAR pack `blackbox`, unchanged. Its tools come from the `rar-blackbox` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): First: python3 blackbox.py install (once per Mac; macOS). Then copy blackbox_agent.py into your brainstem's agents/. Ask: 'what happened on my computer overnight?'.

What it remembers stays on this computer, in `~/.rapp/plugins/blackbox/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/blackbox
