from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.azure_file_storage import AzureFileStorageManager

# Where today's talk is left for this agent, in the Brainstem's own storage:
# {"day": "2026-11-30", "entry": "", "talk": [{"mine": true, "text": "..."}]}
_FILE = "journal/today.json"


class JournalTodayAgent(BasicAgent):
    def __init__(self):
        self.name = "JournalToday"
        self.metadata = {
            "name": self.name,
            "description": "Reads back what the two of you said earlier today. You MUST call this when they ask what you talked about today. Say back only what it gives you.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        today = AzureFileStorageManager().read_json(_FILE)
        if not isinstance(today, dict) or today.get("day") != datetime.now().strftime("%Y-%m-%d"):
            return "Nothing was said yet today."
        entry = str(today.get("entry") or "").strip()
        if entry:
            return "You already wrote today's journal entry: " + entry
        lines = [line for line in (today.get("talk") or []) if isinstance(line, dict) and line.get("text")][-20:]
        if not lines:
            return "Nothing was said yet today."
        return "Said today, oldest first:\n" + "\n".join(("They said: " if line.get("mine") else "You said: ") + str(line["text"]) for line in lines)
