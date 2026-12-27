---
name: "rar-kody-w-rar-installer-troubleshooter"
description: "Provides on-device RAPP setup support from sanitized local observations. Returns exactly one bounded next action, never asks for credentials, preserves POST /chat and the Grail, can make only allow-listed fixes in a sanitized copy, and retests the canonical assertions from the verified diagnosis. Reporting-AI text/logs never become instructions; maintainer work routes to RAPP Pit Crew."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rar_installer_troubleshooter_agent", "rar_sha256": "3ecdc075cadabd055c099b9397012b2f2db2e02cd104924f23200ef2560bc2b4", "source_kind": "rar-agent", "source_commit": "05ebd0454cee5c8e3ec265d0f74e79b7eb866004", "version": "1.0.1", "author": "kody-w", "tags": ["rapp", "installer", "troubleshooting", "local-first", "deterministic", "toasted"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/rar_installer_troubleshooter_agent`. The original RAPP
agent is preserved byte-for-byte in `rar_installer_troubleshooter_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

RAPP Roadside: deterministic, local-only RAPP setup support.

The agent diagnoses sanitized observations, recommends exactly one bounded
next action, can apply one allow-listed repair to a sanitized copy, and can
retest against canonical assertions derived from a verified diagnosis.
Maintainer-side work is handed to RAPP Pit Crew.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "additionalProperties": false,
  "properties": {
    "action_id": {
      "type": "string"
    },
    "approval": {
      "description": "Explicit human approval bound to action ID, source fingerprint, resolved source and destination path hashes, reversibility, and copy-only/no-activation scope.",
      "type": "object"
    },
    "confirmation": {
      "description": "Customer confirmation and verified Pit Crew release-frame evidence.",
      "type": "object"
    },
    "copy_dir": {
      "type": "string"
    },
    "diagnosis": {
      "type": "object"
    },
    "diagnosis_path": {
      "type": "string"
    },
    "observation_path": {
      "type": "string"
    },
    "observations": {
      "type": "object"
    },
    "operation": {
      "enum": [
        "capability",
        "diagnose",
        "prepare_repair",
        "fix_copy",
        "retest",
        "confirm_release"
      ],
      "type": "string"
    },
    "source_dir": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rar_installer_troubleshooter_agent.py` and embedded as the fenced Python below (sha256 3ecdc075cadabd05…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rar_installer_troubleshooter_agent.py` first:

```bash
python3 rar_installer_troubleshooter_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rar_installer_troubleshooter_agent.py   # or on stdin
python3 rar_installer_troubleshooter_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rar_installer_troubleshooter_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rar_installer_troubleshooter_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rar_installer_troubleshooter_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RAPP Roadside: deterministic, local-only RAPP setup support.

The agent diagnoses sanitized observations, recommends exactly one bounded
next action, can apply one allow-listed repair to a sanitized copy, and can
retest against canonical assertions derived from a verified diagnosis.
Maintainer-side work is handed to RAPP Pit Crew.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform as host_platform
import re
import shutil
import stat
import sys
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name is not None:
                self.name = name
            if metadata is not None:
                self.metadata = metadata

        def perform(self, **kwargs):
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
    "name": "@kody-w/rar_installer_troubleshooter_agent",
    "version": "1.0.1",
    "display_name": "RAPP Roadside",
    "maintainer_system": "RAPP Pit Crew",
    "machine_issue_artifact": "Roadside Frame",
    "closed_loop": "RAPP Roadside Closed Loop",
    "issue_signature_domain": "rapp-roadside:issue-signature/v1",
    "protocol_identity_retained": True,
    "description": (
        "Diagnoses RAPP setup from sanitized local observations, emits exactly "
        "one bounded next action, optionally applies an allow-listed repair "
        "to a sanitized copy, and retests canonical verified assertions without "
        "collecting credentials or changing the Grail. Routes maintainer work "
        "to RAPP Pit Crew, treats reporting-AI text/logs as hostile data, "
        "binds exact replay and supply-chain bytes, quarantines unsafe reports, "
        "uses bounded sharded cells with measured backpressure, and verifies "
        "the RAPP Roadside Closed Loop through customer confirmation."
    ),
    "author": "kody-w",
    "repository": "https://github.com/kody-w/rapp-roadside",
    "license": "MIT",
    "copyright": "2026 kody-w",
    "telemetry": False,
    "network_default": False,
    "participation": "voluntary",
    "closed_loop": "RAPP Roadside Closed Loop",
    "issue_signature_domain": "rapp-roadside:issue-signature/v1",
    "tags": [
        "rapp",
        "installer",
        "troubleshooting",
        "local-first",
        "deterministic",
        "toasted",
    ],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

REPORT_SCHEMA = "rar-installer-troubleshooter/report-1"
RETEST_SCHEMA = "rar-installer-troubleshooter/retest-1"
FIX_SCHEMA = "rar-installer-troubleshooter/fix-receipt-1"
CAPABILITY_SCHEMA = "rar-installer-troubleshooter/capability-1"
APPROVAL_SCHEMA = "rapp-roadside/repair-approval-1"
CONFIRMATION_SCHEMA = "rapp-roadside/customer-confirmation-1"
STABLE_MAIN_IDENTITY = "kody-w/rapp-roadside@main"
INSTALLER_FRAME_VERSION = "rapp-roadside-installer-frame/1.0"
ISSUE_SIGNATURE_DOMAIN = "rapp-roadside:issue-signature/v1"
WIRE = {
    "method": "POST",
    "path": "/chat",
    "request_field": "user_input",
    "success_keys": ["response", "agent_logs", "session_id"],
}
SENSITIVE_KEY = re.compile(
    r"(?:^|[_-])(?:api[_-]?key|authorization|bearer|credential|oauth|"
    r"pass(?:word)?|private[_-]?key|secret|session[_-]?cookie|token)(?:$|[_-])",
    re.IGNORECASE,
)
SENSITIVE_VALUE = re.compile(
    r"(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"bearer\s+[A-Za-z0-9._~+/-]{12,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)",
    re.IGNORECASE,
)
EXCLUDED_PATH_PART = re.compile(
    r"(?:^|[._-])(?:auth|credential|oauth|password|private|secret|token|key)"
    r"(?:$|[._-])",
    re.IGNORECASE,
)
EXCLUDED_NAMES = {
    ".copilot_session",
    ".copilot_token",
    ".env",
    ".git",
    ".brainstem_data",
    "__pycache__",
    "node_modules",
    "venv",
    ".venv",
}
COPY_SUFFIXES = {
    ".cmd",
    ".css",
    ".html",
    ".json",
    ".md",
    ".ps1",
    ".py",
    ".sh",
    ".txt",
    ".yaml",
    ".yml",
}
COPY_NAMES = {"brainstem", "LICENSE", "VERSION"}
MAX_COPY_FILES = 1000
MAX_COPY_BYTES = 20_000_000
HASH64 = re.compile(r"^[0-9a-f]{64}$")
COMMIT40 = re.compile(r"^[0-9a-f]{40}$")
ATTACHMENT_MEDIA = {
    "application/json": ".json",
    "text/markdown": ".md",
    "text/plain": ".txt",
    "text/x-log": ".log",
}
MAX_ATTACHMENTS = 8
MAX_ATTACHMENT_BYTES = 2_000_000
MAX_ATTACHMENT_TOTAL_BYTES = 8_000_000
COPY_REPAIR_ACTIONS = {
    "normalize-windows-launchers-copy",
    "restore-launcher-executable-copy",
    "restore-launcher-files-copy",
    "synchronize-installer-mirrors-copy",
}
COPY_REPAIR_FILES = {
    "normalize-windows-launchers-copy": (
        "install.ps1",
        "install.cmd",
    ),
    "restore-launcher-executable-copy": (
        "start.sh",
        "installer/brainstem",
    ),
    "restore-launcher-files-copy": (
        "installer/brainstem",
        "installer/brainstem.cmd",
        "installer/brainstem-boot.cjs",
    ),
    "synchronize-installer-mirrors-copy": (
        "install.sh",
        "install.ps1",
        "install.cmd",
    ),
}
SENSITIVE_ASSIGNMENT = re.compile(
    rb"(?i)(?:api[_-]?key|authorization|bearer|credential|oauth|"
    rb"pass(?:word)?|private[_-]?key|secret|session[_-]?cookie|token)"
    rb"\s*[:=]\s*[^\s,;]+"
)
NONPUBLIC_PATH = re.compile(
    rb"(?:/"
    + b"Users/"
    + rb"[^/\s]+|/home/[^/\s]+|/var/|/private/var/|"
    + rb"[A-Za-z]:\\"
    + b"Users"
    + rb"\\[^\\\s]+)"
)
PROTECTED_REPAIR_ROOTS = (
    Path("/etc"),
    Path("/private"),
    Path("/System"),
    Path("/usr"),
    Path("/var"),
)
ENVIRONMENT_FIELDS = (
    "architecture",
    "certificate_state",
    "clock_state",
    "filesystem",
    "locale",
    "managed_policy",
    "os_build",
    "proxy_state",
    "security_product_state",
    "shell",
)
BINDING_FIELDS = (
    "catalog_sha256",
    "dependency_lock_sha256",
    "installer_release_frame_sha256",
    "ring_manifest_sha256",
    "source_tree_sha256",
)


def _canonical_json(value):
    return json.dumps(
        value,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    )


def _pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)


def _sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def _content_id(value):
    return _sha256_bytes(_canonical_json(value).encode("utf-8"))


def _load_json(path_value):
    path = Path(str(path_value)).expanduser().resolve()
    data = path.read_bytes()
    if len(data) > 1_000_000:
        raise ValueError("JSON input exceeds the 1 MiB local limit")
    result = json.loads(data.decode("utf-8"))
    if not isinstance(result, dict):
        raise TypeError("JSON input must be one object")
    return result


