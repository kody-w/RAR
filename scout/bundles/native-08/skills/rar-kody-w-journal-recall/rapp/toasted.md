---
name: "rar-kody-w-journal-recall"
description: "Look up earlier conversations with this Brainstem from the owner's own journal: 'what did I ask about X', 'what did we say last Tuesday', 'find the answer about Y' (action recall, with query and optional since/until dates). Also 'stop logging' / 'pause the journal' (pause_logging), 'start logging again' (resume_logging), and 'are you keeping the log?' (status)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/journal_recall_agent", "rar_sha256": "f6358978b97b93606c74b987803dfc099f42e3ff143825040616102d5f8201bf", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["journal", "memory", "history", "search", "recall"]}
---

Journal Recall — ask your Brainstem what you two said before, from the record you own.

"What did I ask about the Peru trip?", "what did we say last Tuesday?", "stop logging for a while", "are you
keeping the log?" The answers come from the Brainstem Journal on this device (the sidecar on :7074, fed by the
journal_tap grail layer). Nothing leaves the device; the agent only reads the journal's search door.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "recall",
        "pause_logging",
        "resume_logging",
        "status"
      ],
      "type": "string"
    },
    "n": {
      "description": "for recall: how many matches (default 10)",
      "type": "integer"
    },
    "query": {
      "description": "for recall: the words to look for (topic, name, phrase)",
      "type": "string"
    },
    "since": {
      "description": "for recall: ISO date or datetime, e.g. 2026-11-01",
      "type": "string"
    },
    "until": {
      "description": "for recall: ISO date or datetime",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `journal_recall_agent.py` and embedded as the fenced Python below (sha256 f6358978b97b9360…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `journal_recall_agent.py` first:

```bash
python3 journal_recall_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 journal_recall_agent.py   # or on stdin
python3 journal_recall_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/journal_recall_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/journal_recall_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/journal_recall_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Journal Recall — ask your Brainstem what you two said before, from the record you own.

"What did I ask about the Peru trip?", "what did we say last Tuesday?", "stop logging for a while", "are you
keeping the log?" The answers come from the Brainstem Journal on this device (the sidecar on :7074, fed by the
journal_tap grail layer). Nothing leaves the device; the agent only reads the journal's search door.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/journal_recall_agent",
    "version": "1.0.0",
    "display_name": "Journal Recall",
    "description": "Finds earlier conversations in the owner's Brainstem Journal (what did I ask about X, what did we say last Tuesday) and pauses or resumes the journal's recording from chat.",
    "author": "kody-w",
    "tags": ["journal", "memory", "history", "search", "recall"],
    "category": "memory",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import urllib.parse
import urllib.request

from agents.basic_agent import BasicAgent

JOURNAL = os.environ.get("JOURNAL_URL", "http://127.0.0.1:7074").rstrip("/")
STORE = os.path.expanduser(os.environ.get("JOURNAL_STORE", "~/.brainstem/journal"))
PAUSED = os.path.join(STORE, "paused")
DOWN = ("The journal is not running on this device, so there is no record to search. "
        "It starts with: python3 journal.py (brainstem-journal) or `journal install-login`.")


class JournalRecallAgent(BasicAgent):
    def __init__(self):
        self.name = "JournalRecall"
        self.metadata = {
            "name": self.name,
            "description": (
                "Look up earlier conversations with this Brainstem from the owner's own journal: 'what did I ask "
                "about X', 'what did we say last Tuesday', 'find the answer about Y' (action recall, with query and "
                "optional since/until dates). Also 'stop logging' / 'pause the journal' (pause_logging), 'start "
                "logging again' (resume_logging), and 'are you keeping the log?' (status)."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["recall", "pause_logging", "resume_logging", "status"]},
                    "query": {"type": "string", "description": "for recall: the words to look for (topic, name, phrase)"},
                    "since": {"type": "string", "description": "for recall: ISO date or datetime, e.g. 2026-11-01"},
                    "until": {"type": "string", "description": "for recall: ISO date or datetime"},
                    "n": {"type": "integer", "description": "for recall: how many matches (default 10)"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def _get(self, path):
        with urllib.request.urlopen(JOURNAL + path, timeout=10) as r:
            return json.loads(r.read().decode("utf-8"))

    def perform(self, action="recall", query=None, since=None, until=None, n=None, **_):
        if action == "pause_logging":
            os.makedirs(STORE, exist_ok=True)
            open(PAUSED, "a").close()
            return "Paused: new turns are not being recorded in the journal until you say to start again."
        if action == "resume_logging":
            try:
                os.remove(PAUSED)
            except FileNotFoundError:
                pass
            return "Recording again: every turn goes to the journal on this device."
        if action == "status":
            paused = os.path.exists(PAUSED)
            try:
                st = self._get("/journal/stats")
            except Exception:
                return DOWN + (" Recording is also paused." if paused else "")
            return (f"The journal holds {st.get('frames', 0)} recorded turns at {st.get('store')}. "
                    + ("Recording is PAUSED." if paused else "Recording is on."))
        # recall
        if not query or not str(query).strip():
            return "Tell me what to look for, e.g. 'what did I ask about the Peru trip'."
        q = {"q": query, "n": int(n or 10)}
        if since:
            q["since"] = since
        if until:
            q["until"] = until
        try:
            res = self._get("/journal/search?" + urllib.parse.urlencode(q))
        except Exception:
            return DOWN
        hits = res.get("hits") or []
        if not hits:
            return f"Nothing in the journal matches '{query}'" + (f" since {since}" if since else "") + "."
        lines = [f"From the journal ({res.get('total', len(hits))} matching turn(s); answer only from these):"]
        for h in hits:
            at = (h.get("at") or "")[:16].replace("T", " ")
            req = " ".join((h.get("request") or "").split())[:160]
            ans = " ".join((h.get("response") or "").split())[:240]
            mark = f" [{h['reaction']}]" if h.get("reaction") else ""
            lines.append(f"- {at}  you: {req}  |  it: {ans}{mark}")
        return "\n".join(lines)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
