---
name: "rar-rapp-rapplication"
description: "Bundle, inspect, or validate a single-file agent against the RAPP rapplication contract. Use this when a teammate has a working *_agent.py and wants to publish it.\n\nActions:\n \u2022 'bundle'   \u2014 Produce a publish-ready directory with the agent file, optional service file, manifest.json, an index.json catalog snippet, and a README.\n \u2022 'inspect'  \u2014 Read the agent source and report what would be bundled. No files written.\n \u2022 'validate' \u2014 Check contract conformance only (errors + warnings). No files written.\n\nPaths can be absolute, relative to the cwd, or relative to the brainstem root (so 'agents/kanban_agent.py' works)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rapplication_agent", "rar_sha256": "c7bbf9955cd91626d099d580ab612f4081b0b81bd0b3b35033445872461de01c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "RAPP", "tags": ["meta", "build", "rapplication", "bundler", "publish"]}
---

rapplication_agent.py — Bundle an existing single-file agent (and optional
service) into a publish-ready rapplication directory.

Drop this file in agents/ and ask the brainstem things like:

  "Bundle my kanban_agent.py as a rapplication"
  "Inspect agents/kanban_agent.py — what would the manifest look like?"
  "Validate agents/kanban_agent.py against the rapplication contract"
  "Bundle agents/kanban_agent.py with services/kanban_service.py"

Output lands in .brainstem_data/rapplications/<id>/ :

    <id>_agent.py        ← copied verbatim
    <id>_service.py      ← copied verbatim (if a service was provided)
    manifest.json        ← rapp-application/1.0 store metadata
    index_entry.json     ← catalog snippet — paste into your rapp_store/index.json
    README.md            ← one-page summary teammates can read

Then `cd` into that directory and `git init` / push it wherever your team
publishes rapplications. The brainstem itself isn't involved in publishing —
this agent just produces the right shape.