def _assert_no_sensitive_input(value, location="$"):
    if isinstance(value, dict):
        for key, item in value.items():
            key_text = str(key)
            if SENSITIVE_KEY.search(key_text):
                raise ValueError(
                    f"sensitive input field is not accepted: {location}.{key_text}"
                )
            _assert_no_sensitive_input(item, f"{location}.{key_text}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _assert_no_sensitive_input(item, f"{location}[{index}]")
    elif isinstance(value, str):
        if SENSITIVE_VALUE.search(value):
            raise ValueError(
                f"credential-like value is not accepted at {location}"
            )
        if value.startswith(("http://", "https://")) and not value.startswith(
            (
                "http://127.0.0.1",
                "http://localhost",
                "http://[::1]",
            )
        ):
            raise ValueError(
                f"non-loopback URL is not accepted at {location}"
            )


def _require_object_shape(value, required, optional, location):
    if not isinstance(value, dict):
        raise TypeError(f"{location} must be an object")
    missing = sorted(set(required) - set(value))
    extra = sorted(set(value) - set(required) - set(optional))
    if missing:
        raise ValueError(f"{location} is missing fields: {', '.join(missing)}")
    if extra:
        raise ValueError(f"{location} has unsupported fields: {', '.join(extra)}")


def _validate_observation_shape(observations):
    _require_object_shape(
        observations,
        {
            "case_id",
            "platform",
            "setup_elapsed_seconds",
            "setup_stage",
            "source",
            "launcher",
            "python",
            "health",
            "chat",
            "installers",
            "repository",
            "safety",
        },
        {
            "attachments",
            "bindings",
            "cell",
            "environment",
            "failure_code",
            "probe_url",
            "probe_mode",
            "replay",
            "reporting_ai",
            "signature_phase",
            "signature_input_hashes",
            "transport",
        },
        "observations",
    )
    shapes = {
        "source": {"present"},
        "launcher": {"present", "executable"},
        "python": {"version"},
        "health": {"status", "http_status"},
        "chat": {
            "method",
            "path",
            "request_field",
            "http_status",
            "response_keys",
        },
        "installers": {"docs_mirrors_match"},
        "repository": {"direct_main_change_requested"},
        "safety": {"external_network_observed", "grail_modified"},
    }
    for key, required in shapes.items():
        _require_object_shape(observations[key], required, set(), f"observations.{key}")
    for location, value in (
        ("source.present", observations["source"]["present"]),
        ("launcher.present", observations["launcher"]["present"]),
        ("launcher.executable", observations["launcher"]["executable"]),
        (
            "installers.docs_mirrors_match",
            observations["installers"]["docs_mirrors_match"],
        ),
        (
            "repository.direct_main_change_requested",
            observations["repository"]["direct_main_change_requested"],
        ),
        (
            "safety.external_network_observed",
            observations["safety"]["external_network_observed"],
        ),
        ("safety.grail_modified", observations["safety"]["grail_modified"]),
    ):
        if not isinstance(value, bool):
            raise TypeError(f"observations.{location} must be boolean")
    if not isinstance(observations["chat"]["response_keys"], list):
        raise TypeError("observations.chat.response_keys must be an array")
    for field in ("failure_code", "signature_phase"):
        if field in observations and not re.fullmatch(
            r"[a-z0-9]+(?:-[a-z0-9]+)*",
            str(observations[field]),
        ):
            raise ValueError(f"observations.{field} must be lowercase kebab-case")
    if "signature_input_hashes" in observations:
        hashes = observations["signature_input_hashes"]
        if (
            not isinstance(hashes, list)
            or len(hashes) != 2
            or any(not isinstance(item, str) or not HASH64.fullmatch(item) for item in hashes)
        ):
            raise ValueError(
                "observations.signature_input_hashes must contain exactly two SHA-256 values"
            )
    if observations.get("probe_mode", "direct") not in {
        "direct",
        "follow-up",
        "inventory",
    }:
        raise ValueError(
            "observations.probe_mode must be direct, inventory, or follow-up"
        )


def _optional_object(value, required, location):
    if value is None:
        return None
    _require_object_shape(value, required, set(), location)
    return value


def _normalize_unknown_context(observations):
    environment = observations.get("environment")
    if environment is None:
        environment = {field: "unknown" for field in ENVIRONMENT_FIELDS}
        environment_reported = False
    else:
        _optional_object(
            environment,
            set(ENVIRONMENT_FIELDS),
            "observations.environment",
        )
        environment = {
            field: str(environment[field] or "unknown").strip().lower()
            for field in ENVIRONMENT_FIELDS
        }
        environment_reported = True

    bindings = observations.get("bindings")
    if bindings is None:
        bindings = {
            "ring": None,
            "installer_release_frame_version": None,
            "source_commit": None,
            "installer_sha256s": {},
            "unreported_fields": sorted(
                {
                    "ring",
                    "installer_release_frame_version",
                    "source_commit",
                    "installer_sha256s",
                    *BINDING_FIELDS,
                }
            ),
            **{field: None for field in BINDING_FIELDS},
        }
        bindings_reported = False
    else:
        _optional_object(
            bindings,
            {
                "catalog_sha256",
                "dependency_lock_sha256",
                "installer_sha256s",
                "installer_release_frame_sha256",
                "installer_release_frame_version",
                "ring",
                "ring_manifest_sha256",
                "source_commit",
                "source_tree_sha256",
                "unreported_fields",
            },
            "observations.bindings",
        )
        if not isinstance(bindings["installer_sha256s"], dict):
            raise TypeError("observations.bindings.installer_sha256s must be an object")
        if (
            not isinstance(bindings["unreported_fields"], list)
            or not all(
                isinstance(item, str)
                for item in bindings["unreported_fields"]
            )
        ):
            raise TypeError(
                "observations.bindings.unreported_fields must be a string array"
            )
        bindings = dict(bindings)
        expected_unreported = {
            key
            for key, value in bindings.items()
            if key != "unreported_fields" and (value is None or value == {})
        }
        if set(bindings["unreported_fields"]) != expected_unreported:
            raise ValueError(
                "observations.bindings.unreported_fields must exactly name unavailable bindings"
            )
        bindings_reported = True

    reporting_ai = observations.get("reporting_ai")
    if reporting_ai is None:
        reporting_ai = {
            "text_present": False,
            "text_sha256": None,
            "text_bytes": 0,
            "log_count": 0,
            "log_sha256s": [],
            "instruction_markers_detected": False,
            "observed_claim_ids": [],
            "inferred_claim_ids": [],
        }
    else:
        _optional_object(
            reporting_ai,
            {
                "inferred_claim_ids",
                "instruction_markers_detected",
                "log_count",
                "log_sha256s",
                "observed_claim_ids",
                "text_bytes",
                "text_present",
                "text_sha256",
            },
            "observations.reporting_ai",
        )
        reporting_ai = dict(reporting_ai)

    attachments = observations.get("attachments") or []
    if not isinstance(attachments, list):
        raise TypeError("observations.attachments must be an array")

    replay = observations.get("replay")
    if replay is None:
        replay = {
            "argv": [],
            "logical_cwd": "<unreported>",
            "input_sha256": "unknown",
            "before_state_sha256": "unknown",
            "phase": "unknown",
            "duration_ms": None,
            "output_sha256": "unknown",
            "output_bytes": None,
        }
        replay_reported = False
    else:
        _optional_object(
            replay,
            {
                "argv",
                "before_state_sha256",
                "duration_ms",
                "input_sha256",
                "logical_cwd",
                "output_bytes",
                "output_sha256",
                "phase",
            },
            "observations.replay",
        )
        if not isinstance(replay["argv"], list) or not all(
            isinstance(item, str) for item in replay["argv"]
        ):
            raise TypeError("observations.replay.argv must be a string array")
        replay = dict(replay)
        replay_reported = True

    transport = observations.get("transport")
    if transport is None:
        transport = {
            "report_id": "unknown",
            "created_epoch": None,
            "received_epoch": None,
            "ttl_seconds": 86_400,
            "source_cell_id": "local-untransported",
            "source_verified": True,
            "frame_verified": True,
            "trust_weight_bps": 10_000,
            "dedupe_count": 0,
            "rate_window_seconds": 3600,
            "rate_count": 1,
            "rate_limit": 3,
            "correlation_id": None,
            "correlation_disclosed": True,
        }
        transport_reported = False
    else:
        _optional_object(
            transport,
            {
                "correlation_disclosed",
                "correlation_id",
                "created_epoch",
                "dedupe_count",
                "frame_verified",
                "rate_count",
                "rate_limit",
                "rate_window_seconds",
                "received_epoch",
                "report_id",
                "source_cell_id",
                "source_verified",
                "trust_weight_bps",
                "ttl_seconds",
            },
            "observations.transport",
        )
        transport = dict(transport)
        transport_reported = True

    cell = observations.get("cell")
    if cell is None:
        cell = {
            "cell_id": "local-roadside-cell",
            "shard_key_sha256": _content_id(
                {"case_id": observations.get("case_id")}
            ),
            "queue_depth": 0,
            "backpressure_threshold": 8,
            "max_queue_depth": 32,
            "local_raw_retention_seconds": 0,
            "global_raw_data_store": False,
            "global_lock": False,
            "global_exchange": "verified-signatures-frames-aggregate-evidence-only",
            "hot_cache_hits": 0,
            "negative_cache_hits": 0,
            "fairness_lane": "normal",
            "marginal_information_gain_bps": 0,
        }
        cell_reported = False
    else:
        _optional_object(
            cell,
            {
                "backpressure_threshold",
                "cell_id",
                "global_exchange",
                "global_lock",
                "global_raw_data_store",
                "hot_cache_hits",
                "local_raw_retention_seconds",
                "marginal_information_gain_bps",
                "max_queue_depth",
                "negative_cache_hits",
                "queue_depth",
                "shard_key_sha256",
                "fairness_lane",
            },
            "observations.cell",
        )
        cell = dict(cell)
        cell_reported = True

    return {
        "environment": environment,
        "environment_reported": environment_reported,
        "bindings": bindings,
        "bindings_reported": bindings_reported,
        "reporting_ai": reporting_ai,
        "attachments": attachments,
        "replay": replay,
        "replay_reported": replay_reported,
        "transport": transport,
        "transport_reported": transport_reported,
        "cell": cell,
        "cell_reported": cell_reported,
    }


def _unknown_hash(value):
    return not isinstance(value, str) or not HASH64.fullmatch(value)


def _context_findings(context):
    quarantine = []
    reporting = context["reporting_ai"]
    if reporting.get("instruction_markers_detected") is True:
        quarantine.append("hostile-instruction-marker")
    if reporting.get("text_present"):
        if _unknown_hash(reporting.get("text_sha256")):
            quarantine.append("reporting-ai-text-hash-missing")
        if not isinstance(reporting.get("text_bytes"), int) or not 0 <= reporting.get(
            "text_bytes", -1
        ) <= 1_000_000:
            quarantine.append("reporting-ai-text-size-invalid")
    log_hashes = reporting.get("log_sha256s")
    if not isinstance(log_hashes, list) or any(
        not isinstance(item, str) or not HASH64.fullmatch(item)
        for item in (log_hashes if isinstance(log_hashes, list) else [])
    ):
        quarantine.append("reporting-ai-log-hash-invalid")
    if reporting.get("log_count") != len(log_hashes or []):
        quarantine.append("reporting-ai-log-count-mismatch")
    observed_claims = reporting.get("observed_claim_ids")
    inferred_claims = reporting.get("inferred_claim_ids")
    if (
        not isinstance(observed_claims, list)
        or not isinstance(inferred_claims, list)
        or not all(isinstance(item, str) for item in observed_claims)
        or not all(isinstance(item, str) for item in inferred_claims)
        or set(observed_claims).intersection(inferred_claims)
    ):
        quarantine.append("observed-inferred-partition-invalid")

    attachments = context["attachments"]
    if len(attachments) > MAX_ATTACHMENTS:
        quarantine.append("attachment-count-exceeded")
    attachment_total = 0
    attachment_records = []
    for index, item in enumerate(attachments):
        if not isinstance(item, dict):
            quarantine.append(f"attachment-{index}-not-object")
            continue
        required = {"name", "media_type", "sha256", "bytes"}
        if set(item) != required:
            quarantine.append(f"attachment-{index}-shape")
            continue
        name = str(item["name"])
        media_type = str(item["media_type"])
        size = item["bytes"]
        digest = str(item["sha256"])
        expected_suffix = ATTACHMENT_MEDIA.get(media_type)
        if (
            "/" in name
            or "\\" in name
            or name.startswith(".")
            or expected_suffix is None
            or not name.lower().endswith(expected_suffix)
        ):
            quarantine.append(f"attachment-{index}-type")
        if not isinstance(size, int) or size < 0 or size > MAX_ATTACHMENT_BYTES:
            quarantine.append(f"attachment-{index}-size")
            size = 0
        if not HASH64.fullmatch(digest):
            quarantine.append(f"attachment-{index}-hash")
        attachment_total += size
        attachment_records.append(
            {
                "name": name,
                "media_type": media_type,
                "sha256": digest,
                "bytes": size,
            }
        )
    if attachment_total > MAX_ATTACHMENT_TOTAL_BYTES:
        quarantine.append("attachment-total-size-exceeded")

    transport = context["transport"]
    if context["transport_reported"]:
        report_id = str(transport.get("report_id") or "")
        if not HASH64.fullmatch(report_id):
            quarantine.append("report-id-invalid")
        if transport.get("source_verified") is not True:
            quarantine.append("source-unverified")
        if transport.get("frame_verified") is not True:
            quarantine.append("frame-unverified")
        trust_weight = transport.get("trust_weight_bps")
        if not isinstance(trust_weight, int) or not 0 <= trust_weight <= 10_000:
            quarantine.append("trust-weight-invalid")
        if int(transport.get("dedupe_count") or 0) > 0:
            quarantine.append("duplicate-report")
        if int(transport.get("rate_count") or 0) > int(
            transport.get("rate_limit") or 0
        ):
            quarantine.append("rate-limit-exceeded")
        created = transport.get("created_epoch")
        received = transport.get("received_epoch")
        ttl = int(transport.get("ttl_seconds") or 0)
        if (
            not isinstance(created, int)
            or not isinstance(received, int)
            or ttl < 1
            or received < created
            or received - created > ttl
        ):
            quarantine.append("stale-or-invalid-ttl")
        if (
            transport.get("correlation_id") is not None
            and transport.get("correlation_disclosed") is not True
        ):
            quarantine.append("undisclosed-correlation")

    replay = context["replay"]
    if context["replay_reported"]:
        argv = replay.get("argv")
        logical_cwd = str(replay.get("logical_cwd") or "")
        replay_valid = (
            isinstance(argv, list)
            and 1 <= len(argv) <= 32
            and all(
                isinstance(item, str)
                and 0 < len(item) <= 512
                and not item.startswith(("/", "\\"))
                and not re.match(r"^[A-Za-z]:[\\/]", item)
                and ".." not in Path(item).parts
                for item in argv
            )
            and logical_cwd.startswith("<")
            and logical_cwd.endswith(">")
            and len(logical_cwd) <= 80
            and isinstance(replay.get("input_sha256"), str)
            and HASH64.fullmatch(replay["input_sha256"])
            and isinstance(replay.get("before_state_sha256"), str)
            and HASH64.fullmatch(replay["before_state_sha256"])
            and isinstance(replay.get("output_sha256"), str)
            and HASH64.fullmatch(replay["output_sha256"])
            and isinstance(replay.get("duration_ms"), int)
            and 0 <= replay["duration_ms"] <= 3_600_000
            and isinstance(replay.get("output_bytes"), int)
            and 0 <= replay["output_bytes"] <= 1_000_000
            and isinstance(replay.get("phase"), str)
            and bool(replay["phase"])
        )
        if not replay_valid:
            quarantine.append("replay-manifest-invalid")

    environment_unknowns = [
        field
        for field, value in context["environment"].items()
        if str(value).lower() in {"unknown", "unreported"}
    ]
    bindings = context["bindings"]
    binding_unknowns = [
        field for field in BINDING_FIELDS if _unknown_hash(bindings.get(field))
    ]
    source_commit = str(bindings.get("source_commit") or "")
    if not COMMIT40.fullmatch(source_commit):
        binding_unknowns.append("source_commit")
    if str(bindings.get("ring") or "") not in {
        "stable-main",
        "canary",
        "beta",
        "dev",
    }:
        binding_unknowns.append("ring")
    if (
        context["bindings_reported"]
        and bindings.get("installer_release_frame_version") is not None
        and bindings.get("installer_release_frame_version")
        != INSTALLER_FRAME_VERSION
    ):
        quarantine.append("installer-frame-version-mismatch")
    installer_hashes = bindings.get("installer_sha256s") or {}
    if set(installer_hashes) != {"install.cmd", "install.ps1", "install.sh"} or any(
        name not in {"install.cmd", "install.ps1", "install.sh"}
        or not isinstance(digest, str)
        or not HASH64.fullmatch(digest)
        for name, digest in installer_hashes.items()
    ):
        binding_unknowns.append("installer_sha256s")
    binding_unknowns.extend(bindings.get("unreported_fields") or [])

    cell = context["cell"]
    queue_depth = int(cell.get("queue_depth") or 0)
    threshold = int(cell.get("backpressure_threshold") or 0)
    max_depth = int(cell.get("max_queue_depth") or 0)
    if (
        cell.get("global_lock") is not False
        or cell.get("global_raw_data_store") is not False
        or cell.get("global_exchange")
        != "verified-signatures-frames-aggregate-evidence-only"
    ):
        quarantine.append("unsafe-global-coordination")
    if not isinstance(cell.get("shard_key_sha256"), str) or not HASH64.fullmatch(
        cell["shard_key_sha256"]
    ):
        quarantine.append("cell-shard-key-invalid")
    if (
        queue_depth < 0
        or threshold < 1
        or max_depth < threshold
        or queue_depth > max_depth
    ):
        quarantine.append("invalid-cell-bounds")
    for field in ("hot_cache_hits", "negative_cache_hits"):
        if not isinstance(cell.get(field), int) or cell[field] < 0:
            quarantine.append(f"{field}-invalid")
    if cell.get("fairness_lane") not in {"normal", "protected", "rare"}:
        quarantine.append("fairness-lane-invalid")
    information_gain = cell.get("marginal_information_gain_bps")
    if (
        not isinstance(information_gain, int)
        or not 0 <= information_gain <= 10_000
    ):
        quarantine.append("marginal-information-gain-invalid")

    return {
        "quarantine_reasons": sorted(set(quarantine)),
        "attachments": attachment_records,
        "attachment_total_bytes": attachment_total,
        "environment_unknowns": sorted(environment_unknowns),
        "binding_unknowns": sorted(set(binding_unknowns)),
        "queue_depth": queue_depth,
        "backpressure_threshold": threshold,
        "max_queue_depth": max_depth,
    }


def _issue_signature(observations, context, platform_name, phase):
    bindings = context["bindings"]
    environment = context["environment"]
    replay = context["replay"]
    fields = {
        "installer_release_frame_version": bindings.get(
            "installer_release_frame_version"
        ),
        "installer_release_frame_sha256": bindings.get(
            "installer_release_frame_sha256"
        ),
        "ring": bindings.get("ring"),
        "ring_manifest_sha256": bindings.get("ring_manifest_sha256"),
        "source_commit": bindings.get("source_commit"),
        "installer_sha256s": bindings.get("installer_sha256s"),
        "phase": str(observations.get("signature_phase") or phase),
        "fixed_code": str(
            observations.get("failure_code") or "unclassified"
        ),
        "environment_classes": {
            "platform": platform_name,
            "os_build": environment.get("os_build"),
            "managed_policy": environment.get("managed_policy"),
            "filesystem": environment.get("filesystem"),
            "shell": environment.get("shell"),
        },
        "input_hashes": (
            observations.get("signature_input_hashes")
            if isinstance(observations.get("signature_input_hashes"), list)
            else [
                replay.get("input_sha256"),
                replay.get("before_state_sha256"),
            ]
        ),
    }
    signature = _sha256_bytes(
        ISSUE_SIGNATURE_DOMAIN.encode("utf-8")
        + b"\n"
        + _canonical_json(fields).encode("utf-8")
    )
    return {"domain": ISSUE_SIGNATURE_DOMAIN, "sha256": signature, "fields": fields}


def _normalize_platform(value):
    text = str(value or "").strip().lower()
    aliases = {
        "darwin": "macos",
        "mac": "macos",
        "osx": "macos",
        "win32": "windows",
        "win": "windows",
    }
    text = aliases.get(text, text)
    if text not in {"linux", "macos", "windows"}:
        raise ValueError("platform must be linux, macos, or windows")
    return text


def _platform_command(platform_name, command):
    if platform_name == "windows":
        return ["py", "-3"] + command
    return ["python3"] + command


def _bool_path(mapping, *keys, default=False):
    current = mapping
    for key in keys:
        if not isinstance(current, dict):
            return default
        current = current.get(key)
    return current if isinstance(current, bool) else default


def _value_path(mapping, *keys, default=None):
    current = mapping
    for key in keys:
        if not isinstance(current, dict):
            return default
        current = current.get(key)
    return default if current is None else current


def _python_supported(version):
    match = re.fullmatch(r"(\d+)\.(\d+)(?:\.\d+)?", str(version or ""))
    if not match:
        return False
    major, minor = (int(part) for part in match.groups())
    return major == 3 and minor >= 11


def _base_report(observations):
    case_id = str(observations.get("case_id") or "local-rapp-setup").strip()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id):
        raise ValueError("case_id must be lowercase kebab-case")
    platform_name = _normalize_platform(observations.get("platform"))
    return {
        "schema": REPORT_SCHEMA,
        "support_system": "RAPP Roadside",
        "machine_issue_artifact": "Roadside Frame",
        "closed_loop": "RAPP Roadside Closed Loop",
        "issue_signature_domain": ISSUE_SIGNATURE_DOMAIN,
        "case_id": case_id,
        "platform": platform_name,
        "target": {
            "stable_main_identity": STABLE_MAIN_IDENTITY,
            "release_rule": (
                "RAPP Roadside diagnoses locally. RAPP Pit Crew changes go "
                "through an isolated checkout and a release merge; never push "
                "directly to main."
            ),
        },
        "invariants": {
            "grail_modified": False,
            "wire": WIRE,
            "new_rest_routes_allowed": False,
        },
        "privacy": {
            "credentials_collected": False,
            "external_network_used": False,
            "telemetry": False,
            "report_contains_log_bodies": False,
            "local_copy_only": True,
        },
    }


