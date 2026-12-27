---
name: "rar-kody-w-prototype-lock-factory"
description: "Locks an accepted prototype into a canonical project, enforces local-before-cloud causal evidence, prevents post-acceptance scope drift, and exports a hash-verified no-PII handoff."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/prototype_lock_factory_agent", "rar_sha256": "eb9308df4af313ea90fd0ef432c2b69d04635135c0c1d368e1886f775eedb2b0", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "RAPP Community", "tags": ["prototype", "factory", "local_first", "acceptance", "handoff", "no_pii"]}
---

Prototype Lock Factory — freeze an accepted prototype into a public handoff.

Use this after a prototype finally behaves correctly and before anyone adds
"one more impressive feature." The accepted transcript becomes authority.

Process:
1. Capture the business workflow, adapter boundary, specialist roster, human
   decisions, immutable transport, and exact approved transcript.
2. Create one canonical `rapp_projects/<slug>/` source with `agents/`,
   `inputs/`, `outputs/`, `exports/`, `PROCESS_CONTRACT.json`, and
   `APPROVED_TRANSCRIPT.md`.
3. Keep transport dumb. The function/agents own routing and business logic.
   `user_guid` may partition memory and workflow state; it never selects agents.
4. Test T1 local/direct first. Require the real natural prompts, truthful
   specialist trace, editable artifacts, downloaded hashes, visual inspection,
   reset, and a causal input -> calculation -> output delta.
5. Only after T1 passes, run the identical T2 cloud gate. Test an immutable T3
   harness last and never debug business logic through it.
6. Once the transcript is accepted, treat later scope as a new version. Do not
   silently replace the approved ending, prompts, artifacts, or human boundary.
7. Export only canonical agents, contracts, evidence receipts, and hashes.
   Public export refuses obvious secrets and requires no customer, employee,
   tenant, subscription, endpoint, phone, or email identifiers.
8. Promote the sanitized public derivative only after export:
   - validate/test the single-file agent against the public registry SDK;
   - project agent.py -> SKILL.md with the shared converter and prove a
     byte-identical round trip;
   - run the complete public skill validation suite;
   - submit the exact bytes through the registry mutation/receipt path;
   - verify the notarized registry hash and the public skills-repo hash.
9. Commit the canonical private/project source and public derivative with
   provenance. A public receipt is not proof of the private project, and a
   private green suite is not permission to publish customer context.

The agent is offline and standard-library only. It scaffolds and gates files;
the host executes the commands named by the contract and supplies measured
evidence back to operation=gate or operation=run.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "contract_json": {
      "type": "string"
    },
    "evidence_json": {
      "type": "string"
    },
    "operation": {
      "enum": [
        "describe",
        "plan",
        "scaffold",
        "gate",
        "export",
        "run"
      ],
      "type": "string"
    },
    "output_dir": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prototype_lock_factory_agent.py` and embedded as the fenced Python below (sha256 eb9308df4af313ea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prototype_lock_factory_agent.py` first:

```bash
python3 prototype_lock_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prototype_lock_factory_agent.py   # or on stdin
python3 prototype_lock_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/prototype_lock_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prototype_lock_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/prototype_lock_factory_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Prototype Lock Factory — freeze an accepted prototype into a public handoff.

Use this after a prototype finally behaves correctly and before anyone adds
"one more impressive feature." The accepted transcript becomes authority.

Process:
1. Capture the business workflow, adapter boundary, specialist roster, human
   decisions, immutable transport, and exact approved transcript.
2. Create one canonical `rapp_projects/<slug>/` source with `agents/`,
   `inputs/`, `outputs/`, `exports/`, `PROCESS_CONTRACT.json`, and
   `APPROVED_TRANSCRIPT.md`.
3. Keep transport dumb. The function/agents own routing and business logic.
   `user_guid` may partition memory and workflow state; it never selects agents.
4. Test T1 local/direct first. Require the real natural prompts, truthful
   specialist trace, editable artifacts, downloaded hashes, visual inspection,
   reset, and a causal input -> calculation -> output delta.
5. Only after T1 passes, run the identical T2 cloud gate. Test an immutable T3
   harness last and never debug business logic through it.
6. Once the transcript is accepted, treat later scope as a new version. Do not
   silently replace the approved ending, prompts, artifacts, or human boundary.
7. Export only canonical agents, contracts, evidence receipts, and hashes.
   Public export refuses obvious secrets and requires no customer, employee,
   tenant, subscription, endpoint, phone, or email identifiers.
8. Promote the sanitized public derivative only after export:
   - validate/test the single-file agent against the public registry SDK;
   - project agent.py -> SKILL.md with the shared converter and prove a
     byte-identical round trip;
   - run the complete public skill validation suite;
   - submit the exact bytes through the registry mutation/receipt path;
   - verify the notarized registry hash and the public skills-repo hash.
9. Commit the canonical private/project source and public derivative with
   provenance. A public receipt is not proof of the private project, and a
   private green suite is not permission to publish customer context.

The agent is offline and standard-library only. It scaffolds and gates files;
the host executes the commands named by the contract and supplies measured
evidence back to operation=gate or operation=run.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name = name
            self.metadata = metadata or {}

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
    "name": "@kody-w/prototype_lock_factory_agent",
    "version": "1.0.1",
    "display_name": "Prototype Lock Factory",
    "description": (
        "Locks an accepted prototype into a canonical project, enforces "
        "local-before-cloud causal evidence, prevents post-acceptance scope "
        "drift, and exports a hash-verified no-PII handoff."
    ),
    "author": "RAPP Community",
    "tags": [
        "prototype",
        "factory",
        "local_first",
        "acceptance",
        "handoff",
        "no_pii",
    ],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "operation": "plan",
            "contract_json": (
                "{\"schema\":\"rapp-prototype-process/1.0\","
                "\"project_slug\":\"sample_project\"}"
            ),
        }
    },
}


SCHEMA = "rapp-prototype-process/1.0"
INVARIANTS = (
    "immutable_transport",
    "local_first",
    "one_specialist_per_turn",
    "user_guid_partition_only",
    "human_approval",
    "artifact_delta",
    "reset_supported",
    "canonical_project_source",
)
SLUG = re.compile(r"^[a-z0-9][a-z0-9_-]{1,79}$")
PUBLIC_DENY = re.compile(
    r"(?i)(client[_-]?secret|api[_-]?key|access[_-]?token|"
    r"refresh[_-]?token|x-functions-key|tenant[_-]?id|"
    r"subscription[_-]?id)\s*[:=]\s*[\"']?[^\"'\s]+"
)


def _now():
    return datetime.now(timezone.utc).isoformat()


def _load(value, field):
    if isinstance(value, dict):
        return value
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a JSON object, string, or path")
    path = Path(value).expanduser()
    text = path.read_text(encoding="utf-8") if path.is_file() else value
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{field} must be valid JSON") from exc
    if not isinstance(parsed, dict):
        raise ValueError(f"{field} must decode to an object")
    return parsed


def _errors(contract):
    errors = []
    if contract.get("schema") != SCHEMA:
        errors.append(f"schema must be {SCHEMA}")
    slug = str(contract.get("project_slug") or "")
    if not SLUG.fullmatch(slug):
        errors.append("project_slug must be lowercase snake/kebab case")
    for field in ("display_name", "business_workflow", "adapter_boundary"):
        if not contract.get(field):
            errors.append(f"{field} is required")
    invariants = contract.get("invariants")
    if not isinstance(invariants, dict):
        errors.append("invariants must be an object")
    else:
        for name in INVARIANTS:
            if invariants.get(name) is not True:
                errors.append(f"invariants.{name} must be true")
    specialists = contract.get("specialists")
    if not isinstance(specialists, list) or not specialists:
        errors.append("specialists must be a non-empty array")
    else:
        for index, specialist in enumerate(specialists):
            if not isinstance(specialist, dict):
                errors.append(f"specialists[{index}] must be an object")
            elif not str(specialist.get("file") or "").endswith("_agent.py"):
                errors.append(
                    f"specialists[{index}].file must end with _agent.py"
                )
    turns = contract.get("approved_transcript")
    if not isinstance(turns, list) or not turns:
        errors.append("approved_transcript must be non-empty")
    else:
        for index, turn in enumerate(turns):
            if not isinstance(turn, dict):
                errors.append(f"approved_transcript[{index}] must be an object")
                continue
            for field in ("prompt", "expected_agent", "assertions"):
                if not turn.get(field):
                    errors.append(
                        f"approved_transcript[{index}].{field} is required"
                    )
    transport = contract.get("transport_contract")
    if not isinstance(transport, dict) or transport.get("immutable") is not True:
        errors.append("transport_contract.immutable must be true")
    return errors


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        dir=path.parent,
        delete=False,
    ) as handle:
        handle.write(text)
        temporary = Path(handle.name)
    temporary.replace(path)


def _write_json(path, value):
    _write(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def _transcript(contract):
    lines = [
        f"# Approved workflow: {contract['display_name']}",
        "",
        "| Turn | Prompt | Expected agent | Assertions |",
        "|---:|---|---|---|",
    ]
    for index, turn in enumerate(contract["approved_transcript"], 1):
        prompt = str(turn["prompt"]).replace("|", "\\|")
        assertions = "; ".join(
            str(item).replace("|", "\\|") for item in turn["assertions"]
        )
        lines.append(
            f"| {index} | {prompt} | `{turn['expected_agent']}` | "
            f"{assertions} |"
        )
    return "\n".join(lines) + "\n"


def _evidence_errors(evidence, contract):
    errors = []
    local = evidence.get("local")
    if not isinstance(local, dict) or local.get("passed") is not True:
        errors.append("T1 local evidence must pass first")
    for field in ("artifact_hashes", "visible_agent_trace", "causal_delta"):
        if not evidence.get(field):
            errors.append(f"{field} proof is required")
    gates = contract.get("gates") or {}
    if gates.get("require_cloud"):
        cloud = evidence.get("cloud")
        if not isinstance(cloud, dict) or cloud.get("passed") is not True:
            errors.append("T2 cloud evidence is required")
    if gates.get("require_transport"):
        transport = evidence.get("transport")
        if (
            not isinstance(transport, dict)
            or transport.get("passed") is not True
            or transport.get("wire_changed") is not False
        ):
            errors.append(
                "T3 transport must pass with wire_changed=false"
            )
    return errors


def _scan(project):
    findings = []
    for path in project.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {
            ".py",
            ".json",
            ".md",
            ".yml",
            ".yaml",
        }:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if PUBLIC_DENY.search(text):
            findings.append(str(path.relative_to(project)))
        if path.suffix == ".py":
            try:
                ast.parse(text, filename=str(path))
            except SyntaxError as exc:
                findings.append(f"{path.name}: {exc}")
    return findings


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _export(project):
    archive = project / "exports" / (
        project.name.replace("-", "_") + "_approved_agents.zip"
    )
    archive.parent.mkdir(parents=True, exist_ok=True)
    manifest = {}
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as target:
        for path in sorted(project.rglob("*")):
            if not path.is_file() or "exports" in path.parts:
                continue
            if "__pycache__" in path.parts:
                continue
            name = str(path.relative_to(project.parent))
            target.write(path, name)
            manifest[name] = _sha(path)
    _write_json(project / "exports" / "SHA256SUMS.json", manifest)
    return {
        "archive": str(archive),
        "sha256": _sha(archive),
        "members": len(manifest),
    }


class PrototypeLockFactoryAgent(BasicAgent):
    def __init__(self):
        self.name = "PrototypeLockFactory"
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "describe",
                            "plan",
                            "scaffold",
                            "gate",
                            "export",
                            "run",
                        ],
                    },
                    "contract_json": {"type": "string"},
                    "evidence_json": {"type": "string"},
                    "output_dir": {"type": "string"},
                },
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        operation = str(kwargs.get("operation") or "describe").lower()
        if operation == "describe":
            return json.dumps(
                {
                    "status": "ok",
                    "package": __manifest__["name"],
                    "version": __manifest__["version"],
                    "instructions": __doc__,
                },
                indent=2,
            )
        try:
            contract = _load(kwargs.get("contract_json"), "contract_json")
            errors = _errors(contract)
            if errors:
                return json.dumps(
                    {"status": "refused", "stage": "contract", "errors": errors},
                    indent=2,
                )
            if operation == "plan":
                return json.dumps(
                    {
                        "status": "ok",
                        "stages": [
                            "contract",
                            "scaffold",
                            "T1 local evidence",
                            "T2 cloud evidence",
                            "T3 immutable transport evidence",
                            "no-PII export",
                        ],
                        "project_slug": contract["project_slug"],
                    },
                    indent=2,
                )
            output = Path(kwargs.get("output_dir") or ".").expanduser().resolve()
            project = output / contract["project_slug"]
            if operation in {"scaffold", "run"}:
                for name in (
                    "inputs",
                    "agents",
                    "outputs",
                    "exports",
                    "tests",
                ):
                    (project / name).mkdir(parents=True, exist_ok=True)
                _write_json(project / "PROCESS_CONTRACT.json", contract)
                _write(
                    project / "APPROVED_TRANSCRIPT.md",
                    _transcript(contract),
                )
                _write_json(
                    project / "project_config.json",
                    {
                        "guid": contract["project_slug"],
                        "name": contract["display_name"],
                        "enabled_agents": [
                            item["file"] for item in contract["specialists"]
                        ],
                        "behavior_contract": "APPROVED_TRANSCRIPT.md",
                    },
                )
                if operation == "scaffold":
                    return json.dumps(
                        {"status": "success", "project_dir": str(project)},
                        indent=2,
                    )
            if operation in {"gate", "run"}:
                evidence = _load(
                    kwargs.get("evidence_json"),
                    "evidence_json",
                )
                findings = _scan(project)
                gate_errors = _evidence_errors(evidence, contract) + findings
                receipt = {
                    "schema": "rapp-prototype-acceptance/1.0",
                    "status": "success" if not gate_errors else "refused",
                    "errors": gate_errors,
                    "evidence": evidence,
                    "checked_at": _now(),
                }
                _write_json(
                    project / "outputs" / "acceptance_receipt.json",
                    receipt,
                )
                if gate_errors:
                    return json.dumps(receipt, indent=2)
                if operation == "gate":
                    return json.dumps(receipt, indent=2)
            if operation in {"export", "run"}:
                receipt_path = (
                    project / "outputs" / "acceptance_receipt.json"
                )
                if not receipt_path.is_file():
                    return json.dumps(
                        {
                            "status": "refused",
                            "stage": "export",
                            "message": "Passing acceptance receipt required.",
                        },
                        indent=2,
                    )
                receipt = json.loads(
                    receipt_path.read_text(encoding="utf-8")
                )
                if receipt.get("status") != "success":
                    return json.dumps(
                        {
                            "status": "refused",
                            "stage": "export",
                            "message": "Acceptance receipt did not pass.",
                        },
                        indent=2,
                    )
                return json.dumps(
                    {"status": "success", "export": _export(project)},
                    indent=2,
                )
            raise ValueError(f"Unknown operation: {operation}")
        except (OSError, ValueError, KeyError) as exc:
            return json.dumps(
                {"status": "error", "message": str(exc)},
                indent=2,
            )


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--tool":
        print(json.dumps(PrototypeLockFactoryAgent().to_tool(), indent=2))
    else:
        raw = sys.argv[1] if len(sys.argv) > 1 else (
            sys.stdin.read().strip() or "{}"
        )
        print(PrototypeLockFactoryAgent().perform(**json.loads(raw)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
