---
name: "rar-kody-w-hologram-dogg"
description: "Lists the public RAR hologram DOGG channel and asks a local RAPP Zoo to summon a named, hash-verified character or data projection. Downloads data only; the zoo owns the sandboxed renderer."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/hologram_dogg", "rar_sha256": "d4ad3769e2ef14bdef527072bdda1f2d126905bfbe52f30e74ba72ca953c11ee", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "Kody Wildfeuer", "tags": ["hologram", "dogg", "rar", "rapp-zoo", "three-js", "summon"]}
---

List and summon data-only hologram DOGGs through a local RAPP Zoo.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "List, dimension-match, catch one DOGG, or inspect local bottles.",
      "enum": [
        "list",
        "match",
        "summon",
        "status"
      ],
      "type": "string"
    },
    "frame_json": {
      "description": "Optional RAPP frame whose payload supplies match dimensions.",
      "type": "string"
    },
    "hologram_id": {
      "description": "RAR DOGG id, for example holo-avatar.",
      "type": "string"
    },
    "query": {
      "description": "Natural-language dimensions to match against cached bottles.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hologram_dogg_agent.py` and embedded as the fenced Python below (sha256 d4ad3769e2ef14bd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hologram_dogg_agent.py` first:

```bash
python3 hologram_dogg_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hologram_dogg_agent.py   # or on stdin
python3 hologram_dogg_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/hologram_dogg_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hologram_dogg_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/hologram_dogg/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""List and summon data-only hologram DOGGs through a local RAPP Zoo."""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:
                def __init__(self, name=None, metadata=None):
                    if name is not None:
                        self.name = name
                    if metadata is not None:
                        self.metadata = metadata

                def perform(self, **kwargs):
                    del kwargs
                    return "Not implemented."

                def to_tool(self):
                    return {
                        "type": "function",
                        "function": {
                            "name": self.name,
                            "description": self.metadata.get("description", ""),
                            "parameters": self.metadata.get("parameters", {}),
                        },
                    }


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/hologram_dogg",
    "version": "1.1.0",
    "display_name": "HologramDOGG",
    "description": (
        "Lists the public RAR hologram DOGG channel and asks a local RAPP Zoo "
        "to summon a named, hash-verified character or data projection. "
        "Downloads data only; the zoo owns the sandboxed renderer."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["hologram", "dogg", "rar", "rapp-zoo", "three-js", "summon"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


RAR_CATALOG = os.environ.get(
    "RAR_HOLOGRAM_INDEX_URL",
    "https://raw.githubusercontent.com/kody-w/RAR/main/doggs/holograms/index.json",
)
ZOO_BASE = os.environ.get("RAPP_ZOO_URL", "http://127.0.0.1:7070")
MAX_BYTES = 256 * 1024


def _json_request(url: str, *, payload: dict | None = None) -> dict:
    body = None
    headers = {
        "Accept": "application/json",
        "User-Agent": "hologram-dogg-agent/1.0",
    }
    method = "GET"
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
        method = "POST"
    request = urllib.request.Request(
        url,
        data=body,
        headers=headers,
        method=method,
    )
    with urllib.request.urlopen(request, timeout=12) as response:
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("response exceeds the hologram DOGG byte limit")
    parsed = json.loads(raw.decode("utf-8"))
    if not isinstance(parsed, dict):
        raise ValueError("response is not a JSON object")
    return parsed


class HologramDOGGAgent(BasicAgent):
    def __init__(self):
        self.name = "HologramDOGG"
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["list", "match", "summon", "status"],
                        "description": "List, dimension-match, catch one DOGG, or inspect local bottles.",
                    },
                    "hologram_id": {
                        "type": "string",
                        "description": "RAR DOGG id, for example holo-avatar.",
                    },
                    "query": {
                        "type": "string",
                        "description": "Natural-language dimensions to match against cached bottles.",
                    },
                    "frame_json": {
                        "type": "string",
                        "description": "Optional RAPP frame whose payload supplies match dimensions.",
                    },
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action") or "list"
        hologram_id = kwargs.get("hologram_id") or ""
        try:
            if action in {"list", "match"}:
                catalog = _json_request(RAR_CATALOG)
                entries = catalog.get("entries") or []
                if action == "match":
                    if not entries:
                        raise ValueError("RAR hologram bottle index is empty")
                    tokens = set(re.findall(
                        r"[a-z0-9]+",
                        (kwargs.get("query") or "").lower(),
                    ))
                    frame_json = kwargs.get("frame_json") or ""
                    if frame_json:
                        frame = json.loads(frame_json)
                        tokens.update(re.findall(
                            r"[a-z0-9]+",
                            json.dumps(frame.get("payload") or {}).lower(),
                        ))
                    ranked = []
                    for entry in entries:
                        dimensions = set(entry.get("dimensions") or [])
                        matches = sorted(dimensions & tokens)
                        ranked.append((
                            len(matches),
                            entry.get("id") or "",
                            matches,
                            entry,
                        ))
                    ranked.sort(key=lambda item: (-item[0], item[1]))
                    score, _, matches, entry = ranked[0]
                    return json.dumps({
                        "status": "ok",
                        "mode": "dimensional" if score else "nearest-static",
                        "score": score,
                        "matched_dimensions": matches,
                        "bottle": entry,
                    })
                return json.dumps({
                    "status": "ok",
                    "source": RAR_CATALOG,
                    "count": len(entries),
                    "holograms": [
                        {
                            "id": entry.get("id"),
                            "name": entry.get("name"),
                            "kind": entry.get("kind"),
                            "rappid": entry.get("rappid"),
                            "bottle": entry.get("bottle"),
                            "dimensions": entry.get("dimensions") or [],
                        }
                        for entry in entries
                    ],
                })
            if action == "status":
                local = _json_request(f"{ZOO_BASE}/api/holograms")
                return json.dumps({
                    "status": "ok",
                    "zoo": ZOO_BASE,
                    "holograms": local.get("holograms") or [],
                })
            if action == "summon":
                if not hologram_id:
                    return json.dumps({
                        "status": "error",
                        "message": "hologram_id is required for summon.",
                    })
                result = _json_request(
                    f"{ZOO_BASE}/api/holograms/summon",
                    payload={"id": hologram_id},
                )
                return json.dumps({
                    "status": "ok",
                    "message": f"Caught hologram DOGG bottle {hologram_id}.",
                    "result": result,
                })
            return json.dumps({
                "status": "error",
                "message": "action must be list, match, summon, or status.",
            })
        except (OSError, ValueError, urllib.error.URLError) as exc:
            return json.dumps({
                "status": "error",
                "action": action,
                "message": str(exc),
                "hint": (
                    "Start RAPP Zoo for local status/summon, or verify that the "
                    "public RAR hologram DOGG catalog is reachable."
                ),
            })


if __name__ == "__main__":
    print(HologramDOGGAgent().perform(action="list"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