Reference: pages/docs/rapplication-sdk.md (the agent-first contract).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do with the source file.",
      "enum": [
        "bundle",
        "inspect",
        "validate"
      ],
      "type": "string"
    },
    "agent_path": {
      "description": "Path to the *_agent.py source file. Required for all actions.",
      "type": "string"
    },
    "publisher": {
      "description": "Publisher handle for the manifest (e.g. 'acme-team'). Defaults to 'team'.",
      "type": "string"
    },
    "rapp_id": {
      "description": "Override the rapplication id (defaults to the agent filename minus '_agent.py').",
      "type": "string"
    },
    "raw_url_base": {
      "description": "Optional. Base raw-URL for the catalog index entry, e.g. 'https://raw.githubusercontent.com/acme/rapp_store/main'. The bundler appends '/<id>/<file>' to build singleton_url and service_url.",
      "type": "string"
    },
    "service_path": {
      "description": "Optional path to a paired *_service.py. Bundled alongside the agent.",
      "type": "string"
    }
  },
  "required": [
    "action",
    "agent_path"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapplication_agent.py` and embedded as the fenced Python below (sha256 c7bbf9955cd91626…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapplication_agent.py` first:

```bash
python3 rapplication_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapplication_agent.py   # or on stdin
python3 rapplication_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/rapplication_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapplication_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/rapplication_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
rapplication_agent.py — Bundle an existing single-file agent (and optional
service) into a publish-ready rapplication directory.

Drop this file in agents/ and ask the brainstem things like:

  "Bundle my kanban_agent.py as a rapplication"
  "Inspect agents/kanban_agent.py — what would the manifest look like?"
  "Validate agents/kanban_agent.py against the rapplication contract"
  "Bundle agents/kanban_agent.py with services/kanban_service.py"

Output lands in .brainstem_data/rapplications/<id>/ :

    <id>_agent.py        ← copied verbatim
    <id>_service.py      ← copied verbatim (if a service was provided)
    manifest.json        ← rapp-application/1.0 store metadata
    index_entry.json     ← catalog snippet — paste into your rapp_store/index.json
    README.md            ← one-page summary teammates can read

Then `cd` into that directory and `git init` / push it wherever your team
publishes rapplications. The brainstem itself isn't involved in publishing —
this agent just produces the right shape.

Reference: pages/docs/rapplication-sdk.md (the agent-first contract).
"""

from agents.basic_agent import BasicAgent
import ast
import json
import os
import re
import shutil
from datetime import datetime, timezone


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/rapplication_agent",
    "display_name": "Rapplication",
    "description": (
        "Bundles a single-file agent (and optional service) into a publish-ready rapplication directory with manifest.json and a catalog index entry."
    ),
    "author": "RAPP",
    "version": "1.0.2",
    "tags": ["meta", "build", "rapplication", "bundler", "publish"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "bundle", "agent_path": "agents/kanban_agent.py"}},
}


# ─── Helpers ────────────────────────────────────────────────────────────────

def _brainstem_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _resolve(path):
    """Accept absolute, relative-to-cwd, or relative-to-brainstem-root paths."""
    if not path:
        return ""
    if os.path.isabs(path):
        return path
    cwd_try = os.path.abspath(path)
    if os.path.exists(cwd_try):
        return cwd_try
    return os.path.join(_brainstem_root(), path)


def _output_dir(rapp_id):
    return os.path.join(_brainstem_root(), ".brainstem_data", "rapplications", rapp_id)


def _slugify(s):
    s = re.sub(r"[^\w\s-]", "", s or "").strip().lower()
    s = re.sub(r"[\s_-]+", "_", s)
    return s.strip("_") or "rapp"


def _id_from_filename(path):
    base = os.path.basename(path)
    if base.endswith("_agent.py"):
        return base[:-len("_agent.py")]
    if base.endswith("_service.py"):
        return base[:-len("_service.py")]
    if base.endswith(".py"):
        return base[:-3]
    return base


# ─── AST extraction ─────────────────────────────────────────────────────────

def _literal_or_none(node):
    """ast.literal_eval but tolerant — returns None if the node is dynamic."""
    try:
        return ast.literal_eval(node)
    except Exception:
        return None


def _extract_module_manifest(tree):
    """Find a top-level `__manifest__ = {...}` literal."""
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "__manifest__":
                    val = _literal_or_none(node.value)
                    if isinstance(val, dict):
                        return val
    return None


def _extract_module_string(tree, name):
    """Find a top-level `name = "..."` string assignment."""
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == name:
                    val = _literal_or_none(node.value)
                    if isinstance(val, str):
                        return val
    return None


def _extract_basic_agent_class(tree):
    """Return the first class that subclasses BasicAgent (by attribute or name)."""
    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        for base in node.bases:
            base_name = ""
            if isinstance(base, ast.Name):
                base_name = base.id
            elif isinstance(base, ast.Attribute):
                base_name = base.attr
            if base_name == "BasicAgent":
                return node
    return None


def _extract_class_metadata(class_node):
    """Pull self.metadata = {...} out of __init__, if it's a literal dict."""
    for node in ast.walk(class_node):
        if isinstance(node, ast.FunctionDef) and node.name == "__init__":
            for stmt in ast.walk(node):
                if not isinstance(stmt, ast.Assign):
                    continue
                for tgt in stmt.targets:
                    if (isinstance(tgt, ast.Attribute)
                            and isinstance(tgt.value, ast.Name)
                            and tgt.value.id == "self"
                            and tgt.attr == "metadata"):
                        val = _literal_or_none(stmt.value)
                        if isinstance(val, dict):
                            return val
    return None


def _has_method(class_node, name):
    return any(isinstance(n, ast.FunctionDef) and n.name == name
               for n in class_node.body)


def _inspect_agent_source(source):
    """Extract everything we need to build a manifest from agent source code."""
    out = {
        "syntax_ok": False,
        "imports_basic_agent": False,
        "manifest": None,
        "class_name": None,
        "agent_name": None,
        "class_metadata": None,
        "has_perform": False,
        "has_system_context": False,
        "errors": [],
        "warnings": [],
    }
    try:
        tree = ast.parse(source)
        out["syntax_ok"] = True
    except SyntaxError as e:
        out["errors"].append(f"syntax error: {e.msg} (line {e.lineno})")
        return out

    out["imports_basic_agent"] = bool(
        re.search(r"from\s+agents\.basic_agent\s+import\s+BasicAgent", source)
    )
    if not out["imports_basic_agent"]:
        out["warnings"].append(
            "agent does not import BasicAgent from agents.basic_agent — "
            "the brainstem may not auto-discover it"
        )

    out["manifest"] = _extract_module_manifest(tree)

    class_node = _extract_basic_agent_class(tree)
    if class_node is None:
        out["errors"].append("no class extending BasicAgent found")
        return out

    out["class_name"] = class_node.name
    out["has_perform"] = _has_method(class_node, "perform")
    out["has_system_context"] = _has_method(class_node, "system_context")
    if not out["has_perform"]:
        out["errors"].append(f"class {class_node.name} has no perform() method")

    meta = _extract_class_metadata(class_node)
    if meta:
        out["class_metadata"] = meta
        out["agent_name"] = meta.get("name")

    return out


def _inspect_service_source(source):
    """Validate a service file against the contract: name + handle()."""
    out = {
        "syntax_ok": False,
        "name": None,
        "has_handle": False,
        "errors": [],
    }
    try:
        tree = ast.parse(source)
        out["syntax_ok"] = True
    except SyntaxError as e:
        out["errors"].append(f"syntax error: {e.msg} (line {e.lineno})")
        return out

    out["name"] = _extract_module_string(tree, "name")
    if not out["name"]:
        out["errors"].append("service is missing a top-level `name = \"...\"` string")

    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "handle":
            out["has_handle"] = True
            break
    if not out["has_handle"]:
        out["errors"].append("service is missing a `handle(method, path, body)` function")

    return out


