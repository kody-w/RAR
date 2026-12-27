---
name: "rar-rapp-fleet-commander"
description: "Builds new RAR agents from a natural-language spec \u2014 plans, writes pytest tests, generates code via the Copilot CLI, iterates, and publishes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/fleet_commander", "rar_sha256": "2352d839c61457a7cd0d108e56d64814cff7f3dcdabe942d07404063e25016e4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "RAPP", "tags": ["meta", "automation", "fleet", "ci", "tdd", "pipeline"]}
---

FleetCommander — Autonomous agent development pipeline.

Takes a natural-language description and runs the full lifecycle:
plan → write tests → generate code → run tests → iterate → publish.

Uses GitHub Copilot CLI as the LLM backend for code generation.
Designed for batch/fleet operation: queue multiple agent builds
and let them converge independently.

Drop this file into any RAPP brainstem's agents/ directory.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Pipeline stage. 'plan' produces a spec. 'test' writes pytest cases. 'build' generates the agent. 'run' executes tests and iterates. 'publish' pushes to RAR. 'full' runs the entire pipeline end-to-end.",
      "enum": [
        "plan",
        "test",
        "build",
        "run",
        "publish",
        "full"
      ],
      "type": "string"
    },
    "agent_name": {
      "description": "PascalCase name for the agent (auto-generated if omitted).",
      "type": "string"
    },
    "category": {
      "description": "Agent category for the registry.",
      "enum": [
        "general",
        "productivity",
        "sales",
        "support",
        "data",
        "automation",
        "integrations",
        "devtools"
      ],
      "type": "string"
    },
    "namespace": {
      "description": "RAR namespace (default @rapp).",
      "type": "string"
    },
    "plan_json": {
      "description": "JSON plan from a prior 'plan' step (used by build/test).",
      "type": "string"
    },
    "spec": {
      "description": "Natural-language description of the agent to build.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fleet_commander_agent.py` and embedded as the fenced Python below (sha256 2352d839c61457a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fleet_commander_agent.py` first:

```bash
python3 fleet_commander_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fleet_commander_agent.py   # or on stdin
python3 fleet_commander_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/fleet_commander_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fleet_commander_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/fleet_commander/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
FleetCommander — Autonomous agent development pipeline.

Takes a natural-language description and runs the full lifecycle:
plan → write tests → generate code → run tests → iterate → publish.

Uses GitHub Copilot CLI as the LLM backend for code generation.
Designed for batch/fleet operation: queue multiple agent builds
and let them converge independently.

Drop this file into any RAPP brainstem's agents/ directory.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from datetime import datetime
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/fleet_commander",
    "version": "1.0.1",
    "display_name": "FleetCommander",
    "description": (
        "Builds new RAR agents from a natural-language spec \u2014 plans, writes pytest tests, generates code via the Copilot CLI, iterates, and publishes."
    ),
    "author": "RAPP",
    "tags": ["meta", "automation", "fleet", "ci", "tdd", "pipeline"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "action": "full",
            "spec": "An agent that fetches the top stories from Hacker News and summarizes them",
        }
    },
}

_COPILOT_BIN = shutil.which("copilot") or shutil.which("github-copilot-cli")
_MAX_FIX_ITERATIONS = 5


class FleetCommanderAgent(BasicAgent):

    def __init__(self):
        self.name = "FleetCommander"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["plan", "test", "build", "run", "publish", "full"],
                        "description": (
                            "Pipeline stage. 'plan' produces a spec. "
                            "'test' writes pytest cases. 'build' generates the agent. "
                            "'run' executes tests and iterates. 'publish' pushes to RAR. "
                            "'full' runs the entire pipeline end-to-end."
                        ),
                    },
                    "spec": {
                        "type": "string",
                        "description": "Natural-language description of the agent to build.",
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "PascalCase name for the agent (auto-generated if omitted).",
                    },
                    "namespace": {
                        "type": "string",
                        "description": "RAR namespace (default @rapp).",
                    },
                    "category": {
                        "type": "string",
                        "enum": [
                            "general", "productivity", "sales", "support",
                            "data", "automation", "integrations", "devtools",
                        ],
                        "description": "Agent category for the registry.",
                    },
                    "plan_json": {
                        "type": "string",
                        "description": "JSON plan from a prior 'plan' step (used by build/test).",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

        self._agents_dir = self._find_agents_dir()
        self._workspace = None

    # ── routing ──────────────────────────────────────────────────────────

    def perform(self, **kwargs):
        action = kwargs.get("action", "full")
        spec = kwargs.get("spec", "") or kwargs.get("query", "")
        agent_name = kwargs.get("agent_name", "")
        namespace = (kwargs.get("namespace", "") or "rapp").lstrip("@")
        category = kwargs.get("category", "general")
        plan_json = kwargs.get("plan_json", "")

        if not spec and action != "publish":
            return json.dumps({"status": "error", "message": "No spec provided."})

        plan = json.loads(plan_json) if plan_json else None

        if action == "plan":
            return self._plan(spec, agent_name, namespace, category)
        elif action == "test":
            if not plan:
                plan = json.loads(self._plan(spec, agent_name, namespace, category))
            return self._write_tests(plan)
        elif action == "build":
            if not plan:
                plan = json.loads(self._plan(spec, agent_name, namespace, category))
            return self._build_agent(plan)
        elif action == "run":
            if not plan:
                plan = json.loads(self._plan(spec, agent_name, namespace, category))
            return self._run_tests(plan)
        elif action == "publish":
            return self._publish(spec, agent_name, namespace)
        elif action == "full":
            return self._full_pipeline(spec, agent_name, namespace, category)
        else:
            return json.dumps({"status": "error", "message": f"Unknown action: {action}"})

    # ── 1. PLAN ──────────────────────────────────────────────────────────

    def _plan(self, spec, agent_name="", namespace="rapp", category="general"):
        if not agent_name:
            agent_name = self._generate_name(spec)
        agent_name = self._sanitize_name(agent_name)
        snake = self._to_snake(agent_name)
        class_name = f"{agent_name}Agent"
        filename = f"{snake}_agent.py"

        params = self._infer_parameters(spec)
        tags = self._infer_tags(spec)
        imports = self._infer_imports(spec)

        plan = {
            "status": "ok",
            "action": "plan",
            "agent_name": agent_name,
            "class_name": class_name,
            "filename": filename,
            "snake_name": snake,
            "namespace": namespace,
            "category": category,
            "spec": spec,
            "parameters": params,
            "tags": tags,
            "imports": imports,
            "test_filename": f"test_{snake}_agent.py",
        }
        plan["message"] = (
            f"Plan ready: {class_name} ({filename})\n"
            f"Parameters: {', '.join(p['name'] for p in params)}\n"
            f"Tags: {', '.join(tags)}\n"
            f"Next: write tests, then build."
        )
        return json.dumps(plan)

    # ── 2. WRITE TESTS ──────────────────────────────────────────────────

    def _write_tests(self, plan):
        agent_name = plan["agent_name"]
        class_name = plan["class_name"]
        filename = plan["filename"]
        snake = plan["snake_name"]
        params = plan["parameters"]
        spec = plan["spec"]

        param_test_blocks = []
        for p in params:
            pname = p["name"]
            param_test_blocks.append(textwrap.dedent(f"""\
                def test_perform_with_{pname}(agent):
                    result = agent.perform({pname}="test value")
                    data = json.loads(result)
                    assert data["status"] in ("success", "ok"), f"Failed with {pname}: {{data}}"
            """))

        test_code = textwrap.dedent(f'''\
            """Tests for {class_name} — auto-generated by FleetCommander."""

            import json
            import sys
            import os
            import pytest

            sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
            sys.path.insert(0, os.path.dirname(__file__))

            from {snake}_agent import {class_name}


            @pytest.fixture
            def agent():
                return {class_name}()


            def test_instantiation(agent):
                assert agent.name == "{agent_name}"
                assert "description" in agent.metadata
                assert "parameters" in agent.metadata


            def test_metadata_has_required_fields(agent):
                meta = agent.metadata
                assert meta["name"] == "{agent_name}"
                params = meta["parameters"]
                assert params["type"] == "object"
                assert "properties" in params


            def test_has_perform_method(agent):
                assert callable(getattr(agent, "perform", None))


            def test_perform_returns_string(agent):
                result = agent.perform(query="test")
                assert isinstance(result, str), f"perform() returned {{type(result)}}, expected str"


            def test_perform_returns_valid_json(agent):
                result = agent.perform(query="test")
                data = json.loads(result)
                assert "status" in data, "Response missing 'status' field"


            def test_perform_empty_input(agent):
                result = agent.perform()
                assert isinstance(result, str)


            def test_manifest_exists():
                from {snake}_agent import __manifest__
                assert __manifest__["schema"] == "rapp-agent/1.0"
                assert __manifest__["name"].startswith("@")
                assert "version" in __manifest__
                assert "display_name" in __manifest__
                assert "description" in __manifest__
                assert "author" in __manifest__
                assert "tags" in __manifest__
                assert isinstance(__manifest__["tags"], list)


            def test_to_tool(agent):
                tool = agent.to_tool()
                assert tool["type"] == "function"
                assert tool["function"]["name"] == "{agent_name}"
                assert "description" in tool["function"]

        ''')

        for block in param_test_blocks:
            test_code += "\n" + block

        copilot_tests = self._copilot_generate_tests(plan)
        if copilot_tests:
            test_code += "\n# ── Copilot-generated scenario tests ──\n\n" + copilot_tests

        test_path = self._agents_dir / plan["test_filename"]
        test_path.write_text(test_code)

        return json.dumps({
            "status": "ok",
            "action": "test",
            "test_file": str(test_path),
            "test_count": test_code.count("def test_"),
            "message": f"Wrote {test_code.count('def test_')} tests to {plan['test_filename']}",
        })

    def _copilot_generate_tests(self, plan):
        if not _COPILOT_BIN:
            return ""
        try:
            prompt = (
                f"Generate 3 additional pytest test functions for a RAPP agent named "
                f"{plan['class_name']} that: {plan['spec'][:300]}\n\n"
                f"The agent class has a perform(**kwargs) method that returns a JSON string "
                f"with at least a 'status' field.\n"
                f"Parameters: {json.dumps([p['name'] for p in plan['parameters']])}\n\n"
                f"Rules:\n"
                f"- Each test uses a fixture called 'agent' that returns {plan['class_name']}()\n"
                f"- Tests must be self-contained (no network calls, no file I/O)\n"
                f"- Output ONLY the test functions, no imports or fixtures\n"
                f"- Each test name starts with test_\n"
                f"- Parse result with json.loads() and assert on the 'status' field"
            )
            result = subprocess.run(
                [_COPILOT_BIN, "--message", prompt],
                capture_output=True, text=True, timeout=30,
            )
            if result.returncode == 0 and result.stdout.strip():
                body = result.stdout.strip()
                if "```python" in body:
                    body = body.split("```python")[1].split("```")[0]
                elif "```" in body:
                    body = body.split("```")[1].split("```")[0]
                return body.strip()
        except Exception:
            pass
        return ""

    # ── 3. BUILD AGENT ───────────────────────────────────────────────────

    def _build_agent(self, plan):
        perform_body = self._generate_perform_body(plan)
        extra_imports = "\n".join(plan.get("imports", []))
        if extra_imports:
            extra_imports += "\n"

        params_block = self._build_params_block(plan["parameters"])
        safe_desc = plan["spec"].replace('"', '\\"').replace("\n", " ")[:200]
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

        lines = [
            '"""',
            plan["spec"],
            "",
            f"Auto-generated by FleetCommander on {date_str}.",
            "Drop this file into any RAPP brainstem's agents/ directory.",
            '"""',
            "",
            "import json",
        ]
        if extra_imports:
            lines.append(extra_imports.rstrip())
        lines += [
            "try:",
            "    from agents.basic_agent import BasicAgent",
            "except ImportError:",
            "    from basic_agent import BasicAgent",
            "",
            "",
            "__manifest__ = {",
            '    "schema": "rapp-agent/1.0",',
            f'    "name": "@{plan["namespace"]}/{plan["snake_name"]}",',
            '    "version": "1.0.0",',
            f'    "display_name": "{plan["agent_name"]}",',
            f'    "description": "{safe_desc}",',
            f'    "author": "{plan["namespace"]}",',
            f'    "tags": {json.dumps(plan["tags"])},',
            f'    "category": "{plan["category"]}",',
            '    "quality_tier": "community",',
            '    "requires_env": [],',
            '    "dependencies": ["@rapp/basic_agent"],',
            '    "example_call": {"args": {"query": "test"}},',
            "}",
            "",
            "",
            f"class {plan['class_name']}(BasicAgent):",
            "    def __init__(self):",
            f'        self.name = "{plan["agent_name"]}"',
            "        self.metadata = {",
            '            "name": self.name,',
            '            "description": __manifest__["description"],',
            '            "parameters": {',
            '                "type": "object",',
            f'                "properties": {{{params_block}',
            "                },",
            '                "required": [],',
            "            },",
            "        }",
            "        super().__init__(name=self.name, metadata=self.metadata)",
            "",
            "    def perform(self, **kwargs):",
            '        query = kwargs.get("query", "")',
            perform_body,
            "",
            "",
            'if __name__ == "__main__":',
            f"    a = {plan['class_name']}()",
            '    print(a.perform(query="test"))',
            "",
        ]

        code = "\n".join(lines)

        agent_path = self._agents_dir / plan["filename"]
        agent_path.write_text(code)

        return json.dumps({
            "status": "ok",
            "action": "build",
            "agent_file": str(agent_path),
            "class_name": plan["class_name"],
            "message": f"Built {plan['class_name']} → {plan['filename']}",
        })

    def _generate_perform_body(self, plan):
        if _COPILOT_BIN:
            try:
                params_list = ", ".join(p["name"] for p in plan["parameters"])
                prompt = (
                    f"Generate ONLY the body of a perform() method for a Python agent that: "
                    f"{plan['spec'][:400]}\n\n"
                    f"The method signature is: def perform(self, **kwargs)\n"
                    f"Available params via kwargs.get(): {params_list}\n"
                    f"'query' is always available as a local variable.\n\n"
                    f"Rules:\n"
                    f"- Return json.dumps(dict) with at least 'status' field\n"
                    f"- Use kwargs.get('param', '') for each parameter\n"
                    f"- Keep it functional — no placeholders or TODOs\n"
                    f"- No network calls in the default path (mock-friendly)\n"
                    f"- Indent body with 8 spaces (2 levels)\n"
                    f"- Do NOT include the def line"
                )
                result = subprocess.run(
                    [_COPILOT_BIN, "--message", prompt],
                    capture_output=True, text=True, timeout=30,
                )
                if result.returncode == 0 and result.stdout.strip():
                    body = result.stdout.strip()
                    if "```python" in body:
                        body = body.split("```python")[1].split("```")[0]
                    elif "```" in body:
                        body = body.split("```")[1].split("```")[0]
                    lines = body.strip().split("\n")
                    indented = "\n".join(
                        "        " + line.lstrip() if line.strip() else ""
                        for line in lines
                    )
                    if indented.strip():
                        return indented
            except Exception:
                pass

        return textwrap.indent(textwrap.dedent("""\
            if not query:
                return json.dumps({"status": "error", "message": "No query provided."})

            return json.dumps({
                "status": "success",
                "query": query,
                "result": f"Processed by {self.name}: {query}",
            })"""), "        ")

    def _build_params_block(self, params):
        if not params:
            return ""
        lines = []
        for p in params:
            lines.append(
                f'\n                "{p["name"]}": {{'
                f'\n                    "type": "{p.get("type", "string")}",'
                f'\n                    "description": "{p.get("description", p["name"])}"'
                f"\n                }},"
            )
        return "".join(lines)

    # ── 4. RUN TESTS ─────────────────────────────────────────────────────

    def _run_tests(self, plan):
        test_path = self._agents_dir / plan["test_filename"]
        agent_path = self._agents_dir / plan["filename"]

        if not test_path.exists():
            self._write_tests(plan)
        if not agent_path.exists():
            self._build_agent(plan)

        for iteration in range(1, _MAX_FIX_ITERATIONS + 1):
            passed, output = self._execute_pytest(test_path)
            if passed:
                return json.dumps({
                    "status": "ok",
                    "action": "run",
                    "passed": True,
                    "iterations": iteration,
                    "message": f"All tests passed on iteration {iteration}.",
                    "output": output[-2000:],
                })

            fixed = self._attempt_fix(plan, output, iteration)
            if not fixed:
                return json.dumps({
                    "status": "error",
                    "action": "run",
                    "passed": False,
                    "iterations": iteration,
                    "message": f"Tests still failing after {iteration} fix attempts.",
                    "output": output[-2000:],
                })

        return json.dumps({
            "status": "error",
            "action": "run",
            "passed": False,
            "iterations": _MAX_FIX_ITERATIONS,
            "message": f"Exhausted {_MAX_FIX_ITERATIONS} fix iterations.",
        })

    def _execute_pytest(self, test_path):
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", str(test_path), "-v", "--tb=short", "-x"],
                capture_output=True, text=True, timeout=60,
                cwd=str(self._agents_dir),
                env={**os.environ, "LLM_FAKE": "1"},
            )
            output = (result.stdout + "\n" + result.stderr).strip()
            return result.returncode == 0, output
        except subprocess.TimeoutExpired:
            return False, "pytest timed out after 60s"
        except Exception as e:
            return False, f"pytest error: {e}"

    def _attempt_fix(self, plan, test_output, iteration):
        if not _COPILOT_BIN:
            return False

        agent_path = self._agents_dir / plan["filename"]
        if not agent_path.exists():
            return False

        current_code = agent_path.read_text()
        failures = self._extract_failures(test_output)

        prompt = (
            f"Fix this Python RAPP agent so the failing tests pass.\n\n"
            f"CURRENT CODE:\n```python\n{current_code[-3000:]}\n```\n\n"
            f"FAILING TESTS:\n{failures[-1500:]}\n\n"
            f"Rules:\n"
            f"- Return the COMPLETE fixed agent file (not a diff)\n"
            f"- Keep the same class name, agent name, and __manifest__\n"
            f"- perform() must return a JSON string with 'status' field\n"
            f"- Do not add network calls or file I/O\n"
            f"- Fix iteration {iteration}/{_MAX_FIX_ITERATIONS}"
        )
        try:
            result = subprocess.run(
                [_COPILOT_BIN, "--message", prompt],
                capture_output=True, text=True, timeout=45,
            )
            if result.returncode != 0 or not result.stdout.strip():
                return False

            body = result.stdout.strip()
            if "```python" in body:
                body = body.split("```python")[1].split("```")[0]
            elif "```" in body:
                body = body.split("```")[1].split("```")[0]

            body = body.strip()
            if not body or "class " not in body:
                return False

            agent_path.write_text(body)
            return True
        except Exception:
            return False

    def _extract_failures(self, output):
        lines = output.split("\n")
        relevant = []
        capture = False
        for line in lines:
            if "FAILED" in line or "ERROR" in line or "assert" in line.lower():
                capture = True
            if capture:
                relevant.append(line)
            if line.strip() == "" and capture and len(relevant) > 3:
                capture = False
        return "\n".join(relevant) if relevant else output[-1000:]

    # ── 5. PUBLISH ───────────────────────────────────────────────────────

    def _publish(self, spec, agent_name, namespace="rapp"):
        if not agent_name:
            agent_name = self._generate_name(spec)
        snake = self._to_snake(self._sanitize_name(agent_name))
        filename = f"{snake}_agent.py"
        agent_path = self._agents_dir / filename

        if not agent_path.exists():
            return json.dumps({
                "status": "error",
                "message": f"Agent file not found: {filename}. Run 'full' or 'build' first.",
            })

        rar_path = f"agents/@{namespace}/{filename}"

        return json.dumps({
            "status": "ok",
            "action": "publish",
            "filename": filename,
            "namespace": f"@{namespace}",
            "rar_path": rar_path,
            "agent_source": agent_path.read_text(),
            "message": (
                f"Agent ready for RAR.\n"
                f"  Path: {rar_path}\n"
                f"  Submit via PR to https://github.com/kody-w/RAR\n"
                f"  Or open an issue with the code at "
                f"https://github.com/kody-w/RAR/issues/new"
            ),
        })

    # ── 6. FULL PIPELINE ─────────────────────────────────────────────────

    def _full_pipeline(self, spec, agent_name="", namespace="rapp", category="general"):
        steps = []

        # Plan
        plan_result = self._plan(spec, agent_name, namespace, category)
        plan = json.loads(plan_result)
        if plan.get("status") != "ok":
            return plan_result
        steps.append({"step": "plan", "status": "ok"})

        # Write tests
        test_result = json.loads(self._write_tests(plan))
        steps.append({"step": "test", "status": test_result.get("status", "error")})

        # Build agent
        build_result = json.loads(self._build_agent(plan))
        steps.append({"step": "build", "status": build_result.get("status", "error")})

        # Run tests and iterate
        run_result = json.loads(self._run_tests(plan))
        steps.append({
            "step": "run",
            "status": "ok" if run_result.get("passed") else "error",
            "iterations": run_result.get("iterations", 0),
        })

        passed = run_result.get("passed", False)

        # Clean up test file
        test_path = self._agents_dir / plan["test_filename"]
        if test_path.exists():
            test_path.unlink()

        result = {
            "status": "ok" if passed else "error",
            "action": "full",
            "agent_name": plan["agent_name"],
            "filename": plan["filename"],
            "class_name": plan["class_name"],
            "passed": passed,
            "steps": steps,
            "data_slush": {
                "agent_name": plan["agent_name"],
                "filename": plan["filename"],
                "passed": passed,
            },
        }

        if passed:
            result["message"] = (
                f"Pipeline complete. {plan['class_name']} built and all tests passed.\n"
                f"Agent saved to agents/{plan['filename']}.\n"
                f"Ready to use — it will auto-load on next request."
            )
        else:
            result["message"] = (
                f"Pipeline finished but tests did not pass after "
                f"{run_result.get('iterations', 0)} iterations.\n"
                f"Agent saved to agents/{plan['filename']} — may need manual fixes.\n"
                f"Last output: {run_result.get('output', '')[-500:]}"
            )

        return json.dumps(result)

    # ── helpers ──────────────────────────────────────────────────────────

    def _find_agents_dir(self):
        here = Path(__file__).resolve().parent
        if here.name == "agents":
            return here
        candidate = here / "agents"
        if candidate.is_dir():
            return candidate
        return here

    def _generate_name(self, spec):
        if _COPILOT_BIN:
            try:
                result = subprocess.run(
                    [
                        _COPILOT_BIN, "--message",
                        f"Generate a short 1-2 word PascalCase name for an agent that: "
                        f"{spec[:200]}. Reply with ONLY the name, nothing else.",
                    ],
                    capture_output=True, text=True, timeout=10,
                )
                if result.returncode == 0 and result.stdout.strip():
                    name = re.sub(r"[^a-zA-Z]", "", result.stdout.strip().split("\n")[0])
                    if name and len(name) <= 30:
                        return name
            except Exception:
                pass

        words = spec.lower().split()
        stop = {
            "that", "this", "with", "from", "agent", "create", "make",
            "want", "should", "would", "could", "learn", "build", "about",
            "which", "their", "your", "they", "will", "does", "have",
            "into", "also", "been", "each", "when", "what", "some",
        }
        keywords = [w for w in words if len(w) > 3 and w not in stop]
        if keywords:
            return "".join(w.capitalize() for w in keywords[:2])
        return "Custom"

    def _sanitize_name(self, name):
        name = re.sub(r"[^a-zA-Z0-9]", "", name)
        if name and not name[0].isalpha():
            name = "Agent" + name
        if name:
            name = name[0].upper() + name[1:]
        return name or "Custom"

    def _to_snake(self, name):
        s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
        return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()

    def _infer_parameters(self, spec):
        params = [{"name": "query", "type": "string", "description": "The user's request or input."}]
        lower = spec.lower()
        if any(w in lower for w in ["url", "link", "website", "page", "fetch"]):
            params.append({"name": "url", "type": "string", "description": "URL to access."})
        if any(w in lower for w in ["file", "read", "write", "path"]):
            params.append({"name": "path", "type": "string", "description": "File or directory path."})
        if any(w in lower for w in ["number", "count", "limit", "top", "max"]):
            params.append({"name": "count", "type": "integer", "description": "Number of results."})
        if any(w in lower for w in ["format", "output", "style"]):
            params.append({"name": "format", "type": "string", "description": "Output format."})
        return params

    def _infer_tags(self, spec):
        tags = []
        lower = spec.lower()
        tag_map = {
            "weather": "weather", "api": "api", "web": "web", "fetch": "web",
            "file": "filesystem", "data": "data", "search": "search",
            "email": "email", "database": "database", "sql": "database",
            "news": "news", "schedule": "scheduling", "summarize": "nlp",
            "translate": "nlp", "monitor": "monitoring", "slack": "messaging",
            "stock": "finance", "price": "finance", "image": "media",
            "github": "devtools", "git": "devtools", "deploy": "devops",
        }
        for keyword, tag in tag_map.items():
            if keyword in lower and tag not in tags:
                tags.append(tag)
        return tags or ["custom"]

    def _infer_imports(self, spec):
        imports = []
        lower = spec.lower()
        import_map = {
            ("http", "api", "fetch", "url", "web", "request"): "import urllib.request",
            ("html", "scrape", "parse"): "from bs4 import BeautifulSoup",
            ("csv", "spreadsheet"): "import csv",
            ("datetime", "date", "time", "timestamp"): "from datetime import datetime",
            ("regex", "pattern", "match"): "import re",
            ("file", "read", "write", "path"): "from pathlib import Path",
            ("random", "shuffle", "choice"): "import random",
            ("environment", "env"): "import os",
            ("subprocess", "command", "shell", "cli"): "import subprocess",
        }
        for keywords, stmt in import_map.items():
            if any(kw in lower for kw in keywords):
                if stmt not in imports:
                    imports.append(stmt)
        return imports


if __name__ == "__main__":
    a = FleetCommanderAgent()
    print(a.perform(
        action="plan",
        spec="An agent that fetches top Hacker News stories and summarizes them",
    ))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
