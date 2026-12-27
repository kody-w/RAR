---
name: "rar-rapp-estate-outbound"
description: "Write a signed neighborhood event to the operator's outbound lane on disk. Returns the file path + a publish hint. Refuses if the event is missing sig/pub/from or if the neighborhood rappid is empty."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/estate_outbound", "rar_sha256": "a918d6922c3ac93566aa0de306edee4caaba38b91d5b4818a00d338ab5c84861", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "RAPP", "tags": ["estate", "outbound", "federation", "neighborhood", "publish"]}
---

estate_outbound_agent.py — stage a signed event for federation roll-up.

The companion to commons_post_agent (and any future per-neighborhood post
agent): commons_post composes + the host signs, then this agent writes
the signed event to the operator's outbound lane (Article XLVIII), where
each neighborhood's federation roll-up can find it on its beat.

Outbound lane layout (on disk):

  ~/.brainstem/outbound/<sanitized-neighborhood-rappid>/<event-filename>.json

Filename:   <sha256(pub_jwk_canonical)[:16]>-<ts:replace ':' with '-'>.json
            (matches events/SCHEMA.md so the federation roll-up can union
             without renaming.)

The agent does NOT push the lane to a public estate repo — pushing is the
operator's responsibility (`git -C ~/.brainstem push estate-outbound main`
or equivalent). The agent prints the hint, surfaces what was staged, and
returns the path so the host UI can wire a "publish" button.

Future companion: an `estate_publish_agent` that wraps `git add/commit/push`
against the operator's public-estate remote, with provenance logged into
`~/.brainstem/bonds.json` per CONSTITUTION Article XLVIII.