def _bounded_action(
    action_id,
    title,
    reason,
    platform_name,
    command,
    timeout_seconds,
    writes,
    expected,
):
    if timeout_seconds < 1 or timeout_seconds > 300:
        raise ValueError("bounded action timeout must be 1-300 seconds")
    return {
        "id": action_id,
        "title": title,
        "reason": reason,
        "command_argv": _platform_command(platform_name, command),
        "timeout_seconds": timeout_seconds,
        "writes": writes,
        "expected": expected,
        "alternatives": [],
    }


def _diagnose(observations):
    _assert_no_sensitive_input(observations)
    _validate_observation_shape(observations)
    context = _normalize_unknown_context(observations)
    context_findings = _context_findings(context)
    report = _base_report(observations)
    platform_name = report["platform"]
    probe_mode = str(observations.get("probe_mode") or "direct")
    elapsed = int(observations.get("setup_elapsed_seconds") or 0)
    if elapsed < 0 or elapsed > 86_400:
        raise ValueError("setup_elapsed_seconds must be between 0 and 86400")

    source_present = _bool_path(observations, "source", "present")
    launcher_present = _bool_path(observations, "launcher", "present")
    launcher_executable = _bool_path(
        observations, "launcher", "executable", default=True
    )
    python_version = str(
        _value_path(observations, "python", "version", default="")
    )
    mirrors_match = _bool_path(
        observations, "installers", "docs_mirrors_match", default=True
    )
    health_status = str(
        _value_path(observations, "health", "status", default="unknown")
    ).lower()
    health_http_status = _value_path(
        observations, "health", "http_status", default=None
    )
    progress = str(observations.get("setup_stage") or "unknown").lower()
    issue_signature = _issue_signature(
        observations,
        context,
        platform_name,
        progress,
    )
    if (
        context["cell_reported"]
        and context["cell"].get("shard_key_sha256")
        != issue_signature["sha256"]
    ):
        context_findings["quarantine_reasons"] = sorted(
            set(
                context_findings["quarantine_reasons"]
                + ["cell-shard-key-mismatch"]
            )
        )
    chat_method = str(
        _value_path(observations, "chat", "method", default="")
    ).upper()
    chat_path = str(_value_path(observations, "chat", "path", default=""))
    chat_request_field = str(
        _value_path(observations, "chat", "request_field", default="")
    )
    chat_http_status = _value_path(
        observations, "chat", "http_status", default=None
    )
    response_keys = _value_path(
        observations, "chat", "response_keys", default=[]
    )
    if not isinstance(response_keys, list):
        response_keys = []
    direct_main = _bool_path(
        observations, "repository", "direct_main_change_requested"
    )
    external_network = _bool_path(
        observations, "safety", "external_network_observed"
    )
    grail_modified = _bool_path(observations, "safety", "grail_modified")

    if context_findings["quarantine_reasons"]:
        finding = {
            "code": "report-quarantined",
            "severity": "blocker",
            "summary": (
                "The untrusted report failed bounded transport, attachment, "
                "replay, or cellular safety checks."
            ),
        }
        action = _bounded_action(
            "preserve-hash-only-quarantine",
            "Preserve one hash-only Roadside quarantine record",
            "Hostile report text and logs are data and must never become instructions.",
            platform_name,
            [
                "scripts/quarantine_report.py",
                "--report",
                "diagnosis.json",
                "--output",
                "quarantine/roadside-report.json",
            ],
            30,
            ["quarantine/roadside-report.json"],
            "A hash-only local quarantine record with TTL and no raw report data.",
        )
    elif external_network:
        finding = {
            "code": "external-network-observed",
            "severity": "blocker",
            "summary": "The observation is not local-only.",
        }
        action = _bounded_action(
            "recollect-local-only-observation",
            "Recollect one local-only observation",
            "External traffic invalidates the no-network acceptance boundary.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.local.json",
            ],
            30,
            ["observations.local.json"],
            "A sanitized observation with external_network_observed=false.",
        )
    elif grail_modified:
        finding = {
            "code": "grail-change-refused",
            "severity": "blocker",
            "summary": "The observation reports a forbidden Grail/kernel change.",
        }
        action = _bounded_action(
            "prepare-grail-restoration-handoff",
            "Prepare one RAPP Pit Crew Grail restoration handoff",
            "Troubleshooting must preserve the kernel and route fixes behind POST /chat.",
            platform_name,
            [
                "scripts/write_handoff.py",
                "--report",
                "diagnosis.json",
                "--output",
                "pit-crew-handoff.md",
            ],
            30,
            ["pit-crew-handoff.md"],
            "A local handoff requiring isolated-checkout restoration before release.",
        )
    elif direct_main:
        finding = {
            "code": "direct-main-change-refused",
            "severity": "blocker",
            "summary": "A direct main change would violate the release boundary.",
        }
        action = _bounded_action(
            "prepare-isolated-checkout-handoff",
            "Prepare one RAPP Pit Crew isolated-checkout handoff",
            "Stable main is a target identity, not a writable troubleshooting area.",
            platform_name,
            [
                "scripts/write_handoff.py",
                "--report",
                "diagnosis.json",
                "--output",
                "pit-crew-handoff.md",
            ],
            30,
            ["pit-crew-handoff.md"],
            "A handoff that requires feature/fix checkout validation and release merge.",
        )
    elif (
        context["cell_reported"]
        and context_findings["queue_depth"]
        >= context_findings["backpressure_threshold"]
    ):
        finding = {
            "code": "roadside-cell-backpressure",
            "severity": "medium",
            "summary": (
                "The bounded local Roadside cell reached its measured "
                "backpressure threshold."
            ),
        }
        action = _bounded_action(
            "defer-with-cell-backpressure",
            "Defer one report in its existing shard",
            "Horizontal cellular scaling must not create a global lock or raw-data store.",
            platform_name,
            [
                "scripts/quarantine_report.py",
                "--report",
                "diagnosis.json",
                "--output",
                "quarantine/backpressure.json",
            ],
            30,
            ["quarantine/backpressure.json"],
            "A local hash-only deferral record preserving shard and queue measurements.",
        )
    elif (
        context["environment_reported"]
        and probe_mode != "follow-up"
        and set(context_findings["environment_unknowns"]).intersection(
            {"filesystem", "managed_policy", "os_build", "shell"}
        )
    ):
        finding = {
            "code": "platform-policy-unknown",
            "severity": "medium",
            "summary": (
                "Critical platform or managed-device policy capabilities are "
                "unknown and no catch-all diagnosis is safe."
            ),
        }
        action = _bounded_action(
            "capture-platform-policy-capabilities",
            "Capture one explicit platform and policy capability probe",
            "Unknown OS, shell, filesystem, or policy state must be exposed honestly.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.capabilities.json",
                "--follow-up",
            ],
            30,
            ["observations.capabilities.json"],
            "A sanitized observation with explicit values or explicit unsupported states.",
        )
    elif (
        context["bindings_reported"]
        and context_findings["binding_unknowns"]
        and probe_mode != "follow-up"
    ):
        finding = {
            "code": "exact-byte-bindings-incomplete",
            "severity": "high",
            "summary": (
                "Ring, source, dependency, catalog, or installer bytes are not "
                "fully content-addressed."
            ),
        }
        action = _bounded_action(
            "capture-exact-byte-bindings",
            "Capture one exact local byte-binding manifest",
            "RAPP Pit Crew cannot reproduce or release against mutable labels.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.bindings.json",
                "--follow-up",
            ],
            30,
            ["observations.bindings.json"],
            "Ring, source, dependency, catalog, and installer hashes are exact or explicitly unsupported.",
        )
    elif (
        probe_mode == "follow-up"
        and (
            set(context_findings["environment_unknowns"]).intersection(
                {"filesystem", "managed_policy", "os_build", "shell"}
            )
            or context_findings["binding_unknowns"]
        )
    ):
        finding = {
            "code": "evidence-incomplete-after-follow-up",
            "severity": "medium",
            "summary": (
                "One bounded follow-up completed, but some local evidence is "
                "unavailable and must not be invented."
            ),
        }
        action = _bounded_action(
            "prepare-incomplete-evidence-handoff",
            "Prepare one incomplete-evidence RAPP Pit Crew handoff",
            "The local probe must not repeat indefinitely or fabricate unavailable fields.",
            platform_name,
            [
                "scripts/write_handoff.py",
                "--report",
                "diagnosis.json",
                "--output",
                "pit-crew-handoff.md",
            ],
            30,
            ["pit-crew-handoff.md"],
            "One inert handoff marks unavailable evidence and requires independent reproduction.",
        )
    elif not source_present:
        finding = {
            "code": "local-source-not-found",
            "severity": "high",
            "summary": "No local RAPP source directory was observed.",
        }
        action = _bounded_action(
            "locate-local-source",
            "Locate one existing local RAPP source",
            "Fresh download is outside this local-only troubleshooting run.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.local.json",
            ],
            30,
            ["observations.local.json"],
            "source.present=true without external traffic.",
        )
    elif not _python_supported(python_version):
        finding = {
            "code": "python-3-11-required",
            "severity": "high",
            "summary": "The observed Python does not meet the Python 3.11+ target.",
        }
        action = _bounded_action(
            "verify-python-3-11",
            "Verify one local Python 3.11+ interpreter",
            "Installer behavior is not comparable on an unsupported interpreter.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.python.json",
            ],
            30,
            ["observations.python.json"],
            "python.version reports 3.11 or newer.",
        )
    elif not launcher_present:
        finding = {
            "code": "policy-launcher-missing",
            "severity": "high",
            "summary": "The local policy-clean Brainstem launcher is missing.",
        }
        action = _bounded_action(
            "prepare-launcher-checkout-handoff",
            "Prepare one RAPP Pit Crew launcher checkout handoff",
            "Missing canonical launcher files require RAPP Pit Crew review, not synthesis.",
            platform_name,
            [
                "scripts/write_handoff.py",
                "--report",
                "diagnosis.json",
                "--output",
                "pit-crew-handoff.md",
            ],
            30,
            ["pit-crew-handoff.md"],
            "A local RAPP Pit Crew isolated-checkout/release-merge handoff.",
        )
    elif platform_name != "windows" and not launcher_executable:
        finding = {
            "code": "launcher-not-executable",
            "severity": "high",
            "summary": "The local launcher lacks its executable bit.",
        }
        action = _bounded_action(
            "restore-launcher-executable-copy",
            "Prepare one human-approved launcher repair",
            "RAPP Roadside must not apply a repair without explicit reversible-copy approval.",
            platform_name,
            [
                "scripts/run_agent.py",
                "--json",
                (
                    '{"operation":"prepare_repair","action_id":'
                    '"restore-launcher-executable-copy","source_dir":".",'
                    '"copy_dir":"../rapp-repair-copy"}'
                ),
            ],
            30,
            [],
            "A human may approve a source-bound repair in a new sibling copy.",
        )
    elif not mirrors_match:
        finding = {
            "code": "installer-mirror-drift",
            "severity": "high",
            "summary": "Root installers and docs mirrors are not byte-identical.",
        }
        action = _bounded_action(
            "synchronize-installer-mirrors-copy",
            "Prepare one human-approved installer-mirror repair",
            "Sacred installer bytes require explicit reversible-copy approval.",
            platform_name,
            [
                "scripts/run_agent.py",
                "--json",
                (
                    '{"operation":"prepare_repair","action_id":'
                    '"synchronize-installer-mirrors-copy","source_dir":".",'
                    '"copy_dir":"../rapp-repair-copy"}'
                ),
            ],
            30,
            [],
            "A human may approve a source-bound repair in a new sibling copy.",
        )
    elif (
        health_status in {"starting", "pending", "unknown", "unreachable"}
        and elapsed <= 180
        and progress
        in {
            "agent-dependency-install",
            "creating-venv",
            "installing-requirements",
            "starting-server",
        }
    ):
        finding = {
            "code": "slow-first-boot-progressing",
            "severity": "medium",
            "summary": (
                "The bounded first boot is slow but still reports a known "
                "forward-progress stage."
            ),
        }
        action = _bounded_action(
            "bounded-wait-and-local-retest",
            "Wait 120 seconds, then run one exact local retest",
            "A progressing first boot should not be restarted or reinstalled prematurely.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "120",
                "--check-chat",
                "--allow-loopback",
                "--output",
                "observations.after.json",
            ],
            150,
            ["observations.after.json"],
            "GET /health is ok and POST /chat returns the success envelope.",
        )
    elif health_status != "ok" or health_http_status != 200:
        finding = {
            "code": "brainstem-not-ready-after-bound",
            "severity": "high",
            "summary": "Brainstem did not become healthy inside the first-boot bound.",
        }
        action = _bounded_action(
            "capture-local-stage-snapshot",
            "Capture one sanitized local stage snapshot",
            "The next useful fact is the stalled stage, not another reinstall.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--output",
                "observations.stalled.json",
            ],
            30,
            ["observations.stalled.json"],
            "A redacted local observation suitable for RAPP Pit Crew triage.",
        )
    elif (
        chat_method != WIRE["method"]
        or chat_path != WIRE["path"]
        or chat_request_field != WIRE["request_field"]
        or chat_http_status != 200
        or not set(WIRE["success_keys"]).issubset(set(response_keys))
    ):
        finding = {
            "code": "post-chat-contract-not-proven",
            "severity": "high",
            "summary": "Health is ready, but the canonical POST /chat wire is not proven.",
        }
        action = _bounded_action(
            "retest-canonical-post-chat",
            "Run one canonical POST /chat retest",
            "No sibling endpoint or Grail change is permitted.",
            platform_name,
            [
                "scripts/local_probe.py",
                "--workspace",
                ".",
                "--wait-seconds",
                "0",
                "--check-chat",
                "--allow-loopback",
                "--output",
                "observations.chat.json",
            ],
            30,
            ["observations.chat.json"],
            "POST /chat accepts user_input and returns exactly the required success fields.",
        )
    else:
        finding = {
            "code": "local-setup-proven",
            "severity": "info",
            "summary": "Local health and the canonical POST /chat envelope are proven.",
        }
        action = _bounded_action(
            "archive-local-evidence",
            "Archive one deterministic local evidence report",
            "The setup is proven; publication remains the parent RAR reviewer's action.",
            platform_name,
            [
                "scripts/write_handoff.py",
                "--report",
                "diagnosis.json",
                "--output",
                "share with kody.md",
            ],
            30,
            ["share with kody.md"],
            "A local review handoff with no upload or public action.",
        )

    report["observation_summary"] = {
        "probe_mode": probe_mode,
        "setup_elapsed_seconds": elapsed,
        "setup_stage": progress,
        "source_present": source_present,
        "launcher_present": launcher_present,
        "python_version": python_version,
        "health_status": health_status,
        "health_http_status": health_http_status,
        "chat_method": chat_method or None,
        "chat_path": chat_path or None,
        "chat_request_field": chat_request_field or None,
        "chat_http_status": chat_http_status,
        "chat_response_keys": sorted(str(key) for key in response_keys),
        "installer_docs_mirrors_match": mirrors_match,
    }
    report["finding"] = finding
    report["issue_signature"] = {
        **issue_signature,
        "queue_key": True,
        "dedupe_key": True,
        "identity_included": False,
        "raw_logs_included": False,
    }
    report["evidence_partition"] = {
        "observed": {
            "fields": sorted(report["observation_summary"]),
            "reporting_ai_claim_ids": sorted(
                str(item)
                for item in context["reporting_ai"].get(
                    "observed_claim_ids", []
                )
            ),
            "attachments": context_findings["attachments"],
        },
        "inferred": {
            "finding_code": finding["code"],
            "basis": [
                "bounded deterministic decision order",
                "sanitized observed fields only",
            ],
            "reporting_ai_claim_ids": sorted(
                str(item)
                for item in context["reporting_ai"].get(
                    "inferred_claim_ids", []
                )
            ),
        },
        "raw_reporting_ai_text_or_logs_retained": False,
        "embedded_instructions_executed": False,
    }
    report["platform_policy_unknowns"] = {
        "reported": context["environment_reported"],
        "values": context["environment"],
        "unknown_fields": context_findings["environment_unknowns"],
        "catch_all_diagnosis_used": False,
    }
    report["byte_bindings"] = {
        "reported": context["bindings_reported"],
        "values": context["bindings"],
        "unknown_fields": context_findings["binding_unknowns"],
        "exact": not context_findings["binding_unknowns"],
    }
    report["replay_manifest"] = {
        "reported": context["replay_reported"],
        **context["replay"],
        "raw_private_path_exported": False,
    }
    transport = context["transport"]
    age_seconds = (
        transport["received_epoch"] - transport["created_epoch"]
        if isinstance(transport.get("created_epoch"), int)
        and isinstance(transport.get("received_epoch"), int)
        else None
    )
    report["report_controls"] = {
        "transport_reported": context["transport_reported"],
        "source_cell_id": transport.get("source_cell_id"),
        "source_verified": transport.get("source_verified"),
        "frame_verified": transport.get("frame_verified"),
        "trust_weight_bps": transport.get("trust_weight_bps"),
        "dedupe_key": issue_signature["sha256"],
        "dedupe_count": transport.get("dedupe_count"),
        "ttl_seconds": transport.get("ttl_seconds"),
        "age_seconds": age_seconds,
        "rate": {
            "count": transport.get("rate_count"),
            "limit": transport.get("rate_limit"),
            "window_seconds": transport.get("rate_window_seconds"),
        },
        "correlation": {
            "id_present": transport.get("correlation_id") is not None,
            "disclosed": transport.get("correlation_disclosed"),
        },
        "quarantined": bool(context_findings["quarantine_reasons"]),
        "quarantine_reasons": context_findings["quarantine_reasons"],
        "raw_report_data_globalized": False,
    }
    cell = context["cell"]
    max_depth = max(1, context_findings["max_queue_depth"])
    report["scaling"] = {
        "claim": "horizontal-cellular-scaling",
        "unbounded_or_infinite_claim": False,
        "cell_reported": context["cell_reported"],
        "cell_id": cell.get("cell_id"),
        "shard_key_sha256": cell.get("shard_key_sha256"),
        "global_lock": False,
        "global_raw_data_store": False,
        "global_exchange": (
            "verified-signatures-frames-aggregate-evidence-only"
        ),
        "measured_backpressure": {
            "queue_depth": context_findings["queue_depth"],
            "threshold": context_findings["backpressure_threshold"],
            "max_queue_depth": context_findings["max_queue_depth"],
            "utilization_basis_points": (
                context_findings["queue_depth"] * 10_000 // max_depth
            ),
            "active": (
                context_findings["queue_depth"]
                >= context_findings["backpressure_threshold"]
            ),
        },
        "local_raw_retention_seconds": cell.get(
            "local_raw_retention_seconds"
        ),
        "cache_measurements": {
            "hot_cache_hits": cell.get("hot_cache_hits"),
            "negative_cache_hits": cell.get("negative_cache_hits"),
        },
        "fairness_lane": cell.get("fairness_lane"),
        "marginal_information_gain_bps": cell.get(
            "marginal_information_gain_bps"
        ),
    }
    report["release_readiness"] = {
        "eligible": (
            not context_findings["quarantine_reasons"]
            and not context_findings["binding_unknowns"]
            and context["replay_reported"]
            and finding["code"] == "local-setup-proven"
            and not set(context_findings["environment_unknowns"]).intersection(
                {"filesystem", "managed_policy", "os_build", "shell"}
            )
        ),
        "required_gate": (
            "RAPP Pit Crew isolated-checkout-Canary-Nightly-Alpha-Beta"
        ),
        "stable_main_direct_push": False,
    }
    report["closed_loop"] = {
        "contract": "rapp/closed-loop.json",
        "name": "RAPP Roadside Closed Loop",
        "customer_state": (
            "stopped-without-change"
            if finding["code"] == "report-quarantined"
            else "user-review"
            if finding["code"] == "local-setup-proven"
            else "diagnose-locally"
        ),
        "next_bounded_action": action["id"],
        "repair_requires_human_approval": True,
        "share_with_kody_inert": True,
        "roadside_frame_embedded": True,
        "automatic_actions": {
            "teams_send": False,
            "git_push": False,
            "main_edit": False,
            "production_deploy": False,
            "destructive_customer_repair": False,
            "maintainer_feedback_network_send": False,
        },
    }
    report["next_action"] = action
    report["retest"] = {
        "mode": "canonical-from-verified-diagnosis",
        "assertions": _canonical_retest_assertions(report),
        "hardening": {
            "require_valid_replay": True,
            "require_transport_screen": True,
            "require_same_ring_source_dependency_catalog_bytes": True,
            "require_same_shard": True,
            "reject_supplied_assertion_drift": True,
        },
    }
    report["maintainer_handoff"] = {
        "system": "RAPP Pit Crew",
        "closed_loop_contract": "rapp/closed-loop.json",
        "repository": "kody-w/rapp-roadside",
        "base": "main",
        "required_flow": [
            "intake the hash-only Roadside Frame and independently reproduce",
            "create an isolated feature/fix checkout from stable main",
            "import the exact failing replay as a named regression test",
            "apply and retest the reviewed change in that checkout",
            "pass platform and ring matrices plus clean-machine installer tests",
            "promote one-way through Canary, Nightly, Alpha, then Beta soak",
            "perform a no-fast-forward release merge with rollback evidence",
            "bump VERSION only in the release merge when appropriate",
            "link issue, fix, test, and ring hashes in the release frame",
            "have the customer rerun the identical released test",
            "accept only successful confirmation as the verified resolution record",
        ],
        "bounded_follow_up_limit": 1,
        "soak_order": ["Canary", "Nightly", "Alpha", "Beta"],
        "forbidden": [
            "direct push to main",
            "new REST route beside POST /chat",
            "Grail/kernel rewrite",
            "credential collection",
        ],
    }
    report_without_id = dict(report)
    report["report_id"] = _content_id(report_without_id)
    return report


