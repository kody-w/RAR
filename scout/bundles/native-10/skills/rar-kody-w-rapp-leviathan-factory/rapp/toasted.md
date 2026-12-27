---
name: "rar-kody-w-rapp-leviathan-factory"
description: "Retired compatibility adapter. Use @kody-w/full_rapp_leviathan for the clean-room Full RAPP Leviathan protocol."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_leviathan_factory", "rar_sha256": "ec4a05f14e2149e80674ca6270942c3650539f20ea584de7cd3055c247e8c194", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.3.0", "author": "kody-w", "tags": ["retired", "compatibility", "leviathan"]}
---

Retired compatibility adapter for the pre-protocol Leviathan factory.

The former implementation was intentionally removed. The clean-room public
protocol now lives at @kody-w/full_rapp_leviathan.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "additionalProperties": true,
  "properties": {
    "action": {
      "description": "Ignored legacy action.",
      "type": "string"
    },
    "operation": {
      "enum": [
        "retired"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_leviathan_factory_agent.py` and embedded as the fenced Python below (sha256 ec4a05f14e2149e8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_leviathan_factory_agent.py` first:

```bash
python3 rapp_leviathan_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_leviathan_factory_agent.py   # or on stdin
python3 rapp_leviathan_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rapp_leviathan_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_leviathan_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rapp_leviathan_factory/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Retired compatibility adapter for the pre-protocol Leviathan factory.

The former implementation was intentionally removed. The clean-room public
protocol now lives at @kody-w/full_rapp_leviathan.
"""

from __future__ import annotations

import json

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rapp_leviathan_factory",
    "version": "0.3.0",
    "display_name": "RappLeviathanFactory",
    "description": (
        "Retired compatibility adapter. Use @kody-w/full_rapp_leviathan "
        "for the clean-room Full RAPP Leviathan protocol."
    ),
    "author": "kody-w",
    "industry": "meta",
    "tags": ["retired", "compatibility", "leviathan"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


class RappLeviathanFactoryAgent(BasicAgent):
    def __init__(self):
        self.name = "RappLeviathanFactory"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["retired"],
                    },
                    "action": {
                        "type": "string",
                        "description": "Ignored legacy action.",
                    },
                },
                "required": [],
                "additionalProperties": True,
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, operation="retired", action="", **kwargs):
        return json.dumps({
            "status": "retired",
            "package": "@kody-w/rapp_leviathan_factory",
            "replacement": "@kody-w/full_rapp_leviathan",
            "message": (
                "This package no longer implements Leviathan generation. "
                "Install the clean-room Full RAPP Leviathan protocol package."
            ),
        }, indent=2)


if __name__ == "__main__":
    print(RappLeviathanFactoryAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
