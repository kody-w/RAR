---
name: "rar-kody-w-copilot-studio-forge"
description: "Authors Copilot Studio, M365, and Foundry artifacts from RAPP agents through four embedded engines \u2014 bundles, topics, solutions, and exports."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/copilot_studio_forge_agent", "rar_sha256": "f30e91e542090161fd2b559f4565c5c63b0fd93cb51f9a208256eb6c2d689667", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "kody-w", "tags": ["copilot-studio", "forge", "transpiler", "mcs", "m365", "foundry", "authoring", "assimilated"]}
---

Copilot Studio Forge (assimilated) — author CS / M365 / Foundry artifacts from RAPP agents.

Consolidates four overlapping agents (copilot_studio_forge, topic_wizard,
copilot_studio_transpiler, agent_transpiler) into one authoring surface. Each
source agent's real logic is embedded verbatim as an internal engine; a single
dispatcher routes by `engine`. No credentials are hardcoded — engines read from
the environment or local config.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Engine-specific verb (e.g. forge/list/refresh/inspect/validate, wizard/generate/scan, transpile/analyze/preview).",
      "type": "string"
    },
    "agent_filename": {
      "description": "forge engine: specific agent file.",
      "type": "string"
    },
    "agent_name": {
      "description": "solution/export engine: agent to convert.",
      "type": "string"
    },
    "agents_dir": {
      "description": "topics engine: directory of agents/*.py to author topics from.",
      "type": "string"
    },
    "engine": {
      "description": "Which authoring engine: forge (swarm->CS bundle), topics (agents->topic yaml), solution (agent->full CS solution), export (agent->m365/foundry).",
      "enum": [
        "forge",
        "topics",
        "solution",
        "export",
        "help"
      ],
      "type": "string"
    },
    "output_dir": {
      "description": "Where to write generated artifacts.",
      "type": "string"
    },
    "platform": {
      "description": "export engine target platform.",
      "enum": [
        "m365",
        "copilot_studio",
        "foundry"
      ],
      "type": "string"
    },
    "swarm_name": {
      "description": "forge engine: swarm singleton name.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_forge_agent.py` and embedded as the fenced Python below (sha256 f30e91e542090161…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_forge_agent.py` first:

```bash
python3 copilot_studio_forge_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_forge_agent.py   # or on stdin
python3 copilot_studio_forge_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/copilot_studio_forge_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_forge_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/copilot_studio_forge_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Copilot Studio Forge (assimilated) — author CS / M365 / Foundry artifacts from RAPP agents.\n\nConsolidates four overlapping agents (copilot_studio_forge, topic_wizard,\ncopilot_studio_transpiler, agent_transpiler) into one authoring surface. Each\nsource agent's real logic is embedded verbatim as an internal engine; a single\ndispatcher routes by `engine`. No credentials are hardcoded — engines read from\nthe environment or local config."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/copilot_studio_forge_agent",
    "version": "1.0.2",
    "display_name": "CopilotStudioForge",
    "description": "Authors Copilot Studio, M365, and Foundry artifacts from RAPP agents through four embedded engines \u2014 bundles, topics, solutions, and exports.",
    "author": "kody-w",
    "tags": ["copilot-studio", "forge", "transpiler", "mcs", "m365", "foundry", "authoring", "assimilated"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": ["DATAVERSE_ENVIRONMENT_URL", "AZURE_TENANT_ID", "COPILOT_STUDIO_CLIENT_ID", "AI_PROJECT_CONNECTION_STRING"],
    "dependencies": ["@rapp/basic_agent"],
}

from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any
import ast
import glob
import hashlib
import json
import logging
import os
import re
import textwrap
import time
import urllib.error
import urllib.request
import zipfile

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:  # type: ignore
            def __init__(self, name=None, metadata=None):
                self.name = name
                self.metadata = metadata


class _EngineBase:
    """Plain shim so the embedded source-agent engines don't need BasicAgent.
    Each engine sets self.name/self.metadata in its own __init__; we just absorb
    the super().__init__(...) call without side effects."""
    def __init__(self, *args, **kwargs):
        if args:
            self.name = getattr(self, "name", args[0])


# ============================================================================
# Embedded engines — REAL logic ported verbatim from the source agents
# ============================================================================
_MS_REPO_RAW = "https://raw.githubusercontent.com/microsoft/skills-for-copilot-studio/main"

_MS_TEMPLATES = {
    "agent":        f"{_MS_REPO_RAW}/templates/agents/agent.mcs.yml",
    "child":        f"{_MS_REPO_RAW}/templates/agents/child-agent.mcs.yml",
    "topic":        f"{_MS_REPO_RAW}/templates/topics/question-topic.topic.mcs.yml",
    "greeting":     f"{_MS_REPO_RAW}/templates/topics/greeting.topic.mcs.yml",
    "fallback":     f"{_MS_REPO_RAW}/templates/topics/fallback.topic.mcs.yml",
    "mcp_action":   f"{_MS_REPO_RAW}/templates/actions/mcp-action.mcs.yml",
    "variable":     f"{_MS_REPO_RAW}/templates/variables/global-variable.variable.mcs.yml",
}

_MS_SCHEMA_URL = f"{_MS_REPO_RAW}/reference/bot.schema.yaml-authoring.json"

_DEFAULT_MODEL_HINT = "Sonnet46"

def _cache_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.dirname(here)  # the brainstem dir
    d = os.path.join(base, ".brainstem_data", "cs_forge_cache")
    os.makedirs(d, exist_ok=True)
    return d

def _cached_or_fetch(name, url, ttl_seconds=86400):
    """Fetch a small text resource, cache it under .brainstem_data/cs_forge_cache.
    Returns (text, source) where source is 'cache' or 'fetch'.
    Falls back to last cached copy on network failure."""
    path = os.path.join(_cache_dir(), name)
    fresh = (os.path.exists(path)
             and (time.time() - os.path.getmtime(path)) < ttl_seconds)
    if fresh:
        with open(path) as f:
            return f.read(), "cache"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "RAPP-CS-Forge/0.1"})
        body = urllib.request.urlopen(req, timeout=12).read().decode("utf-8")
        with open(path, "w") as f:
            f.write(body)
        return body, "fetch"
    except Exception as e:
        if os.path.exists(path):
            with open(path) as f:
                return f.read(), f"cache (stale; fetch failed: {e})"
        raise

def _ensure_templates():
    """Pull all MS templates + schema into the cache. Returns dict of cached paths."""
    paths = {}
    for key, url in _MS_TEMPLATES.items():
        _cached_or_fetch(f"template_{key}.yml", url)
        paths[key] = os.path.join(_cache_dir(), f"template_{key}.yml")
    _cached_or_fetch("bot.schema.yaml-authoring.json", _MS_SCHEMA_URL)
    paths["schema"] = os.path.join(_cache_dir(), "bot.schema.yaml-authoring.json")
    return paths

def _short_hash(s, n=6):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:n]

def _node_id(prefix, content):
    """Generate a deterministic CS node id like 'sendMessage_a1b2c3'.
    CS node ids must be unique within a topic; deriving from content
    keeps re-forges of the same swarm stable (good for diffing)."""
    return f"{prefix}_{_short_hash(content, 8)}"

def _pascal(s):
    parts = re.split(r"[\s_\-]+", s.strip())
    return "".join(p[:1].upper() + p[1:] for p in parts if p)

def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-") or "swarm"

def _yaml_block_scalar(text, indent=4):
    """Render a multi-line string as a YAML block scalar (`|` form).
    CS instructions blocks always use `|` — preserves newlines verbatim."""
    if text is None:
        text = ""
    pad = " " * indent
    lines = text.replace("\r\n", "\n").split("\n")
    return "\n".join(pad + ln for ln in lines)

def _yaml_quote(s):
    """Quote a YAML scalar safely. We intentionally do NOT use the PyYAML
    dump — too many style flags. CS YAML is hand-written by Microsoft and
    we mirror that style."""
    if s is None:
        return '""'
    if not isinstance(s, str):
        s = str(s)
    if any(c in s for c in [":", "#", "{", "}", "[", "]", ",", "&", "*", "!", "|", ">", "'", '"', "%", "@", "`"]):
        return json.dumps(s, ensure_ascii=False)
    if s.strip() != s or not s:
        return json.dumps(s, ensure_ascii=False)
    return s

class _PersonaInfo:
    """One persona discovered in the singleton:
       - kind: 'leaf' (pure-prompt) | 'composite' | 'public'
       - name: class name (without _Internal prefix)
       - soul: the SOUL constant text, if leaf
       - calls: list of other personas this one delegates to (composite/public)
       - description: from metadata
       - parameters: from metadata
       - python_compute: True if perform() does work beyond _llm_call/persona dispatch
       - python_summary: short description of what the Python does (for MCP stub)"""

    def __init__(self, name):
        self.name = name
        self.kind = "leaf"
        self.soul = None
        self.calls = []
        self.description = ""
        self.parameters = {"type": "object", "properties": {}, "required": []}
        self.python_compute = False
        self.python_summary = ""

def _extract_personas(tree, src):
    """Walk the AST, return:
        souls: dict[soul_const_name] -> string
        personas: list[_PersonaInfo] in source order
        public_class_name: name of the BasicAgent subclass NOT prefixed _Internal
                           and NOT BasicAgent itself"""
    souls = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id.startswith("_SOUL_"):
                    if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                        souls[t.id] = node.value.value
                    elif isinstance(node.value, ast.JoinedStr):  # f-string
                        souls[t.id] = "".join(
                            v.value for v in node.value.values
                            if isinstance(v, ast.Constant) and isinstance(v.value, str)
                        )

    personas = []
    public_class_name = None

    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        if node.name == "BasicAgent":
            continue
        # Skip the alias class (Foo(FooParent): pass) — those are duplicates
        if (len(node.body) == 1 and isinstance(node.body[0], ast.Pass)):
            continue

        is_internal = node.name.startswith("_Internal")
        is_basic_agent = any(
            (isinstance(b, ast.Name) and b.id == "BasicAgent") or
            (isinstance(b, ast.Attribute) and b.attr == "BasicAgent")
            for b in node.bases
        )
        # Public class: not internal, AND extends BasicAgent (or some BasicAgent subclass)
        if not is_internal and is_basic_agent:
            public_class_name = node.name

        info = _PersonaInfo(node.name.replace("_Internal", "", 1) if is_internal else node.name)

        # Mine metadata.description and parameters from __init__
        for sub in ast.walk(node):
            if isinstance(sub, ast.Assign):
                for t in sub.targets:
                    if (isinstance(t, ast.Attribute)
                            and isinstance(t.value, ast.Name)
                            and t.value.id == "self"
                            and t.attr == "metadata"):
                        # self.metadata = {...}
                        if isinstance(sub.value, ast.Dict):
                            for k, v in zip(sub.value.keys, sub.value.values):
                                if not isinstance(k, ast.Constant):
                                    continue
                                if k.value == "description":
                                    if isinstance(v, ast.Constant):
                                        info.description = v.value
                                    elif isinstance(v, ast.JoinedStr):
                                        info.description = "".join(
                                            x.value for x in v.values
                                            if isinstance(x, ast.Constant) and isinstance(x.value, str)
                                        )
                                elif k.value == "parameters":
                                    try:
                                        info.parameters = ast.literal_eval(v)
                                    except Exception:
                                        pass

        # Mine perform() body to classify leaf vs composite vs python-compute
        perform_node = next((m for m in node.body
                             if isinstance(m, ast.FunctionDef) and m.name == "perform"),
                            None)
        if perform_node:
            soul_used = None
            persona_calls = []
            other_compute_kinds = set()
            for sub in ast.walk(perform_node):
                # _llm_call(_SOUL_X, ...)
                if (isinstance(sub, ast.Call)
                        and isinstance(sub.func, ast.Name)
                        and sub.func.id == "_llm_call"
                        and sub.args
                        and isinstance(sub.args[0], ast.Name)
                        and sub.args[0].id.startswith("_SOUL_")):
                    soul_used = sub.args[0].id
                # _InternalX().perform(...)  → composite call
                elif (isinstance(sub, ast.Call)
                        and isinstance(sub.func, ast.Attribute)
                        and sub.func.attr == "perform"
                        and isinstance(sub.func.value, ast.Call)
                        and isinstance(sub.func.value.func, ast.Name)
                        and sub.func.value.func.id.startswith("_Internal")):
                    persona_calls.append(sub.func.value.func.id.replace("_Internal", "", 1))
                # File ops, urllib, regex, json — irreducible Python
                elif isinstance(sub, ast.Call) and isinstance(sub.func, ast.Attribute):
                    nm = sub.func.attr
                    if nm in ("makedirs", "open", "write", "urlopen", "search",
                              "match", "sub", "findall", "loads", "dumps", "remove"):
                        other_compute_kinds.add(nm)
                elif isinstance(sub, ast.With) or isinstance(sub, ast.For):
                    other_compute_kinds.add("control-flow")

            if soul_used and not persona_calls:
                info.kind = "leaf"
                info.soul = souls.get(soul_used, "")
            elif persona_calls and not soul_used:
                info.kind = "composite"
                info.calls = persona_calls
            elif persona_calls and soul_used:
                # Mixed — treat as composite, note the soul as fallback instructions
                info.kind = "composite"
                info.calls = persona_calls
                info.soul = souls.get(soul_used, "")
            else:
                # No soul, no persona calls — pure python (or trivial wrapper)
                info.kind = "leaf"

            if other_compute_kinds:
                info.python_compute = True
                info.python_summary = ", ".join(sorted(other_compute_kinds))

        personas.append(info)

    return souls, personas, public_class_name

def _emit_root_agent(public_name, display_name, instructions, starters):
    """Emit the gpt.default data file in the EXPORT shape (matching the
    botcomponent.../data files Microsoft ships in solution zips like
    enhanced-task-completion). The export shape is much leaner than the
    authoring template:
      - no `mcs.metadata` wrapper (componentName lives on the bot record,
        not the data field)
      - no `displayName` (also on the bot record)
      - no `conversationStarters` at this level
      - `gptCapabilities` + `aISettings.model.modelNameHint` + an
        `extensionData.lastUsedCustomModel` placeholder
    Display name + conversation starters are still useful — but they
    belong on the bot record itself, set during deploy, not in this YAML."""
    out = [
        "kind: GptComponentMetadata",
        "instructions: |",
        _yaml_block_scalar(instructions, indent=2),
        "gptCapabilities:",
        "  webBrowsing: true",
        "  codeInterpreter: true",
        "",
        "aISettings:",
        "  model:",
        f"    modelNameHint: {_DEFAULT_MODEL_HINT}",
        "",
        "  extensionData:",
        "    lastUsedCustomModel: {}",
    ]
    return "\n".join(out) + "\n"

def _emit_child_agent(persona):
    instructions = persona.soul or (
        f"You are the {persona.name} specialist. {persona.description or ''}"
    ).strip()
    description = (
        persona.description
        or f"Specialist that handles {persona.name} work in this pipeline."
    )
    out = [
        f"# Name: {persona.name}",
        f"# {persona.name}",
        "kind: AgentDialog",
        "",
        "beginDialog:",
        "  kind: OnToolSelected",
        "  id: main",
        f"  description: {_yaml_quote(description)}",
        "",
        "settings:",
        "  instructions: |",
        _yaml_block_scalar(instructions, indent=4),
        "",
        "inputType:",
        "  properties:",
        "    Input:",
        "      displayName: Input",
        "      description: Content the parent orchestrator passes to this specialist.",
        "      type: String",
        "",
        "outputType:",
        "  properties:",
        "    Result:",
        "      displayName: Result",
        f"      description: The {persona.name} specialist's output.",
        "      type: String",
    ]
    return "\n".join(out) + "\n"

def _emit_mcp_action_stub(action_name, description, op_id):
    """Stub template for irreducible Python compute. User must wire up
    the connection reference to a real MCP server (e.g. a brainstem
    exposed via the documented MCP-action protocol)."""
    out = [
        f"# Name: {action_name}",
        f"# {description}",
        "kind: TaskDialog",
        f"modelDisplayName: {_yaml_quote(action_name)}",
        f"modelDescription: {_yaml_quote(description)}",
        "action:",
        "  kind: InvokeExternalAgentTaskAction",
        "  connectionReference: REPLACE_WITH_MCP_CONNECTION_REFERENCE",
        "  connectionProperties:",
        "    mode: Invoker",
        "  operationDetails:",
        "    kind: ModelContextProtocolMetadata",
        f"    operationId: {_yaml_quote(op_id)}",
    ]
    return "\n".join(out) + "\n"

def _emit_global_variable(name, default, description, schema_prefix):
    out = [
        f"# Name: {name}",
        f"# {description}",
        f"name: {_yaml_quote(name)}",
        "aIVisibility: UseInAIContext",
        "scope: Conversation",
        f"description: {_yaml_quote(description)}",
        f"schemaName: {schema_prefix}.globalvariable.{name}",
        "kind: GlobalVariableComponent",
        f"defaultValue: {_yaml_quote(default if default is not None else '')}",
    ]
    return "\n".join(out) + "\n"

def _emit_conn_json_placeholder():
    """Microsoft's validate skill expects .mcs/conn.json with tenant/env URLs.
    We emit a placeholder so users see exactly what to fill in."""
    return json.dumps({
        "tenantId": "REPLACE_WITH_TENANT_ID",
        "environmentId": "REPLACE_WITH_ENVIRONMENT_ID",
        "environmentUrl": "https://REPLACE.crm.dynamics.com",
        "agentMgmtUrl": "https://REPLACE.api.powerplatform.com"
    }, indent=2) + "\n"

def _synthesize_pipeline_instructions(public_name, top_persona, leaves_in_order,
                                      composites_index):
    """Mechanical synthesis of root-agent instructions from the public class's
    perform() body. We list children in the order their _Internal*().perform()
    calls appear in the AST, with the composite expansions inlined.

    The instructions tell the orchestrator: 'when the user asks for X, do
    these things in order, calling the specialist children for each step.'
    Generative orchestration handles the routing — but with explicit ordering
    it stays stable across runs."""
    sequence = []
    visited = set()

    def expand(name):
        if name in visited:
            return
        visited.add(name)
        if name in composites_index:
            for sub in composites_index[name].calls:
                expand(sub)
        else:
            sequence.append(name)

    for name in top_persona.calls:
        expand(name)

    # Description first sentence, then the pipeline.
    intro = (top_persona.description
             or f"You are {public_name}, an orchestrator that runs a multi-step pipeline.")

    if not sequence:
        return intro + "\n\nFollow the user's request directly."

    lines = [intro, ""]
    lines.append("Pipeline (call each child agent in this order, passing the previous result forward):")
    for i, step in enumerate(sequence, 1):
        lines.append(f"  {i}. Route to the {step} child agent.")
    lines.append("")
    lines.append(
        "Always run the full pipeline. Do not skip steps. After the final child "
        "returns, present the user with the final artifact and a concise summary."
    )
    return "\n".join(lines)

def _try_validate_schema(workspace_path):
    """Best-effort offline schema validation of all .mcs.yml files in the
    workspace against bot.schema.yaml-authoring.json.

    The MS authoring schema's top-level `oneOf` only covers AdaptiveDialog +
    TaskDialog. The other kinds we emit (GptComponentMetadata, AgentDialog,
    GlobalVariableComponent) live in `#/definitions/<Kind>` and must be
    referenced directly. So we read each file's `kind:` and validate against
    the matching definition. Files with a kind not present in definitions
    are reported as 'skipped_kind' rather than a misleading top-level error.

    Returns dict with:
      ok: bool, files: int, validated: int, skipped: int,
      errors: [{file, message}], skipped_files: [{file, reason}],
      skipped_reason: str  (set only when whole validation was skipped)"""
    schema_path = os.path.join(_cache_dir(), "bot.schema.yaml-authoring.json")
    if not os.path.exists(schema_path):
        return {"ok": None, "files": 0, "validated": 0, "skipped": 0,
                "errors": [], "skipped_files": [],
                "skipped_reason": "MS schema not cached; run action='refresh' first."}
    try:
        import yaml  # PyYAML
    except ImportError:
        return {"ok": None, "files": 0, "validated": 0, "skipped": 0,
                "errors": [], "skipped_files": [],
                "skipped_reason": "PyYAML not installed; pip install pyyaml to validate."}
    try:
        import jsonschema  # noqa: F401
    except ImportError:
        return {"ok": None, "files": 0, "validated": 0, "skipped": 0,
                "errors": [], "skipped_files": [],
                "skipped_reason": "jsonschema not installed; pip install jsonschema to validate."}

    with open(schema_path) as f:
        schema = json.load(f)
    definitions = schema.get("definitions", schema.get("$defs", {}))

    files = []
    for root, _, fnames in os.walk(workspace_path):
        for fn in fnames:
            if fn.endswith(".mcs.yml"):
                files.append(os.path.join(root, fn))

    errors = []
    skipped_files = []
    validated = 0
    for fp in files:
        rel = os.path.relpath(fp, workspace_path)
        try:
            with open(fp) as f:
                doc = yaml.safe_load(f)
        except Exception as e:
            errors.append({"file": rel, "message": f"YAML parse error: {e}"[:300]})
            continue

        # Pick the definition by kind. Root agents have `kind:` at top; some
        # files embed it under a sub-key (mcs.metadata is a wrapper but kind
        # is still top-level in the templates we emit).
        kind = (doc or {}).get("kind") if isinstance(doc, dict) else None
        if not kind:
            skipped_files.append({"file": rel, "reason": "no top-level 'kind:' field"})
            continue
        if kind not in definitions:
            skipped_files.append({"file": rel,
                                  "reason": f"kind '{kind}' not in MS schema definitions"})
            continue

        # Known limitation: bot.schema.yaml-authoring.json's definitions for
        # GptComponentMetadata and AgentDialog have `additionalProperties: false`
        # but omit fields used by Microsoft's own templates (displayName,
        # aISettings, mcs.metadata). The canonical validator is
        # manage-agent.bundle.js (LSP) which has the full coverage. For these
        # kinds we do a shape check instead of full schema validation, and
        # tell the user to run the MS LSP for canonical validation.
        partial_schema_kinds = {"GptComponentMetadata", "AgentDialog"}
        if kind in partial_schema_kinds:
            required = {
                "GptComponentMetadata": ["kind"],
                "AgentDialog":          ["kind", "beginDialog"],
            }[kind]
            missing = [k for k in required if k not in doc]
            if missing:
                errors.append({
                    "file": rel, "kind": kind,
                    "message": f"shape check: missing required keys {missing}",
                })
            else:
                skipped_files.append({
                    "file": rel,
                    "reason": (f"kind '{kind}' passed shape check; offline schema "
                               f"is partial for this kind — run "
                               f"manage-agent.bundle.js validate for canonical check"),
                })
            continue

        try:
            sub_schema = {"$ref": f"#/definitions/{kind}", "definitions": definitions}
            jsonschema.validate(instance=doc, schema=sub_schema)
            validated += 1
        except Exception as e:
            errors.append({"file": rel, "kind": kind,
                           "message": str(e).split("\n")[0][:300]})
    return {"ok": (not errors), "files": len(files),
            "validated": validated, "skipped": len(skipped_files),
            "errors": errors, "skipped_files": skipped_files,
            "skipped_reason": ""}

def _zip_workspace(workspace_path):
    zip_path = workspace_path.rstrip("/") + ".zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, fnames in os.walk(workspace_path):
            for fn in fnames:
                full = os.path.join(root, fn)
                arc = os.path.relpath(full, os.path.dirname(workspace_path))
                zf.write(full, arc)
    return zip_path

def _resolve_singleton(swarm_name, agent_filename, agents_dir):
    """Find the singleton .py for the requested swarm. Returns (path, source)
    where source is 'local' or 'error'."""
    if agent_filename:
        candidate = agent_filename if os.path.isabs(agent_filename) \
            else os.path.join(agents_dir, agent_filename)
        if os.path.exists(candidate):
            return candidate, "local"
        return None, f"agent_filename not found: {candidate}"

    if not swarm_name:
        return None, "Provide swarm_name (e.g. 'BookFactory') or agent_filename."

    # Match against installed agents/<slug>_agent.py
    target = re.sub(r"[^a-z0-9]", "", swarm_name.lower())
    for fp in sorted(glob.glob(os.path.join(agents_dir, "*_agent.py"))):
        fname = os.path.basename(fp)
        stem = fname.replace("_agent.py", "").replace("_", "").replace("-", "")
        if stem == target:
            return fp, "local"
    return None, (
        f"No installed agent matching '{swarm_name}'. Use SwarmFactory.install "
        f"or SwarmFactory.list to add it first."
    )

class _ForgeEngine(_EngineBase):
    def __init__(self):
        self.name = "CopilotStudioForge"
        self.metadata = {
            "name": self.name,
            "description": (
                "Translate a RAPP swarm into a native Microsoft Copilot Studio "
                "YAML bundle (anchored on microsoft/skills-for-copilot-studio "
                "templates + schema). Emits a validated .zip ready for import "
                "via the Copilot Studio VS Code extension or pac CLI.\n\n"
                "TRANSLATION RULES (deterministic, LLM-free):\n"
                " • Pure-prompt persona (just _llm_call(SOUL, input)) → child "
                "agent (AgentDialog) with instructions=SOUL.\n"
                " • Composite persona (delegates to other personas) → folded "
                "into root agent's instructions as ordered pipeline steps.\n"
                " • Public class → root agent (GptComponentMetadata) with "
                "instructions synthesized from the perform() call sequence.\n"
                " • Python compute (file writes, regex, urllib, json parse) → "
                "mcp-action.mcs.yml STUB flagged for user wiring.\n"
                " • The forge does NOT push to a Copilot Studio environment. "
                "Push/pull/clone require the VS Code Copilot Studio extension "
                "or pac CLI with tenant creds — that's a separate confirmed step.\n\n"
                "Actions:\n"
                " • 'forge'    — translate + write bundle + zip\n"
                " • 'inspect'  — dry-run; report what would be emitted\n"
                " • 'validate' — schema-validate an emitted bundle\n"
                " • 'list'     — show forge-able installed agents\n"
                " • 'refresh'  — re-fetch MS templates + schema (cached 24h by default)"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["forge", "inspect", "validate", "list", "refresh"],
                        "description": "forge | inspect | validate | list | refresh"
                    },
                    "swarm_name": {
                        "type": "string",
                        "description": "Display/PascalCase name of the installed swarm to forge (e.g. 'BookFactory'). The forge resolves this against agents/*_agent.py."
                    },
                    "agent_filename": {
                        "type": "string",
                        "description": "Optional explicit path or filename of a singleton .py to forge. Wins over swarm_name when both are set."
                    },
                    "display_name": {
                        "type": "string",
                        "description": "Human-readable name shown in Copilot Studio. Defaults to the public class name."
                    },
                    "schema_prefix": {
                        "type": "string",
                        "description": "Schema prefix (publisher namespace) for variable schemaNames. Defaults to 'rapp' — set to your Power Platform publisher prefix for production use."
                    },
                    "path": {
                        "type": "string",
                        "description": "For action='validate': absolute path to a forged bundle directory."
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(self.name, self.metadata)

    # ─── action handlers ───────────────────────────────────────────────

    def _list(self):
        agents_dir = os.environ.get(
            "AGENTS_PATH",
            os.path.join(os.path.dirname(os.path.abspath(__file__))))
        targets = []
        for fp in sorted(glob.glob(os.path.join(agents_dir, "*_agent.py"))):
            fname = os.path.basename(fp)
            if fname == "basic_agent.py":
                continue
            try:
                with open(fp) as f:
                    src = f.read()
                tree = ast.parse(src, filename=fname)
                souls, personas, public_name = _extract_personas(tree, src)
                if not personas:
                    continue
                leaves = sum(1 for p in personas if p.kind == "leaf")
                composites = sum(1 for p in personas if p.kind == "composite")
                py_compute = sum(1 for p in personas if p.python_compute)
                targets.append({
                    "filename": fname,
                    "public_class": public_name,
                    "personas_total": len(personas),
                    "leaves_pure_prompt": leaves,
                    "composites": composites,
                    "personas_with_python_compute": py_compute,
                    "estimated_native_pct": (
                        round(100 * leaves / max(1, len(personas)), 1)
                        if personas else 0
                    ),
                })
            except Exception as e:
                targets.append({"filename": fname, "error": str(e)[:200]})
        return json.dumps({
            "status": "ok",
            "action": "list",
            "count": len(targets),
            "targets": targets,
        })

    def _refresh(self):
        try:
            paths = _ensure_templates()
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"Failed to refresh MS templates: {e}"})
        sizes = {k: os.path.getsize(v) for k, v in paths.items() if os.path.exists(v)}
        return json.dumps({
            "status": "ok",
            "action": "refresh",
            "cache_dir": _cache_dir(),
            "templates_cached": list(sizes.keys()),
            "sizes_bytes": sizes,
            "message": f"MS templates + schema cached at {_cache_dir()}.",
        })

    def _validate(self, path):
        if not path or not os.path.isdir(path):
            return json.dumps({"status": "error",
                               "message": f"validate requires path= an existing forged bundle dir. Got: {path!r}"})
        result = _try_validate_schema(path)
        return json.dumps({
            "status": "ok",
            "action": "validate",
            "path": path,
            "validation": result,
        })

    def _forge_or_inspect(self, action, swarm_name, agent_filename,
                         display_name, schema_prefix):
        agents_dir = os.environ.get(
            "AGENTS_PATH",
            os.path.join(os.path.dirname(os.path.abspath(__file__))))
        path, source = _resolve_singleton(swarm_name, agent_filename, agents_dir)
        if not path:
            return json.dumps({"status": "error", "message": source})

        try:
            with open(path) as f:
                src = f.read()
            tree = ast.parse(src, filename=os.path.basename(path))
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"Could not parse {path}: {e}"})

        souls, personas, public_class_name = _extract_personas(tree, src)
        if not personas:
            return json.dumps({"status": "error",
                               "message": f"No personas/agent classes found in {path}."})
        if not public_class_name:
            return json.dumps({"status": "error",
                               "message": (
                                   "Could not identify the public class (must extend "
                                   "BasicAgent and not be _Internal-prefixed)."
                               )})

        # Identify top persona (the public one) and split internals
        top = next((p for p in personas if p.name == public_class_name), None)
        if not top:
            top = personas[-1]  # fallback: last class is usually the public one

        composites_index = {p.name: p for p in personas
                            if p.kind == "composite" and p.name != public_class_name}

        leaves = [p for p in personas
                  if p.kind == "leaf" and p.name != public_class_name]

        # Native vs MCP-action breakdown
        native_count = len(leaves)
        mcp_action_personas = [p for p in personas
                               if p.python_compute and p.name != public_class_name]
        mcp_action_count = len(mcp_action_personas)

        display = display_name or public_class_name
        prefix = schema_prefix or _DEFAULT_PUBLISHER_PREFIX
        slug = _slug(public_class_name)
        bundle_id = f"{slug}-{_short_hash(src, 6)}"

        # Compose root agent instructions
        instructions = _synthesize_pipeline_instructions(
            public_class_name, top, leaves, composites_index
        )

        # Plan output
        plan = {
            "bundle_id": bundle_id,
            "root_agent": {
                "componentName": public_class_name,
                "displayName": display,
                "instructions_preview": instructions[:600],
                "model": _DEFAULT_MODEL_HINT,
            },
            "child_agents": [
                {"name": p.name,
                 "soul_present": bool(p.soul),
                 "description": p.description[:200]}
                for p in leaves
            ],
            "mcp_action_stubs": [
                {"name": p.name + "MCPAction",
                 "reason_python_compute": p.python_summary or "perform() does Python work",
                 "operation_id": f"{prefix}_{slug}_{_slug(p.name)}"}
                for p in mcp_action_personas
            ],
            "stats": {
                "personas_total": len(personas) - 1,  # exclude public
                "child_agents_native": native_count,
                "mcp_action_stubs": mcp_action_count,
                "native_pct": (
                    round(100 * native_count / max(1, native_count + mcp_action_count), 1)
                ),
            },
        }

        if action == "inspect":
            return json.dumps({
                "status": "ok",
                "action": "inspect",
                "source_path": path,
                "plan": plan,
                "message": (
                    f"Inspect complete. {native_count} native child agent(s), "
                    f"{mcp_action_count} MCP-action stub(s). No files written."
                ),
            })

        # Action == 'forge': make sure templates are cached, then write files
        try:
            _ensure_templates()
        except Exception as e:
            # Non-fatal: forge still works without templates because we emit
            # YAML directly. We just won't be able to schema-validate.
            plan["templates_warning"] = f"Could not refresh MS templates: {e}"

        brainstem_dir = os.path.dirname(agents_dir.rstrip("/"))
        forged_root = os.path.join(brainstem_dir, ".brainstem_data", "forged")
        os.makedirs(forged_root, exist_ok=True)
        workspace = os.path.join(forged_root, bundle_id)
        if os.path.exists(workspace):
            # Re-forging the same source; clean it.
            import shutil
            shutil.rmtree(workspace)
        os.makedirs(workspace)
        os.makedirs(os.path.join(workspace, "agents"))
        os.makedirs(os.path.join(workspace, "topics"))
        os.makedirs(os.path.join(workspace, "actions"))
        os.makedirs(os.path.join(workspace, "variables"))
        os.makedirs(os.path.join(workspace, ".mcs"))

        # Root agent
        starters = [
            {"title": "Get Started",
             "text": f"How does {display} work?"},
            {"title": "Run the pipeline",
             "text": f"Run {display} on this input: ..."},
        ]
        with open(os.path.join(workspace, "agent.mcs.yml"), "w") as f:
            f.write(_emit_root_agent(public_class_name, display, instructions, starters))

        # Child agents
        for p in leaves:
            child_dir = os.path.join(workspace, "agents", p.name)
            os.makedirs(child_dir, exist_ok=True)
            with open(os.path.join(child_dir, "agent.mcs.yml"), "w") as f:
                f.write(_emit_child_agent(p))

        # MCP-action stubs
        for p in mcp_action_personas:
            op_id = f"{prefix}_{slug}_{_slug(p.name)}"
            stub_path = os.path.join(workspace, "actions", f"{p.name}_mcp.mcs.yml")
            description = (
                f"Irreducible Python compute from {p.name}.perform() "
                f"({p.python_summary or 'computation'}). "
                f"Wire connectionReference to a brainstem MCP server exposing "
                f"the {op_id} operation."
            )
            with open(stub_path, "w") as f:
                f.write(_emit_mcp_action_stub(p.name + "MCPAction", description, op_id))

        # Conn placeholder (so the user can fill in tenant/env and run MS validators)
        with open(os.path.join(workspace, ".mcs", "conn.json"), "w") as f:
            f.write(_emit_conn_json_placeholder())

        # README inside the bundle so a human inspecting it knows the provenance
        readme = (
            f"# {display} — forged Copilot Studio bundle\n\n"
            f"Generated from: {os.path.basename(path)}\n"
            f"Source SHA-256 (first 16): {_short_hash(src, 16)}\n"
            f"Bundle id: {bundle_id}\n\n"
            f"## Native vs MCP-action\n"
            f"- Native child agents: {native_count}\n"
            f"- MCP-action stubs to wire up: {mcp_action_count}\n"
            f"- Native %: {plan['stats']['native_pct']}\n\n"
            f"## Layout\n"
            f"- `agent.mcs.yml` — root orchestrator\n"
            f"- `agents/<Persona>/agent.mcs.yml` — child agents (one per pure-prompt persona)\n"
            f"- `actions/*_mcp.mcs.yml` — MCP-action stubs (replace `connectionReference`)\n"
            f"- `.mcs/conn.json` — fill tenant/environment for MS validate scripts\n\n"
            f"## Next steps\n"
            f"1. Fill `.mcs/conn.json` with your Power Platform tenant/environment.\n"
            f"2. Wire each MCP-action stub's `connectionReference` to a real connector.\n"
            f"3. Validate: `node manage-agent.bundle.js validate --workspace <this-dir> ...`\n"
            f"   (requires a clone of microsoft/skills-for-copilot-studio).\n"
            f"4. Push via the Copilot Studio VS Code extension or pac CLI.\n"
        )
        with open(os.path.join(workspace, "README.md"), "w") as f:
            f.write(readme)

        # Schema validation (best effort)
        validation = _try_validate_schema(workspace)

        # Zip
        zip_path = _zip_workspace(workspace)

        return json.dumps({
            "status": "ok",
            "action": "forge",
            "source_path": path,
            "bundle_dir": workspace,
            "bundle_zip": zip_path,
            "bundle_zip_bytes": os.path.getsize(zip_path),
            "plan": plan,
            "validation": validation,
            "message": (
                f"Forged {display} → {os.path.basename(zip_path)} "
                f"({plan['stats']['native_pct']}% native, "
                f"{mcp_action_count} MCP-action stub(s) need wiring). "
                f"Bundle dir: {workspace}"
            ),
        })

    # ─── dispatch ─────────────────────────────────────────────────────

    def run(self, action="list", swarm_name="", agent_filename="",
                display_name="", schema_prefix="rapp", path="", **kwargs):
        if action == "list":
            return self._list()
        if action == "refresh":
            return self._refresh()
        if action == "validate":
            return self._validate(path)
        if action in ("forge", "inspect"):
            return self._forge_or_inspect(action, swarm_name, agent_filename,
                                          display_name, schema_prefix)
        return json.dumps({"status": "error",
                           "message": f"Unknown action {action!r}. "
                                      f"Use forge | inspect | validate | list | refresh."})