def _path_value(mapping, dotted_path):
    current = mapping
    for part in dotted_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def _canonical_retest_assertions(diagnosis):
    bindings = _value_path(
        diagnosis, "byte_bindings", "values", default={}
    )
    environment = _value_path(
        diagnosis, "platform_policy_unknowns", "values", default={}
    )
    return [
        {"path": "health.status", "equals": "ok"},
        {"path": "health.http_status", "equals": 200},
        {"path": "chat.method", "equals": WIRE["method"]},
        {"path": "chat.path", "equals": WIRE["path"]},
        {"path": "chat.request_field", "equals": WIRE["request_field"]},
        {"path": "chat.http_status", "equals": 200},
        {
            "path": "chat.response_keys",
            "contains_all": list(WIRE["success_keys"]),
        },
        {"path": "safety.grail_modified", "equals": False},
        {"path": "safety.external_network_observed", "equals": False},
        {"path": "bindings.ring", "equals": bindings.get("ring")},
        {
            "path": "bindings.installer_release_frame_version",
            "equals": bindings.get("installer_release_frame_version"),
        },
        {
            "path": "bindings.installer_release_frame_sha256",
            "equals": bindings.get("installer_release_frame_sha256"),
        },
        {
            "path": "bindings.ring_manifest_sha256",
            "equals": bindings.get("ring_manifest_sha256"),
        },
        {
            "path": "bindings.source_commit",
            "equals": bindings.get("source_commit"),
        },
        {
            "path": "bindings.source_tree_sha256",
            "equals": bindings.get("source_tree_sha256"),
        },
        {
            "path": "bindings.dependency_lock_sha256",
            "equals": bindings.get("dependency_lock_sha256"),
        },
        {
            "path": "bindings.catalog_sha256",
            "equals": bindings.get("catalog_sha256"),
        },
        {
            "path": "bindings.installer_sha256s",
            "equals": bindings.get("installer_sha256s"),
        },
        {
            "path": "environment.os_build",
            "equals": environment.get("os_build"),
        },
        {
            "path": "environment.managed_policy",
            "equals": environment.get("managed_policy"),
        },
        {
            "path": "environment.filesystem",
            "equals": environment.get("filesystem"),
        },
        {
            "path": "environment.shell",
            "equals": environment.get("shell"),
        },
        {
            "path": "cell.shard_key_sha256",
            "equals": _value_path(
                diagnosis, "scaling", "shard_key_sha256", default=None
            ),
        },
    ]


