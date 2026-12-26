---
name: "rar-kody-w-agent-workbench"
description: "Build, validate, test, and publish single-file RAPP agents. The development companion for the agent.py pattern."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_workbench", "rar_sha256": "3be732c0ccab1272d1d89163183de4ec1d4cd30e80139223bc9cca1384be48a8", "source_kind": "rar-agent", "source_commit": "9f13b84a9addf5c7e95f760297102f02fdadd628", "version": "1.1.3", "author": "RAPP Core Team", "tags": ["devtools", "workbench", "scaffolding", "validation", "testing", "publishing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/agent_workbench`. The original RAPP
agent is preserved byte-for-byte in `agent_workbench_agent.py` and in the RCI capsule.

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

Agent Workbench — Build, validate, test, and iterate on single-file RAPP agents.

The workbench is the development environment for the single-file agent pattern.
It understands the RAPP conventions — __manifest__, BasicAgent, perform() — and
helps you go from blank file to published agent without leaving the brainstem.

Workflow:
  1. scaffold  — Generate a new agent.py from a template
  2. validate  — Check manifest, syntax, required fields, naming conventions
  3. dry_run   — Execute perform() in a sandboxed context and show the result
  4. diff      — Compare local agent against the published registry version
  5. publish   — Submit the agent to RAPP via Issues-as-API

The workbench enforces the RAPP Constitution: single file, no secrets,
no network in __init__, readable code, declared env vars. It catches
problems before they reach the registry.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "scaffold: generate new agent from template, validate: check agent file against Constitution, dry_run: execute perform() in sandbox, diff: compare local vs published, publish: submit to RAPP",
      "enum": [
        "scaffold",
        "validate",
        "dry_run",
        "diff",
        "publish"
      ],
      "type": "string"
    },
    "agent_path": {
      "description": "Path to the agent .py file (for validate/dry_run/diff/publish)",
      "type": "string"
    },
    "author": {
      "description": "Author name",
      "type": "string"
    },
    "display_name": {
      "description": "Human-readable agent name",
      "type": "string"
    },
    "dry_run_kwargs": {
      "description": "kwargs to pass to perform() during dry_run",
      "type": "object"
    },
    "publisher": {
      "description": "Your @publisher namespace (e.g. 'kody')",
      "type": "string"
    },
    "slug": {
      "description": "Agent slug in snake_case (e.g. 'my_agent')",
      "type": "string"
    },
    "template": {
      "description": "Template to use for scaffold action",
      "enum": [
        "blank",
        "api"
      ],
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_workbench_agent.py` and embedded as the fenced Python below (sha256 3be732c0ccab1272…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_workbench_agent.py` first:

```bash
python3 agent_workbench_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_workbench_agent.py   # or on stdin
python3 agent_workbench_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/agent_workbench_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_workbench_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/agent_workbench/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Workbench — Build, validate, test, and iterate on single-file RAPP agents.

The workbench is the development environment for the single-file agent pattern.
It understands the RAPP conventions — __manifest__, BasicAgent, perform() — and
helps you go from blank file to published agent without leaving the brainstem.

Workflow:
  1. scaffold  — Generate a new agent.py from a template
  2. validate  — Check manifest, syntax, required fields, naming conventions
  3. dry_run   — Execute perform() in a sandboxed context and show the result
  4. diff      — Compare local agent against the published registry version
  5. publish   — Submit the agent to RAPP via Issues-as-API

The workbench enforces the RAPP Constitution: single file, no secrets,
no network in __init__, readable code, declared env vars. It catches
problems before they reach the registry.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/agent_workbench",
    "version": "1.1.3",
    "display_name": "Agent Workbench",
    "description": "Scaffolds, validates, dry-runs, diffs, and publishes single-file RAPP agents against the registry via GitHub Issues-as-API.",
    "author": "RAPP Core Team",
    "tags": ["devtools", "workbench", "scaffolding", "validation", "testing", "publishing"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from agents.basic_agent import BasicAgent
import ast
import json
import logging
import os
import re
import textwrap
import traceback
from pathlib import Path

logger = logging.getLogger(__name__)

# Optional brainstem integrations
try:
    from utils.storage_factory import get_storage_manager
    _HAS_STORAGE = True
except ImportError:
    _HAS_STORAGE = False


# ══════════════════════════════════════════════════════════════════
# Templates
# ══════════════════════════════════════════════════════════════════

TEMPLATES = {
    "blank": textwrap.dedent('''\
        """
        {display_name} — One-line description here.

        Longer explanation of what this agent does, how to use it,
        and any configuration it needs.
        """

        __manifest__ = {{
            "schema": "rapp-agent/1.0",
            "name": "@{publisher}/{slug}",
            "version": "0.1.0",
            "display_name": "{display_name}",
            "description": "One-line description here.",
            "author": "{author}",
            "tags": [],
            "category": "general",
            "quality_tier": "experimental",
            "requires_env": [],
            "dependencies": ["@rapp/basic_agent"],
        }}

        try:
            from agents.basic_agent import BasicAgent
        except ModuleNotFoundError:
            class BasicAgent:
                def __init__(self, name, metadata):
                    self.name = name
                    self.metadata = metadata


        class {class_name}(BasicAgent):
            def __init__(self):
                self.name = "{class_name}"
                self.metadata = {{
                    "name": self.name,
                    "display_name": "{display_name}",
                    "description": __manifest__["description"],
                    "parameters": {{
                        "type": "object",
                        "properties": {{
                            "task": {{
                                "type": "string",
                                "description": "What to do"
                            }}
                        }},
                        "required": ["task"]
                    }}
                }}
                super().__init__(self.name, self.metadata)

            def perform(self, **kwargs):
                task = kwargs.get("task", "")
                return f"{{self.name}} received: {{task}}"
    '''),

    "api": textwrap.dedent('''\
        """
        {display_name} — Connects to an external API.

        Requires: {env_var} environment variable.
        """

        __manifest__ = {{
            "schema": "rapp-agent/1.0",
            "name": "@{publisher}/{slug}",
            "version": "0.1.0",
            "display_name": "{display_name}",
            "description": "Connects to an external API.",
            "author": "{author}",
            "tags": ["integrations"],
            "category": "integrations",
            "quality_tier": "experimental",
            "requires_env": ["{env_var}"],
            "dependencies": ["@rapp/basic_agent"],
        }}

        import os
        import urllib.request
        import json
        try:
            from agents.basic_agent import BasicAgent
        except ModuleNotFoundError:
            class BasicAgent:
                def __init__(self, name, metadata):
                    self.name = name
                    self.metadata = metadata


        class {class_name}(BasicAgent):
            def __init__(self):
                self.name = "{class_name}"
                self.metadata = {{
                    "name": self.name,
                    "display_name": "{display_name}",
                    "description": __manifest__["description"],
                    "parameters": {{
                        "type": "object",
                        "properties": {{
                            "query": {{
                                "type": "string",
                                "description": "Query to send to the API"
                            }}
                        }},
                        "required": ["query"]
                    }}
                }}
                super().__init__(self.name, self.metadata)

            def perform(self, **kwargs):
                api_key = os.environ.get("{env_var}")
                if not api_key:
                    return "Error: {env_var} not set. Add it to your .env file."

                query = kwargs.get("query", "")
                # TODO: Replace with your actual API endpoint
                return f"{{self.name}} would query: {{query}}"
    '''),
}


# ══════════════════════════════════════════════════════════════════
# Validation rules (derived from CONSTITUTION.md)
# ══════════════════════════════════════════════════════════════════

REQUIRED_MANIFEST_FIELDS = [
    "schema", "name", "version", "display_name",
    "description", "author", "tags", "category",
]

VALID_CATEGORIES = {"core", "pipeline", "integrations", "productivity", "devtools", "general"}
VALID_TIERS = {"official", "verified", "community", "experimental"}
SUBMITTABLE_TIERS = {"community", "experimental"}


class AgentWorkbenchAgent(BasicAgent):
    """
    Agent Workbench — the development companion for building RAPP agents.

    Actions:
      scaffold  — Generate a new agent from a template
      validate  — Deep validation of an agent file against the Constitution
      dry_run   — Execute perform() in isolation and report the result
      diff      — Compare local vs. published version
      publish   — Submit to RAPP via Issues-as-API
    """

    def __init__(self):
        self.name = "AgentWorkbench"
        self.metadata = {
            "name": self.name,
            "description": (
                "Build, validate, test, and publish single-file RAPP agents. "
                "The development companion for the agent.py pattern."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["scaffold", "validate", "dry_run", "diff", "publish"],
                        "description": (
                            "scaffold: generate new agent from template, "
                            "validate: check agent file against Constitution, "
                            "dry_run: execute perform() in sandbox, "
                            "diff: compare local vs published, "
                            "publish: submit to RAPP"
                        )
                    },
                    "agent_path": {
                        "type": "string",
                        "description": "Path to the agent .py file (for validate/dry_run/diff/publish)"
                    },
                    "template": {
                        "type": "string",
                        "enum": ["blank", "api"],
                        "description": "Template to use for scaffold action"
                    },
                    "publisher": {
                        "type": "string",
                        "description": "Your @publisher namespace (e.g. 'kody')"
                    },
                    "slug": {
                        "type": "string",
                        "description": "Agent slug in snake_case (e.g. 'my_agent')"
                    },
                    "display_name": {
                        "type": "string",
                        "description": "Human-readable agent name"
                    },
                    "author": {
                        "type": "string",
                        "description": "Author name"
                    },
                    "dry_run_kwargs": {
                        "type": "object",
                        "description": "kwargs to pass to perform() during dry_run"
                    },
                },
                "required": ["action"]
            }
        }
        super().__init__(self.name, self.metadata)

    # ──────────────────────────────────────────────────────────
    # Dispatcher
    # ──────────────────────────────────────────────────────────

    def perform(self, **kwargs):
        action = kwargs.get("action", "")
        dispatch = {
            "scaffold": self._scaffold,
            "validate": self._validate,
            "dry_run": self._dry_run,
            "diff": self._diff,
            "publish": self._publish,
        }
        handler = dispatch.get(action)
        if not handler:
            return (
                f"Unknown action '{action}'. "
                f"Valid: {', '.join(dispatch.keys())}"
            )
        return handler(**kwargs)

    # ──────────────────────────────────────────────────────────
    # scaffold
    # ──────────────────────────────────────────────────────────

    def _scaffold(self, **kwargs):
        template_key = kwargs.get("template", "blank")
        publisher = kwargs.get("publisher", "your-username").lstrip("@")
        slug = kwargs.get("slug", "my_agent")
        display_name = kwargs.get("display_name", slug.replace("_", " ").title())
        author = kwargs.get("author", publisher)

        template = TEMPLATES.get(template_key)
        if not template:
            return f"Unknown template '{template_key}'. Available: {', '.join(TEMPLATES.keys())}"

        # Derive class name from slug
        class_name = "".join(w.capitalize() for w in slug.split("_")) + "Agent"

        code = template.format(
            publisher=publisher,
            slug=slug,
            display_name=display_name,
            class_name=class_name,
            author=author,
            env_var=f"{slug.upper()}_API_KEY",
        )

        # Write to the conventional path
        agents_dir = Path("agents") / f"@{publisher}"
        agents_dir.mkdir(parents=True, exist_ok=True)
        file_path = agents_dir / f"{slug}.py"

        if file_path.exists():
            return (
                f"File already exists: {file_path}\n"
                f"Use 'validate' to check the existing file, or choose a different slug."
            )

        file_path.write_text(code)

        return (
            f"Scaffolded new agent: {file_path}\n"
            f"  Name: @{publisher}/{slug}\n"
            f"  Class: {class_name}\n"
            f"  Template: {template_key}\n\n"
            f"Next steps:\n"
            f"  1. Edit the docstring and description\n"
            f"  2. Implement perform() with your logic\n"
            f"  3. Run: workbench validate agent_path={file_path}\n"
            f"  4. Run: workbench dry_run agent_path={file_path}\n"
            f"  5. Run: workbench publish agent_path={file_path}"
        )

    # ──────────────────────────────────────────────────────────
    # validate
    # ──────────────────────────────────────────────────────────

    def _validate(self, **kwargs):
        path = self._resolve_path(kwargs.get("agent_path", ""))
        if not path:
            return "Error: agent_path is required for validate"
        if not path.exists():
            return f"File not found: {path}"

        code = path.read_text()
        errors = []
        warnings = []

        # 1. Syntax check
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return f"SYNTAX ERROR at line {e.lineno}: {e.msg}\n\nFix this before anything else."

        # 2. Extract manifest
        manifest = self._extract_manifest(tree)
        if manifest is None:
            errors.append("No __manifest__ dict found. Every agent needs one.")
        else:
            # 3. Required fields
            for field in REQUIRED_MANIFEST_FIELDS:
                if field not in manifest:
                    errors.append(f"Missing required manifest field: {field}")

            # 4. Name format
            name = manifest.get("name", "")
            if not name.startswith("@") or "/" not in name:
                errors.append(f"Invalid name '{name}' — must be @publisher/slug")
            else:
                parts = name.split("/")
                slug_part = parts[1] if len(parts) > 1 else ""
                if slug_part != slug_part.lower() or "-" in slug_part:
                    warnings.append(
                        f"Slug '{slug_part}' should use snake_case "
                        f"(e.g. '{slug_part.lower().replace('-', '_')}')"
                    )
                # Check name matches file path
                expected_slug = path.stem
                if slug_part and slug_part != expected_slug:
                    warnings.append(
                        f"Manifest name slug '{slug_part}' doesn't match "
                        f"filename '{expected_slug}'"
                    )

            # 5. Version
            version = manifest.get("version", "")
            v_parts = version.split(".")
            if len(v_parts) != 3 or not all(p.isdigit() for p in v_parts):
                errors.append(f"Invalid version '{version}' — must be semver (e.g. 1.0.0)")

            # 6. Category
            cat = manifest.get("category", "")
            if cat and cat not in VALID_CATEGORIES:
                warnings.append(
                    f"Unknown category '{cat}'. "
                    f"Standard: {', '.join(sorted(VALID_CATEGORIES))}"
                )

            # 7. Tier
            tier = manifest.get("quality_tier", "community")
            if tier not in VALID_TIERS:
                errors.append(f"Invalid quality_tier '{tier}'")
            elif tier not in SUBMITTABLE_TIERS:
                warnings.append(
                    f"Tier '{tier}' can only be assigned by maintainers. "
                    f"Use 'community' or 'experimental' for submissions."
                )

            # 8. Tags
            tags = manifest.get("tags", [])
            if not isinstance(tags, list):
                errors.append("tags must be a list")
            elif not tags:
                warnings.append("Empty tags — add keywords so people can find your agent")

        # 5. Class check
        has_basic_agent = False
        has_perform = False
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for base in node.bases:
                    base_name = ""
                    if isinstance(base, ast.Name):
                        base_name = base.id
                    elif isinstance(base, ast.Attribute):
                        base_name = base.attr
                    if base_name == "BasicAgent":
                        has_basic_agent = True
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        if item.name == "perform":
                            has_perform = True
                            if isinstance(item, ast.AsyncFunctionDef):
                                errors.append("perform() is async — a Brainstem doesn't wait for it; write `def perform`")

        if not has_basic_agent:
            errors.append("No class inheriting BasicAgent found")
        if not has_perform:
            errors.append("No perform() method found")

        # 6. Security checks
        if self._has_hardcoded_secrets(code):
            errors.append("Possible hardcoded secret detected — use requires_env + os.environ.get()")

        if self._has_network_in_init(tree):
            warnings.append("Network call in __init__ — the Constitution says keep constructors fast")

        # 7. Docstring
        docstring = ast.get_docstring(tree)
        if not docstring:
            warnings.append("No module docstring — this serves as the agent's README")

        # Format report
        lines = [f"Validation: {path.name}", "=" * 50]
        if errors:
            lines.append(f"\n{len(errors)} ERROR(S):")
            for e in errors:
                lines.append(f"  x {e}")
        if warnings:
            lines.append(f"\n{len(warnings)} WARNING(S):")
            for w in warnings:
                lines.append(f"  ! {w}")
        if not errors and not warnings:
            lines.append("\nAll clear. This agent is ready to publish.")
        elif not errors:
            lines.append("\nNo errors — warnings are suggestions, not blockers.")
        else:
            lines.append("\nFix errors before publishing.")

        return "\n".join(lines)

    # ──────────────────────────────────────────────────────────
    # dry_run
    # ──────────────────────────────────────────────────────────

    def _dry_run(self, **kwargs):
        path = self._resolve_path(kwargs.get("agent_path", ""))
        if not path:
            return "Error: agent_path is required for dry_run"
        if not path.exists():
            return f"File not found: {path}"

        run_kwargs = kwargs.get("dry_run_kwargs", {"task": "hello world"})

        code = path.read_text()
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return f"Syntax error: {e}"

        # Find the class name
        class_name = None
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for base in node.bases:
                    name = ""
                    if isinstance(base, ast.Name):
                        name = base.id
                    elif isinstance(base, ast.Attribute):
                        name = base.attr
                    if name == "BasicAgent":
                        class_name = node.name
                        break

        if not class_name:
            return "No BasicAgent subclass found — cannot dry_run"

        # Execute in isolated namespace
        namespace = {}
        try:
            # Provide a BasicAgent stub
            exec(
                "class BasicAgent:\n"
                "    def __init__(self, *a, **kw): pass\n",
                namespace
            )
            exec(compile(tree, str(path), "exec"), namespace)
        except Exception as e:
            return f"Import error: {type(e).__name__}: {e}\n{traceback.format_exc()}"

        agent_cls = namespace.get(class_name)
        if not agent_cls:
            return f"Class {class_name} not found after exec"

        try:
            instance = agent_cls()
            result = instance.perform(**run_kwargs)
            # Handle both sync and async perform
            if hasattr(result, "__await__"):
                import asyncio
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(1) as pool:  # its own thread: here a loop may be running already
                    result = pool.submit(asyncio.run, result).result()
        except Exception as e:
            return (
                f"Runtime error in perform():\n"
                f"  {type(e).__name__}: {e}\n\n"
                f"{traceback.format_exc()}"
            )

        return (
            f"Dry run: {path.name}\n"
            f"  kwargs: {json.dumps(run_kwargs)}\n"
            f"  result: {result}"
        )

    # ──────────────────────────────────────────────────────────
    # diff
    # ──────────────────────────────────────────────────────────

    def _diff(self, **kwargs):
        path = self._resolve_path(kwargs.get("agent_path", ""))
        if not path:
            return "Error: agent_path is required for diff"
        if not path.exists():
            return f"File not found: {path}"

        code = path.read_text()
        manifest = self._extract_manifest(ast.parse(code))
        if not manifest:
            return "No __manifest__ found — cannot determine registry name"

        name = manifest.get("name", "")
        if not name.startswith("@"):
            return f"Invalid name: {name}"

        # Fetch published version from RAPP registry
        parts = name.split("/")
        publisher = parts[0]
        slug = parts[1] if len(parts) > 1 else ""
        raw_url = (
            f"https://raw.githubusercontent.com/kody-w/RAR/main/"
            f"agents/{publisher}/{slug}.py"
        )

        try:
            import urllib.request
            req = urllib.request.Request(raw_url)
            token = os.environ.get("GITHUB_TOKEN", "")
            if token:
                req.add_header("Authorization", f"token {token}")
            with urllib.request.urlopen(req, timeout=10) as resp:
                published = resp.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return f"Agent {name} not found in the registry — this is a new agent."
            return f"Failed to fetch published version: {e}"
        except Exception as e:
            return f"Network error: {e}"

        # Compare
        local_lines = code.splitlines()
        published_lines = published.splitlines()

        if local_lines == published_lines:
            return f"No differences — local matches published version of {name}"

        # Simple line diff
        local_manifest = manifest
        pub_manifest = self._extract_manifest(ast.parse(published))

        diffs = []
        if pub_manifest and local_manifest:
            old_v = pub_manifest.get("version", "?")
            new_v = local_manifest.get("version", "?")
            if old_v == new_v:
                diffs.append(f"WARNING: Version unchanged ({old_v}). Bump before publishing.")
            else:
                diffs.append(f"Version: {old_v} -> {new_v}")

        diffs.append(f"Published: {len(published_lines)} lines")
        diffs.append(f"Local:     {len(local_lines)} lines")
        diffs.append(f"Delta:     {len(local_lines) - len(published_lines):+d} lines")

        return f"Diff: {name}\n" + "\n".join(f"  {d}" for d in diffs)

    # ──────────────────────────────────────────────────────────
    # publish
    # ──────────────────────────────────────────────────────────

    def _publish(self, **kwargs):
        path = self._resolve_path(kwargs.get("agent_path", ""))
        if not path:
            return "Error: agent_path is required for publish"
        if not path.exists():
            return f"File not found: {path}"

        # Validate first
        validation = self._validate(**kwargs)
        if "ERROR" in validation:
            return f"Cannot publish — fix errors first:\n\n{validation}"

        code = path.read_text()
        manifest = self._extract_manifest(ast.parse(code))
        name = manifest.get("name", "unknown")

        # Build the Issues-as-API payload
        payload = {
            "action": "submit_agent",
            "payload": {
                "code": code
            }
        }

        token = os.environ.get("GITHUB_TOKEN", "")
        if not token:
            return (
                "No GITHUB_TOKEN found. To publish:\n"
                "  1. Set GITHUB_TOKEN in your environment, or\n"
                "  2. Copy this payload and create a GitHub Issue manually:\n\n"
                f"```json\n{json.dumps(payload, indent=2)}\n```"
            )

        # Create the issue via GitHub API
        try:
            import urllib.request
            issue_data = json.dumps({
                "title": f"[submit] {name} v{manifest.get('version', '?')}",
                "body": f"```json\n{json.dumps(payload, indent=2)}\n```",
                "labels": ["agent-submission"],
            }).encode()

            req = urllib.request.Request(
                "https://api.github.com/repos/kody-w/RAR/issues",
                data=issue_data,
                headers={
                    "Authorization": f"token {token}",
                    "Accept": "application/vnd.github.v3+json",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read())
                issue_url = result.get("html_url", "")
        except Exception as e:
            return f"Failed to create submission issue: {e}"

        return (
            f"Submitted: {name} v{manifest.get('version', '?')}\n"
            f"Issue: {issue_url}\n\n"
            f"The RAPP automation pipeline will validate and merge your agent. "
            f"Watch the issue for status updates."
        )

    # ──────────────────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────────────────

    def _resolve_path(self, raw: str) -> Path | None:
        if not raw:
            return None
        p = Path(raw)
        if p.is_absolute():
            return p
        return Path.cwd() / p

    def _extract_manifest(self, tree: ast.AST) -> dict | None:
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == "__manifest__":
                        try:
                            return ast.literal_eval(node.value)
                        except (ValueError, TypeError):
                            return None
        return None

    def _has_hardcoded_secrets(self, code: str) -> bool:
        patterns = [
            r'(?:api[_-]?key|token|secret|password)\s*=\s*["\'][^"\']{8,}["\']',
            r'Bearer\s+[A-Za-z0-9\-._~+/]+=*',
            r'sk-[A-Za-z0-9]{20,}',
        ]
        for pattern in patterns:
            if re.search(pattern, code, re.IGNORECASE):
                return True
        return False

    def _has_network_in_init(self, tree: ast.AST) -> bool:
        network_calls = {"urlopen", "request", "get", "post", "fetch", "connect"}
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        if item.name == "__init__":
                            for child in ast.walk(item):
                                if isinstance(child, ast.Call):
                                    func = child.func
                                    name = ""
                                    if isinstance(func, ast.Name):
                                        name = func.id
                                    elif isinstance(func, ast.Attribute):
                                        name = func.attr
                                    if name in network_calls:
                                        return True
        return False
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