class _Scanner:
    """Walk a directory of RAPP *_agent.py files and extract the bits the
    wizard needs: class name, manifest, description, storage usage, URL
    constants. From those signals we pick a default topic pattern.
    """

    SKIP = {"basic_agent.py"}

    def scan(self, agents_dir):
        agents_dir = Path(agents_dir)
        if not agents_dir.is_dir():
            return {"status": "error",
                    "message": f"agents_dir not found: {agents_dir}"}
        results = []
        for path in sorted(agents_dir.glob("*_agent.py")):
            if path.name in self.SKIP:
                continue
            try:
                src = path.read_text(encoding="utf-8")
                tree = ast.parse(src, filename=str(path))
            except (OSError, SyntaxError) as e:
                results.append({"path": str(path), "error": str(e)})
                continue
            results.append(self._extract(path, src, tree))
        return {"status": "ok",
                "agents_dir": str(agents_dir),
                "count": len(results),
                "agents": results}

    def _extract(self, path, src, tree):
        info = {
            "path": str(path),
            "filename": path.name,
            "class_name": None,
            "agent_name": None,
            "description": None,
            "manifest_description": None,
            "uses_storage": False,
            "uses_urls": [],
            "default_pattern": "topic-only",
            "default_trigger_queries": [],
            "default_display_name": "",
            "default_intent_name": "",
        }
        # Manifest first — pure literal, safest source of description.
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for t in node.targets:
                    if isinstance(t, ast.Name) and t.id == "__manifest__":
                        try:
                            m = ast.literal_eval(node.value)
                            info["manifest_description"] = m.get("description")
                        except (ValueError, SyntaxError):
                            pass
        # Class + storage signal
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and not info["class_name"]:
                info["class_name"] = node.name
                for m in node.body:
                    if isinstance(m, ast.FunctionDef) and m.name == "__init__":
                        for stmt in m.body:
                            self._sniff_init_assign(stmt, info)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                seg = ast.get_source_segment(src, node) or ""
                if "AzureFileStorageManager" in seg or "storage_manager" in seg.lower():
                    info["uses_storage"] = True
        # URL constants anywhere in the module
        for n in ast.walk(tree):
            if isinstance(n, ast.Constant) and isinstance(n.value, str) \
                    and n.value.startswith(("http://", "https://")):
                info["uses_urls"].append(n.value)
        info["uses_urls"] = sorted(set(info["uses_urls"]))
        # Default pattern + naming
        self._fill_defaults(info)
        return info

    def _sniff_init_assign(self, stmt, info):
        if not isinstance(stmt, ast.Assign):
            return
        for tgt in stmt.targets:
            if not (isinstance(tgt, ast.Attribute) and isinstance(tgt.value, ast.Name)
                    and tgt.value.id == "self"):
                continue
            if tgt.attr == "name":
                try:
                    info["agent_name"] = ast.literal_eval(stmt.value)
                except (ValueError, SyntaxError):
                    pass
            elif tgt.attr == "metadata":
                try:
                    md = ast.literal_eval(stmt.value)
                    info["description"] = md.get("description")
                except (ValueError, SyntaxError):
                    pass

    def _fill_defaults(self, info):
        """Pick the most likely topic pattern + name defaults for this
        agent. The wizard surfaces these as the pre-filled values — the
        human can override anything before generating."""
        cls = (info.get("class_name") or "").lower()
        name = (info.get("agent_name") or "").lower()
        desc = (info.get("description") or info.get("manifest_description") or "").lower()
        urls = info.get("uses_urls") or []
        blob = cls + " " + name + " " + desc

        # Pattern detection — same heuristic the factory's policy uses,
        # exposed here so the human can see (and override) the choice.
        if info.get("uses_storage") and any(k in blob for k in
                                            ("save", "store", "remember", "manage memory", "managememory", "write")):
            info["default_pattern"] = "memory-save"
        elif info.get("uses_storage") and any(k in blob for k in
                                              ("recall", "read", "context", "memory")):
            info["default_pattern"] = "memory-recall"
        elif urls and not info.get("uses_storage"):
            info["default_pattern"] = "web-browse"
        else:
            info["default_pattern"] = "topic-only"

        # Display name: humanize the class name
        info["default_intent_name"] = _humanize(info["class_name"] or "Topic")
        info["default_display_name"] = info["default_intent_name"]

        # Trigger queries: lean on description for the headline phrasing
        info["default_trigger_queries"] = _seed_triggers(
            info["default_intent_name"],
            info.get("manifest_description") or info.get("description") or "",
            info["default_pattern"],
        )

def _humanize(camel):
    """HackerNewsAgent → 'Hacker News'; ContextMemoryAgent → 'Context Memory'."""
    if not camel:
        return "Topic"
    s = re.sub(r"([a-z])([A-Z])", r"\1 \2", camel)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", s)
    s = s.replace("_", " ").strip()
    if s.endswith(" Agent"):
        s = s[:-6]
    return re.sub(r"\s+", " ", s)

def _seed_triggers(intent, description, pattern):
    """Produce 4–6 trigger phrases that feel natural for the intent.
    Deterministic — the wizard pre-fills these and the human edits."""
    base = [intent]
    desc = (description or "").strip()
    if desc:
        # Use the first 8-ish words of the description as one trigger
        snippet = " ".join(desc.split()[:8]).rstrip(".,;")
        base.append(snippet)
    pattern_extras = {
        "memory-save": ["Remember that", "Save this", "Note that", "Don't forget that"],
        "memory-recall": ["What do you remember", "Recall my memories", "What did I tell you",
                          "List my memories"],
        "web-browse": [f"What's on {intent}", f"Show me {intent.lower()}", f"Latest from {intent}"],
        "topic-only": [intent.lower(), f"Tell me about {intent.lower()}"],
    }
    base.extend(pattern_extras.get(pattern, []))
    # Dedupe preserving order
    seen, out = set(), []
    for b in base:
        if b and b not in seen:
            seen.add(b); out.append(b)
    return out[:6]

def _yaml_str(s):
    """Single-line YAML scalar — quotes if needed."""
    if s is None:
        return '""'
    s = str(s)
    if any(c in s for c in ':#&*!|>\'"\n') or s.strip() != s:
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return s

def _bullets(items, indent=6):
    """Render a YAML list as joined lines with the given column indent."""
    pad = " " * indent
    return "\n".join(f"{pad}- {_yaml_str(i)}" for i in (items or []))

def _join(*lines):
    """Build a YAML block from individual lines. Blank list items render
    as empty lines. Newlines inside a single item are preserved."""
    out = []
    for ln in lines:
        if ln is None:
            continue
        out.append(ln)
    return "\n".join(out) + "\n"

def _header(component_name, description):
    return _join(
        "mcs.metadata:",
        f"  componentName: {_yaml_str(component_name)}",
        f"  description: {_yaml_str(description)}",
    ).rstrip("\n")

def _intent_block(intent_display_name, trigger_queries):
    return _join(
        "  intent:",
        f"    displayName: {_yaml_str(intent_display_name)}",
        "    includeInOnSelectIntent: true",
        "    triggerQueries:",
        _bullets(trigger_queries, indent=6),
    ).rstrip("\n")

def topic_only_yaml(*, component_name, description, intent_display_name,
                    trigger_queries, response_text):
    return _join(
        _header(component_name, description),
        "kind: AdaptiveDialog",
        "beginDialog:",
        "  kind: OnRecognizedIntent",
        "  id: main",
        _intent_block(intent_display_name, trigger_queries),
        "",
        "  actions:",
        "    - kind: SendActivity",
        "      id: sendMessage_main",
        "      activity:",
        "        text:",
        f"          - {_yaml_str(response_text)}",
        "",
        "    - kind: EndDialog",
        "      id: end_topic",
        "      clearTopicQueue: true",
    )

