---
name: "rar-kody-w-full-rapp-leviathan"
description: "Compile and assess Full RAPP Leviathan protocol blueprints. Use for governed agent businesses with Brainstem intelligence, private execution, evidence, memory, and commerce."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/full_rapp_leviathan", "rar_sha256": "5f9093cc6020d9e24ec906d7dd16483ec159b06b33bb26bfcb9c2f2a1edb3fef", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["leviathan", "protocol", "brainstem", "foundry", "evidence", "commerce", "x402", "enterprise"]}
---

Full RAPP Leviathan

Clean-room public protocol implementation for compiling a governed agent
business from intent.

A Full RAPP Leviathan is a governed operating system that closes the complete
loop:

    intent -> intelligence -> production -> evidence -> commerce -> memory

Every Full RAPP Leviathan has five required organs:

1. Identity
   Constitutional purpose, authority, ownership, policy, succession, and the
   public/private boundary.
2. Intelligence
   Brainstem runtimes, persistent state, memory, sessions, and trusted tools.
3. Production
   A repeatable foundry that turns use cases and trusted sources into isolated
   deployable capabilities.
4. Truth
   Twins, evaluations, receipts, limitations, recovery, and release gates.
5. Commerce
   Machine-readable discovery, access control, payment, distribution, and
   measured outcomes.

The protocol also requires five operating planes:

- control;
- private execution;
- memory continuity;
- evidence and recovery;
- public discovery and commerce.

RBox is the first declared private implementation. This public agent exposes
only the protocol, deterministic assessment, synthetic blueprints, and public
conformance bundles. It contains no customer data, PII, credentials, private
memory, proprietary orchestration, economics, deployment topology, or private
RBox implementation.

Actions
=======

protocol
    Return the complete public protocol.
assess
    Assess a supplied architecture JSON against the protocol.
blueprint
    Compile intent into a deterministic public-safe Leviathan blueprint.
materialize
    Write a public conformance bundle under ~/.rapp/leviathans/<slug>/.
inspect
    Read and reassess one materialized bundle.