# ─── Build the rapp-application/1.0 manifest ────────────────────────────────

def _derive_manifest(rapp_id, agent_info, agent_filename, service_filename, publisher):
    """Merge __manifest__, class metadata, and overrides into one canonical manifest."""
    src = agent_info.get("manifest") or {}
    cls = agent_info.get("class_metadata") or {}

    # Display name: prefer __manifest__.display_name, else the class agent name, else id.
    display_name = src.get("display_name") or agent_info.get("agent_name") or rapp_id
    summary = src.get("description") or cls.get("description") or ""
    summary = summary.strip().split("\n")[0][:240]
    version = src.get("version") or "1.0.0"
    tags = list(src.get("tags") or []) or ["rapplication"]
    category = src.get("category") or "general"

    manifest_name = src.get("name") or f"@{(publisher or 'team').lstrip('@')}/{rapp_id}"

    manifest = {
        "schema": "rapp-application/1.0",
        "id": rapp_id,
        "name": display_name,
        "version": version,
        "publisher": "@" + (publisher or "team").lstrip("@"),
        "manifest_name": manifest_name,
        "summary": summary,
        "category": category,
        "tags": tags,
        "agent": agent_filename,
        "license": src.get("license") or "BSD-style",
        "produced_by": {
            "method": "agent-first",
            "source_files_collapsed": 2 if service_filename else 1,
            "bundled_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "bundler": "rapplication_agent/1.0",
        },
    }
    if service_filename:
        manifest["service"] = service_filename
    if src.get("requires_env"):
        manifest["requires_env"] = src["requires_env"]
    if src.get("quality_tier"):
        manifest["quality_tier"] = src["quality_tier"]
    return manifest


def _index_entry(manifest, raw_url_base):
    """Build the snippet that goes inside rapp_store/index.json → rapplications[]."""
    rapp_id = manifest["id"]
    base = (raw_url_base or "").rstrip("/")
    entry = {
        "id": rapp_id,
        "name": manifest["name"],
        "version": manifest["version"],
        "summary": manifest.get("summary", ""),
        "category": manifest.get("category", "general"),
        "tags": manifest.get("tags", []),
        "manifest_name": manifest.get("manifest_name", ""),
        "singleton_filename": manifest["agent"],
        "produced_by": manifest["produced_by"],
    }
    if base:
        entry["singleton_url"] = f"{base}/{rapp_id}/{manifest['agent']}"
        if manifest.get("service"):
            entry["service_url"] = f"{base}/{rapp_id}/{manifest['service']}"
    if manifest.get("service"):
        entry["service_filename"] = manifest["service"]
    return entry


# ─── README rendered for teammates ──────────────────────────────────────────