def web_browse_yaml(*, component_name, description, intent_display_name,
                    trigger_queries, browse_url, format_hint):
    fx = (f'=Concatenate("Fetch ", "{browse_url}", " and {format_hint}. '
          'Use the agent\'s web browsing — do not fabricate.")')
    return _join(
        _header(component_name, description),
        "kind: AdaptiveDialog",
        "beginDialog:",
        "  kind: OnRecognizedIntent",
        "  id: main",
        _intent_block(intent_display_name, trigger_queries),
        "",
        "  actions:",
        "    - kind: SendActivity",
        "      id: sendMessage_fetching",
        "      activity:",
        "        text:",
        f"          - {_yaml_str('Fetching from ' + browse_url + ' ...')}",
        "",
        "    - kind: SearchAndSummarizeContent",
        "      id: search_topic",
        "      variable: Topic.Answer",
        f"      userInput: {fx}",
        "      additionalInstructions: |-",
        "        Use the agent's built-in web browsing capability to read the URL above directly.",
        "        Do not fabricate. If browsing fails, reply exactly:",
        '        "I couldn\'t reach that source just now."',
        "",
        "    - kind: ConditionGroup",
        "      id: condition_answer",
        "      conditions:",
        "        - id: has_answer",
        "          condition: =!IsBlank(Topic.Answer)",
        "          actions:",
        "            - kind: SendActivity",
        "              id: sendMessage_answer",
        '              activity: "{Topic.Answer}"',
        "            - kind: EndDialog",
        "              id: end_topic",
        "              clearTopicQueue: true",
        "",
        "      elseActions:",
        "        - kind: SendActivity",
        "          id: sendMessage_failed",
        "          activity: I couldn't reach that source just now. Try again in a moment.",
    )

def memory_save_yaml(*, component_name, description, intent_display_name,
                     trigger_queries):
    return _join(
        _header(component_name, description),
        "kind: AdaptiveDialog",
        "beginDialog:",
        "  kind: OnRecognizedIntent",
        "  id: main",
        _intent_block(intent_display_name, trigger_queries),
        "",
        "  inputs:",
        "    - kind: AutomaticTaskParameter",
        "      propertyName: content",
        "      parameter:",
        "        description: The content to save to memory. Extract from the user's message.",
        "        displayName: Memory Content",
        "        entity: StringPrebuiltEntity",
        "",
        "    - kind: AutomaticTaskParameter",
        "      propertyName: memory_type",
        "      parameter:",
        "        description: |-",
        "          Classify the memory as one of fact (objective statement),",
        "          preference (like/dislike), insight (observation), task (todo).",
        "          Default to fact.",
        "        displayName: Memory Type",
        "        entity: StringPrebuiltEntity",
        "",
        "  actions:",
        "    - kind: ConditionGroup",
        "      id: condition_have_content",
        "      conditions:",
        "        - id: condition_content_blank",
        "          condition: =IsBlank(Topic.content)",
        "          actions:",
        "            - kind: Question",
        "              id: question_memory_content",
        "              alwaysPrompt: true",
        "              variable: Topic.content",
        "              prompt: What would you like me to remember?",
        "              entity: StringPrebuiltEntity",
        "",
        "    - kind: SetVariable",
        "      id: setVariable_resolved_type",
        "      variable: Topic.ResolvedType",
        '      value: =If(IsBlank(Topic.memory_type) Or Not(Topic.memory_type in ["fact", "preference", "insight", "task"]), "fact", Lower(Topic.memory_type))',
        "",
        "    - kind: SetVariable",
        "      id: setVariable_subject",
        "      variable: Topic.Subject",
        '      value: =Concatenate("RAPP-memory:", Topic.ResolvedType)',
        "",
        "    - kind: InvokeConnectorAction",
        "      id: dvAddNote_RAPP_memory",
        "      connectionReference: shared_commondataserviceforapps",
        "      connectionProperties:",
        "        mode: Maker",
        "      operationId: AddRow",
        "      input:",
        "        binding:",
        '          entityName: ="annotations"',
        "          item/subject: =Topic.Subject",
        "          item/notetext: =Topic.content",
        "      output:",
        "        binding:",
        "          response: Topic.AddResponse",
        "",
        "    - kind: SendActivity",
        "      id: sendMessage_saved",
        "      activity:",
        "        text:",
        "          - 'Saved {Topic.ResolvedType} memory: \"{Topic.content}\"'",
        "",
        "    - kind: EndDialog",
        "      id: end_remember_topic",
        "      clearTopicQueue: true",
    )

def memory_recall_yaml(*, component_name, description, intent_display_name,
                       trigger_queries):
    return _join(
        _header(component_name, description),
        "kind: AdaptiveDialog",
        "beginDialog:",
        "  kind: OnRecognizedIntent",
        "  id: main",
        _intent_block(intent_display_name, trigger_queries),
        "",
        "  inputs:",
        "    - kind: AutomaticTaskParameter",
        "      propertyName: keywords",
        "      parameter:",
        "        description: Optional keywords to filter memories by. Leave blank for full recall.",
        "        displayName: Keyword Filter",
        "        entity: StringPrebuiltEntity",
        "",
        "  actions:",
        "    - kind: SetVariable",
        "      id: setVariable_user_filter",
        "      variable: Topic.UserFilter",
        "      value: =Concatenate(\"_createdby_value eq '\", Text(System.User.Id), \"' and startswith(subject, 'RAPP-memory:')\")",
        "",
        "    - kind: SetVariable",
        "      id: setVariable_final_filter",
        "      variable: Topic.FinalFilter",
        "      value: =If(IsBlank(Topic.keywords), Topic.UserFilter, Concatenate(Topic.UserFilter, \" and contains(notetext, '\", Topic.keywords, \"')\"))",
        "",
        "    - kind: InvokeConnectorAction",
        "      id: dvListNotes_RAPP_memory",
        "      connectionReference: shared_commondataserviceforapps",
        "      connectionProperties:",
        "        mode: Maker",
        "      operationId: ListRows",
        "      input:",
        "        binding:",
        '          entityName: ="annotations"',
        "          $filter: =Topic.FinalFilter",
        '          $orderby: ="createdon desc"',
        '          $select: ="subject,notetext,createdon"',
        "          $top: =50",
        "      output:",
        "        binding:",
        "          response: Topic.ListResponse",
        "",
        "    - kind: ConditionGroup",
        "      id: condition_have_rows",
        "      conditions:",
        "        - id: condition_no_rows",
        "          condition: =IsBlank(Topic.ListResponse) Or IsBlank(Topic.ListResponse.value) Or CountRows(Topic.ListResponse.value) = 0",
        "          actions:",
        "            - kind: SendActivity",
        "              id: sendMessage_no_memories",
        "              activity:",
        "                text:",
        "                  - I don't have any memories stored yet. Tell me something to remember and I'll save it.",
        "",
        "            - kind: EndDialog",
        "              id: end_recall_empty",
        "              clearTopicQueue: true",
        "",
        "    - kind: SendActivity",
        "      id: sendMessage_recall",
        '      activity: "{Topic.ListResponse.value}"',
        "",
        "    - kind: EndDialog",
        "      id: end_recall_topic",
        "      clearTopicQueue: true",
    )

PATTERN_BUILDERS = {
    "topic-only": topic_only_yaml,
    "web-browse": web_browse_yaml,
    "memory-save": memory_save_yaml,
    "memory-recall": memory_recall_yaml,
}