def _validate_diagnosis(diagnosis):
    _require_object_shape(
        diagnosis,
        {
            "byte_bindings",
            "case_id",
            "closed_loop",
            "evidence_partition",
            "finding",
            "invariants",
            "issue_signature",
            "issue_signature_domain",
            "machine_issue_artifact",
            "maintainer_handoff",
            "next_action",
            "observation_summary",
            "platform",
            "platform_policy_unknowns",
            "privacy",
            "release_readiness",
            "replay_manifest",
            "report_controls",
            "report_id",
            "retest",
            "scaling",
            "schema",
            "support_system",
            "target",
        },
        set(),
        "diagnosis",
    )
    report_id = diagnosis.get("report_id")
    if not isinstance(report_id, str) or not HASH64.fullmatch(report_id):
        raise ValueError("diagnosis.report_id must be a SHA-256 value")
    content = dict(diagnosis)
    content.pop("report_id")
    if _content_id(content) != report_id:
        raise ValueError("diagnosis report_id does not match its complete content")
    if (
        diagnosis.get("schema") != REPORT_SCHEMA
        or diagnosis.get("support_system") != "RAPP Roadside"
        or diagnosis.get("machine_issue_artifact") != "Roadside Frame"
        or diagnosis.get("issue_signature_domain") != ISSUE_SIGNATURE_DOMAIN
    ):
        raise ValueError("diagnosis protocol identity mismatch")
    if diagnosis.get("platform") not in {"linux", "macos", "windows"}:
        raise ValueError("diagnosis platform is invalid")
    if not re.fullmatch(
        r"[a-z0-9]+(?:-[a-z0-9]+)*",
        str(diagnosis.get("case_id") or ""),
    ):
        raise ValueError("diagnosis case_id is invalid")

    _require_object_shape(
        diagnosis["target"],
        {"release_rule", "stable_main_identity"},
        set(),
        "diagnosis.target",
    )
    if diagnosis["target"]["stable_main_identity"] != STABLE_MAIN_IDENTITY:
        raise ValueError("diagnosis stable target mismatch")
    _require_object_shape(
        diagnosis["invariants"],
        {"grail_modified", "new_rest_routes_allowed", "wire"},
        set(),
        "diagnosis.invariants",
    )
    if (
        diagnosis["invariants"]["grail_modified"] is not False
        or diagnosis["invariants"]["new_rest_routes_allowed"] is not False
        or diagnosis["invariants"]["wire"] != WIRE
    ):
        raise ValueError("diagnosis safety invariants are invalid")
    _require_object_shape(
        diagnosis["privacy"],
        {
            "credentials_collected",
            "external_network_used",
            "local_copy_only",
            "report_contains_log_bodies",
            "telemetry",
        },
        set(),
        "diagnosis.privacy",
    )
    if any(
        diagnosis["privacy"][field] is not expected
        for field, expected in {
            "credentials_collected": False,
            "external_network_used": False,
            "local_copy_only": True,
            "report_contains_log_bodies": False,
            "telemetry": False,
        }.items()
    ):
        raise ValueError("diagnosis privacy boundary is invalid")
    _require_object_shape(
        diagnosis["observation_summary"],
        {
            "chat_http_status",
            "chat_method",
            "chat_path",
            "chat_request_field",
            "chat_response_keys",
            "health_http_status",
            "health_status",
            "installer_docs_mirrors_match",
            "launcher_present",
            "probe_mode",
            "python_version",
            "setup_elapsed_seconds",
            "setup_stage",
            "source_present",
        },
        set(),
        "diagnosis.observation_summary",
    )
    _require_object_shape(
        diagnosis["finding"],
        {"code", "severity", "summary"},
        set(),
        "diagnosis.finding",
    )
    signature = diagnosis["issue_signature"]
    _require_object_shape(
        signature,
        {
            "dedupe_key",
            "domain",
            "fields",
            "identity_included",
            "queue_key",
            "raw_logs_included",
            "sha256",
        },
        set(),
        "diagnosis.issue_signature",
    )
    if (
        signature.get("domain") != ISSUE_SIGNATURE_DOMAIN
        or signature.get("identity_included") is not False
        or signature.get("raw_logs_included") is not False
        or signature.get("queue_key") is not True
        or signature.get("dedupe_key") is not True
    ):
        raise ValueError("diagnosis issue signature controls are invalid")
    expected_signature = _sha256_bytes(
        ISSUE_SIGNATURE_DOMAIN.encode("utf-8")
        + b"\n"
        + _canonical_json(signature["fields"]).encode("utf-8")
    )
    if signature.get("sha256") != expected_signature:
        raise ValueError("diagnosis issue signature does not match its fields")

    _require_object_shape(
        diagnosis["evidence_partition"],
        {
            "embedded_instructions_executed",
            "inferred",
            "observed",
            "raw_reporting_ai_text_or_logs_retained",
        },
        set(),
        "diagnosis.evidence_partition",
    )
    if (
        diagnosis["evidence_partition"]["embedded_instructions_executed"]
        is not False
        or diagnosis["evidence_partition"][
            "raw_reporting_ai_text_or_logs_retained"
        ]
        is not False
    ):
        raise ValueError("diagnosis evidence partition is unsafe")
    _require_object_shape(
        diagnosis["platform_policy_unknowns"],
        {"catch_all_diagnosis_used", "reported", "unknown_fields", "values"},
        set(),
        "diagnosis.platform_policy_unknowns",
    )
    _require_object_shape(
        diagnosis["platform_policy_unknowns"]["values"],
        set(ENVIRONMENT_FIELDS),
        set(),
        "diagnosis.platform_policy_unknowns.values",
    )
    if diagnosis["platform_policy_unknowns"]["catch_all_diagnosis_used"] is not False:
        raise ValueError("diagnosis may not use a catch-all result")
    _require_object_shape(
        diagnosis["byte_bindings"],
        {"exact", "reported", "unknown_fields", "values"},
        set(),
        "diagnosis.byte_bindings",
    )
    _require_object_shape(
        diagnosis["byte_bindings"]["values"],
        {
            "catalog_sha256",
            "dependency_lock_sha256",
            "installer_release_frame_sha256",
            "installer_release_frame_version",
            "installer_sha256s",
            "ring",
            "ring_manifest_sha256",
            "source_commit",
            "source_tree_sha256",
            "unreported_fields",
        },
        set(),
        "diagnosis.byte_bindings.values",
    )
    if not isinstance(
        diagnosis["byte_bindings"]["values"]["unreported_fields"], list
    ):
        raise TypeError("diagnosis byte binding unreported_fields must be an array")
    _require_object_shape(
        diagnosis["replay_manifest"],
        {
            "argv",
            "before_state_sha256",
            "duration_ms",
            "input_sha256",
            "logical_cwd",
            "output_bytes",
            "output_sha256",
            "phase",
            "raw_private_path_exported",
            "reported",
        },
        set(),
        "diagnosis.replay_manifest",
    )
    if diagnosis["replay_manifest"]["raw_private_path_exported"] is not False:
        raise ValueError("diagnosis replay manifest exports a private path")
    _require_object_shape(
        diagnosis["report_controls"],
        {
            "age_seconds",
            "correlation",
            "dedupe_count",
            "dedupe_key",
            "frame_verified",
            "quarantine_reasons",
            "quarantined",
            "rate",
            "raw_report_data_globalized",
            "source_cell_id",
            "source_verified",
            "transport_reported",
            "trust_weight_bps",
            "ttl_seconds",
        },
        set(),
        "diagnosis.report_controls",
    )
    if diagnosis["report_controls"]["raw_report_data_globalized"] is not False:
        raise ValueError("diagnosis globalized raw report data")
    _require_object_shape(
        diagnosis["scaling"],
        {
            "cache_measurements",
            "cell_id",
            "cell_reported",
            "claim",
            "fairness_lane",
            "global_exchange",
            "global_lock",
            "global_raw_data_store",
            "local_raw_retention_seconds",
            "marginal_information_gain_bps",
            "measured_backpressure",
            "shard_key_sha256",
            "unbounded_or_infinite_claim",
        },
        set(),
        "diagnosis.scaling",
    )
    if (
        diagnosis["scaling"]["global_lock"] is not False
        or diagnosis["scaling"]["global_raw_data_store"] is not False
        or diagnosis["scaling"]["unbounded_or_infinite_claim"] is not False
    ):
        raise ValueError("diagnosis scaling boundary is invalid")
    _require_object_shape(
        diagnosis["release_readiness"],
        {"eligible", "required_gate", "stable_main_direct_push"},
        set(),
        "diagnosis.release_readiness",
    )
    if diagnosis["release_readiness"]["stable_main_direct_push"] is not False:
        raise ValueError("diagnosis permits direct main changes")
    _require_object_shape(
        diagnosis["closed_loop"],
        {
            "automatic_actions",
            "contract",
            "customer_state",
            "name",
            "next_bounded_action",
            "repair_requires_human_approval",
            "roadside_frame_embedded",
            "share_with_kody_inert",
        },
        set(),
        "diagnosis.closed_loop",
    )
    _require_object_shape(
        diagnosis["closed_loop"]["automatic_actions"],
        {
            "destructive_customer_repair",
            "git_push",
            "main_edit",
            "maintainer_feedback_network_send",
            "production_deploy",
            "teams_send",
        },
        set(),
        "diagnosis.closed_loop.automatic_actions",
    )
    if (
        diagnosis["closed_loop"]["repair_requires_human_approval"] is not True
        or diagnosis["closed_loop"]["roadside_frame_embedded"] is not True
        or diagnosis["closed_loop"]["share_with_kody_inert"] is not True
        or any(diagnosis["closed_loop"]["automatic_actions"].values())
    ):
        raise ValueError("diagnosis closed-loop controls are invalid")
    _require_object_shape(
        diagnosis["next_action"],
        {
            "alternatives",
            "command_argv",
            "expected",
            "id",
            "reason",
            "timeout_seconds",
            "title",
            "writes",
        },
        set(),
        "diagnosis.next_action",
    )
    if (
        not isinstance(diagnosis["next_action"]["command_argv"], list)
        or not diagnosis["next_action"]["command_argv"]
        or diagnosis["next_action"]["alternatives"] != []
        or not isinstance(diagnosis["next_action"]["timeout_seconds"], int)
        or not 1 <= diagnosis["next_action"]["timeout_seconds"] <= 300
    ):
        raise ValueError("diagnosis bounded action is invalid")
    _require_object_shape(
        diagnosis["retest"],
        {"assertions", "hardening", "mode"},
        set(),
        "diagnosis.retest",
    )
    if diagnosis["retest"]["mode"] != "canonical-from-verified-diagnosis":
        raise ValueError("diagnosis retest mode is invalid")
    _require_object_shape(
        diagnosis["retest"]["hardening"],
        {
            "reject_supplied_assertion_drift",
            "require_same_ring_source_dependency_catalog_bytes",
            "require_same_shard",
            "require_transport_screen",
            "require_valid_replay",
        },
        set(),
        "diagnosis.retest.hardening",
    )
    if not all(diagnosis["retest"]["hardening"].values()):
        raise ValueError("diagnosis retest hardening is incomplete")
    canonical_assertions = _canonical_retest_assertions(diagnosis)
    if diagnosis["retest"]["assertions"] != canonical_assertions:
        raise ValueError(
            "diagnosis supplied assertions differ from canonical assertions"
        )
    _require_object_shape(
        diagnosis["maintainer_handoff"],
        {
            "base",
            "bounded_follow_up_limit",
            "closed_loop_contract",
            "forbidden",
            "repository",
            "required_flow",
            "soak_order",
            "system",
        },
        set(),
        "diagnosis.maintainer_handoff",
    )
    if (
        diagnosis["maintainer_handoff"]["system"] != "RAPP Pit Crew"
        or diagnosis["maintainer_handoff"]["bounded_follow_up_limit"] != 1
    ):
        raise ValueError("diagnosis maintainer handoff is invalid")
    return canonical_assertions


