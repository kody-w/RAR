---
name: "rar-kody-w-factory"
description: "Turns any caller-selected group of local RAPP agent.py files into one provisioned, functionally parity-tested Copilot Studio Draft."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/factory", "rar_sha256": "72dc8b72531aa6133effb8dc23175b85889d63f7aa2bece4970ddca60792ddbf", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "kody-w", "tags": ["copilot_studio", "factory", "pipeline", "deployment", "parity"]}
---

RAPP to Copilot Studio Factory — compile selected agent.py files into one Draft.

This is the portable control-plane wrapper for CopilotStudioDeploy. It keeps
the selected local RAPP agents authoritative, preserves an existing Draft when
extending it, and exposes the build -> provision -> parity -> finalize process
as explicit resumable actions.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "doctor",
        "plan",
        "build",
        "extend",
        "provision",
        "parity",
        "finalize",
        "verify",
        "release_plan",
        "status"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Tool names, class names, filenames, or paths for the exact local agent.py files to compile.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "client_id": {
      "description": "Optional public-client ID for published parity.",
      "type": "string"
    },
    "display_name": {
      "description": "Copilot Studio display name.",
      "type": "string"
    },
    "dry_run": {
      "description": "For action=build, generate the complete manifest, snapshots, and brief without initializing or pushing.",
      "type": "boolean"
    },
    "environment": {
      "description": "Target Power Platform environment ID or URL.",
      "type": "string"
    },
    "infrastructure_manifest": {
      "description": "Optional manifest path under run_dir.",
      "type": "string"
    },
    "output_root": {
      "description": "Optional root for a new build.",
      "type": "string"
    },
    "parity_cases": {
      "description": "Optional parity-case path under run_dir.",
      "type": "string"
    },
    "publisher_prefix": {
      "description": "Caller-selected publisher prefix.",
      "type": "string"
    },
    "reuse_parity": {
      "description": "For action=finalize, reuse a live parity run from the last 24 hours after full hash revalidation.",
      "type": "boolean"
    },
    "run_dir": {
      "description": "Existing factory run directory.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `factory_agent.py` and embedded as the fenced Python below (sha256 72dc8b72531aa613…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `factory_agent.py` first:

```bash
python3 factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 factory_agent.py   # or on stdin
python3 factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/factory/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RAPP to Copilot Studio Factory — compile selected agent.py files into one Draft.

This is the portable control-plane wrapper for CopilotStudioDeploy. It keeps
the selected local RAPP agents authoritative, preserves an existing Draft when
extending it, and exposes the build -> provision -> parity -> finalize process
as explicit resumable actions.
"""

from __future__ import annotations

import importlib
import json
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/factory",
    "version": "1.0.3",
    "display_name": "RAPP to Copilot Studio Factory",
    "description": (
        "Turns any caller-selected group of local RAPP agent.py files into one "
        "provisioned, functionally parity-tested Copilot Studio Draft."
    ),
    "author": "kody-w",
    "tags": [
        "copilot_studio",
        "factory",
        "pipeline",
        "deployment",
        "parity",
    ],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent",
        "@kody-w/copilot_studio_parity_deploy",
    ],
    "example_call": {
        "args": {
            "action": "plan",
            "agents": ["HackerNews", "Weatheragent"],
            "display_name": "News and Weather",
            "environment": "00000000-0000-0000-0000-000000000000",
            "publisher_prefix": "rapp",
        }
    },
}


_DEPLOYER_MODULES = (
    "agents.copilot_studio_deploy_agent",
    "agents.rar_kody_w_copilot_studio_parity_deploy_agent",
    "copilot_studio_deploy_agent",
    "rar_kody_w_copilot_studio_parity_deploy_agent",
)


def _load_deployer():
    failures = []
    for module_name in _DEPLOYER_MODULES:
        try:
            module = importlib.import_module(module_name)
        except ModuleNotFoundError as error:
            failures.append(str(error))
            continue
        agent_class = getattr(module, "CopilotStudioDeployAgent", None)
        manifest = getattr(module, "__manifest__", {})
        if (
            agent_class is not None
            and manifest.get("name")
            == "@kody-w/copilot_studio_parity_deploy"
        ):
            return module, agent_class
    raise RuntimeError(
        "CopilotStudioDeployAgent is not installed. Install the declared "
        "@kody-w/copilot_studio_parity_deploy dependency. "
        + "; ".join(failures[-2:])
    )


def _parse_result(value):
    if isinstance(value, dict):
        return value
    if not isinstance(value, str):
        raise RuntimeError("CopilotStudioDeploy returned a non-string result")
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError as error:
        raise RuntimeError(
            "CopilotStudioDeploy returned non-JSON output: " + value[:500]
        ) from error
    if not isinstance(parsed, dict):
        raise RuntimeError("CopilotStudioDeploy result must be a JSON object")
    return parsed


def _write_json(module, path: Path, value) -> None:
    writer = getattr(module, "_write_json", None)
    if writer is None:
        raise RuntimeError(
            "Installed CopilotStudioDeploy is too old for factory extensions"
        )
    writer(path, value)


class RappCopilotStudioFactoryAgent(BasicAgent):
    """Resumable factory around the generic Copilot Studio deploy engine."""

    def __init__(self):
        self.name = "RappCopilotStudioFactory"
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
                            "doctor",
                            "plan",
                            "build",
                            "extend",
                            "provision",
                            "parity",
                            "finalize",
                            "verify",
                            "release_plan",
                            "status",
                        ],
                    },
                    "agents": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": (
                            "Tool names, class names, filenames, or paths for "
                            "the exact local agent.py files to compile."
                        ),
                    },
                    "display_name": {
                        "type": "string",
                        "description": "Copilot Studio display name.",
                    },
                    "environment": {
                        "type": "string",
                        "description": "Target Power Platform environment ID or URL.",
                    },
                    "publisher_prefix": {
                        "type": "string",
                        "description": "Caller-selected publisher prefix.",
                    },
                    "run_dir": {
                        "type": "string",
                        "description": "Existing factory run directory.",
                    },
                    "output_root": {
                        "type": "string",
                        "description": "Optional root for a new build.",
                    },
                    "infrastructure_manifest": {
                        "type": "string",
                        "description": "Optional manifest path under run_dir.",
                    },
                    "parity_cases": {
                        "type": "string",
                        "description": "Optional parity-case path under run_dir.",
                    },
                    "client_id": {
                        "type": "string",
                        "description": "Optional public-client ID for published parity.",
                    },
                    "dry_run": {
                        "type": "boolean",
                        "description": (
                            "For action=build, generate the complete manifest, "
                            "snapshots, and brief without initializing or pushing."
                        ),
                    },
                    "reuse_parity": {
                        "type": "boolean",
                        "description": (
                            "For action=finalize, reuse a live parity run from "
                            "the last 24 hours after full hash revalidation."
                        ),
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _call(self, action: str, **kwargs):
        _, agent_class = _load_deployer()
        payload = {"action": action, **kwargs}
        return _parse_result(agent_class().perform(**payload))

    def _extend(self, **kwargs):
        module, _ = _load_deployer()
        required_helpers = (
            "_resolve_agent_paths",
            "_build_manifest",
            "_snapshot_sources",
            "_brief_text",
            "_protected_identity",
            "_invoke_plugin_agent",
            "_materialize_skill_resources",
            "_validate_target_project",
            "_pac_pull_push",
            "_sha256",
            "_utc_now",
        )
        missing = [
            name for name in required_helpers
            if not hasattr(module, name)
        ]
        if missing:
            raise RuntimeError(
                "Installed CopilotStudioDeploy is too old for action=extend: "
                + ", ".join(missing)
            )

        run_dir_value = str(kwargs.get("run_dir") or "").strip()
        selectors = kwargs.get("agents")
        if not run_dir_value:
            raise ValueError("run_dir is required for action=extend")
        if not isinstance(selectors, list) or not selectors:
            raise ValueError("agents must contain the complete desired agent set")

        run_dir = Path(run_dir_value).expanduser().resolve()
        project = run_dir / "project"
        manifest_path = run_dir / "rapp-deploy-manifest.json"
        state_path = run_dir / "state.json"
        if not project.is_dir() or not manifest_path.is_file():
            raise ValueError("run_dir is not a complete Copilot Studio run")

        old_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        display_name = str(old_manifest.get("display_name") or "").strip()
        environment = str(old_manifest.get("environment") or "").strip()
        prefix = str(old_manifest.get("publisher_prefix") or "").strip()
        requested_identity = {
            "display_name": kwargs.get("display_name"),
            "environment": kwargs.get("environment"),
            "publisher_prefix": kwargs.get("publisher_prefix"),
        }
        existing_identity = {
            "display_name": display_name,
            "environment": environment,
            "publisher_prefix": prefix,
        }
        for key, requested in requested_identity.items():
            if requested is not None and str(requested).strip() != existing_identity[key]:
                raise ValueError(
                    f"extension cannot change existing {key}"
                )
        paths = module._resolve_agent_paths(selectors)
        new_manifest = module._build_manifest(
            paths,
            display_name=display_name,
            environment=environment,
            publisher_prefix=prefix,
        )
        old_tools = {
            row["tool_name"] for row in old_manifest.get("source_agents", [])
        }
        old_contracts = {
            row["tool_name"]: row
            for row in old_manifest.get("source_agents", [])
        }
        new_contracts = {
            row["tool_name"]: row
            for row in new_manifest.get("source_agents", [])
        }
        new_tools = set(new_contracts)
        removed = sorted(old_tools - new_tools)
        if removed:
            raise ValueError(
                "extension cannot remove existing source agents: "
                + ", ".join(removed)
            )
        for tool_name, old_contract in old_contracts.items():
            new_contract = new_contracts[tool_name]
            for field in ("class_name", "source_path", "source_sha256"):
                if new_contract.get(field) != old_contract.get(field):
                    raise ValueError(
                        "extension cannot replace existing source identity: "
                        f"{tool_name}.{field}"
                    )
        old_order = [
            row["tool_name"] for row in old_manifest.get("source_agents", [])
        ]
        caller_order = [
            row["tool_name"] for row in new_manifest.get("source_agents", [])
        ]
        stable_order = old_order + [
            tool_name for tool_name in caller_order
            if tool_name not in old_tools
        ]
        new_manifest["source_agents"] = [
            new_contracts[tool_name] for tool_name in stable_order
        ]

        identity = module._protected_identity(project)
        if (
            identity.get("displayName") != display_name
            or identity.get("EnvironmentId") != environment
        ):
            raise RuntimeError(
                "existing project identity differs from its deployment manifest"
            )
        module._snapshot_sources(new_manifest, run_dir)
        _write_json(module, manifest_path, new_manifest)
        brief_path = run_dir / "architect-brief.md"
        brief_path.write_text(
            module._brief_text(new_manifest, project),
            encoding="utf-8",
        )
        state = (
            json.loads(state_path.read_text(encoding="utf-8"))
            if state_path.is_file()
            else {"schema": "rapp-to-copilot-studio-state/1.0"}
        )
        state.update({
            "updated_at": module._utc_now(),
            "stage": "extension-planned",
            "manifest_sha256": module._sha256(manifest_path),
            "published": False,
        })
        _write_json(module, state_path, state)

        prompt = (
            f"Read the complete architect brief at {brief_path}. Extend the "
            f"existing initialized project at {project} in place. Preserve "
            "identity and every existing selected capability. Add only the "
            "new caller-selected source contracts. Missing runtime capabilities "
            "must become explicit provisionable infrastructure requirements, "
            "not terminal gaps or model-knowledge substitutes. Do not run PAC, "
            "push, or publish."
        )
        architect_output = module._invoke_plugin_agent(
            module.PLUGIN_AGENTS["architect"],
            prompt,
            cwd=run_dir,
            log_path=run_dir / "logs" / "architect-extension.log",
        )
        materialized = module._materialize_skill_resources(project)
        if module._protected_identity(project) != identity:
            raise RuntimeError(
                "architect changed protected Copilot Studio identity"
            )
        validation = module._validate_target_project(project, prefix)
        pac = module._pac_pull_push(
            project,
            run_dir / "logs" / "pac-extension-push.log",
            publisher_prefix=prefix,
            protected_identity=module._protected_identity(
                project,
                include_file_hashes=False,
            ),
        )
        state.update({
            "updated_at": module._utc_now(),
            "stage": "extension-pushed-unverified",
            "published": False,
        })
        _write_json(module, state_path, state)
        return {
            "status": "extension_pushed",
            "run_dir": str(run_dir),
            "source_agents": sorted(new_tools),
            "infrastructure_requests": [
                row["id"]
                for row in new_manifest.get("infrastructure_requests", [])
            ],
            "materialized_resources": materialized,
            "validation": validation,
            "architect": architect_output,
            "pac": pac,
            "published": False,
            "next_action": "provision",
        }

    def _status(self, run_dir_value: str):
        if not run_dir_value.strip():
            raise ValueError("run_dir is required for action=status")
        run_dir = Path(run_dir_value).expanduser().resolve()
        if not run_dir.is_dir():
            raise ValueError(f"run_dir does not exist: {run_dir}")
        for required in ("rapp-deploy-manifest.json", "state.json"):
            if not (run_dir / required).is_file():
                raise ValueError(
                    f"run_dir is missing required artifact: {required}"
                )
        result = {"status": "success", "run_dir": str(run_dir)}
        for name in (
            "state.json",
            "result.json",
            "infrastructure-receipts.json",
            "parity-evidence.json",
            "release-receipt.json",
        ):
            path = run_dir / name
            if path.is_file():
                result[name.removesuffix(".json")] = json.loads(
                    path.read_text(encoding="utf-8")
                )
        return result

    def perform(self, **kwargs):
        action = str(kwargs.get("action") or "").strip().lower()
        shared = {
            key: kwargs.get(key)
            for key in (
                "agents",
                "display_name",
                "environment",
                "publisher_prefix",
                "run_dir",
                "output_root",
                "infrastructure_manifest",
                "parity_cases",
                "client_id",
                "dry_run",
                "reuse_parity",
            )
            if kwargs.get(key) is not None
        }
        try:
            if action == "doctor":
                result = self._call("doctor")
            elif action == "plan":
                result = self._call("plan", **shared)
            elif action == "build":
                result = self._call("deploy", **shared)
            elif action == "extend":
                result = self._extend(**shared)
            elif action == "provision":
                result = self._call("provision", **shared)
            elif action == "parity":
                result = self._call("parity", **shared)
            elif action == "finalize":
                result = self._call("finalize", **shared)
            elif action == "verify":
                parity = self._call("parity", **shared)
                if parity.get("status") != "success":
                    result = {
                        "status": "parity_failed",
                        "parity": parity,
                    }
                else:
                    finalize = self._call("finalize", **shared)
                    result = {
                        "status": (
                            "success"
                            if finalize.get("status") == "success"
                            else "finalize_failed"
                        ),
                        "parity": parity,
                        "finalize": finalize,
                    }
            elif action == "release_plan":
                result = self._call("release_plan", **shared)
            elif action == "status":
                result = self._status(str(kwargs.get("run_dir") or ""))
            else:
                result = {
                    "status": "error",
                    "error": (
                        "unknown action; expected doctor, plan, build, extend, "
                        "provision, parity, finalize, verify, release_plan, or status"
                    ),
                }
        except (
            ImportError,
            OSError,
            RuntimeError,
            ValueError,
        ) as error:
            result = {
                "status": "error",
                "error": f"{type(error).__name__}: {error}",
            }
        return json.dumps(result, indent=2, ensure_ascii=True)


if __name__ == "__main__":
    print(RappCopilotStudioFactoryAgent().perform(action="doctor"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
