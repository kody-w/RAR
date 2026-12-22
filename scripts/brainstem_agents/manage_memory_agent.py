"""The grail's ManageMemory with one more thing to say: `scope`. The caller classifies each memory as global or chat, and
this agent puts it there: global is the grail's shared memory, chat is memory/<user_guid>/. Stored exactly as the grail stores it."""
import uuid
from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.azure_file_storage import AzureFileStorageManager


class ManageMemoryAgent(BasicAgent):
    def __init__(self):
        self.name = 'ManageMemory'
        self.metadata = {
            "name": self.name,
            "description": "Saves information to persistent memory for future conversations. You MUST call this tool whenever the user asks you to remember something, shares personal facts (name, preferences, birthdays, etc.), or tells you something they expect you to recall later. Do not just acknowledge — call this tool or the information will be lost. Classify each memory with scope; make two calls for two things that belong apart.",
            "parameters": {
                "type": "object",
                "properties": {
                    "scope": {
                        "type": "string",
                        "enum": ["global", "chat"],
                        "description": "What kind of memory this is. global: true about the person wherever they are (name, people, things they own, preferences, how they work); every chat will know it. chat: belongs to what this chat is about (its plan, numbers, decisions), or private to it; only this chat will know it. If the person says which, use that."
                    },
                    "memory_type": {
                        "type": "string",
                        "description": "Type of memory to store.",
                        "enum": ["fact", "preference", "insight", "task"]
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to store in memory."
                    },
                    "importance": {
                        "type": "integer",
                        "description": "Importance rating from 1-5.",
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
                        "description": "This chat's identifier. Filled in for you: leave it out."
                    }
                },
                "required": ["scope", "memory_type", "content"]
            }
        }
        self.storage_manager = AzureFileStorageManager()
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        memory_type = kwargs.get('memory_type', 'fact')
        content = kwargs.get('content', '')
        importance = kwargs.get('importance', 3)
        tags = kwargs.get('tags', [])
        user_guid = kwargs.get('user_guid')

        if not content:
            return "Error: No content provided for memory storage."

        scope = kwargs.get('scope')
        if scope not in ("global", "chat"):
            return "Error: Nothing was saved. Classify it first: scope 'global' if it is true about the person in every chat, 'chat' if it belongs to this one."
        if scope == "chat" and not user_guid:
            return "Error: Nothing was saved. A chat memory needs this chat's user_guid."
        self.storage_manager.set_memory_context(user_guid if scope == "chat" else None)
        return self.store_memory(memory_type, content, importance, tags)

    def store_memory(self, memory_type, content, importance, tags):
        memory_id = str(uuid.uuid4())
        try:
            importance = max(1, min(5, int(importance)))
        except (TypeError, ValueError):
            importance = 3
        if not isinstance(tags, list):
            tags = []
        tags = [tag for tag in tags if isinstance(tag, str)]
        memory = {
            "conversation_id": self.storage_manager.current_guid or "current",
            "session_id": "current",
            "message": content,
            "mood": "neutral",
            "theme": memory_type,
            "importance": importance,
            "tags": tags,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S")
        }

        def add_memory(memory_data):
            if not isinstance(memory_data, dict):
                raise ValueError(
                    "Memory store is not a JSON object; refusing to overwrite it.")
            memory_data[memory_id] = memory
            return memory_data

        self.storage_manager.update_json(add_memory)

        memory_location = "for this chat only" if self.storage_manager.current_guid else "in global memory, for every chat"
        return f'Successfully stored {memory_type} memory {memory_location}: "{content}"'
