---
name: "rappstore-kody-w-thoughtbox"
description: ""
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/thoughtbox", "rar_sha256": "d93b56abcc578d8299df787816142c3d0553a018d45e611ad54ac453bf11933b", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["rapplication", "journal", "local-first", "scratchpad", "has-ui"]}
---

Thoughtbox — a local-first reflection journal rapplication.

Drop this singleton into any standard brainstem (`agents/` directory)
and it auto-discovers. Pair it with `ui/index.html` for the bundled
rapplication; the agent works headless without it too.

State model
-----------
The agent is stateless on disk by default — it routes all reads/writes
through the rapplication workspace API (SPEC §12). Entries live under
the workspace key `entries.json` and are an append-only list of dicts:

    [{"id": "<uuid>", "text": "...", "tags": ["..."], "ts": "<iso8601>"}, ...]

If the host brainstem doesn't expose a workspace, the agent falls back
to an in-memory list scoped to the brainstem process — useful for
quick demos but volatile.

Why local-first
---------------
The whole point: nothing leaves the machine. No network calls, no
telemetry, no central server. Export + import are explicit user
actions that produce/consume a JSON blob the user controls.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The action to perform.",
      "enum": [
        "append",
        "list",
        "search",
        "tag",
        "export",
        "import_json",
        "stats",
        "delete"
      ],
      "type": "string"
    },
    "blob": {
      "description": "JSON string to import (for import_json).",
      "type": "string"
    },
    "id": {
      "description": "Entry ID (for delete).",
      "type": "string"
    },
    "limit": {
      "description": "Cap on results (default 50, max 1000).",
      "type": "integer"
    },
    "query": {
      "description": "Substring to search for in entry text.",
      "type": "string"
    },
    "tag": {
      "description": "Tag to filter by (for tag action).",
      "type": "string"
    },
    "tags": {
      "description": "Optional tags for the new entry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "text": {
      "description": "Body of a new entry (for append).",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `thoughtbox_agent.py` and embedded as the fenced Python below (sha256 d93b56abcc578d82…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `thoughtbox_agent.py` first:

```bash
python3 thoughtbox_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 thoughtbox_agent.py   # or on stdin
python3 thoughtbox_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""Thoughtbox — a local-first reflection journal rapplication.

Drop this singleton into any standard brainstem (`agents/` directory)
and it auto-discovers. Pair it with `ui/index.html` for the bundled
rapplication; the agent works headless without it too.

State model
-----------
The agent is stateless on disk by default — it routes all reads/writes
through the rapplication workspace API (SPEC §12). Entries live under
the workspace key `entries.json` and are an append-only list of dicts:

    [{"id": "<uuid>", "text": "...", "tags": ["..."], "ts": "<iso8601>"}, ...]

If the host brainstem doesn't expose a workspace, the agent falls back
to an in-memory list scoped to the brainstem process — useful for
quick demos but volatile.

Why local-first
---------------
The whole point: nothing leaves the machine. No network calls, no
telemetry, no central server. Export + import are explicit user
actions that produce/consume a JSON blob the user controls.
"""

from __future__ import annotations

import json
import time
import uuid
from datetime import datetime, timezone
from typing import Any

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-application/1.0",
    "id": "thoughtbox",
    "name": "Thoughtbox",
    "version": "1.0.0",
    "publisher": "@kody-w",
    "summary": "Local-first reflection journal. Append, list, search, tag, export, import.",
    "category": "productivity",
    "tags": ["rapplication", "journal", "local-first", "scratchpad", "has-ui"],
    "agent": "singleton/thoughtbox_agent.py",
    "ui": "ui/index.html",
}


AGENT = {
    "name": "Thoughtbox",
    "metadata": {
        "name": "Thoughtbox",
        "description": (
            "Local-first reflection journal. Append a thought; list, "
            "search, or filter by tag; export/import the whole journal "
            "as a portable JSON blob. State stays on the box; nothing "
            "leaves the machine unless you explicitly export it."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": [
                        "append", "list", "search", "tag",
                        "export", "import_json", "stats", "delete",
                    ],
                    "description": "The action to perform.",
                },
                "text": {
                    "type": "string",
                    "description": "Body of a new entry (for append).",
                },
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional tags for the new entry.",
                },
                "query": {
                    "type": "string",
                    "description": "Substring to search for in entry text.",
                },
                "tag": {
                    "type": "string",
                    "description": "Tag to filter by (for tag action).",
                },
                "limit": {
                    "type": "integer",
                    "description": "Cap on results (default 50, max 1000).",
                },
                "id": {
                    "type": "string",
                    "description": "Entry ID (for delete).",
                },
                "blob": {
                    "type": "string",
                    "description": "JSON string to import (for import_json).",
                },
            },
            "required": ["action"],
        },
    },
}


_FALLBACK_STORE: list[dict[str, Any]] = []


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load(context: dict | None) -> list[dict[str, Any]]:
    """Read the entries list from workspace, falling back to in-memory."""
    if context and callable(context.get("workspace_read")):
        try:
            raw = context["workspace_read"]("entries.json")
            if raw:
                data = json.loads(raw)
                if isinstance(data, list):
                    return data
        except (json.JSONDecodeError, OSError, RuntimeError):
            pass
    return _FALLBACK_STORE


def _save(entries: list[dict[str, Any]], context: dict | None) -> None:
    """Persist entries via workspace, or update fallback list in place."""
    global _FALLBACK_STORE
    if context and callable(context.get("workspace_write")):
        try:
            context["workspace_write"]("entries.json", json.dumps(entries, indent=2))
            return
        except (OSError, RuntimeError):
            pass
    _FALLBACK_STORE = entries


def _format_entries(entries: list[dict[str, Any]], limit: int) -> str:
    if not entries:
        return "(no entries)"
    rows = []
    for e in entries[:limit]:
        ts = e.get("ts", "")
        tags = e.get("tags") or []
        tag_str = (" #" + " #".join(tags)) if tags else ""
        rows.append(f"[{ts}] {e.get('text', '')}{tag_str}  ({e.get('id', '')[:8]})")
    return "\n".join(rows)


def _do_append(entries: list[dict[str, Any]], text: str,
               tags: list[str] | None) -> dict[str, Any]:
    text = (text or "").strip()
    if not text:
        return {"ok": False, "error": "text is required and non-empty"}
    entry = {
        "id": str(uuid.uuid4()),
        "text": text,
        "tags": [t.strip() for t in (tags or []) if t and t.strip()],
        "ts": _now_iso(),
    }
    entries.append(entry)
    return {"ok": True, "entry": entry, "total": len(entries)}


def _do_list(entries: list[dict[str, Any]], limit: int) -> dict[str, Any]:
    sorted_entries = sorted(entries, key=lambda e: e.get("ts", ""), reverse=True)
    return {
        "ok": True,
        "total": len(entries),
        "shown": min(len(entries), limit),
        "entries": sorted_entries[:limit],
        "rendered": _format_entries(sorted_entries, limit),
    }


def _do_search(entries: list[dict[str, Any]], query: str,
               limit: int) -> dict[str, Any]:
    q = (query or "").strip().lower()
    if not q:
        return {"ok": False, "error": "query is required"}
    matches = [e for e in entries if q in (e.get("text") or "").lower()]
    matches.sort(key=lambda e: e.get("ts", ""), reverse=True)
    return {
        "ok": True,
        "query": query,
        "total": len(matches),
        "shown": min(len(matches), limit),
        "entries": matches[:limit],
        "rendered": _format_entries(matches, limit),
    }


def _do_tag(entries: list[dict[str, Any]], tag: str,
            limit: int) -> dict[str, Any]:
    t = (tag or "").strip().lower()
    if not t:
        return {"ok": False, "error": "tag is required"}
    matches = [e for e in entries if t in [x.lower() for x in (e.get("tags") or [])]]
    matches.sort(key=lambda e: e.get("ts", ""), reverse=True)
    return {
        "ok": True,
        "tag": tag,
        "total": len(matches),
        "shown": min(len(matches), limit),
        "entries": matches[:limit],
        "rendered": _format_entries(matches, limit),
    }


def _do_stats(entries: list[dict[str, Any]]) -> dict[str, Any]:
    tag_counts: dict[str, int] = {}
    for e in entries:
        for t in e.get("tags") or []:
            tag_counts[t] = tag_counts.get(t, 0) + 1
    earliest = min((e.get("ts") for e in entries if e.get("ts")), default=None)
    latest = max((e.get("ts") for e in entries if e.get("ts")), default=None)
    return {
        "ok": True,
        "total": len(entries),
        "earliest": earliest,
        "latest": latest,
        "tag_counts": dict(sorted(tag_counts.items(), key=lambda kv: -kv[1])),
    }


def _do_export(entries: list[dict[str, Any]]) -> dict[str, Any]:
    blob = {
        "schema": "thoughtbox/1.0",
        "exported_at": _now_iso(),
        "count": len(entries),
        "entries": entries,
    }
    return {"ok": True, "json": json.dumps(blob, indent=2), "count": len(entries)}


def _do_import(entries: list[dict[str, Any]], blob: str) -> dict[str, Any]:
    if not blob:
        return {"ok": False, "error": "blob is required"}
    try:
        d = json.loads(blob)
    except json.JSONDecodeError as e:
        return {"ok": False, "error": f"invalid json: {e}"}
    incoming = d.get("entries") if isinstance(d, dict) else d
    if not isinstance(incoming, list):
        return {"ok": False, "error": "blob must contain a list of entries"}
    seen_ids = {e.get("id") for e in entries if e.get("id")}
    added = 0
    for raw in incoming:
        if not isinstance(raw, dict):
            continue
        eid = raw.get("id") or str(uuid.uuid4())
        if eid in seen_ids:
            continue
        text = raw.get("text") or raw.get("body") or ""
        if not text:
            continue
        entries.append({
            "id": eid,
            "text": text,
            "tags": raw.get("tags") or [],
            "ts": raw.get("ts") or _now_iso(),
        })
        seen_ids.add(eid)
        added += 1
    return {"ok": True, "added": added, "total": len(entries)}


def _do_delete(entries: list[dict[str, Any]], entry_id: str) -> dict[str, Any]:
    if not entry_id:
        return {"ok": False, "error": "id is required"}
    before = len(entries)
    entries[:] = [e for e in entries if not (
        e.get("id") == entry_id or e.get("id", "").startswith(entry_id)
    )]
    removed = before - len(entries)
    return {"ok": True, "removed": removed, "total": len(entries)}


def run(context: dict | None = None, **kwargs: Any) -> str:
    """Entry point. Returns a string; rich data is in the JSON payload."""
    action = (kwargs.get("action") or "").strip()
    if not action:
        return json.dumps({"ok": False, "error": "action is required"}, indent=2)

    limit = int(kwargs.get("limit") or 50)
    limit = max(1, min(limit, 1000))

    entries = list(_load(context))
    persistent_actions = {"append", "import_json", "delete"}

    if action == "append":
        result = _do_append(entries, kwargs.get("text") or "", kwargs.get("tags"))
    elif action == "list":
        result = _do_list(entries, limit)
    elif action == "search":
        result = _do_search(entries, kwargs.get("query") or "", limit)
    elif action == "tag":
        result = _do_tag(entries, kwargs.get("tag") or "", limit)
    elif action == "stats":
        result = _do_stats(entries)
    elif action == "export":
        result = _do_export(entries)
    elif action == "import_json":
        result = _do_import(entries, kwargs.get("blob") or "")
    elif action == "delete":
        result = _do_delete(entries, kwargs.get("id") or "")
    else:
        result = {"ok": False, "error": f"unknown action: {action!r}"}

    if result.get("ok") and action in persistent_actions:
        _save(entries, context)

    return json.dumps(result, indent=2)


class ThoughtboxAgent(BasicAgent):
    """BasicAgent wrapper for swarm/brainstem auto-discovery."""

    def __init__(self) -> None:
        super().__init__(name=AGENT["name"], metadata=AGENT["metadata"])

    def perform(self, **kwargs: Any) -> str:
        return run(kwargs.pop("_context", None), **kwargs)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/61Z17KjWJb9FYVepmqUmRgJATkmBuGEB4EkpLodXXhvhIeK/vc53JvVmRXZ8zZ6gs1h27XXOWz9sXX6Lq6a7deyz/NPWz9ovSapu6Qqt1+320/bYHKKOg/a7dff/vZpm4Dr7dc/tl7utEC0teKqj+LOrSYqCsoOrM+dMgIP6hloLcF9HTRh1RRA5Afh5tvdL22Qh582//7v2eg0Uft1Q5Xzr5vP/71pu+brW7n59muCrm/KTdOXv3ws/FJX9S9v2797VdkFU/e2/bRRqzL49buqX7f/AF6WQE/vrUH81cnNW4/CyGHjbPLKc/LPYdK0HTAT5sH76k1aAYNOvmmcus4Tz1mFX97Kt5JpqnrTxUm7aZMyyoMOLE7Krto45Qy8dkrfafyN2zir7aDY/PK7syakhX7f+EkDtFfN/OtbCdZtkm4Dcl599pPWq4agab9sdCdpVvmYdPHm9z6BktIPpi9xV+S/b0DCgOVg4/alnwf+W/mjc//x/ujd1masmqzdxIEDlrXtu7Kq71a9XVW9R2F2ThdsisoP8rfy8/ffW2n9U8sa4rrsXQeIEriZbdx5A8rn9Hn3ZwqB1gZoD9qNk4N8AaMtNDYJELyVXdysGX937UdnPzysHS/YULqw+cXUWRrog2EHR9Bfv2zYsmsSoDFPhmADog2aVVfww2tZMG9+Dz6WfUnbqvx9s6bUaYD35QaYCkr/c1XmM9ABKluFwH2va7+uwa+I+u2Pt23iv22/bt62/9n3if/fK4beth9oWqVfvnz5JnKidhX99k32t3dh++3dpK2II4yA1//xaQOe/221IITvIccVMP0dCn4VtOW/dZtgqqsW+Pk9nE8/FC8EaWw3ruNlbx+wAvD6XAQFwM1HLAAsdeCDUn6A4Z/q66by1lJ9q0vfBmGfr6B5K1994mWgcEUFNAMkDFUO6pAH71i4x/OPXfAXPHzHxBhXebCpK4D1r5uyAh1QRps8cAZQptWPwvGAKPgC+nBTBt0a2sZbQ/kEVoNIAIyKoGvm9XbjrZUD3dUGDcA9qDfISNNtdhtAK+vFWkaQJQAXgC4QCAjB+ehiYMvp1lD93gsg0P5tX6ypFE1N3bh55b47s76yWbmhqfL2y0pGCTDZBn+SW+kUwV/4YOUnpwHSDrThymvAAqCoLgne7z6Mr1d/pcX3ZvkgDFCOb5y22gvKHjDdb9sPIL470K6k2AZO48XgAoDqnVPXcLfvdAou/r4CeV0F2q7drhwM+CUAgNt2c706DNgMpH1ltjXUn/15z8LHotWhb9n8ZSWOHyz8unr4k8bE/1nf2ofzRmA+VHy486/fzpMi6X5WQDv1Sh1N0ALGaDe//MkdGPwJIGbaIDAM/6gQoCuIgmbV+OqDZv5Zo9m73wP8SOc7MSblJnj3du3gf+nimvKfK+i8KwqTHFR+Zbf3SMHSb3X99f9S1f6sS3u/ALBeH/+Trctg/PBs1QRosXh/82eVHwKnaZz5/R6E8bOJU+XPK5k539V+ePwBtH/lLdDVBIAAmsB/R+QHlL9jqnJTsCutJmtACh9b9B9b0AmO73TOt15Ig28dsG2c5jNgoL6DkC8wsAbu//5OXODZ/2TAvc8j1P3YV+uCNnZQ7Lhu/eTexY6O63kYTvgESpJ+iBM4gRyRA+rtfRjD9g6MEP4BC44I4vjYwfEO2N4NEYTc7921OcDO7AVg5y/eEffR0N+EGdgugZUwADsG2Ln8zz9uOu+pqAEUV9J5B/s3v//YuscDeO18aAXq40dD5NXB77g76yxUorIsRDEmkme0unlertfGfrbtOkMtgXkanfSKGiW5Tc80U5o+e/rXGyyElQYZ5C6JyazFFbkt8otaSvbtFUEFf+lxZWkhheyhCwmhVX7cdbfuedrjKglBY5jKojIthCvftEKS3LNy4ea8LajwKcFSmZ65eRHlx+HIZIFH3nAxQ8zmZkkh55uPF8WispmKgSsmfSByY+7S3KEoYgnjlwODQlx2zy3yuIjcnbofa/VIsQ9zHvgj/NIyxDoT+aM6u/xe566HITs2nN2F9ezX2SPBHc7OUbtHc6oSaNypktmwksCbyWoqkpPomvt7il7rMVIlx1OKo9GYt1ymmflQ21F/ndlntseHI/GaHowbHU8Os2+ZJSEej1Y1CdNEkJzzIhWmO0pa7Ig3IvG1K8zuGqfjq77R7EWV5VrjW0w+RzlKhF5Bz7g3DEUI7frweUPPrB2bNzPinnl3kE5xe51bPd8/Kre9n4f4wUt6ET8H3qsu0pE6PoQTd2OzB5JnPEydkvoiH5hXTyrWwuuTikMwTJihAiE3vyaKPVSlWO4mjUebklA2OTLVQQ0Zu3HkVEIq7ntomUltcsOlSxTGXgbRl9Eul6g615ZDdu3L2FFszjYjmPCdWT+rcGvcEke2Y+KAncVIKxQP4xnrkqDjRZSyB52k0tPFpbupmBUj3simdcZFpcLhge159UjfbUo0YZ3vFpYxC4PqoD2PeObeRWyzwcOb9KykG9tP+zGqxFuOeC28jHeEYuGWxBhWSR4vIpdgk9NQYcILID/hzmU+vDqP3XMvtR85FL7yjFxxtBEdm0c+L+rRYG8nVzjdR0aOTBhkRQsF8xYcDMfS4kepPJar5jWDj/mD3aicGIcs/cIihcvqIigFYr8PCewpYcW4s8nnrfEuxD4XXg+6yzy1WfBT5Fi66tVgoys71mHEA4ufkJJPFnV3SCNoruRHQL+sR262OWVPnrsYlGG1qUAr2iGQ3Vg74CUijjpxNjD/IEQlXoiXWz/mljsZZlKdR0KV9TuxW/bFRa7u/UPVS1zE7ru0DpLnnC6OrKcXFNKWQrYG9BJZYnCVr1N7yoaAxkasqIdToliCwomjqsZS33KFNkmSuGDkA1HUXkWU0XstcukclLk5HdVmonHBg/0MSrTx/MITzks8+wAJ+cVQ+DhnGVt+5HJyPzXtVMwv0nI6VSHJYxt3OKxcO8ueYJ1SQ9+ZDpxDSmXPuEnfTeVVMBQ9Fthr0jJhVJbhrBQvaa6NgyxCaUj78NgZd8QOl2IK+sbKd2fRwLTJOxNX0ePJAlBEBrM4zXbSUasrEY3mQIUpBitJyFacVh8qtLhS+7wq7o+bRlvZSWRQ5djXGeGe0I4xMZXyL6fZPGWqMUR0hHRs+swFCxMPKnZBpSiU+/uld/2BaeO5Fs5PE1Ybsa9GNDspSohJczVO1BFOeozqSzotLzrWOp6a2KJtHnaROnrFs79dqYNwu3Immnd1FwOEBItOuqfG5BeONHCUy6qr/zgUuhU3R5GSZvdiOaSWyc/BYRIKndnsQPMprBJ+ZF5iip+qsOIE6nBZKMUaKI8kktCp+lRFTn6kPY0Ql6qR91AIjcU8hMRT2RO64p/ouWXTOOtSm8HkW0w9n49LLcewMz8dXREcZKyHtGT5y0XVgvNj75VoL6FEZfqjsjNz+aK77gXFs8MOqSTmqDk34m4Sik43/p02puL0vGNS+rQmBnmi7pDEampbRkqP1BHJTb2rhHbxlVQ+GZJssyofKge8wUvx+jyJlnHdPyvOCkuSDDLh0MG+trSkbqGOATdEiaioDMeQjBFu8cwMzzL2vHaAlGV3vaR12uKFUJz1BE1ZD2+Wo5nRfnO90JfHVT2y+LXdndxsZ5c6MhPBYPtTGEAlQoLLcv/IpNoXXuR8Mh88euY0sTtxFs1ZrcCkrogJvr8cGYnOBBSaDPRh5pT44l9yF80qRdeV1PFV0wsj1VF5Glm7bNmp5c5KRaK8ZSSplcMUE701L3v88VCIzBqFtlTOF7ED/e+SJ/1GCEIasqXE6lz4wB2tqnIhQbWHQkdZfa3x8pRHzzzNYJV28dqhhRaOuVtfmGBDbJ6toFOTSo7cDZWl4eSmZ70VQ3gsZYN2+6HBMmhSr6kh11Av1zA3dG0ZJanXeZQCmq1FDepuCxQ4BBiVMsHUXY7Op7az0iv8lFHhcqBFq68cywAl7JTUDW4DfoINqQkdLJHYZz1j0aRiHlr5e/9xdmrX83HattH0bp6fXXOTdrEWvVpJcDtPMbR79Nh1ojtyZUvBZySlZb9ucILjjp3cccZ8SgVWie8CUVx5VoJzW9BdA8MdLPTPPJX5qjW1oqGjj5vb8YBAHQatCUTYE5XUU7tmX6UNJPWjG13OWJkKkHmH8d0YLC1iuMud6yapx842osTYhRDLSEIMIhY4oSpPg3c2obszjBRaPnD+0pCSXN7F9HlRxvrIXdHX6cXUMZ2qZzFLO4Y+Ks49OaDIFQDdutMB59CAmMf7k8JbigvTFltwPOs5nWT54vKg5DGm9sYjZuvIXnpI8O+Ad5vLo4WCnAR5W/xiJ+jXO6lP6FTDEIO7aN7er60judbETppIQkr34vL+eZbssZEpTgR0FCUY5j4Eohr3lZH2I3vqUM4eQ0vx3ceOS9TQi64Go6M0ytIwr8uWEsU+fpFI27eDHSTwbXfVz4LBmzFXpaq1F47YtZ2dNHPaWxsn8gCeBVl3sHgOxQcnuDEjRQCN5iwT5KGN/FNb3Y9Mmi7dS4P418MfrzUamzWHpczVPU9sJWtnbRKEQ2+SdYvi4JjYz9Wz0606ttncqUUmjfQGMuX0ybcB5Q6FGTnd4+ledlr1gkl4SDjVSaLdRRUPCpzembMZY9mzXVItkCdZm3jLLmFn5JaZYYPgkEB4ryUcgu4NVsUp8om8BuxUNfU0tYPhJ2Rv0miSwVGHBUWVRhH9OsW4f5U1lG9D3NHj3Malpx6wy4hIByUgq4s2FEKTXSu/HOVsIJ2XfNRDa3FGY+InQmut3e0wsOaxPLzIXqgzvRYtVarP7li5UzIxyuRfYllQoKxD4cWkyfNAlckYMmRu0ZBk6LcishYl63fJeLpyY2BdNGLXng5LSXvZZMSxC44OAxYrlLI7H1nkRlWlf0A6qiyawhet7qE+IQJnF6nTajyB0p3DTAih3ycqJmBmrpCHEfOVSBwI/mSgYRi6oye9FExB9RGvGoRU/NIsYrnGa8y+JSLKX9mdX1iLeDOeMHy+XAaWL7E9Y4BEYhkov78kpVfZ4/PGNDy6EPjLT3fz8mzULKnLED8qoxOXLKKHRod4jaqOr8Ux6/HEVmefO2G9UB6x0qWnNNjDuPrU+NMJyxbkglWGbTfI8QX17ivAA/vU+88ptZVkGE6vKicWlb7jJXXhUbe7Z44UXvlkrl5n1Ok12CJ6HLZealy9jtWinZXHjnWIm0ToSYTwe0Uk1GQ0MTlI8Z68pXJdjk3EFhraDVfX6ZVnfHDzO328h3njEcmk0uqVLeqkw0yle9RlinoVZh5GXTUryR+J5JKYFixfxMRsjdOxOXV7P/Me84OIK+Jcdi+mw1UUGdA40Zn24iSF5Il1srgufx5AMR7juVgKOhANvgi7jDWZfWNW9Y2ZIGa3j5jrXDAQR1Od03EITpcmdabPukmDL0300J0plVDPLR6zUleqjWlbuc30cKYUxSs8oSppD0fB3cMaifvFsX1xLZOXgaYYPq7Kvn6cYrRtD71zgowoQrgChcvx+uzZe3SgFOfIO/ra6V0ZV4oSGUwDXfCL6hfpSwjpOb1So2hdxvuNA18sKczhqNE29Ag+7DxqthXc18vHsbigPfmkdTzHbd/BF3CePt3Yx151BU7Kg9vU7qgochVwZu3ii4QNtH1ux1kjp8y7CZOfUM+4BKSdvl7y+FSrShghAXI5bvGbZqCvJ8YydGKYQ3uIDW7XXLTRVx7WftZcAZpyy3HHucajaOdfvHOn+YaS7Xm5cQ04xukxvw0SV0y8rZOeck7zSpnBOVBTyyFj8keWopYnS9nu6oivnItoyLUPxOLJFy61sR2v36h2IDC+Liy+evIYiwtCPypnrU0r27ABCTtOhKBUyQThAWYyUAPLP64nk/2IFAMgoXQZZJT2+zvDIQHl6RDMsFX9PPj9gLeLgZ0FLSvvNezZeyOoetPbW08YAsf5IItJCl524lFWi74378fRr66MAlvKqb7pHhrGlx6c4aHkjO7TKQ/cGYKYmaly/Mzw3ChrD7qwdzKiwtU+euxt5iKNaulR/gI55J7d9+6eaZQrVVQqcr/tPYMXGr71S3Lnxk+0aQLhBMAb0WV3IvIi8gfw7dsKR2YfIWow+elge1Afx9LgpvF0Ke2itMOTyoJz13nf39JH3JJ9Ku2neU5iSUGqjPN3cInUqN5miL/ErOFKzaDBpjRgukol9x3usTkfNHALWit2NH0qjs95F2AvB8e8iLCeobrYKe77WovT6VMmdOEq6Fh0O1/rOGj0p3w33N1eqayzEB9BcvWjDp81FWzaY9RSFPVf20/bMMmDb4PX7wOij9nRl3peJzv/b1Oij0lPNQB7pResY6/1f4mv77a+/ivjf/u0bbwEmP4YarV5H73Puuq67aom+Pwx2Pr8l8FWO69j9z//gvpzEvUxGvxt+5fJ06ftt/+T1knw91H7qsRrnM6La2cdEsdO+7lPVmfWf4M+5m3AIeDSP/4XzcBIKZ8bAAA= -->
