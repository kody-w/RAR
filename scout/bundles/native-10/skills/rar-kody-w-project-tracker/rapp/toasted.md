---
name: "rar-kody-w-project-tracker"
description: "Local-first tracker for a portfolio of AI-agent projects and their MVP statements. Speaks the aibast-agents-library project-tracker web tool's native JSON (projectTrackerData) so data round-trips via its JSON import/export. Add/update projects, set the MVP use case/description/timeline, register agents, and export a file ready to merge-import into the web tool. Data stays on this device \u2014 never in a repo or egg."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/project_tracker_agent", "rar_sha256": "0a9452444854c420edbf73b617d392c1a63510890a663455f69d56a4e4ea0fc6", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["project", "tracker", "portfolio", "mvp", "local-first", "aibast", "rapplication"]}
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_tracker_agent.py` and embedded as the fenced Python below (sha256 0a9452444854c420…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_tracker_agent.py` first:

```bash
python3 project_tracker_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 project_tracker_agent.py   # or on stdin
python3 project_tracker_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/project_tracker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/project_tracker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/project_tracker_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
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