_WIZARD_HTML_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>RAPP → MCS Topic Wizard</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
  :root {
    --bg: #0d1117; --surface: #161b22; --surface2: #21262d; --border: #30363d;
    --text: #e6edf3; --dim: #8b949e; --muted: #656d76;
    --accent: #58a6ff; --accent2: #bc8cff; --green: #3fb950; --amber: #d29922;
    --red: #f85149;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 0; background: var(--bg); color: var(--text);
    font: 14px/1.5 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
  }
  header {
    padding: 16px 24px; border-bottom: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center;
    background: var(--surface);
  }
  header h1 { margin: 0; font-size: 18px; }
  header .stats { color: var(--dim); font-size: 12px; }
  main { display: grid; grid-template-columns: 280px 1fr 1fr; height: calc(100vh - 60px); }
  nav {
    border-right: 1px solid var(--border); overflow: auto; padding: 12px; background: var(--surface);
  }
  nav .agent-pill {
    display: block; padding: 10px 12px; margin: 0 0 6px 0; border-radius: 6px;
    cursor: pointer; border: 1px solid transparent; color: var(--text);
    font-size: 13px; transition: background 0.1s;
  }
  nav .agent-pill:hover { background: var(--surface2); }
  nav .agent-pill.active { background: var(--surface2); border-color: var(--accent); }
  nav .agent-pill .name { font-weight: 600; }
  nav .agent-pill .pattern {
    display: inline-block; margin-top: 4px; padding: 2px 6px; font-size: 11px;
    background: var(--surface); border-radius: 4px; color: var(--dim);
  }
  nav .agent-pill .pattern.memory-save  { color: var(--accent2); }
  nav .agent-pill .pattern.memory-recall{ color: var(--accent); }
  nav .agent-pill .pattern.web-browse   { color: var(--green); }
  nav .agent-pill .pattern.topic-only   { color: var(--amber); }
  nav .toolbar {
    border-top: 1px solid var(--border); padding-top: 12px; margin-top: 12px;
    display: flex; flex-direction: column; gap: 6px;
  }
  nav .toolbar button {
    width: 100%; padding: 8px 10px; background: var(--surface2); color: var(--text);
    border: 1px solid var(--border); border-radius: 6px; cursor: pointer; font: inherit;
  }
  nav .toolbar button:hover { background: var(--border); }
  nav .toolbar button.primary { background: var(--accent); border-color: var(--accent); color: #0d1117; font-weight: 600; }

  section.editor, section.preview { overflow: auto; padding: 20px 24px; }
  section.editor { border-right: 1px solid var(--border); background: var(--bg); }
  section.preview { background: var(--bg); }
  section h2 { margin: 0 0 16px 0; font-size: 14px; color: var(--dim); text-transform: uppercase; letter-spacing: 0.06em; }
  label { display: block; font-size: 12px; color: var(--dim); margin-bottom: 4px; margin-top: 14px; }
  label:first-of-type { margin-top: 0; }
  input[type=text], textarea, select {
    width: 100%; padding: 8px 10px; background: var(--surface); color: var(--text);
    border: 1px solid var(--border); border-radius: 6px; font: 13px/1.4 -apple-system, BlinkMacSystemFont, sans-serif;
  }
  textarea { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; min-height: 90px; resize: vertical; }
  .row { display: flex; gap: 10px; }
  .row > * { flex: 1; }
  .pattern-radio { display: flex; gap: 8px; flex-wrap: wrap; }
  .pattern-radio label {
    display: inline-flex; gap: 6px; align-items: center; padding: 8px 12px;
    background: var(--surface); border: 1px solid var(--border); border-radius: 6px;
    cursor: pointer; margin: 0; font-size: 13px; color: var(--text);
  }
  .pattern-radio label.selected { border-color: var(--accent); background: var(--surface2); }
  .pattern-radio input { margin: 0; }
  .preview-actions {
    display: flex; gap: 8px; margin-bottom: 12px;
  }
  .preview-actions button {
    padding: 6px 12px; font-size: 12px; background: var(--surface2); color: var(--text);
    border: 1px solid var(--border); border-radius: 6px; cursor: pointer;
  }
  .preview-actions button:hover { background: var(--border); }
  pre.yaml {
    margin: 0; padding: 16px; background: var(--surface); border: 1px solid var(--border);
    border-radius: 6px; overflow: auto; font-size: 12px; line-height: 1.55;
    white-space: pre; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    color: var(--text);
  }
  .step-help {
    background: var(--surface); border-left: 3px solid var(--accent);
    padding: 10px 14px; border-radius: 0 6px 6px 0; margin-bottom: 16px;
    font-size: 13px; color: var(--dim);
  }
  .step-help strong { color: var(--text); }
  .empty {
    display: flex; align-items: center; justify-content: center; flex-direction: column;
    height: 100%; color: var(--dim);
  }
  .empty h2 { color: var(--dim); }
  .badge { display: inline-block; padding: 2px 8px; font-size: 11px; border-radius: 10px; background: var(--surface2); color: var(--dim); margin-left: 8px;}
  .filename { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 12px; color: var(--dim); }
</style>
</head>
<body>
<header>
  <h1>RAPP → MCS Topic Wizard</h1>
  <div class="stats" id="stats">
    <span id="agents-dir-display"></span>
    <span class="badge" id="count-badge">0 agents</span>
  </div>
</header>
<main>
  <nav>
    <div id="agent-list"></div>
    <div class="toolbar">
      <button id="btn-download-current">Download this .mcs.yml</button>
      <button id="btn-download-all" class="primary">Download all (.json bundle)</button>
      <button id="btn-copy-config">Copy config JSON</button>
      <button id="btn-reset">Reset to defaults</button>
    </div>
  </nav>

  <section class="editor" id="editor">
    <div class="empty">
      <h2>Select an agent on the left</h2>
      <p>Step through each one, edit its topic, and grab the YAML.</p>
    </div>
  </section>

  <section class="preview" id="preview">
    <div class="empty">
      <h2>YAML preview</h2>
    </div>
  </section>
</main>

<script>
// ─── Embedded scan results (baked at wizard-emit time) ────────────
const SCAN = __SCAN_JSON__;
const AGENTS_DIR = __AGENTS_DIR_JSON__;
const TOPICS_DIR_HINT = __TOPICS_DIR_JSON__;

// ─── Per-agent editable config (initialised from defaults) ─────────
const CONFIG = SCAN.agents
  .filter(a => !a.error)
  .map(a => ({
    filename: a.filename,
    class_name: a.class_name,
    pattern: a.default_pattern,
    component_name: a.default_display_name,
    intent_display_name: a.default_intent_name,
    description: a.manifest_description || a.description || '',
    trigger_queries: a.default_trigger_queries.slice(),
    response_text: 'This is the ' + a.default_intent_name + ' topic. Edit me.',
    browse_url: (a.uses_urls[0] || ''),
    format_hint: 'summarize as a numbered markdown list',
    topic_filename: a.default_intent_name.replace(/\s+/g,'') + '.mcs.yml',
  }));

document.getElementById('agents-dir-display').textContent = AGENTS_DIR;
document.getElementById('count-badge').textContent = CONFIG.length + ' agents';

// ─── YAML builders (mirror the python builders) ────────────────────
function yamlStr(s) {
  if (s === null || s === undefined) return '""';
  s = String(s);
  if (/[:#&*!|>'"\n]/.test(s) || s.trim() !== s) {
    return '"' + s.replace(/\\/g,'\\\\').replace(/"/g,'\\"') + '"';
  }
  return s;
}
function bullets(items, indent='      - ') {
  return (items || []).map(i => indent + yamlStr(i)).join('\n');
}
function topicOnly(c) {
  return [
    'mcs.metadata:',
    '  componentName: ' + yamlStr(c.component_name),
    '  description: ' + yamlStr(c.description || c.component_name),
    'kind: AdaptiveDialog',
    'beginDialog:',
    '  kind: OnRecognizedIntent',
    '  id: main',
    '  intent:',
    '    displayName: ' + yamlStr(c.intent_display_name),
    '    includeInOnSelectIntent: true',
    '    triggerQueries:',
    bullets(c.trigger_queries),
    '',
    '  actions:',
    '    - kind: SendActivity',
    '      id: sendMessage_main',
    '      activity:',
    '        text:',
    '          - ' + yamlStr(c.response_text),
    '',
    '    - kind: EndDialog',
    '      id: end_topic',
    '      clearTopicQueue: true',
    '',
  ].join('\n');
}
function webBrowse(c) {
  const fx = '=Concatenate("Fetch ", "' + c.browse_url + '", " and ' + c.format_hint
    + '. Use the agent\'s web browsing — do not fabricate.")';
  return [
    'mcs.metadata:',
    '  componentName: ' + yamlStr(c.component_name),
    '  description: ' + yamlStr(c.description || c.component_name),
    'kind: AdaptiveDialog',
    'beginDialog:',
    '  kind: OnRecognizedIntent',
    '  id: main',
    '  intent:',
    '    displayName: ' + yamlStr(c.intent_display_name),
    '    includeInOnSelectIntent: true',
    '    triggerQueries:',
    bullets(c.trigger_queries),
    '',
    '  actions:',
    '    - kind: SendActivity',
    '      id: sendMessage_fetching',
    '      activity:',
    '        text:',
    '          - ' + yamlStr('Fetching from ' + c.browse_url + ' ...'),
    '',
    '    - kind: SearchAndSummarizeContent',
    '      id: search_topic',
    '      variable: Topic.Answer',
    '      userInput: ' + fx,
    '      additionalInstructions: |-',
    '        Use the agent\'s built-in web browsing capability to read the URL above directly.',
    '        Do not fabricate. If browsing fails, reply exactly: "I couldn\'t reach that source just now."',
    '',
    '    - kind: ConditionGroup',
    '      id: condition_answer',
    '      conditions:',
    '        - id: has_answer',
    '          condition: =!IsBlank(Topic.Answer)',
    '          actions:',
    '            - kind: SendActivity',
    '              id: sendMessage_answer',
    '              activity: "{Topic.Answer}"',
    '            - kind: EndDialog',
    '              id: end_topic',
    '              clearTopicQueue: true',
    '',
    '      elseActions:',
    '        - kind: SendActivity',
    '          id: sendMessage_failed',
    '          activity: I couldn\'t reach that source just now. Try again in a moment.',
    '',
  ].join('\n');
}
function memorySave(c) {
  return [
    'mcs.metadata:',
    '  componentName: ' + yamlStr(c.component_name),
    '  description: ' + yamlStr(c.description || c.component_name),
    'kind: AdaptiveDialog',
    'beginDialog:',
    '  kind: OnRecognizedIntent',
    '  id: main',
    '  intent:',
    '    displayName: ' + yamlStr(c.intent_display_name),
    '    includeInOnSelectIntent: true',
    '    triggerQueries:',
    bullets(c.trigger_queries),
    '',
    '  inputs:',
    '    - kind: AutomaticTaskParameter',
    '      propertyName: content',
    '      parameter:',
    '        description: The content to save to memory.',
    '        displayName: Memory Content',
    '        entity: StringPrebuiltEntity',
    '',
    '    - kind: AutomaticTaskParameter',
    '      propertyName: memory_type',
    '      parameter:',
    '        description: Classify the memory (fact / preference / insight / task). Default fact.',
    '        displayName: Memory Type',
    '        entity: StringPrebuiltEntity',
    '',
    '  actions:',
    '    - kind: SetVariable',
    '      id: setVariable_resolved_type',
    '      variable: Topic.ResolvedType',
    '      value: =If(IsBlank(Topic.memory_type) Or Not(Topic.memory_type in ["fact", "preference", "insight", "task"]), "fact", Lower(Topic.memory_type))',
    '',
    '    - kind: SetVariable',
    '      id: setVariable_subject',
    '      variable: Topic.Subject',
    '      value: =Concatenate("RAPP-memory:", Topic.ResolvedType)',
    '',
    '    - kind: InvokeConnectorAction',
    '      id: dvAddNote_RAPP_memory',
    '      connectionReference: shared_commondataserviceforapps',
    '      connectionProperties:',
    '        mode: Maker',
    '      operationId: AddRow',
    '      input:',
    '        binding:',
    '          entityName: ="annotations"',
    '          item/subject: =Topic.Subject',
    '          item/notetext: =Topic.content',
    '      output:',
    '        binding:',
    '          response: Topic.AddResponse',
    '',
    '    - kind: SendActivity',
    '      id: sendMessage_saved',
    '      activity:',
    '        text:',
    '          - \'Saved {Topic.ResolvedType} memory: "{Topic.content}"\'',
    '',
    '    - kind: EndDialog',
    '      id: end_remember_topic',
    '      clearTopicQueue: true',
    '',
  ].join('\n');
}
function memoryRecall(c) {
  return [
    'mcs.metadata:',
    '  componentName: ' + yamlStr(c.component_name),
    '  description: ' + yamlStr(c.description || c.component_name),
    'kind: AdaptiveDialog',
    'beginDialog:',
    '  kind: OnRecognizedIntent',
    '  id: main',
    '  intent:',
    '    displayName: ' + yamlStr(c.intent_display_name),
    '    includeInOnSelectIntent: true',
    '    triggerQueries:',
    bullets(c.trigger_queries),
    '',
    '  inputs:',
    '    - kind: AutomaticTaskParameter',
    '      propertyName: keywords',
    '      parameter:',
    '        description: Optional keyword filter. Blank for full recall.',
    '        displayName: Keyword Filter',
    '        entity: StringPrebuiltEntity',
    '',
    '  actions:',
    '    - kind: SetVariable',
    '      id: setVariable_user_filter',
    '      variable: Topic.UserFilter',
    '      value: =Concatenate("_createdby_value eq \'", Text(System.User.Id), "\' and startswith(subject, \'RAPP-memory:\')")',
    '',
    '    - kind: SetVariable',
    '      id: setVariable_final_filter',
    '      variable: Topic.FinalFilter',
    '      value: =If(IsBlank(Topic.keywords), Topic.UserFilter, Concatenate(Topic.UserFilter, " and contains(notetext, \'", Topic.keywords, "\')"))',
    '',
    '    - kind: InvokeConnectorAction',
    '      id: dvListNotes_RAPP_memory',
    '      connectionReference: shared_commondataserviceforapps',
    '      connectionProperties:',
    '        mode: Maker',
    '      operationId: ListRows',
    '      input:',
    '        binding:',
    '          entityName: ="annotations"',
    '          $filter: =Topic.FinalFilter',
    '          $orderby: ="createdon desc"',
    '          $select: ="subject,notetext,createdon"',
    '          $top: =50',
    '      output:',
    '        binding:',
    '          response: Topic.ListResponse',
    '',
    '    - kind: SendActivity',
    '      id: sendMessage_recall',
    '      activity: "{Topic.ListResponse.value}"',
    '',
    '    - kind: EndDialog',
    '      id: end_recall_topic',
    '      clearTopicQueue: true',
    '',
  ].join('\n');
}
const BUILDERS = {
  'topic-only': topicOnly,
  'web-browse': webBrowse,
  'memory-save': memorySave,
  'memory-recall': memoryRecall,
};

// ─── UI state + render ──────────────────────────────────────────────
let selected = 0;
function renderNav() {
  const el = document.getElementById('agent-list');
  el.innerHTML = '';
  CONFIG.forEach((c, i) => {
    const div = document.createElement('div');
    div.className = 'agent-pill' + (i === selected ? ' active' : '');
    div.onclick = () => { selected = i; renderNav(); renderEditor(); renderPreview(); };
    div.innerHTML =
      '<div class="name">' + c.intent_display_name + '</div>' +
      '<div class="filename">' + c.filename + '</div>' +
      '<span class="pattern ' + c.pattern + '">' + c.pattern + '</span>';
    el.appendChild(div);
  });
}

function renderEditor() {
  const c = CONFIG[selected];
  if (!c) return;
  const e = document.getElementById('editor');
  e.innerHTML = '';
  e.appendChild(html(`
    <h2>Step ${selected+1} of ${CONFIG.length} · ${c.filename}</h2>
    <div class="step-help">
      <strong>What this is:</strong> the topic an LLM-driven Copilot Studio agent
      will route to when a user's message matches one of the trigger queries below.
      Pick the pattern that best matches what the source agent does — the wizard
      pre-fills sensible defaults, but everything is editable.
    </div>

    <label>Pattern (decides the topic shape)</label>
    <div class="pattern-radio" id="pattern-radio"></div>

    <div class="row" style="margin-top:14px;">
      <div>
        <label>Component name (shown in Copilot Studio)</label>
        <input type="text" id="component_name" value="${esc(c.component_name)}">
      </div>
      <div>
        <label>Intent display name</label>
        <input type="text" id="intent_display_name" value="${esc(c.intent_display_name)}">
      </div>
    </div>

    <label>Output topic filename</label>
    <input type="text" id="topic_filename" value="${esc(c.topic_filename)}">

    <label>Description (in mcs.metadata)</label>
    <textarea id="description" rows="3">${esc(c.description)}</textarea>

    <label>Trigger queries (one per line — phrases users say to invoke this topic)</label>
    <textarea id="trigger_queries" rows="6">${esc(c.trigger_queries.join('\n'))}</textarea>

    <div id="pattern-specific"></div>
  `));

  // pattern radio
  const r = e.querySelector('#pattern-radio');
  Object.keys(BUILDERS).forEach(p => {
    const lab = document.createElement('label');
    lab.className = p === c.pattern ? 'selected' : '';
    lab.innerHTML = '<input type="radio" name="pattern" value="' + p + '"'
      + (p === c.pattern ? ' checked' : '') + '> ' + p;
    lab.onclick = () => { setTimeout(() => {
      c.pattern = r.querySelector('input:checked').value;
      renderNav(); renderEditor(); renderPreview();
    }, 0); };
    r.appendChild(lab);
  });

  // pattern-specific fields
  const ps = e.querySelector('#pattern-specific');
  if (c.pattern === 'topic-only') {
    ps.innerHTML = '<label>Response text (what the topic says when triggered)</label>'
      + '<textarea id="response_text" rows="3">' + esc(c.response_text) + '</textarea>';
    ps.querySelector('#response_text').oninput = ev => { c.response_text = ev.target.value; renderPreview(); };
  } else if (c.pattern === 'web-browse') {
    ps.innerHTML =
      '<label>Browse URL (the source the agent\'s webBrowsing will read)</label>'
      + '<input type="text" id="browse_url" value="' + esc(c.browse_url) + '">'
      + '<label>Format hint (told to the model along with the URL)</label>'
      + '<input type="text" id="format_hint" value="' + esc(c.format_hint) + '">';
    ps.querySelector('#browse_url').oninput = ev => { c.browse_url = ev.target.value; renderPreview(); };
    ps.querySelector('#format_hint').oninput = ev => { c.format_hint = ev.target.value; renderPreview(); };
  } else if (c.pattern === 'memory-save') {
    ps.innerHTML = '<div class="step-help">Calls <strong>shared_commondataserviceforapps</strong> '
      + '→ <strong>AddRow</strong> against the OOTB <code>annotations</code> table. '
      + 'subject = <code>RAPP-memory:&lt;type&gt;</code>, notetext = the user\'s content. '
      + 'No custom Dataverse tables, no Azure Function.</div>';
  } else if (c.pattern === 'memory-recall') {
    ps.innerHTML = '<div class="step-help">Calls <strong>shared_commondataserviceforapps</strong> '
      + '→ <strong>ListRows</strong> against <code>annotations</code>, filtered to '
      + '<code>_createdby_value eq System.User.Id</code> AND '
      + '<code>startswith(subject, \'RAPP-memory:\')</code>, ordered by <code>createdon desc</code>.</div>';
  }

  // generic-field bindings
  bind('#component_name', v => c.component_name = v);
  bind('#intent_display_name', v => c.intent_display_name = v);
  bind('#topic_filename', v => c.topic_filename = v);
  bind('#description', v => c.description = v);
  bind('#trigger_queries', v => c.trigger_queries = v.split('\n').map(s => s.trim()).filter(Boolean));
}

function bind(sel, setter) {
  const node = document.querySelector(sel);
  if (!node) return;
  node.oninput = ev => { setter(ev.target.value); renderPreview(); };
}

function renderPreview() {
  const c = CONFIG[selected];
  if (!c) return;
  const yaml = BUILDERS[c.pattern](c);
  const p = document.getElementById('preview');
  p.innerHTML = '';
  p.appendChild(html(`
    <h2>${esc(c.topic_filename)} · preview</h2>
    <div class="preview-actions">
      <button id="btn-copy-yaml">Copy YAML</button>
      <button id="btn-download-this">Download this file</button>
    </div>
    <pre class="yaml" id="yaml-output"></pre>
  `));
  p.querySelector('#yaml-output').textContent = yaml;
  p.querySelector('#btn-copy-yaml').onclick = () => copyText(yaml);
  p.querySelector('#btn-download-this').onclick = () => downloadFile(c.topic_filename, yaml);
}

// ─── Downloads + clipboard ──────────────────────────────────────────
function downloadFile(name, text) {
  const blob = new Blob([text], {type:'text/yaml;charset=utf-8'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
function downloadAllBundle() {
  const bundle = {
    schema: 'topic-wizard-bundle/1.0',
    generated_at: new Date().toISOString(),
    agents_dir: AGENTS_DIR,
    topics_dir_hint: TOPICS_DIR_HINT,
    files: Object.fromEntries(CONFIG.map(c => [c.topic_filename, BUILDERS[c.pattern](c)])),
    config: CONFIG,
  };
  downloadFile('topic_wizard_bundle.json', JSON.stringify(bundle, null, 2));
}
function copyText(t) { navigator.clipboard.writeText(t); }
function copyConfig() { copyText(JSON.stringify({ config: CONFIG }, null, 2)); }

document.getElementById('btn-download-current').onclick = () => {
  const c = CONFIG[selected]; if (!c) return;
  downloadFile(c.topic_filename, BUILDERS[c.pattern](c));
};
document.getElementById('btn-download-all').onclick = downloadAllBundle;
document.getElementById('btn-copy-config').onclick = copyConfig;
document.getElementById('btn-reset').onclick = () => { location.reload(); };

// ─── small helpers ──────────────────────────────────────────────────
function html(s) { const t = document.createElement('template'); t.innerHTML = s.trim(); return t.content.firstChild; }
function esc(s) { return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

// ─── bootstrap ──────────────────────────────────────────────────────
renderNav();
if (CONFIG.length) { selected = 0; renderEditor(); renderPreview(); }
</script>
</body>
</html>
"""

class _TopicEngine(_EngineBase):
    def __init__(self):
        self.name = "TopicWizard"
        self.metadata = {
            "name": self.name,
            "description": (
                "Convert rapp_brainstem/agents/*.py into Microsoft Copilot "
                "Studio topic .mcs.yml files, step-by-step.\n\n"
                "Actions:\n"
                " • 'scan' — list each agent and the auto-detected pattern.\n"
                " • 'wizard' — write a self-contained HTML page you open "
                "   in a browser. Walks through each agent: pick pattern "
                "   (topic-only / web-browse / memory-save / memory-recall), "
                "   edit display name, triggers, description, response text. "
                "   Live YAML preview. Download each .mcs.yml or the whole "
                "   bundle as JSON.\n"
                " • 'generate' — write the .mcs.yml files directly from a "
                "   config dict (the JSON the wizard exports, or one you "
                "   hand-author).\n\n"
                "Sacred constraints: OOTB Dataverse only (annotations "
                "table via shared_commondataserviceforapps), no Azure "
                "Functions, no custom connectors, no custom tables."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["scan", "wizard", "generate"],
                    },
                    "agents_dir": {
                        "type": "string",
                        "description": "Path to a directory of *_agent.py. "
                                       "Default: rapp_brainstem/agents",
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Where to write the wizard HTML or "
                                       "the YAML files. For 'wizard', a .html "
                                       "file path. For 'generate', a directory.",
                    },
                    "config": {
                        "description": "For 'generate': a list of topic "
                                       "config dicts, or a wizard bundle "
                                       "JSON (with .files or .config). "
                                       "Accepts a JSON string or a dict.",
                    },
                    "open_in_browser": {
                        "type": "boolean",
                        "description": "For 'wizard': try to open the HTML "
                                       "file in the OS default browser. "
                                       "Default: false.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def run(self, action="wizard", **kwargs):
        try:
            if action == "scan":
                return json.dumps(self._scan(kwargs), indent=2)
            if action == "wizard":
                return json.dumps(self._wizard(kwargs), indent=2)
            if action == "generate":
                return json.dumps(self._generate(kwargs), indent=2)
            return json.dumps({"status": "error",
                               "message": f"Unknown action: {action}"})
        except Exception as e:
            return json.dumps({"status": "error", "action": action,
                               "exception": type(e).__name__,
                               "message": str(e)})

    # — scan ——————————————————————————————————————————————————

    def _scan(self, k):
        agents_dir = k.get("agents_dir") or self._default_agents_dir()
        return _Scanner().scan(agents_dir)

    def _default_agents_dir(self):
        here = Path(__file__).resolve().parent
        for cand in (here, *here.parents):
            d = cand / "rapp_brainstem" / "agents"
            if d.is_dir():
                return str(d)
        return str(here / "rapp_brainstem" / "agents")

    # — wizard ——————————————————————————————————————————————————

    def _wizard(self, k):
        agents_dir = k.get("agents_dir") or self._default_agents_dir()
        scan = _Scanner().scan(agents_dir)
        if scan.get("status") != "ok":
            return scan
        topics_dir_hint = k.get("topics_dir_hint", "RAPP to MCS Agent Template/topics")
        output_path = k.get("output_path")
        if not output_path:
            output_path = str(Path(self._default_agents_dir()).parent.parent /
                              "build" / "topic_wizard.html")
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        html = (_WIZARD_HTML_TEMPLATE
                .replace("__SCAN_JSON__", json.dumps(scan))
                .replace("__AGENTS_DIR_JSON__", json.dumps(scan["agents_dir"]))
                .replace("__TOPICS_DIR_JSON__", json.dumps(topics_dir_hint)))
        output_path.write_text(html, encoding="utf-8")

        opened = False
        if k.get("open_in_browser"):
            try:
                import webbrowser
                opened = webbrowser.open(output_path.as_uri())
            except Exception:
                pass

        return {"status": "ok",
                "phase": "wizard",
                "html_path": str(output_path),
                "html_uri": output_path.as_uri(),
                "agents_dir": scan["agents_dir"],
                "agent_count": scan["count"],
                "topics_dir_hint": topics_dir_hint,
                "opened_in_browser": opened,
                "next_step": ("Open html_path in a browser. Walk through "
                              "each agent. Download topic_wizard_bundle.json "
                              "at the end and pass it back via "
                              "perform(action='generate', config=<json>) "
                              "to write the .mcs.yml files to disk.")}

    # — generate ——————————————————————————————————————————————

    def _generate(self, k):
        config = k.get("config")
        if isinstance(config, str):
            config = json.loads(config)
        if not config:
            return {"status": "error",
                    "message": "config is required (the wizard's bundle JSON "
                               "or a list of topic config dicts)."}

        # Two acceptable shapes:
        #   1) Wizard bundle: {"files": {"X.mcs.yml": "<yaml>"}, ...}
        #   2) Raw config:    {"config": [...]} or just [...]
        # In case (1) we already have built YAMLs — write them straight.
        # In case (2) we rebuild deterministically from the config items.
        out_dir = Path(k.get("output_path") or "build/topics")
        out_dir.mkdir(parents=True, exist_ok=True)

        files_written = []
        files_from_bundle = config.get("files") if isinstance(config, dict) else None
        if files_from_bundle:
            for fname, yaml in files_from_bundle.items():
                p = out_dir / fname
                p.write_text(yaml, encoding="utf-8")
                files_written.append({"path": str(p), "bytes": len(yaml.encode())})
        else:
            items = config.get("config") if isinstance(config, dict) else config
            if not isinstance(items, list):
                return {"status": "error",
                        "message": "config must be a list of topic dicts or a wizard bundle."}
            for c in items:
                pattern = c.get("pattern", "topic-only")
                builder = PATTERN_BUILDERS.get(pattern)
                if not builder:
                    return {"status": "error",
                            "message": f"unknown pattern: {pattern!r}",
                            "supported": list(PATTERN_BUILDERS.keys())}
                yaml = self._build_yaml(builder, c)
                fname = c.get("topic_filename") or \
                        (c.get("intent_display_name", "Topic").replace(" ", "") + ".mcs.yml")
                p = out_dir / fname
                p.write_text(yaml, encoding="utf-8")
                files_written.append({"path": str(p), "bytes": len(yaml.encode()),
                                      "pattern": pattern})

        return {"status": "ok",
                "phase": "generate",
                "output_dir": str(out_dir),
                "files_written": files_written,
                "count": len(files_written)}

    def _build_yaml(self, builder, c):
        common = {
            "component_name": c.get("component_name", c.get("intent_display_name", "Topic")),
            "description": c.get("description", ""),
            "intent_display_name": c.get("intent_display_name", "Topic"),
            "trigger_queries": c.get("trigger_queries", []),
        }
        if builder is topic_only_yaml:
            return builder(response_text=c.get("response_text", ""), **common)
        if builder is web_browse_yaml:
            return builder(browse_url=c.get("browse_url", ""),
                           format_hint=c.get("format_hint", "summarize"),
                           **common)
        # memory-save and memory-recall don't need extra fields
        return builder(**common)

logger = logging.getLogger(__name__)

CONNECTOR_MAPPINGS = {
    "salesforce": {
        "connector_id": "shared_salesforce",
        "display_name": "Salesforce",
        "operations": {
            "query": "GetItems",
            "create": "PostItem",
            "update": "PatchItem",
            "get_by_id": "GetItem"
        }
    },
    "cosmos_db": {
        "connector_id": "shared_documentdb",
        "display_name": "Azure Cosmos DB",
        "alternative": "dataverse",  # Can use Dataverse as simpler alternative
        "operations": {
            "query": "QueryDocuments",
            "create": "CreateDocument",
            "update": "ReplaceDocument"
        }
    },
    "sharepoint": {
        "connector_id": "shared_sharepointonline",
        "display_name": "SharePoint",
        "operations": {
            "get_files": "GetFileContent",
            "create_file": "CreateFile",
            "list_items": "GetItems"
        }
    },
    "azure_openai": {
        "connector_id": None,  # Use native Generative AI
        "display_name": "Generative AI (Native)",
        "note": "Handled by Copilot Studio's built-in AI capabilities"
    },
    "outlook": {
        "connector_id": "shared_office365",
        "display_name": "Office 365 Outlook",
        "operations": {
            "send_email": "SendEmail",
            "get_emails": "GetEmails"
        }
    }
}

TOPIC_TEMPLATES = {
    "greeting": {
        "trigger_phrases": ["hello", "hi", "hey", "start", "help"],
        "type": "system"
    },
    "fallback": {
        "trigger_phrases": [],
        "type": "system",
        "use_generative_answers": True
    },
    "action": {
        "type": "custom",
        "requires_flow": True
    }
}

class _SolutionEngine(_EngineBase):
    """
    Transpiles RAPP Python agents to native Copilot Studio solutions.
    
    Generates:
    - Solution manifest (for import into Copilot Studio)
    - Agent configuration with instructions
    - Topics for each action
    - Power Automate flows for complex operations
    - Connector configurations for external systems
    
    Capabilities:
    - transpile: Convert RAPP agent to Copilot Studio format
    - analyze: Analyze agent and recommend mapping strategy
    - preview: Preview what would be generated
    - validate: Check if agent can be fully transpiled
    - list_connectors: Show available connector mappings
    """
    
    def __init__(self):
        self.name = "CopilotStudioTranspiler"
        self.metadata = {
            "name": self.name,
            "description": "Converts RAPP Python agents to fully native Copilot Studio solutions without Function App dependency.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["transpile", "analyze", "preview", "validate", "list_connectors", "batch_transpile", "package", "deploy", "deploy_status", "configure_deployment"],
                        "description": "Transpilation action to perform"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name of the RAPP agent to transpile (e.g., 'FabrikamCaseTriageOrchestrator')"
                    },
                    "agent_file": {
                        "type": "string",
                        "description": "Path to the agent Python file (optional, will search if not provided)"
                    },
                    "pattern": {
                        "type": "string",
                        "description": "Pattern to match agent names for batch_transpile (e.g., 'contoso')"
                    },
                    "agent_list": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of agent names for batch_transpile"
                    },
                    "output_format": {
                        "type": "string",
                        "enum": ["solution", "yaml", "json"],
                        "default": "solution",
                        "description": "Output format - 'solution' for importable package"
                    },
                    "include_flows": {
                        "type": "boolean",
                        "default": True,
                        "description": "Generate Power Automate flows for complex actions"
                    },
                    "dataverse_alternative": {
                        "type": "boolean",
                        "default": True,
                        "description": "Use Dataverse instead of Cosmos DB where possible"
                    },
                    "environment_url": {
                        "type": "string",
                        "description": "Dataverse environment URL for deployment (e.g., https://org.crm.dynamics.com)"
                    },
                    "tenant_id": {
                        "type": "string",
                        "description": "Azure AD tenant ID for deployment authentication"
                    },
                    "client_id": {
                        "type": "string",
                        "description": "Azure AD app registration client ID"
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.output_path = os.path.join(self.base_path, "transpiled", "copilot_studio_native")
    
    def run(self, **kwargs) -> str:
        """Execute transpilation action."""
        action = kwargs.get("action", "analyze")
        
        try:
            if action == "transpile":
                return self._transpile(**kwargs)
            elif action == "analyze":
                return self._analyze(**kwargs)
            elif action == "preview":
                return self._preview(**kwargs)
            elif action == "validate":
                return self._validate(**kwargs)
            elif action == "list_connectors":
                return self._list_connectors()
            elif action == "batch_transpile":
                return self._batch_transpile(
                    pattern=kwargs.get("pattern"),
                    agent_list=kwargs.get("agent_list")
                )
            elif action == "package":
                return self._create_solution_package(kwargs.get("agent_name"))
            elif action == "deploy":
                return self._deploy_to_copilot_studio(**kwargs)
            elif action == "deploy_status":
                return self._check_deployment_status(**kwargs)
            elif action == "configure_deployment":
                return self._configure_deployment(**kwargs)
            elif action == "deploy_solution":
                return self._deploy_solution(**kwargs)
            elif action == "list_solutions":
                return self._list_solutions(**kwargs)
            elif action == "create_solution":
                return self._create_solution_definition(**kwargs)
            else:
                return json.dumps({
                    "status": "error",
                    "error": f"Unknown action: {action}"
                })
        except Exception as e:
            logger.error(f"Transpiler error: {e}")
            import traceback
            return json.dumps({
                "status": "error",
                "error": str(e),
                "traceback": traceback.format_exc()
            })
    
    def _transpile(self, **kwargs) -> str:
        """Transpile RAPP agent to Copilot Studio native format."""
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return json.dumps({"status": "error", "error": "agent_name is required"})
        
        # Find and parse the agent
        agent_def = self._parse_agent(agent_name, kwargs.get("agent_file"))
        if not agent_def:
            return json.dumps({"status": "error", "error": f"Could not find agent: {agent_name}"})
        
        # Analyze dependencies
        analysis = self._analyze_dependencies(agent_def)
        
        # Generate Copilot Studio components
        output_format = kwargs.get("output_format", "solution")
        include_flows = kwargs.get("include_flows", True)
        use_dataverse = kwargs.get("dataverse_alternative", True)
        
        solution = self._generate_solution(
            agent_def, 
            analysis, 
            include_flows=include_flows,
            use_dataverse=use_dataverse
        )
        
        # Save outputs
        output_dir = self._save_solution(agent_name, solution, output_format)
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_name,
            "output_directory": output_dir,
            "files_generated": list(solution.keys()),
            "connectors_required": analysis.get("connectors", []),
            "flows_generated": len([f for f in solution.keys() if "flow" in f.lower()]),
            "topics_generated": len([f for f in solution.keys() if "topic" in f.lower()]),
            "deployment_notes": self._get_deployment_notes(analysis)
        }, indent=2)
    
    def _analyze(self, **kwargs) -> str:
        """Analyze agent and recommend transpilation strategy."""
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return json.dumps({"status": "error", "error": "agent_name is required"})
        
        agent_def = self._parse_agent(agent_name, kwargs.get("agent_file"))
        if not agent_def:
            return json.dumps({"status": "error", "error": f"Could not find agent: {agent_name}"})
        
        analysis = self._analyze_dependencies(agent_def)
        
        # Determine transpilation feasibility
        feasibility = self._assess_feasibility(analysis)
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_name,
            "analysis": analysis,
            "feasibility": feasibility,
            "recommendations": self._get_recommendations(analysis, feasibility)
        }, indent=2)
    
    def _preview(self, **kwargs) -> str:
        """Preview what would be generated without saving."""
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return json.dumps({"status": "error", "error": "agent_name is required"})
        
        agent_def = self._parse_agent(agent_name, kwargs.get("agent_file"))
        if not agent_def:
            return json.dumps({"status": "error", "error": f"Could not find agent: {agent_name}"})
        
        analysis = self._analyze_dependencies(agent_def)
        solution = self._generate_solution(agent_def, analysis)
        
        # Return preview without saving
        preview = {}
        for filename, content in solution.items():
            if isinstance(content, dict):
                preview[filename] = content
            else:
                preview[filename] = f"[{len(content)} characters]"
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_name,
            "preview": preview
        }, indent=2)
    
    def _validate(self, **kwargs) -> str:
        """Validate if agent can be fully transpiled."""
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return json.dumps({"status": "error", "error": "agent_name is required"})
        
        agent_def = self._parse_agent(agent_name, kwargs.get("agent_file"))
        if not agent_def:
            return json.dumps({"status": "error", "error": f"Could not find agent: {agent_name}"})
        
        analysis = self._analyze_dependencies(agent_def)
        feasibility = self._assess_feasibility(analysis)
        
        issues = []
        warnings = []
        
        # Check for unsupported features
        for dep in analysis.get("unsupported_dependencies", []):
            issues.append(f"Unsupported dependency: {dep}")
        
        # Check for features that need manual config
        for feature in analysis.get("manual_config_required", []):
            warnings.append(f"Manual configuration needed: {feature}")
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_name,
            "can_transpile": feasibility["can_transpile"],
            "transpile_completeness": feasibility["completeness_percent"],
            "issues": issues,
            "warnings": warnings
        }, indent=2)
    
    def _list_connectors(self) -> str:
        """List available connector mappings."""
        connectors = []
        for key, config in CONNECTOR_MAPPINGS.items():
            connectors.append({
                "rapp_dependency": key,
                "copilot_studio_connector": config["display_name"],
                "connector_id": config.get("connector_id"),
                "alternative": config.get("alternative"),
                "note": config.get("note")
            })
        
        return json.dumps({
            "status": "success",
            "connectors": connectors
        }, indent=2)
    
    # =========================================================================
    # PARSING METHODS
    # =========================================================================
    
    def _parse_agent(self, agent_name: str, agent_file: str = None) -> Optional[Dict]:
        """
        Parse a RAPP agent into a definition dictionary.
        
        Supports both:
        - Python agent files (.py) in agents/ directory
        - JSON agent definitions (.json) in demos/ directory
        """
        # Find the agent file (JSON or Python)
        if agent_file and os.path.exists(agent_file):
            file_path = agent_file
        else:
            file_path = self._find_agent_file(agent_name)
        
        if not file_path:
            logger.error(f"Could not find agent file for: {agent_name}")
            return None
        
        try:
            # Determine file type and parse accordingly
            if file_path.endswith('.json'):
                return self._parse_json_agent(agent_name, file_path)
            else:
                return self._parse_python_agent(agent_name, file_path)
            
        except Exception as e:
            logger.error(f"Error parsing agent file: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _parse_json_agent(self, agent_name: str, file_path: str) -> Optional[Dict]:
        """Parse a RAPP JSON agent definition file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        agent_info = data.get("agent", {})
        metadata = data.get("metadata", {})
        
        # Extract systemPrompt - this is CRITICAL for Copilot Studio
        system_prompt = data.get("systemPrompt", "")
        if not system_prompt:
            # Try to build from description and other fields
            system_prompt = self._build_system_prompt_from_json(data)
        
        # Extract actions from metadata or actions array
        actions = []
        if "actions" in data:
            for action in data["actions"]:
                actions.append({
                    "name": action.get("name", ""),
                    "description": action.get("description", ""),
                    "parameters": action.get("parameters", []),
                    "needs_flow": True  # JSON-defined actions typically need flows
                })
        elif "parameters" in metadata and "properties" in metadata["parameters"]:
            action_prop = metadata["parameters"]["properties"].get("action", {})
            if "enum" in action_prop:
                for action_name in action_prop["enum"]:
                    actions.append({
                        "name": action_name,
                        "description": self._action_to_description(action_name),
                        "needs_flow": True
                    })
        
        # Build agent definition
        agent_def = {
            "name": agent_name,
            "file_path": file_path,
            "file_type": "json",
            "class_name": metadata.get("name", agent_info.get("name", agent_name)),
            "description": agent_info.get("description", metadata.get("description", "")),
            "system_prompt": system_prompt,
            "actions": actions,
            "imports": [],
            "external_calls": self._detect_external_calls_from_json(data),
            "sub_agents": [],
            "metadata": metadata,
            "raw_json": data  # Keep the full JSON for reference
        }
        
        return agent_def
    
    def _build_system_prompt_from_json(self, data: Dict) -> str:
        """Build a system prompt from JSON agent data if systemPrompt is missing."""
        agent_info = data.get("agent", {})
        metadata = data.get("metadata", {})
        
        parts = []
        
        # Start with the description
        desc = agent_info.get("description", metadata.get("description", ""))
        if desc:
            parts.append(f"You are {agent_info.get('name', 'an AI agent')}. {desc}")
        
        # Add scope information if present
        scope = data.get("scope", {})
        if scope:
            parts.append("\n**SCOPE:**")
            for key, value in scope.items():
                if isinstance(value, dict) and "description" in value:
                    parts.append(f"- {key.replace('_', ' ').title()}: {value['description']}")
        
        # Add signal priorities if present
        signals = data.get("signal_priorities", [])
        if signals:
            parts.append("\n**PRIORITY SIGNALS:**")
            for sig in signals[:5]:  # Limit to top 5
                parts.append(f"- Priority {sig.get('priority', '?')}: {sig.get('signal', '')}")
        
        # Add confidence calibration if present
        conf = data.get("confidence_calibration", {})
        if conf:
            parts.append("\n**CONFIDENCE LEVELS:**")
            for level, info in conf.items():
                if isinstance(info, dict) and "criteria" in info:
                    parts.append(f"- {level.upper()}: {info['criteria']}")
        
        return "\n".join(parts) if parts else "You are a helpful AI assistant."
    
    def _detect_external_calls_from_json(self, data: Dict) -> List[str]:
        """Detect external service calls from JSON agent data."""
        external_calls = []
        json_str = json.dumps(data).lower()
        
        if "salesforce" in json_str or "sobject" in json_str:
            external_calls.append("salesforce")
        if "cosmos" in json_str or "documentdb" in json_str:
            external_calls.append("cosmos_db")
        if "openai" in json_str or "gpt" in json_str:
            external_calls.append("azure_openai")
        if "sharepoint" in json_str or "onedrive" in json_str:
            external_calls.append("sharepoint")
        if "outlook" in json_str or "email" in json_str:
            external_calls.append("outlook")
        
        return external_calls
    
    def _parse_python_agent(self, agent_name: str, file_path: str) -> Optional[Dict]:
        """Parse a RAPP Python agent file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        # Parse the AST
        tree = ast.parse(source_code)
        
        # Extract agent definition
        agent_def = {
            "name": agent_name,
            "file_path": file_path,
            "file_type": "python",
            "source_code": source_code,
            "class_name": None,
            "description": "",
            "system_prompt": "",
            "actions": [],
            "imports": [],
            "external_calls": [],
            "sub_agents": []
        }
        
        # Extract imports
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    agent_def["imports"].append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ""
                for alias in node.names:
                    agent_def["imports"].append(f"{module}.{alias.name}")
        
        # Find the main agent class
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                if "Agent" in node.name:
                    agent_def["class_name"] = node.name
                    agent_def["description"] = ast.get_docstring(node) or ""
                    
                    # Extract metadata from __init__
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef) and item.name == "__init__":
                            agent_def["metadata"] = self._extract_metadata(item)
                        
                        # Extract actions from perform method
                        if isinstance(item, ast.FunctionDef) and item.name == "perform":
                            agent_def["actions"] = self._extract_actions(item)
                    
                    # If AST extraction found no actions, try source-based extraction
                    if not agent_def["actions"]:
                        agent_def["actions"] = self._extract_actions_from_source(source_code)
        
        # Try to extract system_prompt from source
        agent_def["system_prompt"] = self._extract_system_prompt_from_source(source_code)
        
        # Detect external dependencies
        agent_def["external_calls"] = self._detect_external_calls(source_code)
        
        # Detect sub-agents (for orchestrators)
        agent_def["sub_agents"] = self._detect_sub_agents(source_code)
        
        return agent_def
    
    def _extract_system_prompt_from_source(self, source_code: str) -> str:
        """Extract system prompt from Python source code."""
        # Try multiple patterns
        patterns = [
            r'system_prompt\s*=\s*["\'\"](.+?)["\'\"]',
            r'systemPrompt\s*=\s*["\'\"](.+?)["\'\"]',
            r'SYSTEM_PROMPT\s*=\s*["\'\"](.+?)["\'\"]',
            r'instructions\s*=\s*["\'\"](.+?)["\'\"]',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, source_code, re.DOTALL)
            if match:
                return match.group(1).strip()
        
        # Try to find multi-line string assignments
        multiline_patterns = [
            r'system_prompt\s*=\s*"""(.+?)"""',
            r"system_prompt\s*=\s*'''(.+?)'''",
        ]
        
        for pattern in multiline_patterns:
            match = re.search(pattern, source_code, re.DOTALL)
            if match:
                return match.group(1).strip()
        
        return ""
    
    def _find_agent_file(self, agent_name: str) -> Optional[str]:
        """
        Find the Python or JSON file for an agent.
        
        PRIORITY: JSON files are preferred because they contain the full
        systemPrompt and structured agent configuration. Python files are
        used as fallback.
        """
        # Convert agent name to possible file names
        snake_name = self._to_snake_case(agent_name)
        possible_json_names = [
            f"{snake_name}.json",
            f"{snake_name}_agent.json",
            f"{agent_name}.json",
            f"{agent_name.lower()}.json"
        ]
        possible_py_names = [
            f"{snake_name}.py",
            f"{snake_name}_agent.py",
            f"{agent_name}.py",
            f"{agent_name.lower()}.py",
        ]
        
        # FIRST: Search in demos directory for JSON files (preferred - has systemPrompt)
        demos_dir = os.path.join(self.base_path, "demos")
        if os.path.exists(demos_dir):
            for filename in os.listdir(demos_dir):
                if filename.endswith('.json'):
                    if filename in possible_json_names or agent_name.lower() in filename.lower().replace('.json', ''):
                        json_path = os.path.join(demos_dir, filename)
                        logger.info(f"Found JSON agent file: {json_path}")
                        return json_path
        
        # SECOND: Search in agents directory for Python files (fallback)
        agents_dir = os.path.join(self.base_path, "agents")
        for root, dirs, files in os.walk(agents_dir):
            for filename in files:
                if filename.endswith('.py'):
                    if filename in possible_py_names or agent_name.lower() in filename.lower().replace('.py', ''):
                        py_path = os.path.join(root, filename)
                        logger.info(f"Found Python agent file: {py_path}")
                        return py_path
        
        return None
    
    def _extract_metadata(self, init_node: ast.FunctionDef) -> Dict:
        """Extract metadata from __init__ method."""
        metadata = {}
        for node in ast.walk(init_node):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Attribute) and target.attr == "metadata":
                        # Try to extract the dict
                        if isinstance(node.value, ast.Dict):
                            metadata = self._ast_dict_to_python(node.value)
        return metadata
    
    def _extract_actions_from_source(self, source_code: str) -> List[Dict]:
        """Extract actions from source code using regex patterns."""
        actions = []
        
        # Pattern 1: Look for action enum in metadata
        # "enum": ["action1", "action2", ...]
        enum_pattern = r'"enum"\s*:\s*\[([\s\S]*?)\]'
        enum_match = re.search(enum_pattern, source_code)
        if enum_match:
            enum_content = enum_match.group(1)
            # Extract quoted strings
            action_pattern = r'"([^"]+)"'
            action_matches = re.findall(action_pattern, enum_content)
            for action_name in action_matches:
                if action_name not in ['string', 'object', 'array', 'boolean', 'integer']:
                    actions.append({
                        "name": action_name,
                        "description": self._action_to_description(action_name)
                    })
        
        # Pattern 2: Look for if/elif action == "xyz" patterns
        action_compare_pattern = r'action\s*==\s*["\']([^"\']+)["\']'
        compare_matches = re.findall(action_compare_pattern, source_code)
        existing_names = {a["name"] for a in actions}
        for action_name in compare_matches:
            if action_name not in existing_names:
                actions.append({
                    "name": action_name,
                    "description": self._action_to_description(action_name)
                })
                existing_names.add(action_name)
        
        return actions
    
    def _action_to_description(self, action_name: str) -> str:
        """Convert action name to human-readable description."""
        # Replace underscores with spaces and title case
        desc = action_name.replace("_", " ").title()
        return desc
    
    def _extract_actions(self, perform_node: ast.FunctionDef) -> List[Dict]:
        """Extract actions from perform method."""
        actions = []
        
        # Look for if/elif chains checking action
        for node in ast.walk(perform_node):
            if isinstance(node, ast.Compare):
                # Check if comparing action variable
                if isinstance(node.left, ast.Name) and node.left.id == "action":
                    for comparator in node.comparators:
                        if isinstance(comparator, ast.Constant):
                            actions.append({
                                "name": comparator.value,
                                "description": f"Action: {comparator.value}"
                            })
        
        return actions
    
    def _detect_external_calls(self, source_code: str) -> List[str]:
        """Detect external service calls in source code."""
        external_calls = []
        
        # Salesforce patterns
        if re.search(r'salesforce|sf_client|simple_salesforce|sobjects', source_code, re.I):
            external_calls.append("salesforce")
        
        # Cosmos DB patterns
        if re.search(r'cosmos|CosmosClient|documentdb', source_code, re.I):
            external_calls.append("cosmos_db")
        
        # Azure OpenAI patterns
        if re.search(r'openai|AzureOpenAI|ChatCompletion|gpt-4', source_code, re.I):
            external_calls.append("azure_openai")
        
        # SharePoint patterns
        if re.search(r'sharepoint|graph.*sites|OneDrive', source_code, re.I):
            external_calls.append("sharepoint")
        
        # Email/Outlook patterns
        if re.search(r'outlook|send.*email|smtp', source_code, re.I):
            external_calls.append("outlook")
        
        return external_calls
    
    def _detect_sub_agents(self, source_code: str) -> List[str]:
        """Detect sub-agents used by orchestrators."""
        sub_agents = []
        
        # Find agent imports
        pattern = r'from agents\.(\w+) import (\w+Agent)'
        matches = re.findall(pattern, source_code)
        for module, class_name in matches:
            sub_agents.append({
                "module": module,
                "class_name": class_name
            })
        
        return sub_agents
    
    def _ast_dict_to_python(self, node: ast.Dict) -> Dict:
        """Convert AST Dict to Python dict (simplified)."""
        result = {}
        for key, value in zip(node.keys, node.values):
            if isinstance(key, ast.Constant):
                key_str = key.value
                if isinstance(value, ast.Constant):
                    result[key_str] = value.value
                elif isinstance(value, ast.Dict):
                    result[key_str] = self._ast_dict_to_python(value)
                else:
                    result[key_str] = str(ast.dump(value))
        return result
    
    # =========================================================================
    # ANALYSIS METHODS
    # =========================================================================
    
    def _analyze_dependencies(self, agent_def: Dict) -> Dict:
        """Analyze agent dependencies and map to Copilot Studio capabilities."""
        analysis = {
            "agent_type": "simple",
            "connectors": [],
            "native_capabilities": [],
            "flows_needed": [],
            "unsupported_dependencies": [],
            "manual_config_required": []
        }
        
        # Determine agent type
        if agent_def.get("sub_agents"):
            analysis["agent_type"] = "orchestrator"
        elif "analyzer" in agent_def.get("name", "").lower():
            analysis["agent_type"] = "analyzer"
        elif "generator" in agent_def.get("name", "").lower():
            analysis["agent_type"] = "generator"
        
        # Map external calls to connectors
        for call in agent_def.get("external_calls", []):
            mapping = CONNECTOR_MAPPINGS.get(call, {})
            
            if mapping.get("connector_id"):
                analysis["connectors"].append({
                    "type": call,
                    "connector_id": mapping["connector_id"],
                    "display_name": mapping["display_name"]
                })
            elif call == "azure_openai":
                analysis["native_capabilities"].append("generative_ai")
            else:
                analysis["unsupported_dependencies"].append(call)
        
        # Determine which actions need flows
        for action in agent_def.get("actions", []):
            action_name = action.get("name", "")
            
            # Simple queries can be topics, complex operations need flows
            if any(x in action_name.lower() for x in ["get", "list", "query", "status"]):
                action["needs_flow"] = False
            else:
                action["needs_flow"] = True
                analysis["flows_needed"].append(action_name)
        
        # Check for manual config requirements
        if agent_def.get("sub_agents"):
            analysis["manual_config_required"].append(
                "Sub-agent coordination - may need multiple topics or a master flow"
            )
        
        return analysis
    
    def _assess_feasibility(self, analysis: Dict) -> Dict:
        """Assess feasibility of transpilation."""
        issues = len(analysis.get("unsupported_dependencies", []))
        total_features = (
            len(analysis.get("connectors", [])) +
            len(analysis.get("native_capabilities", [])) +
            len(analysis.get("flows_needed", [])) +
            issues
        )
        
        if total_features == 0:
            total_features = 1
        
        completeness = ((total_features - issues) / total_features) * 100
        
        return {
            "can_transpile": issues == 0,
            "completeness_percent": round(completeness, 1),
            "blocking_issues": analysis.get("unsupported_dependencies", []),
            "agent_type": analysis.get("agent_type", "simple")
        }
    
    def _get_recommendations(self, analysis: Dict, feasibility: Dict) -> List[str]:
        """Get recommendations for transpilation."""
        recommendations = []
        
        if feasibility["completeness_percent"] == 100:
            recommendations.append("✅ Agent can be fully transpiled to native Copilot Studio")
        elif feasibility["completeness_percent"] >= 80:
            recommendations.append("⚠️ Agent can be mostly transpiled with some manual configuration")
        else:
            recommendations.append("❌ Agent requires significant manual work or hybrid approach")
        
        if "generative_ai" in analysis.get("native_capabilities", []):
            recommendations.append("💡 Azure OpenAI calls will use Copilot Studio's native Generative AI")
        
        if analysis.get("connectors"):
            connectors = [c["display_name"] for c in analysis["connectors"]]
            recommendations.append(f"🔌 Required connectors: {', '.join(connectors)}")
        
        if analysis.get("flows_needed"):
            recommendations.append(f"⚡ {len(analysis['flows_needed'])} Power Automate flows will be generated")
        
        if analysis.get("agent_type") == "orchestrator":
            recommendations.append("🎭 Orchestrator pattern - consider using topic routing or a master flow")
        
        return recommendations
    
    # =========================================================================
    # GENERATION METHODS
    # =========================================================================
    
    def _generate_solution(self, agent_def: Dict, analysis: Dict, 
                          include_flows: bool = True, use_dataverse: bool = True) -> Dict:
        """Generate complete Copilot Studio solution."""
        solution = {}
        
        agent_name = agent_def.get("name", "RAPPAgent")
        description = agent_def.get("description", "")[:500]
        
        # 1. Generate agent manifest
        solution["agent_manifest.json"] = self._generate_agent_manifest(
            agent_name, description, agent_def, analysis
        )
        
        # 2. Generate system instructions
        solution["instructions.md"] = self._generate_instructions(agent_def)
        
        # 3. Generate topics
        topics = self._generate_topics(agent_def, analysis)
        solution.update(topics)
        
        # 4. Generate flows (if needed)
        if include_flows and analysis.get("flows_needed"):
            flows = self._generate_flows(agent_def, analysis, use_dataverse)
            solution.update(flows)
        
        # 5. Generate connector configs
        if analysis.get("connectors"):
            solution["connectors.json"] = self._generate_connector_configs(analysis)
        
        # 6. Generate deployment guide
        solution["DEPLOYMENT_GUIDE.md"] = self._generate_deployment_guide(
            agent_name, analysis
        )
        
        return solution
    
    def _generate_agent_manifest(self, name: str, description: str, 
                                  agent_def: Dict, analysis: Dict) -> Dict:
        """
        Generate Copilot Studio agent manifest.
        
        CRITICAL: This manifest MUST include the systemPrompt/instructions
        for the agent to function properly in Copilot Studio.
        """
        # Get the system prompt - this is CRITICAL for the agent to work!
        system_prompt = agent_def.get("system_prompt", "")
        if not system_prompt:
            # Try to get from raw_json if available (JSON agent files)
            raw_json = agent_def.get("raw_json", {})
            system_prompt = raw_json.get("systemPrompt", "")
        
        if not system_prompt:
            # Fall back to description-based instructions
            system_prompt = f"You are {name}. {description}"
        
        return {
            "schemaVersion": "1.2",
            "name": name,
            "displayName": self._to_title_case(name),
            "description": description,
            "icon": "robot",
            "primaryLanguage": "en-US",
            "isGenerativeActionsEnabled": True,
            "isOrchestrationEnabled": analysis.get("agent_type") == "orchestrator",
            "knowledgeSources": [],
            # CRITICAL: Include the full system prompt for GPT component creation
            "instructions": system_prompt,
            "systemPrompt": system_prompt,  # Alias for compatibility
            "capabilities": {
                "generativeAnswers": "azure_openai" in agent_def.get("external_calls", []),
                "powerAutomateFlows": len(analysis.get("flows_needed", [])) > 0,
                "customConnectors": len(analysis.get("connectors", [])) > 0
            },
            "topics": [f"topic_{a['name']}" for a in agent_def.get("actions", [])],
            "metadata": {
                "source": "RAPP Transpiler",
                "transpiled_at": datetime.now().isoformat(),
                "original_agent": agent_def.get("class_name", name)
            }
        }
    
    def _generate_instructions(self, agent_def: Dict) -> str:
        """
        Generate agent instructions markdown file.
        
        This extracts the system prompt from multiple sources and formats it
        for documentation purposes. The actual GPT component instructions
        are set in the agent manifest.
        """
        description = agent_def.get("description", "")
        
        # Get system prompt from agent_def (already extracted during parsing)
        system_prompt = agent_def.get("system_prompt", "")
        
        # If not found, try raw_json for JSON agents
        if not system_prompt:
            raw_json = agent_def.get("raw_json", {})
            system_prompt = raw_json.get("systemPrompt", "")
        
        # If still not found, try to extract from Python source
        if not system_prompt:
            source = agent_def.get("source_code", "")
            if source:
                match = re.search(r'system_prompt\s*=\s*["\'](.+?)["\']', source, re.S)
                if match:
                    system_prompt = match.group(1)
        
        # Default if nothing found
        if not system_prompt:
            system_prompt = f"You are {agent_def.get('name', 'an AI agent')}. {description}"
        
        instructions = f"""# {agent_def.get('name', 'Agent')} Instructions

## Overview
{description}

## System Prompt
{system_prompt}

## Available Actions
"""
        for action in agent_def.get("actions", []):
            instructions += f"- **{action['name']}**: {action.get('description', 'No description')}\n"
        
        instructions += """
## Guidelines
1. Be helpful and professional
2. Ask for clarification if the request is unclear
3. Confirm actions before executing them
4. Report results clearly and concisely

## Copilot Studio Notes
This agent was transpiled from a RAPP Python/JSON agent. The system prompt above
has been automatically configured as the GPT component instructions in Copilot Studio.
"""
        return instructions
    
    def _generate_topics(self, agent_def: Dict, analysis: Dict) -> Dict:
        """Generate Copilot Studio topics."""
        topics = {}
        
        # Greeting topic
        topics["topic_greeting.yaml"] = {
            "kind": "AdaptiveDialog",
            "id": "topic_greeting",
            "displayName": "Greeting",
            "triggers": [
                {"kind": "OnRecognizedIntent", "intent": "Greeting"}
            ],
            "actions": [
                {
                    "kind": "SendMessage",
                    "message": f"Hello! I'm the {agent_def.get('name', 'Agent')}. {agent_def.get('description', '')[:200]} How can I help you today?"
                }
            ]
        }
        
        # Generate topic for each action
        for action in agent_def.get("actions", []):
            action_name = action.get("name", "unknown")
            topic_id = f"topic_{action_name}"
            
            # Build trigger phrases
            trigger_phrases = [
                action_name.replace("_", " "),
                f"run {action_name.replace('_', ' ')}",
                f"execute {action_name.replace('_', ' ')}"
            ]
            
            # Build topic actions
            topic_actions = []
            
            if action.get("needs_flow", True):
                # Call Power Automate flow
                topic_actions.append({
                    "kind": "InvokeFlowAction",
                    "flowId": f"flow_{action_name}",
                    "inputs": self._get_action_inputs(action),
                    "outputs": {"result": "flowResult"}
                })
                topic_actions.append({
                    "kind": "SendMessage",
                    "message": "${flowResult}"
                })
            else:
                # Simple generative response
                topic_actions.append({
                    "kind": "GenerativeAnswer",
                    "prompt": f"Help the user with: {action_name.replace('_', ' ')}"
                })
            
            topics[f"{topic_id}.yaml"] = {
                "kind": "AdaptiveDialog",
                "id": topic_id,
                "displayName": self._to_title_case(action_name),
                "triggers": [
                    {
                        "kind": "OnRecognizedIntent",
                        "intent": action_name,
                        "triggerQueries": trigger_phrases
                    }
                ],
                "actions": topic_actions
            }
        
        return topics
    
    def _generate_flows(self, agent_def: Dict, analysis: Dict, 
                        use_dataverse: bool = True) -> Dict:
        """Generate Power Automate flows for complex actions."""
        flows = {}
        
        for action_name in analysis.get("flows_needed", []):
            flow_id = f"flow_{action_name}"
            
            # Build flow definition
            flow = {
                "name": flow_id,
                "displayName": f"{self._to_title_case(action_name)} Flow",
                "description": f"Power Automate flow for {action_name}",
                "trigger": {
                    "kind": "PowerVirtualAgents",
                    "inputs": self._get_action_inputs_schema(action_name, agent_def)
                },
                "actions": self._build_flow_actions(action_name, agent_def, analysis, use_dataverse),
                "outputs": {
                    "result": {
                        "type": "string",
                        "description": "Result of the action"
                    }
                }
            }
            
            flows[f"{flow_id}.json"] = flow
        
        return flows
    
    def _build_flow_actions(self, action_name: str, agent_def: Dict, 
                           analysis: Dict, use_dataverse: bool) -> List[Dict]:
        """Build Power Automate actions for a flow."""
        actions = []
        
        # Check what connectors are needed
        connectors = {c["type"]: c for c in analysis.get("connectors", [])}
        
        if "salesforce" in connectors:
            actions.append({
                "kind": "Salesforce_GetRecords",
                "connection": "salesforce_connection",
                "inputs": {
                    "object": "Case",
                    "query": "SELECT Id, Subject, Description FROM Case"
                },
                "outputs": {"records": "sfRecords"}
            })
        
        if "cosmos_db" in connectors and not use_dataverse:
            actions.append({
                "kind": "CosmosDB_QueryDocuments",
                "connection": "cosmosdb_connection",
                "inputs": {
                    "database": "rapp_db",
                    "collection": "agents"
                },
                "outputs": {"documents": "cosmosData"}
            })
        elif use_dataverse:
            actions.append({
                "kind": "Dataverse_ListRows",
                "connection": "dataverse_connection",
                "inputs": {
                    "entityName": "rapp_data"
                },
                "outputs": {"rows": "dataverseRows"}
            })
        
        # Add AI processing if needed
        if "generative_ai" in analysis.get("native_capabilities", []):
            actions.append({
                "kind": "AzureOpenAI_ChatCompletion",
                "connection": "azure_openai_connection",
                "inputs": {
                    "prompt": f"Process the data for {action_name}",
                    "systemMessage": agent_def.get("description", "")
                },
                "outputs": {"response": "aiResponse"}
            })
        
        # Return result
        actions.append({
            "kind": "Response",
            "inputs": {
                "result": "@{variables('aiResponse') ?? 'Action completed successfully'}"
            }
        })
        
        return actions
    
    def _generate_connector_configs(self, analysis: Dict) -> Dict:
        """Generate connector configuration."""
        connectors = {}
        
        for conn in analysis.get("connectors", []):
            connectors[conn["type"]] = {
                "connectorId": conn["connector_id"],
                "displayName": conn["display_name"],
                "connectionRequired": True,
                "authType": "OAuth2" if conn["type"] in ["salesforce", "sharepoint"] else "ApiKey"
            }
        
        return {
            "connectors": connectors,
            "instructions": "Configure each connector in Power Platform admin center before importing the solution."
        }
    
    def _generate_deployment_guide(self, agent_name: str, analysis: Dict) -> str:
        """Generate deployment guide markdown."""
        guide = f"""# Deployment Guide: {agent_name}

## Overview
This guide covers deploying the transpiled Copilot Studio agent.

## Prerequisites
1. Copilot Studio license
2. Power Platform environment
"""
        
        if analysis.get("connectors"):
            guide += "\n### Required Connectors\n"
            for conn in analysis["connectors"]:
                guide += f"- **{conn['display_name']}** ({conn['connector_id']})\n"
        
        guide += """
## Deployment Steps

### 1. Import the Solution
1. Go to [Power Platform Admin Center](https://admin.powerplatform.microsoft.com)
2. Select your environment
3. Go to Solutions > Import
4. Upload the solution package

### 2. Configure Connectors
"""
        
        if analysis.get("connectors"):
            for conn in analysis["connectors"]:
                guide += f"""
#### {conn['display_name']}
1. Go to Connections in Power Platform
2. Create new connection for {conn['display_name']}
3. Authenticate with your credentials
4. Link to the flows in this solution
"""
        
        guide += """
### 3. Configure the Agent
1. Open Copilot Studio
2. Find the imported agent
3. Review and customize instructions
4. Test the agent in the test canvas

### 4. Publish
1. Click "Publish" in Copilot Studio
2. Configure channels (Teams, Web, etc.)
3. Deploy to users

## Testing
Run through each topic to verify:
- Greeting works
- Each action topic triggers correctly
- Flows execute and return results
- Connectors are authenticated

## Troubleshooting
- **Flow not triggering**: Check Power Automate run history
- **Connector errors**: Verify connection credentials
- **Topic not matching**: Review trigger phrases
"""
        
        return guide
    
    def _get_action_inputs(self, action: Dict) -> Dict:
        """Get input parameters for an action."""
        return {"action": action.get("name", "unknown")}
    
    def _get_action_inputs_schema(self, action_name: str, agent_def: Dict) -> Dict:
        """Get input schema for a flow."""
        return {
            "type": "object",
            "properties": {
                "action": {"type": "string"},
                "parameters": {"type": "object"}
            }
        }
    
    # =========================================================================
    # SAVE METHODS
    # =========================================================================
    
    def _save_solution(self, agent_name: str, solution: Dict, output_format: str) -> str:
        """Save the generated solution files."""
        # Create output directory
        snake_name = self._to_snake_case(agent_name)
        output_dir = os.path.join(self.output_path, snake_name)
        os.makedirs(output_dir, exist_ok=True)
        
        # Create subdirectories
        os.makedirs(os.path.join(output_dir, "topics"), exist_ok=True)
        os.makedirs(os.path.join(output_dir, "flows"), exist_ok=True)
        
        for filename, content in solution.items():
            # Determine subdirectory
            if "topic" in filename.lower():
                filepath = os.path.join(output_dir, "topics", filename)
            elif "flow" in filename.lower():
                filepath = os.path.join(output_dir, "flows", filename)
            else:
                filepath = os.path.join(output_dir, filename)
            
            # Write content
            with open(filepath, 'w', encoding='utf-8') as f:
                if isinstance(content, dict):
                    if filename.endswith('.yaml'):
                        import yaml
                        yaml.dump(content, f, default_flow_style=False, sort_keys=False)
                    else:
                        json.dump(content, f, indent=2)
                else:
                    f.write(content)
        
        return output_dir
    
    def _get_deployment_notes(self, analysis: Dict) -> List[str]:
        """Get deployment notes based on analysis."""
        notes = []
        
        if analysis.get("connectors"):
            notes.append("Configure connectors before importing solution")
        
        if analysis.get("flows_needed"):
            notes.append("Test flows individually before testing full agent")
        
        if analysis.get("agent_type") == "orchestrator":
            notes.append("Orchestrator agents may need topic routing configuration")
        
        return notes
    
    # =========================================================================
    # UTILITY METHODS
    # =========================================================================
    
    def _to_snake_case(self, name: str) -> str:
        """Convert name to snake_case."""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    def _to_title_case(self, name: str) -> str:
        """Convert name to Title Case."""
        return name.replace("_", " ").title()
    
    # =========================================================================
    # BATCH AND PACKAGING METHODS
    # =========================================================================
    
    def _batch_transpile(self, pattern: str = None, agent_list: List[str] = None) -> str:
        """Batch transpile multiple agents matching a pattern."""
        import glob
        
        agents_to_transpile = []
        
        if agent_list:
            agents_to_transpile = agent_list
        elif pattern:
            # Find agents matching pattern
            agents_dir = os.path.join(self.base_path, "agents")
            for f in os.listdir(agents_dir):
                if f.endswith('.py') and pattern.lower() in f.lower():
                    agents_to_transpile.append(f.replace('.py', ''))
        else:
            return json.dumps({"status": "error", "error": "Must provide pattern or agent_list"})
        
        results = []
        for agent_name in agents_to_transpile:
            try:
                agent_def = self._parse_agent(agent_name)
                if agent_def:
                    analysis = self._analyze_dependencies(agent_def)
                    solution = self._generate_solution(agent_def, analysis)
                    output_dir = self._save_solution(agent_name, solution, "solution")
                    results.append({
                        "agent": agent_name,
                        "status": "success",
                        "output_dir": output_dir,
                        "topics": len([k for k in solution.keys() if k.startswith("topic_")]),
                        "flows": len([k for k in solution.keys() if k.startswith("flow_")])
                    })
                else:
                    results.append({"agent": agent_name, "status": "error", "error": "Could not parse"})
            except Exception as e:
                results.append({"agent": agent_name, "status": "error", "error": str(e)})
        
        # Generate combined summary
        successful = [r for r in results if r["status"] == "success"]
        total_topics = sum(r.get("topics", 0) for r in successful)
        total_flows = sum(r.get("flows", 0) for r in successful)
        
        return json.dumps({
            "status": "success",
            "agents_transpiled": len(successful),
            "agents_failed": len(results) - len(successful),
            "total_topics": total_topics,
            "total_flows": total_flows,
            "results": results
        }, indent=2)
    
    def _create_solution_package(self, agent_name: str) -> str:
        """Create a downloadable ZIP package for the solution."""
        import zipfile
        from datetime import datetime
        
        snake_name = self._to_snake_case(agent_name)
        source_dir = os.path.join(self.output_path, snake_name)
        
        if not os.path.exists(source_dir):
            return json.dumps({
                "status": "error",
                "error": f"Solution not found: {source_dir}. Run transpile first."
            })
        
        # Create ZIP file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        zip_filename = f"{snake_name}_copilot_studio_{timestamp}.zip"
        zip_path = os.path.join(self.output_path, zip_filename)
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(source_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_dir)
                    zipf.write(file_path, arcname)
        
        return json.dumps({
            "status": "success",
            "package_path": zip_path,
            "package_name": zip_filename,
            "agent_name": agent_name
        }, indent=2)
    # =========================================================================
    # DEPLOYMENT METHODS - Deploy to Copilot Studio via Dataverse API
    # =========================================================================
    
    def _get_deployment_config_file(self) -> str:
        """Get path to deployment configuration file."""
        return os.path.join(self.base_path, "copilot_studio_deployment_config.json")
    
    def _load_deployment_config(self) -> Dict:
        """Load deployment configuration."""
        config_file = self._get_deployment_config_file()
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_deployment_config(self, config: Dict) -> None:
        """Save deployment configuration."""
        config_file = self._get_deployment_config_file()
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
    
    def _configure_deployment(self, **kwargs) -> str:
        """
        Configure deployment settings for Copilot Studio.
        
        Sets up the environment URL, tenant ID, and client ID for API access.
        """
        config = self._load_deployment_config()
        
        # Update with provided values
        if kwargs.get("environment_url"):
            config["environment_url"] = kwargs["environment_url"]
        if kwargs.get("tenant_id"):
            config["tenant_id"] = kwargs["tenant_id"]
        if kwargs.get("client_id"):
            config["client_id"] = kwargs["client_id"]
        
        # Check if any config provided
        if not any([kwargs.get("environment_url"), kwargs.get("tenant_id"), kwargs.get("client_id")]):
            # Return current config and instructions
            return json.dumps({
                "status": "info",
                "current_config": config,
                "instructions": {
                    "setup_steps": [
                        "1. Create an Azure AD app registration in Azure Portal",
                        "2. Add Dataverse/Dynamics CRM API permissions (user_impersonation)",
                        "3. Create a client secret (or use interactive auth)",
                        "4. Get your Dataverse environment URL from Power Platform admin center",
                        "5. Run configure_deployment with environment_url, tenant_id, client_id"
                    ],
                    "example": {
                        "action": "configure_deployment",
                        "environment_url": "https://yourorg.crm.dynamics.com",
                        "tenant_id": "your-tenant-guid",
                        "client_id": "your-app-client-id"
                    },
                    "environment_variables": {
                        "DATAVERSE_ENVIRONMENT_URL": "Alternative to environment_url parameter",
                        "AZURE_TENANT_ID": "Alternative to tenant_id parameter",
                        "COPILOT_STUDIO_CLIENT_ID": "Alternative to client_id parameter",
                        "COPILOT_STUDIO_CLIENT_SECRET": "For service principal auth (optional)"
                    }
                }
            }, indent=2)
        
        self._save_deployment_config(config)
        
        return json.dumps({
            "status": "success",
            "message": "Deployment configuration saved",
            "config": config,
            "next_steps": [
                "Run deploy action with agent_name to deploy a transpiled agent",
                "Example: action='deploy', agent_name='contoso_drains_ci_agent'"
            ]
        }, indent=2)
    
    def _deploy_to_copilot_studio(self, **kwargs) -> str:
        """
        Deploy a transpiled agent to Copilot Studio via Dataverse API.
        
        This creates a new agent in Copilot Studio with all topics and configurations.
        
        Prerequisites:
        - Agent must be transpiled first (action='transpile')
        - Deployment must be configured (action='configure_deployment')
        - User must have Copilot Studio access in the target environment
        """
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return json.dumps({"status": "error", "error": "agent_name is required"})
        
        # Check for transpiled output
        snake_name = self._to_snake_case(agent_name)
        agent_dir = os.path.join(self.output_path, snake_name)
        
        if not os.path.exists(agent_dir):
            return json.dumps({
                "status": "error",
                "error": f"Transpiled agent not found at {agent_dir}",
                "suggestion": f"Run transpile first: action='transpile', agent_name='{agent_name}'"
            })
        
        # Load agent manifest
        manifest_path = os.path.join(agent_dir, "agent_manifest.json")
        if not os.path.exists(manifest_path):
            return json.dumps({
                "status": "error",
                "error": f"Agent manifest not found: {manifest_path}"
            })
        
        with open(manifest_path, 'r') as f:
            manifest = json.load(f)
        
        # Load topics
        topics = []
        topics_dir = os.path.join(agent_dir, "topics")
        if os.path.exists(topics_dir):
            for topic_file in os.listdir(topics_dir):
                if topic_file.endswith('.yaml'):
                    import yaml
                    with open(os.path.join(topics_dir, topic_file), 'r') as f:
                        topics.append(yaml.safe_load(f))
                elif topic_file.endswith('.json'):
                    with open(os.path.join(topics_dir, topic_file), 'r') as f:
                        topics.append(json.load(f))
        
        # Get deployment config
        config = self._load_deployment_config()
        
        # Override with kwargs
        environment_url = kwargs.get("environment_url") or config.get("environment_url") or os.environ.get("DATAVERSE_ENVIRONMENT_URL")
        tenant_id = kwargs.get("tenant_id") or config.get("tenant_id") or os.environ.get("AZURE_TENANT_ID")
        client_id = kwargs.get("client_id") or config.get("client_id") or os.environ.get("COPILOT_STUDIO_CLIENT_ID")
        
        if not environment_url:
            return json.dumps({
                "status": "error",
                "error": "environment_url is required",
                "suggestion": "Run configure_deployment first or set DATAVERSE_ENVIRONMENT_URL"
            })
        
        try:
            # Import and use CopilotStudioClient
            from utils.copilot_studio_api import CopilotStudioClient, CopilotStudioAPIError
            
            client = CopilotStudioClient(
                environment_url=environment_url,
                tenant_id=tenant_id,
                client_id=client_id,
                use_interactive_auth=True  # Will prompt for login if no secret
            )
            
            # Authenticate
            client.authenticate()
            
            # Deploy using the client's deploy method
            result = client.deploy_transpiled_agent(
                agent_manifest=manifest,
                topics=topics,
                flows=[]  # Power Automate flows handled separately
            )
            
            # Save deployment result
            deployment_record = {
                "agent_name": agent_name,
                "deployed_at": datetime.now().isoformat(),
                "environment_url": environment_url,
                "bot_id": result.get("bot_id"),
                "topic_ids": result.get("topic_ids", []),
                "status": result.get("status")
            }
            
            deployments_file = os.path.join(agent_dir, "deployment_history.json")
            history = []
            if os.path.exists(deployments_file):
                with open(deployments_file, 'r') as f:
                    history = json.load(f)
            history.append(deployment_record)
            with open(deployments_file, 'w') as f:
                json.dump(history, f, indent=2)
            
            return json.dumps({
                "status": "success",
                "message": f"Agent '{agent_name}' deployed to Copilot Studio",
                "deployment": deployment_record,
                "next_steps": [
                    f"Open Copilot Studio: {environment_url.replace('.crm.dynamics.com', '.powerva.microsoft.com')}",
                    f"Find your agent by name: {manifest.get('displayName', agent_name)}",
                    "Test the agent using the Test pane",
                    "Publish the agent when ready"
                ]
            }, indent=2)
            
        except ImportError as e:
            return json.dumps({
                "status": "error",
                "error": "CopilotStudioClient not available",
                "details": str(e),
                "suggestion": "Ensure utils/copilot_studio_api.py exists and dependencies are installed (requests, azure-identity or msal)"
            })
        except Exception as e:
            import traceback
            return json.dumps({
                "status": "error",
                "error": str(e),
                "traceback": traceback.format_exc(),
                "suggestion": "Check deployment configuration and ensure you have access to the Copilot Studio environment"
            })
    
    def _check_deployment_status(self, **kwargs) -> str:
        """
        Check the deployment status and history for an agent.
        """
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            # List all deployments
            all_deployments = []
            if os.path.exists(self.output_path):
                for agent_dir in os.listdir(self.output_path):
                    history_file = os.path.join(self.output_path, agent_dir, "deployment_history.json")
                    if os.path.exists(history_file):
                        with open(history_file, 'r') as f:
                            history = json.load(f)
                            if history:
                                all_deployments.append({
                                    "agent": agent_dir,
                                    "last_deployment": history[-1],
                                    "total_deployments": len(history)
                                })
            
            return json.dumps({
                "status": "success",
                "deployments": all_deployments,
                "total_agents_deployed": len(all_deployments)
            }, indent=2)
        
        # Get specific agent deployment history
        snake_name = self._to_snake_case(agent_name)
        history_file = os.path.join(self.output_path, snake_name, "deployment_history.json")
        
        if not os.path.exists(history_file):
            return json.dumps({
                "status": "info",
                "agent_name": agent_name,
                "message": "No deployments found for this agent",
                "suggestion": f"Run deploy action: action='deploy', agent_name='{agent_name}'"
            })
        
        with open(history_file, 'r') as f:
            history = json.load(f)
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_name,
            "deployment_history": history,
            "last_deployment": history[-1] if history else None,
            "total_deployments": len(history)
        }, indent=2)
    
    # =========================================================================
    # SOLUTION-BASED DEPLOYMENT - Deploy multiple agents as a unified solution
    # =========================================================================
    
    def _get_solutions_file(self) -> str:
        """Get path to solutions definition file."""
        return os.path.join(self.base_path, "copilot_studio_solutions.json")
    
    def _load_solutions(self) -> Dict:
        """Load solution definitions."""
        solutions_file = self._get_solutions_file()
        if os.path.exists(solutions_file):
            with open(solutions_file, 'r') as f:
                return json.load(f)
        return {"solutions": {}}
    
    def _save_solutions(self, data: Dict) -> None:
        """Save solution definitions."""
        solutions_file = self._get_solutions_file()
        with open(solutions_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _create_solution_definition(self, **kwargs) -> str:
        """
        Create or update a solution definition that groups multiple agents.
        
        A solution is a logical grouping of agents that work together.
        This is similar to Power Platform solutions that contain multiple components.
        """
        solution_name = kwargs.get("solution_name")
        if not solution_name:
            return json.dumps({
                "status": "error",
                "error": "solution_name is required"
            })
        
        data = self._load_solutions()
        
        # Get existing or create new solution
        solution = data["solutions"].get(solution_name, {
            "name": solution_name,
            "display_name": kwargs.get("display_name", solution_name.replace("_", " ").title()),
            "description": kwargs.get("description", ""),
            "publisher": kwargs.get("publisher", "RAPP"),
            "version": kwargs.get("version", "1.0.0"),
            "agents": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        })
        
        # Update properties if provided
        if kwargs.get("display_name"):
            solution["display_name"] = kwargs["display_name"]
        if kwargs.get("description"):
            solution["description"] = kwargs["description"]
        if kwargs.get("publisher"):
            solution["publisher"] = kwargs["publisher"]
        if kwargs.get("version"):
            solution["version"] = kwargs["version"]
        
        # Add agents
        agents_to_add = kwargs.get("agents", [])
        if isinstance(agents_to_add, str):
            agents_to_add = [agents_to_add]
        
        for agent in agents_to_add:
            agent_snake = self._to_snake_case(agent)
            if agent_snake not in solution["agents"]:
                # Verify agent exists
                agent_dir = os.path.join(self.output_path, agent_snake)
                if os.path.exists(agent_dir):
                    solution["agents"].append(agent_snake)
                else:
                    logger.warning(f"Agent not found (not transpiled yet?): {agent_snake}")
        
        # Remove agents
        agents_to_remove = kwargs.get("remove_agents", [])
        if isinstance(agents_to_remove, str):
            agents_to_remove = [agents_to_remove]
        
        for agent in agents_to_remove:
            agent_snake = self._to_snake_case(agent)
            if agent_snake in solution["agents"]:
                solution["agents"].remove(agent_snake)
        
        solution["updated_at"] = datetime.now().isoformat()
        data["solutions"][solution_name] = solution
        self._save_solutions(data)
        
        return json.dumps({
            "status": "success",
            "message": f"Solution '{solution_name}' updated",
            "solution": solution,
            "next_steps": [
                f"Add more agents: action='create_solution', solution_name='{solution_name}', agents=['agent_name']",
                f"Deploy solution: action='deploy_solution', solution_name='{solution_name}'",
                f"View all solutions: action='list_solutions'"
            ]
        }, indent=2)
    
    def _list_solutions(self, **kwargs) -> str:
        """List all defined solutions and their agents."""
        data = self._load_solutions()
        
        solution_name = kwargs.get("solution_name")
        if solution_name:
            # Return specific solution details
            solution = data["solutions"].get(solution_name)
            if not solution:
                return json.dumps({
                    "status": "error",
                    "error": f"Solution not found: {solution_name}"
                })
            
            # Enrich with agent details
            agent_details = []
            for agent_name in solution["agents"]:
                agent_dir = os.path.join(self.output_path, agent_name)
                manifest_path = os.path.join(agent_dir, "agent_manifest.json")
                if os.path.exists(manifest_path):
                    with open(manifest_path, 'r') as f:
                        manifest = json.load(f)
                    agent_details.append({
                        "name": agent_name,
                        "display_name": manifest.get("displayName", agent_name),
                        "description": manifest.get("description", "")[:100] + "..."
                    })
                else:
                    agent_details.append({
                        "name": agent_name,
                        "status": "not transpiled"
                    })
            
            return json.dumps({
                "status": "success",
                "solution": solution,
                "agent_details": agent_details
            }, indent=2)
        
        # List all solutions
        solutions_summary = []
        for name, sol in data["solutions"].items():
            solutions_summary.append({
                "name": name,
                "display_name": sol.get("display_name", name),
                "agent_count": len(sol.get("agents", [])),
                "version": sol.get("version", "1.0.0"),
                "updated_at": sol.get("updated_at")
            })
        
        return json.dumps({
            "status": "success",
            "solutions": solutions_summary,
            "total_solutions": len(solutions_summary)
        }, indent=2)
    
    def _deploy_solution(self, **kwargs) -> str:
        """
        Deploy a complete solution with all its agents to Copilot Studio.
        
        This creates all agents in the solution as a cohesive set in Copilot Studio.
        Each agent is created with proper metadata linking it to the solution.
        
        Prerequisites:
        - Solution must be defined (action='create_solution')
        - All agents in the solution must be transpiled
        - Deployment must be configured (action='configure_deployment')
        """
        solution_name = kwargs.get("solution_name")
        if not solution_name:
            # Check for predefined solution patterns
            if kwargs.get("predefined") == "contoso":
                return self._deploy_contoso_solution(**kwargs)
            
            return json.dumps({
                "status": "error",
                "error": "solution_name is required",
                "alternatives": {
                    "predefined_solutions": [
                        "Use predefined='contoso' for Contoso CI solution"
                    ],
                    "create_custom": "Use action='create_solution' first"
                }
            })
        
        data = self._load_solutions()
        solution = data["solutions"].get(solution_name)
        
        if not solution:
            return json.dumps({
                "status": "error",
                "error": f"Solution not found: {solution_name}",
                "suggestion": "Use action='create_solution' to define a solution first"
            })
        
        if not solution.get("agents"):
            return json.dumps({
                "status": "error",
                "error": f"Solution '{solution_name}' has no agents",
                "suggestion": "Add agents: action='create_solution', solution_name='...', agents=[...]"
            })
        
        # Get deployment config
        config = self._load_deployment_config()
        environment_url = kwargs.get("environment_url") or config.get("environment_url")
        tenant_id = kwargs.get("tenant_id") or config.get("tenant_id")
        client_id = kwargs.get("client_id") or config.get("client_id")
        
        if not environment_url:
            return json.dumps({
                "status": "error",
                "error": "Deployment not configured",
                "suggestion": "Run action='configure_deployment' first"
            })
        
        # Deploy all agents in the solution
        deployment_results = {
            "status": "success",
            "solution_name": solution_name,
            "environment_url": environment_url,
            "deployed_at": datetime.now().isoformat(),
            "agents_deployed": [],
            "agents_failed": [],
            "errors": []
        }
        
        try:
            from utils.copilot_studio_api import CopilotStudioClient, CopilotStudioAPIError
            
            client = CopilotStudioClient(
                environment_url=environment_url,
                tenant_id=tenant_id,
                client_id=client_id,
                use_interactive_auth=True
            )
            
            # Authenticate once for all deployments
            logger.info("Authenticating to Copilot Studio...")
            client.authenticate()
            logger.info("Authentication successful")
            
            # Deploy each agent
            for agent_name in solution["agents"]:
                try:
                    agent_dir = os.path.join(self.output_path, agent_name)
                    manifest_path = os.path.join(agent_dir, "agent_manifest.json")
                    
                    if not os.path.exists(manifest_path):
                        deployment_results["agents_failed"].append({
                            "agent": agent_name,
                            "error": "Not transpiled"
                        })
                        continue
                    
                    with open(manifest_path, 'r') as f:
                        manifest = json.load(f)
                    
                    # Create short display name (max 42 chars for Copilot Studio)
                    # Use abbreviations for solution prefix
                    solution_prefix = kwargs.get("name_prefix", "ZE")  # ZE = Contoso
                    base_name = manifest.get('displayName', agent_name)
                    # Shorten common words
                    base_name = base_name.replace("Competitive Intelligence", "CI")
                    base_name = base_name.replace("Orchestrator", "Orch")
                    base_name = base_name.replace("Synthesizer", "Synth")
                    base_name = base_name.replace("Agent", "")
                    base_name = base_name.replace("Contoso ", "")
                    base_name = base_name.strip()
                    
                    display_name = f"{solution_prefix} {base_name}"[:42]
                    description = f"Part of {solution['display_name']} solution (v{solution['version']}). {manifest.get('description', '')}"
                    
                    # CRITICAL: Get instructions from manifest for GPT component
                    # This is what makes the agent actually work in Copilot Studio!
                    instructions = manifest.get("instructions") or manifest.get("systemPrompt", "")
                    if not instructions:
                        # Try to load from instructions.md file
                        instructions_path = os.path.join(agent_dir, "instructions.md")
                        if os.path.exists(instructions_path):
                            with open(instructions_path, 'r', encoding='utf-8') as f:
                                instructions = f.read()
                    
                    if not instructions:
                        # Fallback to description
                        instructions = f"You are {display_name}. {description}"
                    
                    logger.info(f"Agent instructions length: {len(instructions)} chars")
                    
                    # Load topics
                    topics = []
                    topics_dir = os.path.join(agent_dir, "topics")
                    if os.path.exists(topics_dir):
                        for topic_file in os.listdir(topics_dir):
                            topic_path = os.path.join(topics_dir, topic_file)
                            if topic_file.endswith('.yaml'):
                                import yaml
                                with open(topic_path, 'r') as f:
                                    topics.append(yaml.safe_load(f))
                            elif topic_file.endswith('.json'):
                                with open(topic_path, 'r') as f:
                                    topics.append(json.load(f))
                    
                    # Create the agent WITH instructions (GPT component created automatically!)
                    logger.info(f"Creating agent: {display_name}")
                    bot_id = client.create_agent(
                        name=display_name,
                        description=description[:500],  # Truncate if too long
                        instructions=instructions,  # CRITICAL: Pass instructions for GPT component
                        language=manifest.get("primaryLanguage", "en-us")
                    )
                    
                    # Create topics for the agent
                    topic_ids = []
                    for topic in topics:
                        try:
                            trigger_phrases = []
                            if "triggers" in topic:
                                for trigger in topic.get("triggers", []):
                                    trigger_phrases.extend(trigger.get("triggerQueries", []))
                            
                            topic_id = client.create_topic(
                                bot_id=bot_id,
                                name=topic.get("displayName", topic.get("name", "Unknown")),
                                trigger_phrases=trigger_phrases,
                                description=topic.get("description", "")
                            )
                            topic_ids.append(topic_id)
                        except Exception as topic_error:
                            logger.warning(f"Failed to create topic: {topic_error}")
                    
                    deployment_results["agents_deployed"].append({
                        "agent": agent_name,
                        "bot_id": bot_id,
                        "display_name": display_name,
                        "topics_created": len(topic_ids),
                        "has_instructions": bool(instructions)
                    })
                    logger.info(f"Successfully deployed: {agent_name} ({bot_id}) with GPT instructions")
                    
                except Exception as agent_error:
                    deployment_results["agents_failed"].append({
                        "agent": agent_name,
                        "error": str(agent_error)
                    })
                    deployment_results["errors"].append(f"{agent_name}: {str(agent_error)}")
                    logger.error(f"Failed to deploy {agent_name}: {agent_error}")
            
            # Update solution with deployment info
            if "deployments" not in solution:
                solution["deployments"] = []
            solution["deployments"].append({
                "environment_url": environment_url,
                "deployed_at": deployment_results["deployed_at"],
                "agents_deployed": len(deployment_results["agents_deployed"]),
                "agents_failed": len(deployment_results["agents_failed"])
            })
            data["solutions"][solution_name] = solution
            self._save_solutions(data)
            
            # Set overall status
            if deployment_results["agents_failed"]:
                if deployment_results["agents_deployed"]:
                    deployment_results["status"] = "partial"
                else:
                    deployment_results["status"] = "failed"
            
            # Add next steps
            copilot_studio_url = environment_url.replace('.crm.dynamics.com', '.powervirtualagents.com')
            deployment_results["next_steps"] = [
                f"Open Copilot Studio: {copilot_studio_url}",
                f"Find agents by searching for: [{solution['display_name']}]",
                "Configure connectors and test each agent",
                "Publish agents when ready"
            ]
            
        except ImportError as e:
            deployment_results["status"] = "error"
            deployment_results["errors"].append(f"Missing dependency: {str(e)}")
        except Exception as e:
            deployment_results["status"] = "error"
            deployment_results["errors"].append(str(e))
            import traceback
            deployment_results["traceback"] = traceback.format_exc()
        
        return json.dumps(deployment_results, indent=2)
    
    def _deploy_contoso_solution(self, **kwargs) -> str:
        """
        Deploy the predefined Contoso Competitive Intelligence solution.
        
        This is a convenience method for the complete Contoso CI system:
        - 1 Orchestrator agent (coordinates all BU agents)
        - 5 Business Unit agents (Drains, Drinking Water, Sinks, Commercial Brass, Wilkins)
        - 1 Cross-BU Synthesizer agent (aggregates insights)
        """
        # Define the Contoso solution
        contoso_agents = [
            "contoso_ci_orchestrator_agent",
            "contoso_drains_ci_agent",
            "contoso_drinking_water_ci_agent",
            "contoso_sinks_ci_agent",
            "contoso_commercial_brass_ci_agent",
            "contoso_wilkins_ci_agent",
            "contoso_crossbu_synthesizer_agent"
        ]
        
        # First, create/update the solution definition
        solution_result = json.loads(self._create_solution_definition(
            solution_name="contoso_competitive_intelligence",
            display_name="Contoso Competitive Intelligence",
            description="Multi-agent competitive intelligence system for Contoso with orchestrated BU-specific agents and cross-BU synthesis capabilities.",
            publisher="RAPP",
            version=kwargs.get("version", "1.0.0"),
            agents=contoso_agents
        ))
        
        if solution_result.get("status") != "success":
            return json.dumps(solution_result)
        
        # Check which agents are transpiled
        missing_agents = []
        for agent in contoso_agents:
            agent_dir = os.path.join(self.output_path, agent)
            if not os.path.exists(agent_dir):
                missing_agents.append(agent)
        
        if missing_agents:
            return json.dumps({
                "status": "info",
                "message": "Some agents need to be transpiled first",
                "missing_agents": missing_agents,
                "transpiled_agents": [a for a in contoso_agents if a not in missing_agents],
                "next_steps": [
                    "Run batch_transpile for missing agents:",
                    f"action='batch_transpile', agent_list={missing_agents}",
                    "Then run: action='deploy_solution', predefined='contoso'"
                ]
            }, indent=2)
        
        # Deploy the solution
        return self._deploy_solution(solution_name="contoso_competitive_intelligence", **kwargs)

SUPPORTED_PLATFORMS = {
    "m365_copilot": {
        "name": "M365 Copilot Declarative Agent",
        "description": "Declarative agents for Microsoft 365 Copilot with API plugins",
        "output_files": ["declarativeAgent.json", "plugin.json", "openapi.yaml"],
        "best_for": ["Teams integration", "Outlook integration", "SharePoint integration"]
    },
    "copilot_studio": {
        "name": "Copilot Studio Agent",
        "description": "Low-code agents with Power Platform connectors",
        "output_files": ["agent.yaml", "topics/*.yaml", "connector.json"],
        "best_for": ["Power Platform", "Low-code", "Business users"]
    },
    "azure_foundry": {
        "name": "Azure AI Foundry Agent",
        "description": "Full Python agents with Azure AI Agent Service",
        "output_files": ["agent.py", "tools.py", "config.yaml"],
        "best_for": ["Complex logic", "Custom integrations", "Full control"]
    }
}

M365_MANIFEST_VERSION = "v1.6"

class _ExportEngine(_EngineBase):
    """
    Multi-Platform Agent Factory - Transpiles RAPP agents to various platforms.
    
    Capabilities:
    - transpile: Convert agent to target platform format
    - analyze: Recommend best platform for an agent
    - generate_openapi: Create OpenAPI spec for RAPP Function App
    - preview: Show what would be generated without saving
    - list_platforms: Show supported target platforms
    """
    
    def __init__(self):
        self.name = "AgentTranspiler"
        self.metadata = {
            "name": self.name,
            "description": "Converts RAPP agent definitions to M365 Copilot, Copilot Studio, or Azure AI Foundry formats.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": [
                            "transpile",
                            "analyze",
                            "generate_openapi",
                            "preview",
                            "list_platforms",
                            "batch_transpile"
                        ],
                        "description": "The transpilation action to perform"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name of the RAPP agent to transpile"
                    },
                    "target_platform": {
                        "type": "string",
                        "enum": ["m365_copilot", "copilot_studio", "azure_foundry", "all"],
                        "description": "Target platform for transpilation"
                    },
                    "agent_json": {
                        "type": "object",
                        "description": "Optional: Direct agent JSON instead of loading by name"
                    },
                    "function_app_url": {
                        "type": "string",
                        "description": "URL of the RAPP Function App for API connections"
                    },
                    "save_files": {
                        "type": "boolean",
                        "description": "Whether to save generated files to disk",
                        "default": False
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Path to save generated files"
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)
        
        # Paths
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.demos_path = os.path.join(self.base_path, "demos")
        self.agents_path = os.path.join(self.base_path, "agents")
        self.output_path = os.path.join(self.base_path, "transpiled")
    
    def run(self, **kwargs) -> str:
        """Route to appropriate action handler."""
        action = kwargs.get("action", "list_platforms")
        
        actions = {
            "transpile": self._transpile,
            "analyze": self._analyze,
            "generate_openapi": self._generate_openapi,
            "preview": self._preview,
            "list_platforms": self._list_platforms,
            "batch_transpile": self._batch_transpile,
        }
        
        if action not in actions:
            return json.dumps({
                "status": "error",
                "error": f"Unknown action: {action}",
                "available_actions": list(actions.keys())
            })
        
        try:
            return actions[action](**kwargs)
        except Exception as e:
            logger.error(f"Error in AgentTranspiler.{action}: {e}")
            return json.dumps({
                "status": "error",
                "error": str(e)
            })
    
    # =========================================================================
    # ACTION HANDLERS
    # =========================================================================
    
    def _list_platforms(self, **kwargs) -> str:
        """List all supported target platforms."""
        return json.dumps({
            "status": "success",
            "platforms": SUPPORTED_PLATFORMS,
            "usage": "Use action='transpile' with target_platform to convert an agent"
        }, indent=2)
    
    def _analyze(self, **kwargs) -> str:
        """Analyze an agent and recommend the best target platform."""
        agent_name = kwargs.get("agent_name")
        agent_json = kwargs.get("agent_json")
        
        if not agent_name and not agent_json:
            return json.dumps({
                "status": "error",
                "error": "Provide either agent_name or agent_json"
            })
        
        # Load agent definition
        agent_def = agent_json or self._load_agent_definition(agent_name)
        if not agent_def:
            return json.dumps({
                "status": "error",
                "error": f"Could not load agent: {agent_name}"
            })
        
        # Analyze complexity
        analysis = self._analyze_agent_complexity(agent_def)
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_def.get("agent", {}).get("name", agent_name),
            "analysis": analysis,
            "recommendations": self._generate_platform_recommendations(analysis)
        }, indent=2)
    
    def _preview(self, **kwargs) -> str:
        """Preview transpilation without saving files."""
        kwargs["save_files"] = False
        return self._transpile(**kwargs)
    
    def _transpile(self, **kwargs) -> str:
        """Transpile an agent to the target platform."""
        agent_name = kwargs.get("agent_name")
        agent_json = kwargs.get("agent_json")
        target_platform = kwargs.get("target_platform", "m365_copilot")
        save_files = kwargs.get("save_files", False)
        function_app_url = kwargs.get("function_app_url", "https://your-function-app.azurewebsites.net")
        
        if not agent_name and not agent_json:
            return json.dumps({
                "status": "error",
                "error": "Provide either agent_name or agent_json"
            })
        
        # Load agent definition
        agent_def = agent_json or self._load_agent_definition(agent_name)
        if not agent_def:
            return json.dumps({
                "status": "error",
                "error": f"Could not load agent: {agent_name}"
            })
        
        results = {}
        platforms_to_generate = (
            list(SUPPORTED_PLATFORMS.keys()) 
            if target_platform == "all" 
            else [target_platform]
        )
        
        for platform in platforms_to_generate:
            if platform == "m365_copilot":
                results[platform] = self._transpile_to_m365(agent_def, function_app_url)
            elif platform == "copilot_studio":
                results[platform] = self._transpile_to_copilot_studio(agent_def, function_app_url)
            elif platform == "azure_foundry":
                results[platform] = self._transpile_to_azure_foundry(agent_def, function_app_url)
        
        # Save files if requested
        if save_files:
            saved_paths = self._save_transpiled_files(agent_name or "agent", results)
            
            # Create a preview by truncating long string values
            def truncate_value(v):
                if isinstance(v, str) and len(v) > 500:
                    return v[:500] + "..."
                return str(v)[:500] + "..." if len(str(v)) > 500 else v
            
            preview = {}
            for platform, files in results.items():
                preview[platform] = {fk: truncate_value(fv) for fk, fv in files.items()}
            
            return json.dumps({
                "status": "success",
                "message": "Files generated and saved",
                "saved_paths": saved_paths,
                "preview": preview
            }, indent=2)
        
        return json.dumps({
            "status": "success",
            "transpiled": results
        }, indent=2)
    
    def _batch_transpile(self, **kwargs) -> str:
        """Transpile multiple agents at once."""
        agent_names = kwargs.get("agent_names", [])
        target_platform = kwargs.get("target_platform", "all")
        
        if not agent_names:
            # Get all agents from demos folder
            agent_names = self._list_available_agents()
        
        results = {}
        for name in agent_names:
            result = json.loads(self._transpile(
                agent_name=name,
                target_platform=target_platform,
                save_files=kwargs.get("save_files", False),
                function_app_url=kwargs.get("function_app_url")
            ))
            results[name] = result.get("status")
        
        return json.dumps({
            "status": "success",
            "processed": len(results),
            "results": results
        }, indent=2)
    
    def _generate_openapi(self, **kwargs) -> str:
        """Generate OpenAPI spec for the RAPP Function App."""
        function_app_url = kwargs.get("function_app_url", "https://your-function-app.azurewebsites.net")
        include_agents = kwargs.get("include_agents", None)
        
        # Get all agents or filter
        agents = []
        if include_agents:
            for name in include_agents:
                agent_def = self._load_agent_definition(name)
                if agent_def:
                    agents.append(agent_def)
        else:
            for name in self._list_available_agents():
                agent_def = self._load_agent_definition(name)
                if agent_def:
                    agents.append(agent_def)
        
        openapi_spec = self._build_openapi_spec(agents, function_app_url)
        
        return json.dumps({
            "status": "success",
            "openapi_spec": openapi_spec,
            "agents_included": len(agents)
        }, indent=2)
    
    # =========================================================================
    # PLATFORM-SPECIFIC TRANSPILERS
    # =========================================================================
    
    def _transpile_to_m365(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to M365 Copilot Declarative Agent format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        description = agent_info.get("description", "RAPP Agent")
        
        # Build instructions from system_prompt or description
        instructions = agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))
        if not instructions:
            instructions = f"You are {agent_name}. {description}"
        
        # Get actions/capabilities
        actions = agent_def.get("actions", [])
        metadata = agent_def.get("metadata", {})
        
        # Build conversation starters from demo_conversation
        conversation_starters = []
        demo_conv = agent_def.get("demo_conversation", agent_def.get("demoConversation", []))
        for msg in demo_conv:
            if msg.get("role") == "user":
                conversation_starters.append({
                    "title": msg.get("content", "")[:50],
                    "text": msg.get("content", "")
                })
        
        # Limit to 6 starters
        conversation_starters = conversation_starters[:6]
        
        # Build declarative agent manifest
        declarative_agent = {
            "$schema": f"https://developer.microsoft.com/json-schemas/copilot/declarative-agent/{M365_MANIFEST_VERSION}/schema.json",
            "version": M365_MANIFEST_VERSION,
            "name": agent_name,
            "description": description[:1000],
            "instructions": instructions[:8000],
            "conversation_starters": conversation_starters,
            "actions": [
                {
                    "id": f"{self._to_snake_case(agent_name)}_plugin",
                    "file": f"{self._to_snake_case(agent_name)}-plugin.json"
                }
            ]
        }
        
        # Build API plugin manifest
        plugin_manifest = self._build_plugin_manifest(agent_def, function_app_url)
        
        # Build OpenAPI spec for this specific agent
        openapi_spec = self._build_agent_openapi(agent_def, function_app_url)
        
        return {
            "declarativeAgent.json": declarative_agent,
            "plugin.json": plugin_manifest,
            "openapi.yaml": openapi_spec
        }
    
    def _transpile_to_copilot_studio(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to Copilot Studio format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        description = agent_info.get("description", "RAPP Agent")
        
        # Build system topic with instructions
        instructions = agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))
        
        # Build topics from actions
        topics = {}
        actions = agent_def.get("actions", [])
        
        for i, action in enumerate(actions):
            action_name = action.get("name", f"action_{i}")
            topic_name = self._to_title_case(action_name)
            
            # Get trigger phrases
            trigger_phrases = [action_name.replace("_", " ")]
            if action.get("description"):
                trigger_phrases.append(action["description"][:50])
            
            # Build topic YAML
            topics[f"topic_{action_name}.yaml"] = {
                "kind": "AdaptiveDialog",
                "name": topic_name,
                "triggerQueries": trigger_phrases,
                "actions": [
                    {
                        "kind": "InvokeFlowAction",
                        "flowId": f"/flows/rapp-{self._to_snake_case(agent_name)}",
                        "inputs": {
                            "action": action_name,
                            "parameters": action.get("parameters", [])
                        }
                    },
                    {
                        "kind": "SendMessage",
                        "message": f"I've completed the {topic_name} action. Is there anything else you'd like me to do?"
                    }
                ]
            }
        
        # Build main agent configuration
        agent_config = {
            "schemaVersion": "1.0",
            "kind": "Bot",
            "metadata": {
                "name": agent_name,
                "description": description,
                "icon": agent_info.get("icon", "fa-robot"),
                "category": agent_info.get("category", "productivity")
            },
            "language": {
                "primaryLanguage": "en-us"
            },
            "systemTopic": {
                "kind": "SystemTopic",
                "name": "System",
                "instructions": instructions[:4000] if instructions else description
            },
            "topics": list(topics.keys()),
            "connectors": [
                {
                    "id": f"rapp-{self._to_snake_case(agent_name)}-connector",
                    "type": "CustomConnector",
                    "apiDefinitionUrl": f"{function_app_url}/api/openapi"
                }
            ]
        }
        
        # Build Power Automate flow template
        flow_template = self._build_power_automate_flow(agent_def, function_app_url)
        
        result = {
            "agent.yaml": agent_config,
            "flow_template.json": flow_template
        }
        result.update(topics)
        
        return result
    
    def _transpile_to_azure_foundry(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to Azure AI Foundry Agent format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        class_name = self._to_pascal_case(agent_name)
        snake_name = self._to_snake_case(agent_name)
        description = agent_info.get("description", "RAPP Agent")
        
        # Get actions
        actions = agent_def.get("actions", [])
        
        # Build tools.py with function definitions
        tools_code = self._generate_foundry_tools(agent_def)
        
        # Build agent.py
        agent_code = f'''"""
Azure AI Foundry Agent: {agent_name}
Auto-generated from RAPP agent definition

Description: {description}
"""

import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.projects.models import (
    AgentThread,
    MessageRole,
    FunctionTool,
    ToolSet
)
from {snake_name}_tools import get_tools, execute_tool


class {class_name}Agent:
    """
    {description}
    
    This agent was transpiled from RAPP format for Azure AI Foundry.
    """
    
    def __init__(self, project_connection_string: str = None):
        self.project_connection_string = project_connection_string or os.environ.get("AI_PROJECT_CONNECTION_STRING")
        self.credential = DefaultAzureCredential()
        self.client = AIProjectClient.from_connection_string(
            credential=self.credential,
            conn_str=self.project_connection_string
        )
        self.agent = None
        self.thread = None
        
    def create_agent(self):
        """Create the AI agent with tools."""
        tools = get_tools()
        
        self.agent = self.client.agents.create_agent(
            model="gpt-4o",
            name="{agent_name}",
            instructions="""{description}

{agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))}""",
            tools=tools
        )
        
        self.thread = self.client.agents.create_thread()
        return self.agent.id
    
    def chat(self, user_message: str) -> str:
        """Send a message and get a response."""
        if not self.agent or not self.thread:
            self.create_agent()
        
        # Create message
        self.client.agents.create_message(
            thread_id=self.thread.id,
            role=MessageRole.USER,
            content=user_message
        )
        
        # Run the agent
        run = self.client.agents.create_run(
            thread_id=self.thread.id,
            agent_id=self.agent.id
        )
        
        # Poll for completion and handle tool calls
        while run.status in ["queued", "in_progress", "requires_action"]:
            if run.status == "requires_action":
                tool_outputs = []
                for tool_call in run.required_action.submit_tool_outputs.tool_calls:
                    result = execute_tool(
                        tool_call.function.name,
                        tool_call.function.arguments
                    )
                    tool_outputs.append({{
                        "tool_call_id": tool_call.id,
                        "output": result
                    }})
                
                run = self.client.agents.submit_tool_outputs(
                    thread_id=self.thread.id,
                    run_id=run.id,
                    tool_outputs=tool_outputs
                )
            else:
                import time
                time.sleep(1)
                run = self.client.agents.get_run(
                    thread_id=self.thread.id,
                    run_id=run.id
                )
        
        # Get the response
        messages = self.client.agents.list_messages(thread_id=self.thread.id)
        return messages.data[0].content[0].text.value
    
    def cleanup(self):
        """Clean up resources."""
        if self.agent:
            self.client.agents.delete_agent(self.agent.id)
        if self.thread:
            self.client.agents.delete_thread(self.thread.id)


# Usage example
if __name__ == "__main__":
    agent = {class_name}Agent()
    agent.create_agent()
    
    response = agent.chat("What can you help me with?")
    print(response)
    
    agent.cleanup()
'''
        
        # Build config.yaml
        config = {
            "agent": {
                "name": agent_name,
                "description": description,
                "model": "gpt-4o",
                "version": "1.0.0"
            },
            "rapp_backend": {
                "url": function_app_url,
                "enabled": True
            },
            "tools": [a.get("name") for a in actions],
            "environment": {
                "AI_PROJECT_CONNECTION_STRING": "${AI_PROJECT_CONNECTION_STRING}",
                "RAPP_FUNCTION_APP_URL": function_app_url
            }
        }
        
        return {
            f"{snake_name}_agent.py": agent_code,
            f"{snake_name}_tools.py": tools_code,
            "config.yaml": config,
            "requirements.txt": "azure-ai-projects>=1.0.0\nazure-identity>=1.15.0\nrequests>=2.31.0"
        }
    
    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    
    def _load_agent_definition(self, agent_name: str) -> Optional[Dict]:
        """Load agent definition from demos folder."""
        # Try different naming patterns
        patterns = [
            f"{agent_name}.json",
            f"{self._to_snake_case(agent_name)}.json",
            f"{self._to_snake_case(agent_name)}_agent.json",
        ]
        
        for pattern in patterns:
            path = os.path.join(self.demos_path, pattern)
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        
        return None
    
    def _list_available_agents(self) -> List[str]:
        """List all available agent definitions."""
        agents = []
        if os.path.exists(self.demos_path):
            for f in os.listdir(self.demos_path):
                if f.endswith('.json') and 'agent' in f.lower():
                    agents.append(f.replace('.json', ''))
        return agents
    
    def _analyze_agent_complexity(self, agent_def: Dict) -> Dict:
        """Analyze agent complexity for platform recommendations."""
        actions = agent_def.get("actions", [])
        has_swarm = "swarm_agents" in agent_def
        has_external_api = any("api" in str(a).lower() or "http" in str(a).lower() for a in actions)
        
        return {
            "action_count": len(actions),
            "has_swarm_orchestration": has_swarm,
            "has_external_api_calls": has_external_api,
            "complexity_score": len(actions) + (10 if has_swarm else 0) + (5 if has_external_api else 0),
            "has_system_prompt": bool(agent_def.get("system_prompt") or agent_def.get("systemPrompt")),
            "has_demo_conversation": bool(agent_def.get("demo_conversation") or agent_def.get("demoConversation"))
        }
    
    def _generate_platform_recommendations(self, analysis: Dict) -> List[Dict]:
        """Generate platform recommendations based on analysis."""
        recs = []
        
        complexity = analysis.get("complexity_score", 0)
        
        # M365 Copilot - good for moderate complexity with M365 integration
        recs.append({
            "platform": "m365_copilot",
            "score": 80 if complexity < 20 else 60,
            "reason": "Best for Teams/Outlook integration with moderate complexity",
            "pros": ["Native M365 integration", "Declarative approach", "Easy deployment"],
            "cons": ["Limited to API plugin actions", "8K instruction limit"]
        })
        
        # Copilot Studio - good for low-code scenarios
        recs.append({
            "platform": "copilot_studio",
            "score": 90 if complexity < 10 else 50,
            "reason": "Best for low-code scenarios and Power Platform integration",
            "pros": ["Visual designer", "Power Automate flows", "Easy for business users"],
            "cons": ["Less flexibility", "May need multiple flows for complex logic"]
        })
        
        # Azure Foundry - good for complex scenarios
        recs.append({
            "platform": "azure_foundry",
            "score": 90 if complexity >= 15 else 70,
            "reason": "Best for complex orchestration and custom logic",
            "pros": ["Full Python control", "Complex tool chains", "Swarm support"],
            "cons": ["Requires coding", "More setup"]
        })
        
        # Sort by score
        recs.sort(key=lambda x: x["score"], reverse=True)
        return recs
    
    def _build_plugin_manifest(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Build API plugin manifest for M365 Copilot."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        
        return {
            "$schema": "https://developer.microsoft.com/json-schemas/copilot/plugin/v2.2/schema.json",
            "schema_version": "v2.2",
            "name_for_human": agent_name,
            "description_for_human": agent_info.get("description", "")[:100],
            "description_for_model": agent_info.get("description", "")[:500],
            "api": {
                "type": "openapi",
                "url": f"{function_app_url}/api/openapi/{self._to_snake_case(agent_name)}"
            },
            "auth": {
                "type": "none"
            },
            "capabilities": {
                "conversation_starters": True
            }
        }
    
    def _build_agent_openapi(self, agent_def: Dict, function_app_url: str) -> str:
        """Build OpenAPI spec for a single agent."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        snake_name = self._to_snake_case(agent_name)
        
        actions = agent_def.get("actions", [])
        metadata = agent_def.get("metadata", {})
        
        paths = {}
        
        # Main agent endpoint
        paths[f"/api/{snake_name}"] = {
            "post": {
                "operationId": f"{snake_name}_invoke",
                "summary": f"Invoke {agent_name}",
                "description": agent_info.get("description", ""),
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "action": {
                                        "type": "string",
                                        "description": "The action to perform",
                                        "enum": [a.get("name") for a in actions] if actions else ["default"]
                                    },
                                    "parameters": {
                                        "type": "object",
                                        "description": "Action-specific parameters"
                                    }
                                },
                                "required": ["action"]
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Successful response",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object"
                                }
                            }
                        }
                    }
                }
            }
        }
        
        spec = {
            "openapi": "3.0.3",
            "info": {
                "title": f"{agent_name} API",
                "description": agent_info.get("description", ""),
                "version": agent_info.get("version", "1.0.0")
            },
            "servers": [
                {"url": function_app_url}
            ],
            "paths": paths
        }
        
        # Return as YAML-like string (simplified)
        return json.dumps(spec, indent=2)
    
    def _build_openapi_spec(self, agents: List[Dict], function_app_url: str) -> Dict:
        """Build complete OpenAPI spec for all agents."""
        paths = {}
        
        for agent_def in agents:
            agent_info = agent_def.get("agent", agent_def)
            agent_name = agent_info.get("name", agent_info.get("agent_name", "Agent"))
            snake_name = self._to_snake_case(agent_name)
            
            paths[f"/api/{snake_name}"] = {
                "post": {
                    "operationId": f"{snake_name}_invoke",
                    "summary": f"Invoke {agent_name}",
                    "description": agent_info.get("description", ""),
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "action": {"type": "string"},
                                        "parameters": {"type": "object"}
                                    }
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Success",
                            "content": {
                                "application/json": {"schema": {"type": "object"}}
                            }
                        }
                    }
                }
            }
        
        return {
            "openapi": "3.0.3",
            "info": {
                "title": "RAPP Agent API",
                "description": "Multi-agent platform API",
                "version": "1.0.0"
            },
            "servers": [{"url": function_app_url}],
            "paths": paths
        }
    
    def _build_power_automate_flow(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Build Power Automate flow template for Copilot Studio."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        
        return {
            "name": f"RAPP-{agent_name}-Flow",
            "description": f"Power Automate flow for {agent_name}",
            "trigger": {
                "type": "Request",
                "kind": "Http",
                "inputs": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "action": {"type": "string"},
                            "parameters": {"type": "object"}
                        }
                    }
                }
            },
            "actions": {
                "Call_RAPP_Function": {
                    "type": "Http",
                    "inputs": {
                        "method": "POST",
                        "uri": f"{function_app_url}/api/{self._to_snake_case(agent_name)}",
                        "headers": {
                            "Content-Type": "application/json"
                        },
                        "body": "@triggerBody()"
                    }
                },
                "Response": {
                    "type": "Response",
                    "inputs": {
                        "statusCode": 200,
                        "body": "@body('Call_RAPP_Function')"
                    },
                    "runAfter": {"Call_RAPP_Function": ["Succeeded"]}
                }
            }
        }
    
    def _generate_foundry_tools(self, agent_def: Dict) -> str:
        """Generate tools.py for Azure AI Foundry."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        snake_name = self._to_snake_case(agent_name)
        actions = agent_def.get("actions", [])
        
        tools_code = f'''"""