list
    List materialized Leviathan protocol bundles.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "additionalProperties": false,
  "properties": {
    "architecture_json": {
      "type": "string"
    },
    "blueprint_json": {
      "type": "string"
    },
    "customer": {
      "type": "string"
    },
    "intent": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "operation": {
      "enum": [
        "protocol",
        "assess",
        "blueprint",
        "materialize",
        "inspect",
        "list"
      ],
      "type": "string"
    },
    "revenue_model": {
      "type": "string"
    },
    "trust_anchors_json": {
      "description": "JSON array of RSA-SHA256 public trust-anchor objects for this assessment.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `full_rapp_leviathan_agent.py` and embedded as the fenced Python below (sha256 5f9093cc6020d9e2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `full_rapp_leviathan_agent.py` first:

```bash
python3 full_rapp_leviathan_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 full_rapp_leviathan_agent.py   # or on stdin
python3 full_rapp_leviathan_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/full_rapp_leviathan_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/full_rapp_leviathan_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/full_rapp_leviathan/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Full RAPP Leviathan

Clean-room public protocol implementation for compiling a governed agent
business from intent.

A Full RAPP Leviathan is a governed operating system that closes the complete
loop:

    intent -> intelligence -> production -> evidence -> commerce -> memory

Every Full RAPP Leviathan has five required organs:

1. Identity
   Constitutional purpose, authority, ownership, policy, succession, and the
   public/private boundary.
2. Intelligence
   Brainstem runtimes, persistent state, memory, sessions, and trusted tools.
3. Production
   A repeatable foundry that turns use cases and trusted sources into isolated
   deployable capabilities.
4. Truth
   Twins, evaluations, receipts, limitations, recovery, and release gates.
5. Commerce
   Machine-readable discovery, access control, payment, distribution, and
   measured outcomes.

The protocol also requires five operating planes:

- control;
- private execution;
- memory continuity;
- evidence and recovery;
- public discovery and commerce.

RBox is the first declared private implementation. This public agent exposes
only the protocol, deterministic assessment, synthetic blueprints, and public
conformance bundles. It contains no customer data, PII, credentials, private
memory, proprietary orchestration, economics, deployment topology, or private
RBox implementation.

Actions
=======

protocol
    Return the complete public protocol.
assess
    Assess a supplied architecture JSON against the protocol.
blueprint
    Compile intent into a deterministic public-safe Leviathan blueprint.
materialize
    Write a public conformance bundle under ~/.rapp/leviathans/<slug>/.
inspect
    Read and reassess one materialized bundle.
list
    List materialized Leviathan protocol bundles.
"""

from __future__ import annotations

import hashlib
import ipaddress
import json
import os
import re
import tempfile
from copy import deepcopy
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/full_rapp_leviathan",
    "version": "1.0.1",
    "display_name": "FullRappLeviathan",
    "description": (
        "Compiles and assesses public-safe Full RAPP Leviathan blueprints "
        "across identity, intelligence, production, truth, and commerce."
    ),
    "author": "kody-w",
    "industry": "meta",
    "tags": [
        "leviathan",
        "protocol",
        "brainstem",
        "foundry",
        "evidence",
        "commerce",
        "x402",
        "enterprise",
    ],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "operation": "blueprint",
            "name": "agent-market-intelligence",
            "intent": (
                "Sell agent-ready market intelligence through a persistent "
                "Brainstem, private execution, evidence, and paid tool calls."
            ),
            "customer": "Marketing agencies",
        }
    },
}


PROTOCOL_SCHEMA = "rapp-full-leviathan/1"
BLUEPRINT_SCHEMA = "rapp-leviathan-blueprint/1"
ASSESSMENT_SCHEMA = "rapp-leviathan-assessment/1"
WORKSPACE = Path(
    os.environ.get(
        "RAPP_LEVIATHANS_ROOT",
        str(Path.home() / ".rapp" / "leviathans"),
    )
).expanduser()
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{2,63}\Z")
SENSITIVE = re.compile(
    r"(?i)(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"bearer\s+[A-Za-z0-9._-]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b|"
    r"\b\d{3}-\d{2}-\d{4}\b)"
)


ORGANS = {
    "identity": {
        "purpose": (
            "Bind purpose, authority, ownership, policy, succession, and the "
            "public/private boundary."
        ),
        "required_evidence": [
            "constitutional purpose",
            "named authority",
            "ownership and custody boundary",
            "data classification policy",
            "succession or shutdown path",
        ],
    },
    "intelligence": {
        "purpose": (
            "Operate persistent Brainstem intelligence with state, memory, "
            "sessions, trusted tools, and bounded model access."
        ),
        "required_evidence": [
            "durable runtime identity",
            "memory and session contract",
            "tool allowlist",
            "quota and model-cost boundary",
            "pause and recovery controls",
        ],
    },
    "production": {
        "purpose": (
            "Compile use cases and trusted sources into reproducible, isolated, "
            "deployable capabilities."
        ),
        "required_evidence": [
            "use-case contract",
            "source provenance",
            "repeatable build",
            "isolated deployment target",
            "rollback and retirement path",
        ],
    },
    "truth": {
        "purpose": (
            "Separate claims from evidence through twins, evaluations, "
            "receipts, limitations, recovery, and release gates."
        ),
        "required_evidence": [
            "acceptance tests",
            "independent evaluation boundary",
            "append-only or versioned receipts",
            "documented limitations",
            "release and recovery gate",
        ],
    },
    "commerce": {
        "purpose": (
            "Make capabilities discoverable, accessible, payable, distributable, "
            "and measurable by humans and agents."
        ),
        "required_evidence": [
            "machine-readable discovery",
            "access-control contract",
            "payment or subscription contract",
            "distribution channel",
            "measured customer outcome",
        ],
    },
}


PLANES = {
    "control": (
        "One authenticated plane for users and agents to inspect and operate "
        "the system without bypassing policy."
    ),
    "private-execution": (
        "A bounded runtime for private state, tools, credentials, and external "
        "actions."
    ),
    "memory-continuity": (
        "Durable organizational and session memory with explicit capture and "
        "recovery."
    ),
    "evidence-recovery": (
        "Independent evidence, receipts, rollback, restore, export, and "
        "transition."
    ),
    "public-discovery-commerce": (
        "Public-safe discovery, interfaces, access terms, payment, and "
        "distribution."
    ),
}

PLANE_EVIDENCE = {
    "control": [
        "authenticated control interface",
        "policy enforcement result",
    ],
    "private-execution": [
        "bounded runtime evidence",
        "secret and network boundary evidence",
    ],
    "memory-continuity": [
        "durable memory evidence",
        "restore or replay evidence",
    ],
    "evidence-recovery": [
        "independent evaluation evidence",
        "rollback or recovery evidence",
    ],
    "public-discovery-commerce": [
        "machine-readable discovery evidence",
        "access or payment evidence",
    ],
}

LOOP_STEPS = [
    "capture intent",
    "invoke Brainstem intelligence",
    "compile or select capability",
    "execute inside private policy",
    "evaluate and preserve evidence",
    "publish discovery and access terms",
    "settle payment or subscription",
    "measure outcome and update memory",
]

REQUIRED_KINDS = {
    "constitutional purpose": {"policy"},
    "named authority": {"policy"},
    "ownership and custody boundary": {"policy"},
    "data classification policy": {"policy"},
    "succession or shutdown path": {"runbook", "test"},
    "durable runtime identity": {"receipt", "measurement"},
    "memory and session contract": {"policy", "test"},
    "tool allowlist": {"policy", "test"},
    "quota and model-cost boundary": {"policy", "measurement"},
    "pause and recovery controls": {"runbook", "test"},
    "use-case contract": {"policy"},
    "source provenance": {"receipt"},
    "repeatable build": {"test", "receipt"},
    "isolated deployment target": {"test", "measurement"},
    "rollback and retirement path": {"runbook", "test"},
    "acceptance tests": {"test"},
    "independent evaluation boundary": {"policy", "receipt"},
    "append-only or versioned receipts": {"receipt", "test"},
    "documented limitations": {"policy"},
    "release and recovery gate": {"test", "runbook"},
    "machine-readable discovery": {"test", "measurement"},
    "access-control contract": {"policy", "test"},
    "payment or subscription contract": {"receipt", "policy"},
    "distribution channel": {"measurement", "receipt"},
    "measured customer outcome": {"measurement", "receipt"},
    "authenticated control interface": {"test", "measurement"},
    "policy enforcement result": {"test", "receipt"},
    "bounded runtime evidence": {"test", "measurement"},
    "secret and network boundary evidence": {"test", "measurement"},
    "durable memory evidence": {"test", "measurement"},
    "restore or replay evidence": {"test", "receipt"},
    "independent evaluation evidence": {"test", "receipt"},
    "rollback or recovery evidence": {"test", "receipt"},
    "machine-readable discovery evidence": {"test", "measurement"},
    "access or payment evidence": {"test", "receipt"},
    "capture intent": {"receipt"},
    "invoke Brainstem intelligence": {"receipt", "measurement"},
    "compile or select capability": {"receipt", "test"},
    "execute inside private policy": {"receipt", "test"},
    "evaluate and preserve evidence": {"receipt", "test"},
    "publish discovery and access terms": {"receipt", "test"},
    "settle payment or subscription": {"receipt"},
    "measure outcome and update memory": {"measurement", "receipt"},
}


PUBLIC_PRIVATE_BOUNDARY = {
    "public": [
        "protocol definitions and schemas",
        "machine-readable discovery contracts",
        "synthetic examples and conformance vectors",
        "public-safe agent and payment interfaces",
        "implementation-independent conformance tests",
    ],
    "private": [
        "customer data, PII, PHI, and production records",
        "credentials, wallet secrets, and provider account identifiers",
        "private prompts, memory, reasoning, and operator context",
        "proprietary orchestration, scoring, pricing, and economics",
        "deployment topology, customer connectors, and acceptance evidence",
    ],
}


PROTOCOL = {
    "schema": PROTOCOL_SCHEMA,
    "version": "1.0.0",
    "name": "Full RAPP Leviathan Protocol",
    "definition": (
        "A governed operating system that turns human intent into repeatable, "
        "evidence-bound, commercially accessible agent capability."
    ),
    "organs": ORGANS,
    "planes": PLANES,
    "boundary": PUBLIC_PRIVATE_BOUNDARY,
    "conformance": {
        "full": (
            "All five organs and all five planes are present with evidence and "
            "one governed end-to-end operating loop."
        ),
        "partial": (
            "At least one required organ or plane is missing, unproven, or "
            "disconnected."
        ),
        "not_implied": [
            "legal personhood",
            "certified isolation",
            "hardware attestation",
            "unsupervised consequential authority",
            "guaranteed outcomes",
        ],
    },
    "first_declared_private_implementation": "RBox",
}


class LeviathanError(ValueError):
    pass


def _exclusive_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(value, indent=2, sort_keys=True).encode() + b"\n"
    descriptor, temporary = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, path)
        os.unlink(temporary)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass


def _canonical(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n"
    ).encode()


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _text(
    value: Any,
    label: str,
    *,
    minimum: int = 1,
    maximum: int = 4000,
) -> str:
    if not isinstance(value, str):
        raise LeviathanError(f"{label} must be text")
    result = value.strip()
    if not minimum <= len(result) <= maximum:
        raise LeviathanError(
            f"{label} must be {minimum}-{maximum} characters"
        )
    return result


def _parse_ipv6(candidate: str):
    normalized = candidate.split("%", 1)[0]
    try:
        address = ipaddress.ip_address(normalized)
    except ValueError:
        return None
    return address if address.version == 6 else None


def _parse_legacy_ipv4_candidates(candidate: str):
    parts = candidate.lower().split(".")
    if not 1 <= len(parts) <= 4:
        return set()
    options = []
    for part in parts:
        try:
            if part.startswith("0x"):
                values = {int(part[2:], 16)}
            elif len(part) > 1 and part.startswith("0"):
                if not re.fullmatch(r"[0-9]+", part):
                    return set()
                values = {int(part, 10)}
                if re.fullmatch(r"0[0-7]+", part):
                    values.add(int(part, 8))
            elif re.fullmatch(r"[0-9]+", part):
                values = {int(part, 10)}
            else:
                return set()
        except ValueError:
            return set()
        options.append(values)

    limits = {
        1: (0xFFFFFFFF,),
        2: (0xFF, 0xFFFFFF),
        3: (0xFF, 0xFF, 0xFFFF),
        4: (0xFF, 0xFF, 0xFF, 0xFF),
    }[len(options)]
    combinations = [()]
    for values in options:
        combinations = [
            previous + (value,)
            for previous in combinations
            for value in values
        ]
    addresses = set()
    for values in combinations:
        if any(
            value > limit
            for value, limit in zip(values, limits)
        ):
            continue
        if len(values) == 1:
            packed = values[0]
        elif len(values) == 2:
            packed = (values[0] << 24) | values[1]
        elif len(values) == 3:
            packed = (
                (values[0] << 24)
                | (values[1] << 16)
                | values[2]
            )
        else:
            packed = (
                (values[0] << 24)
                | (values[1] << 16)
                | (values[2] << 8)
                | values[3]
            )
        addresses.add(ipaddress.ip_address(packed))
    return addresses


def _parse_legacy_ipv4(candidate: str):
    return next(
        iter(_parse_legacy_ipv4_candidates(candidate)),
        None,
    )


def _legacy_ipv4_addresses(value: str):
    pattern = re.compile(
        r"(?i)(?<![0-9a-z])"
        r"(?:0x[0-9a-f]+|[0-9]+)"
        r"(?:\.(?:0x[0-9a-f]+|[0-9]+)){0,3}"
        r"(?![0-9a-z])"
    )
    for match in pattern.finditer(value):
        candidate = match.group()
        addresses = _parse_legacy_ipv4_candidates(candidate)
        if (
            "." not in candidate
            and not candidate.lower().startswith("0x")
            and not any(
                int(address) >= (1 << 24)
                for address in addresses
            )
        ):
            continue
        for address in addresses:
            yield candidate, address


def _is_public_ip(address) -> bool:
    return bool(
        address.is_global
        and not address.is_private
        and not address.is_loopback
        and not address.is_link_local
        and not address.is_multicast
        and not address.is_reserved
        and not address.is_unspecified
        and not getattr(address, "is_site_local", False)
    )


def _validate_public_dns_hostname(hostname: str, label: str) -> None:
    if (
        len(hostname) > 253
        or hostname.endswith(".")
        or "." not in hostname
        or hostname == "localhost"
        or hostname.endswith((".local", ".internal", ".lan", ".home"))
        or hostname == "home.arpa"
        or hostname.endswith(".home.arpa")
        or _parse_legacy_ipv4(hostname) is not None
    ):
        raise LeviathanError(f"{label} contains an internal hostname")
    for part in hostname.split("."):
        if not re.fullmatch(
            r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",
            part,
        ):
            raise LeviathanError(
                f"{label} contains an invalid public hostname"
            )


def _ipv6_addresses(value: str):
    seen = set()
    pattern = re.compile(
        r"(?i)[0-9a-f:.]+(?:%[0-9a-z_.-]+)?"
    )
    for match in pattern.finditer(value):
        raw = match.group()
        bracketed = (
            match.start() > 0
            and match.end() < len(value)
            and value[match.start() - 1] == "["
            and value[match.end()] == "]"
        )
        standalone_unspecified = (
            raw == "::"
            and (
                match.start() == 0
                or not (
                    value[match.start() - 1].isalnum()
                    or value[match.start() - 1] == "_"
                )
            )
            and (
                match.end() == len(value)
                or not (
                    value[match.end()].isalnum()
                    or value[match.end()] == "_"
                )
            )
        )
        if (
            raw.count(":") < 2
            or (
                not re.search(r"[0-9a-f]", raw, re.I)
                and not bracketed
                and not standalone_unspecified
            )
        ):
            continue
        trimmed = raw.rstrip(".,!?")
        full = _parse_ipv6(trimmed)
        embedded = (
            match.start() > 0
            and (
                value[match.start() - 1].isalnum()
                or value[match.start() - 1] == "_"
            )
        )
        if full is not None and not embedded:
            key = str(full)
            if key not in seen:
                seen.add(key)
                yield full
            continue

        boundaries = {0, len(trimmed)}
        for index, character in enumerate(trimmed):
            if character == ":":
                boundaries.update({index, index + 1})
        forms = set()
        ordered = sorted(boundaries)
        for position, start in enumerate(ordered):
            for end in ordered[position + 1:position + 22]:
                if end - start > 80:
                    break
                fragment = trimmed[start:end]
                forms.update({
                    fragment,
                    fragment.lstrip(":"),
                    fragment.rstrip(":"),
                    fragment.strip(":"),
                })
        for candidate in forms:
            if candidate.count(":") < 2:
                continue
            lowered = candidate.lower()
            if (
                not any(character.isdigit() for character in candidate)
                and not lowered.startswith(("fc", "fd", "fe"))
            ):
                continue
            address = _parse_ipv6(candidate)
            if address is None:
                continue
            key = str(address)
            if key not in seen:
                seen.add(key)
                yield address


def _public_text(
    value: Any,
    label: str,
    maximum: int,
    *,
    scan_ip_literals: bool = True,
) -> str:
    result = _text(value, label, maximum=maximum)
    if SENSITIVE.search(result):
        raise LeviathanError(
            f"{label} contains credential or personal-data patterns"
        )
    if (
        re.search(
            r"(?i)(?:file://|/Users/|/home/|[A-Z]:\\Users\\|"
            r"\b(?:localhost|[a-z0-9-]+\.(?:local|internal|lan|home))\b)",
            result,
        )
    ):
        raise LeviathanError(f"{label} contains private topology")
    if scan_ip_literals:
        for candidate in re.findall(
            r"(?<![0-9])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9])",
            result,
        ):
            try:
                address = ipaddress.ip_address(candidate)
            except ValueError:
                continue
            if not _is_public_ip(address):
                raise LeviathanError(f"{label} contains private topology")
        for candidate, address in _legacy_ipv4_addresses(result):
            if candidate == str(address):
                continue
            if not _is_public_ip(address):
                raise LeviathanError(f"{label} contains private topology")
        for address in _ipv6_addresses(result):
            if not _is_public_ip(address):
                raise LeviathanError(f"{label} contains private topology")
    return result


def _public_surface(value: Any, label: str) -> str:
    result = _public_text(
        value,
        label,
        2000,
        scan_ip_literals=False,
    )
    if result.startswith("urn:rapp:surface:") and re.fullmatch(
        r"urn:rapp:surface:[a-z0-9][a-z0-9._-]{2,127}",
        result,
    ):
        return result
    if not result.lower().startswith(("http://", "https://")):
        raise LeviathanError(
            f"{label} must be a public HTTPS URL or RAPP surface URN"
        )
    if "\\" in result or any(
        ord(character) < 32 or ord(character) == 127
        for character in result
    ):
        raise LeviathanError(
            f"{label} URL cannot contain controls or backslashes"
        )
    parsed = urlsplit(result)
    if parsed.scheme != "https" or not parsed.hostname:
        raise LeviathanError(f"{label} must use a public HTTPS URL")
    if (
        "@" in parsed.netloc
        or "?" in result
        or "#" in result
        or parsed.netloc.endswith(":")
    ):
        raise LeviathanError(
            f"{label} URL contains an empty or forbidden component"
        )
    authority = parsed.netloc
    if authority.startswith("[") and not re.fullmatch(
        r"\[[0-9a-fA-F:.]+\](?::[0-9]+)?",
        authority,
    ):
        raise LeviathanError(
            f"{label} URL contains an unsupported bracketed host"
        )
    if "%" in parsed.netloc:
        raise LeviathanError(
            f"{label} URL hostname cannot contain percent escapes"
        )
    try:
        parsed.netloc.encode("ascii")
    except UnicodeEncodeError as error:
        raise LeviathanError(
            f"{label} URL authority must use ASCII or punycode"
        ) from error
    try:
        parsed.port
    except ValueError as error:
        raise LeviathanError(
            f"{label} URL contains an invalid port"
        ) from error
    if (
        parsed.username
        or parsed.password
        or parsed.query
        or parsed.fragment
    ):
        raise LeviathanError(
            f"{label} URL cannot contain userinfo, query, or fragment"
        )
    hostname = parsed.hostname.lower()
    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        address = None
    if address is not None:
        if not _is_public_ip(address):
            raise LeviathanError(
                f"{label} contains a non-public IP address"
            )
        return result
    if _parse_legacy_ipv4(hostname) is not None:
        raise LeviathanError(f"{label} contains a numeric private host")
    if re.fullmatch(r"(?:0x[0-9a-f]+|[0-9.]+)", hostname):
        raise LeviathanError(f"{label} contains a numeric private host")
    _validate_public_dns_hostname(hostname, label)
    return result


def _public_reference(value: Any, label: str) -> str:
    result = _public_text(
        value,
        label,
        2000,
        scan_ip_literals=False,
    )
    if re.fullmatch(r"urn:sha256:[0-9a-f]{64}", result):
        return result
    return _public_surface(result, label)


def _public_verifier(value: Any) -> str:
    result = _public_text(
        value,
        "verifier",
        1000,
        scan_ip_literals=False,
    )
    if re.fullmatch(r"did:key:[A-Za-z0-9._-]+", result):
        return result
    if re.fullmatch(r"did:web:[A-Za-z0-9.-]+", result):
        hostname = result.removeprefix("did:web:")
        _validate_public_dns_hostname(hostname.lower(), "verifier")
        return result
    return _public_surface(result, "verifier")


def _slug(value: str) -> str:
    result = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    result = result[:64].rstrip("-")
    if not SLUG.fullmatch(result):
        raise LeviathanError("name cannot produce a valid Leviathan slug")
    return result


def _object(value: Any, label: str) -> dict[str, Any]:
    if isinstance(value, dict):
        return deepcopy(value)
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except ValueError as error:
            raise LeviathanError(f"{label} is malformed JSON") from error
        if isinstance(parsed, dict):
            return parsed
    raise LeviathanError(f"{label} must be an object")


def _atomic_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            json.dump(value, handle, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass


def _workspace(slug: str) -> Path:
    return WORKSPACE / slug


def _default_organ(
    organ: str,
) -> dict[str, Any]:
    patterns = {
        "identity": [
            "Define the operator, customer, owner, and authority boundaries.",
            "Classify public protocol separately from private implementation.",
            "Document shutdown, succession, and customer exit.",
        ],
        "intelligence": [
            "Provide one durable Brainstem identity per governed instance.",
            "Persist session and organizational memory.",
            "Expose typed, allowlisted tools with quotas and pause controls.",
        ],
        "production": [
            "Accept a use case or trusted library source.",
            "Generate a reproducible capability bundle.",
            "Deploy to a bounded private runtime with rollback.",
        ],
        "truth": [
            "Test the promised workflow against synthetic fixtures.",
            "Keep evaluation authority outside the builder's control.",
            "Bind claims to receipts, limitations, and recovery evidence.",
        ],
        "commerce": [
            "Publish agent cards, OpenAPI, and machine-readable pricing.",
            "Gate valuable calls with subscription or agent-native payment.",
            "Measure accepted outcomes and direct provider cost.",
        ],
    }
    return {
        "status": "planned",
        "purpose": ORGANS[organ]["purpose"],
        "design": patterns[organ],
        "evidence_required": ORGANS[organ]["required_evidence"],
        "evidence": {},
    }


def _default_plane(plane: str) -> dict[str, Any]:
    return {
        "status": "planned",
        "purpose": PLANES[plane],
        "endpoint_or_surface": None,
        "evidence_required": PLANE_EVIDENCE[plane],
        "evidence": {},
    }


def blueprint(
    *,
    name: str,
    intent: str,
    customer: str,
    revenue_model: str = "subscription plus paid agent calls",
) -> dict[str, Any]:
    name = _public_text(name, "name", 120)
    intent = _public_text(intent, "intent", 4000)
    if len(intent) < 20:
        raise LeviathanError("intent must be 20-4000 characters")
    customer = _public_text(customer, "customer", 1000)
    revenue_model = _public_text(
        revenue_model,
        "revenue model",
        1000,
    )
    slug = _slug(name)
    value = {
        "schema": BLUEPRINT_SCHEMA,
        "protocol": {
            "schema": PROTOCOL_SCHEMA,
            "version": PROTOCOL["version"],
        },
        "id": f"leviathan:{slug}",
        "name": name,
        "slug": slug,
        "intent": intent,
        "customer": customer,
        "revenue_model": revenue_model,
        "classification": "public-safe-blueprint",
        "organs": {
            organ: _default_organ(organ)
            for organ in ORGANS
        },
        "planes": {
            plane: _default_plane(plane)
            for plane in PLANES
        },
        "end_to_end_loop": LOOP_STEPS,
        "loop_evidence": {},
        "boundary": deepcopy(PUBLIC_PRIVATE_BOUNDARY),
    }
    value["sha256"] = _digest(value)
    return value


def _evidence_valid(
    value: Any,
    *,
    allowed_kinds: set[str],
    subject: str,
    claim: str,
) -> bool:
    return (
        isinstance(value, dict)
        and set(value) == {
            "schema",
            "kind",
            "subject",
            "claim",
            "reference",
            "artifact_sha256",
            "verifier",
            "signature_hex",
            "independent",
        }
        and value.get("schema") == "rapp-evidence-ref/1"
        and value.get("kind") in allowed_kinds
        and value.get("subject") == subject
        and value.get("claim") == claim
        and isinstance(value.get("reference"), str)
        and bool(value["reference"].strip())
        and value["reference"] == value["reference"].strip()
        and _is_public_reference(value["reference"])
        and isinstance(value.get("artifact_sha256"), str)
        and bool(re.fullmatch(r"[0-9a-f]{64}", value["artifact_sha256"]))
        and (
            not value["reference"].startswith("urn:sha256:")
            or value["reference"].removeprefix("urn:sha256:")
            == value["artifact_sha256"]
        )
        and isinstance(value.get("verifier"), str)
        and _is_public_verifier(value["verifier"])
        and isinstance(value.get("signature_hex"), str)
        and bool(
            re.fullmatch(r"[0-9a-f]+", value["signature_hex"])
        )
        and value.get("independent") is True
    )


def _is_public_reference(value: str) -> bool:
    try:
        _public_reference(value, "evidence reference")
    except LeviathanError:
        return False
    return True


def _is_public_verifier(value: str) -> bool:
    try:
        _public_verifier(value)
    except LeviathanError:
        return False
    return True


def _evidence_proven(
    value: Any,
    *,
    allowed_kinds: set[str],
    trust_anchors: dict[str, dict[str, Any]],
    subject: str,
    claim: str,
) -> bool:
    if not _evidence_valid(
        value,
        allowed_kinds=allowed_kinds,
        subject=subject,
        claim=claim,
    ):
        return False
    anchor = trust_anchors.get(value["verifier"])
    return bool(anchor and _verify_evidence_signature(value, anchor))


def _evidence_message(value: dict[str, Any]) -> bytes:
    return _canonical({
        "schema": value["schema"],
        "kind": value["kind"],
        "subject": value["subject"],
        "claim": value["claim"],
        "reference": value["reference"],
        "artifact_sha256": value["artifact_sha256"],
        "verifier": value["verifier"],
        "independent": value["independent"],
    })


def _validate_trust_anchor(value: Any) -> dict[str, Any]:
    if (
        not isinstance(value, dict)
        or set(value)
        != {
            "schema",
            "id",
            "algorithm",
            "modulus_hex",
            "exponent",
        }
        or value.get("schema") != "rapp-trust-anchor/1"
        or value.get("algorithm") != "rsa-sha256"
        or not isinstance(value.get("id"), str)
        or _public_verifier(value["id"]) != value["id"]
        or not isinstance(value.get("modulus_hex"), str)
        or not re.fullmatch(r"[0-9a-f]{512,}", value["modulus_hex"])
        or not isinstance(value.get("exponent"), int)
        or value["exponent"] != 65537
    ):
        raise LeviathanError("trust anchor is invalid")
    if int(value["modulus_hex"], 16).bit_length() < 2048:
        raise LeviathanError("trust anchor modulus is too small")
    return value


def _verify_evidence_signature(
    evidence: dict[str, Any],
    anchor: dict[str, Any],
) -> bool:
    try:
        modulus = int(anchor["modulus_hex"], 16)
        exponent = int(anchor["exponent"])
        signature = int(evidence["signature_hex"], 16)
    except (KeyError, TypeError, ValueError):
        return False
    width = (modulus.bit_length() + 7) // 8
    if signature >= modulus or width < 62:
        return False
    encoded = pow(signature, exponent, modulus).to_bytes(width, "big")
    digest = hashlib.sha256(_evidence_message(evidence)).digest()
    digest_info = bytes.fromhex(
        "3031300d060960864801650304020105000420"
    ) + digest
    padding_length = width - len(digest_info) - 3
    if padding_length < 8:
        return False
    expected = (
        b"\x00\x01"
        + b"\xff" * padding_length
        + b"\x00"
        + digest_info
    )
    return encoded == expected


def _required_evidence(
    value: Any,
    required: list[str],
    trust_anchors: dict[str, dict[str, Any]],
    subject: str,
) -> tuple[bool, list[str]]:
    if not isinstance(value, dict):
        return False, list(required)
    missing = [
        item
        for item in required
        if not _evidence_proven(
            value.get(item),
            allowed_kinds=REQUIRED_KINDS[item],
            trust_anchors=trust_anchors,
            subject=subject,
            claim=item,
        )
    ]
    return not missing, missing


def _validate_blueprint(value: dict[str, Any]) -> dict[str, Any]:
    required_root = {
        "schema",
        "protocol",
        "id",
        "name",
        "slug",
        "intent",
        "customer",
        "revenue_model",
        "classification",
        "organs",
        "planes",
        "end_to_end_loop",
        "loop_evidence",
        "boundary",
        "sha256",
    }
    if set(value) != required_root:
        raise LeviathanError("blueprint fields are invalid")
    if value.get("schema") != BLUEPRINT_SCHEMA:
        raise LeviathanError("blueprint identity is invalid")
    protocol = value.get("protocol")
    if protocol != {
        "schema": PROTOCOL_SCHEMA,
        "version": PROTOCOL["version"],
    }:
        raise LeviathanError("blueprint protocol identity is invalid")
    slug = value.get("slug")
    if not isinstance(slug, str) or not SLUG.fullmatch(slug):
        raise LeviathanError("blueprint slug is invalid")
    if value.get("id") != f"leviathan:{slug}":
        raise LeviathanError("blueprint id is invalid")
    _public_text(value.get("name"), "name", 120)
    _public_text(value.get("intent"), "intent", 4000)
    _public_text(value.get("customer"), "customer", 1000)
    _public_text(
        value.get("revenue_model"),
        "revenue model",
        1000,
    )
    if value.get("classification") != "public-safe-blueprint":
        raise LeviathanError("blueprint classification is invalid")
    organs = value.get("organs")
    if not isinstance(organs, dict) or set(organs) != set(ORGANS):
        raise LeviathanError("blueprint organs are invalid")
    for name, item in organs.items():
        if (
            not isinstance(item, dict)
            or set(item)
            != {
                "status",
                "purpose",
                "design",
                "evidence_required",
                "evidence",
            }
            or item.get("status")
            not in {"planned", "implemented", "proven"}
            or item.get("purpose") != ORGANS[name]["purpose"]
            or item.get("evidence_required")
            != ORGANS[name]["required_evidence"]
            or not isinstance(item.get("design"), list)
            or not all(
                isinstance(line, str)
                and bool(_public_text(line, f"{name} design", 1000))
                for line in item["design"]
            )
            or not isinstance(item.get("evidence"), dict)
            or not set(item["evidence"]) <= set(
                ORGANS[name]["required_evidence"]
            )
            or not all(
                _evidence_valid(
                    record,
                    allowed_kinds=REQUIRED_KINDS[label],
                    subject=value["id"],
                    claim=label,
                )
                for label, record in item["evidence"].items()
            )
        ):
            raise LeviathanError(f"{name} organ is invalid")
    planes = value.get("planes")
    if not isinstance(planes, dict) or set(planes) != set(PLANES):
        raise LeviathanError("blueprint planes are invalid")
    for name, item in planes.items():
        if (
            not isinstance(item, dict)
            or set(item)
            != {
                "status",
                "purpose",
                "endpoint_or_surface",
                "evidence_required",
                "evidence",
            }
            or item.get("status")
            not in {"planned", "implemented", "proven"}
            or item.get("purpose") != PLANES[name]
            or (
                item.get("endpoint_or_surface") is not None
                and (
                    not isinstance(item["endpoint_or_surface"], str)
                    or not _public_surface(
                        item["endpoint_or_surface"],
                        f"{name} endpoint",
                    )
                )
            )
            or item.get("evidence_required") != PLANE_EVIDENCE[name]
            or not isinstance(item.get("evidence"), dict)
            or not set(item["evidence"]) <= set(PLANE_EVIDENCE[name])
            or not all(
                _evidence_valid(
                    record,
                    allowed_kinds=REQUIRED_KINDS[label],
                    subject=value["id"],
                    claim=label,
                )
                for label, record in item["evidence"].items()
            )
        ):
            raise LeviathanError(f"{name} plane is invalid")
    if value.get("end_to_end_loop") != LOOP_STEPS:
        raise LeviathanError("blueprint end-to-end loop is invalid")
    if (
        not isinstance(value.get("loop_evidence"), dict)
        or not set(value["loop_evidence"]) <= set(LOOP_STEPS)
        or not all(
            _evidence_valid(
                record,
                allowed_kinds=REQUIRED_KINDS[label],
                subject=value["id"],
                claim=label,
            )
            for label, record in value["loop_evidence"].items()
        )
    ):
        raise LeviathanError("blueprint loop evidence is invalid")
    if value.get("boundary") != PUBLIC_PRIVATE_BOUNDARY:
        raise LeviathanError("blueprint public/private boundary is invalid")
    stable = {key: item for key, item in value.items() if key != "sha256"}
    if value.get("sha256") != _digest(stable):
        raise LeviathanError("blueprint digest is invalid")
    return value


def assess(
    value: dict[str, Any],
    trust_anchors: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    _validate_blueprint(value)
    anchors = {
        anchor["id"]: anchor
        for anchor in (
            _validate_trust_anchor(item)
            for item in (trust_anchors or [])
        )
    }
    organs = value.get("organs")
    planes = value.get("planes")
    if not isinstance(organs, dict) or not isinstance(planes, dict):
        raise LeviathanError(
            "architecture must contain organs and planes objects"
        )
    organ_results = {}
    for name in ORGANS:
        item = organs.get(name)
        present = isinstance(item, dict) and item.get("status") in {
            "implemented",
            "proven",
        }
        proven_evidence, missing_evidence = _required_evidence(
            item.get("evidence"),
            ORGANS[name]["required_evidence"],
            anchors,
            value["id"],
        )
        proven = present and proven_evidence
        organ_results[name] = {
            "present": present,
            "proven": proven,
            "missing_evidence": (
                []
                if proven
                else missing_evidence
                or ORGANS[name]["required_evidence"]
            ),
        }
    plane_results = {}
    for name in PLANES:
        item = planes.get(name)
        present = (
            isinstance(item, dict)
            and item.get("status") in {"implemented", "proven"}
            and isinstance(item.get("endpoint_or_surface"), str)
            and bool(item["endpoint_or_surface"])
        )
        proven_evidence, missing_evidence = _required_evidence(
            item.get("evidence"),
            PLANE_EVIDENCE[name],
            anchors,
            value["id"],
        )
        plane_results[name] = {
            "present": present,
            "proven": present and proven_evidence,
            "missing_evidence": (
                []
                if present and proven_evidence
                else missing_evidence or PLANE_EVIDENCE[name]
            ),
        }
    missing_organs = [
        name
        for name, result in organ_results.items()
        if not result["proven"]
    ]
    missing_planes = [
        name
        for name, result in plane_results.items()
        if not result["proven"]
    ]
    loop_proven, missing_loop = _required_evidence(
        value.get("loop_evidence"),
        LOOP_STEPS,
        anchors,
        value["id"],
    )
    full = not missing_organs and not missing_planes and loop_proven
    return {
        "schema": ASSESSMENT_SCHEMA,
        "protocol_version": PROTOCOL["version"],
        "classification": "full" if full else "partial",
        "full_leviathan": full,
        "organs": organ_results,
        "planes": plane_results,
        "missing_organs": missing_organs,
        "missing_planes": missing_planes,
        "loop_proven": loop_proven,
        "missing_loop_evidence": missing_loop,
        "trust_anchors": sorted(anchors),
        "conformance_basis": (
            "trusted-independent-evidence"
            if anchors
            else "no-trust-anchors"
        ),
        "limitations": PROTOCOL["conformance"]["not_implied"],
    }


def _read_blueprint(slug: str) -> dict[str, Any]:
    path = _workspace(slug) / "leviathan.json"
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise LeviathanError("materialized Leviathan was not found") from error
    except (OSError, UnicodeError, ValueError) as error:
        raise LeviathanError(
            f"cannot read materialized Leviathan: {error}"
        ) from error
    return _validate_blueprint(value)


def materialize(value: dict[str, Any]) -> dict[str, Any]:
    _validate_blueprint(value)
    slug = value["slug"]
    workspace = _workspace(slug)
    workspace.mkdir(parents=True, exist_ok=True)
    path = workspace / "leviathan.json"
    try:
        _exclusive_json(path, value)
    except FileExistsError:
        current = _read_blueprint(slug)
        if current != value:
            raise LeviathanError(
                "materialized Leviathan already exists with drift"
            )
    protocol_path = workspace / "protocol.json"
    _atomic_json(protocol_path, PROTOCOL)
    readme = (
        f"# {value['name']}\n\n"
        f"Protocol: `{PROTOCOL_SCHEMA}` version `{PROTOCOL['version']}`\n\n"
        f"Intent: {value['intent']}\n\n"
        f"Customer: {value['customer']}\n\n"
        "This is a public-safe protocol blueprint. It is not a production "
        "deployment and contains no private implementation or customer data.\n"
    )
    (workspace / "README.md").write_text(readme, encoding="utf-8")
    return {
        "workspace": str(workspace),
        "blueprint": str(path),
        "protocol": str(protocol_path),
        "sha256": value["sha256"],
    }


class FullRappLeviathanAgent(BasicAgent):
    def __init__(self):
        self.name = "FullRappLeviathan"
        self.metadata = {
            "name": self.name,
            "description": (
                "Compile and assess Full RAPP Leviathan protocol blueprints. "
                "Use for governed agent businesses with Brainstem intelligence, "
                "private execution, evidence, memory, and commerce."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "protocol",
                            "assess",
                            "blueprint",
                            "materialize",
                            "inspect",
                            "list",
                        ],
                    },
                    "name": {"type": "string"},
                    "intent": {"type": "string"},
                    "customer": {"type": "string"},
                    "revenue_model": {"type": "string"},
                    "architecture_json": {"type": "string"},
                    "blueprint_json": {"type": "string"},
                    "trust_anchors_json": {
                        "type": "string",
                        "description": (
                            "JSON array of RSA-SHA256 public trust-anchor "
                            "objects for this assessment."
                        ),
                    },
                },
                "required": ["operation"],
                "additionalProperties": False,
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(
        self,
        operation="protocol",
        name="",
        intent="",
        customer="",
        revenue_model="subscription plus paid agent calls",
        architecture_json="",
        blueprint_json="",
        trust_anchors_json="",
        **kwargs,
    ):
        try:
            trust_anchors = []
            if trust_anchors_json:
                trust_anchors = json.loads(trust_anchors_json)
                if (
                    not isinstance(trust_anchors, list)
                    or not all(
                        isinstance(item, dict)
                        for item in trust_anchors
                    )
                ):
                    raise LeviathanError(
                        "trust_anchors_json must contain an object array"
                    )
            if operation == "protocol":
                result: Any = PROTOCOL
            elif operation == "assess":
                result = assess(
                    _object(architecture_json, "architecture_json"),
                    trust_anchors,
                )
            elif operation == "blueprint":
                result = blueprint(
                    name=name,
                    intent=intent,
                    customer=customer,
                    revenue_model=revenue_model,
                )
            elif operation == "materialize":
                value = (
                    _object(blueprint_json, "blueprint_json")
                    if blueprint_json
                    else blueprint(
                        name=name,
                        intent=intent,
                        customer=customer,
                        revenue_model=revenue_model,
                    )
                )
                result = materialize(value)
            elif operation == "inspect":
                value = _read_blueprint(_slug(name))
                result = {
                    "blueprint": value,
                    "assessment": assess(value, trust_anchors),
                }
            elif operation == "list":
                result = []
                if WORKSPACE.exists():
                    for path in sorted(WORKSPACE.iterdir()):
                        if not path.is_dir():
                            continue
                        try:
                            value = _read_blueprint(path.name)
                        except LeviathanError:
                            continue
                        result.append({
                            "slug": value["slug"],
                            "name": value["name"],
                            "sha256": value["sha256"],
                            "workspace": str(path),
                        })
            else:
                raise LeviathanError("unsupported operation")
            return json.dumps({
                "status": "ok",
                "operation": operation,
                "result": result,
            }, indent=2)
        except (LeviathanError, OSError, UnicodeError, ValueError) as error:
            return json.dumps({
                "status": "error",
                "operation": operation,
                "error": str(error),
            })


if __name__ == "__main__":
    agent = FullRappLeviathanAgent()
    print(agent.perform(operation="protocol"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/6S655LkypUm+Cpl9xc5uCS04m6PLXRAIxDQzTEadEBrIBBtvc++yKy6usjumc2yygIc7sePH/l9bvUfP8Tb+hzmH/72QzNk51+OH378IcuXdK7GtRr6a5gburFq8y9xn32JlyVfli/i1rZfbMayvmj5XsXrM+6/jPOwDunQfknaLR/nql+Xv35xl/xLMcxfymHP5z6/BJR5v35JtqXq8w9ZX45qfX5h57jqlzXvvlzL8ratrllp/uMls9rjNf+Sv/J0+1Dnxy/XftnXj13eDfP546de6dB1+Zzmf720z19xN7b58sPf/v1//fhDdT3/8Lf/+CFtL92v03yobsfj+LPizIdG17I27svr+3he1uiv9zGfL827ayjLiy/f3v709/7Lt58lb4sff3kdrhnxh4r/9vcffjLF33/41YQ+7vLr22/GPk7br78fTbdlHa7j/H58zve83/J/dEOWt9fHZUt+9tOXsd2WL2Nc/WTiNG7b5TfL4zl9Vmuertuc/6NePjX9zYSfHffdr+t8qfWPuE+vYFm+O+N//I/miOdy+Tb057/9evH5q7c/iPvyb1/+/X/99ntVfGfH38n4npyPaX9thzhb/vTH9X/+4/prnz/9cfTTYcP6pVo+4vISkf9W2o9f2mpZ//z9hVe8f6y9HPBPJH/u+4vkyyndj1+yKv1nAj9+PrKo+pohvz3z95d8R9Kf//b9qVfuXVn6cz4I8zzM/0Lxv//wR7t+6a6RKwn79crjKyG/DEl9BdoVcnN8XlHy31HxcsTPOfTl3/7ty6/T6Duaz/mytevfvjD9eXndsk3H5Eztt/Py9o9Cv1awfyHykvZ1zj+xwT++nu1Pf0inHz+k/37w7z/8+cfvy/ltPH3HXf/1WX5O2H99nJ+n/bNA/6hMH7/+iabfqtTXf/7JnJ9r1k8P/2Teb2vYb97+z2zQXf1hruK2eufftcIeX6e/jPBfePO3te/HXxv3Jz/+E+MUv6ub35+Wt1eO/VeO+O8447/rkP8dp/zvO+aflZh/EYW/ctSfPp3y33DuVSLHyzv/0rH/mPM4+8cvpv3H0m7lnz4s+Od/pc5/fP9Qv02qr5v8+M+mfq0TXf517req8XXJb9P7ezXgP//r43/0mH+d2r/vmt8i0jdt9WExnPDX/HXJWP70z2r/R1cZr7L/0VWWYV7z7E+/rL0K2ZxV85/+/M9Wf9vto9l9CPlrtfzjc/6/mP4ZllefqK7o+uez/ggX/rve/9Tj0/n/fH3+SvNx/V3H+/+t81ef/PWClnmf/ek//rW4C7xdUfpzhP37T+//68f/at3H2X697uv7f71uecYITvxmx28j//XaY5ibZYzTz42Xdf608p//xbL//ENuL/n3wvi7yOOHrV+2cfyMxl8y4g8FeM6vJtt/xXvZ1o3L92x+nXKN1+2j31/PQ/MbvPrLpF/t8rdftvzu1K9u/pj39el3k/7zxyuVso/qjPxK328R96ffHvXHL+bj24PbV+lVar+9eR8e+nz+81VVvuTfic//g9N/ivn/b4BvYr4GwufL7yPhP//8w3/++FG7rxqYfsj5iXf9jjL+/frDtXnc/2Uehu7LuCVtlf7CIz+YW/5RXL9WxI9SlX5S0aovv8S/o5R/73/ilF+Keei+tci/fmzBfJeuVsuvZXw78iV4OT956DXnArTt8EFR12f+uXObr1f+t8Mw/u3v39r8122+/OV//oa4frxfx8i+nv7j7SfW+vH8E1f9eP7KYT+kCZcm53c1fV4hUFR7fvl82qr5Q9u5jPvlUwn4r1/kj3Cr1vNTI+6y9vXySZbj9rLpPF5nuEjyJ8m/Zv34ZTj6fF6e1Xjx6+Gy+DW0bGl6me6TYH/Q6evEn9K+ugT8iYYnw9Zn8XxeZkWufX914s/Zv7D4ebs06vKLJl12Xa4O9GGkj1j8FW1fvm64fNvxo11eR1uHoV0u+ehfv1g/W/BTOnOdf8zjNU7ajzuFS5PLXp9u+siE5ct2lZI0/vDXr+Utw3aZevlwz3D5fGgvHbJPeVk+tsP5KS2Nxzi54mqt8o+9sb9+cebLXp/TnKP60DH/qJqfgXi9zHmaX7T7kwV21fqr4Y94+nYlMedXaF86ldeOH1Lxv17O+er5T8F6fFGFPv/LRwP71CKrlp/Xf7rjs+nMQ3tZMT4/EuGDJF5JVSXf7kKubT5FdddG22dgbOsVXZ/b/b13rrD9OZnidhl+CqBv4fRLzI9tfGXOZzz95adN/6+P5z/cv3yOfvXgTy3xiqnP0Z9D/Ovhvx7lq5Svif3z+X57Y/Oxq80Or4+M/Mi0opovLpnlaRt/HOknFX5bDS4PPa/53yR/vfHIXx+hfvHhoW/PT1E/nf6y25W6c1f1l/k+5v+M264wPPtr6sfoL/dWXx34Vfjf++ucH1c/H1T9S3KFXXvZ94v8M91dLvzzM9L+kl0B+uMXS5Z//JJe6n9k5mX6n2+y/t7/FP6XbtdYvl7pdOVz+swvx8bfrrguyUNXpcuP34L0Q9MrM65sHcqPBJ5/EffVcr+1zWfR+1p4/97/29efj7Gf+fRn6bK/dpBfF7ffl+BL0je6/LmC+Xr5F3/5aM9t9VF6f0V3vygP07hc8VkDfmP+S8wvoPpT0k9Xit/K52dyxr9z0ldd/rLExa8gwi9OuoT+mvp9ivWvAnfF30/H+KPjvly/Lyf9v+Bf5wunge1PYhfw//7AX/8TvKT+xDm+GSnOvgX0t6vPoc9/TWWyb5KvhZ9o/XOVdj39dtL3rkm/hdLH1WOV5v2S//C3/ir/P35Cuu/dVH5cSsbz9fESvHzcacZZVn0t9FetvLL5o3798LfiCrj8x4/bk5+H/uOPFxMfg+s5fmz0UVL68qNn/5bJfnfKT5H+3Y9f/fndT18P9Z0PP6ONj68X6ex++Nu//3z1cx35q91/+JVy1/OvjPvDjz/RxE9LLusFaP+4y28I7Xf1+OOt1se0316Ffw3xj0utL0PxxX4wf3ncmAtE/xRxnzL+8lXGtzuw5RO4rB/V6pey8+H03ynwqePX/v5hgF+s8stpvgr80PUq2OvXy+n/+OEKh/ij6nw8X2b7mPJV2Tme/3JV3G0F4b9C14bX+z8+K+X17f/5etcPFleM/eMjF/7R/irKPmZ+ZQfXVLygIRpNUwJCoIzOESxPaYjIyCyDCYxC8xTG6QQiEhRNEoRIijShU6RAYjjPErTIi0ve1yb8j4+SX33snqRQARM0TBV5TicIghIQlUMFShNkERM5iuQZBUFQ8svS5gLV34709Qgf9hqvVpbP+4fBrgAvv0VeQmDXzBu2yMzXHw4EYJoMksSetbJ4Y2JZt+/7cm9svTMbalOaVkiVTDJC5IIMQJKqqI7LTKtunMzyJRuHnbMhYREq9NEj8TyRB8C0phqlALgRa/ngCvuWeR78+bdwi3IH6R3EepC5Yk45CxZ1kd1tZyqugPc0ln2FPhgL62bBPts8gXWuPg2torWN906vvaP+Q7MjvqUtm3JhKjA9X8tdnQTRABCUt1FCyEsbDM9vo7t1wRLo2QBcPlQ+6yiaXk/ByDcScO4+9jxdhzWoJ44EHhDE9uhmyTQ9Vz4N7RcVnFHEl4B/D1KTROf7m7cjWlZavYfptGDOk87Q4piBbvPf2BzGbA/QOduLnO7BQQxI7JG5gDYNxCYGJUGZPEE6kSgWLKlXc6hSEyM9iDpcl0dBdDGp2RlXeK90nwJM5LPDXSAUNGZSJbYdVnRCLd9KNBeD7CZKOJouC77sAKZut1BRXJjmfdd+U4Fh0zeJsrayV0V9cksTm4CIn3C9ZFXQg6cluQLUHZjDV1/5yTYahOeBxcRPkOoSiOpUKqjeImeJRHMj1WZvyFO3fcXDtzI4HBA7ubzSMGvqFXV4bbNNnvjaheFTop/irSW8o3AI4m62XesdwdbEM7eFKgvzup+/FoEESoVaofFtYS3BBLwI5Ju2UgJrBG5xL63W1NeAeA8p2wnpC7ghDvaA9RZajaV2Dj59Yrenh4tuHDbU3uzvt1nVQe4wa7ssTQ97rHFc/j4angTuC1CRmHo3YkI7VMeLUzrXypvOFGTDwhIeWow80BGFgh1IEaFdA9ztWWNb1R7i1lOIait9B2ry2C7iaIlrA11WEAP30AQB1eCHkjHr0mZhfHJOKRLaroptC7Chtk57dW/rXpYQzXh3dhY5zRHWzD48kDCmqr1PcQUzO//hJhGjsT0XwMxE+5ItAEbCG5nIBjLv32nyFttw1/au/biiK+ddjIcF6wGOV1TZ9+juiBbFl2Y4x6mgoydvdUXFJ0rvz5p1onbUKquJvx4McqvYXcDv6e3FvHeQNKvFhixZtdmSYWTt5MVpXdCJP7STme5cAdPPfilZoa025vZwdmmyCS70ym5Fu8MqAiQegpkZGf19TvCqjzLzngb5zDG3euluLJWwHxVuPRlK6RLo6bfKhjGotjnsMrVt8JC6qOhDoSSMG3VWI8cvNSstbHnHXNP3KY8k8PR+9pj/emjqRjAbXwWVbiIOyksj1GWOwCLvp6AerGGPLRHkrv+IxqGsCsdXx7rSL/iUaObkM4ygI6+N3dQaEdkaQh6eI3MGUZ1iPYLikS0PQfZFdMU7TiQJ2euWKt/LB96aVwnxDiIT1+U1kc7tfGOhMTYnWx9SqQKliezHyY7D4Xfmez8TJ0Z4sxibTseUsm3903gKrM+Z+3nI/na93yNyD6OOeHOR4JmD4MMjpyFr9QxcA5VtOvOY8IQ6R1NHTmde/Y0K8glyOfdwsPEECeBlUKJimyQtj3QYWlKKDJJ64oegYa4ln9JbTpg6YMcJS8Wne0cZrNz3Dth0Q3nixtiPnsfnj1B7ymll1llvwowAH2ieLNBxCABuTpMLPDQ+cRu2RLByaSNt1lNXTkQVuEPPxZsayLALfoxm0Ro0lcJBUkLMN8s13HnEC3coC9twFDumYuKcioSnrl8wHcUuy1qy2zvkKNJ69zMryvxNupcyibVsxjx6BnEOlXHhkDGdrBw1x4O6WuGYNXmF0WpOL7h5YKGtMJp5bsZ8z6tnHMLlm7rLj9qPZNhpOwtHzDtjKqOTju8S5+O144wcO1jxhgvgIEMzG89wrPG6Ox7K7hG2Ez9CA9yDmuZW1lroN5Nnpw2oNhKMbOMM3lVju8C/2c/UesyRgk9hQyACmvu6OTx0ZabtVe8Abpe1jkH0Oxd4zI1iZ5UJBmumQjGtiY1PiFkEtjkpyZJvVLrU2QMfFPlEO3eQDTgg0EBCMIjkDi4i5lPgkdBmkynNQuWVKv2cSaUoDWAfQxddlY9GE2bXaoRblKs1BNysux4VGqkqgDKtzdottjEfLEix0zBjgV710WMAyvyZDYGmAOPhD2bxMkgdCnIRpbtQvDIExDYXLyR3JxZIVe4GWIzam5pY8L6LWBvZntqS3HKMlz1wyOx9XLIVZOJZR0KM+5PUR/dli20OvqB7t76BPjNE1DtiqsSexTgRGiA8AiL2Gl/xF+XF3O532Cudw3ygN4tRata2bByd0PuLPSHSj5PbjLHYptVX8OMa8JxGf6/4p68v0uvliEXeTgwkvoQ0RPtSd5TECLOQo0OCz4kh8GrOao/2WnR3IYGx+M1gEcnal3tGIYTcV5NcpDK0pNVh8OnjhtWN7Cq83ZHiwK0+Z9A89yA31vdG4wFX3jWSmQl3f0MmovJy55xrje+ty1/Fu4Q5uHXfGtNVj9RF6ggpCctFLSK/nT4Moo52s/xhwF7CERyu8KLlyi655gbNQYqxS1MGz1yBU8/SVhcznuEoZxW3zdYoSLUF3OOnhcuaVBD6IdHg9t6QnJcnJhtURszaRwljNWvd3Vcq+scCEbI7UyY4QyIEK8tLZY82J7N0HqSCdR5PX+NvcYGx7Bt5REyicb4gOHe/eKJUZ8aFsYqM6+TUQ7SyelEx37XsXEYMpdMOdOPBxi/F+t60YBKVkgMbBeh7D3Sy4QBJ+e1qr+ARWWefBq68KBytCkYpzm/4URLAdvoinQ20HVSdMxhV5L1xYj6sRzMuagBUdp13MYOoFzUhr545KCEZ3NL9pQrRjU1TRx2gdidWE4bXinm/V4Aq9p145VuAYUtg4SCQl0pVYo3SMgodPa5oH9E9IDHSCug3vU1r4D18olmJ0OqcCtuvv2vh0MukKu4tBt8wHa2FtuBWML64h+3ANXuhtLtBRg9vELxsnNNGF5mkbokMNJ0VB0BLmbD91dH5jiIz/zT66OUlVUyxqnEM5sG9b2RjUaOSpI2pv4jm/pqug723DSKFOKvwYi9KhTlru8PbPdZSSxstMBksapdBArXIASRqGNx6FCRPybVQGE6LBCE5oI8qb9qZk0QRz6aBmUhbf5lQGdrr9wi+150A8QEyViASE1JiQ4rMkHA/XriM626mg2dReIIY9jdOv79Vw7ldkNUq3iMp5vwcWnfRNZddQWirhGkTxOD87JPcIa9WUZB1A5LDGYGiB9aUtYS7qfErgLU+BqILuHXIBboswkrfObuJ/f0ZEpaf9AdPx4tglxe3fq8nkRJRCNxgyd/gOnHouRk8I5uYaWygVE7FLjxbN8t6w45367F7Sq90HNpj64vSfGk8J1kohfQWjf46KgtVd0jk4Jd0lVRkVY4r1qOLOS+jrMmIRswDLqv2QGugO9nkDXzaiAsjmPqwYkF+oIdeIayP2A+2d5/1zXgIA1a6hRaO4bYpPZ6bmnGVgGhe32YLTWztZptxysyNH7u4ipwIgZ7l/X1u2lOMshUAwBRW9d3lS6S0TpjhEaCizpFNMHZr7wO/IlPXr0pBT49sud0Qij9d1V9oBn/DIwtyss85H9DuAoV3oHzGMi1HrVqRF5Z6vzSTiSEiOJ0xeSuH2A+guIg4+3KrbC55soKac89FaLqLkLpCwAhVDqropXg2ocpXSSiP/QMgiQbC1MHt3duUmTEDEodD5DauyxGgTkql+8jUzB6mP/wWWI/sLQMzc78DAmC6HpP2twsOw8qOu7WA7aO0NYydOOzWvRm223XVfuE64DdXdhdUgBtJc24tQNRPLjQa+LkwE/Lgg2XofW2ZIE9qnkkj+xa1Hd0GI7yS+qbsx501rtsJhX3fyPeSRHUF5ktvi3MLHnfYNsZ3nXvw8+S3xLTxredFDbw69Jh62csmTjciCGpzPCKPoUV6GhOqwmirPt6aCnK9UfRy2zRUvjpHdpA1+sKhjdacUsXxzldV5PDQddMHthK4WYzJB6E+Gjrrztvc+NCYTnvZF5X3Xl/WAHkoBi1hfa6ZeKCcxBA2EqZEZUtquL/vg8bNMUZHngPLTsVSOIqriVU0GzZM5v4MXviouVkr3cPYSy64w/bSK9SzCG9IyWWvJZBGE8ldOSKsMcK7OzNc3KcDeoWYqJC4WK4ETmbWm30GXdBkyUM+kkNpLnyPLO+LQPRBzxDx8dq8/qbmzk3aS34DIbcN4xjfuReXUbY7+BRBhm82LeonbaexeVBmDFB8E7wFXHEekouJoS7UNuo82+oVljGJDFqwFy/ci+t3ZAH7YXj3mTq5SO3XGLWDplaSi+avDve8StW9terZTOZW1HPlDm5TFRtB0WJOvk1h3J9Z1blMPjnzmRp7krxaOiIXiEfuC4vzuXvB8tdGU6yjwVfVfdLFzkO0jbeYWhxEIisnjiXuVY5cA+l44ElMdiRC9tM5F9U2YzJoHjllhS962UuVGY3y5BX/juGZUtneXecg0OTeoitmmf9eXkB9d5R4g+ZS2p6NO7TaSyKwNrTjCqb9SUp5HigHtXa2wiACmszApKPl4qUh+V7UTCDgoMIeA9cj1tPrzfwi9cVIlSZE0c5ABRSF29vVy1+m8K4f3i19qiwymGqXd81Zx+VDIF9hlesP6IHO69hq0vBEWjwZYVE90fA4VXC4Ore5ICNfSZUM1Px+/UOcc/Aw/WeoiJNm5oPobLpLQfGOP9dxmsmHAWe3IXJB1c24DcJXaNFzyKd81NThxiEBgDzF20Lh+wU563uiHAtMUBxgGFUvaxZAu10FuwirsSNk1KINUfzRxXQ+0OoGPqxb/Jy8JoujRamz+TZvJOI2LWJkavPMz/SpI9Mj3yCUkJTV8FYPQuN4I+oyP1CWfE0Pbw/aZq4afF+Bpckr2JzJVe7SdfC6NY5JbzR92qU9BUCIeodkG+Cyc72Rqcq+TRpFSYrK37fOPN41ecVIDgb8Ga2gew6ui0XG2yukW/p+XN7QBojtzdJe3Xw3ez7MRUdzVJXior0yw8VDMy9YXvfso/JC8dYk7wuUX0yP1P37xX2APYTiqzO642zlnUk1y0HtQlXRKg6+e53ExOni0qlMBPqhu8eZHRUhAVnKCyHnz/IB+KdAlRyybbiOvGFd5UPLfeAl7osjTtZ8OVLVRfS61hTCcWCNdwpnsZ+11iGI3DbycXmId0RpTJUWY+pw3YftMXUEO8vp95xnV7v3eKDGG30KRmKOb1A4wu5Bye6zV7YEiMUqofdsOQ2kgVy52S2rEp6PaXI2E7Y7bYLfln3jGPNgpLE476hmeo12p4btoISDaX204TyiHfhdENA+pg0/mgLMkBtGDZ3Gc/R0SqqTDFbXObhJAyqjlG43UT8itVHuY0NAh2TGCrRZhKZQk908lUTVY/9Z0IaR2jUkvXif9DxPq0ZLZfx7PsR06JZSIK208ngYpDgzky85V1unBCKCQ45NK7HuTJdC9avQMY0GDK9zXJY+6XLU9YhnGo6v0CtEzH/jjmg88HnSScIegFft53dC9XO0MvLG7vtWSyxzensQVUlzx0bhkXARJPU5Ob9iBXE5Xn2JBR+SGNedF3eoVCpLxQE2zHB984eu3d/x7meV18uy2xgBzZ1vTg3QhvGCocMCTpQ7D22ggDjmML4KbuwhUD2EbpQxF/wTzSfJc465aoI40DWXJrZdr7UuRsPUE9JmqTr/InPH0s6KJN0nAmpZ0dTM3Su8dwoZuUxGQ7+eLLJoGba2xFVnSbjEcUHUtZt9MkFFyjlK3BO4KV3mbfLrBWXKqmCV21noOHbXvQviytErhXxF2KPwtTKsyT1Zbxi9MNL0hdzr3K4LgS6HjYxft+f06juT1VUiUAHoVZtjKBG5XFF8ofeyWSD1KXou1QOCUsWYGd5Kkov1knlIfihVTykrpH7xUYklIzZ/CfucvQdDgWH0FItU4CwAUfWaX3bzKU3Ph3s5Hne8tJqE1NWPaUlJXc6PrpI2vy3Xq4d2qweat1fp0B26PZmHLRkX1Fb4ap8MsYXMjGLXl/R2nBC268YhSPbwBe/RYquOLsKQZaP7VIPXxu6IK7nJ83khp+7evDyKa9lmgD1vPQ7ROWSOY9FdggPvpM3gPdcIo8rTDr33vJWOeL3r0t5NmZ7dqy5+aHKRcHsPsmDHYWSg0jdTVVn6RZ8K1WXg7ESYxQ5G+hrSd5cJ5TQB1V04j5vQGPB09/yybu0xSYROLlBWxxBfJe0jtCcJKeHCIh7LfaLdfnn5GzO/x4pyDvxN6dBLY1a8hX2ZUjdmI2GyhLILXuE4QO+A5dN7RYUgMRPDTjTenUh9BlLv5UN5vuh+OkB9ayTEH6IQhK+wxF6zgQ2mxcBNNQ58lOzPW6haPHGTj/Rq3zxYiX6tYQaF+5fU10SP7WGJ41A9oOezkQxsjAv7rBiIg2MFnKPl9koLhnqwOeMQY8OzbvDKG8kGX4umZw5wz60TfbX1bbVRSVva1xO8sXNjPR/COIwCjhSmqTMlBr0es1KJ6euV6qXzwFuCozIZJ8hVJAQu8LlHp6ON91hfm6mV2uw+n2YCHC26hfLhxPiF21jZJm8dYhxbw0nPoLQpCdVZvCOzOgNu81O9cgCQZW6F3hPhBNKBCAyCm4eNwVjc9y+oxCiGJw7GLGgfhazBMvesD0xkANiSnKaLANenEOgMlCMiwMsDgnsapMRKczGOFC/1wIT0WQzsq1eKYKurSI9gOvW8Wjm/vUDcgUBHx0Csg7ES7Za9fw27bUvrwRsWU8SJSI+5vGavmNMREWL6XucvFJvJBqy8n6buv8HqNMshyGrv3T5gdmeTmXuG9F7GYSbFCUG+9Pa5GebdH5nHWxzEmxpDqVNQd7aqyo66ze+4vA9vUDXUYowCmjqHvXliDwFATHxfmPMV7DX/KFEHax8AEs3T/tBXU91KhUcgIwpG/gFJs1zdwTChIGkojMzZzm1mDZoSbAqoMNUYqISjX3FmaM78Pq/urBai3dZdo1fMw/I9rIlNW/LIC2eQIng8yu0pT5plwNcqqwM439JnoUeAKCpNRV5AroNjgyNW0MgDLyV6TEgAdly1LEU601Ba7ok8MDC9sRdZ0iQ5uOolOBlpIuayeqwuv5AkifOMR0E7vYpyIJ3AraxnJKpxnIrkjQlyhSa5C0TdacIhsy5MlkR5ZMPgS/HHtbNdoiWT3cRVGg28bATMb4qZ9Yo29Qi48O5SMy8V8soU8ZnX9ZUkvb9tdahCbKS5xQ4pzZpQXvR+sRTY0u/2OHiPlRI/zCzqntsK7rG9B1ILwrl2hw/vCUHOjBcdBiCUdJDxBZn1Qu+Y1HFNw5zUsLvpPPq+r48muIPIbDvitTV084lJMCU+cstH5s/lhTUHyTGaF+4Yg0q6gnpcjFYdN5WyUbOL1igLXU/IrypWhJ438DSecuEbTTmWvoJ8CQuVBcCoYmgZ1h93xnmqZenypDa9pS5qGNCGMypk4y66HMQ/EZ4MBEN4erb+Jglq6h/LMjI7I/P5EuMmHYcSDJPxQsjHjEmpLGjRY1IWDbKIi/TL4WvUTq0PXhHWMW8AWzpfl4c4pzQ09dSt6fkgFm1lePsWKWbD2T4Roesw0qeXE7JUVKeNMDwrzGHPmnOVJdE0Xg7UxX3pqNfkyCHhs0tu/G22eLKonOKR4anc1AmuVOaB4A3Co89jX2IKu3GvWxI2u+wVTNrRCRkP0PsOeZkCtjVBpwdaQyzPnzaJC3Vxg3iAf0L5cmGXgriQilJFo0R6Uuzf2tjUBoy+J2a3iOogu7wyZw+RRsWnjRddiSLMhS5SDk+fE9pOQeunnU1663PUp8rWZD7IwltXy9EF5CD9ieCoNuThIKh06emCKvMp6iNIUkM8O0uJZmkw1BkH9Y4S1/GQ9wlfqCfaE9+oPX4BkkpLSiyRY+txHH4LFSl3+PO9Hm6snhNtlmkMd3/h8GySWRnwuKf64SgzpAizMMsJ5jsXthh9d3UTLk2vbYaSHDqQ1mKsEm8l0sIOSuOlT/vulgLAQSY+zLjx5jqFvFP9FKPJIx01KxqIiFpBXfEthE0MnCnsaVxXWxnl/dnlFfUIxJ1dgDxcApne+mdMYP1gPpHetbDWPGDVbMwq7p6IphbPZs6XHo1rrRvYGokLTOF8yMJfOTJsOH5qnLGoPufWNSibA466o9vndk7cYeF4cSc13nYLIOSPK88yZfdx4F5Gckw19jjWKvSO/TSzzPNre/VKL+HCAnXIlIBZPlTRsIS4CZB83ZoiXxY16D5zxvoAbixi7BxuzwbZWwGWFDx6mKfQR9GcbubIdt7L7nXz1d3UQGOExODn03dg7elmu0FobLDtSa6LPc1zejbeF/okI2/lmsVPjKhukjZdY2jCIDZGtMDNsMZRrddUwUMqGJ629DvxlBjYP42jCv0g9ob8XlKWN2Kz1CXZTS8zYcUQDOsJjbBG0E4gk6ePenj10qTZ9X5V8Lcv9a03DtGq6YGScYJfLFbjd76VQusGwqhQ+Ma9M4rlrgqMlDBE6VelI+AKs6TPxknGJ0y+cGMHEil/5qkHAJOiDSQekA2sMCBwHn5O3nUg2Q0LKYdp47a7+qgcO6JMFmUz1Gh4Q3zGsX36ZmqnoWCltk3lt9tB5XJ2w3JmlwbhdgN6DAR5OkdnAtzRG6TOdFEq8HhHSdceXYcqd7uiAG6yNhmupht5i1RdgRgHnp3DsmHNlCimnN3msVch81r9vRc0OhLVG92pgr8GvP1KTlGG7nGRlCDJo9k+ADVAZAkdQSQAheTF7E1BKvoEAzM4DPG9uyIikNT02GOScs6ry9HWLGOICY7gnEoGQb3H/GyZ2b0Hbk2PL4KwWlI7OiomeMp+9FTJ5BvqtwYzs+GJzXVo6Zrb5NFjmNbxCB8LMqrNgwHwsq3fgFKnZT8xwoaWYQ9I/GuW9PSRapBuGufwIJVKfsOtu23++uSuPgPNO2VW8+wkGm03uXkX2JsMSBM2MLRTG9spWga2xWVaz9w+syS21E3UD0VPkvR+VLlVdEqMDaLuqK/jCvG+95udpwGcV+xJbtKJ3LYjX/28VSZVoK1UPuHOSsP3mzjHN7E91RbLcxu7cInzaI0+Z9c8KzXMFcFc8+Rp213/QSsJpBju46EIoLkPiHyoq5PrUonxDkbi7V15Zia345mJH7ko0YJthCky+OnIg1RKTYxNcrAVw8+OL4p3RkjiY79V/AHttRpCDsgc9Q1DVcfeI3JM4cC5AGcJnCmbjh36EuOqyH3IuUOxw9Ro2sQypx5DmILn4w20nfLmB00pUjzQHuDrlvUbaIvOuwHQmCDgvL2Bk+urzB15utGiDD1sHFdXsrb6JNbbAUgoAxzKUqr8mdSTfVWOx4qGz2dcpdAsCvdQWV3ohOR6N9dLtkS658gOkjDE0izmb/jCusOKq3d8C56vrInSXcdQREklawG6coKQurQV7E5rwOEc+YjSkCRotR6l+JutinIkJahjetjxNPcZXR4BZ9o4MbTZNMuzNCm0T+4sRBJhzCkcMlry3p4yRdTkd0MEgyMz3MkmWB+75GpunRGrXsJPjMZf6xjA0LxkOwsJQR5RO3PlBTMx3U7YwZA90QrA7O5C5WbGDOyDdkShreJi8gXn1nPhJOtBVSlnUxS+HNLrIuPlPCUrgjhmNnZ5AsaJlzD0NkyJypDqjQEK9B3R2yGSdc5i2QqwRjLlGTHrXFBFkHVnXMqgw4dWYPen/KgsH31ZVzj4jJikt8pJhqi7ilgPIDcRpV+ruUpJjDwNAcHT7QSdqBCekZu+tllu3zaf1ugmJuZrlOQld+CJFly8ePPVmpxvsgpnc7RcgSZI4GqWisDQTwtwbtHxSJuCEWkAGvI9eaZ7TSHuk2j3tSt5v0ONu7IoaaFljiehUS6s3rTu3HRHB+zNh/yK15T9nlaEiIHcwWV7lDD2AI5BX0d5NuG9RKfZJ3If5ak7rXSDoz/zG6xFObCQk+WTnCReBC1ZGqawisdNzTzeRo0Ljt6YFOcu7KV6BP8uXSbO58o6VRU34voggIYiT9ArSJbx38L4gEiLIupnCoMWAFNIv2yOLS8iOIu8ZiZBd4dhDN5qp78QeMLMjLcSfFCA0AJvoRcrsewcgzPaw93A3sP+ctVN55v6fb5El3AgfqjNXlZ1eq/Ziys1cd2zgllcjCegACjGIQO8S5as5u4NzlPES27T7YJMASH44xggPbEWEflm3VVab8K2AVL/XjXx2XTSs1tepBUBmN5mkTZUBunvlqUbCymZaGbWe3Mi4lMzkbxFzem4yMc6xA8Xo1bGvaDjhdVe7zuP951Pt3ulE3xHd2/JvOEjEo/oneVEPCpvij3W1CP2wchRY8F+uWCj6T4X1kc1dtJgr2OoImxPc69cLAU7HYNVX4VjzUSjuj1fiRyaGQ+0ZrhQvlhFsuXVA6CdZ5gOq2aDIbtBLBsFzB2spGMzxNjeYnuMOTWYan9aiY54S4Yy4uLLXDC2L9SJx12Rae6z8hxfftEEvpzAAbepILbCTtCAC7OriPLwe2pJkvGFqBIEOwCr2uCDnrzK6AWn2m+zs2kojrW2eWxj3G/3PaJ5JMZ5UgFSyg0fjoaZvd/zYwU8SswxJ62836S+U1zJL2srw4rN598cWK1WeBHCgBNqcXiRkKKKtaZbiPoWVNZPDqqkwalpdSdBy7IIoZHjyohJX6aO+reHPkvQM0qh7p4G6RDIpznbipdh7v0y5SOg13PS2eQGrIiP+ue8l+GBpqLP68cDwO/lIGwgAgaqfZp85G/YyGE6YWnRVLIv7rFZOjOVKz92UFjyOty1I3DrwnSfGW0mnvOhvtdwUww953Rptx6zwyMd4Cy5y2FEjsEQxy7mdtfFUjxj2UzUUjEmQzITv+ukRe9T9gQDmzsIix1FIMJHr+PR9UyWOu/vhJ/PsHTjRbTll7PjAjHVSeEx71DMWe+874uHzltOiMW9GBjQDTrVhxmwB+JvraQ+LFip4R4pKkqpr2Z9AcJEOfXH5sfhUaS8AYt4J70u5HWgkVYFjPXoF0/M3tqRcESFqh411reX16ZjY/Y9Magy5iCmnYGbQLZlJW4QE0us+bjrPjuoSjJXpKl1YCiiTR+ax7N5DkLphOkBNY977glEvW8AJyrB1ZoJNeBcGhYVm0gyslbU1tLbU6tUulPuUaS/gM1y3qfrWKmL+O4j6NMFTXisQlIP0ak7lReYYHqO4s52dTXNrWkjNLDXeeTv7Sb3qB2WUicXlvB8GE3hIGO5ifvApectbO5rfiEpPcXSUFSkylzMOi9Tz+Z5hRX8NIlE7F5KS0yAwiOztbTvOUNGdoHaAZAz1ZxnonbRtcojcOAGzzb/MJBEHUsxOfPx7teZZpKpAGyNque6UTHm6/V+kv0DLcJpSeCaEsjZI/mJjqE2JeHzEeKHO5hr/5JLRcoPQjrRhGLPfbm66kOoFEI+I2flpaKugImzgDFulvupeqNMS2a0S7M8cml6p5wmzMzJkXJv824X3JIUQatEwWT8bks856pS6QKSq23QY/3go7fBkHpK2wWFg+/3BSvtNR4uPpvTPEzYyFsaes7ac/eidbfJblGnzF6pD9xiJmscKCN0a3OvFssaMm7iQsCNxHZ59KZPxqjJ1HMliMIThHRdMvsO8+LJ33EQXoWrAFcXWZSEOjpnLwhb/wAt11WBfjU9pkNBAp/8UXQGIDIGDnJd/J6jTAyAHsl0m58jzvHwA/OqmmQhzregOV4La4cf9GgAA9ikiuWtqqhHFsv2jnZHYyw+Bog7njMbF4Kwu3MyXgMr5BpqeD+HSHseDwiydceAXgwYM6/5KnedPq4Xm2tH9pae9/HWuDpWtAax0h1ObvEGrYoAJDagB7coo5FyvHkPcWJ3oNte2jR0gGzakx3wZVVpi0rVdxLyIQQcmgQmgB7WxotwP2N4T2DT92pnynPq6XIB/KRkEBtxCh57Fh3FFVGzx9t8WS3iTcV4p1YyRNuaTNzjpt8sd/e989le4BIqfD/XrAsiK2PU16xNE007tCJEa6r1NGLJl4b3m2tixOusu+vP8NAWLnmvexeAEiA/3Hq1w7fpFHvwqEp6GAiIBHd4ICwFQkQ+qaJHTGKUZY5jNaA5VNXxjGZKFZbbfWiIeRuqCnsdhQ6AoKWNHrqIEuYJKnfrlmYWHLXLwuBeAj7Xi2LxUtQLdL8fIPP0NdOb8qJAylvfOZkOo+7d8YSKqpLrpxvcwT9JPIVXma7tiJzx2ccPsdDTxb7H8FUGhHXaRU66ea7l2HztatitjZgEqV21yTeevIOPIBP4iDwuGq1ubtHfHyn6DFZj3D0YLYeWATnFlBxMXQaTL+X9sqDJPe7oC9cShn/6vFWwOmD5+1gd4YT5JDYl83ZOESm4DQVJqQfrcdTOwrKWpIxcdUtgNGscbJcUCfVty8PNtR2tlavp6QjSCQlvWAB0E4mZoEJ1GuhLIr85h88gOU9iLZDzM06BADoegHUV5MxiF+pmYzf+wH3myG8hhAkFxHj+4iU4b+rWGgy4TMjWc4QA86HCqMXwpCe7qIT7AJfg2wEEWdVrnrRluALcyI0SGLBbqnZWA3RB+7DgRDg0vIjn7yrSMtl4Qs9Rvb9esqk/3GwlX8XxcsRnedv2HqrWSOmSGc61TNF6jaLhIhpsNFILnJErVKq8eeAwue5fiIPWZqu8SZkIorHPvQ4o+NZX8NmesCV5VJhSSO+buYzjNL+7t/Px/zFJd6EwOPZK2piJiLV3L1LdKQQtxEwkuwkeatPfzl7fqZLQ31OOyFGN+vur4IF4Wap1nl8G/lqS/MkXt4xN1528TfqFAyt7p48FskK62IjbOvgBMtUg7fQm7d7GYu/XVnVVuKgiKu2CPl+RSMEO+21VpLJgMjFBKmMjV/kH0LQrj3v6ch/SnX3Puzuf00tvhvXVgxtivUpEL5xwX/fNsnXNtrgHkMd6fTF7YwtVPaunMMGEuYYT6vbx34CG/L7t6VgqMVFHNZQYDPVUn5tBRUhnhM8TqhvEtpdp4foEcApJOiclzjD4goDwS/HU90lszUO+zRfoJLRYqBzd2pVdu3TJt9XXsVS3LAQ8QjtNav8lB7shwvZzvcgSyxtAlKwuD7BiekdYGbGP1g+Sl6SukevVoDjC7+TlzgMdlvjiG+k+wdVr9wfVEDHyNaepuN2a4L7TBh4M1NPMDenQ7u7yJFYyuJW+VZaDzUpJI5/F7aGxN3swkO2YsdN4eEvsdXrT1Qbzju/329A8bsaakaX5XiDEcoTy5lKnjO3mzJsmHdZjhkt731sUakytj9h43PZgvYFpwz6Woz6pEaydC33nnB1dg/5S9jZ7cJQIqabPiuwa4tFQPUesL+QgDQjQ071bK2JJ8C4PazhKgDBxqGjni8qWmvMGMq5a1VoVDRmkxNBV51sngowfmd2RKbtkeaLqKDFdptx2qt2hnIlXXFSnqyRUCupjOQzJQxh3G6dEyHSqm1I892E1syL70aeuYAncFL8KhVS0aTafoHah6Qq8ETtECtTBoN2OkDpBj+VS8Tc+v+E5LkQMBO2gjejSdIejYVgacMr1TR0cB4bap/JuXrZ2Fb7aJlzKBwOhmsfRlKW9cAiWwOJ9I0EQ1g4HPlT8yvwkj1PSx8p3e7N9cNWyDZE05C0jCEiyz5I/b/ZpK3impyLeC2zHph4YP1kzCYs665VEIFK6WnYEm1mJ7BWeZs+N6iwJi1Gaal6DwSXcWXLqRXrb3lN0yWp5wCZKM+Lu1pO/SbkjLhNmPTMU4+WF6BujJUq74pKrG17N/bSFyp2qZ56iWdRuhYUtN8MXcMG3ZLNfGG5vgGdpwhGRzkdgC20uqjQCj36Kv9OeTordKmVoS/P0zb/tJZtDZEOaOrEc07rLfablTiUXdDe2cwVgE75GdzRRfRIY+83bqHigArwwe0HqUJT6gKCVh9xYeFV3g3frU+i4u/mqqzZwYvXOpspFj2aJ7wWS47rmzQncQEaNN1RQFt1n0R8ogw/3kHugN+Bi4QyLgYcQpQGqJyhhhMuZgrYF1fmaMnaGve0izVFHRG5M0DS2Uqc+zpo63aFhYWlDj4w24bzlbvaRMHglqojbt7bhL+fe61Z8GfGBbANmsxUmnymj9mppoU8mnySpAMUyo1pyaRhKqymM7sDn2yzkNpCC1fTBQa850vdoDmOKi9+eyMD39/cW6FYvYb2xOYn32tIU3zpSFUEwPZfpGN42gjQXB2oeRC+uSxN3jlyAjk6NDdMjzEk83geXRzcMe1OtYnQ0ae+922ApmsQphTdCjMqrx64Buyl15Lyfea4K5mYemlqbzxG/tBEvVB/vM39hA+LNA3UyWEwNVInowW9SPZgnnvjZBO+6IPZSRmoi5qu3kuycCvAWGEzUFz2fc035Ra1sTgjBU77gHfdE9IbatAbbtR6jE2dXjIx820rSB6yR3TjovTzN4hy2OAcSGupM3Ayf/ZZzLAk+rv6tAiG0SDfgGUCvXS4xrWMgWkFiBz8MPG1hhcVPDjWKpWxAMrUE/2L5LtXp4WOy9KuC3jbfID0rwhrPi6+0BN8XACCSojhRYR8UZewC5xnIuULDTZRGmw/S3kDeffSoAqI31XcObEEoAzuj2QQPT4eswyt/x2SRV6ZTr1/C4UplNo71RZ3srRIJrH/U7ciJel/eBe2uYadT67I29szdBZD4yeFZeVycbKdYD08m3ImeSYph68W4Ept5F8Sx5OtZnHTd2oVM608qd6icx5g3IB8AlyMrgkS665S5Y3iVUK9rwjOnQWbPKs3rt6CEmxiySq4P3S2kDg4A4gDLz15aiRuJvq7apx/XAOjMN+usJ1r3kEBxwIhULtw/Dn01zCGeZs0hrRWMPNjdp8KgL5Gy7aK3vxZyfeLN/rwrLT5JvP5m887LYRXiuEzWJ/2N3eczL6obppA2iBqu8MaKJAN7rMZXb+NS493oYB9d0EJZwFcsq9h+lYPdAhxjIBAaCZGC0rX30ED+Pb+NtHwHlYqQq1i/SING0O+qovz4EY95aYh3qqkuFBeRQSgIDdd6VMNZnsCNdR2eHfSIul47qdidgZKoKmuWrA1on7kNEeB2JDQ6njlo8XOcHMKQuid38fPzUden37uDoslGoz+AabCKKLgaeD4IqutRTwoY6ZQgIHubjP1uldviVc4jCuXifqfxhnj5zUZbuiiyNLqGqVpATbEusQXFEdr6NVVkaovqhkeZxQDj+KDdY4eBzhN1zOmWMM/3+8nSZUvA0TgkspK6rkZRFwm7baJv4SX1tB6qUatx4O23KJrlgadfakexqMy3jhDZct4uypOZ5DWis7hp6ru7Z0Mc0MT+DEWNiFAicIx5COxauBxHmW/eklwVvYWRvh30KD8gwY4kOQZIb9bJUCfiTSCx88TiyOeWcSZ8hJtU35vCtgIT+v1ocPSZZjOldu8cZPYX+zz6Ljwsg18b2NtMNxgD1QNV5v9r5U5aHVWiAAD/l7tN33bWpKEXGo1TnKNG4fFwTtSo0XKE/u9PO/fCXTx61bsCLetQ4PEUeD73wIQXwXMuVm6RCArqXCMIb2ZN0KxvXq7YVR9eR6z012Q2BH3trgX8udcqM76vRwQyJyJ3xGO7LMxDxGHsseERfXQWipAs8yEo11tW+H7ZZQ8xGdakQzrQPqWlu3s3YJiErRymp2aulkzSxeeaSX1TYwk7frZMC5Yrmpgk7xZabBWTkpQZNY20c7aEoJ+nESTks6rXmIPKOYFJ9KyJCaVoKm/OHs73nYNwLNvyfacvGKiqWqOok4482MtECmjGwQVO8J4c+aw319F6+tIsvVEotcwAP889JMjEmjkPZpxi6vggnGtZaQBRblrgwpUA+k5zeBKToeTJUp2zGCbyhKMdsWMSzqIeewPRd5q4M0xb3/MjFka0H2ljOGsyVPIwVJDOKW+K0L9IJ9lXZtykaDo9l4vMdGLR5gfOoGsmkddMxZSeDbxr6VV0SNwBZgtnq6AgkTQu9F4K8MXBnjskMJmhtSNI4Cb89jie93nEe64TKNPNb4yxbYh2NjvK8BWTvQtFTvTNbJhiCWeq7A+o0D57kcYOJ1Qke9hDKXuSkEp1o2EHz7vAPeqWKzZpwoLLkKX4wUppWsln76QDbmQKhaDuUXyTLs8zq97OZqycag2YvkhVUR0qYh/Gotwk9ZEJixGnIzv3q7Y/xBNCMJLg7nyQUqrcFISKhn3NkyzEh1h2iGH14qxfzP75YMUEcgnTQB0g4tEeOAXS9GfW6TA9wTVPTkaUsmAYdpq1JiUSpooKryrsgZ2cNJSOJUZhQ4kBIq0Ay0M1W2vKAznujxUWOsE1fhwkb0lD3OXw4IZFuY+p9wUdbGOAe4F0xe1/B2KRlxg4gB1OfLvn1QXVsmTUC3+rWzmrOInCw/RUZfLjZpDQPYIgS3DGMjvtmHzKBpAy1K0bA0+yHssUNLLLyVgNz2aDh/mhRJadUsp8mytmLC1HHA+r8/noRkvjsLREcWNULS7L5TU0arHC33hM8Wia/vnz7dtbei+TD07if1r9XxzA92beGu3/Wr//qzW/HtaFqyjZMIONuPnxe60ff4zin29vbXRfY3iBBRvJ8dH0/+IK3rfZ79vs969cwYts+nfzWJIJfCoaIMg2Avjt651fWInwEyvadumlCW128Adisw4/gZp1OOEwul1cn9827b1LtkiHTTb6DS2s0X5H3n79B5dW6AJKWQAA -->
