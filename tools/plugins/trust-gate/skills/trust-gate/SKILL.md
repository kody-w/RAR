---
name: trust-gate
description: "Your Brainstem's credit score for its own claims. Before it says done, it bets part of its score that the claim is true; a judge or you settle the bet from evidence a stranger can open. A wrong confident claim costs the stake, a right one pays a little, and the score gates what it may do alone (80+ ordinary; 50-79 asks before anything irreversible; under 50 you verify every claim). One agent..."
---

# Trust Gate

Your Brainstem's credit score for its own claims. Before it says done, it bets part of its score that the claim is true; a judge or you settle the bet from evidence a stranger can open. A wrong confident claim costs the stake, a right one pays a little, and the score gates what it may do alone (80+ ordinary; 50-79 asks before anything irreversible; under 50 you verify every claim). One agent...

This plugin is the RAR pack `trust-gate`, unchanged. Its tools come from the `rar-trust-gate` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Copy trust_gate_agent.py into your brainstem's agents/. It loads on the next /chat, no restart. Ask: 'what is your trust score?'. Before any 'done' the model is told to call TrustGate(action='wager', claim=..., confidence=0.5-1.0, klass=statement|done|release|destructive, needs='path: or https:// a stranger can open'). Settle with TrustGate(action='settle', wager=<id>, outcome=won|lost|void, evidence=...). Ledger: ~/.brainstem/data/trust/ledger.jsonl (set BRAINSTEM_DATA to move it).

What it remembers stays on this computer, in `~/.rapp/plugins/trust-gate/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/trust-gate
