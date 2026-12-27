---
name: "rar-kody-w-parallel-dimensions"
description: "Tracks independent what-if branches, detects conflicting assertions, and merges only compatible dimensions using an append-only local record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/parallel_dimensions_agent", "rar_sha256": "d1e6ed9c0a69f581b705a4e8ee01440d5a0e3b5ad9efa9a78fcd156eb4ac1aad", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["planning", "what-if", "branches", "append-only", "offline"]}
---

Parallel Dimensions — append-only what-if branches with deterministic merging.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "about": {
      "type": "string"
    },
    "action": {
      "enum": [
        "branch",
        "explore",
        "compatible",
        "merge",
        "amend",
        "show",
        "list"
      ],
      "type": "string"
    },
    "assertions": {
      "type": "object"
    },
    "dimension": {
      "type": "string"
    },
    "other": {
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "step": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `parallel_dimensions_agent.py` and embedded as the fenced Python below (sha256 d1e6ed9c0a69f581…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `parallel_dimensions_agent.py` first:

```bash
python3 parallel_dimensions_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 parallel_dimensions_agent.py   # or on stdin
python3 parallel_dimensions_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/parallel_dimensions_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/parallel_dimensions_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/parallel_dimensions_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Parallel Dimensions — append-only what-if branches with deterministic merging."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/parallel_dimensions_agent",
    "version": "1.0.0",
    "display_name": "Parallel Dimensions",
    "description": "Tracks independent what-if branches, detects conflicting assertions, and merges only compatible dimensions using an append-only local record.",
    "author": "kody-w",
    "tags": ["planning", "what-if", "branches", "append-only", "offline"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import hashlib
import json
import os
from pathlib import Path
import threading
from datetime import datetime, timezone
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


def _store():
    configured = os.environ.get("RAPP_DIMENSION_STORE")
    if configured:
        return Path(configured).expanduser()
    return Path.home() / ".rapp" / "agent_data" / "parallel_dimensions.jsonl"


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _load():
    path = _store()
    if not path.exists():
        return []
    events = []
    previous = ""
    with path.open(encoding="utf-8", errors="strict") as handle:
        for number, line in enumerate(handle, 1):
            event = json.loads(line)
            payload = {key: value for key, value in event.items() if key != "hash"}
            expected = hashlib.sha256(
                json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            if event.get("previous") != previous or event.get("hash") != expected:
                raise ValueError(f"dimension record is corrupt at line {number}")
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


def _dimensions():
    dimensions = {}
    for event in _load():
        payload = event["payload"]
        identifier = payload.get("dimension")
        if not identifier:
            continue
        state = dimensions.setdefault(identifier, {
            "dimension": identifier,
            "about": "",
            "steps": [],
            "assertions": {},
            "state": "open",
            "opened": event["utc"],
            "merged_into": None,
        })
        if event["kind"] == "dimension.branched":
            state["about"] = payload["about"]
        elif event["kind"] == "dimension.step":
            state["steps"].append(payload.get("step", ""))
            state["assertions"].update(payload.get("assertions", {}))
        elif event["kind"] == "dimension.amended":
            state["steps"].append(f"AMENDED: {payload.get('reason', '')}")
            state["assertions"].update(payload.get("assertions", {}))
        elif event["kind"] == "dimension.merged":
            state["state"] = "merged"
            state["merged_into"] = payload["into"]
        elif event["kind"] == "dimension.parked":
            state["state"] = "parked"
    return dimensions


def _conflicts(left, right):
    shared = set(left["assertions"]) & set(right["assertions"])
    return {
        key: (left["assertions"][key], right["assertions"][key])
        for key in shared
        if left["assertions"][key] != right["assertions"][key]
    }


class ParallelDimensionsAgent(BasicAgent):
    def __init__(self):
        self.name = "ParallelDimensions"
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
                            "branch", "explore", "compatible", "merge",
                            "amend", "show", "list",
                        ],
                    },
                    "about": {"type": "string"},
                    "dimension": {"type": "string"},
                    "other": {"type": "string"},
                    "step": {"type": "string"},
                    "assertions": {"type": "object"},
                    "reason": {"type": "string"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        action = str(kwargs.get("action") or "list").strip().lower()
        dimensions = _dimensions()
        if action == "branch":
            about = str(kwargs.get("about") or "").strip()
            if not about:
                return "Provide the possibility this dimension should explore."
            identifier = uuid.uuid4().hex[:10]
            _append("dimension.branched", {
                "dimension": identifier,
                "about": about[:500],
            })
            return f"Opened dimension {identifier}: {about[:120]}"
        if action == "explore":
            identifier = str(kwargs.get("dimension") or "").strip()
            if identifier not in dimensions:
                return f"No dimension {identifier}."
            assertions = kwargs.get("assertions") or {}
            if not isinstance(assertions, dict):
                return "assertions must be an object."
            clean = {
                str(key)[:80]: str(value)[:300]
                for key, value in assertions.items()
            }
            _append("dimension.step", {
                "dimension": identifier,
                "step": str(kwargs.get("step") or "")[:500],
                "assertions": clean,
            })
            return f"Recorded a step in dimension {identifier}."
        if action in ("compatible", "merge"):
            left_id = str(kwargs.get("dimension") or "").strip()
            right_id = str(kwargs.get("other") or "").strip()
            if left_id not in dimensions or right_id not in dimensions:
                return "Provide two existing dimension identifiers."
            conflicts = _conflicts(dimensions[left_id], dimensions[right_id])
            if conflicts:
                details = "; ".join(
                    f"{key}: {values[0]!r} vs {values[1]!r}"
                    for key, values in sorted(conflicts.items())
                )
                if action == "merge":
                    _append("dimension.parked", {
                        "dimension": right_id,
                        "reason": f"conflicts with {left_id}",
                    })
                    return f"Not merged. Conflicts: {details}"
                return f"Incompatible. Conflicts: {details}"
            if action == "compatible":
                return "Compatible. No conflicting assertions."
            _append("dimension.merged", {
                "dimension": right_id,
                "into": left_id,
            })
            return f"Merged {right_id} into {left_id}."
        if action == "amend":
            identifier = str(kwargs.get("dimension") or "").strip()
            if identifier not in dimensions:
                return f"No dimension {identifier}."
            assertions = kwargs.get("assertions") or {}
            if not isinstance(assertions, dict):
                return "assertions must be an object."
            _append("dimension.amended", {
                "dimension": identifier,
                "reason": str(kwargs.get("reason") or "")[:500],
                "assertions": {
                    str(key)[:80]: str(value)[:300]
                    for key, value in assertions.items()
                },
            })
            return f"Appended an amendment to dimension {identifier}."
        if action == "show":
            identifier = str(kwargs.get("dimension") or "").strip()
            state = dimensions.get(identifier)
            return (
                json.dumps(state, indent=2, sort_keys=True)
                if state else f"No dimension {identifier}."
            )
        if not dimensions:
            return "No dimensions yet."
        return "\n".join(
            f"{item['dimension']} [{item['state']}] "
            f"{len(item['steps'])} step(s): {item['about'][:80]}"
            for item in sorted(dimensions.values(), key=lambda value: value["opened"])
        )


if __name__ == "__main__":
    print(ParallelDimensionsAgent().perform(action="list"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