def _render_readme(manifest, agent_info, service_info):
    lines = [
        f"# {manifest['name']}",
        "",
        f"> {manifest.get('summary', '_(no summary)_')}",
        "",
        f"- **id**: `{manifest['id']}`",
        f"- **version**: `{manifest['version']}`",
        f"- **publisher**: `{manifest['publisher']}`",
        f"- **manifest_name**: `{manifest['manifest_name']}`",
        f"- **category**: `{manifest['category']}`",
        f"- **tags**: {', '.join('`' + t + '`' for t in manifest.get('tags', [])) or '_(none)_'}",
        "",
        "## Files",
        "",
        f"- `{manifest['agent']}` — agent (required)",
    ]
    if manifest.get("service"):
        lines.append(f"- `{manifest['service']}` — service (optional)")
    lines += [
        "- `manifest.json` — rapp-application/1.0 metadata",
        "- `index_entry.json` — paste this into your store catalog's `rapplications[]`",
        "",
        "## Install (drop-in)",
        "",
        "```",
        f"cp {manifest['agent']} ~/.brainstem/src/rapp_brainstem/agents/",
    ]
    if manifest.get("service"):
        lines.append(f"cp {manifest['service']} ~/.brainstem/src/rapp_brainstem/services/")
    lines += [
        "```",
        "",
        "Next `/chat` request discovers the agent. No restart, no registration.",
        "",
        "## Contract checks",
        "",
        f"- BasicAgent import: {'✅' if agent_info.get('imports_basic_agent') else '⚠️ missing'}",
        f"- `perform()` method: {'✅' if agent_info.get('has_perform') else '❌ missing'}",
        f"- `__manifest__` dict: {'✅' if agent_info.get('manifest') else '⚠️ not provided'}",
    ]
    if service_info:
        lines += [
            f"- service `name = ...`: {'✅' if service_info.get('name') else '❌ missing'}",
            f"- service `handle()`: {'✅' if service_info.get('has_handle') else '❌ missing'}",
        ]
    lines += [
        "",
        "_Generated by `rapplication_agent.py` — see `pages/docs/rapplication-sdk.md`._",
        "",
    ]
    return "\n".join(lines)


# ─── Agent class ────────────────────────────────────────────────────────────

