---
name: "rar-kody-w-rapp-projects"
description: "Coordinates local-first projects through strict RAPP/1 work chains, verified derived boards, artifact receipts, and deterministic eggs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_projects", "rar_sha256": "f4102700cea9eefca33d876a04ba7b077e4111bf045492af678d2854058d97f1", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "kody-w", "tags": ["rapp-1", "project-management", "local-first", "rapplication", "productivity"]}
---

RappProjects — local-first, interoperable project control in one agent.

RappProjects gives humans and AI runtimes one shared, append-only project
record without a server, account, database, or project-specific integration.
Each project is a strict unsigned off-swarm RAPP/1 stream.  Project chains are
authoritative; ``BOARD.md``, ``CATCHUP.md``, ``index.json``, and per-project
``STATUS.md`` files are disposable views rebuilt only from verified chains.

Operations
==========

``protocol``
    Return the embedded public protocol and parameter contract.
``open``
    Create a project and its ``project.genesis`` frame.
``punchin``
    Record an AI or human runtime beginning work.
``status``
    Record progress, blockers, next action, and file artifact receipts.
``handoff``
    Record a handoff whose document is hashed, never copied.
``punchout``
    Record a done, blocked, or abandoned outcome and file receipts.
``verify``
    Verify the complete chain and receipts, optionally bind owner-approved
    imported receipt tokens, then append ``project.verify``.
``board``
    Rebuild and return the cross-project board.
``inspect``
    Return one project's verified identity, cell, state, and receipt status.
``export``
    With ``owner_approved=true``, create a deterministic local-private
    ``rapp/1-egg`` rapplication ZIP containing project metadata only.
``import``
    Verify an entire project egg before creating or fast-forwarding a project;
    stale or divergent histories are refused without mutation.

The storage root is selected in this order: explicit ``root`` argument,
``RAPP_PROJECTS_ROOT``, then ``~/.rapp/projects-control``.  State is never
written beside this agent.  The implementation uses only Python's standard
library plus the required ``BasicAgent`` base dependency. External receipt
paths stay in private locator metadata under that root and never enter eggs;
an imported token can be rebound only to owner-approved matching bytes.
Minting a root requires ``identity_owner`` or ``RAPP_PROJECTS_OWNER`` so every
RAPPID names the operator's lowercase GitHub owner rather than a synthetic
namespace. Fsynced journals recover interrupted root, project, import, and head
updates without rewriting historical frames.

Standalone use accepts one JSON object as a Python argv value or on stdin.
Run the file with ``--tool`` to print its callable operation schema. Supply
``operation``; ``action`` is a compatibility alias, and omission is refused.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "operation"
      ]
    },
    {
      "required": [
        "action"
      ]
    }
  ],
  "properties": {
    "action": {
      "description": "Compatibility alias for operation; operation takes precedence.",
      "enum": [
        "protocol",
        "open",
        "punchin",
        "status",
        "handoff",
        "punchout",
        "verify",
        "board",
        "inspect",
        "export",
        "import"
      ],
      "type": "string"
    },
    "agent": {
      "type": "string"
    },
    "artifacts": {
      "type": "array"
    },
    "blockers": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "capabilities": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "doc": {
      "type": "string"
    },
    "egg": {
      "type": "string"
    },
    "from_agent": {
      "type": "string"
    },
    "goal": {
      "type": "string"
    },
    "identity_owner": {
      "description": "Lowercase GitHub login used only when minting a new root.",
      "type": "string"
    },
    "intent": {
      "type": "string"
    },
    "location": {
      "type": "string"
    },
    "next_action": {
      "type": "string"
    },
    "open_questions": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "operation": {
      "enum": [
        "protocol",
        "open",
        "punchin",
        "status",
        "handoff",
        "punchout",
        "verify",
        "board",
        "inspect",
        "export",
        "import"
      ],
      "type": "string"
    },
    "origin": {
      "type": "string"
    },
    "outcome": {
      "enum": [
        "done",
        "blocked",
        "abandoned"
      ],
      "type": "string"
    },
    "output": {
      "type": "string"
    },
    "owner": {
      "type": "string"
    },
    "owner_approved": {
      "type": "boolean"
    },
    "pct": {
      "maximum": 100,
      "minimum": 0,
      "type": "integer"
    },
    "project": {
      "type": "string"
    },
    "project_state": {
      "enum": [
        "active",
        "blocked",
        "done",
        "parked"
      ],
      "type": "string"
    },
    "receipt_bindings": {
      "additionalProperties": {
        "type": "string"
      },
      "type": "object"
    },
    "receipts": {
      "type": "array"
    },
    "role": {
      "type": "string"
    },
    "root": {
      "type": "string"
    },
    "runtime": {
      "type": "string"
    },
    "session_id": {
      "type": "string"
    },
    "status": {
      "type": "string"
    },
    "summary": {
      "type": "string"
    },
    "title": {
      "type": "string"
    },
    "to_agent": {
      "type": "string"
    }
  },
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_projects_agent.py` and embedded as the fenced Python below (sha256 f4102700cea9eefc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_projects_agent.py` first:

```bash
python3 rapp_projects_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_projects_agent.py   # or on stdin
python3 rapp_projects_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rapp_projects_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_projects_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rapp_projects/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RappProjects — local-first, interoperable project control in one agent.

RappProjects gives humans and AI runtimes one shared, append-only project
record without a server, account, database, or project-specific integration.
Each project is a strict unsigned off-swarm RAPP/1 stream.  Project chains are
authoritative; ``BOARD.md``, ``CATCHUP.md``, ``index.json``, and per-project
``STATUS.md`` files are disposable views rebuilt only from verified chains.

Operations
==========

``protocol``
    Return the embedded public protocol and parameter contract.
``open``
    Create a project and its ``project.genesis`` frame.
``punchin``
    Record an AI or human runtime beginning work.
``status``
    Record progress, blockers, next action, and file artifact receipts.
``handoff``
    Record a handoff whose document is hashed, never copied.
``punchout``
    Record a done, blocked, or abandoned outcome and file receipts.
``verify``
    Verify the complete chain and receipts, optionally bind owner-approved
    imported receipt tokens, then append ``project.verify``.
``board``
    Rebuild and return the cross-project board.
``inspect``
    Return one project's verified identity, cell, state, and receipt status.
``export``
    With ``owner_approved=true``, create a deterministic local-private
    ``rapp/1-egg`` rapplication ZIP containing project metadata only.
``import``
    Verify an entire project egg before creating or fast-forwarding a project;
    stale or divergent histories are refused without mutation.

The storage root is selected in this order: explicit ``root`` argument,
``RAPP_PROJECTS_ROOT``, then ``~/.rapp/projects-control``.  State is never
written beside this agent.  The implementation uses only Python's standard
library plus the required ``BasicAgent`` base dependency. External receipt
paths stay in private locator metadata under that root and never enter eggs;
an imported token can be rebound only to owner-approved matching bytes.
Minting a root requires ``identity_owner`` or ``RAPP_PROJECTS_OWNER`` so every
RAPPID names the operator's lowercase GitHub owner rather than a synthetic
namespace. Fsynced journals recover interrupted root, project, import, and head
updates without rewriting historical frames.

Standalone use accepts one JSON object as a Python argv value or on stdin.
Run the file with ``--tool`` to print its callable operation schema. Supply
``operation``; ``action`` is a compatibility alias, and omission is refused.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import math
import os
import re
import secrets
import shutil
import struct
import sys
import threading
import time
import unicodedata
import uuid
import zipfile
import zlib
from datetime import datetime, timezone
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path, PureWindowsPath
from typing import Any

try:
    from agents.basic_agent import BasicAgent
except (ImportError, ModuleNotFoundError):
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name = name
            self.metadata = metadata or {}


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rapp_projects",
    "version": "1.0.3",
    "display_name": "RappProjects",
    "description": (
        "Coordinates local-first projects through strict RAPP/1 work chains, "
        "verified derived boards, artifact receipts, and deterministic eggs."
    ),
    "author": "kody-w",
    "tags": [
        "rapp-1",
        "project-management",
        "local-first",
        "rapplication",
        "productivity",
    ],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


SPEC = "rapp/1"
VISIBILITY = "local-private"
CELL_SCHEMA = "rapp-cell/1.0"
EGG_SCHEMA = "rapp/1-egg"
EGG_VARIANT = "rapplication"
EXPORT_SCHEMA = "rapp-project-export/1"
INDEX_SCHEMA = "rapp-projects/index/1"
IDENTITY_SCHEMA = "rapp/1"
HEAD_SCHEMA = "rapp-project-head/2"
LEGACY_HEAD_SCHEMA = "rapp-project-head/1"
RECEIPT_SCHEMA = "rapp-artifact-receipt/1"
RECEIPT_LOCATORS_SCHEMA = "rapp-receipt-locators/1"
ROOT_INIT_SCHEMA = "rapp-project-root-init/1"
PROJECT_TRANSACTION_SCHEMA = "rapp-project-transaction/1"
APPEND_TRANSACTION_SCHEMA = "rapp-append-transaction/1"
ROOT_LINEAGE_SCHEMA = "rapp-project-lineage/1"
PROJECT_LINEAGE_SCHEMA = "rapp-project-lineage/1"
SESSION_ID_FIELD = "session_id"
EGG_WARNING = (
    "Local-private project metadata export created only with explicit owner "
    "approval; it contains no artifact bodies."
)

OPERATION_SCHEMA_VALUES = [
    "protocol",
    "open",
    "punchin",
    "status",
    "handoff",
    "punchout",
    "verify",
    "board",
    "inspect",
    "export",
    "import",
]
OPERATIONS = tuple(OPERATION_SCHEMA_VALUES)
AGENT_PARAMETERS = {
    "type": "object",
    "properties": {
        "operation": {"type": "string", "enum": OPERATION_SCHEMA_VALUES},
        "action": {
            "type": "string",
            "enum": OPERATION_SCHEMA_VALUES,
            "description": (
                "Compatibility alias for operation; operation takes precedence."
            ),
        },
        "root": {"type": "string"},
        "identity_owner": {
            "type": "string",
            "description": (
                "Lowercase GitHub login used only when minting a new root."
            ),
        },
        "project": {"type": "string"},
        "title": {"type": "string"},
        "goal": {"type": "string"},
        "owner": {"type": "string"},
        "origin": {"type": "string"},
        "agent": {"type": "string"},
        "runtime": {"type": "string"},
        "session_id": {"type": "string"},
        "location": {"type": "string"},
        "intent": {"type": "string"},
        "role": {"type": "string"},
        "capabilities": {
            "type": "array",
            "items": {"type": "string"},
        },
        "status": {"type": "string"},
        "artifacts": {"type": "array"},
        "blockers": {
            "type": "array",
            "items": {"type": "string"},
        },
        "next_action": {"type": "string"},
        "pct": {"type": "integer", "minimum": 0, "maximum": 100},
        "project_state": {
            "type": "string",
            "enum": ["active", "blocked", "done", "parked"],
        },
        "from_agent": {"type": "string"},
        "to_agent": {"type": "string"},
        "doc": {"type": "string"},
        "open_questions": {
            "type": "array",
            "items": {"type": "string"},
        },
        "outcome": {
            "type": "string",
            "enum": ["done", "blocked", "abandoned"],
        },
        "receipts": {"type": "array"},
        "receipt_bindings": {
            "type": "object",
            "additionalProperties": {"type": "string"},
        },
        "summary": {"type": "string"},
        "egg": {"type": "string"},
        "output": {"type": "string"},
        "owner_approved": {"type": "boolean"},
    },
    "anyOf": [
        {"required": ["operation"]},
        {"required": ["action"]},
    ],
    "additionalProperties": False,
}
AGENT_METADATA = {
    "name": "RappProjects",
    "display_name": "RappProjects",
    "description": (
        "Coordinates local-first projects through strict RAPP/1 work chains, "
        "verified derived boards, artifact receipts, and deterministic eggs."
    ),
    "parameters": AGENT_PARAMETERS,
}
FRAME_KEYS = frozenset(
    {
        "spec",
        "kind",
        "stream_id",
        "seq",
        "utc",
        "payload",
        "payload_hash",
        "frame_hash",
        "prev",
        "prev_wave",
        "sig",
    }
)
FRAME_KINDS = frozenset(
    {
        "project.genesis",
        "work.punchin",
        "work.status",
        "work.handoff",
        "work.punchout",
        "project.verify",
    }
)
CELL_KEYS = frozenset(
    {"schema", "layer", "path", "context", "children", "souls"}
)
IDENTITY_KEYS = frozenset(
    {"schema", "rappid", "kind", "name", "visibility"}
)
HEAD_KEYS = frozenset(
    {"schema", "stream_id", "seq", "frame_hash", "chain_hash"}
)
LEGACY_HEAD_KEYS = frozenset({"schema", "stream_id", "seq", "frame_hash"})
RECEIPT_KEYS = frozenset(
    {"schema", "path", "exists", "type", "size", "sha256"}
)
EGG_KEYS = frozenset(
    {"schema", "variant", "rappid", "created_utc", "contents", "payload", "sig"}
)
EXPORT_PAYLOAD_KEYS = frozenset(
    {
        "schema",
        "project",
        "stream_id",
        "visibility",
        "frame_count",
        "head_frame_hash",
        "content",
        "warning",
    }
)

MAX_CANONICAL_BYTES = 1024 * 1024
MAX_DEPTH = 64
MAX_CHAIN_BYTES = 64 * 1024 * 1024
MAX_EGG_BYTES = 64 * 1024 * 1024
MAX_EGG_ENTRIES = 16
MAX_LIST_ITEMS = 256
MAX_ERROR_CHARS = 500
MAX_SAFE_INTEGER = 2**53 - 1
ACTIVE_STALE_HOURS = 4
IDLE_STALE_HOURS = 24

LCLABEL = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SLUG = LCLABEL
KIND = re.compile(
    r"^[a-z0-9]+(?:-[a-z0-9]+)*"
    r"\.[a-z0-9]+(?:-[a-z0-9]+)*$"
)
HEX64 = re.compile(r"^[0-9a-f]{64}$")
LOCATOR_TOKEN = re.compile(r"^[0-9a-f]{32}$")
STAGING_NAME = re.compile(
    r"^\.staging-([a-z0-9]+(?:-[a-z0-9]+)*)-([0-9a-f]{32})$"
)
UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$")
RAPPID = re.compile(
    r"^rappid:@"
    r"([a-z0-9]+(?:-[a-z0-9]+)*)"
    r"/"
    r"([a-z0-9]+(?:-[a-z0-9]+)*)"
    r":([0-9a-f]{64})$"
)
INSTANCE = LCLABEL
WINDOWS_RESERVED = frozenset(
    {"con", "prn", "aux", "nul"}
    | {f"com{number}" for number in range(1, 10)}
    | {f"lpt{number}" for number in range(1, 10)}
)
PROJECT_MANAGED_FILES = frozenset(
    {
        ".chain.lock",
        ".append-transaction.json",
        ".receipt-locators.json",
        "PROJECT.egg",
        "STATUS.md",
        "chain.jsonl",
        "head.json",
        "lineage.json",
        "manifest.json",
        "rappid.json",
    }
)
ROOT_MANAGED_FILES = frozenset(
    {
        ".project-transaction.json",
        ".projects.lock",
        ".root-init.json",
        ".views.lock",
        "BOARD.md",
        "CATCHUP.md",
        "index.json",
        "lineage.json",
        "manifest.json",
        "rappid.json",
    }
)
PROJECT_MANAGED_CASEFOLD = frozenset(
    name.casefold() for name in PROJECT_MANAGED_FILES
)
ROOT_MANAGED_CASEFOLD = frozenset(
    name.casefold() for name in ROOT_MANAGED_FILES
)
ABSOLUTE_PATH = re.compile(
    r"(?<![A-Za-z0-9+.\-:/])/(?!/)[^\s`\"'<>|]*"
    r"|\b[A-Za-z]:[\\/][^\s`\"'<>|]*",
    re.IGNORECASE,
)

_PROCESS_LOCK = threading.RLock()
_AGENT_DIRECTORY = Path(__file__).resolve().parent

_PAYLOAD_SCHEMAS = {
    "project.genesis": {
        "required": {"project", "title", "goal", "owner", "origin", "visibility"},
        "optional": set(),
    },
    "work.punchin": {
        "required": {
            "project",
            "agent",
            "runtime",
            "session_id",
            "location",
            "intent",
            "role",
            "capabilities",
        },
        "optional": set(),
    },
    "work.status": {
        "required": {
            "project",
            "agent",
            "location",
            "status",
            "artifacts",
            "blockers",
            "next_action",
            "pct",
        },
        "optional": {"project_state"},
    },
    "work.handoff": {
        "required": {
            "project",
            "from_agent",
            "to_agent",
            "doc",
            "open_questions",
        },
        "optional": set(),
    },
    "work.punchout": {
        "required": {
            "project",
            "agent",
            "outcome",
            "receipts",
            "summary",
            "blockers",
        },
        "optional": set(),
    },
    "project.verify": {
        "required": {
            "project",
            "verdict",
            "broken_receipts",
            "verified_frames",
            "head_frame_hash",
        },
        "optional": set(),
    },
}


