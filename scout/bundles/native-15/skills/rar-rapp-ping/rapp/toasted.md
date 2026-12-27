---
name: "rar-rapp-ping"
description: "Returns 'pong'. Smoke test for the agent dispatch path."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/ping_agent", "rar_sha256": "bcd367fbb3174f0128309a6f98df1b461f012dfdea619e4dae9b301c8b607bf9", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "RAPP", "tags": ["diagnostic", "smoke-test", "minimal"]}
---

ping_agent — Returns 'pong'. Smoke test for agent dispatch.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ping_agent.py` and embedded as the fenced Python below (sha256 bcd367fbb3174f01…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ping_agent.py` first:

```bash
python3 ping_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ping_agent.py   # or on stdin
python3 ping_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/ping_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ping_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/ping_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""ping_agent — Returns 'pong'. Smoke test for agent dispatch."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/ping_agent",
    "version": "1.0.1",
    "display_name": "Ping",
    "description": "Returns 'pong'. The smallest possible agent — useful as a smoke test that the brainstem can discover, load, and dispatch a tool call end-to-end.",
    "author": "RAPP",
    "tags": ["diagnostic", "smoke-test", "minimal"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent


class PingAgent(BasicAgent):
    def __init__(self):
        self.name = "Ping"
        self.metadata = {
            "name": self.name,
            "description": "Returns 'pong'. Smoke test for the agent dispatch path.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        return "pong"
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
