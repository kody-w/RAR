---
name: "rar-kody-w-thread-tracker"
description: "Routes remarks into durable local topic threads, lists open work, and parks or closes threads without deleting their history."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/thread_tracker_agent", "rar_sha256": "c6768a7a25c21f3047e8cb47a96528f83f126742bdbafb9f13e4df4ebb30aad5", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["threads", "notes", "routing", "append-only", "offline"]}
---

Thread Tracker — local append-only topic routing that keeps work from getting lost.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "place",
        "open",
        "list",
        "topics",
        "close",
        "park",
        "show"
      ],
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "text": {
      "type": "string"
    },
    "thread": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `thread_tracker_agent.py` and embedded as the fenced Python below (sha256 c6768a7a25c21f30…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `thread_tracker_agent.py` first:

```bash
python3 thread_tracker_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 thread_tracker_agent.py   # or on stdin
python3 thread_tracker_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/thread_tracker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/thread_tracker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/thread_tracker_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Thread Tracker — local append-only topic routing that keeps work from getting lost."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/thread_tracker_agent",
    "version": "1.0.0",
    "display_name": "Thread Tracker",
    "description": "Routes remarks into durable local topic threads, lists open work, and parks or closes threads without deleting their history.",
    "author": "kody-w",
    "tags": ["threads", "notes", "routing", "append-only", "offline"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import threading
import uuid

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                if name is not None:
                    self.name = name
                if metadata is not None:
                    self.metadata = metadata

            def perform(self, **kwargs):
                return "Not implemented."


_LOCK = threading.RLock()
_WORDS = re.compile(r"[a-z0-9][a-z0-9_-]{1,}")
_STOP = {
    "about", "after", "again", "also", "been", "being", "from", "have",
    "into", "just", "more", "that", "their", "then", "this", "what", "when",
    "where", "which", "with", "would", "your",
}


def _store():
    configured = os.environ.get("RAPP_THREAD_STORE")
    if configured:
        return Path(configured).expanduser()
    return Path.home() / ".rapp" / "agent_data" / "thread_tracker.jsonl"


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _terms(text):
    return {
        word for word in _WORDS.findall(text.casefold())
        if word not in _STOP
    }


def _load():
    path = _store()
    if not path.exists():
        return []
    events = []
    previous = ""
    with path.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            event = json.loads(line)
            payload = {key: value for key, value in event.items() if key != "hash"}
            expected = hashlib.sha256(
                json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            if event.get("previous") != previous or event.get("hash") != expected:
                raise ValueError(f"thread record is corrupt at line {number}")
            events.append(event)
            previous = event["hash"]
    return events


def _append(kind, payload):
    with _LOCK:
        events = _load()
        path = _store()
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        if os.name != "nt":
            path.parent.chmod(0o700)
        event = {
            "utc": _now(),
            "kind": kind,
            "payload": payload,
            "previous": events[-1]["hash"] if events else "",
        }
        event["hash"] = hashlib.sha256(
            json.dumps(event, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, sort_keys=True) + "\n")
        if os.name != "nt":
            path.chmod(0o600)
        return event


def _threads():
    threads = {}
    for event in _load():
        payload = event["payload"]
        identifier = payload.get("thread")
        if not identifier:
            continue
        item = threads.setdefault(identifier, {
            "thread": identifier,
            "topic": "",
            "notes": [],
            "state": "open",
            "opened": event["utc"],
            "touched": event["utc"],
            "terms": set(),
        })
        item["touched"] = event["utc"]
        if event["kind"] == "thread.opened":
            item["topic"] = payload["topic"]
            item["terms"].update(payload.get("terms", []))
        elif event["kind"] == "thread.note":
            item["notes"].append(payload["note"])
            item["terms"].update(payload.get("terms", []))
        elif event["kind"] == "thread.closed":
            item["state"] = "closed"
            item["reason"] = payload.get("reason", "")
        elif event["kind"] == "thread.parked":
            item["state"] = "parked"
    return threads


def _best_match(terms, threads, floor=2):
    candidates = []
    for item in threads.values():
        if item["state"] == "closed":
            continue
        score = len(terms & item["terms"])
        candidates.append((score, item["touched"], item["thread"], item))
    if not candidates:
        return None, 0
    score, _, _, item = max(candidates)
    return (item, score) if score >= floor else (None, score)


class ThreadTrackerAgent(BasicAgent):
    def __init__(self):
        self.name = "ThreadTracker"
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": [
                            "place", "open", "list", "topics",
                            "close", "park", "show",
                        ],
                    },
                    "text": {"type": "string"},
                    "thread": {"type": "string"},
                    "reason": {"type": "string"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        action = str(kwargs.get("action") or "list").strip().lower()
        threads = _threads()
        text = str(kwargs.get("text") or "").strip()
        if action in ("place", "open"):
            if not text:
                return "Provide a remark or topic."
            terms = _terms(text)
            match, score = (None, 0) if action == "open" else _best_match(
                terms, threads
            )
            if match:
                _append("thread.note", {
                    "thread": match["thread"],
                    "note": text[:1000],
                    "terms": sorted(terms),
                })
                return (
                    f"Placed on thread {match['thread']} "
                    f"({score} shared terms): {match['topic'][:100]}"
                )
            identifier = uuid.uuid4().hex[:10]
            _append("thread.opened", {
                "thread": identifier,
                "topic": text[:500],
                "terms": sorted(terms),
            })
            return f"Opened thread {identifier}: {text[:120]}"
        if action in ("close", "park"):
            identifier = str(kwargs.get("thread") or "").strip()
            if identifier not in threads:
                return f"No thread {identifier}."
            _append(
                "thread.closed" if action == "close" else "thread.parked",
                {
                    "thread": identifier,
                    "reason": str(kwargs.get("reason") or "")[:500],
                },
            )
            return f"Thread {identifier} {action}d. History was preserved."
        if action == "show":
            identifier = str(kwargs.get("thread") or "").strip()
            item = threads.get(identifier)
            if not item:
                return f"No thread {identifier}."
            safe = {**item, "terms": sorted(item["terms"])}
            return json.dumps(safe, indent=2, sort_keys=True)
        if action == "topics":
            if not threads:
                return "Nothing tracked yet."
            latest_day = max(item["touched"][:10] for item in threads.values())
            items = [
                item for item in threads.values()
                if item["touched"][:10] == latest_day
            ]
            counts = Counter()
            for item in items:
                counts.update(item["terms"])
            lines = [f"Covered on {latest_day}:"]
            lines.extend(
                f"[{item['state']}] {item['thread']} {item['topic'][:100]}"
                for item in sorted(items, key=lambda value: value["touched"])
            )
            recurring = [
                term for term, count in counts.most_common(8) if count > 1
            ]
            if recurring:
                lines.append("Recurring terms: " + ", ".join(recurring))
            return "\n".join(lines)
        active = [
            item for item in threads.values() if item["state"] != "closed"
        ]
        if not active:
            return "No open threads."
        return "\n".join(
            f"{item['thread']} [{item['state']}] "
            f"{len(item['notes'])} note(s): {item['topic'][:100]}"
            for item in sorted(active, key=lambda value: value["touched"])
        )


if __name__ == "__main__":
    print(ThreadTrackerAgent().perform(action="list"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
