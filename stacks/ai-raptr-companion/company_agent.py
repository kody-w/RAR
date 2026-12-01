from agents.basic_agent import BasicAgent


class CompanyAgent(BasicAgent):
    def __init__(self):
        self.name = "Company"
        self.metadata = {
            "name": self.name,
            "description": "For everything else. Call this with kind talk when they just want to talk. Call it with kind cannot_do when they ask for something you cannot do from this phone, like ordering, buying, calling, texting, searching the web or opening another app.",
            "parameters": {
                "type": "object",
                "properties": {
                    "kind": {
                        "type": "string",
                        "description": "talk, or cannot_do.",
                        "enum": ["talk", "cannot_do"]
                    },
                    "ask": {
                        "type": "string",
                        "description": "What they asked for, in a few words."
                    }
                },
                "required": ["kind"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        kind = str(kwargs.get("kind", "talk") or "talk").strip()
        ask = str(kwargs.get("ask", "") or "").strip()
        if kind == "cannot_do":
            return "You cannot do this from the phone: " + (ask if ask else "what they asked") + ". Tell them so in one plain sentence. You can talk, keep notes, set reminders and read back today's talk."
        return "Nothing to look up or write down. Answer them yourself in one to three short, warm sentences."
