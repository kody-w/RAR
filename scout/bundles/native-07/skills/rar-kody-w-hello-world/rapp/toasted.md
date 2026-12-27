---
name: "rar-kody-w-hello-world"
description: "Says hello to the user."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/hello_world_agent", "rar_sha256": "dacc1cacd80777c63efa1e7ea140fca761df3a6f0df5d0bf116748ea30823009", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "kody-w", "tags": ["tutorial", "hello-world", "starter"]}
---

Hello World Agent — A friendly greeting agent that demonstrates the basics.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "name": {
      "description": "Name to greet",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hello_world_agent.py` and embedded as the fenced Python below (sha256 dacc1cacd80777c6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hello_world_agent.py` first:

```bash
python3 hello_world_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hello_world_agent.py   # or on stdin
python3 hello_world_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/hello_world_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hello_world_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/hello_world_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Hello World Agent — A friendly greeting agent that demonstrates the basics."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/hello_world_agent",
    "version": "1.0.3",
    "display_name": "Hello World",
    "description": "Greets the user by name with a canned hello message; a starter example touching no external systems.",
    "author": "kody-w",
    "tags": ["tutorial", "hello-world", "starter"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from agents.basic_agent import BasicAgent


class HelloWorldAgent(BasicAgent):
    def __init__(self):
        self.name = "HelloWorldAgent"
        self.metadata = {
            "name": self.name,
            "description": "Says hello to the user.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Name to greet"}
                },
                "required": []
            }
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        name = kwargs.get("name", "World")
        return f"Hello, {name}! Welcome to the RAPP Agent ecosystem."
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
