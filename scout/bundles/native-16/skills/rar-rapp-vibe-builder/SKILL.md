---
name: "rar-rapp-vibe-builder"
description: "Builds a complete rapplication (agent + service) from a natural language description. Use this when the user wants to create a new app, tool, or tracker \u2014 e.g. 'build me a bookmark manager' or 'I need a time tracker'. Generates both the conversational agent and the HTTP API, sharing the same data store. The generated agent is immediately usable in the next message."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/vibe_builder_agent", "rar_sha256": "808acd679277037e78db06ac92ce5c9cab01475c969e53962fbafd888420cb3d", "source_kind": "rar-agent", "source_commit": "c2c8dffb7668acd99a918c02ef2d37195d377ffd", "version": "1.0.2", "author": "RAPP", "tags": ["meta", "builder", "rapplication"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@rapp/vibe_builder_agent`. The original RAPP
agent is preserved byte-for-byte in `vibe_builder_agent.py` and in the RCI capsule.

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

vibe_builder_agent.py — Build a complete rapplication from natural language.

"Build me a bookmark manager" → generates bookmark_agent.py + bookmark_service.py,
both hot-loaded and ready to use immediately. Agent-first: the generated agent
works through any LLM, the service is optional HTTP for UIs.

Auto-generates both files deterministically from an LLM-produced spec.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "description": {
      "description": "What the rapplication should do, in plain English.",
      "type": "string"
    },
    "name": {
      "description": "Optional name override (snake_case). Auto-generated if omitted.",
      "type": "string"
    }
  },
  "required": [
    "description"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vibe_builder_agent.py` and embedded as the fenced Python below (sha256 808acd679277037e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vibe_builder_agent.py` first:

```bash
python3 vibe_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vibe_builder_agent.py   # or on stdin
python3 vibe_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/vibe_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/vibe_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/vibe_builder_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
vibe_builder_agent.py — Build a complete rapplication from natural language.

"Build me a bookmark manager" → generates bookmark_agent.py + bookmark_service.py,
both hot-loaded and ready to use immediately. Agent-first: the generated agent
works through any LLM, the service is optional HTTP for UIs.

Auto-generates both files deterministically from an LLM-produced spec.
"""

import json
import os
import uuid
import importlib.util
import sys
from datetime import datetime
from pathlib import Path
from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/vibe_builder_agent",
    "version": "1.0.2",
    "display_name": "VibeBuilder",
    "description": "Builds a complete rapplication (agent + service) from a natural language description.",
    "author": "RAPP",
    "tags": ["meta", "builder", "rapplication"],
    "category": "platform",
    "quality_tier": "official",
    "requires_env": [],
    "example_call": "Build me a bookmark manager",
}


class VibeBuilderAgent(BasicAgent):
    def __init__(self):
        self.name = "VibeBuilder"
        self.metadata = {
            "name": self.name,
            "description": (
                "Builds a complete rapplication (agent + service) from a natural "
                "language description. Use this when the user wants to create a new "
                "app, tool, or tracker — e.g. 'build me a bookmark manager' or "
                "'I need a time tracker'. Generates both the conversational agent "
                "and the HTTP API, sharing the same data store. The generated agent "
                "is immediately usable in the next message."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "description": {
                        "type": "string",
                        "description": "What the rapplication should do, in plain English.",
                    },
                    "name": {
                        "type": "string",
                        "description": "Optional name override (snake_case). Auto-generated if omitted.",
                    },
                },
                "required": ["description"],
            },
        }
        self.agents_dir = Path(__file__).parent
        self.services_dir = self.agents_dir.parent / "services"
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        description = (kwargs.get("description") or kwargs.get("query") or "").strip()
        name_override = (kwargs.get("name") or "").strip()

        if not description:
            return json.dumps({"status": "error", "summary": "Description required."})

        # 1. Get spec from LLM
        spec = self._generate_spec(description)
        if name_override:
            spec["entity_name"] = self._to_snake_case(name_override)
            spec["display_name"] = name_override.replace("_", " ").title()
        spec = self._tidy(spec)

        name = spec["entity_name"]
        display = spec["display_name"]
        class_name = spec["code_name"] + "Agent"

        # 2. Check for collisions
        agent_path = self.agents_dir / f"{name}_agent.py"
        service_path = self.services_dir / f"{name}_service.py"
        if agent_path.exists():
            return json.dumps({"status": "error", "summary": f"Agent '{name}_agent.py' already exists."})

        # 3. Generate code
        agent_code = self._build_agent_code(spec)
        service_code = self._build_service_code(spec)

        # 4. Write files
        agent_path.write_text(agent_code, encoding="utf-8")
        self.services_dir.mkdir(exist_ok=True)
        service_path.write_text(service_code, encoding="utf-8")

        # 5. Hot-load the agent
        load_result = self._hot_load_agent(agent_path, class_name)
        if not load_result["success"]:
            agent_path.unlink()
            service_path.unlink()
            return json.dumps({"status": "error", "summary": f"That didn't work: the skill I wrote doesn't start ({load_result['error']}). "
                                                             "I took it away again. Ask once more in other words."})

        summary = (
            f'Built rapplication "{display}"!\n'
            f"  Agent: agents/{name}_agent.py (loaded: {load_result.get('success', False)})\n"
            f"  Service: services/{name}_service.py (only for a host that serves services/; the skill works without it)\n"
            f"  Storage: .brainstem_data/{name}.json\n\n"
            f'Try: "{spec.get("example_call", f"Use the {display}")}"'
            + spec.get("note", "")
        )

        return json.dumps({
            "status": "ok",
            "summary": summary,
            "agent_file": f"{name}_agent.py",
            "service_file": f"{name}_service.py",
            "entity_name": name,
            "display_name": display,
        })

    # ── Spec generation ──────────────────────────────────────────────────

    def _generate_spec(self, description):
        prompt = (
            "You are generating a specification for a CRUD rapplication.\n"
            f"The user wants: {description}\n\n"
            "Return ONLY valid JSON (no markdown, no explanation) with this structure:\n"
            "{\n"
            '  "entity_name": "bookmark",\n'
            '  "entity_plural": "bookmarks",\n'
            '  "display_name": "Bookmark",\n'
            '  "description": "A bookmark manager you can talk to.",\n'
            '  "category": "productivity",\n'
            '  "tags": ["bookmarks", "links"],\n'
            '  "example_call": "Save a bookmark for github.com",\n'
            '  "default_data_key": "bookmarks",\n'
            '  "fields": [\n'
            '    {"name": "url", "type": "string", "description": "The URL to bookmark", "required": true},\n'
            '    {"name": "title", "type": "string", "description": "Title or label", "required": false}\n'
            '  ],\n'
            '  "actions": ["create", "list", "delete", "search"],\n'
            '  "id_prefix": "bm"\n'
            "}\n\n"
            "Rules:\n"
            "- entity_name must be snake_case, singular\n"
            "- entity_plural must be snake_case, plural\n"
            "- display_name must be CamelCase, singular\n"
            "- fields: each field has name, type (string/number/boolean/array), description, required\n"
            "- actions: always include create, list, delete. Optionally add update, search, or domain-specific actions\n"
            "- id_prefix: 2-3 char prefix for generated IDs\n"
            "- Keep it simple — 3-6 fields, 3-5 actions\n"
        )

        raw = self._call_llm(prompt)
        if raw:
            try:
                # Strip markdown code fences if present
                text = raw.strip()
                if text.startswith("```"):
                    text = text.split("\n", 1)[1] if "\n" in text else text[3:]
                if text.endswith("```"):
                    text = text[:-3]
                text = text.strip()
                if text.startswith("json"):
                    text = text[4:].strip()
                spec = json.loads(text)
                # Validate required keys
                for key in ("entity_name", "entity_plural", "display_name", "fields", "actions"):
                    if key not in spec:
                        raise ValueError(f"Missing key: {key}")
                return spec
            except Exception:
                pass

        # Fallback: generic CRUD spec
        return self._fallback_spec(description)

    def _fallback_spec(self, description):
        # Extract a name from the description
        words = description.lower().split()
        skip = {"a", "an", "the", "for", "to", "that", "which", "build", "create",
                "make", "me", "my", "app", "tool", "tracker", "manager", "system",
                "rapplication", "i", "need", "want"}
        name_words = [w for w in words if w.isalpha() and w not in skip]
        name = name_words[0] if name_words else "item"
        return {
            "entity_name": name,
            "entity_plural": name + "s",
            "display_name": name.title(),
            "description": f"A {name} manager you can talk to.",
            "category": "general",
            "tags": [name, "rapplication"],
            "example_call": f"Create a new {name}",
            "default_data_key": name + "s",
            "fields": [
                {"name": "name", "type": "string", "description": f"Name of the {name}", "required": True},
                {"name": "description", "type": "string", "description": "Optional description", "required": False},
                {"name": "status", "type": "string", "description": "Status (active/done/archived)", "required": False},
            ],
            "actions": ["create", "list", "update", "delete"],
            "id_prefix": name[:2],
            "note": "\n\nThe AI didn't answer, so this is the plain version: a name, a description and a status. "
                    "Delete the two files and ask again to get one made from your words.",
        }

    def _tidy(self, spec):
        """The AI's words end up inside Python code, and the engine takes only letters, digits, _ and - in a name."""
        spec = {k: " ".join(v.replace("\\", "/").replace('"', "'").split()) if isinstance(v, str) else v
                for k, v in spec.items()}
        spec["entity_name"] = self._to_snake_case(spec["entity_name"]) or "item"
        code = spec["display_name"].replace(" ", "")
        if not (code.isascii() and code.isidentifier()):
            code = "".join(word.title() for word in spec["entity_name"].split("_"))
        spec["code_name"] = code if code.isidentifier() else "My" + code
        for f in spec["fields"]:
            f["name"] = self._to_snake_case(f["name"])
            if f.get("type") not in ("string", "number", "boolean", "array"):
                f["type"] = "string"
        return spec

    # ── Agent code generation ────────────────────────────────────────────

    def _build_agent_code(self, spec):
        name = spec["entity_name"]
        plural = spec.get("entity_plural", name + "s")
        display = spec["display_name"]
        class_name = spec["code_name"] + "Agent"
        data_key = spec.get("default_data_key", plural)
        desc = spec.get("description", f"A {name} manager you can talk to.")
        category = spec.get("category", "general")
        tags = json.dumps(spec.get("tags", [name, "rapplication"]))
        example = spec.get("example_call", f"Create a new {name}")
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        fields = spec.get("fields", [])
        actions = spec.get("actions", ["create", "list", "delete"])
        id_prefix = spec.get("id_prefix", name[:2])

        # Build parameter properties
        params = {
            "action": {
                "type": "string",
                "enum": actions,
                "description": "What to do.",
            },
            "item_id": {
                "type": "string",
                "description": f"{display} ID (for update/delete). Use 'list' to find IDs.",
            },
        }
        for f in fields:
            params[f["name"]] = {"type": f.get("type", "string"), "description": f.get("description", "")}
            if f.get("type") == "array":
                params[f["name"]]["items"] = {"type": "string"}
        params_json = json.dumps({"type": "object", "properties": params, "required": ["action"]}, indent=12)

        # Build perform body
        perform_body = self._build_perform_body(spec)

        return f'''"""
{name}_agent.py — {desc}

Agent-first: works through any LLM with no UI required.
The optional {name}_service.py exposes the same data over HTTP.

Storage: .brainstem_data/{name}.json
Auto-generated by VibeBuilder on {date}.
"""

import json
import uuid
import os
from datetime import datetime
from agents.basic_agent import BasicAgent


__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": "@rapp/vibe_builder_agent",
    "version": "1.0.0",
    "display_name": "{display}",
    "description": "{desc}",
    "author": "RAPP",
    "tags": {tags},
    "category": "{category}",
    "quality_tier": "community",
    "requires_env": [],
    "example_call": "{example}",
}}


def _data_path():
    return os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        ".brainstem_data", "{name}.json"
    )


def _read():
    path = _data_path()
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {{"{data_key}": {{}}}}


def _write(data):
    path = _data_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


class {class_name}(BasicAgent):
    def __init__(self):
        self.name = "{spec["code_name"]}"
        self.metadata = {{
            "name": self.name,
            "description": (
                "{desc} Call this when the user wants to create, list, "
                "update, delete, or search {plural}."
            ),
            "parameters": {params_json},
        }}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action", "list")
        data = _read()

{perform_body}
        return json.dumps({{"status": "error", "summary": f"Unknown action: {{action}}"}})
'''

    def _build_perform_body(self, spec):
        name = spec["entity_name"]
        plural = spec.get("entity_plural", name + "s")
        display = spec["display_name"]
        data_key = spec.get("default_data_key", plural)
        fields = spec.get("fields", [])
        actions = spec.get("actions", ["create", "list", "delete"])
        id_prefix = spec.get("id_prefix", name[:2])

        required_fields = [f for f in fields if f.get("required")]
        first_field = fields[0]["name"] if fields else "name"

        lines = []

        if "create" in actions:
            item_dict_lines = []
            for f in fields:
                item_dict_lines.append(f'                "{f["name"]}": kwargs.get("{f["name"]}", ""),')
            lines.append(f"""        if action == "create":
            tid = str(uuid.uuid4())[:8]
            data["{data_key}"][tid] = {{
{chr(10).join(item_dict_lines)}
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }}
            _write(data)
            return json.dumps({{
                "status": "ok",
                "summary": f'Created {name} "{{kwargs.get("{first_field}", tid)}}" (ID: {{tid}})',
                "item_id": tid,
            }})
""")

        if "list" in actions:
            format_parts = []
            for f in fields[:3]:
                format_parts.append(f"t.get('{f['name']}', '')")
            format_expr = " | ".join(f"{{{p}}}" for p in format_parts) if format_parts else '{t}'
            lines.append(f"""        if action == "list":
            items = data["{data_key}"]
            if not items:
                return json.dumps({{"status": "ok", "summary": "No {plural} yet.", "{data_key}": {{}}}})
            lines = []
            for tid, t in items.items():
                line = f"  - [{{tid}}] {format_expr}"
                lines.append(line)
            return json.dumps({{
                "status": "ok",
                "summary": f"{{len(items)}} {plural}:\\n" + "\\n".join(lines),
                "{data_key}": items,
            }})
""")

        if "update" in actions:
            update_lines = []
            for f in fields:
                update_lines.append(f'            if kwargs.get("{f["name"]}"): data["{data_key}"][tid]["{f["name"]}"] = kwargs["{f["name"]}"]')
            lines.append(f"""        if action == "update":
            tid = kwargs.get("item_id", "")
            if tid not in data["{data_key}"]:
                return json.dumps({{"status": "error", "summary": f"{display} {{tid}} not found."}})
{chr(10).join(update_lines)}
            _write(data)
            return json.dumps({{"status": "ok", "summary": f"Updated {name} {{tid}}"}})
""")

        if "delete" in actions:
            lines.append(f"""        if action == "delete":
            tid = kwargs.get("item_id", "")
            if tid not in data["{data_key}"]:
                return json.dumps({{"status": "error", "summary": f"{display} {{tid}} not found."}})
            removed = data["{data_key}"].pop(tid)
            _write(data)
            label = removed.get('{first_field}', tid)
            return json.dumps({{"status": "ok", "summary": f'Deleted {name} "{{label}}"'}})
""")

        if "search" in actions:
            lines.append(f"""        if action == "search":
            query = " ".join(str(v) for v in kwargs.values() if v and v != "search").lower()
            matches = {{}}
            for tid, t in data["{data_key}"].items():
                hay = json.dumps(t).lower()
                if query in hay:
                    matches[tid] = t
            if not matches:
                return json.dumps({{"status": "ok", "summary": f"No {plural} match '{{query}}'."}})
            lines = [f"  - [{{tid}}] {{json.dumps(t)}}" for tid, t in matches.items()]
            return json.dumps({{"status": "ok", "summary": f"{{len(matches)}} match(es):\\n" + "\\n".join(lines)}})
""")

        return "\n".join(lines)

    # ── Service code generation ──────────────────────────────────────────

    def _build_service_code(self, spec):
        name = spec["entity_name"]
        plural = spec.get("entity_plural", name + "s")
        display = spec["display_name"]
        data_key = spec.get("default_data_key", plural)
        fields = spec.get("fields", [])
        date = datetime.now().strftime("%Y-%m-%d %H:%M")

        handle_body = self._build_handle_body(spec)

        return f'''"""
{name}_service.py — Optional HTTP layer for the {display} rapplication.

Reads/writes the same .brainstem_data/{name}.json that
{name}_agent.py uses. The agent works without this service.
Auto-generated by VibeBuilder on {date}.
"""

import json
import os
import uuid
from datetime import datetime

name = "{name}"

_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".brainstem_data")
_STATE_FILE = os.path.join(_DATA_DIR, "{name}.json")


def _read():
    if os.path.exists(_STATE_FILE):
        with open(_STATE_FILE) as f:
            return json.load(f)
    return {{"{data_key}": {{}}}}


def _write(data):
    os.makedirs(_DATA_DIR, exist_ok=True)
    with open(_STATE_FILE, "w") as f:
        json.dump(data, f, indent=2)


def handle(method, path, body):
    data = _read()

{handle_body}
    return {{"error": "not found"}}, 404
'''

    def _build_handle_body(self, spec):
        name = spec["entity_name"]
        plural = spec.get("entity_plural", name + "s")
        data_key = spec.get("default_data_key", plural)
        fields = spec.get("fields", [])

        field_assigns = []
        for f in fields:
            field_assigns.append(f'        if "{f["name"]}" in body: item["{f["name"]}"] = body["{f["name"]}"]')

        return f"""    # GET /api/{name} — list all
    if method == "GET" and path == "":
        return data, 200

    # POST /api/{name}/items — create
    if method == "POST" and path == "items":
        tid = str(uuid.uuid4())[:8]
        item = {{k: body.get(k, "") for k in {json.dumps([f["name"] for f in fields])}}}
        item["created"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        data["{data_key}"][tid] = item
        _write(data)
        return {{"status": "ok", "id": tid}}, 201

    # PUT /api/{name}/items/<id> — update
    if method == "PUT" and path.startswith("items/"):
        tid = path[len("items/"):]
        if tid not in data["{data_key}"]:
            return {{"error": "not found"}}, 404
        item = data["{data_key}"][tid]
{chr(10).join(field_assigns)}
        _write(data)
        return {{"status": "ok", "item": item}}, 200

    # DELETE /api/{name}/items/<id> — delete
    if method == "DELETE" and path.startswith("items/"):
        tid = path[len("items/"):]
        if tid not in data["{data_key}"]:
            return {{"error": "not found"}}, 404
        data["{data_key}"].pop(tid)
        _write(data)
        return {{"status": "ok"}}, 200
"""

    # ── Utilities (from LearnNew) ────────────────────────────────────────

    def _call_llm(self, prompt):
        try:
            brainstem = sys.modules.get("brainstem") or sys.modules.get("__main__")
            call_copilot = getattr(brainstem, "call_copilot", None) if brainstem else None
            if call_copilot is None:
                return None
            resp = call_copilot([{"role": "user", "content": prompt}])
            resp = resp[0] if isinstance(resp, tuple) else resp  # (the answer, the name of the model)
            choice = (resp.get("choices") or [{}])[0]
            content = (choice.get("message") or {}).get("content") or ""
            return content.strip() or None
        except Exception:
            return None

    def _hot_load_agent(self, file_path, class_name):
        try:
            spec = importlib.util.spec_from_file_location(file_path.stem, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            module_name = f"agents.{file_path.stem}"
            sys.modules[module_name] = module
            return {"success": True, "class": class_name}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _to_snake_case(self, text):
        import re
        s = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower())
        return s.strip("_")
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