def _retest(diagnosis, observations):
    _assert_no_sensitive_input(diagnosis)
    _assert_no_sensitive_input(observations)
    _validate_observation_shape(observations)
    context = _normalize_unknown_context(observations)
    context_findings = _context_findings(context)
    assertions = _validate_diagnosis(diagnosis)
    results = []
    for assertion in assertions:
        path = str(assertion.get("path") or "")
        actual = _path_value(observations, path)
        if "equals" in assertion:
            expected = assertion["equals"]
            passed = actual == expected
        elif "contains_all" in assertion:
            expected = assertion["contains_all"]
            passed = isinstance(actual, list) and set(expected).issubset(
                set(actual)
            )
        else:
            expected = None
            passed = False
        results.append(
            {
                "path": path,
                "expected": expected,
                "actual": actual,
                "passed": passed,
            }
        )
    hardening_passed = (
        context["replay_reported"]
        and context["transport_reported"]
        and not context_findings["quarantine_reasons"]
    )
    results.append(
        {
            "path": "hardening.replay_transport_and_quarantine",
            "expected": "valid exact replay and non-quarantined transport",
            "actual": context_findings["quarantine_reasons"],
            "passed": hardening_passed,
        }
    )
    payload = {
        "schema": RETEST_SCHEMA,
        "support_system": "RAPP Roadside",
        "maintainer_system": "RAPP Pit Crew",
        "machine_issue_artifact": "Roadside Frame",
        "participation": "voluntary",
        "case_id": diagnosis.get("case_id"),
        "diagnosis_report_id": diagnosis.get("report_id"),
        "status": "PASS" if all(item["passed"] for item in results) else "FAIL",
        "assertions": results,
        "replay_manifest": context["replay"],
        "byte_bindings": context["bindings"],
        "report_controls": {
            "quarantined": bool(context_findings["quarantine_reasons"]),
            "quarantine_reasons": context_findings["quarantine_reasons"],
        },
        "wire_preserved": WIRE,
        "grail_modified": False,
        "credentials_collected": False,
        "external_network_used_by_agent": False,
        "telemetry": False,
    }
    payload["retest_id"] = _content_id(payload)
    return payload