class RapplicationAgent(BasicAgent):
    def __init__(self):
        self.name = "Rapplication"
        self.metadata = {
            "name": self.name,
            "description": (
                "Bundle, inspect, or validate a single-file agent against the "
                "RAPP rapplication contract. Use this when a teammate has a "
                "working *_agent.py and wants to publish it.\n\n"
                "Actions:\n"
                " • 'bundle'   — Produce a publish-ready directory with the "
                "agent file, optional service file, manifest.json, an "
                "index.json catalog snippet, and a README.\n"
                " • 'inspect'  — Read the agent source and report what would "
                "be bundled. No files written.\n"
                " • 'validate' — Check contract conformance only (errors + "
                "warnings). No files written.\n\n"
                "Paths can be absolute, relative to the cwd, or relative to "
                "the brainstem root (so 'agents/kanban_agent.py' works)."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["bundle", "inspect", "validate"],
                        "description": "What to do with the source file.",
                    },
                    "agent_path": {
                        "type": "string",
                        "description": "Path to the *_agent.py source file. Required for all actions.",
                    },
                    "service_path": {
                        "type": "string",
                        "description": "Optional path to a paired *_service.py. Bundled alongside the agent.",
                    },
                    "rapp_id": {
                        "type": "string",
                        "description": "Override the rapplication id (defaults to the agent filename minus '_agent.py').",
                    },
                    "publisher": {
                        "type": "string",
                        "description": "Publisher handle for the manifest (e.g. 'acme-team'). Defaults to 'team'.",
                    },
                    "raw_url_base": {
                        "type": "string",
                        "description": "Optional. Base raw-URL for the catalog index entry, e.g. 'https://raw.githubusercontent.com/acme/rapp_store/main'. The bundler appends '/<id>/<file>' to build singleton_url and service_url.",
                    },
                },
                "required": ["action", "agent_path"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── Action: inspect ─────────────────────────────────────────────────
    def _do_inspect(self, agent_path, service_path):
        agent_abs = _resolve(agent_path)
        if not os.path.exists(agent_abs):
            return {"status": "error", "summary": f"agent file not found: {agent_path}"}
        with open(agent_abs) as f:
            agent_src = f.read()
        agent_info = _inspect_agent_source(agent_src)

        service_info = None
        if service_path:
            service_abs = _resolve(service_path)
            if not os.path.exists(service_abs):
                return {"status": "error",
                        "summary": f"service file not found: {service_path}"}
            with open(service_abs) as f:
                service_info = _inspect_service_source(f.read())

        return {
            "status": "ok",
            "action": "inspect",
            "agent_path": agent_abs,
            "agent": agent_info,
            "service_path": _resolve(service_path) if service_path else None,
            "service": service_info,
            "summary": (
                f"Inspected {os.path.basename(agent_abs)}: "
                f"class={agent_info.get('class_name')}, "
                f"perform={'yes' if agent_info.get('has_perform') else 'no'}, "
                f"manifest={'yes' if agent_info.get('manifest') else 'no'}, "
                f"errors={len(agent_info.get('errors', []))}"
            ),
        }

    # ── Action: validate ────────────────────────────────────────────────
    def _do_validate(self, agent_path, service_path):
        result = self._do_inspect(agent_path, service_path)
        if result.get("status") != "ok":
            return result
        agent_info = result["agent"]
        service_info = result.get("service")
        errors = list(agent_info.get("errors", []))
        warnings = list(agent_info.get("warnings", []))
        if service_info:
            errors += service_info.get("errors", [])
        passed = not errors
        return {
            "status": "ok" if passed else "error",
            "action": "validate",
            "passed": passed,
            "errors": errors,
            "warnings": warnings,
            "summary": (
                f"Contract: {'PASS' if passed else 'FAIL'} "
                f"({len(errors)} error(s), {len(warnings)} warning(s))"
            ),
        }

    # ── Action: bundle ──────────────────────────────────────────────────
    def _do_bundle(self, agent_path, service_path, rapp_id, publisher, raw_url_base):
        inspected = self._do_inspect(agent_path, service_path)
        if inspected.get("status") != "ok":
            return inspected
        agent_info = inspected["agent"]
        service_info = inspected.get("service")

        if agent_info.get("errors"):
            return {
                "status": "error",
                "action": "bundle",
                "summary": "agent failed contract checks; refusing to bundle",
                "errors": agent_info["errors"],
                "warnings": agent_info.get("warnings", []),
            }

        agent_abs = inspected["agent_path"]
        service_abs = inspected.get("service_path")

        # Resolve final id: explicit override → __manifest__ id-ish → filename.
        if not rapp_id:
            mf = agent_info.get("manifest") or {}
            mf_name = mf.get("name") or ""
            after_slash = mf_name.split("/", 1)[-1] if "/" in mf_name else ""
            rapp_id = _slugify(after_slash) or _id_from_filename(agent_abs)
        rapp_id = _slugify(rapp_id)

        # Standardize bundled filenames so install instructions are predictable.
        agent_filename = f"{rapp_id}_agent.py"
        service_filename = f"{rapp_id}_service.py" if service_abs else None

        out_dir = _output_dir(rapp_id)
        os.makedirs(out_dir, exist_ok=True)

        shutil.copyfile(agent_abs, os.path.join(out_dir, agent_filename))
        if service_abs:
            shutil.copyfile(service_abs, os.path.join(out_dir, service_filename))

        manifest = _derive_manifest(
            rapp_id=rapp_id,
            agent_info=agent_info,
            agent_filename=agent_filename,
            service_filename=service_filename,
            publisher=publisher,
        )
        with open(os.path.join(out_dir, "manifest.json"), "w") as f:
            json.dump(manifest, f, indent=2)

        entry = _index_entry(manifest, raw_url_base)
        with open(os.path.join(out_dir, "index_entry.json"), "w") as f:
            json.dump(entry, f, indent=2)

        with open(os.path.join(out_dir, "README.md"), "w") as f:
            f.write(_render_readme(manifest, agent_info, service_info))

        files = [agent_filename, "manifest.json", "index_entry.json", "README.md"]
        if service_filename:
            files.insert(1, service_filename)

        return {
            "status": "ok",
            "action": "bundle",
            "id": rapp_id,
            "directory": out_dir,
            "files": files,
            "manifest": manifest,
            "index_entry": entry,
            "warnings": agent_info.get("warnings", []),
            "summary": (
                f"Bundled '{manifest['name']}' (id={rapp_id}, v{manifest['version']}) "
                f"→ {out_dir} [{len(files)} files]. "
                f"Push the directory to your store repo and paste index_entry.json "
                f"into the catalog's `rapplications[]`."
            ),
        }

    # ── Dispatch ────────────────────────────────────────────────────────
    def perform(self, **kwargs):
        action = (kwargs.get("action") or "").strip().lower()
        agent_path = kwargs.get("agent_path") or ""
        service_path = kwargs.get("service_path") or ""
        rapp_id = kwargs.get("rapp_id") or ""
        publisher = kwargs.get("publisher") or ""
        raw_url_base = kwargs.get("raw_url_base") or ""

        if not action:
            return json.dumps({"status": "error",
                               "summary": "action is required: bundle | inspect | validate"})
        if not agent_path:
            return json.dumps({"status": "error",
                               "summary": "agent_path is required (path to a *_agent.py file)"})

        try:
            if action == "inspect":
                result = self._do_inspect(agent_path, service_path)
            elif action == "validate":
                result = self._do_validate(agent_path, service_path)
            elif action == "bundle":
                result = self._do_bundle(agent_path, service_path, rapp_id,
                                         publisher, raw_url_base)
            else:
                result = {"status": "error",
                          "summary": f"unknown action: {action}"}
        except Exception as e:
            result = {"status": "error",
                      "summary": f"{type(e).__name__}: {e}"}
        return json.dumps(result)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
