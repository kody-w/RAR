# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/basic_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/basic_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/basic_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
BasicAgent — Base class for all RAPP agents.
Every agent in the RAPP ecosystem inherits from this.

The class below is the Brainstem's own agents/basic_agent.py, byte for byte, so saving this file over it changes nothing.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/basic_agent",
    "version": "1.0.2",
    "display_name": "BasicAgent",
    "description": "Provides the base class every RAPP agent inherits from; stores the agent's name and metadata, and describes the agent to the AI.",
    "author": "RAPP Core",
    "tags": ["devtools", "base-class", "required"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": [],
}
# ═══════════════════════════════════════════════════════════════


class BasicAgent:
    """Base class for all RAPP Brainstem agents. Extend this in your private agent files."""

    def __init__(self, name=None, metadata=None):
        if name is not None:
            self.name = name
        elif not hasattr(self, "name"):
            self.name = "BasicAgent"
        if metadata is not None:
            self.metadata = metadata
        elif not hasattr(self, "metadata"):
            self.metadata = {
                "name": self.name,
                "description": "Base agent -- override this.",
                "parameters": {"type": "object", "properties": {}, "required": []}
            }

    def perform(self, **kwargs):
        return "Not implemented."

    def system_context(self):
        """Optional: return a string to inject into the system prompt each turn.
        Override in agents that provide persistent context (e.g. memory)."""
        return None

    def to_tool(self):
        """Returns OpenAI function-calling tool definition."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {"type": "object", "properties": {}})
            }
        }
