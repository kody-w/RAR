---
name: fleet-management
description: "Drop-in pack that turns one brainstem into a fleet controller for a network of Mac-mini brainstems. Two files: fleet_agent.py (the SSH-driven fleet adapter — discover, authorize, exec, read, write, tail, chat any twin on any peer, mesh-exec, mesh-chat, plus brainstem-aware actions like provision_brainstem / install_agent / hatch_egg / boot_federation; AND escape-hatch actions custom / extend /..."
---

# Fleet Management

Drop-in pack that turns one brainstem into a fleet controller for a network of Mac-mini brainstems. Two files: fleet_agent.py (the SSH-driven fleet adapter — discover, authorize, exec, read, write, tail, chat any twin on any peer, mesh-exec, mesh-chat, plus brainstem-aware actions like provision_brainstem / install_agent / hatch_egg / boot_federation; AND escape-hatch actions custom / extend /...

This plugin is the RAR pack `fleet-management`, unchanged. Its tools come from the `rar-fleet-management` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Drop both files into your brainstem's agents/ directory. load_agents() picks them up on the next /chat — no restart. The LLM gets Fleet(...) and HatchTwinEgg(...) as tools immediately. To deploy to a peer mini: (1) Fleet(action='authorize', host='<mini>.local') and paste the printed line on the mini's terminal; (2) Fleet(action='provision_brainstem', host='<mini>.local'); (3) Fleet(action='hatch_egg', host='<mini>.local', egg_url='http://your-host:8765/some.egg'); (4) Fleet(action='boot_federation', host='<mini>.local'). Or just describe it in natural language and the brainstem composes the calls itself.

What it remembers stays on this computer, in `~/.rapp/plugins/fleet-management/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/fleet-management