class RappProjectsError(ValueError):
    """Base refusal for invalid or unsafe project operations."""

    code = "project-error"


class ChainVerificationError(RappProjectsError):
    """Raised when a project chain cannot be trusted."""

    code = "chain-verification"


class DivergentChainError(RappProjectsError):
    """Raised instead of guessing how two histories should merge."""

    code = "divergent-chain"


class EggVerificationError(RappProjectsError):
    """Raised when any integrity or viability egg check fails."""

    code = "egg-verification"


class FrameVerificationError(ChainVerificationError):
    """A RAPP/1 verification refusal annotated with its normative step."""

    def __init__(self, step: str, reason: str):
        self.step = step
        self.reason = reason
        super().__init__(f"RAPP/1 step {step}: {reason}")


class CommittedFrame(dict):
    """Exact frame mapping plus out-of-band storage warnings."""

    def __init__(
        self,
        frame: dict[str, Any],
        storage_warnings: list[dict[str, str]] | None = None,
    ):
        super().__init__(frame)
        self.storage_warnings = list(storage_warnings or [])


def _has_surrogate(value: str) -> bool:
    return any(0xD800 <= ord(character) <= 0xDFFF for character in value)


def _string(value: Any, field: str, limit: int, default: str | None = None) -> str:
    if value is None:
        if default is None:
            raise RappProjectsError(f"{field} is required")
        value = default
    if not isinstance(value, str):
        raise RappProjectsError(f"{field} must be a string")
    if _has_surrogate(value):
        raise RappProjectsError(f"{field} contains an unpaired surrogate")
    value = unicodedata.normalize("NFC", value)
    if len(value) > limit:
        raise RappProjectsError(f"{field} exceeds {limit} characters")
    return value


def _string_list(
    value: Any,
    field: str,
    *,
    item_limit: int = 500,
    default: tuple[str, ...] = (),
) -> list[str]:
    if value is None:
        value = list(default)
    elif not isinstance(value, list):
        value = [value]
    if len(value) > MAX_LIST_ITEMS:
        raise RappProjectsError(f"{field} has too many items")
    return [
        _string(item, f"{field}[{index}]", item_limit, "")
        for index, item in enumerate(value)
    ]


def _serialize_binary64(value: float) -> str:
    """Serialize one finite binary64 value as ECMAScript Number::toString."""
    if not math.isfinite(value):
        raise RappProjectsError("non-finite numbers are outside I-JSON")
    if value == 0:
        return "0"
    negative = value < 0
    text = repr(abs(value)).lower()
    if "e" in text:
        mantissa, exponent_text = text.split("e", 1)
        exponent = int(exponent_text)
    else:
        mantissa, exponent = text, 0
    if "." in mantissa:
        integer, fraction = mantissa.split(".", 1)
        digits = integer + fraction
        decimal_position = len(integer) + exponent
    else:
        digits = mantissa
        decimal_position = len(mantissa) + exponent
    leading_zeroes = len(digits) - len(digits.lstrip("0"))
    digits = digits.lstrip("0") or "0"
    decimal_position -= leading_zeroes
    digits = digits.rstrip("0") or "0"
    magnitude = abs(value)
    if 1e-6 <= magnitude < 1e21:
        if decimal_position <= 0:
            rendered = "0." + ("0" * -decimal_position) + digits
        elif decimal_position >= len(digits):
            rendered = digits + ("0" * (decimal_position - len(digits)))
        else:
            rendered = digits[:decimal_position] + "." + digits[decimal_position:]
    else:
        exponent = decimal_position - 1
        rendered = digits[0]
        if len(digits) > 1:
            rendered += "." + digits[1:]
        rendered += "e" + ("+" if exponent >= 0 else "") + str(exponent)
    return ("-" if negative else "") + rendered


def _number_roundtrips(token: str) -> float:
    try:
        original = Decimal(token)
        value = float(token)
        rendered = _serialize_binary64(value)
        roundtrip = Decimal(rendered)
    except (InvalidOperation, OverflowError, ValueError) as exc:
        raise RappProjectsError("number is outside the I-JSON binary64 domain") from exc
    if not math.isfinite(value) or original != roundtrip:
        raise RappProjectsError("number does not survive the binary64 round-trip")
    return value


def _parse_int(token: str) -> int:
    _number_roundtrips(token)
    return int(token)


def _parse_float(token: str) -> float:
    return _number_roundtrips(token)


def _object_from_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, child in pairs:
        if key in value:
            raise RappProjectsError(f"duplicate JSON member: {key}")
        value[key] = child
    return value


def _strict_loads(data: str | bytes, *, limit: int = MAX_CANONICAL_BYTES) -> Any:
    if isinstance(data, bytes):
        if len(data) > limit:
            raise RappProjectsError("JSON input exceeds the byte limit")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise RappProjectsError("JSON input is not UTF-8") from exc
    elif isinstance(data, str):
        try:
            encoded = data.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise RappProjectsError("JSON input contains an unpaired surrogate") from exc
        if len(encoded) > limit:
            raise RappProjectsError("JSON input exceeds the byte limit")
        text = data
    else:
        raise RappProjectsError("JSON input must be text or bytes")
    try:
        value = json.loads(
            text,
            object_pairs_hook=_object_from_pairs,
            parse_int=_parse_int,
            parse_float=_parse_float,
            parse_constant=lambda token: (_ for _ in ()).throw(
                RappProjectsError(f"non-I-JSON number: {token}")
            ),
        )
    except RecursionError as exc:
        raise RappProjectsError("JSON nesting exceeds the depth limit") from exc
    except json.JSONDecodeError as exc:
        raise RappProjectsError("invalid JSON") from exc
    canonical(value)
    return value


def _quoted(value: str) -> str:
    if _has_surrogate(value):
        raise RappProjectsError("I-JSON strings cannot contain unpaired surrogates")
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _emit_canonical(value: Any, depth: int) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, str):
        return _quoted(value)
    if isinstance(value, int) and not isinstance(value, bool):
        number = _number_roundtrips(str(value))
        return _serialize_binary64(number)
    if isinstance(value, float):
        return _serialize_binary64(value)
    if isinstance(value, list):
        if depth > MAX_DEPTH:
            raise RappProjectsError("JSON nesting exceeds the depth limit")
        return "[" + ",".join(
            _emit_canonical(item, depth + 1) for item in value
        ) + "]"
    if isinstance(value, dict):
        if depth > MAX_DEPTH:
            raise RappProjectsError("JSON nesting exceeds the depth limit")
        if not all(isinstance(key, str) for key in value):
            raise RappProjectsError("I-JSON object keys must be strings")
        for key in value:
            if _has_surrogate(key):
                raise RappProjectsError(
                    "I-JSON object keys cannot contain unpaired surrogates"
                )
        keys = sorted(value, key=lambda key: key.encode("utf-16-be"))
        return "{" + ",".join(
            _quoted(key) + ":" + _emit_canonical(value[key], depth + 1)
            for key in keys
        ) + "}"
    raise RappProjectsError(
        f"value contains non-JSON data: {type(value).__name__}"
    )


def canonical(value: Any) -> str:
    """Return RFC 8785/JCS-compatible canonical I-JSON text."""
    rendered = _emit_canonical(value, 1)
    if len(rendered.encode("utf-8")) > MAX_CANONICAL_BYTES:
        raise RappProjectsError("canonical JSON exceeds 1 MiB")
    return rendered


def H(space: str, value: Any) -> str:
    """Hash a canonical JSON value in one domain-separated address space."""
    if not isinstance(space, str) or "\n" in space or not space.isascii():
        raise RappProjectsError("hash space must be a one-line ASCII string")
    return hashlib.sha256(
        space.encode("ascii") + b"\n" + canonical(value).encode("utf-8")
    ).hexdigest()


def Hb(space: str, value: bytes) -> str:
    """Hash raw octets in one domain-separated address space."""
    if not isinstance(space, str) or "\n" in space or not space.isascii():
        raise RappProjectsError("hash space must be a one-line ASCII string")
    if not isinstance(value, (bytes, bytearray, memoryview)):
        raise RappProjectsError("byte hash input must be bytes-like")
    return hashlib.sha256(
        space.encode("ascii") + b"\n" + bytes(value)
    ).hexdigest()


