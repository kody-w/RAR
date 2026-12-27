---
name: "rar-kody-w-rapp-x-notary-canary"
description: "Validates the Issues-backed RAR notarization lifecycle."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_x_notary_canary_agent", "rar_sha256": "c006e2637b31eb84db60a7832d730b37cd004d497b7d7ae589f2464706f03918", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.2.0", "author": "Kody W", "tags": ["canary", "notary", "rapp_x"]}
---

RAPP + X notarization canary for end-to-end registry validation.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_x_notary_canary_agent.py` and embedded as the fenced Python below (sha256 c006e2637b31eb84…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_x_notary_canary_agent.py` first:

```bash
python3 rapp_x_notary_canary_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_x_notary_canary_agent.py   # or on stdin
python3 rapp_x_notary_canary_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rapp_x_notary_canary_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_x_notary_canary_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rapp_x_notary_canary_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RAPP + X notarization canary for end-to-end registry validation."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rapp_x_notary_canary_agent",
    "version": "1.2.0",
    "display_name": "RAPP X Notary Canary",
    "description": "Validates the Issues-backed RAR notarization lifecycle.",
    "author": "Kody W",
    "tags": ["canary", "notary", "rapp_x"],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


class RappXNotaryCanaryAgent(BasicAgent):
    def __init__(self):
        self.name = "RappXNotaryCanaryAgent"
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {"type": "object", "properties": {}},
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs) -> str:
        return f"RAPP + X canary v1.2 restored: {kwargs.get('message', 'ok')}"


if __name__ == "__main__":
    print(RappXNotaryCanaryAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
