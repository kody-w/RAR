---
name: "rar-kody-w-agent-workbench"
description: "Build, validate, test, and publish single-file RAPP agents. The development companion for the agent.py pattern."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_workbench", "rar_sha256": "3be732c0ccab1272d1d89163183de4ec1d4cd30e80139223bc9cca1384be48a8", "source_kind": "rar-agent", "source_commit": "9f13b84a9addf5c7e95f760297102f02fdadd628", "version": "1.1.3", "author": "RAPP Core Team", "tags": ["devtools", "workbench", "scaffolding", "validation", "testing", "publishing"]}
---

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