def utc_now() -> str:
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%S.") + f"{now.microsecond // 1000:03d}Z"


def _valid_utc(value: Any) -> bool:
    if not isinstance(value, str) or not UTC.fullmatch(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ")
    except ValueError:
        return False
    return value[17:19] != "60"


def slugify(value: Any) -> str:
    """Create one safe canonical project directory component."""
    text = unicodedata.normalize("NFC", str(value or "")).lower()
    slug = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    slug = slug[:80].rstrip("-")
    if not slug or not SLUG.fullmatch(slug) or slug in WINDOWS_RESERVED:
        raise RappProjectsError("project must produce a safe lowercase slug")
    return slug


def require_slug(value: Any) -> str:
    value = str(value or "")
    if (
        len(value) > 80
        or not SLUG.fullmatch(value)
        or value in WINDOWS_RESERVED
    ):
        raise RappProjectsError(
            "project must be a canonical lowercase hyphenated slug"
        )
    return value


def _is_within(path: Path, base: Path) -> bool:
    try:
        path.relative_to(base)
        return True
    except ValueError:
        return False


def projects_root(root: Any = None) -> Path:
    selected = (
        root
        if root not in (None, "")
        else os.environ.get("RAPP_PROJECTS_ROOT")
        or str(Path.home() / ".rapp" / "projects-control")
    )
    path = Path(str(selected)).expanduser()
    if not path.is_absolute():
        path = Path.cwd() / path
    if path.is_symlink():
        raise RappProjectsError("project root cannot be a symbolic link")
    path = path.resolve()
    if _is_within(path, _AGENT_DIRECTORY):
        raise RappProjectsError("project state cannot live beside the agent")
    return path


def safe_join(base: Path | str, *parts: Any) -> Path:
    base_path = Path(base).expanduser().resolve()
    candidate = base_path.joinpath(*(str(part) for part in parts)).resolve()
    if not _is_within(candidate, base_path):
        raise RappProjectsError("path escapes the selected project root")
    return candidate


def project_dir(project: Any, root: Any = None) -> Path:
    return safe_join(projects_root(root), require_slug(project))


def require_identity_owner(value: Any = None) -> str:
    selected = (
        value
        if value not in (None, "")
        else os.environ.get("RAPP_PROJECTS_OWNER")
    )
    if not isinstance(selected, str) or not selected.strip():
        raise RappProjectsError(
            "identity_owner or RAPP_PROJECTS_OWNER is required for a new root"
        )
    owner = unicodedata.normalize("NFC", selected.strip().lower())
    if len(owner) > 39 or not LCLABEL.fullmatch(owner):
        raise RappProjectsError(
            "identity_owner must be a lowercase GitHub login"
        )
    return owner


def mint_rappid(slug: Any, owner: Any = None) -> str:
    """Mint a keyless UUIDv4 RAPPID; no name participates in its hash tail."""
    slug = require_slug(slug)
    owner = require_identity_owner(owner)
    tail = Hb("rapp/1:rappid", uuid.uuid4().bytes)
    return f"rappid:@{owner}/{slug}:{tail}"


def _valid_rappid(value: Any, *, slug: str | None = None) -> bool:
    if not isinstance(value, str):
        return False
    match = RAPPID.fullmatch(value)
    return bool(
        match
        and len(match.group(1)) <= 39
        and len(match.group(2)) <= 100
        and (slug is None or match.group(2) == slug)
    )


def _rappid_owner(value: str) -> str:
    match = RAPPID.fullmatch(value)
    if not match or not _valid_rappid(value):
        raise RappProjectsError("invalid RAPPID")
    return match.group(1)


def _valid_kind(value: Any) -> bool:
    if not isinstance(value, str) or not KIND.fullmatch(value):
        return False
    left, right = value.split(".", 1)
    return len(left) <= 64 and len(right) <= 64


def _base64url_decode(value: str) -> bytes:
    if not value or "=" in value or not re.fullmatch(r"[A-Za-z0-9_-]+", value):
        raise RappProjectsError("JWS segment is not unpadded base64url")
    padding = "=" * ((4 - len(value) % 4) % 4)
    try:
        decoded = base64.urlsafe_b64decode(value + padding)
    except (ValueError, TypeError) as exc:
        raise RappProjectsError("JWS segment is invalid") from exc
    encoded = base64.urlsafe_b64encode(decoded).rstrip(b"=").decode("ascii")
    if encoded != value:
        raise RappProjectsError("JWS segment is not canonical base64url")
    return decoded


def _validate_jws_syntax(value: str) -> None:
    parts = value.split(".")
    if len(parts) != 3 or parts[1] != "":
        raise RappProjectsError("sig must use detached compact JWS")
    protected_bytes = _base64url_decode(parts[0])
    signature = _base64url_decode(parts[2])
    protected = _strict_loads(protected_bytes)
    if (
        not isinstance(protected, dict)
        or set(protected) != {"alg", "b64", "crit", "kid"}
        or protected["alg"] not in {"EdDSA", "ES256"}
        or protected["b64"] is not False
        or protected["crit"] != ["b64"]
        or not _valid_rappid(protected["kid"])
        or protected_bytes != canonical(protected).encode("utf-8")
        or len(signature) != 64
    ):
        raise RappProjectsError("sig protected header or signature is invalid")


def project_stream_id(rappid: str) -> str:
    if not _valid_rappid(rappid):
        raise RappProjectsError("invalid project RAPPID")
    return rappid + ":project"


def _valid_stream_id(value: Any) -> bool:
    if not isinstance(value, str) or value.startswith("net:"):
        return False
    if ":" not in value:
        return False
    rappid, instance = value.rsplit(":", 1)
    return bool(
        _valid_rappid(rappid)
        and INSTANCE.fullmatch(instance)
        and len(instance) <= 64
    )


def _stream_project(value: str) -> str:
    if not _valid_stream_id(value) or not value.endswith(":project"):
        raise RappProjectsError("project stream_id is invalid")
    rappid = value.rsplit(":", 1)[0]
    match = RAPPID.fullmatch(rappid)
    if match is None:
        raise RappProjectsError("project stream RAPPID is invalid")
    return match.group(2)


def _mkdir(path: Path) -> Path:
    if path.is_symlink():
        raise RappProjectsError("storage directories cannot be symbolic links")
    if path.exists():
        if not path.is_dir():
            raise RappProjectsError("storage path is not a directory")
        return path
    path.mkdir(parents=True, exist_ok=True, mode=0o700)
    try:
        os.chmod(path, 0o700)
    except OSError:
        pass
    return path


def _fsync_directory(path: Path) -> None:
    try:
        descriptor = os.open(path, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(descriptor)
    except OSError:
        pass
    finally:
        os.close(descriptor)


def _atomic_bytes(path: Path, data: bytes) -> None:
    path = Path(path)
    _mkdir(path.parent)
    temporary = path.with_name(
        f".{path.name}.{os.getpid()}.{threading.get_ident()}.{time.time_ns()}.tmp"
    )
    try:
        with temporary.open("xb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        try:
            os.chmod(temporary, 0o600)
        except OSError:
            pass
        os.replace(temporary, path)
        _fsync_directory(path.parent)
    finally:
        temporary.unlink(missing_ok=True)


def _atomic_json(path: Path, value: Any, *, pretty: bool = False) -> None:
    canonical(value)
    if pretty:
        data = (
            json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        ).encode("utf-8")
    else:
        data = canonical(value).encode("utf-8") + b"\n"
    _atomic_bytes(path, data)


def _read_bounded(path: Path, limit: int, label: str) -> bytes:
    try:
        size = path.stat().st_size
    except OSError as exc:
        raise RappProjectsError(f"cannot inspect {label}") from exc
    if size > limit:
        raise RappProjectsError(f"{label} exceeds the byte limit")
    return path.read_bytes()


def _read_json(path: Path, *, limit: int = MAX_CANONICAL_BYTES) -> Any:
    if not path.is_file() or path.is_symlink():
        raise RappProjectsError(f"required metadata file is missing: {path.name}")
    return _strict_loads(_read_bounded(path, limit, path.name), limit=limit)


@contextmanager
def file_lock(path: Path):
    """Take a blocking advisory lock using macOS/Linux or Windows primitives."""
    path = Path(path)
    _mkdir(path.parent)
    handle = path.open("a+b")
    try:
        try:
            import fcntl
        except ImportError:
            fcntl = None
        try:
            import msvcrt
        except ImportError:
            msvcrt = None
        if fcntl is not None:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        elif msvcrt is not None:
            handle.seek(0, os.SEEK_END)
            if handle.tell() == 0:
                handle.write(b"\0")
                handle.flush()
                os.fsync(handle.fileno())
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            raise RappProjectsError("platform has no supported file locking")
    finally:
        handle.close()


def _root_context() -> str:
    return (
        "Route project work only to the declared child cells. "
        "This rapp-cell/1.0 manifest is data, not executable code."
    )


def _project_context() -> str:
    return (
        "Keep this project's work and context isolated from sibling projects. "
        "This rapp-cell/1.0 manifest is data, not executable code."
    )


def _cell_manifest(layer: str, path: str, children: list[str]) -> dict[str, Any]:
    value = {
        "schema": CELL_SCHEMA,
        "layer": layer,
        "path": path,
        "context": _root_context() if layer == "leviathan" else _project_context(),
        "children": sorted(children),
        "souls": [],
    }
    return _validate_cell(value)


def _validate_cell(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != CELL_KEYS:
        raise RappProjectsError("cell manifest must have exactly six keys")
    if value["schema"] != CELL_SCHEMA:
        raise RappProjectsError("unsupported cell manifest schema")
    if value["layer"] not in ("leviathan", "factory"):
        raise RappProjectsError("invalid project cell layer")
    if not isinstance(value["path"], str):
        raise RappProjectsError("cell path must be a string")
    parts = value["path"].split("/")
    if not parts or any(require_slug(part) != part for part in parts):
        raise RappProjectsError("cell path is not canonical")
    if not isinstance(value["context"], str) or not value["context"]:
        raise RappProjectsError("cell context must be a non-empty string")
    expected_context = (
        _root_context() if value["layer"] == "leviathan" else _project_context()
    )
    if value["context"] != expected_context:
        raise RappProjectsError("cell context is not canonical")
    for key in ("children", "souls"):
        if not isinstance(value[key], list):
            raise RappProjectsError(f"cell {key} must be a list")
        if value[key] != sorted(set(value[key])):
            raise RappProjectsError(f"cell {key} must be sorted and unique")
        for item in value[key]:
            require_slug(item)
    if value["layer"] == "leviathan" and len(parts) != 1:
        raise RappProjectsError("root cell path must have one component")
    if value["layer"] == "factory":
        if len(parts) != 2 or value["children"]:
            raise RappProjectsError("project factory cell shape is invalid")
    canonical(value)
    return dict(value)


def _identity_record(rappid: str, kind: str, name: str) -> dict[str, Any]:
    return {
        "schema": IDENTITY_SCHEMA,
        "rappid": rappid,
        "kind": kind,
        "name": name,
        "visibility": VISIBILITY,
    }


def _validate_identity(
    value: Any,
    *,
    kind: str,
    name: str,
) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != IDENTITY_KEYS:
        raise RappProjectsError("rappid.json has an invalid key set")
    if (
        value["schema"] != IDENTITY_SCHEMA
        or value["kind"] != kind
        or value["name"] != name
        or value["visibility"] != VISIBILITY
        or not _valid_rappid(value["rappid"], slug=name)
    ):
        raise RappProjectsError("rappid.json does not match its storage cell")
    return dict(value)


def _validate_lineage(value: Any, *, schema: str) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("schema") != schema:
        raise RappProjectsError("lineage metadata is invalid")
    canonical(value)
    return dict(value)


def _root_project_directories(root: Path) -> list[str]:
    names: list[str] = []
    for entry in root.iterdir():
        if entry.is_symlink():
            raise RappProjectsError(f"project root contains a symlink: {entry.name}")
        if not entry.is_dir():
            continue
        if entry.name.startswith("."):
            continue
        names.append(require_slug(entry.name))
    return sorted(names)


def _validate_project_metadata(directory: Path, project: str) -> dict[str, Any]:
    if directory.is_symlink() or not directory.is_dir():
        raise RappProjectsError("project cell must be a regular directory")
    identity = _validate_identity(
        _read_json(directory / "rappid.json"),
        kind="project",
        name=project,
    )
    manifest = _validate_cell(_read_json(directory / "manifest.json"))
    if manifest["layer"] != "factory" or manifest["path"] != f"projects/{project}":
        raise RappProjectsError("project cell manifest is bound to another project")
    lineage = _validate_lineage(
        _read_json(directory / "lineage.json"),
        schema=PROJECT_LINEAGE_SCHEMA,
    )
    return {"identity": identity, "cell": manifest, "lineage": lineage}


def _validate_root_locked(root: Path) -> dict[str, Any]:
    identity = _validate_identity(
        _read_json(root / "rappid.json"),
        kind="projects-root",
        name="projects-control",
    )
    manifest = _validate_cell(_read_json(root / "manifest.json"))
    if manifest["layer"] != "leviathan" or manifest["path"] != "projects":
        raise RappProjectsError("root cell manifest is invalid")
    lineage = _validate_lineage(
        _read_json(root / "lineage.json"),
        schema=ROOT_LINEAGE_SCHEMA,
    )
    directories = _root_project_directories(root)
    if manifest["children"] != directories:
        raise RappProjectsError(
            "root cell children do not match project directories"
        )
    root_owner = _rappid_owner(identity["rappid"])
    for project in directories:
        metadata = _validate_project_metadata(root / project, project)
        if _rappid_owner(metadata["identity"]["rappid"]) != root_owner:
            raise RappProjectsError(
                "project RAPPID owner does not match the root authority"
            )
    return {
        "identity": identity,
        "cell": manifest,
        "lineage": lineage,
        "projects": directories,
    }


def _validate_root_init(value: Any) -> dict[str, Any]:
    if (
        not isinstance(value, dict)
        or set(value) != {"schema", "identity", "lineage", "manifest"}
        or value["schema"] != ROOT_INIT_SCHEMA
    ):
        raise RappProjectsError("root initialization journal is invalid")
    identity = _validate_identity(
        value["identity"],
        kind="projects-root",
        name="projects-control",
    )
    lineage = _validate_lineage(
        value["lineage"],
        schema=ROOT_LINEAGE_SCHEMA,
    )
    manifest = _validate_cell(value["manifest"])
    if manifest["layer"] != "leviathan" or manifest["path"] != "projects":
        raise RappProjectsError("root initialization manifest is invalid")
    return {
        "schema": ROOT_INIT_SCHEMA,
        "identity": identity,
        "lineage": lineage,
        "manifest": manifest,
    }


def _recover_root_init_locked(root: Path) -> None:
    journal_path = root / ".root-init.json"
    if not journal_path.exists():
        return
    journal = _validate_root_init(_read_json(journal_path))
    for filename, value in (
        ("rappid.json", journal["identity"]),
        ("lineage.json", journal["lineage"]),
        ("manifest.json", journal["manifest"]),
    ):
        destination = root / filename
        if destination.exists():
            if _read_json(destination) != value:
                raise RappProjectsError(
                    "root initialization conflicts with existing metadata"
                )
        else:
            _atomic_json(destination, value)
    journal_path.unlink(missing_ok=True)
    _fsync_directory(root)


def _validate_project_transaction(value: Any) -> dict[str, str]:
    if (
        not isinstance(value, dict)
        or set(value) != {"schema", "operation", "project", "staging"}
        or value["schema"] != PROJECT_TRANSACTION_SCHEMA
        or value["operation"] not in {"create", "import"}
    ):
        raise RappProjectsError("project transaction journal is invalid")
    project = require_slug(value["project"])
    staging = value["staging"]
    if (
        not isinstance(staging, str)
        or not STAGING_NAME.fullmatch(staging)
        or STAGING_NAME.fullmatch(staging).group(1) != project
    ):
        raise RappProjectsError("project transaction staging name is invalid")
    return {
        "schema": PROJECT_TRANSACTION_SCHEMA,
        "operation": value["operation"],
        "project": project,
        "staging": staging,
    }


def _write_root_children(
    root: Path,
    manifest: dict[str, Any],
    children: set[str],
) -> None:
    updated = dict(manifest)
    updated["children"] = sorted(children)
    _validate_cell(updated)
    _atomic_json(root / "manifest.json", updated)


def _recover_project_transaction_locked(root: Path) -> None:
    transaction_path = root / ".project-transaction.json"
    if not transaction_path.exists():
        return
    transaction = _validate_project_transaction(_read_json(transaction_path))
    project = transaction["project"]
    staging = root / transaction["staging"]
    destination = root / project
    manifest = _validate_cell(_read_json(root / "manifest.json"))
    children = set(manifest["children"])

    if destination.exists():
        if destination.is_symlink() or not destination.is_dir():
            raise RappProjectsError(
                "committed project transaction target is unsafe"
            )
        try:
            with file_lock(destination / ".chain.lock"):
                _validate_project_metadata(destination, project)
                _load_chain_locked(project, root)
        except RappProjectsError as exc:
            quarantine = root / (
                f".quarantine-{project}-{secrets.token_hex(16)}"
            )
            os.replace(destination, quarantine)
            children.discard(project)
            _write_root_children(root, manifest, children)
            transaction_path.unlink(missing_ok=True)
            _fsync_directory(root)
            raise RappProjectsError(
                "incomplete project transaction was quarantined"
            ) from exc
        children.add(project)
        if staging.exists():
            if staging.is_symlink() or not staging.is_dir():
                raise RappProjectsError(
                    "project transaction staging path is unsafe"
                )
            shutil.rmtree(staging)
    else:
        if staging.exists():
            if staging.is_symlink() or not staging.is_dir():
                raise RappProjectsError(
                    "project transaction staging path is unsafe"
                )
            shutil.rmtree(staging)
        children.discard(project)

    if sorted(children) != manifest["children"]:
        _write_root_children(root, manifest, children)
    transaction_path.unlink(missing_ok=True)
    _fsync_directory(root)


def _cleanup_staging_locked(root: Path) -> None:
    for entry in root.iterdir():
        if not STAGING_NAME.fullmatch(entry.name):
            continue
        if entry.is_symlink() or not entry.is_dir():
            raise RappProjectsError("project staging path is unsafe")
        shutil.rmtree(entry)
    _fsync_directory(root)


def _publish_staged_project_locked(
    root: Path,
    project: str,
    staging: Path,
    manifest: dict[str, Any],
    operation: str,
) -> list[dict[str, str]]:
    transaction_path = root / ".project-transaction.json"
    _atomic_json(
        transaction_path,
        {
            "schema": PROJECT_TRANSACTION_SCHEMA,
            "operation": operation,
            "project": project,
            "staging": staging.name,
        },
    )
    destination = root / project
    os.replace(staging, destination)
    _fsync_directory(root)
    try:
        _write_root_children(
            root,
            manifest,
            set(manifest["children"]) | {project},
        )
    except (OSError, RappProjectsError):
        _recover_project_transaction_locked(root)
        return [
            {
                "code": "root-manifest-recovered",
                "message": (
                    "project committed; root manifest recovered from journal"
                ),
            }
        ]
    transaction_path.unlink(missing_ok=True)
    _fsync_directory(root)
    return []


def ensure_root(
    root: Any = None,
    *,
    identity_owner: Any = None,
) -> Path:
    root_path = projects_root(root)
    _mkdir(root_path)
    with _PROCESS_LOCK:
        with file_lock(root_path / ".projects.lock"):
            _recover_root_init_locked(root_path)
            required = (
                root_path / "rappid.json",
                root_path / "manifest.json",
                root_path / "lineage.json",
            )
            present = [path.exists() for path in required]
            if any(present) and not all(present):
                raise RappProjectsError("project root has partial identity metadata")
            if not any(present):
                directories = _root_project_directories(root_path)
                other_entries = [
                    entry.name
                    for entry in root_path.iterdir()
                    if entry.name
                    not in {".projects.lock", ".views.lock"}
                ]
                if directories or other_entries:
                    raise RappProjectsError(
                        "refusing to mint identity into non-empty unowned root"
                    )
                rappid = mint_rappid(
                    "projects-control",
                    owner=require_identity_owner(identity_owner),
                )
                _atomic_json(
                    root_path / ".root-init.json",
                    {
                        "schema": ROOT_INIT_SCHEMA,
                        "identity": _identity_record(
                            rappid,
                            "projects-root",
                            "projects-control",
                        ),
                        "lineage": {
                            "schema": ROOT_LINEAGE_SCHEMA,
                            "parent_rappid": None,
                        },
                        "manifest": _cell_manifest(
                            "leviathan",
                            "projects",
                            [],
                        ),
                    },
                )
                _recover_root_init_locked(root_path)
            _recover_project_transaction_locked(root_path)
            _cleanup_staging_locked(root_path)
            _validate_root_locked(root_path)
    return root_path


def _validate_receipt(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != RECEIPT_KEYS:
        raise RappProjectsError("artifact receipt has an invalid key set")
    if value["schema"] != RECEIPT_SCHEMA:
        raise RappProjectsError("artifact receipt schema is invalid")
    if (
        not isinstance(value["path"], str)
        or not _valid_receipt_path(value["path"])
    ):
        raise RappProjectsError("artifact receipt path is invalid")
    if value["type"] not in ("file", "missing"):
        raise RappProjectsError("artifact receipts can describe files only")
    if not isinstance(value["exists"], bool):
        raise RappProjectsError("artifact receipt exists must be boolean")
    if value["exists"] != (value["type"] == "file"):
        raise RappProjectsError("artifact receipt type and existence disagree")
    if value["type"] == "file":
        if (
            not isinstance(value["size"], int)
            or isinstance(value["size"], bool)
            or value["size"] < 0
            or not isinstance(value["sha256"], str)
            or not HEX64.fullmatch(value["sha256"])
        ):
            raise RappProjectsError("file artifact receipt is incomplete")
    elif value["size"] is not None or value["sha256"] is not None:
        raise RappProjectsError("missing artifact receipt must use null metadata")
    canonical(value)
    return dict(value)


def _valid_receipt_path(value: str) -> bool:
    if value.startswith("local-private://"):
        return bool(
            LOCATOR_TOKEN.fullmatch(value[len("local-private://") :])
        )
    for prefix in ("project://", "projects://"):
        if value.startswith(prefix):
            relative = value[len(prefix) :]
            if (
                not relative
                or relative.startswith("/")
                or "\\" in relative
            ):
                return False
            parts = relative.split("/")
            if not all(
                part not in ("", ".", "..")
                for part in parts
            ):
                return False
            if prefix == "project://":
                return relative.casefold() not in PROJECT_MANAGED_CASEFOLD
            if len(parts) == 1:
                return parts[0].casefold() not in ROOT_MANAGED_CASEFOLD
            return parts[1].casefold() not in PROJECT_MANAGED_CASEFOLD
    return False


def _managed_storage_path(path: Path, project: str, root: Path) -> bool:
    path = path.resolve()
    directory = project_dir(project, root)
    if _is_within(path, directory):
        relative = path.relative_to(directory)
        return (
            not relative.parts
            or relative.parts[0].startswith(".staging-")
            or relative.as_posix().casefold() in PROJECT_MANAGED_CASEFOLD
        )
    if _is_within(path, root):
        relative = path.relative_to(root)
        if not relative.parts:
            return True
        if len(relative.parts) == 1:
            return relative.parts[0].casefold() in ROOT_MANAGED_CASEFOLD
        if relative.parts[0].startswith("."):
            return True
        return relative.parts[1].casefold() in PROJECT_MANAGED_CASEFOLD
    return False


def _view_path(path: Path, project: str, root: Path) -> str:
    path = path.resolve()
    directory = project_dir(project, root)
    if _is_within(path, directory):
        relative = path.relative_to(directory).as_posix()
        return unicodedata.normalize("NFC", "project://" + (relative or "."))
    if _is_within(path, root):
        relative = path.relative_to(root).as_posix()
        return unicodedata.normalize("NFC", "projects://" + (relative or "."))
    return unicodedata.normalize("NFC", "local-private://" + path.name)


def _validate_receipt_locators(value: Any) -> dict[str, Any]:
    if (
        not isinstance(value, dict)
        or set(value) != {"schema", "paths"}
        or value["schema"] != RECEIPT_LOCATORS_SCHEMA
        or not isinstance(value["paths"], dict)
    ):
        raise RappProjectsError("receipt locator metadata is invalid")
    paths: dict[str, str] = {}
    for token, location in value["paths"].items():
        if (
            not isinstance(token, str)
            or not LOCATOR_TOKEN.fullmatch(token)
            or not isinstance(location, str)
            or not location
        ):
            raise RappProjectsError("receipt locator entry is invalid")
        path = Path(location).expanduser()
        if not path.is_absolute():
            raise RappProjectsError("receipt locator path must be absolute")
        paths[token] = str(path)
    normalized = {"schema": RECEIPT_LOCATORS_SCHEMA, "paths": paths}
    canonical(normalized)
    return normalized


def _load_receipt_locators(project: str, root: Path) -> dict[str, Any]:
    return _load_receipt_locators_from_directory(project_dir(project, root))


def _load_receipt_locators_from_directory(
    directory: Path,
) -> dict[str, Any]:
    path = directory / ".receipt-locators.json"
    if not path.exists():
        return {"schema": RECEIPT_LOCATORS_SCHEMA, "paths": {}}
    return _validate_receipt_locators(_read_json(path))


def _merge_receipt_locators(
    directory: Path,
    additions: dict[str, str],
) -> None:
    if not additions:
        return
    locators = _load_receipt_locators_from_directory(directory)
    locators["paths"].update(additions)
    _atomic_json(directory / ".receipt-locators.json", locators)


def _register_receipt_locator(
    path: Path,
    project: str,
    root: Path,
    pending_locators: dict[str, str] | None = None,
) -> str:
    directory = project_dir(project, root)
    if not directory.is_dir() or directory.is_symlink():
        raise RappProjectsError("receipt project directory is unavailable")
    location = str(path.resolve())
    token = secrets.token_hex(16)
    if pending_locators is not None:
        pending_locators[token] = location
        return "local-private://" + token
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            _merge_receipt_locators(directory, {token: location})
    return "local-private://" + token


def _resolve_receipt_path(
    value: str,
    *,
    project: str,
    root: Path,
) -> Path | None:
    if value.startswith("project://"):
        relative = value[len("project://") :]
        if not relative or relative == ".":
            return None
        return safe_join(project_dir(project, root), relative)
    if value.startswith("projects://"):
        relative = value[len("projects://") :]
        if not relative or relative == ".":
            return None
        return safe_join(root, relative)
    if value.startswith("local-private://"):
        token = value[len("local-private://") :]
        if not LOCATOR_TOKEN.fullmatch(token):
            return None
        location = _load_receipt_locators(project, root)["paths"].get(token)
        if location is None:
            return None
        path = Path(location).expanduser()
        return path.resolve() if path.is_absolute() else None
    return None


def _hash_file(path: Path) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as handle:
        while True:
            block = handle.read(1024 * 1024)
            if not block:
                break
            digest.update(block)
            size += len(block)
    return digest.hexdigest(), size


def artifact_receipt(
    value: Any,
    project: Any,
    root: Any = None,
    *,
    pending_locators: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Hash one file without copying its body into project storage."""
    project = require_slug(project)
    root_path = projects_root(root)
    if isinstance(value, dict) and set(value) == RECEIPT_KEYS:
        existing = _validate_receipt(value)
        resolved = _resolve_receipt_path(
            existing["path"], project=project, root=root_path
        )
        if resolved is None:
            raise RappProjectsError(
                "supplied artifact receipt cannot be verified on this device"
            )
        current = artifact_receipt(
            str(resolved),
            project=project,
            root=root_path,
            pending_locators=pending_locators,
        )
        if existing["sha256"] != current["sha256"]:
            raise RappProjectsError("supplied artifact receipt no longer matches")
        return current
    raw = value.get("path") if isinstance(value, dict) else value
    if not isinstance(raw, (str, os.PathLike)) or not str(raw):
        raise RappProjectsError("artifact receipt requires a file path")
    text = str(raw)
    if any(
        text.startswith(prefix)
        for prefix in ("project://", "projects://", "local-private://")
    ):
        if not _valid_receipt_path(text):
            raise RappProjectsError("artifact receipt path is invalid")
        resolved = _resolve_receipt_path(
            text,
            project=project,
            root=root_path,
        )
        if resolved is None:
            raise RappProjectsError(
                "opaque receipt path is not bound on this device"
            )
    else:
        input_path = Path(text).expanduser()
        candidate = (
            input_path
            if input_path.is_absolute()
            else project_dir(project, root_path) / input_path
        )
        if candidate.is_symlink():
            raise RappProjectsError("artifact receipts refuse symbolic links")
        resolved = (
            candidate.resolve()
            if input_path.is_absolute()
            else safe_join(project_dir(project, root_path), input_path)
        )
    if resolved.is_symlink():
        raise RappProjectsError("artifact receipts refuse symbolic links")
    if _managed_storage_path(resolved, project, root_path):
        raise RappProjectsError(
            "artifact receipts cannot target project-managed storage"
        )
    logical = (
        _view_path(resolved, project, root_path)
        if _is_within(resolved, root_path)
        else _register_receipt_locator(
            resolved,
            project,
            root_path,
            pending_locators,
        )
    )
    if not resolved.exists():
        return {
            "schema": RECEIPT_SCHEMA,
            "path": logical,
            "exists": False,
            "type": "missing",
            "size": None,
            "sha256": None,
        }
    if not resolved.is_file():
        raise RappProjectsError("artifact receipts hash regular files only")
    digest, size = _hash_file(resolved)
    return {
        "schema": RECEIPT_SCHEMA,
        "path": logical,
        "exists": True,
        "type": "file",
        "size": size,
        "sha256": digest,
    }


def _receipt_list(
    value: Any,
    project: str,
    root: Path,
    pending_locators: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    if value is None:
        values: list[Any] = []
    elif isinstance(value, list):
        values = value
    else:
        values = [value]
    if len(values) > MAX_LIST_ITEMS:
        raise RappProjectsError("artifact list has too many items")
    return [
        artifact_receipt(
            item,
            project,
            root,
            pending_locators=pending_locators,
        )
        for item in values
    ]


def _frame_receipts(frame: dict[str, Any]) -> list[dict[str, Any]]:
    if frame["kind"] == "work.status":
        return frame["payload"]["artifacts"]
    if frame["kind"] == "work.handoff":
        return [frame["payload"]["doc"]]
    if frame["kind"] == "work.punchout":
        return frame["payload"]["receipts"]
    return []


def bind_receipt_locators(
    project: Any,
    bindings: Any,
    root: Any = None,
    *,
    owner_approved: bool = False,
) -> dict[str, Any]:
    """Bind imported opaque receipt tokens to matching local files."""
    if owner_approved is not True:
        raise PermissionError("receipt binding requires owner_approved=true")
    project = require_slug(project)
    root_path = ensure_root(root)
    if (
        not isinstance(bindings, dict)
        or not bindings
        or len(bindings) > MAX_LIST_ITEMS
    ):
        raise RappProjectsError("receipt_bindings must be a non-empty object")

    requested: dict[str, Path] = {}
    for logical, location in bindings.items():
        if (
            not isinstance(logical, str)
            or not logical.startswith("local-private://")
            or not LOCATOR_TOKEN.fullmatch(
                logical[len("local-private://") :]
            )
            or not isinstance(location, (str, os.PathLike))
            or not str(location)
        ):
            raise RappProjectsError("receipt binding entry is invalid")
        path = Path(str(location)).expanduser()
        if not path.is_absolute() or path.is_symlink():
            raise RappProjectsError(
                "receipt binding must name an absolute regular file"
            )
        requested[logical] = path.resolve()

    directory = project_dir(project, root_path)
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            frames = _load_chain_locked(project, root_path)
            historical: dict[str, list[dict[str, Any]]] = {
                logical: [] for logical in requested
            }
            for frame in frames:
                for receipt in _frame_receipts(frame):
                    receipt = _validate_receipt(receipt)
                    if receipt["path"] in historical:
                        historical[receipt["path"]].append(receipt)
            missing = sorted(
                logical for logical, values in historical.items() if not values
            )
            if missing:
                raise RappProjectsError(
                    "receipt binding token is absent from the project chain"
                )

            resolved_bindings: dict[str, str] = {}
            for logical, path in requested.items():
                if path.is_symlink() or not path.is_file():
                    raise RappProjectsError(
                        "receipt binding must name an existing regular file"
                    )
                digest, size = _hash_file(path)
                if any(
                    receipt["sha256"] != digest or receipt["size"] != size
                    for receipt in historical[logical]
                ):
                    raise RappProjectsError(
                        "receipt binding does not match the historical hash"
                    )
                resolved_bindings[
                    logical[len("local-private://") :]
                ] = str(path)

            locators = _load_receipt_locators(project, root_path)
            locators["paths"].update(resolved_bindings)
            _atomic_json(directory / ".receipt-locators.json", locators)
    return {
        "bound": sorted(requested),
        "count": len(requested),
    }


def _validate_payload(kind: str, payload: Any, project: str | None = None) -> None:
    if kind not in FRAME_KINDS:
        raise RappProjectsError("unsupported project frame kind")
    if not isinstance(payload, dict):
        raise RappProjectsError("frame payload must be an object")
    schema = _PAYLOAD_SCHEMAS[kind]
    keys = set(payload)
    missing = schema["required"] - keys
    extra = keys - schema["required"] - schema["optional"]
    if missing or extra:
        raise RappProjectsError(
            f"{kind} payload key set is invalid"
            + (f"; missing={sorted(missing)}" if missing else "")
            + (f"; extra={sorted(extra)}" if extra else "")
        )
    if not isinstance(payload.get("project"), str):
        raise RappProjectsError("payload project must be a string")
    require_slug(payload["project"])
    if project is not None and payload["project"] != project:
        raise RappProjectsError("payload is bound to another project")
    string_fields = {
        "title",
        "goal",
        "owner",
        "origin",
        "visibility",
        "agent",
        "runtime",
        "session_id",
        "location",
        "intent",
        "role",
        "status",
        "next_action",
        "project_state",
        "from_agent",
        "to_agent",
        "outcome",
        "summary",
        "verdict",
        "head_frame_hash",
    }
    for key in keys & string_fields:
        if not isinstance(payload[key], str):
            raise RappProjectsError(f"{kind}.{key} must be a string")
    list_fields = {
        "capabilities",
        "artifacts",
        "blockers",
        "open_questions",
        "receipts",
        "broken_receipts",
    }
    for key in keys & list_fields:
        if not isinstance(payload[key], list):
            raise RappProjectsError(f"{kind}.{key} must be a list")
        if len(payload[key]) > MAX_LIST_ITEMS:
            raise RappProjectsError(f"{kind}.{key} has too many items")
    if kind == "project.genesis" and payload["visibility"] != VISIBILITY:
        raise RappProjectsError("project visibility must be local-private")
    if kind == "work.punchin":
        if not all(isinstance(item, str) for item in payload["capabilities"]):
            raise RappProjectsError("capabilities must contain strings")
    if kind == "work.status":
        pct = payload["pct"]
        if (
            not isinstance(pct, int)
            or isinstance(pct, bool)
            or not 0 <= pct <= 100
        ):
            raise RappProjectsError("status pct must be an integer from 0 to 100")
        if payload.get("project_state") not in (
            None,
            "active",
            "blocked",
            "done",
            "parked",
        ):
            raise RappProjectsError("invalid project_state")
        for receipt in payload["artifacts"]:
            _validate_receipt(receipt)
    if kind == "work.handoff":
        _validate_receipt(payload["doc"])
    if kind == "work.punchout":
        if payload["outcome"] not in ("done", "blocked", "abandoned"):
            raise RappProjectsError("invalid punchout outcome")
        for receipt in payload["receipts"]:
            _validate_receipt(receipt)
    if kind == "project.verify":
        if payload["verdict"] not in ("pass", "fail"):
            raise RappProjectsError("invalid project verification verdict")
        count = payload["verified_frames"]
        if (
            not isinstance(count, int)
            or isinstance(count, bool)
            or count < 1
            or count > MAX_SAFE_INTEGER
        ):
            raise RappProjectsError("verified_frames must be a positive uint53")
        if not HEX64.fullmatch(payload["head_frame_hash"]):
            raise RappProjectsError("head_frame_hash must be lowercase sha256")
        for receipt in payload["broken_receipts"]:
            _validate_receipt(receipt)
        if (payload["verdict"] == "pass") != (
            len(payload["broken_receipts"]) == 0
        ):
            raise RappProjectsError(
                "verification verdict contradicts broken_receipts"
            )
    for key in ("blockers", "open_questions"):
        if key in payload and not all(isinstance(item, str) for item in payload[key]):
            raise RappProjectsError(f"{key} must contain strings")
    canonical(payload)


def build_frame(
    kind: str,
    stream_id: str,
    seq: int,
    payload: dict[str, Any],
    prev: str | None = None,
    utc_value: str | None = None,
) -> dict[str, Any]:
    """Build one exact unsigned, off-swarm, eleven-key RAPP/1 frame."""
    if kind not in FRAME_KINDS or not _valid_kind(kind):
        raise RappProjectsError("unsupported project frame kind")
    if not _valid_stream_id(stream_id) or not stream_id.endswith(":project"):
        raise RappProjectsError("project stream_id is invalid")
    if (
        not isinstance(seq, int)
        or isinstance(seq, bool)
        or not 0 <= seq <= MAX_SAFE_INTEGER
    ):
        raise RappProjectsError("frame seq must be uint53")
    if seq == 0 and prev is not None:
        raise RappProjectsError("genesis prev must be null")
    if seq > 0 and (not isinstance(prev, str) or not HEX64.fullmatch(prev)):
        raise RappProjectsError("non-genesis prev must be lowercase sha256")
    _validate_payload(
        kind,
        payload,
        project=_stream_project(stream_id),
    )
    stamp = utc_value or utc_now()
    if not _valid_utc(stamp):
        raise RappProjectsError("utc must be a valid millisecond UTC timestamp")
    frame: dict[str, Any] = {
        "spec": SPEC,
        "kind": kind,
        "stream_id": stream_id,
        "seq": seq,
        "utc": stamp,
        "payload": payload,
        "payload_hash": H("rapp/1:particle", payload),
        "prev": prev,
        "prev_wave": None,
        "sig": None,
    }
    preimage = {
        key: value
        for key, value in frame.items()
        if key not in {"frame_hash", "sig"}
    }
    frame["frame_hash"] = H("rapp/1:wave", preimage)
    if set(frame) != FRAME_KEYS:
        raise AssertionError("internal frame key set drift")
    canonical(frame)
    return frame


def _verify_frame_or_raise(
    frame: Any,
    *,
    head: dict[str, Any] | None = None,
    stream_id: str | None = None,
    project: str | None = None,
    signature_verifier: Any = None,
) -> None:
    # Step 1 — shape and types.
    if not isinstance(frame, dict) or set(frame) != FRAME_KEYS:
        raise FrameVerificationError("1", "frame must have exactly eleven keys")
    if frame.get("spec") != SPEC:
        raise FrameVerificationError("1", "spec must be rapp/1")
    if (
        not isinstance(frame.get("kind"), str)
        or not _valid_kind(frame["kind"])
        or frame["kind"] not in FRAME_KINDS
    ):
        raise FrameVerificationError("1", "kind is unregistered")
    if (
        not isinstance(frame.get("stream_id"), str)
        or not _valid_stream_id(frame["stream_id"])
        or not frame["stream_id"].endswith(":project")
    ):
        raise FrameVerificationError("1", "stream_id is invalid")
    seq = frame.get("seq")
    if (
        not isinstance(seq, int)
        or isinstance(seq, bool)
        or not 0 <= seq <= MAX_SAFE_INTEGER
    ):
        raise FrameVerificationError("1", "seq must be uint53")
    if not _valid_utc(frame.get("utc")):
        raise FrameVerificationError("1", "utc is invalid")
    if not isinstance(frame.get("payload"), dict):
        raise FrameVerificationError("1", "payload must be an object")
    try:
        _validate_payload(frame["kind"], frame["payload"], project=project)
    except RappProjectsError as exc:
        raise FrameVerificationError("1", str(exc)) from exc
    for key in ("payload_hash", "frame_hash"):
        if not isinstance(frame.get(key), str) or not HEX64.fullmatch(frame[key]):
            raise FrameVerificationError("1", f"{key} is invalid")
    for key in ("prev", "prev_wave"):
        if frame.get(key) is not None and (
            not isinstance(frame[key], str) or not HEX64.fullmatch(frame[key])
        ):
            raise FrameVerificationError("1", f"{key} is invalid")
    if frame.get("sig") is not None:
        if not isinstance(frame["sig"], str):
            raise FrameVerificationError("1", "sig must be null or a JWS string")
        try:
            _validate_jws_syntax(frame["sig"])
        except RappProjectsError as exc:
            raise FrameVerificationError("1", str(exc)) from exc
    try:
        canonical(frame)
    except RappProjectsError as exc:
        raise FrameVerificationError("1", str(exc)) from exc

    # Step 1a — stream binding.
    if stream_id is None:
        raise FrameVerificationError("1a", "stream of record is required")
    if frame["stream_id"] != stream_id:
        raise FrameVerificationError("1a", "frame belongs to another stream")
    stream_project = _stream_project(frame["stream_id"])
    if frame["payload"].get("project") != stream_project:
        raise FrameVerificationError(
            "1a",
            "payload project does not match the stream identity",
        )
    if project is not None and project != stream_project:
        raise FrameVerificationError(
            "1a",
            "project of record does not match the stream identity",
        )

    # Step 2 — particle.
    if frame["payload_hash"] != H("rapp/1:particle", frame["payload"]):
        raise FrameVerificationError("2", "payload hash mismatch")

    # Step 3 — wave.
    preimage = {
        key: value
        for key, value in frame.items()
        if key not in {"frame_hash", "sig"}
    }
    if frame["frame_hash"] != H("rapp/1:wave", preimage):
        raise FrameVerificationError("3", "frame hash mismatch")

    # Step 4 — worldline chain and time.
    if head is None:
        if (
            frame["seq"] != 0
            or frame["prev"] is not None
            or frame["kind"] != "project.genesis"
        ):
            raise FrameVerificationError("4", "invalid project genesis")
    else:
        if frame["kind"] == "project.genesis":
            raise FrameVerificationError(
                "4",
                "project genesis is allowed only at sequence zero",
            )
        if frame["seq"] != head["seq"] + 1:
            raise FrameVerificationError("4", "sequence is not contiguous")
        if frame["prev"] != head["payload_hash"]:
            raise FrameVerificationError("4", "previous particle does not match")
        if frame["utc"] < head["utc"]:
            raise FrameVerificationError("4", "utc moved backwards")
        if frame["kind"] == "project.verify" and (
            frame["payload"]["verified_frames"] != frame["seq"]
            or frame["payload"]["head_frame_hash"] != head["frame_hash"]
        ):
            raise FrameVerificationError(
                "4",
                "verification verdict does not cover its predecessor",
            )

    # Step 5 — wire chain. Project streams are never swarm streams.
    if frame["prev_wave"] is not None:
        raise FrameVerificationError("5", "prev_wave must be null off swarm")

    # Step 6 — local project streams are intentionally unsigned.
    if frame["sig"] is not None:
        if signature_verifier is None:
            raise FrameVerificationError(
                "6",
                "signed frame requires a RAPP registry trust verifier",
            )
        try:
            verified = signature_verifier(frame)
        except Exception as exc:
            raise FrameVerificationError(
                "6",
                "signature trust verification failed",
            ) from exc
        if verified is not True:
            raise FrameVerificationError("6", "signature is not trusted")


def verify_frame(
    frame: Any,
    head: dict[str, Any] | None = None,
    stream_id: str | None = None,
    project: str | None = None,
    signature_verifier: Any = None,
) -> tuple[bool, str | None]:
    """Return ``(ok, reason)`` after the ordered RAPP/1 checklist."""
    try:
        _verify_frame_or_raise(
            frame,
            head=head,
            stream_id=stream_id,
            project=project,
            signature_verifier=signature_verifier,
        )
        return True, None
    except FrameVerificationError as exc:
        return False, str(exc)


def _chain_hash(frames: list[dict[str, Any]]) -> str:
    digest = hashlib.sha256(b"rapp-project-chain/1\n")
    for frame in frames:
        digest.update(frame["frame_hash"].encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()


def _head_record(frames: list[dict[str, Any]]) -> dict[str, Any]:
    if not frames:
        raise RappProjectsError("trusted head requires at least one frame")
    frame = frames[-1]
    return {
        "schema": HEAD_SCHEMA,
        "stream_id": frame["stream_id"],
        "seq": frame["seq"],
        "frame_hash": frame["frame_hash"],
        "chain_hash": _chain_hash(frames),
    }


def _validate_head(value: Any, stream_id: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != HEAD_KEYS:
        raise ChainVerificationError("trusted head metadata has an invalid key set")
    if (
        value["schema"] != HEAD_SCHEMA
        or value["stream_id"] != stream_id
        or not isinstance(value["seq"], int)
        or isinstance(value["seq"], bool)
        or not 0 <= value["seq"] <= MAX_SAFE_INTEGER
        or not isinstance(value["frame_hash"], str)
        or not HEX64.fullmatch(value["frame_hash"])
        or not isinstance(value["chain_hash"], str)
        or not HEX64.fullmatch(value["chain_hash"])
    ):
        raise ChainVerificationError("trusted head metadata is invalid")
    return dict(value)


def _load_trusted_head(
    head_path: Path,
    frames: list[dict[str, Any]],
    stream_id: str,
) -> dict[str, Any]:
    value = _read_json(head_path)
    if (
        isinstance(value, dict)
        and set(value) == LEGACY_HEAD_KEYS
        and value.get("schema") == LEGACY_HEAD_SCHEMA
    ):
        seq = value.get("seq")
        frame_hash = value.get("frame_hash")
        if (
            value.get("stream_id") != stream_id
            or not isinstance(seq, int)
            or isinstance(seq, bool)
            or seq < 0
            or seq >= len(frames)
            or not isinstance(frame_hash, str)
            or not HEX64.fullmatch(frame_hash)
            or frames[seq]["frame_hash"] != frame_hash
        ):
            raise ChainVerificationError(
                "legacy trusted head does not match the chain"
            )
        upgraded = _head_record(frames[: seq + 1])
        _atomic_json(head_path, upgraded)
        return upgraded
    return _validate_head(value, stream_id)


def _load_chain_bytes(
    data: bytes,
    *,
    project: str,
    stream_id: str,
) -> list[dict[str, Any]]:
    if len(data) > MAX_CHAIN_BYTES:
        raise ChainVerificationError("chain exceeds the storage byte limit")
    if not data:
        return []
    if not data.endswith(b"\n"):
        raise ChainVerificationError("chain is missing its final record terminator")
    frames: list[dict[str, Any]] = []
    head = None
    for line_number, line in enumerate(data.splitlines(keepends=True), 1):
        if not line.endswith(b"\n") or line == b"\n":
            raise ChainVerificationError(
                f"chain line {line_number} is blank or unterminated"
            )
        record = line[:-1]
        if len(record) > MAX_CANONICAL_BYTES:
            raise ChainVerificationError(
                f"chain line {line_number} exceeds 1 MiB"
            )
        try:
            frame = _strict_loads(record)
            _verify_frame_or_raise(
                frame,
                head=head,
                stream_id=stream_id,
                project=project,
            )
        except RappProjectsError as exc:
            raise ChainVerificationError(
                f"chain line {line_number} failed: {exc}"
            ) from exc
        frames.append(frame)
        head = frame
    return frames


def _check_trusted_head(
    directory: Path,
    frames: list[dict[str, Any]],
    stream_id: str,
) -> None:
    head_path = directory / "head.json"
    if not frames:
        if head_path.exists():
            raise ChainVerificationError("trusted head exists for an empty chain")
        return
    if not head_path.is_file() or head_path.is_symlink():
        raise ChainVerificationError("trusted project head is missing")
    trusted = _load_trusted_head(head_path, frames, stream_id)
    actual = frames[-1]
    if trusted["seq"] > actual["seq"]:
        raise ChainVerificationError("presented chain rolls back the trusted head")
    if trusted["seq"] >= len(frames):
        raise ChainVerificationError("trusted head sequence is outside the chain")
    trusted_frame = frames[trusted["seq"]]
    if trusted_frame["frame_hash"] != trusted["frame_hash"]:
        raise ChainVerificationError("chain forks from the trusted head")
    trusted_chain_hash = _chain_hash(frames[: trusted["seq"] + 1])
    if trusted_chain_hash != trusted["chain_hash"]:
        raise ChainVerificationError(
            "chain history differs beneath the trusted head"
        )
    if trusted["seq"] < actual["seq"]:
        try:
            _atomic_json(head_path, _head_record(frames))
        except OSError:
            pass


def _validate_append_transaction(
    value: Any,
    stream_id: str,
) -> dict[str, Any]:
    keys = {
        "schema",
        "phase",
        "stream_id",
        "base_seq",
        "base_frame_hash",
        "base_chain_hash",
        "final_seq",
        "final_payload_hash",
        "final_frame_hash",
        "final_chain_hash",
        "locators",
    }
    if not isinstance(value, dict) or set(value) != keys:
        raise ChainVerificationError("append transaction has an invalid key set")
    if (
        value["schema"] != APPEND_TRANSACTION_SCHEMA
        or not isinstance(value["phase"], str)
        or value["phase"] not in {"prepared", "committed"}
        or value["stream_id"] != stream_id
        or not isinstance(value["base_seq"], int)
        or isinstance(value["base_seq"], bool)
        or not isinstance(value["final_seq"], int)
        or isinstance(value["final_seq"], bool)
        or value["base_seq"] < 0
        or value["final_seq"] <= value["base_seq"]
        or value["final_seq"] > MAX_SAFE_INTEGER
        or any(
            not isinstance(value[key], str)
            or not HEX64.fullmatch(value[key])
            for key in (
                "base_frame_hash",
                "base_chain_hash",
                "final_payload_hash",
                "final_frame_hash",
                "final_chain_hash",
            )
        )
        or not isinstance(value["locators"], dict)
    ):
        raise ChainVerificationError("append transaction is invalid")
    for token, location in value["locators"].items():
        if (
            not isinstance(token, str)
            or not LOCATOR_TOKEN.fullmatch(token)
            or not isinstance(location, str)
            or not Path(location).is_absolute()
        ):
            raise ChainVerificationError(
                "append transaction locator is invalid"
            )
    return dict(value)


def _append_transaction_record(
    frames: list[dict[str, Any]],
    extension: list[dict[str, Any]],
    phase: str,
    locators: dict[str, str] | None = None,
) -> dict[str, Any]:
    base = frames[-1]
    final_frames = frames + extension
    final = final_frames[-1]
    return {
        "schema": APPEND_TRANSACTION_SCHEMA,
        "phase": phase,
        "stream_id": base["stream_id"],
        "base_seq": base["seq"],
        "base_frame_hash": base["frame_hash"],
        "base_chain_hash": _chain_hash(frames),
        "final_seq": final["seq"],
        "final_payload_hash": final["payload_hash"],
        "final_frame_hash": final["frame_hash"],
        "final_chain_hash": _chain_hash(final_frames),
        "locators": dict(locators or {}),
    }


def _recover_append_transaction_locked(
    directory: Path,
    frames: list[dict[str, Any]],
    stream_id: str,
) -> None:
    transaction_path = directory / ".append-transaction.json"
    if not transaction_path.exists():
        return
    transaction = _validate_append_transaction(
        _read_json(transaction_path),
        stream_id,
    )
    current = frames[-1]
    current_chain_hash = _chain_hash(frames)
    final_matches = (
        current["seq"] == transaction["final_seq"]
        and current["frame_hash"] == transaction["final_frame_hash"]
        and current["payload_hash"] == transaction["final_payload_hash"]
        and current_chain_hash == transaction["final_chain_hash"]
    )
    base_matches = (
        current["seq"] == transaction["base_seq"]
        and current["frame_hash"] == transaction["base_frame_hash"]
        and current_chain_hash == transaction["base_chain_hash"]
    )
    if final_matches:
        _merge_receipt_locators(
            directory,
            transaction["locators"],
        )
        try:
            _atomic_json(
                directory / "head.json",
                _head_record(frames),
            )
        except OSError:
            return
        transaction_path.unlink(missing_ok=True)
        _fsync_directory(directory)
        return

    if base_matches and transaction["phase"] == "prepared":
        transaction_path.unlink(missing_ok=True)
        _fsync_directory(directory)
        return
    if transaction["phase"] == "committed":
        raise ChainVerificationError(
            "presented chain rolls back a committed append transaction"
        )
    raise ChainVerificationError(
        "chain does not match append transaction boundaries"
    )


def _load_chain_locked(project: str, root_path: Path) -> list[dict[str, Any]]:
    directory = project_dir(project, root_path)
    metadata = _validate_project_metadata(directory, project)
    stream_id = project_stream_id(metadata["identity"]["rappid"])
    chain_path = directory / "chain.jsonl"
    if not chain_path.is_file() or chain_path.is_symlink():
        raise ChainVerificationError("chain.jsonl must be a regular file")
    frames = _load_chain_bytes(
        _read_bounded(chain_path, MAX_CHAIN_BYTES, "chain.jsonl"),
        project=project,
        stream_id=stream_id,
    )
    if not frames:
        raise ChainVerificationError("opened project has an empty chain")
    _recover_append_transaction_locked(directory, frames, stream_id)
    _check_trusted_head(directory, frames, stream_id)
    return frames


def load_chain(project: Any, root: Any = None) -> list[dict[str, Any]]:
    """Read chain and head under one cross-process project lock."""
    project = require_slug(project)
    root_path = projects_root(root)
    directory = project_dir(project, root_path)
    if directory.is_symlink() or not directory.is_dir():
        raise ChainVerificationError("project cell must be a regular directory")
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            return _load_chain_locked(project, root_path)


def _append_octets(path: Path, record: bytes) -> None:
    if len(record) > MAX_CANONICAL_BYTES + 1 or not record.endswith(b"\n"):
        raise RappProjectsError("append record exceeds the frame limit")
    if path.exists():
        if path.is_symlink() or not path.is_file():
            raise RappProjectsError("append target must be a regular file")
        existing = _read_bounded(path, MAX_CHAIN_BYTES, path.name)
    else:
        existing = b""
    if len(existing) + len(record) > MAX_CHAIN_BYTES:
        raise RappProjectsError("chain exceeds the storage byte limit")
    _atomic_bytes(path, existing + record)


def _commit_chain_extension_locked(
    directory: Path,
    project: str,
    frames: list[dict[str, Any]],
    extension: list[dict[str, Any]],
    pending_locators: dict[str, str] | None = None,
) -> list[dict[str, str]]:
    if not extension:
        return []
    stream_id = frames[0]["stream_id"]
    chain_path = directory / "chain.jsonl"
    existing = _read_bounded(chain_path, MAX_CHAIN_BYTES, "chain.jsonl")
    suffix = b"".join(
        canonical(frame).encode("utf-8") + b"\n"
        for frame in extension
    )
    updated = existing + suffix
    _load_chain_bytes(updated, project=project, stream_id=stream_id)
    transaction_path = directory / ".append-transaction.json"
    _atomic_json(
        transaction_path,
        _append_transaction_record(
            frames,
            extension,
            "prepared",
            pending_locators,
        ),
    )
    warnings: list[dict[str, str]] = []
    try:
        _atomic_bytes(chain_path, updated)
    except (OSError, RappProjectsError):
        transaction_path.unlink(missing_ok=True)
        _fsync_directory(directory)
        raise
    try:
        _atomic_json(
            transaction_path,
            _append_transaction_record(
                frames,
                extension,
                "committed",
                pending_locators,
            ),
        )
    except OSError:
        warnings.append(
            {
                "code": "commit-marker-refresh-failed",
                "message": (
                    "frame committed; append marker recovery remains pending"
                ),
            }
        )
    locators_written = True
    try:
        _merge_receipt_locators(
            directory,
            dict(pending_locators or {}),
        )
    except (OSError, RappProjectsError):
        locators_written = False
        warnings.append(
            {
                "code": "receipt-locator-refresh-failed",
                "message": (
                    "frame committed; receipt locator recovery remains pending"
                ),
            }
        )
    head_written = True
    try:
        _atomic_json(
            directory / "head.json",
            _head_record(frames + extension),
        )
    except OSError:
        head_written = False
        warnings.append(
            {
                "code": "head-refresh-failed",
                "message": (
                    "frame committed; trusted head recovery remains pending"
                ),
            }
        )
    if locators_written and head_written:
        transaction_path.unlink(missing_ok=True)
        _fsync_directory(directory)
    return warnings


def _append_locked(
    project: str,
    kind: str,
    payload: dict[str, Any],
    root: Path,
    pending_locators: dict[str, str] | None = None,
) -> dict[str, Any]:
    directory = project_dir(project, root)
    frames = _load_chain_locked(project, root)
    head = frames[-1]
    frame = build_frame(
        kind,
        head["stream_id"],
        head["seq"] + 1,
        payload,
        head["payload_hash"],
    )
    _verify_frame_or_raise(
        frame,
        head=head,
        stream_id=head["stream_id"],
        project=project,
    )
    warnings = _commit_chain_extension_locked(
        directory,
        project,
        frames,
        [frame],
        pending_locators,
    )
    return CommittedFrame(frame, warnings)


def append_frame(
    project: Any,
    kind: str,
    payload: dict[str, Any],
    root: Any = None,
    *,
    refresh: bool = False,
    pending_locators: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Append after locking, reloading, and verifying the authoritative chain."""
    project = require_slug(project)
    root_path = ensure_root(root)
    _validate_payload(kind, payload, project=project)
    directory = project_dir(project, root_path)
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            frame = _append_locked(
                project,
                kind,
                payload,
                root_path,
                pending_locators,
            )
    if refresh:
        refresh_views(root_path)
    return frame


def open_project(
    project: Any,
    title: str,
    goal: str,
    owner: str,
    origin: str,
    root: Any = None,
    *,
    refresh: bool = False,
    identity_owner: Any = None,
) -> dict[str, Any] | None:
    project = require_slug(project)
    root_path = ensure_root(root, identity_owner=identity_owner)
    directory = project_dir(project, root_path)
    payload = {
        "project": project,
        "title": _string(title, "title", 200, project),
        "goal": _string(goal, "goal", 2000, ""),
        "owner": _string(owner, "owner", 200, "local-owner"),
        "origin": _string(origin, "origin", 1000, "local"),
        "visibility": VISIBILITY,
    }
    _validate_payload("project.genesis", payload, project=project)
    with _PROCESS_LOCK:
        with file_lock(root_path / ".projects.lock"):
            root_metadata = _validate_root_locked(root_path)
            if directory.exists():
                with file_lock(directory / ".chain.lock"):
                    _load_chain_locked(project, root_path)
                return None
            old_manifest = root_metadata["cell"]
            staging = root_path / (
                f".staging-{project}-{secrets.token_hex(16)}"
            )
            try:
                _mkdir(staging)
                project_rappid = mint_rappid(
                    project,
                    owner=_rappid_owner(
                        root_metadata["identity"]["rappid"]
                    ),
                )
                _atomic_json(
                    staging / "rappid.json",
                    _identity_record(project_rappid, "project", project),
                )
                _atomic_json(
                    staging / "lineage.json",
                    {
                        "schema": PROJECT_LINEAGE_SCHEMA,
                        "parent_rappid": root_metadata["identity"]["rappid"],
                        "origin": payload["origin"],
                    },
                )
                _atomic_json(
                    staging / "manifest.json",
                    _cell_manifest("factory", f"projects/{project}", []),
                )
                frame = build_frame(
                    "project.genesis",
                    project_stream_id(project_rappid),
                    0,
                    payload,
                    None,
                )
                with file_lock(staging / ".chain.lock"):
                    _append_octets(
                        staging / "chain.jsonl",
                        canonical(frame).encode("utf-8") + b"\n",
                    )
                    _atomic_json(staging / "head.json", _head_record([frame]))
                metadata = _validate_project_metadata(staging, project)
                stream_id = project_stream_id(
                    metadata["identity"]["rappid"]
                )
                staged_frames = _load_chain_bytes(
                    _read_bounded(
                        staging / "chain.jsonl",
                        MAX_CHAIN_BYTES,
                        "chain.jsonl",
                    ),
                    project=project,
                    stream_id=stream_id,
                )
                _check_trusted_head(staging, staged_frames, stream_id)
                warnings = _publish_staged_project_locked(
                    root_path,
                    project,
                    staging,
                    old_manifest,
                    "create",
                )
                _validate_root_locked(root_path)
            except (OSError, RappProjectsError):
                if (root_path / ".project-transaction.json").exists():
                    _recover_project_transaction_locked(root_path)
                elif staging.exists():
                    shutil.rmtree(staging)
                raise
    if refresh:
        refresh_views(root_path)
    return CommittedFrame(frame, warnings)


def _verify_receipts(
    frames: list[dict[str, Any]],
    project: str,
    root: Path,
) -> list[dict[str, Any]]:
    broken: list[dict[str, Any]] = []
    for frame in frames:
        for value in _frame_receipts(frame):
            receipt = _validate_receipt(value)
            problem = not receipt["exists"]
            resolved = _resolve_receipt_path(
                receipt["path"], project=project, root=root
            )
            if resolved is None and receipt["exists"]:
                problem = True
            elif resolved is not None and receipt["exists"]:
                if resolved.is_symlink() or not resolved.is_file():
                    problem = True
                else:
                    digest, size = _hash_file(resolved)
                    problem = (
                        digest != receipt["sha256"] or size != receipt["size"]
                    )
            if problem:
                broken.append(receipt)
    return broken


def fold_project(
    project: Any,
    frames: list[dict[str, Any]] | None = None,
    root: Any = None,
    now: datetime | None = None,
) -> dict[str, Any]:
    project = require_slug(project)
    frames = load_chain(project, root) if frames is None else list(frames)
    if not frames:
        raise ChainVerificationError("cannot fold an empty project chain")
    stream_id = frames[0]["stream_id"]
    head = None
    for frame in frames:
        _verify_frame_or_raise(
            frame,
            head=head,
            stream_id=stream_id,
            project=project,
        )
        head = frame
    state: dict[str, Any] = {
        "project": project,
        "rappid": stream_id.rsplit(":", 1)[0],
        "stream_id": stream_id,
        "visibility": VISIBILITY,
        "title": project,
        "goal": "",
        "owner": "",
        "origin": "",
        "state": "active",
        "status": "opened",
        "pct": 0,
        "agents": {},
        "location": "",
        "artifacts": [],
        "receipts": [],
        "blockers": [],
        "next_action": "Assign work",
        "last_handoff": None,
        "last_work_utc": None,
        "last_frame_utc": None,
        "last_frame_hash": None,
        "verified": False,
        "frame_count": len(frames),
    }
    for frame in frames:
        kind = frame["kind"]
        payload = frame["payload"]
        state["last_frame_utc"] = frame["utc"]
        state["last_frame_hash"] = frame["frame_hash"]
        if kind != "project.verify":
            state["last_work_utc"] = frame["utc"]
            state["verified"] = False
        if kind == "project.genesis":
            state.update(
                {
                    "title": payload["title"],
                    "goal": payload["goal"],
                    "owner": payload["owner"],
                    "origin": payload["origin"],
                }
            )
        elif kind == "work.punchin":
            state["agents"][payload["agent"]] = {
                "runtime": payload["runtime"],
                SESSION_ID_FIELD: payload[SESSION_ID_FIELD],
                "role": payload["role"],
                "location": payload["location"],
                "intent": payload["intent"],
                "capabilities": payload["capabilities"],
                "punched_in_utc": frame["utc"],
            }
            state.update(
                {
                    "state": "active",
                    "status": "working",
                    "location": payload["location"],
                    "next_action": payload["intent"],
                }
            )
        elif kind == "work.status":
            state.update(
                {
                    "status": payload["status"],
                    "location": payload["location"],
                    "artifacts": payload["artifacts"],
                    "blockers": payload["blockers"],
                    "next_action": payload["next_action"],
                    "pct": payload["pct"],
                }
            )
            if payload.get("project_state"):
                state["state"] = payload["project_state"]
            elif payload["blockers"]:
                state["state"] = "blocked"
            elif state["state"] != "done":
                state["state"] = "active"
        elif kind == "work.handoff":
            state["agents"].pop(payload["from_agent"], None)
            state["agents"][payload["to_agent"]] = {
                "runtime": "",
                SESSION_ID_FIELD: "",
                "role": "handoff-recipient",
                "location": payload["doc"]["path"],
                "intent": "Review handoff",
                "capabilities": [],
                "punched_in_utc": frame["utc"],
            }
            state["last_handoff"] = payload
            state["location"] = payload["doc"]["path"]
            state["next_action"] = (
                payload["open_questions"][0]
                if payload["open_questions"]
                else "Review handoff"
            )
        elif kind == "work.punchout":
            state["agents"].pop(payload["agent"], None)
            state["receipts"] = payload["receipts"]
            if payload["outcome"] == "done":
                state.update(
                    {
                        "state": "done",
                        "status": "done",
                        "pct": 100,
                        "next_action": "",
                    }
                )
            elif payload["outcome"] == "blocked":
                state.update(
                    {
                        "state": "blocked",
                        "status": "blocked",
                        "blockers": payload["blockers"] or [payload["summary"]],
                    }
                )
            else:
                state.update({"state": "parked", "status": "abandoned"})
        elif kind == "project.verify":
            state["verified"] = payload["verdict"] == "pass"
    current = now or datetime.now(timezone.utc)
    age_hours = None
    if state["last_work_utc"]:
        last_work = datetime.strptime(
            state["last_work_utc"], "%Y-%m-%dT%H:%M:%S.%fZ"
        ).replace(tzinfo=timezone.utc)
        age_hours = max(
            0,
            int((current - last_work).total_seconds() // 3600),
        )
    stale_limit = (
        ACTIVE_STALE_HOURS if state["agents"] else IDLE_STALE_HOURS
    )
    state["age_hours"] = age_hours
    state["stale"] = bool(
        state["state"] not in ("done", "parked")
        and age_hours is not None
        and age_hours >= stale_limit
    )
    return state


def _sanitize_text(
    value: Any,
    root: Path | None = None,
    *,
    portable: bool = False,
) -> str:
    text = str(value or "")
    if portable:
        return ABSOLUTE_PATH.sub("[local-private-path]", text)
    replacements = [
        (str(_AGENT_DIRECTORY), "[agent-directory]"),
        (str(Path.home().resolve()), "[home]"),
    ]
    if root is not None:
        replacements.insert(0, (str(root.resolve()), "[projects-root]"))
    for source, replacement in replacements:
        text = text.replace(source, replacement)
        text = text.replace(source.replace("/", "\\"), replacement)
    return ABSOLUTE_PATH.sub("[local-private-path]", text)


def _public_value(
    value: Any,
    root: Path | None,
    *,
    portable: bool = False,
) -> Any:
    if isinstance(value, str):
        return _sanitize_text(value, root, portable=portable)
    if isinstance(value, list):
        return [
            _public_value(item, root, portable=portable)
            for item in value
        ]
    if isinstance(value, dict):
        public: dict[str, Any] = {}
        for key, child in value.items():
            base_key = _sanitize_text(key, root, portable=portable)
            public_key = base_key
            ordinal = 2
            while public_key in public:
                public_key = f"{base_key}#{ordinal}"
                ordinal += 1
            public[public_key] = _public_value(
                child,
                root,
                portable=portable,
            )
        return public
    return value


def _status_markdown(
    state: dict[str, Any],
    root: Path | None,
    *,
    portable: bool = False,
) -> str:
    public = _public_value(state, root, portable=portable)
    agents = ", ".join(sorted(public["agents"])) or "none"
    blockers = "; ".join(public["blockers"]) or "none"
    artifacts = "\n".join(
        f"- `{item['path']}` — {item['type']} "
        f"({item['sha256'] or 'unavailable'})"
        for item in public["artifacts"]
    ) or "- none"
    return (
        f"# {public['title']}\n\n"
        f"- Project: `{public['project']}`\n"
        f"- RAPPID: `{public['rappid']}`\n"
        f"- Stream: `{public['stream_id']}`\n"
        f"- State: **{public['state']}**\n"
        f"- Status: {public['status']}\n"
        f"- Progress: {public['pct']}%\n"
        f"- Active agents: {agents}\n"
        f"- Location: {public['location'] or 'not declared'}\n"
        f"- Blockers: {blockers}\n"
        f"- Next action: {public['next_action'] or 'none'}\n"
        f"- Frames: {public['frame_count']}\n"
        f"- Verified: {'yes' if public['verified'] else 'no'}\n\n"
        "## Goal\n\n"
        f"{public['goal'] or 'Not declared.'}\n\n"
        "## Artifacts\n\n"
        f"{artifacts}\n"
    )


def _index_value(
    root_metadata: dict[str, Any],
    states: list[dict[str, Any]],
    root: Path,
) -> dict[str, Any]:
    projects = []
    for state in states:
        public = _public_value(state, root)
        projects.append(
            {
                "project": public["project"],
                "rappid": public["rappid"],
                "stream_id": public["stream_id"],
                "title": public["title"],
                "state": public["state"],
                "status": public["status"],
                "pct": public["pct"],
                "agents": sorted(public["agents"]),
                "blockers": public["blockers"],
                "next_action": public["next_action"],
                "last_frame_utc": public["last_frame_utc"],
                "last_frame_hash": public["last_frame_hash"],
                "frame_count": public["frame_count"],
                "verified": public["verified"],
                "stale": public["stale"],
                "visibility": VISIBILITY,
            }
        )
    updated = max(
        (item["last_frame_utc"] for item in projects if item["last_frame_utc"]),
        default=None,
    )
    return {
        "schema": INDEX_SCHEMA,
        "rappid": root_metadata["identity"]["rappid"],
        "visibility": VISIBILITY,
        "updated_utc": updated,
        "projects": projects,
    }


def _board_markdown(index: dict[str, Any]) -> str:
    rows = [
        "# RAPP Projects Board",
        "",
        "| Project | State | Progress | Agents | Next action | Verified |",
        "|---|---:|---:|---|---|---:|",
    ]
    for item in index["projects"]:
        rows.append(
            "| {project} | {state} | {pct}% | {agents} | {next_action} | {verified} |".format(
                project=item["project"],
                state=item["state"],
                pct=item["pct"],
                agents=", ".join(item["agents"]) or "none",
                next_action=item["next_action"] or "none",
                verified="yes" if item["verified"] else "no",
            )
        )
    if not index["projects"]:
        rows.append("| none | — | — | — | Open a project | — |")
    return "\n".join(rows) + "\n"


def _catchup_markdown(index: dict[str, Any]) -> str:
    rows = ["# RAPP Projects Catchup", ""]
    for item in index["projects"]:
        rows.extend(
            [
                f"## {item['project']}",
                "",
                f"- State: {item['state']} ({item['pct']}%)",
                f"- Status: {item['status']}",
                f"- Agents: {', '.join(item['agents']) or 'none'}",
                f"- Blockers: {'; '.join(item['blockers']) or 'none'}",
                f"- Next: {item['next_action'] or 'none'}",
                f"- Head: `{item['last_frame_hash']}`",
                "",
            ]
        )
    if not index["projects"]:
        rows.extend(["No projects are open.", ""])
    return "\n".join(rows)


def refresh_views(root: Any = None) -> list[dict[str, Any]]:
    """Rebuild every derived view only after all project chains verify."""
    root_path = ensure_root(root)
    with _PROCESS_LOCK:
        with file_lock(root_path / ".projects.lock"):
            with file_lock(root_path / ".views.lock"):
                root_metadata = _validate_root_locked(root_path)
                states: list[dict[str, Any]] = []
                status_documents: list[tuple[Path, str]] = []
                for project in root_metadata["projects"]:
                    directory = project_dir(project, root_path)
                    with file_lock(directory / ".chain.lock"):
                        frames = _load_chain_locked(project, root_path)
                        state = fold_project(project, frames, root_path)
                        state["verified"] = bool(
                            state["verified"]
                            and not _verify_receipts(
                                frames,
                                project,
                                root_path,
                            )
                        )
                    states.append(state)
                    status_documents.append(
                        (directory / "STATUS.md", _status_markdown(state, root_path))
                    )
                index = _index_value(root_metadata, states, root_path)
                board = _board_markdown(index)
                catchup = _catchup_markdown(index)
                for path, text in status_documents:
                    _atomic_bytes(path, text.encode("utf-8"))
                _atomic_json(root_path / "index.json", index, pretty=True)
                _atomic_bytes(root_path / "BOARD.md", board.encode("utf-8"))
                _atomic_bytes(root_path / "CATCHUP.md", catchup.encode("utf-8"))
    return states


def verify_project(
    project: Any,
    root: Any = None,
    *,
    append_verdict: bool = True,
    refresh: bool = False,
) -> dict[str, Any]:
    project = require_slug(project)
    root_path = ensure_root(root)
    directory = project_dir(project, root_path)
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            frames = _load_chain_locked(project, root_path)
            broken = _verify_receipts(frames, project, root_path)
            verdict = "fail" if broken else "pass"
            frame = None
            if append_verdict:
                head = frames[-1]
                frame = _append_locked(
                    project,
                    "project.verify",
                    {
                        "project": project,
                        "verdict": verdict,
                        "broken_receipts": broken,
                        "verified_frames": len(frames),
                        "head_frame_hash": head["frame_hash"],
                    },
                    root_path,
                )
    if append_verdict and refresh:
        refresh_views(root_path)
    return {
        "project": project,
        "verdict": verdict,
        "verified_frames": len(frames),
        "head_frame_hash": frames[-1]["frame_hash"],
        "broken_receipts": broken,
        "frame": frame,
    }


def inspect_project(project: Any, root: Any = None) -> dict[str, Any]:
    project = require_slug(project)
    root_path = ensure_root(root)
    directory = project_dir(project, root_path)
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            metadata = _validate_project_metadata(directory, project)
            frames = _load_chain_locked(project, root_path)
            state = fold_project(project, frames, root_path)
            broken = _verify_receipts(frames, project, root_path)
            state["verified"] = bool(state["verified"] and not broken)
    return {
        "project": project,
        "identity": metadata["identity"],
        "cell": metadata["cell"],
        "lineage": _public_value(metadata["lineage"], root_path),
        "state": _public_value(state, root_path),
        "verification": {
            "verdict": "fail" if broken else "pass",
            "verified_frames": len(frames),
            "head_frame_hash": frames[-1]["frame_hash"],
            "broken_receipts": broken,
        },
    }


def _egg_agent_bytes(project: str, rappid: str) -> bytes:
    return (
        '"""Metadata-only shell for a RAPP Projects rapplication egg."""\n'
        f"PROJECT = {project!r}\n"
        f"RAPPID = {rappid!r}\n"
    ).encode("utf-8")


def _zip_bytes(entries: list[tuple[str, bytes]]) -> bytes:
    """Write the deterministic stored-only ZIP profile required by RAPP/1."""
    local_parts: list[bytes] = []
    central_parts: list[bytes] = []
    offset = 0
    dos_time = 0
    dos_date = (1 << 5) | 1
    flags = 0x0800
    for name, data in entries:
        name_bytes = name.encode("utf-8")
        crc = zlib.crc32(data) & 0xFFFFFFFF
        local = struct.pack(
            "<IHHHHHIIIHH",
            0x04034B50,
            20,
            flags,
            0,
            dos_time,
            dos_date,
            crc,
            len(data),
            len(data),
            len(name_bytes),
            0,
        ) + name_bytes + data
        central = struct.pack(
            "<IHHHHHHIIIHHHHHII",
            0x02014B50,
            20,
            20,
            flags,
            0,
            dos_time,
            dos_date,
            crc,
            len(data),
            len(data),
            len(name_bytes),
            0,
            0,
            0,
            0,
            0,
            offset,
        ) + name_bytes
        local_parts.append(local)
        central_parts.append(central)
        offset += len(local)
    central_directory = b"".join(central_parts)
    if len(entries) > 0xFFFF or offset > 0xFFFFFFFF:
        raise RappProjectsError("project egg exceeds classic ZIP limits")
    end = struct.pack(
        "<IHHHHIIH",
        0x06054B50,
        0,
        0,
        len(entries),
        len(entries),
        len(central_directory),
        offset,
        0,
    )
    value = b"".join(local_parts) + central_directory + end
    if len(value) > MAX_EGG_BYTES:
        raise RappProjectsError("project egg exceeds the byte limit")
    return value


def _egg_path_valid(value: Any) -> bool:
    if not isinstance(value, str) or not value:
        return False
    if value != unicodedata.normalize("NFC", value):
        return False
    if value.startswith("/") or "\\" in value:
        return False
    parts = value.split("/")
    return all(part not in ("", ".", "..") for part in parts)


def _export_files(
    project: str,
    root: Path,
    frames: list[dict[str, Any]],
) -> dict[str, bytes]:
    directory = project_dir(project, root)
    metadata = _validate_project_metadata(directory, project)
    state = fold_project(project, frames, root)
    status = _status_markdown(state, None, portable=True).encode("utf-8")
    rappid = metadata["identity"]["rappid"]
    return {
        "STATUS.md": status,
        "agent.py": _egg_agent_bytes(project, rappid),
        "cell/lineage.json": canonical(metadata["lineage"]).encode("utf-8"),
        "cell/manifest.json": canonical(metadata["cell"]).encode("utf-8"),
        "chain.jsonl": (directory / "chain.jsonl").read_bytes(),
        "rappid.json": canonical(metadata["identity"]).encode("utf-8"),
    }


def export_project_egg(
    project: Any,
    output: Any = None,
    root: Any = None,
    *,
    owner_approved: bool = False,
) -> dict[str, Any]:
    if owner_approved is not True:
        raise PermissionError("export requires owner_approved=true")
    project = require_slug(project)
    root_path = ensure_root(root)
    directory = project_dir(project, root_path)
    with _PROCESS_LOCK:
        with file_lock(directory / ".chain.lock"):
            frames = _load_chain_locked(project, root_path)
            broken = _verify_receipts(frames, project, root_path)
            if broken:
                raise RappProjectsError(
                    "project has broken artifact receipts; export refused"
                )
            files = _export_files(project, root_path, frames)
            identity = _validate_identity(
                _strict_loads(files["rappid.json"]),
                kind="project",
                name=project,
            )
            contents = [
                {"path": path, "hash": Hb("rapp/1:egg", files[path])}
                for path in sorted(files, key=lambda item: item.encode("utf-8"))
            ]
            head = frames[-1]
            manifest = {
                "schema": EGG_SCHEMA,
                "variant": EGG_VARIANT,
                "rappid": identity["rappid"],
                "created_utc": head["utc"],
                "contents": contents,
                "payload": {
                    "schema": EXPORT_SCHEMA,
                    "project": project,
                    "stream_id": head["stream_id"],
                    "visibility": VISIBILITY,
                    "frame_count": len(frames),
                    "head_frame_hash": head["frame_hash"],
                    "content": "chain-rappid-status-cell-metadata-only",
                    "warning": EGG_WARNING,
                },
                "sig": None,
            }
            manifest_bytes = canonical(manifest).encode("utf-8")
            archive = _zip_bytes(
                [("manifest.json", manifest_bytes)]
                + [(item["path"], files[item["path"]]) for item in contents]
            )
            destination = directory / "PROJECT.egg"
            if destination.is_symlink():
                raise RappProjectsError("egg output cannot be a symbolic link")
            if output not in (None, ""):
                requested = Path(str(output)).expanduser()
                if not requested.is_absolute():
                    requested = directory / requested
                if requested.is_symlink():
                    raise RappProjectsError(
                        "egg output cannot be a symbolic link"
                    )
                if (
                    requested.name != destination.name
                    or requested.parent.resolve() != directory
                ):
                    raise RappProjectsError(
                        "egg output must be the selected project's PROJECT.egg"
                    )
            if destination.exists() and not destination.is_file():
                raise RappProjectsError("egg output must be a regular file")
            _atomic_bytes(destination, archive)
    egg_hash = H(
        "rapp/1:egg-manifest",
        {key: value for key, value in manifest.items() if key != "sig"},
    )
    return {
        "project": project,
        "egg": str(destination),
        "egg_hash": egg_hash,
        "sha256": hashlib.sha256(archive).hexdigest(),
        "bytes": len(archive),
        "visibility": VISIBILITY,
        "owner_approved": True,
    }


def _verify_egg_manifest(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != EGG_KEYS:
        raise EggVerificationError("egg manifest must have exactly seven keys")
    if value["schema"] != EGG_SCHEMA or value["variant"] != EGG_VARIANT:
        raise EggVerificationError("egg is not a rapp/1 rapplication")
    if not _valid_rappid(value["rappid"]):
        raise EggVerificationError("egg rappid is invalid")
    if not _valid_utc(value["created_utc"]):
        raise EggVerificationError("egg created_utc is invalid")
    if value["sig"] is not None:
        raise EggVerificationError("local project eggs must be unsigned")
    if not isinstance(value["contents"], list) or not value["contents"]:
        raise EggVerificationError("egg contents must be a non-empty list")
    if len(value["contents"]) > MAX_EGG_ENTRIES:
        raise EggVerificationError("egg has too many entries")
    paths = []
    for item in value["contents"]:
        if (
            not isinstance(item, dict)
            or set(item) != {"path", "hash"}
            or not _egg_path_valid(item["path"])
            or not isinstance(item["hash"], str)
            or not HEX64.fullmatch(item["hash"])
        ):
            raise EggVerificationError("egg content record is invalid")
        paths.append(item["path"])
    expected_order = sorted(paths, key=lambda path: path.encode("utf-8"))
    if paths != expected_order or len(set(paths)) != len(paths):
        raise EggVerificationError("egg content paths are unsorted or duplicated")
    payload = value["payload"]
    if not isinstance(payload, dict) or set(payload) != EXPORT_PAYLOAD_KEYS:
        raise EggVerificationError("project export payload key set is invalid")
    if (
        payload["schema"] != EXPORT_SCHEMA
        or payload["visibility"] != VISIBILITY
        or payload["content"] != "chain-rappid-status-cell-metadata-only"
        or payload["warning"] != EGG_WARNING
    ):
        raise EggVerificationError("project export payload is invalid")
    project = require_slug(payload["project"])
    if not _valid_rappid(value["rappid"], slug=project):
        raise EggVerificationError("egg identity is bound to another project")
    if payload["stream_id"] != project_stream_id(value["rappid"]):
        raise EggVerificationError("egg stream binding is invalid")
    if (
        not isinstance(payload["frame_count"], int)
        or isinstance(payload["frame_count"], bool)
        or payload["frame_count"] < 1
        or payload["frame_count"] > MAX_SAFE_INTEGER
        or not isinstance(payload["head_frame_hash"], str)
        or not HEX64.fullmatch(payload["head_frame_hash"])
    ):
        raise EggVerificationError("egg head metadata is invalid")
    canonical(value)
    return dict(value)


def verify_project_egg(path: Any) -> dict[str, Any]:
    source = Path(str(path)).expanduser().resolve()
    if not source.is_file() or source.is_symlink():
        raise EggVerificationError("egg must be a regular file")
    try:
        raw = _read_bounded(source, MAX_EGG_BYTES, "egg")
    except RappProjectsError as exc:
        raise EggVerificationError(str(exc)) from exc
    try:
        archive = zipfile.ZipFile(io.BytesIO(raw), "r")
    except zipfile.BadZipFile as exc:
        raise EggVerificationError("egg is not a valid ZIP") from exc
    with archive:
        infos = archive.infolist()
        if not infos or len(infos) > MAX_EGG_ENTRIES + 1:
            raise EggVerificationError("egg entry count is invalid")
        if infos[0].filename != "manifest.json":
            raise EggVerificationError("manifest.json must be the first entry")
        if any(
            info.compress_type != zipfile.ZIP_STORED
            or info.file_size != info.compress_size
            or info.file_size > MAX_EGG_BYTES
            for info in infos
        ) or sum(info.file_size for info in infos) > MAX_EGG_BYTES:
            raise EggVerificationError("egg entries exceed the stored-only limits")
        try:
            manifest_bytes = archive.read(infos[0])
        except (OSError, RuntimeError, zipfile.BadZipFile) as exc:
            raise EggVerificationError("cannot read egg manifest") from exc
        manifest = _verify_egg_manifest(_strict_loads(manifest_bytes))
        if manifest_bytes != canonical(manifest).encode("utf-8"):
            raise EggVerificationError("egg manifest bytes are not canonical")
        expected_names = ["manifest.json"] + [
            item["path"] for item in manifest["contents"]
        ]
        if [info.filename for info in infos] != expected_names:
            raise EggVerificationError("egg archive entry set or order is invalid")
        files: dict[str, bytes] = {}
        for info, item in zip(infos[1:], manifest["contents"]):
            if (
                info.compress_type != zipfile.ZIP_STORED
                or info.flag_bits != 0x0800
                or info.date_time != (1980, 1, 1, 0, 0, 0)
                or info.extra
                or info.comment
                or info.external_attr != 0
            ):
                raise EggVerificationError("egg ZIP metadata is not deterministic")
            try:
                body = archive.read(info)
            except (OSError, RuntimeError, zipfile.BadZipFile) as exc:
                raise EggVerificationError("cannot read egg content") from exc
            if Hb("rapp/1:egg", body) != item["hash"]:
                raise EggVerificationError(f"egg hash mismatch: {item['path']}")
            files[item["path"]] = body
        if len([path for path in files if path == "agent.py"]) != 1:
            raise EggVerificationError("rapplication must contain exactly agent.py")
        required = {
            "STATUS.md",
            "agent.py",
            "cell/lineage.json",
            "cell/manifest.json",
            "chain.jsonl",
            "rappid.json",
        }
        if set(files) != required:
            raise EggVerificationError("project egg contains non-metadata files")
        deterministic = _zip_bytes(
            [("manifest.json", manifest_bytes)]
            + [(item["path"], files[item["path"]]) for item in manifest["contents"]]
        )
        if deterministic != raw:
            raise EggVerificationError("egg container bytes are non-deterministic")

    payload = manifest["payload"]
    project = payload["project"]
    identity = _validate_identity(
        _strict_loads(files["rappid.json"]),
        kind="project",
        name=project,
    )
    if identity["rappid"] != manifest["rappid"]:
        raise EggVerificationError("rappid.json does not match the egg manifest")
    cell = _validate_cell(_strict_loads(files["cell/manifest.json"]))
    if cell["layer"] != "factory" or cell["path"] != f"projects/{project}":
        raise EggVerificationError("egg project cell is invalid")
    lineage = _validate_lineage(
        _strict_loads(files["cell/lineage.json"]),
        schema=PROJECT_LINEAGE_SCHEMA,
    )
    if files["agent.py"] != _egg_agent_bytes(project, identity["rappid"]):
        raise EggVerificationError("metadata-only agent.py marker is invalid")
    try:
        frames = _load_chain_bytes(
            files["chain.jsonl"],
            project=project,
            stream_id=payload["stream_id"],
        )
    except ChainVerificationError as exc:
        raise EggVerificationError(str(exc)) from exc
    if (
        len(frames) != payload["frame_count"]
        or frames[-1]["frame_hash"] != payload["head_frame_hash"]
        or frames[-1]["utc"] != manifest["created_utc"]
    ):
        raise EggVerificationError("egg chain head metadata does not match")
    state = fold_project(project, frames)
    expected_status = _status_markdown(
        state,
        None,
        portable=True,
    ).encode("utf-8")
    if files["STATUS.md"] != expected_status:
        raise EggVerificationError("egg STATUS.md is not derived from its chain")
    egg_hash = H(
        "rapp/1:egg-manifest",
        {key: value for key, value in manifest.items() if key != "sig"},
    )
    return {
        "source": source,
        "raw": raw,
        "manifest": manifest,
        "files": files,
        "frames": frames,
        "identity": identity,
        "cell": cell,
        "lineage": lineage,
        "egg_hash": egg_hash,
    }


def _frame_hashes(frames: list[dict[str, Any]]) -> list[str]:
    return [frame["frame_hash"] for frame in frames]


def import_project_egg(
    path: Any,
    root: Any = None,
    *,
    refresh: bool = False,
    identity_owner: Any = None,
) -> dict[str, Any]:
    """Verify the full egg first, then create or fast-forward without reparenting."""
    verified = verify_project_egg(path)
    manifest = verified["manifest"]
    project = manifest["payload"]["project"]
    incoming_frames = verified["frames"]
    root_path = ensure_root(root, identity_owner=identity_owner)
    directory = project_dir(project, root_path)
    imported_frames = 0
    created = False
    storage_warnings: list[dict[str, str]] = []
    with _PROCESS_LOCK:
        with file_lock(root_path / ".projects.lock"):
            root_metadata = _validate_root_locked(root_path)
            if directory.exists():
                with file_lock(directory / ".chain.lock"):
                    metadata = _validate_project_metadata(directory, project)
                    if metadata["identity"] != verified["identity"]:
                        raise DivergentChainError(
                            "local project uses a different RAPPID"
                        )
                    local_frames = _load_chain_locked(project, root_path)
                    local_hashes = _frame_hashes(local_frames)
                    incoming_hashes = _frame_hashes(incoming_frames)
                    common = 0
                    for local_hash, incoming_hash in zip(
                        local_hashes, incoming_hashes
                    ):
                        if local_hash != incoming_hash:
                            break
                        common += 1
                    if common < min(len(local_hashes), len(incoming_hashes)):
                        raise DivergentChainError(
                            "divergent project histories fork"
                        )
                    if len(incoming_frames) < len(local_frames):
                        raise DivergentChainError(
                            "egg is stale and would roll back the local head"
                        )
                    extension = incoming_frames[len(local_frames) :]
                    storage_warnings.extend(
                        _commit_chain_extension_locked(
                            directory,
                            project,
                            local_frames,
                            extension,
                        )
                    )
                    imported_frames = len(extension)
            else:
                old_manifest = root_metadata["cell"]
                staging = (
                    root_path
                    / f".staging-{project}-{secrets.token_hex(16)}"
                )
                try:
                    if _rappid_owner(
                        verified["identity"]["rappid"]
                    ) != _rappid_owner(root_metadata["identity"]["rappid"]):
                        raise RappProjectsError(
                            "imported project owner does not match root authority"
                        )
                    _mkdir(staging)
                    _atomic_json(staging / "rappid.json", verified["identity"])
                    _atomic_json(staging / "manifest.json", verified["cell"])
                    _atomic_json(staging / "lineage.json", verified["lineage"])
                    _atomic_bytes(
                        staging / "chain.jsonl",
                        verified["files"]["chain.jsonl"],
                    )
                    _atomic_json(
                        staging / "head.json",
                        _head_record(incoming_frames),
                    )
                    metadata = _validate_project_metadata(staging, project)
                    stream_id = project_stream_id(
                        metadata["identity"]["rappid"]
                    )
                    staged_frames = _load_chain_bytes(
                        _read_bounded(
                            staging / "chain.jsonl",
                            MAX_CHAIN_BYTES,
                            "chain.jsonl",
                        ),
                        project=project,
                        stream_id=stream_id,
                    )
                    _check_trusted_head(staging, staged_frames, stream_id)
                    storage_warnings.extend(
                        _publish_staged_project_locked(
                            root_path,
                            project,
                            staging,
                            old_manifest,
                            "import",
                        )
                    )
                    _validate_root_locked(root_path)
                    imported_frames = len(incoming_frames)
                    created = True
                except (OSError, RappProjectsError):
                    if (root_path / ".project-transaction.json").exists():
                        _recover_project_transaction_locked(root_path)
                    elif staging.exists():
                        shutil.rmtree(staging)
                    raise
    if refresh:
        refresh_views(root_path)
    return {
        "project": project,
        "created": created,
        "imported_frames": imported_frames,
        "head_frame_hash": incoming_frames[-1]["frame_hash"],
        "egg_hash": verified["egg_hash"],
        "visibility": VISIBILITY,
        "storage_warnings": storage_warnings,
    }


PROTOCOL = {
    "schema": "rapp-projects-protocol/1",
    "agent": __manifest__["name"],
    "version": "1.0.3",
    "operations": list(OPERATIONS),
    "root_precedence": [
        "explicit root",
        "RAPP_PROJECTS_ROOT",
        "~/.rapp/projects-control",
    ],
    "identity": {
        "owner": (
            "explicit identity_owner or RAPP_PROJECTS_OWNER when minting root"
        ),
        "mint": "UUIDv4 keyless RAPPID once per root and project",
        "project_stream": "<project-rappid>:project",
        "name_hash_identity": False,
    },
    "frame": {
        "spec": SPEC,
        "keys": sorted(FRAME_KEYS),
        "kinds": sorted(FRAME_KINDS),
        "payload_hash": 'H("rapp/1:particle", payload)',
        "frame_hash": 'H("rapp/1:wave", frame without frame_hash and sig)',
        "prev": "previous payload_hash",
        "prev_wave": None,
        "sig": (
            "producer emits null; signed input requires exact detached JWS "
            "plus a caller-supplied RAPP registry trust verifier"
        ),
        "verification_order": ["1", "1a", "2", "3", "4", "5", "6"],
        "limits": {
            "canonical_bytes": MAX_CANONICAL_BYTES,
            "depth": MAX_DEPTH,
            "numbers": "finite exact binary64 round-trip",
            "surrogates": "unpaired refused",
        },
    },
    "cells": {
        "schema": CELL_SCHEMA,
        "manifest_keys": sorted(CELL_KEYS),
        "root_layer": "leviathan",
        "project_layer": "factory",
        "lineage": "separate lineage.json data",
    },
    "eggs": {
        "schema": EGG_SCHEMA,
        "variant": EGG_VARIANT,
        "visibility": VISIBILITY,
        "owner_approval_required": True,
        "compression": "stored",
        "timestamp": "1980-01-01T00:00:00Z",
        "contents": (
            "verified chain, rappid, derived status, cell metadata, and the "
            "standard metadata-only agent.py marker; never artifact bodies"
        ),
    },
    "boundaries": {
        "network": False,
        "artifact_bodies_copied": False,
        "external_receipts": (
            "private locators excluded from eggs; unresolved locators fail "
            "until owner-approved matching bytes are rebound"
        ),
        "egg_output": "<root>/<project>/PROJECT.egg only",
        "persistence": (
            "atomic chain replacement, rolling trusted chain digest, and "
            "fsynced append/root/project journals"
        ),
        "corruption_policy": "fail closed",
        "fork_policy": "refuse divergence",
    },
}


class RappProjectsAgent(BasicAgent):
    """Single-file BasicAgent wrapper for the public RAPP Projects protocol."""

    def __init__(self):
        self.name = "RappProjects"
        self.metadata = AGENT_METADATA
        super().__init__(name=self.name, metadata=self.metadata)

    def to_tool(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.metadata["description"],
                "parameters": self.metadata["parameters"],
            },
        }

    def system_context(self) -> str:
        return (
            "<rapp_projects protocol=\"rapp-projects-protocol/1\">"
            "Use punchin before substantial work, append status or handoff "
            "frames, then punchout and verify. Chains are authoritative; "
            "derived views are rebuilt only from verified histories."
            "</rapp_projects>"
        )

    def _result(self, operation: str, **values: Any) -> str:
        return json.dumps(
            {"status": "ok", "operation": operation, **values},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )

    def _result_after_refresh(
        self,
        operation: str,
        root: Path,
        **values: Any,
    ) -> str:
        storage_warnings = values.pop("_storage_warnings", [])
        if storage_warnings:
            values["storage_warnings"] = storage_warnings
        try:
            refresh_views(root)
        except (RappProjectsError, OSError) as exc:
            values["view_refresh"] = {
                "status": "error",
                "error": {
                    "code": getattr(exc, "code", "view-refresh-failed"),
                    "message": _sanitize_text(str(exc), root)[:MAX_ERROR_CHARS],
                },
            }
        return self._result(operation, **values)

    def _error(
        self,
        operation: str,
        exc: Exception,
        root: Path | None = None,
    ) -> str:
        message = _sanitize_text(str(exc), root)[:MAX_ERROR_CHARS]
        code = getattr(exc, "code", None)
        if not code:
            if isinstance(exc, PermissionError):
                code = "owner-approval-required"
            elif isinstance(exc, OSError):
                code = "io-error"
            else:
                code = "invalid-request"
        error: dict[str, Any] = {"code": code, "message": message}
        step = getattr(exc, "step", None)
        if step is not None:
            error["step"] = step
        return json.dumps(
            {"status": "error", "operation": operation, "error": error},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )

    def perform(self, **kwargs: Any) -> str:
        if "operation" in kwargs:
            operation_value = kwargs["operation"]
        elif "action" in kwargs:
            operation_value = kwargs["action"]
        else:
            operation_value = None
        operation = (
            operation_value.strip().lower()[:64]
            if isinstance(operation_value, str)
            else ("missing" if operation_value is None else "invalid")
        )
        root_path: Path | None = None
        try:
            canonical(dict(kwargs))
            unknown = sorted(
                set(kwargs) - set(AGENT_PARAMETERS["properties"])
            )
            if unknown:
                raise RappProjectsError(
                    "unknown argument(s): " + ", ".join(unknown)
                )
            if operation_value is None:
                raise RappProjectsError(
                    "operation is required; action is a compatibility alias"
                )
            if operation not in OPERATIONS:
                raise RappProjectsError("unknown operation")
            if operation == "protocol":
                return self._result(operation, protocol=PROTOCOL)

            if operation == "import":
                egg = kwargs.get("egg")
                if not isinstance(egg, (str, os.PathLike)) or not str(egg):
                    raise RappProjectsError("import requires egg")
                root_path = projects_root(kwargs.get("root"))
                result = import_project_egg(
                    egg,
                    root_path,
                    refresh=False,
                    identity_owner=kwargs.get("identity_owner"),
                )
                return self._result_after_refresh(
                    operation,
                    root_path,
                    **result,
                )

            root_path = ensure_root(
                kwargs.get("root"),
                identity_owner=kwargs.get("identity_owner"),
            )
            if operation == "open":
                raw_project = kwargs.get("project")
                project = (
                    require_slug(raw_project)
                    if raw_project not in (None, "")
                    else slugify(kwargs.get("title"))
                )
                frame = open_project(
                    project,
                    _string(kwargs.get("title"), "title", 200, project),
                    _string(kwargs.get("goal"), "goal", 2000, ""),
                    _string(kwargs.get("owner"), "owner", 200, "local-owner"),
                    _string(kwargs.get("origin"), "origin", 1000, "local"),
                    root_path,
                    refresh=False,
                    identity_owner=kwargs.get("identity_owner"),
                )
                frames = load_chain(project, root_path)
                return self._result_after_refresh(
                    operation,
                    root_path,
                    project=project,
                    created=frame is not None,
                    rappid=frames[0]["stream_id"].rsplit(":", 1)[0],
                    stream_id=frames[0]["stream_id"],
                    seq=frame["seq"] if frame else frames[-1]["seq"],
                    frame_hash=(
                        frame["frame_hash"] if frame else frames[-1]["frame_hash"]
                    ),
                    _storage_warnings=getattr(
                        frame,
                        "storage_warnings",
                        [],
                    ),
                )

            if operation == "board":
                states = refresh_views(root_path)
                return self._result(
                    operation,
                    root="projects://",
                    board="projects://BOARD.md",
                    catchup="projects://CATCHUP.md",
                    index="projects://index.json",
                    projects=[
                        {
                            "project": state["project"],
                            "state": state["state"],
                            "status": state["status"],
                            "pct": state["pct"],
                            "agents": sorted(
                                _public_value(
                                    state["agents"],
                                    root_path,
                                )
                            ),
                            "blockers": _public_value(
                                state["blockers"], root_path
                            ),
                            "next_action": _sanitize_text(
                                state["next_action"], root_path
                            ),
                            "verified": state["verified"],
                            "stale": state["stale"],
                        }
                        for state in states
                    ],
                )

            project = require_slug(kwargs.get("project"))

            if operation == "punchin":
                frame = append_frame(
                    project,
                    "work.punchin",
                    {
                        "project": project,
                        "agent": _string(
                            kwargs.get("agent"), "agent", 200, "unknown-agent"
                        ),
                        "runtime": _string(
                            kwargs.get("runtime"),
                            "runtime",
                            200,
                            str(kwargs.get("agent") or "unknown-runtime"),
                        ),
                        SESSION_ID_FIELD: _string(
                            kwargs.get("session_id"), "session_id", 500, ""
                        ),
                        "location": _string(
                            kwargs.get("location"),
                            "location",
                            1000,
                            "not-declared",
                        ),
                        "intent": _string(
                            kwargs.get("intent"),
                            "intent",
                            2000,
                            "Work the project",
                        ),
                        "role": _string(
                            kwargs.get("role"), "role", 200, "worker"
                        ),
                        "capabilities": _string_list(
                            kwargs.get("capabilities"),
                            "capabilities",
                            item_limit=200,
                        ),
                    },
                    root_path,
                    refresh=False,
                )
                return self._result_after_refresh(
                    operation,
                    root_path,
                    project=project,
                    seq=frame["seq"],
                    frame_hash=frame["frame_hash"],
                    _storage_warnings=frame.storage_warnings,
                )

            if operation == "status":
                pending_locators: dict[str, str] = {}
                pct = kwargs.get("pct", 0)
                if not isinstance(pct, int) or isinstance(pct, bool):
                    raise RappProjectsError("pct must be an integer")
                next_action = _string(
                    kwargs.get("next_action"), "next_action", 2000, None
                )
                payload: dict[str, Any] = {
                    "project": project,
                    "agent": _string(
                        kwargs.get("agent"), "agent", 200, "unknown-agent"
                    ),
                    "location": _string(
                        kwargs.get("location"),
                        "location",
                        1000,
                        "not-declared",
                    ),
                    "status": _string(
                        kwargs.get("status"), "status", 500, "working"
                    ),
                    "artifacts": _receipt_list(
                        kwargs.get("artifacts"),
                        project,
                        root_path,
                        pending_locators,
                    ),
                    "blockers": _string_list(
                        kwargs.get("blockers"), "blockers", item_limit=1000
                    ),
                    "next_action": next_action,
                    "pct": pct,
                }
                if kwargs.get("project_state") is not None:
                    payload["project_state"] = _string(
                        kwargs["project_state"], "project_state", 20
                    )
                frame = append_frame(
                    project,
                    "work.status",
                    payload,
                    root_path,
                    refresh=False,
                    pending_locators=pending_locators,
                )
                return self._result_after_refresh(
                    operation,
                    root_path,
                    project=project,
                    seq=frame["seq"],
                    frame_hash=frame["frame_hash"],
                    _storage_warnings=frame.storage_warnings,
                )

            if operation == "handoff":
                pending_locators = {}
                document = artifact_receipt(
                    kwargs.get("doc"),
                    project,
                    root_path,
                    pending_locators=pending_locators,
                )
                if not document["exists"]:
                    raise RappProjectsError(
                        "handoff document must exist when its receipt is recorded"
                    )
                frame = append_frame(
                    project,
                    "work.handoff",
                    {
                        "project": project,
                        "from_agent": _string(
                            kwargs.get("from_agent"),
                            "from_agent",
                            200,
                            "unknown-agent",
                        ),
                        "to_agent": _string(
                            kwargs.get("to_agent"),
                            "to_agent",
                            200,
                            "unassigned",
                        ),
                        "doc": document,
                        "open_questions": _string_list(
                            kwargs.get("open_questions"),
                            "open_questions",
                            item_limit=1000,
                        ),
                    },
                    root_path,
                    refresh=False,
                    pending_locators=pending_locators,
                )
                return self._result_after_refresh(
                    operation,
                    root_path,
                    project=project,
                    seq=frame["seq"],
                    frame_hash=frame["frame_hash"],
                    doc=document,
                    _storage_warnings=frame.storage_warnings,
                )

            if operation == "punchout":
                pending_locators = {}
                frame = append_frame(
                    project,
                    "work.punchout",
                    {
                        "project": project,
                        "agent": _string(
                            kwargs.get("agent"), "agent", 200, "unknown-agent"
                        ),
                        "outcome": _string(
                            kwargs.get("outcome"), "outcome", 20, "done"
                        ),
                        "receipts": _receipt_list(
                            kwargs.get("receipts"),
                            project,
                            root_path,
                            pending_locators,
                        ),
                        "summary": _string(
                            kwargs.get("summary"), "summary", 4000, ""
                        ),
                        "blockers": _string_list(
                            kwargs.get("blockers"),
                            "blockers",
                            item_limit=1000,
                        ),
                    },
                    root_path,
                    refresh=False,
                    pending_locators=pending_locators,
                )
                return self._result_after_refresh(
                    operation,
                    root_path,
                    project=project,
                    seq=frame["seq"],
                    frame_hash=frame["frame_hash"],
                    _storage_warnings=frame.storage_warnings,
                )

            if operation == "verify":
                binding_result = None
                if kwargs.get("receipt_bindings") is not None:
                    binding_result = bind_receipt_locators(
                        project,
                        kwargs["receipt_bindings"],
                        root_path,
                        owner_approved=kwargs.get("owner_approved") is True,
                    )
                result = verify_project(
                    project,
                    root_path,
                    append_verdict=True,
                    refresh=False,
                )
                frame = result.pop("frame")
                if binding_result is not None:
                    result["receipt_bindings"] = binding_result
                return self._result_after_refresh(
                    operation,
                    root_path,
                    **result,
                    seq=frame["seq"],
                    verification_frame_hash=frame["frame_hash"],
                    _storage_warnings=frame.storage_warnings,
                )

            if operation == "inspect":
                return self._result(
                    operation, **inspect_project(project, root_path)
                )

            if operation == "export":
                result = export_project_egg(
                    project,
                    kwargs.get("output"),
                    root_path,
                    owner_approved=kwargs.get("owner_approved") is True,
                )
                return self._result(operation, **result)

            raise AssertionError("unreachable operation")
        except Exception as exc:
            return self._error(operation, exc, root_path)


def _main(argv: list[str]) -> int:
    agent = RappProjectsAgent()
    if "--tool" in argv:
        if argv != ["--tool"]:
            print(
                agent._error(
                    "tool",
                    RappProjectsError("--tool does not accept additional arguments"),
                )
            )
            return 1
        print(
            json.dumps(
                agent.to_tool(),
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            )
        )
        return 0
    if len(argv) > 1:
        print(
            agent._error(
                "input",
                RappProjectsError("accepts exactly one JSON object argument"),
            )
        )
        return 1
    try:
        if argv:
            raw: str | bytes = argv[0]
        else:
            raw = sys.stdin.buffer.read(MAX_CANONICAL_BYTES + 1)
        if not raw or (isinstance(raw, bytes) and not raw.strip()) or (
            isinstance(raw, str) and not raw.strip()
        ):
            raw = "{}"
        request = _strict_loads(raw)
        if not isinstance(request, dict):
            raise RappProjectsError("standalone input must be one JSON object")
        print(agent.perform(**request))
        return 0
    except Exception as exc:
        print(agent._error("input", exc))
        return 1


__all__ = [
    "ChainVerificationError",
    "CommittedFrame",
    "DivergentChainError",
    "EggVerificationError",
    "FRAME_KEYS",
    "FRAME_KINDS",
    "H",
    "Hb",
    "OPERATIONS",
    "PROTOCOL",
    "RappProjectsAgent",
    "RappProjectsError",
    "append_frame",
    "artifact_receipt",
    "bind_receipt_locators",
    "build_frame",
    "canonical",
    "ensure_root",
    "export_project_egg",
    "fold_project",
    "import_project_egg",
    "inspect_project",
    "load_chain",
    "mint_rappid",
    "open_project",
    "project_dir",
    "project_stream_id",
    "projects_root",
    "refresh_views",
    "require_identity_owner",
    "require_slug",
    "safe_join",
    "slugify",
    "verify_frame",
    "verify_project",
    "verify_project_egg",
]


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv[1:]))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
