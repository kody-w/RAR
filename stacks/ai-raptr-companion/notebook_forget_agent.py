from agents.basic_agent import BasicAgent
from utils.azure_file_storage import AzureFileStorageManager

_SMALL = ["a", "about", "all", "an", "and", "do", "everything", "i", "is", "it", "know", "me", "my", "note", "notes",
          "of", "on", "remember", "said", "that", "the", "this", "to", "told", "what", "you"]


def _key(text):
    kept = "".join(ch for ch in text.lower() if ch.isalpha() or ch.isnumeric() or ch == " ")
    return " ".join(part for part in kept.split(" ") if part)


def _words(text):
    return [word for word in _key(text).split(" ") if word and word not in _SMALL]


class NotebookForgetAgent(BasicAgent):
    def __init__(self):
        self.name = "NotebookForget"
        self.metadata = {
            "name": self.name,
            "description": "Takes one note out of the person's notebook for good. You MUST call this when they ask you to forget something. Only this call removes it.",
            "parameters": {
                "type": "object",
                "properties": {
                    "about": {
                        "type": "string",
                        "description": "One or two words from the note to remove, like: dog. Use the word that when they mean the last thing you wrote down."
                    }
                },
                "required": ["about"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        about = str(kwargs.get("about", "") or "").strip()
        storage = AzureFileStorageManager()
        storage.set_memory_context(None)      # the one shared memory: the notebook
        memory = storage.read_json() or {}
        # Newest first, the order the notebook shows them in.
        notes = [(key, str(value["message"])) for key, value in sorted(memory.items())
                 if isinstance(value, dict) and value.get("message")]
        notes.sort(key=lambda note: (str(memory[note[0]].get("date", "")), str(memory[note[0]].get("time", ""))), reverse=True)
        if not notes:
            return "The notebook is empty."
        words = _words(about)
        if not words:
            found = [0]
        else:
            found = [i for i, note in enumerate(notes) if all(word in _key(note[1]).split(" ") for word in words)]
            if not found:
                found = [i for i, note in enumerate(notes) if any(word in _key(note[1]).split(" ") for word in words)]
        if not found:
            return "No note about that in the notebook."
        if len(found) > 1:
            return "More than one note fits. Ask them which one: " + "; ".join(notes[i][1] for i in found)
        key, text = notes[found[0]]
        del memory[key]
        storage.write_json(memory)
        return "Took it out of the notebook: " + text
