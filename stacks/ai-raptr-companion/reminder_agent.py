from datetime import datetime, timedelta
from agents.basic_agent import BasicAgent
from utils.azure_file_storage import AzureFileStorageManager

_DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
# Where the offer is left, in the Brainstem's own storage, for whoever shows the yes button:
# {"text": "call mom", "when": "2026-12-01T09:00"}   (the phone's own clock, no zone)
_FILE = "reminders/offer.json"


def _clock(said):
    """'9', '9am', '3:30 pm', '15:00' -> (hour, minute), or None."""
    text = said.lower().replace(" ", "").replace(".", "")
    half = ""
    if text.endswith("am") or text.endswith("pm"):
        half = text[-2:]
        text = text[:-2]
    parts = text.split(":")
    if len(parts) > 2 or not all(part.isascii() and part.isdigit() and len(part) <= 2 for part in parts):
        return None
    hour = int(parts[0])
    minute = int(parts[1]) if len(parts) == 2 else 0
    if half == "pm" and hour < 12:
        hour += 12
    elif half == "am" and hour == 12:
        hour = 0
    elif half == "" and len(parts) == 1 and 1 <= hour <= 6:
        hour += 12
    if hour > 23 or minute > 59:
        return None
    return hour, minute


class ReminderAgent(BasicAgent):
    def __init__(self):
        self.name = "Reminder"
        self.metadata = {
            "name": self.name,
            "description": "Offers the person a reminder on this phone. You MUST call this whenever they ask to be reminded of something. It puts a button on the screen; the reminder is kept only when they tap yes.",
            "parameters": {
                "type": "object",
                "properties": {
                    "what": {
                        "type": "string",
                        "description": "What to remind them of, in a few words, like: call mom."
                    },
                    "day": {
                        "type": "string",
                        "description": "The day as they said it: today, tomorrow, a weekday like friday, or a date like 2026-12-24. Leave it out if they gave no day."
                    },
                    "time": {
                        "type": "string",
                        "description": "The time as they said it, like: 9, 9am, 3:30 pm or 15:00. Leave it out if they gave no time."
                    }
                },
                "required": ["what"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        what = str(kwargs.get("what", "") or "").strip()
        day = str(kwargs.get("day", "") or "").strip().lower()
        said = str(kwargs.get("time", "") or "").strip()
        if not what:
            return "Nothing offered. Ask them what the reminder is for."
        if not said:
            return "Nothing offered. Ask them what time."
        clock = _clock(said)
        if clock is None:
            return "Nothing offered. Ask them what time, like 9 or 3:30 pm."
        now = datetime.now()
        today = datetime(now.year, now.month, now.day, clock[0], clock[1])
        if day == "":
            when = today if today > now else today + timedelta(days=1)
        elif day in ("today", "tonight"):
            when = today
        elif day == "tomorrow":
            when = today + timedelta(days=1)
        elif day in _DAYS:
            when = today + timedelta(days=(_DAYS.index(day) - now.weekday()) % 7)
            if when <= now:
                when = when + timedelta(days=7)
        else:
            try:
                date = datetime.strptime(day, "%Y-%m-%d")
            except ValueError:
                return "Nothing offered. Ask them which day."
            when = datetime(date.year, date.month, date.day, clock[0], clock[1])
        if when <= now:
            return "Nothing offered. That time has already passed. Ask them for a later one."
        AzureFileStorageManager().write_json({"text": what, "when": when.strftime("%Y-%m-%dT%H:%M")}, _FILE)
        return "Offered, not kept yet: " + what + ", " + when.strftime("%Y-%m-%d %H:%M") + ". There is a button on the screen now. Ask them to tap it to keep the reminder."