Runs in any host that exposes BasicAgent (Pyodide tether, server brainstem,
swarm) — pure stdlib except for the (already-loaded) BasicAgent base.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "event": {
      "description": "The signed event object. Must include schema, from, ts, sig, pub at minimum.",
      "type": "object"
    },
    "neighborhood_rappid": {
      "description": "Target neighborhood's rappid, consolidated form rappid:@<owner>/<slug>:<64hex>. Determines which subdir of ~/.brainstem/outbound/ receives the event.",
      "type": "string"
    }
  },
  "required": [
    "neighborhood_rappid",
    "event"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `estate_outbound_agent.py` and embedded as the fenced Python below (sha256 a918d6922c3ac935…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `estate_outbound_agent.py` first:

```bash
python3 estate_outbound_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 estate_outbound_agent.py   # or on stdin
python3 estate_outbound_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/estate_outbound_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/estate_outbound_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/estate_outbound/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""estate_outbound_agent.py — stage a signed event for federation roll-up.

The companion to commons_post_agent (and any future per-neighborhood post
agent): commons_post composes + the host signs, then this agent writes
the signed event to the operator's outbound lane (Article XLVIII), where
each neighborhood's federation roll-up can find it on its beat.

Outbound lane layout (on disk):

  ~/.brainstem/outbound/<sanitized-neighborhood-rappid>/<event-filename>.json

Filename:   <sha256(pub_jwk_canonical)[:16]>-<ts:replace ':' with '-'>.json
            (matches events/SCHEMA.md so the federation roll-up can union
             without renaming.)

The agent does NOT push the lane to a public estate repo — pushing is the
operator's responsibility (`git -C ~/.brainstem push estate-outbound main`
or equivalent). The agent prints the hint, surfaces what was staged, and
returns the path so the host UI can wire a "publish" button.

Future companion: an `estate_publish_agent` that wraps `git add/commit/push`
against the operator's public-estate remote, with provenance logged into
`~/.brainstem/bonds.json` per CONSTITUTION Article XLVIII.

Runs in any host that exposes BasicAgent (Pyodide tether, server brainstem,
swarm) — pure stdlib except for the (already-loaded) BasicAgent base.
"""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:  # type: ignore
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/estate_outbound",
    "version": "1.0.2",
    "display_name": "EstateOutbound",
    "description": (
        "Writes an already-signed neighborhood event into ~/.brainstem/outbound/ for federation roll-up; pushing to the estate repo stays manual."
    ),
    "author": "RAPP",
    "tags": ["estate", "outbound", "federation", "neighborhood", "publish"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "neighborhood_rappid": "rappid:@rapp-commons/origin:3727bc584708e539d69792713fbb200688c634744cce2d9614fa5aefd4ff295f",
            "event": {"schema": "rapp-commons-event/1.0", "kind": "hello", "from": "...", "ts": "...", "body": "...", "sig": "...", "pub": {}}
        }
    },
}


def _outbound_root() -> pathlib.Path:
    return pathlib.Path(os.path.expanduser("~/.brainstem/outbound"))


def _sanitize_rappid(rappid: str) -> str:
    """Filesystem-safe slug for a rappid. Reversible enough for human reads;
    matches the rule used by the planted neighborhood's own naming.
    """
    return re.sub(r"[^A-Za-z0-9._-]+", "_", rappid)[:200]


def _canonical_json(d: dict) -> str:
    return json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _fingerprint(pub_jwk: dict) -> str:
    canonical = _canonical_json(pub_jwk)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _ts_safe(ts: str) -> str:
    return ts.replace(":", "-")


class EstateOutboundAgent(BasicAgent):
    def __init__(self):
        self.name = "StageOutboundEvent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Write a signed neighborhood event to the operator's outbound "
                "lane on disk. Returns the file path + a publish hint. Refuses "
                "if the event is missing sig/pub/from or if the neighborhood "
                "rappid is empty."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "neighborhood_rappid": {
                        "type": "string",
                        "description": "Target neighborhood's rappid, consolidated form rappid:@<owner>/<slug>:<64hex>. Determines which subdir of ~/.brainstem/outbound/ receives the event.",
                    },
                    "event": {
                        "type": "object",
                        "description": "The signed event object. Must include schema, from, ts, sig, pub at minimum.",
                    },
                },
                "required": ["neighborhood_rappid", "event"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        nbhd = (kwargs.get("neighborhood_rappid") or "").strip()
        event = kwargs.get("event")

        if not nbhd:
            return json.dumps({"error": "neighborhood_rappid is required"})
        if not isinstance(event, dict):
            return json.dumps({"error": "event must be an object"})
        for required in ("schema", "from", "ts", "sig", "pub"):
            if required not in event:
                return json.dumps({"error": f"event missing required field '{required}'"})
        if not isinstance(event["pub"], dict):
            return json.dumps({"error": "event.pub must be a JWK object"})

        # Filename per events/SCHEMA.md so the federation roll-up unions
        # without renaming.
        fp = _fingerprint(event["pub"])[:16]
        ts_safe = _ts_safe(str(event["ts"]))
        filename = f"{fp}-{ts_safe}.json"

        outbound_dir = _outbound_root() / _sanitize_rappid(nbhd)
        try:
            outbound_dir.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            return json.dumps({"error": f"could not create {outbound_dir}: {e}"})

        out_path = outbound_dir / filename
        try:
            out_path.write_text(_canonical_json(event) + "\n", encoding="utf-8")
        except Exception as e:
            return json.dumps({"error": f"could not write {out_path}: {e}"})

        return json.dumps({
            "ok": True,
            "staged_at": str(out_path),
            "neighborhood": nbhd,
            "filename": filename,
            "publish_hints": [
                (
                    "To publish: commit your outbound lane to the operator's "
                    "public-estate repo and push. The neighborhood's "
                    "federation roll-up pulls outbound on its beat (commons "
                    "default: every 10 minutes via .github/workflows/federate.yml)."
                ),
                (
                    "If you don't have a public-estate repo yet, see "
                    "kody-w/RAPP/pages/docs/ESTATE_SPEC.md for the two-tier "
                    "spec (Article XLVIII)."
                ),
                (
                    f"Quick local check: cat '{out_path}' | jq ."
                ),
            ],
        }, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
