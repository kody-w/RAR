---
name: "rar-rapp-vibe-builder"
description: "Builds a complete rapplication (agent + service) from a natural language description. Use this when the user wants to create a new app, tool, or tracker \u2014 e.g. 'build me a bookmark manager' or 'I need a time tracker'. Generates both the conversational agent and the HTTP API, sharing the same data store. The generated agent is immediately usable in the next message."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/vibe_builder_agent", "rar_sha256": "808acd679277037e78db06ac92ce5c9cab01475c969e53962fbafd888420cb3d", "source_kind": "rar-agent", "source_commit": "c2c8dffb7668acd99a918c02ef2d37195d377ffd", "version": "1.0.2", "author": "RAPP", "tags": ["meta", "builder", "rapplication"]}
---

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
