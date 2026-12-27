---
name: "rappstore-kody-w-project-tracker-singleton"
description: "Local-first tracker for a portfolio of AI-agent projects and their MVP statements. Speaks the aibast-agents-library project-tracker web tool's native JSON (projectTrackerData) so data round-trips via its JSON import/export. Add/update projects, set the MVP use case/description/timeline, register agents, and export a file ready to merge-import into the web tool. Data stays on this device \u2014 never in a repo or egg."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/project-tracker-singleton", "rar_sha256": "b6270faf10379411b7a0065a91b571299bbb3f9a8c6072d041f24580c70d7e7c", "source_kind": "federated-rapplication", "source_commit": null, "author": "kody-w", "tags": ["project", "tracker", "portfolio", "mvp", "local-first", "aibast", "rapplication"]}
---

project_tracker_agent.py — Local-first project & agent portfolio tracker.

A headless, drop-in RAPP agent that manages a portfolio of AI-agent
opportunities in the EXACT data shape of the aibast-agents-library
"local-first project tracker" web tool:

    microsoft.github.io/aibast-agents-library/tools/localfirst_project_tracker_tool.html

Whatever this agent writes exports and imports straight into that tool's
"Merge Import Data (JSON)" (and vice-versa) because it speaks the tool's native
`projectTrackerData` schema:

    appData = {
      "projects": [ { id, customerName, status, type, description, stakeholders,
                      competingSolution, contractDetails, agents:[names], notes,
                      mvpUseCase, mvpDescription, mvpTimeline,
                      createdDate, updatedDate } ],
      "agents":   { "builtin": [ {name, description, category, status} ],
                    "custom":  [ ... ] },
      "timeline": [ { date, title, description } ]
    }

Local-first: the portfolio lives on THIS device at
    $PROJECT_TRACKER_DIR  or  $RAPP_HOME/project-tracker  or  ~/.rapp/project-tracker
as projectTrackerData.json. It is deliberately kept OUTSIDE any twin workspace,
so packing this twin into an .egg carries the *engine*, never the *portfolio*
(which may hold customer data). Nothing here writes customer data into a repo.