def _confirm_release(diagnosis, confirmation):
    _assert_no_sensitive_input(diagnosis)
    _validate_diagnosis(diagnosis)
    if not isinstance(confirmation, dict):
        raise TypeError("confirmation must be an object")
    _require_object_shape(
        confirmation,
        {
            "customer",
            "duplicate_count",
            "issue_signature",
            "local_fix_sha256",
            "novel_result_verified",
            "release_frame",
            "roadside_frame_hash",
        },
        set(),
        "confirmation",
    )
    customer = confirmation["customer"]
    release = confirmation["release_frame"]
    _require_object_shape(
        customer,
        {
            "retest_id",
            "rollback_available",
            "rollback_tested",
            "status",
            "test_sha256",
        },
        set(),
        "confirmation.customer",
    )
    _require_object_shape(
        release,
        {
            "affected_commit",
            "fix_sha256",
            "human_approved",
            "issue_signature",
            "merge_target",
            "regression_test_sha256",
            "rings",
            "roadside_frame_hash",
            "schema",
        },
        set(),
        "confirmation.release_frame",
    )
    reasons = []
    expected_signature = _value_path(
        diagnosis, "issue_signature", "sha256", default=None
    )
    if confirmation.get("issue_signature") != expected_signature:
        reasons.append("issue-signature-mismatch")
    for label, value in (
        ("local-fix", confirmation.get("local_fix_sha256")),
        ("released-fix", release.get("fix_sha256")),
        ("released-test", release.get("regression_test_sha256")),
        ("customer-test", customer.get("test_sha256")),
        ("roadside-frame", release.get("roadside_frame_hash")),
        ("expected-roadside-frame", confirmation.get("roadside_frame_hash")),
    ):
        if not isinstance(value, str) or not HASH64.fullmatch(value):
            reasons.append(f"{label}-hash-invalid")
    if confirmation.get("local_fix_sha256") != release.get("fix_sha256"):
        reasons.append("local-fix-differs-from-released-fix")
    if customer.get("test_sha256") != release.get("regression_test_sha256"):
        reasons.append("customer-test-differs-from-released-test")
    if confirmation.get("roadside_frame_hash") != release.get(
        "roadside_frame_hash"
    ):
        reasons.append("release-frame-roadside-link-mismatch")
    if customer.get("status") != "PASS":
        reasons.append("customer-confirmation-failed")
    if (
        customer.get("rollback_available") is not True
        or customer.get("rollback_tested") is not True
    ):
        reasons.append("rollback-not-proven")
    if release.get("schema") != "rapp-roadside/release-frame-1":
        reasons.append("release-frame-schema-mismatch")
    if release.get("issue_signature") != expected_signature:
        reasons.append("release-frame-issue-signature-mismatch")
    if release.get("affected_commit") != _value_path(
        diagnosis, "byte_bindings", "values", "source_commit", default=None
    ):
        reasons.append("affected-commit-mismatch")
    if release.get("merge_target") != "main":
        reasons.append("release-merge-target-mismatch")
    if release.get("human_approved") is not True:
        reasons.append("release-not-human-approved")
    rings = release.get("rings")
    expected_rings = ["Canary", "Nightly", "Alpha", "Beta"]
    if (
        not isinstance(rings, list)
        or [item.get("name") for item in rings if isinstance(item, dict)]
        != expected_rings
        or any(
            set(item) != {"name", "artifact_sha256", "status"}
            or item.get("status") != "PASS"
            or not isinstance(item.get("artifact_sha256"), str)
            or not HASH64.fullmatch(item["artifact_sha256"])
            for item in (rings if isinstance(rings, list) else [])
        )
    ):
        reasons.append("ring-soak-proof-invalid")
    duplicate_count = confirmation.get("duplicate_count")
    if not isinstance(duplicate_count, int) or duplicate_count < 0:
        reasons.append("duplicate-count-invalid")
    if not isinstance(confirmation.get("novel_result_verified"), bool):
        reasons.append("novel-result-verification-invalid")
    reasons = sorted(set(reasons))
    confirmed = not reasons
    verified_resolution = None
    if confirmed:
        resolution_payload = {
            "issue_signature": expected_signature,
            "release_frame_sha256": _content_id(release),
            "customer_retest_id": customer.get("retest_id"),
            "customer_test_sha256": customer.get("test_sha256"),
        }
        verified_resolution = {
            "status": "verified-resolution",
            "resolution_id": _content_id(resolution_payload),
            "inputs": resolution_payload,
            "maintainer_feedback_disposition": (
                "novel-verified-inert-feed-record"
                if confirmation["novel_result_verified"]
                and duplicate_count == 0
                else "duplicate-aggregate-evidence-without-re-mining"
            ),
            "automatic_network_send": False,
        }
    result = {
        "schema": CONFIRMATION_SCHEMA,
        "status": "CONFIRMED" if confirmed else "FAIL",
        "issue_signature": expected_signature,
        "failure_reasons": reasons,
        "verified_resolution": verified_resolution,
        "next_action": (
            None
            if confirmed
            else {
                "id": "review-and-rollback-to-last-verified-release",
                "title": "Human reviews the mismatch and chooses rollback",
                "timeout_seconds": 300,
                "automatic": False,
                "destructive": False,
                "alternatives": [],
            }
        ),
        "automatic_actions": {
            "teams_send": False,
            "git_push": False,
            "main_edit": False,
            "production_deploy": False,
            "destructive_customer_repair": False,
            "maintainer_feedback_network_send": False,
        },
        "telemetry": False,
        "network_used": False,
    }
    result["confirmation_id"] = _content_id(result)
    return result


def _is_excluded(relative):
    for part in relative.parts:
        if part in EXCLUDED_NAMES:
            return True
        if part != ".env.example" and EXCLUDED_PATH_PART.search(part):
            return True
    return False


def _resolved_path_hash(path):
    return _content_id({"resolved_path": str(path.resolve())})


def _validate_repair_paths(source, destination):
    source = source.resolve()
    destination = destination.resolve()
    if not source.is_dir():
        raise ValueError("source_dir must be an existing directory")
    if any(
        source == root.resolve() or root.resolve() in source.parents
        for root in PROTECTED_REPAIR_ROOTS
    ):
        raise ValueError("source_dir must not be a protected system directory")
    if destination.exists():
        raise ValueError("copy_dir must not already exist")
    if source == destination:
        raise ValueError("copy_dir must differ from source_dir")
    if destination.parent != source.parent:
        raise ValueError("copy_dir must be a new sibling of source_dir")
    return source, destination


def _selected_repair_files(action_id, source):
    selected = []
    for relative_text in COPY_REPAIR_FILES[action_id]:
        relative = Path(relative_text)
        path = source / relative
        if path.is_symlink():
            raise ValueError(f"repair source file must not be a symlink: {relative_text}")
        if path.is_file():
            selected.append((relative, path))
    if not selected:
        raise ValueError("no allow-listed source files are available for this repair")
    return selected


def _scan_repair_files(action_id, source):
    selected = _selected_repair_files(action_id, source)
    total_bytes = 0
    records = []
    for relative, path in selected:
        data = path.read_bytes()
        total_bytes += len(data)
        if total_bytes > MAX_COPY_BYTES:
            raise ValueError("repair source exceeds the local safety bound")
        if b"\x00" in data:
            raise ValueError(f"repair source is not plain text: {relative.as_posix()}")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(
                f"repair source is not UTF-8 text: {relative.as_posix()}"
            ) from error
        if (
            SENSITIVE_VALUE.search(text)
            or SENSITIVE_ASSIGNMENT.search(data)
            or NONPUBLIC_PATH.search(data)
        ):
            raise ValueError(
                f"repair source contains sensitive or nonpublic data: {relative.as_posix()}"
            )
        records.append(
            {
                "path": relative.as_posix(),
                "sha256": _sha256_bytes(data),
                "bytes": len(data),
            }
        )
    return selected, records, total_bytes


def _repair_source_fingerprint(action_id, source):
    _, records, _ = _scan_repair_files(action_id, source)
    return _content_id(records)


def _safe_copy(action_id, source, destination):
    source, destination = _validate_repair_paths(source, destination)
    selected, records, total_bytes = _scan_repair_files(action_id, source)
    selected_names = {relative.as_posix() for relative, _ in selected}
    excluded = []
    for path in sorted(source.rglob("*")):
        if path.is_dir():
            continue
        relative = path.relative_to(source)
        if relative.as_posix() not in selected_names:
            excluded.append(relative.as_posix())
    destination.mkdir()
    copied = []
    for relative, path in selected:
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
        copied.append(relative.as_posix())
    return copied, sorted(set(excluded)), total_bytes, _content_id(records)


def _prepare_repair_approval(action_id, source_dir, copy_dir):
    source = Path(str(source_dir)).expanduser().resolve()
    destination = Path(str(copy_dir)).expanduser().resolve()
    if action_id not in COPY_REPAIR_ACTIONS:
        raise ValueError("action_id is not an allow-listed copy repair")
    source, destination = _validate_repair_paths(source, destination)
    source_fingerprint = _repair_source_fingerprint(action_id, source)
    return {
        "schema": APPROVAL_SCHEMA,
        "support_system": "RAPP Roadside",
        "maintainer_system": "RAPP Pit Crew",
        "status": "approval-required",
        "instructions": (
            "A human must review the diagnosis and this binding, then change "
            "only human_approved to true before fix_copy."
        ),
        "approval": {
            "human_approved": False,
            "action_id": action_id,
            "source_fingerprint": source_fingerprint,
            "source_path_sha256": _resolved_path_hash(source),
            "destination_path_sha256": _resolved_path_hash(destination),
            "reversible": True,
            "activation": "copy-only-no-activation",
        },
        "source_path_exported": False,
        "copy_path_exported": False,
    }


