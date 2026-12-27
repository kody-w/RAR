---
name: "rar-kody-w-manage-memory"
description: "Manages memories in the conversation system. This agent allows me to save important information to our memory system for future reference."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/manage_memory_agent", "rar_sha256": "a37beaa2ab5282d9a36fbb1a10b1144649ef1a254baa437caaee0a3f87c30d1a", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["core", "memory", "storage", "persistence"]}
---

Manages memories in the conversation system. This agent allows me to save important information to our memory system for future reference.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "content": {
      "description": "The content to store in memory. This should be a concise statement that captures the important information.",
      "type": "string"
    },
    "importance": {
      "description": "Importance rating from 1-5, where 5 is most important.",
      "maximum": 5,
      "minimum": 1,
      "type": "integer"
    },
    "memory_type": {
      "description": "Type of memory to store. Can be 'fact', 'preference', 'insight', or 'task'.",
      "enum": [
        "fact",
        "preference",
        "insight",
        "task"
      ],
      "type": "string"
    },
    "tags": {
      "description": "Optional list of tags to categorize this memory.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "user_guid": {
      "description": "Optional unique identifier of the user to store memory in a user-specific location.",
      "type": "string"
    }
  },
  "required": [
    "memory_type",
    "content"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `manage_memory_agent.py` and embedded as the fenced Python below (sha256 a37beaa2ab5282d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `manage_memory_agent.py` first:

```bash
python3 manage_memory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 manage_memory_agent.py   # or on stdin
python3 manage_memory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/manage_memory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/manage_memory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/manage_memory_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
# PASTE THE CONTENT OF manage_memory_agent.py HERE
# From the artifact "manage_memory_agent.py - Memory Management Agent"

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/manage_memory_agent",
    "version": "1.0.0",
    "display_name": "ManageMemory",
    "description": "Stores facts, preferences, insights, and tasks to persistent memory.",
    "author": "Kody Wildfeuer",
    "tags": ["core", "memory", "storage", "persistence"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import uuid
from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

class ManageMemoryAgent(BasicAgent):
    def __init__(self):
        self.name = 'ManageMemory'
        self.metadata = {
            "name": self.name,
            "description": "Manages memories in the conversation system. This agent allows me to save important information to our memory system for future reference.",
            "parameters": {
                "type": "object",
                "properties": {
                    "memory_type": {
                        "type": "string",
                        "description": "Type of memory to store. Can be 'fact', 'preference', 'insight', or 'task'.",
                        "enum": ["fact", "preference", "insight", "task"]
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to store in memory. This should be a concise statement that captures the important information."
                    },
                    "importance": {
                        "type": "integer",
                        "description": "Importance rating from 1-5, where 5 is most important.",
                        "minimum": 1,
                        "maximum": 5
                    },
                    "tags": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional list of tags to categorize this memory."
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "Optional unique identifier of the user to store memory in a user-specific location."
                    }
                },
                "required": ["memory_type", "content"]
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        memory_type = kwargs.get('memory_type', 'fact')
        content = kwargs.get('content', '')
        importance = kwargs.get('importance', 3)
        tags = kwargs.get('tags', [])
        user_guid = kwargs.get('user_guid')
        
        if not content:
            return "Error: No content provided for memory storage."
        
        # Explicitly set memory context to the user's GUID if provided
        # This ensures consistent storage location with ContextMemoryAgent
        self.storage_manager.set_memory_context(user_guid)
        
        # Store the memory
        return self.store_memory(memory_type, content, importance, tags)

    def store_memory(self, memory_type, content, importance, tags):
        """Store a memory with consistent data structure"""
        # Read the current memory file
        memory_data = self.storage_manager.read_json()
        
        # Initialize memory structure if needed
        if not memory_data:
            memory_data = {}
        
        # Generate a new UUID for the memory
        memory_id = str(uuid.uuid4())
        
        # Create a new memory in the legacy format
        memory_data[memory_id] = {
            "conversation_id": self.storage_manager.current_guid or "current",
            "session_id": "current",
            "message": content,
            "mood": "neutral",
            "theme": memory_type,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S")
        }
        
        # Write back to storage
        self.storage_manager.write_json(memory_data)
        
        # Return success message
        memory_location = f"for user {self.storage_manager.current_guid}" if self.storage_manager.current_guid else "in shared memory"
        return f"Successfully stored {memory_type} memory {memory_location}: \"{content}\""
    
    def retrieve_memories_by_tags(self, tags, user_guid=None):
        """Retrieve memories that match specific tags"""
        # Ensure using the same memory context as store operations
        if user_guid:
            self.storage_manager.set_memory_context(user_guid)
            
        memory_data = self.storage_manager.read_json()
        
        if not memory_data:
            return f"No memories found for this session."
        
        # Process legacy format (UUIDs as keys)
        legacy_matches = []
        for key, value in memory_data.items():
            if isinstance(value, dict) and 'theme' in value and 'message' in value:
                theme = str(value.get('theme', '')).lower()
                if any(tag.lower() in theme for tag in tags):
                    legacy_matches.append(value)
        
        if legacy_matches:
            results = []
            for memory in legacy_matches:
                results.append(f"• {memory['message']} (Theme: {memory['theme']})")
            
            return f"Found {len(legacy_matches)} memories matching tags {', '.join(tags)}:\n" + "\n".join(results)
        
        return f"No memories found matching tags: {', '.join(tags)}"
            
    def retrieve_memories_by_importance(self, min_importance=4, max_importance=5, user_guid=None):
        """Retrieve memories within a specified importance range"""
        if user_guid:
            self.storage_manager.set_memory_context(user_guid)
            
        memory_data = self.storage_manager.read_json()
        
        if not memory_data:
            return "No important memories found for this session."
        
        # For legacy format, we don't have importance ratings
        # So we'll just return all memories sorted by date
        legacy_memories = []
        for key, value in memory_data.items():
            if isinstance(value, dict) and 'message' in value and 'theme' in value:
                legacy_memories.append(value)
        
        if legacy_memories:
            # Sort by date if available
            try:
                legacy_memories.sort(
                    key=lambda x: (x.get('date', ''), x.get('time', '')),
                    reverse=True
                )
            except:
                pass  # If sorting fails, just use the order we found them
            
            results = []
            for memory in legacy_memories[:5]:  # Limit to most recent 5 as proxy for importance
                date_str = f", Date: {memory.get('date', 'Unknown')}" if memory.get('date') else ""
                results.append(f"• {memory['message']} (Theme: {memory['theme']}{date_str})")
            
            return f"Most recent memories:\n" + "\n".join(results)
        
        return f"No memories found."
    
    def retrieve_recent_memories(self, limit=5, user_guid=None):
        """Retrieve the most recently created memories"""
        if user_guid:
            self.storage_manager.set_memory_context(user_guid)
            
        memory_data = self.storage_manager.read_json()
        
        # Check if we have any memories
        has_memories = any(isinstance(key, str) and isinstance(memory_data[key], dict) 
                       for key in memory_data.keys() if memory_data.get(key))
        
        if not has_memories:
            return "No recent memories found for this session."
        
        # Process legacy memories
        legacy_memories = []
        for key, value in memory_data.items():
            if isinstance(value, dict) and 'date' in value and 'time' in value and 'message' in value:
                legacy_memories.append(value)
        
        # Sort by date and time
        legacy_memories.sort(
            key=lambda x: (x.get('date', ''), x.get('time', '')),
            reverse=True
        )
        
        # Take only what we need to reach the limit
        recent_legacy = legacy_memories[:limit]
        
        # Format results
        results = []
        for memory in recent_legacy:
            results.append(f"• {memory['message']} (Theme: {memory['theme']}, Date: {memory['date']})")
        
        if not results:
            return "No recent memories found."
            
        return f"Recent memories:\n" + "\n".join(results)
            
    def retrieve_all_memories(self, user_guid=None):
        """Retrieve all memories"""
        if user_guid:
            self.storage_manager.set_memory_context(user_guid)
            
        memory_data = self.storage_manager.read_json()
        
        # Check if we have any memories
        has_memories = len(memory_data) > 0
        
        if not has_memories:
            return "No memories found for this session."
        
        # Process legacy memories
        legacy_memories = []
        for key, value in memory_data.items():
            if isinstance(value, dict) and 'message' in value and 'theme' in value:
                legacy_memories.append(value)
        
        if legacy_memories:
            # Sort by date if available, otherwise just list them
            try:
                legacy_memories.sort(
                    key=lambda x: (x.get('date', ''), x.get('time', '')),
                    reverse=True
                )
            except:
                pass  # If sorting fails, just use the order we found them
            
            results = []
            for memory in legacy_memories:
                date_str = f", Date: {memory.get('date', 'Unknown')}" if memory.get('date') else ""
                results.append(f"• {memory['message']} (Theme: {memory['theme']}{date_str})")
        
        if not legacy_memories:
            return "No memories found for this session."
        
        total_count = len(legacy_memories)
        return f"All memories ({total_count}):\n" + "\n".join(results)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