Drop into any brainstem's agents/ dir; the next /chat request exposes a
`ProjectTracker` tool. Stdlib + BasicAgent only — no network, no extra deps.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "add_project",
        "update_project",
        "set_mvp",
        "attach_agents",
        "add_agent",
        "list_projects",
        "get_project",
        "stats",
        "export_tracker",
        "import_tracker"
      ],
      "type": "string"
    },
    "agent_category": {
      "description": "Custom agent category (add_agent). Default 'other'.",
      "enum": [
        "contract",
        "analysis",
        "workflow",
        "integration",
        "other"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Custom agent description (add_agent).",
      "type": "string"
    },
    "agent_name": {
      "description": "Custom agent name (add_agent).",
      "type": "string"
    },
    "agent_status": {
      "description": "Custom agent status (add_agent). Default 'new'.",
      "enum": [
        "existing",
        "new",
        "required"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Agent names to attach to the project (attach_agents / add_project).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "competing_solution": {
      "description": "Competing solution (e.g. Google/AWS).",
      "type": "string"
    },
    "contract_details": {
      "description": "Contract/commercial details.",
      "type": "string"
    },
    "customer_name": {
      "description": "Customer name. Required for add_project; usable as a lookup key elsewhere.",
      "type": "string"
    },
    "description": {
      "description": "Project description.",
      "type": "string"
    },
    "mvp_description": {
      "description": "The MVP statement (paragraphs).",
      "type": "string"
    },
    "mvp_timeline": {
      "description": "MVP timeline text.",
      "type": "string"
    },
    "mvp_use_case": {
      "description": "One-line MVP use case.",
      "type": "string"
    },
    "notes": {
      "description": "Free-form notes.",
      "type": "string"
    },
    "path": {
      "description": "File path for export_tracker (output) / import_tracker (input).",
      "type": "string"
    },
    "project_id": {
      "description": "Target project id (update/get/set_mvp/attach_agents).",
      "type": "string"
    },
    "stakeholders": {
      "description": "Key stakeholders (free text).",
      "type": "string"
    },
    "status": {
      "description": "Project status. Default 'planning'.",
      "enum": [
        "planning",
        "poc",
        "active",
        "production",
        "completed"
      ],
      "type": "string"
    },
    "type": {
      "description": "Project type. Default 'other'.",
      "enum": [
        "legal",
        "hr",
        "it",
        "compliance",
        "customer-service",
        "other"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_tracker_agent.py` and embedded as the fenced Python below (sha256 b6270faf10379411…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_tracker_agent.py` first:

```bash
python3 project_tracker_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 project_tracker_agent.py   # or on stdin
python3 project_tracker_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""project_tracker_agent.py — Local-first project & agent portfolio tracker.

A headless, drop-in RAPP agent that manages a portfolio of AI-agent
opportunities in the EXACT data shape of the aibast-agents-library
"local-first project tracker" web tool:

    microsoft.github.io/aibast-agents-library/tools/localfirst_project_tracker_tool.html

Whatever this agent writes exports and imports straight into that tool's
"Merge Import Data (JSON)" (and vice-versa) because it speaks the tool's native
`projectTrackerData` schema:

    appData = {
      "projects": [ { id, customerName, status, type, description, stakeholders,
                      competingSolution, contractDetails, agents:[names], notes,
                      mvpUseCase, mvpDescription, mvpTimeline,
                      createdDate, updatedDate } ],
      "agents":   { "builtin": [ {name, description, category, status} ],
                    "custom":  [ ... ] },
      "timeline": [ { date, title, description } ]
    }

Local-first: the portfolio lives on THIS device at
    $PROJECT_TRACKER_DIR  or  $RAPP_HOME/project-tracker  or  ~/.rapp/project-tracker
as projectTrackerData.json. It is deliberately kept OUTSIDE any twin workspace,
so packing this twin into an .egg carries the *engine*, never the *portfolio*
(which may hold customer data). Nothing here writes customer data into a repo.

Drop into any brainstem's agents/ dir; the next /chat request exposes a
`ProjectTracker` tool. Stdlib + BasicAgent only — no network, no extra deps.
"""

import json
import os
import re
import time

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/project_tracker_agent",
    "version": "1.0.0",
    "display_name": "Project Tracker",
    "description": (
        "Local-first tracker for a portfolio of AI-agent projects and their MVP "
        "statements. Speaks the aibast-agents-library project-tracker web tool's "
        "native JSON (projectTrackerData) so data round-trips via its JSON "
        "import/export. Add/update projects, set the MVP use case/description/"
        "timeline, register agents, and export a file ready to merge-import into "
        "the web tool. Data stays on this device — never in a repo or egg."
    ),
    "author": "kody-w",
    "tags": ["project", "tracker", "portfolio", "mvp", "local-first", "aibast", "rapplication"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "list_projects"}},
}


# ── Contract enums (must match the web tool's <option> values exactly) ────────

VALID_STATUS = ("planning", "poc", "active", "production", "completed")
# Must match the web tool's <select id="project-type"> values EXACTLY so a
# project's type renders after a merge-import (no "operations"; IT is "it").
VALID_TYPE = ("legal", "hr", "it", "compliance", "customer-service", "other")
VALID_AGENT_CATEGORY = ("contract", "analysis", "workflow", "integration", "other")
VALID_AGENT_STATUS = ("existing", "new", "required")

# The web tool seeds these 8 builtin agents. Mirror them so an export imports
# cleanly (the tool merges builtin agents by name and won't duplicate).
DEFAULT_BUILTIN_AGENTS = [
    {"name": "SharePointDocumentExtractor", "description": "Extract content from SharePoint documents", "category": "integration", "status": "existing"},
    {"name": "Dynamics365CRUD", "description": "CRUD operations with Dynamics 365", "category": "integration", "status": "existing"},
    {"name": "PowerPoint", "description": "Generate PowerPoint presentations", "category": "other", "status": "existing"},
    {"name": "ManageMemory", "description": "Memory management for conversations", "category": "other", "status": "existing"},
    {"name": "ContractTemplate", "description": "Generate contracts from templates", "category": "contract", "status": "new"},
    {"name": "ContractAnalysis", "description": "Analyze contract content and risks", "category": "analysis", "status": "new"},
    {"name": "ContractRouting", "description": "Route contracts for approval", "category": "workflow", "status": "new"},
    {"name": "ContractMonitoring", "description": "Monitor contract lifecycle", "category": "contract", "status": "new"},
]


# ── Local-first storage ───────────────────────────────────────────────────────

def _rapp_home():
    return os.environ.get("RAPP_HOME") or os.path.join(os.path.expanduser("~"), ".rapp")


def _data_dir():
    return os.environ.get("PROJECT_TRACKER_DIR") or os.path.join(_rapp_home(), "project-tracker")


def _db_path():
    return os.path.join(_data_dir(), "projectTrackerData.json")


def _now_iso():
    return time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime())


def _new_id():
    # Mirror the web tool's Date.now().toString() (epoch millis as a string).
    return str(int(time.time() * 1000))


def _empty_appdata():
    return {
        "projects": [],
        "agents": {"builtin": [dict(a) for a in DEFAULT_BUILTIN_AGENTS], "custom": []},
        "timeline": [],
    }


def _load():
    path = _db_path()
    if not os.path.exists(path):
        return _empty_appdata()
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return _empty_appdata()
    # Normalize shape defensively.
    if not isinstance(data, dict):
        return _empty_appdata()
    data.setdefault("projects", [])
    ag = data.setdefault("agents", {"builtin": [], "custom": []})
    if not isinstance(ag, dict):
        ag = {"builtin": [], "custom": []}
        data["agents"] = ag
    ag.setdefault("builtin", [])
    ag.setdefault("custom", [])
    data.setdefault("timeline", [])
    # Ensure the builtin defaults are present (merge by name, like the tool).
    have = {a.get("name") for a in ag["builtin"] if isinstance(a, dict)}
    for a in DEFAULT_BUILTIN_AGENTS:
        if a["name"] not in have:
            ag["builtin"].append(dict(a))
    return data


def _save(data):
    d = _data_dir()
    os.makedirs(d, exist_ok=True)
    tmp = _db_path() + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, _db_path())


def _timeline(data, title, description):
    data["timeline"].append({"date": _now_iso(), "title": title, "description": description})


# ── Validation / coercion ─────────────────────────────────────────────────────

def _coerce(value, valid, default):
    v = (value or "").strip().lower()
    return v if v in valid else default


def _all_agent_names(data):
    names = set()
    for a in data["agents"]["builtin"] + data["agents"]["custom"]:
        if isinstance(a, dict) and a.get("name"):
            names.add(a["name"])
    return names


def _register_missing_agents(data, agent_names):
    """Any project agent name not already known is registered as a custom
    'required' agent so the web tool renders it in the Agent Library."""
    known = _all_agent_names(data)
    for name in agent_names:
        if name and name not in known:
            data["agents"]["custom"].append({
                "name": name,
                "description": "Referenced by a tracked project",
                "category": "other",
                "status": "required",
            })
            known.add(name)


def _find_project(data, project_id=None, customer_name=None):
    if project_id:
        for p in data["projects"]:
            if p.get("id") == project_id:
                return p
    if customer_name:
        cn = customer_name.strip().lower()
        for p in data["projects"]:
            if (p.get("customerName") or "").strip().lower() == cn:
                return p
    return None


def _project_summary(p):
    return {
        "id": p.get("id"),
        "customerName": p.get("customerName"),
        "status": p.get("status"),
        "type": p.get("type"),
        "mvpUseCase": p.get("mvpUseCase"),
        "agents": p.get("agents", []),
        "updatedDate": p.get("updatedDate"),
    }


# ── Merge (mirrors the web tool's mergeData) ──────────────────────────────────

def _merge(existing, incoming):
    import copy
    merged = copy.deepcopy(existing)
    by_id = {p.get("id"): i for i, p in enumerate(merged["projects"])}
    for np in (incoming.get("projects") or []):
        if not isinstance(np, dict):
            continue
        pid = np.get("id")
        if pid in by_id:
            merged["projects"][by_id[pid]] = {**merged["projects"][by_id[pid]], **np,
                                              "updatedDate": _now_iso()}
        else:
            merged["projects"].append({**np,
                                       "id": pid or _new_id(),
                                       "createdDate": np.get("createdDate") or _now_iso(),
                                       "updatedDate": _now_iso()})
            by_id[np.get("id") or merged["projects"][-1]["id"]] = len(merged["projects"]) - 1
    inc_ag = incoming.get("agents") or {}
    have_builtin = {a.get("name") for a in merged["agents"]["builtin"]}
    for a in (inc_ag.get("builtin") or []):
        if isinstance(a, dict) and a.get("name") not in have_builtin:
            merged["agents"]["builtin"].append(a)
            have_builtin.add(a.get("name"))
    custom_idx = {a.get("name"): i for i, a in enumerate(merged["agents"]["custom"])}
    for a in (inc_ag.get("custom") or []):
        if not isinstance(a, dict):
            continue
        if a.get("name") in custom_idx:
            i = custom_idx[a["name"]]
            merged["agents"]["custom"][i] = {**merged["agents"]["custom"][i], **a}
        else:
            merged["agents"]["custom"].append(a)
            custom_idx[a.get("name")] = len(merged["agents"]["custom"]) - 1
    for ev in (incoming.get("timeline") or []):
        if not isinstance(ev, dict):
            continue
        dup = any(e.get("date") == ev.get("date") and e.get("title") == ev.get("title")
                  for e in merged["timeline"])
        if not dup:
            merged["timeline"].append(ev)
    return merged


# ── The cartridge ─────────────────────────────────────────────────────────────

class ProjectTrackerAgent(BasicAgent):
    def __init__(self):
        self.name = "ProjectTracker"
        self.metadata = {
            "name": self.name,
            "description": (
                "Manage a local-first portfolio of AI-agent projects and their MVP "
                "statements, in the aibast project-tracker web tool's native JSON so "
                "data round-trips via its import/export. Pick an action:\n"
                " • add_project     — create a project (customer_name required)\n"
                " • update_project  — patch fields on a project (by project_id or customer_name)\n"
                " • set_mvp         — set mvp_use_case / mvp_description / mvp_timeline\n"
                " • attach_agents   — set a project's agents to a list of agent names\n"
                " • add_agent       — register a custom agent (name+description)\n"
                " • list_projects   — summaries of all projects\n"
                " • get_project     — full record of one project\n"
                " • stats           — portfolio metrics\n"
                " • export_tracker  — write a JSON file ready to merge-import into the web tool\n"
                " • import_tracker  — merge a web-tool export JSON (path) into local data\n"
                "Data lives on this device only; it never enters a repo or egg."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["add_project", "update_project", "set_mvp", "attach_agents",
                                 "add_agent", "list_projects", "get_project", "stats",
                                 "export_tracker", "import_tracker"],
                        "description": "What to do.",
                    },
                    "project_id": {"type": "string", "description": "Target project id (update/get/set_mvp/attach_agents)."},
                    "customer_name": {"type": "string", "description": "Customer name. Required for add_project; usable as a lookup key elsewhere."},
                    "status": {"type": "string", "enum": list(VALID_STATUS), "description": "Project status. Default 'planning'."},
                    "type": {"type": "string", "enum": list(VALID_TYPE), "description": "Project type. Default 'other'."},
                    "description": {"type": "string", "description": "Project description."},
                    "stakeholders": {"type": "string", "description": "Key stakeholders (free text)."},
                    "competing_solution": {"type": "string", "description": "Competing solution (e.g. Google/AWS)."},
                    "contract_details": {"type": "string", "description": "Contract/commercial details."},
                    "notes": {"type": "string", "description": "Free-form notes."},
                    "mvp_use_case": {"type": "string", "description": "One-line MVP use case."},
                    "mvp_description": {"type": "string", "description": "The MVP statement (paragraphs)."},
                    "mvp_timeline": {"type": "string", "description": "MVP timeline text."},
                    "agents": {"type": "array", "items": {"type": "string"}, "description": "Agent names to attach to the project (attach_agents / add_project)."},
                    "agent_name": {"type": "string", "description": "Custom agent name (add_agent)."},
                    "agent_description": {"type": "string", "description": "Custom agent description (add_agent)."},
                    "agent_category": {"type": "string", "enum": list(VALID_AGENT_CATEGORY), "description": "Custom agent category (add_agent). Default 'other'."},
                    "agent_status": {"type": "string", "enum": list(VALID_AGENT_STATUS), "description": "Custom agent status (add_agent). Default 'new'."},
                    "path": {"type": "string", "description": "File path for export_tracker (output) / import_tracker (input)."},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "").strip()
        try:
            handler = {
                "add_project": self._add_project,
                "update_project": self._update_project,
                "set_mvp": self._set_mvp,
                "attach_agents": self._attach_agents,
                "add_agent": self._add_agent,
                "list_projects": self._list_projects,
                "get_project": self._get_project,
                "stats": self._stats,
                "export_tracker": self._export_tracker,
                "import_tracker": self._import_tracker,
            }.get(action)
            if handler is None:
                return json.dumps({"status": "error",
                                   "summary": f"unknown action {action!r}. See the tool description for valid actions."})
            return json.dumps(handler(**kwargs))
        except Exception as e:  # never crash the brainstem loop
            return json.dumps({"status": "error", "summary": f"{type(e).__name__}: {e}"})

    # ── add_project ──────────────────────────────────────────────────────────
    def _add_project(self, **k):
        customer = (k.get("customer_name") or "").strip()
        if not customer:
            return {"status": "error", "summary": "customer_name is required for add_project"}
        data = _load()
        if _find_project(data, customer_name=customer):
            return {"status": "error",
                    "summary": f"a project for '{customer}' already exists; use update_project / set_mvp instead"}
        agents = [a for a in (k.get("agents") or []) if isinstance(a, str) and a.strip()]
        _register_missing_agents(data, agents)
        now = _now_iso()
        project = {
            "id": _new_id(),
            "customerName": customer,
            "status": _coerce(k.get("status"), VALID_STATUS, "planning"),
            "type": _coerce(k.get("type"), VALID_TYPE, "other"),
            "description": k.get("description") or "",
            "stakeholders": k.get("stakeholders") or "",
            "competingSolution": k.get("competing_solution") or "",
            "contractDetails": k.get("contract_details") or "",
            "agents": agents,
            "notes": k.get("notes") or "",
            "mvpUseCase": k.get("mvp_use_case") or "",
            "mvpDescription": k.get("mvp_description") or "",
            "mvpTimeline": k.get("mvp_timeline") or "",
            "createdDate": now,
            "updatedDate": now,
        }
        data["projects"].append(project)
        _timeline(data, f"Created new project for {customer}",
                  f"{project['type']} implementation with {len(agents)} agents")
        _save(data)
        return {"status": "ok", "action": "add_project", "id": project["id"],
                "summary": f"Added project '{customer}' (id={project['id']}, status={project['status']}, {len(agents)} agents).",
                "project": _project_summary(project), "db": _db_path()}

    # ── update_project ───────────────────────────────────────────────────────
    def _update_project(self, **k):
        data = _load()
        p = _find_project(data, k.get("project_id"), k.get("customer_name"))
        if not p:
            return {"status": "error", "summary": "project not found (give project_id or an existing customer_name)"}
        field_map = {
            "status": ("status", lambda v: _coerce(v, VALID_STATUS, p.get("status", "planning"))),
            "type": ("type", lambda v: _coerce(v, VALID_TYPE, p.get("type", "other"))),
            "description": ("description", lambda v: v),
            "stakeholders": ("stakeholders", lambda v: v),
            "competing_solution": ("competingSolution", lambda v: v),
            "contract_details": ("contractDetails", lambda v: v),
            "notes": ("notes", lambda v: v),
            "mvp_use_case": ("mvpUseCase", lambda v: v),
            "mvp_description": ("mvpDescription", lambda v: v),
            "mvp_timeline": ("mvpTimeline", lambda v: v),
        }
        changed = []
        for arg, (field, fn) in field_map.items():
            if k.get(arg) is not None:
                p[field] = fn(k.get(arg))
                changed.append(field)
        if k.get("agents") is not None:
            agents = [a for a in k["agents"] if isinstance(a, str) and a.strip()]
            _register_missing_agents(data, agents)
            p["agents"] = agents
            changed.append("agents")
        p["updatedDate"] = _now_iso()
        _timeline(data, f"Updated {p.get('customerName')} project",
                  f"Status: {p.get('status')}, Type: {p.get('type')}")
        _save(data)
        return {"status": "ok", "action": "update_project", "id": p["id"],
                "changed": changed,
                "summary": f"Updated {p.get('customerName')} ({', '.join(changed) or 'no fields'}).",
                "project": _project_summary(p)}

    # ── set_mvp ──────────────────────────────────────────────────────────────
    def _set_mvp(self, **k):
        data = _load()
        p = _find_project(data, k.get("project_id"), k.get("customer_name"))
        if not p:
            return {"status": "error", "summary": "project not found (give project_id or an existing customer_name)"}
        for arg, field in (("mvp_use_case", "mvpUseCase"),
                           ("mvp_description", "mvpDescription"),
                           ("mvp_timeline", "mvpTimeline")):
            if k.get(arg) is not None:
                p[field] = k[arg]
        p["updatedDate"] = _now_iso()
        _timeline(data, f"Set MVP for {p.get('customerName')}",
                  (p.get("mvpUseCase") or "")[:120])
        _save(data)
        return {"status": "ok", "action": "set_mvp", "id": p["id"],
                "summary": f"MVP set for {p.get('customerName')}: {(p.get('mvpUseCase') or '')[:80]}",
                "project": _project_summary(p)}

    # ── attach_agents ────────────────────────────────────────────────────────
    def _attach_agents(self, **k):
        data = _load()
        p = _find_project(data, k.get("project_id"), k.get("customer_name"))
        if not p:
            return {"status": "error", "summary": "project not found"}
        agents = [a for a in (k.get("agents") or []) if isinstance(a, str) and a.strip()]
        _register_missing_agents(data, agents)
        p["agents"] = agents
        p["updatedDate"] = _now_iso()
        _save(data)
        return {"status": "ok", "action": "attach_agents", "id": p["id"],
                "summary": f"Attached {len(agents)} agents to {p.get('customerName')}.",
                "agents": agents}

    # ── add_agent ────────────────────────────────────────────────────────────
    def _add_agent(self, **k):
        name = (k.get("agent_name") or "").strip()
        if not name:
            return {"status": "error", "summary": "agent_name is required for add_agent"}
        data = _load()
        if name in _all_agent_names(data):
            return {"status": "error", "summary": f"an agent named '{name}' already exists"}
        agent = {
            "name": name,
            "description": k.get("agent_description") or "",
            "category": _coerce(k.get("agent_category"), VALID_AGENT_CATEGORY, "other"),
            "status": _coerce(k.get("agent_status"), VALID_AGENT_STATUS, "new"),
        }
        data["agents"]["custom"].append(agent)
        _timeline(data, f"Added custom agent: {name}", agent["description"])
        _save(data)
        return {"status": "ok", "action": "add_agent",
                "summary": f"Registered custom agent '{name}' ({agent['category']}/{agent['status']}).",
                "agent": agent}

    # ── list_projects ────────────────────────────────────────────────────────
    def _list_projects(self, **k):
        data = _load()
        projects = [_project_summary(p) for p in data["projects"]]
        return {"status": "ok", "action": "list_projects", "count": len(projects),
                "summary": f"{len(projects)} project(s) tracked.",
                "projects": projects, "db": _db_path()}

    # ── get_project ──────────────────────────────────────────────────────────
    def _get_project(self, **k):
        data = _load()
        p = _find_project(data, k.get("project_id"), k.get("customer_name"))
        if not p:
            return {"status": "error", "summary": "project not found"}
        return {"status": "ok", "action": "get_project", "project": p}

    # ── stats ────────────────────────────────────────────────────────────────
    def _stats(self, **k):
        data = _load()
        ps = data["projects"]
        active = [p for p in ps if p.get("status") in ("active", "poc")]
        success = [p for p in ps if p.get("status") in ("production", "completed")]
        total_agents = len(data["agents"]["builtin"]) + len(data["agents"]["custom"])
        return {"status": "ok", "action": "stats",
                "summary": (f"{len(ps)} projects · {len(active)} active/poc · "
                            f"{len(success)} in production/completed · {total_agents} agents."),
                "totalProjects": len(ps), "activeProjects": len(active),
                "successfulPocs": len(success), "totalAgents": total_agents}

    # ── export_tracker ───────────────────────────────────────────────────────
    def _export_tracker(self, **k):
        data = _load()
        path = k.get("path")
        if not path:
            exports = os.path.join(_data_dir(), "exports")
            os.makedirs(exports, exist_ok=True)
            day = time.strftime("%Y-%m-%d", time.gmtime())
            path = os.path.join(exports, f"project-tracker-export-{day}.json")
        path = os.path.expanduser(path)
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return {"status": "ok", "action": "export_tracker", "path": path,
                "projects": len(data["projects"]),
                "summary": (f"Exported {len(data['projects'])} project(s) to {path}. "
                            f"Open the web tool → Data Management → 'Merge Import Data (JSON)' → "
                            f"choose this file to load it in.")}

    # ── import_tracker ───────────────────────────────────────────────────────
    def _import_tracker(self, **k):
        path = k.get("path")
        if not path:
            return {"status": "error", "summary": "path to a web-tool export JSON is required"}
        path = os.path.expanduser(path)
        if not os.path.exists(path):
            return {"status": "error", "summary": f"file not found: {path}"}
        try:
            with open(path, "r", encoding="utf-8") as f:
                incoming = json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            return {"status": "error", "summary": f"could not read JSON: {e}"}
        before = _load()
        merged = _merge(before, incoming if isinstance(incoming, dict) else {})
        _save(merged)
        return {"status": "ok", "action": "import_tracker",
                "summary": (f"Merged {len(incoming.get('projects', []) if isinstance(incoming, dict) else [])} "
                            f"incoming project(s); portfolio now holds {len(merged['projects'])}."),
                "totalProjects": len(merged["projects"])}
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