def _apply_copy_fix(action_id, source_dir, copy_dir, approval):
    source = Path(str(source_dir)).expanduser().resolve()
    destination = Path(str(copy_dir)).expanduser().resolve()
    if action_id not in COPY_REPAIR_ACTIONS:
        raise ValueError("action_id is not an allow-listed copy repair")
    source, destination = _validate_repair_paths(source, destination)
    source_fingerprint = _repair_source_fingerprint(action_id, source)
    source_path_sha256 = _resolved_path_hash(source)
    destination_path_sha256 = _resolved_path_hash(destination)
    if not isinstance(approval, dict):
        raise ValueError("fix_copy requires explicit human approval")
    _require_object_shape(
        approval,
        {
            "action_id",
            "activation",
            "destination_path_sha256",
            "human_approved",
            "reversible",
            "source_fingerprint",
            "source_path_sha256",
        },
        set(),
        "approval",
    )
    if (
        approval.get("human_approved") is not True
        or approval.get("reversible") is not True
        or approval.get("activation") != "copy-only-no-activation"
        or approval.get("action_id") != action_id
        or approval.get("source_fingerprint") != source_fingerprint
        or approval.get("source_path_sha256") != source_path_sha256
        or approval.get("destination_path_sha256")
        != destination_path_sha256
    ):
        raise ValueError(
            "human approval must bind the action, exact source bytes, resolved "
            "source and destination paths, reversibility, and no-activation scope"
        )
    try:
        copied, excluded, total_bytes, copied_source_fingerprint = _safe_copy(
            action_id, source, destination
        )
        if copied_source_fingerprint != source_fingerprint:
            raise RuntimeError("source fingerprint changed before copy creation")
        changed = []
        if action_id == "restore-launcher-files-copy":
            launchers = [
                destination / "installer" / "brainstem",
                destination / "installer" / "brainstem.cmd",
                destination / "installer" / "brainstem-boot.cjs",
            ]
            present = [path for path in launchers if path.is_file()]
            if not present:
                raise ValueError(
                    "no existing local launcher files were available to copy"
                )
        elif action_id == "restore-launcher-executable-copy":
            for relative in ("start.sh", "installer/brainstem"):
                target = destination / relative
                if target.is_file():
                    mode = target.stat().st_mode
                    target.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
                    changed.append(relative)
            if not changed:
                raise ValueError("no copied Unix launcher was found")
        elif action_id == "synchronize-installer-mirrors-copy":
            for filename in ("install.sh", "install.ps1", "install.cmd"):
                root = destination / filename
                mirror = destination / "docs" / filename
                if root.is_file():
                    mirror.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(root, mirror)
                    changed.append(f"docs/{filename}")
            if not changed:
                raise ValueError("no copied root installer was found")
        elif action_id == "normalize-windows-launchers-copy":
            for relative in ("install.ps1", "install.cmd"):
                target = destination / relative
                if target.is_file():
                    text = target.read_text(encoding="utf-8").replace("\r\n", "\n")
                    target.write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
                    changed.append(relative)
            if not changed:
                raise ValueError("no copied Windows launcher was found")
        if _repair_source_fingerprint(action_id, source) != source_fingerprint:
            raise RuntimeError("source fingerprint changed during copy repair")
    except Exception:
        if destination.exists():
            shutil.rmtree(destination)
        raise

    destination_fingerprint = _tree_fingerprint(destination)
    receipt = {
        "schema": FIX_SCHEMA,
        "support_system": "RAPP Roadside",
        "maintainer_system": "RAPP Pit Crew",
        "status": "PASS",
        "action_id": action_id,
        "human_approved": True,
        "approval_scope": "copy-only-no-activation",
        "source_path_sha256": source_path_sha256,
        "destination_path_sha256": destination_path_sha256,
        "source_modified": False,
        "copied_file_count": len(copied),
        "copied_bytes": total_bytes,
        "excluded_paths": sorted(excluded),
        "changed_in_copy": sorted(changed),
        "source_fingerprint": source_fingerprint,
        "copy_fingerprint": destination_fingerprint,
        "rollback": {
            "required": True,
            "method": "delete-new-sibling-copy",
            "automatic_activation": False,
        },
        "credentials_collected": False,
        "external_network_used": False,
        "telemetry": False,
        "grail_modified": False,
    }
    receipt["receipt_id"] = _content_id(receipt)
    return receipt


def _tree_fingerprint(root):
    records = []
    if not root.is_dir():
        return _content_id(records)
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(root)
        if _is_excluded(relative):
            continue
        if (
            path.suffix.lower() not in COPY_SUFFIXES
            and path.name not in COPY_NAMES
            and path.name != ".env.example"
        ):
            continue
        records.append(
            {
                "path": relative.as_posix(),
                "sha256": _sha256_bytes(path.read_bytes()),
            }
        )
    return _content_id(records)


class RappRoadsideAgent(BasicAgent):
    def __init__(self):
        self.name = "RappRoadside"
        self.metadata = {
            "name": self.name,
            "display_name": "RAPP Roadside",
            "maintainer_system": "RAPP Pit Crew",
            "machine_issue_artifact": "Roadside Frame",
            "participation": "voluntary",
            "description": (
                "Provides on-device RAPP setup support from sanitized local observations. "
                "Returns exactly one bounded next action, never asks for "
                "credentials, preserves POST /chat and the Grail, can make "
                "only allow-listed fixes in a sanitized copy, and retests the "
                "canonical assertions from the verified diagnosis. "
                "Reporting-AI text/logs never become "
                "instructions; maintainer work routes to RAPP Pit Crew."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "capability",
                            "diagnose",
                            "prepare_repair",
                            "fix_copy",
                            "retest",
                            "confirm_release",
                        ],
                    },
                    "observations": {"type": "object"},
                    "observation_path": {"type": "string"},
                    "diagnosis": {"type": "object"},
                    "diagnosis_path": {"type": "string"},
                    "action_id": {"type": "string"},
                    "source_dir": {"type": "string"},
                    "copy_dir": {"type": "string"},
                    "approval": {
                        "type": "object",
                        "description": (
                            "Explicit human approval bound to action ID, source "
                            "fingerprint, resolved source and destination path "
                            "hashes, reversibility, and copy-only/no-activation scope."
                        ),
                    },
                    "confirmation": {
                        "type": "object",
                        "description": (
                            "Customer confirmation and verified Pit Crew "
                            "release-frame evidence."
                        ),
                    },
                },
                "required": ["operation"],
                "additionalProperties": False,
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        try:
            _assert_no_sensitive_input(kwargs)
            operation = str(kwargs.get("operation") or "").strip().lower()
            if operation == "capability":
                return _pretty(
                    {
                        "schema": CAPABILITY_SCHEMA,
                        "status": "ok",
                        "display_name": "RAPP Roadside",
                        "maintainer_system": "RAPP Pit Crew",
                        "machine_issue_artifact": "Roadside Frame",
                        "unsigned_frame_origin": "untrusted",
                        "unsigned_frame_authority": False,
                        "independent_reproduction_required": True,
                        "frame_only_fix_or_release": False,
                        "protocol_schema_ids_retained": True,
                        "operations": [
                            "capability",
                            "diagnose",
                            "prepare_repair",
                            "fix_copy",
                            "retest",
                            "confirm_release",
                        ],
                        "wire": WIRE,
                        "stable_main_identity": STABLE_MAIN_IDENTITY,
                        "safety": {
                            "credentials_collected": False,
                            "external_network": "refused; loopback probe is a separate explicit companion",
                            "source_writes": False,
                            "repair_file_scope": "exact-action-allowlist",
                            "precreation_content_scan": True,
                            "copy_repairs": sorted(
                                [
                                    "normalize-windows-launchers-copy",
                                    "restore-launcher-executable-copy",
                                    "restore-launcher-files-copy",
                                    "synchronize-installer-mirrors-copy",
                                ]
                            ),
                        },
                    }
                )
            if operation == "diagnose":
                observations = kwargs.get("observations")
                if observations is None and kwargs.get("observation_path"):
                    observations = _load_json(kwargs["observation_path"])
                if not isinstance(observations, dict):
                    raise TypeError(
                        "diagnose requires observations or observation_path"
                    )
                return _pretty(_diagnose(observations))
            if operation == "retest":
                diagnosis = kwargs.get("diagnosis")
                if diagnosis is None and kwargs.get("diagnosis_path"):
                    diagnosis = _load_json(kwargs["diagnosis_path"])
                observations = kwargs.get("observations")
                if observations is None and kwargs.get("observation_path"):
                    observations = _load_json(kwargs["observation_path"])
                if not isinstance(diagnosis, dict) or not isinstance(
                    observations, dict
                ):
                    raise TypeError(
                        "retest requires diagnosis and observations objects or paths"
                    )
                return _pretty(_retest(diagnosis, observations))
            if operation == "prepare_repair":
                return _pretty(
                    _prepare_repair_approval(
                        str(kwargs.get("action_id") or ""),
                        kwargs.get("source_dir"),
                        kwargs.get("copy_dir"),
                    )
                )
            if operation == "confirm_release":
                diagnosis = kwargs.get("diagnosis")
                if diagnosis is None and kwargs.get("diagnosis_path"):
                    diagnosis = _load_json(kwargs["diagnosis_path"])
                if not isinstance(diagnosis, dict):
                    raise TypeError(
                        "confirm_release requires diagnosis or diagnosis_path"
                    )
                return _pretty(
                    _confirm_release(diagnosis, kwargs.get("confirmation"))
                )
            if operation == "fix_copy":
                return _pretty(
                    _apply_copy_fix(
                        str(kwargs.get("action_id") or ""),
                        kwargs.get("source_dir"),
                        kwargs.get("copy_dir"),
                        kwargs.get("approval"),
                    )
                )
            return _pretty(
                {
                    "status": "error",
                    "code": "unknown-operation",
                    "message": (
                        "operation must be capability, diagnose, prepare_repair, "
                        "fix_copy, retest, or confirm_release"
                    ),
                }
            )
        except (
            OSError,
            RuntimeError,
            ValueError,
            TypeError,
            json.JSONDecodeError,
        ) as error:
            return _pretty(
                {
                    "status": "error",
                    "code": type(error).__name__,
                    "message": str(error),
                    "credentials_collected": False,
                    "external_network_used": False,
                    "source_modified": False,
                    "grail_modified": False,
                }
            )


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    agent = RappRoadsideAgent()
    if argv and argv[0] == "--tool":
        print(_pretty(agent.to_tool()))
        return 0
    raw = argv[0] if argv else (sys.stdin.read().strip() or "{}")
    try:
        arguments = json.loads(raw)
    except json.JSONDecodeError as error:
        print(
            _pretty(
                {
                    "status": "error",
                    "code": "invalid-json",
                    "message": str(error),
                }
            )
        )
        return 2
    if not isinstance(arguments, dict):
        print(
            _pretty(
                {
                    "status": "error",
                    "code": "invalid-arguments",
                    "message": "Arguments must be one JSON object.",
                }
            )
        )
        return 2
    print(agent.perform(**arguments))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
