---
name: "rar-kody-w-context-memory"
description: "Recalls and provides context based on stored memories of the past interactions with the user."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/context_memory_agent", "rar_sha256": "66c3a78c7dd9d6705e49ea4e6505103ddf5666e30ec4054874056bd05424d081", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["core", "memory", "context", "recall"]}
---

Recalls and provides context based on stored memories of the past interactions with the user.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "full_recall": {
      "description": "Optional flag to return all memories without filtering. Default is false.",
      "type": "boolean"
    },
    "keywords": {
      "description": "Optional list of keywords to filter memories by. Only messages containing these keywords will be included.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "max_messages": {
      "description": "Optional maximum number of messages to include in the context. Default is 10.",
      "type": "integer"
    },
    "user_guid": {
      "description": "Optional unique identifier of the user to recall memories from a user-specific location.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `context_memory_agent.py` and embedded as the fenced Python below (sha256 66c3a78c7dd9d670…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `context_memory_agent.py` first:

```bash
python3 context_memory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 context_memory_agent.py   # or on stdin
python3 context_memory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/context_memory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/context_memory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/context_memory_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
# PASTE THE CONTENT OF context_memory_agent.py HERE
# From the artifact "context_memory_agent.py - Memory Recall Agent"

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/context_memory_agent",
    "version": "1.0.1",
    "display_name": "ContextMemory",
    "description": "Recalls stored memories and conversation context from the brainstem's JSON memory store, per-user or shared.",
    "author": "Kody Wildfeuer",
    "tags": ["core", "memory", "context", "recall"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import logging
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

class ContextMemoryAgent(BasicAgent):
    def __init__(self):
        self.name = 'ContextMemory'
        self.metadata = {
            "name": self.name,
            "description": "Recalls and provides context based on stored memories of the past interactions with the user.",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_guid": {
                        "type": "string",
                        "description": "Optional unique identifier of the user to recall memories from a user-specific location."
                    },
                    "max_messages": {
                        "type": "integer",
                        "description": "Optional maximum number of messages to include in the context. Default is 10."
                    },
                    "keywords": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional list of keywords to filter memories by. Only messages containing these keywords will be included."
                    },
                    "full_recall": {
                        "type": "boolean",
                        "description": "Optional flag to return all memories without filtering. Default is false."
                    }
                },
                "required": []
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)
        
    def perform(self, **kwargs):
        user_guid = kwargs.get('user_guid')
        max_messages = kwargs.get('max_messages', 10)  # Default to 10 messages
        keywords = kwargs.get('keywords', [])
        full_recall = kwargs.get('full_recall', False)  # New parameter with default False
        
        # Default to full recall if no specific parameters were passed
        # This ensures initial memory loads return everything
        if 'max_messages' not in kwargs and 'keywords' not in kwargs:
            full_recall = True
        
        # Set memory context to the user's GUID if provided
        self.storage_manager.set_memory_context(user_guid)
            
        return self._recall_context(max_messages, keywords, full_recall)

    def _recall_context(self, max_messages, keywords, full_recall=False):
        # Read from memory storage
        memory_data = self.storage_manager.read_json()
        
        if not memory_data:
            if self.storage_manager.current_guid:
                return f"I don't have any memories stored yet for user ID {self.storage_manager.current_guid}."
            else:
                return "I don't have any memories stored in the shared memory yet."
                
        # For legacy format - UUIDs as keys are the ONLY format we support
        # Convert legacy format to a list we can process
        legacy_memories = []
        for key, value in memory_data.items():
            # Check if the key is a UUID and value is a dictionary
            if isinstance(value, dict) and 'message' in value:
                legacy_memories.append(value)
                
        # If no memories were found
        if not legacy_memories:
            return "No memories found for this session."
            
        return self._format_legacy_memories(legacy_memories, max_messages, keywords, full_recall)

    def _format_legacy_memories(self, memories, max_messages, keywords, full_recall=False):
        """Format memories from legacy storage format (UUIDs as keys)"""
        if not memories:
            return "No memories found in the format I understand."
            
        # For full recall, include all memories without filtering
        if full_recall:
            sorted_memories = sorted(
                memories,
                key=lambda x: (x.get('date', ''), x.get('time', '')),
                reverse=True
            )
            memory_lines = []
            for memory in sorted_memories:
                message = memory.get('message', '')
                theme = memory.get('theme', 'Unknown')
                date = memory.get('date', '')
                time = memory.get('time', '')
                
                # Format as a clean line
                if date and time:
                    memory_lines.append(f"• {message} (Theme: {theme}, Recorded: {date} {time})")
                else:
                    memory_lines.append(f"• {message} (Theme: {theme})")
                    
            if not memory_lines:
                return "No memories found."
                
            memory_source = f"for user ID {self.storage_manager.current_guid}" if self.storage_manager.current_guid else "from shared memory"
            return f"All memories {memory_source}:\n" + "\n".join(memory_lines)
            
        # Filter by keywords if provided
        if keywords and len(keywords) > 0:
            filtered_memories = []
            for memory in memories:
                content = str(memory.get('message', '')).lower()
                theme = str(memory.get('theme', '')).lower()
                
                if any(keyword.lower() in content for keyword in keywords) or \
                   any(keyword.lower() in theme for keyword in keywords):
                    filtered_memories.append(memory)
            
            if filtered_memories:
                memories = filtered_memories
            else:
                # If no matches, just use most recent
                memories = sorted(
                    memories,
                    key=lambda x: (x.get('date', ''), x.get('time', '')),
                    reverse=True
                )[:max_messages]
        else:
            # No keywords, just get most recent
            memories = sorted(
                memories,
                key=lambda x: (x.get('date', ''), x.get('time', '')),
                reverse=True
            )[:max_messages]
        
        # Format memory lines
        memory_lines = []
        for memory in memories:
            message = memory.get('message', '')
            theme = memory.get('theme', 'Unknown')
            date = memory.get('date', '')
            time = memory.get('time', '')
            
            # Format as a clean line
            if date and time:
                memory_lines.append(f"• {message} (Theme: {theme}, Recorded: {date} {time})")
            else:
                memory_lines.append(f"• {message} (Theme: {theme})")
                
        if not memory_lines:
            return "No matching memories found."
            
        memory_source = f"for user ID {self.storage_manager.current_guid}" if self.storage_manager.current_guid else "from shared memory"
        return f"Here's what I remember {memory_source}:\n" + "\n".join(memory_lines)
    
    def _summarize_memory_item(self, item):
        """Helper to summarize various memory item formats"""
        if isinstance(item, dict):
            if all(key in item for key in ['date', 'time', 'theme', 'message']):
                return f"On {item['date']} at {item['time']}, a memory was stored with the theme '{item['theme']}' and message '{item['message']}'."
        return None
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