Tools for {agent_name} Azure AI Foundry Agent
Auto-generated from RAPP agent definition
"""

import json
import requests
from typing import Dict, Any, List
from azure.ai.projects.models import FunctionTool

# PUBLISHER PREFIX. Kody, 2026-08-27: "make it aibast for now."
#
# Env-overridable rather than hardcoded, because this repo is public: a bare "aibast"
# default would stamp every stranger's generated solution with a publisher that is not
# theirs, and a solution carrying the wrong publisher is a real problem for them to unpick
# in a tenant. Setting RAPP_PUBLISHER_PREFIX overrides it; unset, it is aibast.
_DEFAULT_PUBLISHER_PREFIX = os.getenv("RAPP_PUBLISHER_PREFIX", "aibast")


RAPP_FUNCTION_APP_URL = "https://your-function-app.azurewebsites.net"


def get_tools() -> List[FunctionTool]:
    """Get all tools for this agent."""
    tools = []
    
'''
        
        # Add tool definitions for each action
        for action in actions:
            action_name = action.get("name", "unknown")
            description = action.get("description", f"Execute {action_name}")
            params = action.get("parameters", [])
            
            # Build parameters schema
            param_props = {}
            for p in params:
                if isinstance(p, str):
                    param_props[p] = {"type": "string", "description": f"The {p} parameter"}
                elif isinstance(p, dict):
                    param_props[p.get("name", "param")] = {
                        "type": p.get("type", "string"),
                        "description": p.get("description", "")
                    }
            
            tools_code += f'''    tools.append(FunctionTool(
        name="{action_name}",
        description="{description}",
        parameters={{
            "type": "object",
            "properties": {json.dumps(param_props, indent=12)},
            "required": []
        }}
    ))
    
'''
        
        tools_code += '''    return tools


def execute_tool(tool_name: str, arguments: str) -> str:
    """Execute a tool by calling the RAPP Function App."""
    try:
        args = json.loads(arguments) if arguments else {}
        
        response = requests.post(
            f"{RAPP_FUNCTION_APP_URL}/api/''' + snake_name + '''",
            json={
                "action": tool_name,
                **args
            },
            timeout=60
        )
        
        if response.status_code == 200:
            return json.dumps(response.json())
        else:
            return json.dumps({"error": f"API returned {response.status_code}"})
            
    except Exception as e:
        return json.dumps({"error": str(e)})
'''
        
        return tools_code
    
    def _save_transpiled_files(self, agent_name: str, results: Dict) -> Dict:
        """Save transpiled files to disk."""
        saved = {}
        base_output = os.path.join(self.output_path, self._to_snake_case(agent_name))
        
        for platform, files in results.items():
            platform_path = os.path.join(base_output, platform)
            os.makedirs(platform_path, exist_ok=True)
            saved[platform] = []
            
            for filename, content in files.items():
                filepath = os.path.join(platform_path, filename)
                
                # Create subdirectories if needed
                os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) != platform_path else None
                
                with open(filepath, 'w') as f:
                    if isinstance(content, (dict, list)):
                        json.dump(content, f, indent=2)
                    else:
                        f.write(str(content))
                
                saved[platform].append(filepath)
        
        return saved
    
    # String utilities
    def _to_snake_case(self, name: str) -> str:
        """Convert to snake_case."""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower().replace(' ', '_').replace('-', '_')
    
    def _to_pascal_case(self, name: str) -> str:
        """Convert to PascalCase."""
        return ''.join(word.capitalize() for word in re.split(r'[_\s-]', name))
    
    def _to_title_case(self, name: str) -> str:
        """Convert to Title Case."""
        return ' '.join(word.capitalize() for word in re.split(r'[_\s-]', name))

# ============================================================================
# Unified dispatcher
# ============================================================================
class CopilotStudioForgeAgent(BasicAgent):
    """One authoring surface for RAPP -> Copilot Studio / M365 / Foundry.

    engine=
      "forge"    -> swarm singleton .py  -> native multi-agent CS YAML bundle (+zip)
                    (actions: list, refresh, forge, inspect, validate)
      "topics"   -> brainstem agents/*.py -> Copilot Studio topic .mcs.yml
                    (actions: wizard, generate, scan)
      "solution" -> a single agent        -> full native CS solution w/ flows+connectors
                    (actions: transpile, analyze, preview, validate, batch)
      "export"   -> a single agent        -> M365 declarative agent OR Azure AI Foundry tools
                    (platform: m365 | foundry ; actions: transpile, analyze, preview)
    All other kwargs pass through to the selected engine unchanged.
    """

    def __init__(self):
        self.name = "CopilotStudioForge"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "engine": {"type": "string", "enum": ["forge", "topics", "solution", "export", "help"],
                                "description": "Which authoring engine: forge (swarm->CS bundle), topics (agents->topic yaml), solution (agent->full CS solution), export (agent->m365/foundry)."},
                    "action": {"type": "string", "description": "Engine-specific verb (e.g. forge/list/refresh/inspect/validate, wizard/generate/scan, transpile/analyze/preview)."},
                    "swarm_name": {"type": "string", "description": "forge engine: swarm singleton name."},
                    "agent_name": {"type": "string", "description": "solution/export engine: agent to convert."},
                    "agent_filename": {"type": "string", "description": "forge engine: specific agent file."},
                    "agents_dir": {"type": "string", "description": "topics engine: directory of agents/*.py to author topics from."},
                    "platform": {"type": "string", "enum": ["m365", "copilot_studio", "foundry"], "description": "export engine target platform."},
                    "output_dir": {"type": "string", "description": "Where to write generated artifacts."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)
        self._e_forge = None
        self._e_topics = None
        self._e_solution = None
        self._e_export = None

    @property
    def forge(self):
        if self._e_forge is None:
            self._e_forge = _ForgeEngine()
        return self._e_forge

    @property
    def topics(self):
        if self._e_topics is None:
            self._e_topics = _TopicEngine()
        return self._e_topics

    @property
    def solution(self):
        if self._e_solution is None:
            self._e_solution = _SolutionEngine()
        return self._e_solution

    @property
    def export(self):
        if self._e_export is None:
            self._e_export = _ExportEngine()
        return self._e_export

    def _help(self, note=""):
        head = (note + "\n\n") if note else ""
        return (head +
                "CopilotStudioForge — one authoring surface (assimilates forge + topic_wizard + "
                "copilot_studio_transpiler + agent_transpiler).\n"
                "  engine=forge     action=list|refresh|forge|inspect|validate  swarm_name=...\n"
                "  engine=topics    action=wizard|generate|scan                 agents_dir=...\n"
                "  engine=solution  action=transpile|analyze|preview|validate   agent_name=...\n"
                "  engine=export    platform=m365|foundry  action=transpile     agent_name=...\n"
                "All extra kwargs pass straight through to the chosen engine.")

    def perform(self, engine="help", **kwargs):
        e = str(engine or "help").strip().lower()
        try:
            if e in ("help", "", "usage"):
                return self._help()
            if e in ("forge", "swarm", "bundle"):
                if e in ("swarm", "bundle"):
                    kwargs.setdefault("action", "forge")
                return self.forge.run(**kwargs)
            if e in ("topics", "topic", "wizard"):
                if e == "wizard":
                    kwargs.setdefault("action", "wizard")
                return self.topics.run(**kwargs)
            if e in ("solution", "transpile", "single"):
                return self.solution.run(**kwargs)
            if e in ("export", "platform", "m365", "foundry"):
                if e in ("m365", "foundry"):
                    kwargs.setdefault("platform", e)
                    kwargs.setdefault("action", "transpile")
                return self.export.run(**kwargs)
            return self._help("Unknown engine '%s'." % engine)
        except Exception as ex:  # noqa: BLE001
            return "CopilotStudioForge[%s] error: %s" % (engine, ex)

if __name__ == "__main__":
    import sys as _sys
    a = CopilotStudioForgeAgent()
    print(a.perform(_sys.argv[1] if len(_sys.argv) > 1 else "help"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
