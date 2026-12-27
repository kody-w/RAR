---
name: "rar-discreetrappers-project-tracker"
description: "Manages RAPP Pipeline and AIdeate project tracking data. Use this agent to create, update, import, list, retrieve, or delete project tracking information including full project details, agent assignments, competitive intelligence, contract details, MVP definitions, and timeline events."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/project_tracker_agent", "rar_sha256": "6ce05fe89b9c16b52949a4e36991f5d9536cb7981aa891d93b4fc53419bd4849", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["pipeline", "project-management", "tracking"]}
---

Project Tracker Agent
Purpose: Manage RAPP Pipeline and AIdeate project data - create, update, list, retrieve, import, and export project tracking information

This agent provides CRUD operations for project tracking data stored in Azure File Storage.
It supports both the 14-step RAPP Pipeline workflow and comprehensive AIdeate project data including:
- Project metadata (status, type, description, stakeholders)
- Competitive intelligence and contract details
- Agent assignments and MVP information
- Timeline events and progress tracking

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The action to perform on project data",
      "enum": [
        "create",
        "update",
        "list",
        "get",
        "delete",
        "export",
        "import",
        "add_timeline_event",
        "list_agents_catalog",
        "update_agents_catalog"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Array of agent names assigned to this project",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "agents_catalog": {
      "description": "Agents catalog with builtin and custom arrays for update_agents_catalog action",
      "type": "object"
    },
    "competing_solution": {
      "description": "Competing solutions or vendors",
      "type": "string"
    },
    "completed_steps": {
      "description": "Array of completed RAPP step numbers for update action",
      "items": {
        "type": "integer"
      },
      "type": "array"
    },
    "contract_details": {
      "description": "Contract and licensing details",
      "type": "string"
    },
    "current_step": {
      "description": "Current RAPP step number (1-14) for update action",
      "type": "integer"
    },
    "customer_name": {
      "description": "Customer name (required for create, optional for update)",
      "type": "string"
    },
    "description": {
      "description": "Full project description with business context",
      "type": "string"
    },
    "discovery_data": {
      "description": "Full discovery data including problemStatements, dataSources, stakeholders, successCriteria, timeline, suggestedAgents, riskFactors",
      "type": "object"
    },
    "generated_code": {
      "description": "Generated agent code including agent_name, class_name, file_name, code content, and features",
      "type": "object"
    },
    "import_data": {
      "description": "Full AIdeate JSON data structure with projects, agents, and timeline arrays for bulk import",
      "type": "object"
    },
    "mvp_description": {
      "description": "Detailed MVP description",
      "type": "string"
    },
    "mvp_document": {
      "description": "MVP Poke document including full document text, features (p0/p1/p2), outOfScope, successMetrics, estimatedDays",
      "type": "object"
    },
    "mvp_timeline": {
      "description": "MVP timeline or deadline",
      "type": "string"
    },
    "mvp_use_case": {
      "description": "MVP use case name/title",
      "type": "string"
    },
    "notes": {
      "description": "General project notes and context",
      "type": "string"
    },
    "project_date": {
      "description": "Project start date in YYYY-MM-DD format (optional)",
      "type": "string"
    },
    "project_id": {
      "description": "The unique project ID (required for update, get, delete, export)",
      "type": "string"
    },
    "project_name": {
      "description": "Project name (required for create, optional for update)",
      "type": "string"
    },
    "qg_results": {
      "description": "Quality gate results keyed by gate (QG1-QG6). Each contains decision, score, concerns, recommendations",
      "type": "object"
    },
    "stakeholders": {
      "description": "Key stakeholders and their roles",
      "type": "string"
    },
    "status": {
      "description": "Project status: planning, poc, active, production, on-hold, completed",
      "enum": [
        "planning",
        "poc",
        "active",
        "production",
        "on-hold",
        "completed"
      ],
      "type": "string"
    },
    "step_artifacts": {
      "description": "Additional artifacts from each step keyed by step number",
      "type": "object"
    },
    "step_checklists": {
      "description": "Object mapping step number strings to checklist completion objects. Example: {\"1\": {\"item1\": true}}",
      "type": "object"
    },
    "step_decisions": {
      "description": "Object mapping step number strings to quality gate decisions. Valid: PASS, FAIL, CLARIFY, COMPLETE, HOLD",
      "type": "object"
    },
    "step_notes": {
      "description": "Object mapping step number strings to note text. Example: {\"1\": \"Discovery completed\"}",
      "type": "object"
    },
    "timeline_event": {
      "description": "Timeline event with date, title, and description fields",
      "type": "object"
    },
    "type": {
      "description": "Project type/industry (e.g., legal, customer-service, banking, pharma)",
      "type": "string"
    },
    "user_guid": {
      "description": "User GUID to scope projects to a specific user",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_tracker_agent.py` and embedded as the fenced Python below (sha256 6ce05fe89b9c16b5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_tracker_agent.py` first:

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
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/project_tracker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/project_tracker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/project_tracker_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Project Tracker Agent
Purpose: Manage RAPP Pipeline and AIdeate project data - create, update, list, retrieve, import, and export project tracking information

This agent provides CRUD operations for project tracking data stored in Azure File Storage.
It supports both the 14-step RAPP Pipeline workflow and comprehensive AIdeate project data including:
- Project metadata (status, type, description, stakeholders)
- Competitive intelligence and contract details
- Agent assignments and MVP information
- Timeline events and progress tracking
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/project_tracker_agent",
    "version": "1.0.1",
    "display_name": "ProjectTracker",
    "description": "Creates, updates, lists, imports, and exports RAPP project tracking records stored as JSON in Azure File Storage.",
    "author": "Bill Whalen",
    "tags": ["pipeline", "project-management", "tracking"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import logging
import uuid
from datetime import datetime
from typing import Optional, Dict, Any, List
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProjectTrackerAgent(BasicAgent):
    """
    Project Tracker Agent for managing RAPP Pipeline and AIdeate project data.

    Capabilities:
    - Create new projects with full AIdeate schema support
    - Update project progress (steps, checklists, notes, decisions)
    - Import bulk data from AIdeate JSON format
    - List all projects for a user
    - Get project details by ID
    - Delete projects
    - Export project data
    - Manage agents catalog and timeline
    """

    STORAGE_DIRECTORY = "project_tracker"

    # Valid project statuses
    VALID_STATUSES = ["planning", "poc", "active", "production", "on-hold", "completed"]

    # Valid project types
    VALID_TYPES = [
        "legal", "customer-service", "other", "insurance", "banking",
        "health-payor", "health-provider", "pharma", "healthcare",
        "telecommunications", "consumer-goods", "retail", "real-estate",
        "high-tech", "discrete-manufacturing", "manufacturing", "automotive",
        "transport-logistics", "power-utilities", "utilities", "mining",
        "engineering", "government", "it-services", "consulting", "energy"
    ]

    def __init__(self):
        self.name = 'ProjectTracker'
        self.metadata = {
            "name": self.name,
            "description": "Manages RAPP Pipeline and AIdeate project tracking data. Use this agent to create, update, import, list, retrieve, or delete project tracking information including full project details, agent assignments, competitive intelligence, contract details, MVP definitions, and timeline events.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "The action to perform on project data",
                        "enum": ["create", "update", "list", "get", "delete", "export", "import", "add_timeline_event", "list_agents_catalog", "update_agents_catalog"]
                    },
                    "project_id": {
                        "type": "string",
                        "description": "The unique project ID (required for update, get, delete, export)"
                    },
                    # Basic project fields
                    "customer_name": {
                        "type": "string",
                        "description": "Customer name (required for create, optional for update)"
                    },
                    "project_name": {
                        "type": "string",
                        "description": "Project name (required for create, optional for update)"
                    },
                    "project_date": {
                        "type": "string",
                        "description": "Project start date in YYYY-MM-DD format (optional)"
                    },
                    # AIdeate extended fields
                    "status": {
                        "type": "string",
                        "description": "Project status: planning, poc, active, production, on-hold, completed",
                        "enum": ["planning", "poc", "active", "production", "on-hold", "completed"]
                    },
                    "type": {
                        "type": "string",
                        "description": "Project type/industry (e.g., legal, customer-service, banking, pharma)"
                    },
                    "description": {
                        "type": "string",
                        "description": "Full project description with business context"
                    },
                    "stakeholders": {
                        "type": "string",
                        "description": "Key stakeholders and their roles"
                    },
                    "competing_solution": {
                        "type": "string",
                        "description": "Competing solutions or vendors"
                    },
                    "contract_details": {
                        "type": "string",
                        "description": "Contract and licensing details"
                    },
                    "agents": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Array of agent names assigned to this project"
                    },
                    "notes": {
                        "type": "string",
                        "description": "General project notes and context"
                    },
                    "mvp_use_case": {
                        "type": "string",
                        "description": "MVP use case name/title"
                    },
                    "mvp_description": {
                        "type": "string",
                        "description": "Detailed MVP description"
                    },
                    "mvp_timeline": {
                        "type": "string",
                        "description": "MVP timeline or deadline"
                    },
                    # RAPP Pipeline fields
                    "current_step": {
                        "type": "integer",
                        "description": "Current RAPP step number (1-14) for update action"
                    },
                    "completed_steps": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "description": "Array of completed RAPP step numbers for update action"
                    },
                    "step_notes": {
                        "type": "object",
                        "description": "Object mapping step number strings to note text. Example: {\"1\": \"Discovery completed\"}"
                    },
                    "step_checklists": {
                        "type": "object",
                        "description": "Object mapping step number strings to checklist completion objects. Example: {\"1\": {\"item1\": true}}"
                    },
                    "step_decisions": {
                        "type": "object",
                        "description": "Object mapping step number strings to quality gate decisions. Valid: PASS, FAIL, CLARIFY, COMPLETE, HOLD"
                    },
                    # Engagement data fields (RAPP Pipeline outputs)
                    "discovery_data": {
                        "type": "object",
                        "description": "Full discovery data including problemStatements, dataSources, stakeholders, successCriteria, timeline, suggestedAgents, riskFactors"
                    },
                    "qg_results": {
                        "type": "object",
                        "description": "Quality gate results keyed by gate (QG1-QG6). Each contains decision, score, concerns, recommendations"
                    },
                    "mvp_document": {
                        "type": "object",
                        "description": "MVP Poke document including full document text, features (p0/p1/p2), outOfScope, successMetrics, estimatedDays"
                    },
                    "generated_code": {
                        "type": "object",
                        "description": "Generated agent code including agent_name, class_name, file_name, code content, and features"
                    },
                    "step_artifacts": {
                        "type": "object",
                        "description": "Additional artifacts from each step keyed by step number"
                    },
                    # Import action
                    "import_data": {
                        "type": "object",
                        "description": "Full AIdeate JSON data structure with projects, agents, and timeline arrays for bulk import"
                    },
                    # Timeline event
                    "timeline_event": {
                        "type": "object",
                        "description": "Timeline event with date, title, and description fields"
                    },
                    # Agents catalog
                    "agents_catalog": {
                        "type": "object",
                        "description": "Agents catalog with builtin and custom arrays for update_agents_catalog action"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User GUID to scope projects to a specific user"
                    }
                },
                "required": ["action"]
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        """
        Execute project tracking operations.

        Args:
            **kwargs: Parameters matching metadata schema

        Returns:
            str: JSON string with results or error information
        """
        action = kwargs.get('action')
        user_guid = kwargs.get('user_guid', 'default')

        if not action:
            return json.dumps({"status": "error", "error": "Action is required"})

        try:
            if action == 'create':
                return self._create_project(kwargs, user_guid)
            elif action == 'update':
                return self._update_project(kwargs, user_guid)
            elif action == 'list':
                return self._list_projects(user_guid)
            elif action == 'get':
                return self._get_project(kwargs, user_guid)
            elif action == 'delete':
                return self._delete_project(kwargs, user_guid)
            elif action == 'export':
                return self._export_project(kwargs, user_guid)
            elif action == 'import':
                return self._import_aideate_data(kwargs, user_guid)
            elif action == 'add_timeline_event':
                return self._add_timeline_event(kwargs, user_guid)
            elif action == 'list_agents_catalog':
                return self._list_agents_catalog(user_guid)
            elif action == 'update_agents_catalog':
                return self._update_agents_catalog(kwargs, user_guid)
            else:
                return json.dumps({"status": "error", "error": f"Unknown action: {action}"})

        except Exception as e:
            logger.error(f"Error in ProjectTracker: {str(e)}", exc_info=True)
            return json.dumps({
                "status": "error",
                "error": str(e),
                "agent": self.name
            })

    def _get_user_directory(self, user_guid):
        """Get the storage directory for a specific user."""
        return f"{self.STORAGE_DIRECTORY}/{user_guid}"

    def _get_projects_index(self, user_guid):
        """Get the projects index for a user."""
        directory = self._get_user_directory(user_guid)
        index_content = self.storage_manager.read_file(directory, 'projects_index.json')
        if index_content:
            try:
                return json.loads(index_content)
            except json.JSONDecodeError:
                logger.warning(f"Invalid JSON in projects index for {user_guid}")
        return {"projects": []}

    def _save_projects_index(self, user_guid, index_data):
        """Save the projects index for a user."""
        directory = self._get_user_directory(user_guid)
        self.storage_manager.write_file(directory, 'projects_index.json', json.dumps(index_data, indent=2))

    def _normalize_aideate_to_internal(self, aideate_project: Dict[str, Any]) -> Dict[str, Any]:
        """
        Convert AIdeate format (camelCase) to internal format (snake_case).
        Preserves all data without loss.
        """
        return {
            "id": aideate_project.get("id", str(uuid.uuid4())[:8]),
            "customer_name": aideate_project.get("customerName", ""),
            "project_name": aideate_project.get("projectName", aideate_project.get("project_name", "")),
            "project_date": self._parse_date(aideate_project.get("createdDate", aideate_project.get("project_date", ""))),
            "created_at": aideate_project.get("createdDate", datetime.now().isoformat()),
            "updated_at": aideate_project.get("updatedDate", datetime.now().isoformat()),
            # AIdeate extended fields
            "status": aideate_project.get("status", "planning"),
            "type": aideate_project.get("type", "other"),
            "description": aideate_project.get("description", ""),
            "stakeholders": aideate_project.get("stakeholders", ""),
            "competing_solution": aideate_project.get("competingSolution", ""),
            "contract_details": aideate_project.get("contractDetails", ""),
            "agents": aideate_project.get("agents", []),
            "notes": aideate_project.get("notes", ""),
            "mvp_use_case": aideate_project.get("mvpUseCase", ""),
            "mvp_description": aideate_project.get("mvpDescription", ""),
            "mvp_timeline": aideate_project.get("mvpTimeline", ""),
            # RAPP Pipeline fields (preserve if present)
            "current_step": aideate_project.get("current_step", 1),
            "completed_steps": aideate_project.get("completed_steps", []),
            "step_notes": aideate_project.get("step_notes", {}),
            "step_checklists": aideate_project.get("step_checklists", {}),
            "step_decisions": aideate_project.get("step_decisions", {}),
        }

    def _normalize_internal_to_aideate(self, internal_project: Dict[str, Any]) -> Dict[str, Any]:
        """
        Convert internal format (snake_case) to AIdeate format (camelCase) for export.
        """
        return {
            "id": internal_project.get("id", ""),
            "customerName": internal_project.get("customer_name", ""),
            "projectName": internal_project.get("project_name", ""),
            "status": internal_project.get("status", "planning"),
            "type": internal_project.get("type", "other"),
            "description": internal_project.get("description", ""),
            "stakeholders": internal_project.get("stakeholders", ""),
            "competingSolution": internal_project.get("competing_solution", ""),
            "contractDetails": internal_project.get("contract_details", ""),
            "agents": internal_project.get("agents", []),
            "notes": internal_project.get("notes", ""),
            "mvpUseCase": internal_project.get("mvp_use_case", ""),
            "mvpDescription": internal_project.get("mvp_description", ""),
            "mvpTimeline": internal_project.get("mvp_timeline", ""),
            "createdDate": internal_project.get("created_at", ""),
            "updatedDate": internal_project.get("updated_at", ""),
        }

    def _parse_date(self, date_str: str) -> str:
        """Parse various date formats to YYYY-MM-DD."""
        if not date_str:
            return datetime.now().strftime('%Y-%m-%d')

        # If already in YYYY-MM-DD format
        if len(date_str) == 10 and date_str[4] == '-' and date_str[7] == '-':
            return date_str

        # Try to parse ISO format
        try:
            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            return dt.strftime('%Y-%m-%d')
        except (ValueError, AttributeError):
            return datetime.now().strftime('%Y-%m-%d')

    def _create_project(self, kwargs, user_guid):
        """Create a new project with full AIdeate schema support."""
        customer_name = kwargs.get('customer_name', '')
        project_name = kwargs.get('project_name', '')
        project_date = kwargs.get('project_date', datetime.now().strftime('%Y-%m-%d'))

        if not customer_name and not project_name:
            return json.dumps({"status": "error", "error": "At least customer_name or project_name is required"})

        # Generate project ID
        project_id = str(uuid.uuid4())[:8]

        # Create project data with all AIdeate fields
        project_data = {
            "id": project_id,
            "customer_name": customer_name,
            "project_name": project_name,
            "project_date": project_date,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            # AIdeate extended fields
            "status": kwargs.get('status', 'planning'),
            "type": kwargs.get('type', 'other'),
            "description": kwargs.get('description', ''),
            "stakeholders": kwargs.get('stakeholders', ''),
            "competing_solution": kwargs.get('competing_solution', ''),
            "contract_details": kwargs.get('contract_details', ''),
            "agents": kwargs.get('agents', []),
            "notes": kwargs.get('notes', ''),
            "mvp_use_case": kwargs.get('mvp_use_case', ''),
            "mvp_description": kwargs.get('mvp_description', ''),
            "mvp_timeline": kwargs.get('mvp_timeline', ''),
            # RAPP Pipeline fields
            "current_step": kwargs.get('current_step', 1),
            "completed_steps": kwargs.get('completed_steps', []),
            "step_notes": kwargs.get('step_notes', {}),
            "step_checklists": kwargs.get('step_checklists', {}),
            "step_decisions": kwargs.get('step_decisions', {}),
            # Engagement data (populated by RAPP agents)
            "discovery_data": kwargs.get('discovery_data', {}),
            "qg_results": kwargs.get('qg_results', {}),
            "mvp_document": kwargs.get('mvp_document', {}),
            "generated_code": kwargs.get('generated_code', {}),
            "step_artifacts": kwargs.get('step_artifacts', {}),
            "user_guid": user_guid
        }

        # Save project file
        directory = self._get_user_directory(user_guid)
        self.storage_manager.write_file(directory, f'project_{project_id}.json', json.dumps(project_data, indent=2))

        # Update index
        index = self._get_projects_index(user_guid)
        index["projects"].append({
            "id": project_id,
            "customer_name": customer_name,
            "project_name": project_name,
            "status": project_data["status"],
            "type": project_data["type"],
            "created_at": project_data["created_at"]
        })
        self._save_projects_index(user_guid, index)

        logger.info(f"Created project {project_id} for user {user_guid}")

        return json.dumps({
            "status": "success",
            "message": f"Project created successfully",
            "project": project_data
        })

    def _update_project(self, kwargs, user_guid):
        """Update an existing project with full AIdeate schema support."""
        project_id = kwargs.get('project_id')
        if not project_id:
            return json.dumps({"status": "error", "error": "project_id is required for update"})

        # Load existing project
        directory = self._get_user_directory(user_guid)
        project_content = self.storage_manager.read_file(directory, f'project_{project_id}.json')

        if not project_content:
            return json.dumps({"status": "error", "error": f"Project {project_id} not found"})

        try:
            project_data = json.loads(project_content)
        except json.JSONDecodeError:
            return json.dumps({"status": "error", "error": f"Invalid project data for {project_id}"})

        # All updatable fields (basic + AIdeate + RAPP)
        update_fields = [
            'customer_name', 'project_name', 'project_date',
            'status', 'type', 'description', 'stakeholders',
            'competing_solution', 'contract_details', 'agents', 'notes',
            'mvp_use_case', 'mvp_description', 'mvp_timeline',
            'current_step', 'completed_steps'
        ]

        # Fields that should be merged (dict update) instead of replaced
        merge_fields = ['step_notes', 'step_checklists', 'step_decisions', 'qg_results', 'step_artifacts']

        # Fields that should be replaced entirely (complex engagement data)
        replace_object_fields = ['discovery_data', 'mvp_document', 'generated_code']

        updated = False
        for field in update_fields:
            if field in kwargs and kwargs[field] is not None:
                project_data[field] = kwargs[field]
                updated = True

        # Handle merge fields - merge new values with existing instead of replacing
        for field in merge_fields:
            if field in kwargs and kwargs[field] is not None:
                existing = project_data.get(field, {})
                if isinstance(existing, dict) and isinstance(kwargs[field], dict):
                    # Merge: existing values are kept, new values are added/updated
                    existing.update(kwargs[field])
                    project_data[field] = existing
                else:
                    # Fallback to replace if types don't match
                    project_data[field] = kwargs[field]
                updated = True

        # Handle replace object fields - replace entirely (engagement data)
        for field in replace_object_fields:
            if field in kwargs and kwargs[field] is not None:
                project_data[field] = kwargs[field]
                updated = True

        if updated:
            project_data["updated_at"] = datetime.now().isoformat()
            self.storage_manager.write_file(directory, f'project_{project_id}.json', json.dumps(project_data, indent=2))

            # Update index if key fields changed
            index_update_fields = ['customer_name', 'project_name', 'status', 'type']
            if any(f in kwargs for f in index_update_fields):
                index = self._get_projects_index(user_guid)
                for proj in index["projects"]:
                    if proj["id"] == project_id:
                        for f in index_update_fields:
                            if f in kwargs:
                                proj[f] = kwargs[f]
                        break
                self._save_projects_index(user_guid, index)

            logger.info(f"Updated project {project_id}")

        return json.dumps({
            "status": "success",
            "message": f"Project {project_id} updated successfully",
            "project": project_data
        })

    def _list_projects(self, user_guid):
        """List all projects for a user with full AIdeate fields."""
        index = self._get_projects_index(user_guid)
        projects = index.get("projects", [])

        # Enrich with full project info
        enriched_projects = []
        directory = self._get_user_directory(user_guid)

        for proj_summary in projects:
            project_content = self.storage_manager.read_file(directory, f'project_{proj_summary["id"]}.json')
            if project_content:
                try:
                    project_data = json.loads(project_content)
                    enriched_projects.append({
                        "id": proj_summary["id"],
                        "customer_name": project_data.get("customer_name", ""),
                        "project_name": project_data.get("project_name", ""),
                        "project_date": project_data.get("project_date", ""),
                        "status": project_data.get("status", "planning"),
                        "type": project_data.get("type", "other"),
                        "mvp_use_case": project_data.get("mvp_use_case", ""),
                        "mvp_timeline": project_data.get("mvp_timeline", ""),
                        "agents_count": len(project_data.get("agents", [])),
                        "current_step": project_data.get("current_step", 1),
                        "completed_steps": len(project_data.get("completed_steps", [])),
                        "total_steps": 14,
                        "created_at": project_data.get("created_at", ""),
                        "updated_at": project_data.get("updated_at", "")
                    })
                except json.JSONDecodeError:
                    continue

        return json.dumps({
            "status": "success",
            "count": len(enriched_projects),
            "projects": enriched_projects
        })

    def _get_project(self, kwargs, user_guid):
        """Get a specific project by ID with all fields."""
        project_id = kwargs.get('project_id')
        if not project_id:
            return json.dumps({"status": "error", "error": "project_id is required"})

        directory = self._get_user_directory(user_guid)
        project_content = self.storage_manager.read_file(directory, f'project_{project_id}.json')

        if not project_content:
            return json.dumps({"status": "error", "error": f"Project {project_id} not found"})

        try:
            project_data = json.loads(project_content)
            return json.dumps({
                "status": "success",
                "project": project_data
            })
        except json.JSONDecodeError:
            return json.dumps({"status": "error", "error": f"Invalid project data for {project_id}"})

    def _delete_project(self, kwargs, user_guid):
        """Delete a project."""
        project_id = kwargs.get('project_id')
        if not project_id:
            return json.dumps({"status": "error", "error": "project_id is required"})

        directory = self._get_user_directory(user_guid)

        # Check if project exists
        project_content = self.storage_manager.read_file(directory, f'project_{project_id}.json')
        if not project_content:
            return json.dumps({"status": "error", "error": f"Project {project_id} not found"})

        # Delete project file
        deleted = self.storage_manager.delete_file(directory, f'project_{project_id}.json')

        if deleted:
            # Update index
            index = self._get_projects_index(user_guid)
            index["projects"] = [p for p in index["projects"] if p["id"] != project_id]
            self._save_projects_index(user_guid, index)

            logger.info(f"Deleted project {project_id}")
            return json.dumps({
                "status": "success",
                "message": f"Project {project_id} deleted successfully"
            })
        else:
            return json.dumps({"status": "error", "error": f"Failed to delete project {project_id}"})

    def _export_project(self, kwargs, user_guid):
        """Export a project in AIdeate format."""
        project_id = kwargs.get('project_id')
        if not project_id:
            return json.dumps({"status": "error", "error": "project_id is required"})

        directory = self._get_user_directory(user_guid)
        project_content = self.storage_manager.read_file(directory, f'project_{project_id}.json')

        if not project_content:
            return json.dumps({"status": "error", "error": f"Project {project_id} not found"})

        try:
            project_data = json.loads(project_content)
            aideate_format = self._normalize_internal_to_aideate(project_data)

            return json.dumps({
                "status": "success",
                "export": aideate_format
            })
        except json.JSONDecodeError:
            return json.dumps({"status": "error", "error": f"Invalid project data for {project_id}"})

    def _import_aideate_data(self, kwargs, user_guid):
        """
        Import full AIdeate JSON data structure.
        Handles projects, agents catalog, and timeline.
        """
        import_data = kwargs.get('import_data')
        if not import_data:
            return json.dumps({"status": "error", "error": "import_data is required"})

        if isinstance(import_data, str):
            try:
                import_data = json.loads(import_data)
            except json.JSONDecodeError:
                return json.dumps({"status": "error", "error": "Invalid JSON in import_data"})

        directory = self._get_user_directory(user_guid)
        imported_count = 0
        updated_count = 0
        errors = []

        # Import projects
        projects = import_data.get('projects', [])
        for aideate_project in projects:
            try:
                # Convert to internal format
                internal_project = self._normalize_aideate_to_internal(aideate_project)
                project_id = internal_project['id']
                internal_project['user_guid'] = user_guid

                # Check if project exists
                existing = self.storage_manager.read_file(directory, f'project_{project_id}.json')

                if existing:
                    # Merge with existing (preserve RAPP pipeline data)
                    try:
                        existing_data = json.loads(existing)
                        # Preserve RAPP fields from existing if not in import
                        for rapp_field in ['current_step', 'completed_steps', 'step_notes', 'step_checklists', 'step_decisions']:
                            if rapp_field not in aideate_project and rapp_field in existing_data:
                                internal_project[rapp_field] = existing_data[rapp_field]
                    except json.JSONDecodeError:
                        pass
                    updated_count += 1
                else:
                    imported_count += 1

                # Save project
                self.storage_manager.write_file(
                    directory,
                    f'project_{project_id}.json',
                    json.dumps(internal_project, indent=2)
                )

            except Exception as e:
                errors.append(f"Project {aideate_project.get('id', 'unknown')}: {str(e)}")

        # Rebuild index from all project files
        self._rebuild_projects_index(user_guid)

        # Import agents catalog if present
        agents_catalog = import_data.get('agents')
        if agents_catalog:
            self.storage_manager.write_file(
                directory,
                'agents_catalog.json',
                json.dumps(agents_catalog, indent=2)
            )

        # Import timeline if present
        timeline = import_data.get('timeline', [])
        if timeline:
            # Load existing timeline and merge
            existing_timeline = self._get_timeline(user_guid)

            # Add new events (avoid duplicates by date+title)
            existing_keys = {(e.get('date', ''), e.get('title', '')) for e in existing_timeline}
            for event in timeline:
                key = (event.get('date', ''), event.get('title', ''))
                if key not in existing_keys:
                    existing_timeline.append(event)

            # Sort by date descending
            existing_timeline.sort(key=lambda x: x.get('date', ''), reverse=True)

            self.storage_manager.write_file(
                directory,
                'timeline.json',
                json.dumps(existing_timeline, indent=2)
            )

        result = {
            "status": "success",
            "message": f"Import completed: {imported_count} new, {updated_count} updated",
            "imported": imported_count,
            "updated": updated_count,
            "total_projects": imported_count + updated_count
        }

        if errors:
            result["errors"] = errors
            result["error_count"] = len(errors)

        return json.dumps(result)

    def _rebuild_projects_index(self, user_guid):
        """Rebuild the projects index from project files."""
        directory = self._get_user_directory(user_guid)

        # List all project files
        try:
            files = self.storage_manager.list_files(directory)
            project_files = [f for f in files if hasattr(f, 'name') and f.name.startswith('project_') and f.name.endswith('.json')]
        except Exception:
            project_files = []

        projects_index = []
        for pf in project_files:
            project_content = self.storage_manager.read_file(directory, pf.name)
            if project_content:
                try:
                    project_data = json.loads(project_content)
                    projects_index.append({
                        "id": project_data.get("id", ""),
                        "customer_name": project_data.get("customer_name", ""),
                        "project_name": project_data.get("project_name", ""),
                        "status": project_data.get("status", "planning"),
                        "type": project_data.get("type", "other"),
                        "created_at": project_data.get("created_at", "")
                    })
                except json.JSONDecodeError:
                    continue

        # Sort by updated_at descending
        projects_index.sort(key=lambda x: x.get('created_at', ''), reverse=True)

        self._save_projects_index(user_guid, {"projects": projects_index})

    def _get_timeline(self, user_guid) -> List[Dict[str, Any]]:
        """Get timeline events for a user."""
        directory = self._get_user_directory(user_guid)
        timeline_content = self.storage_manager.read_file(directory, 'timeline.json')
        if timeline_content:
            try:
                return json.loads(timeline_content)
            except json.JSONDecodeError:
                pass
        return []

    def _add_timeline_event(self, kwargs, user_guid):
        """Add a timeline event."""
        event = kwargs.get('timeline_event')
        if not event:
            return json.dumps({"status": "error", "error": "timeline_event is required"})

        if isinstance(event, str):
            try:
                event = json.loads(event)
            except json.JSONDecodeError:
                return json.dumps({"status": "error", "error": "Invalid JSON in timeline_event"})

        # Ensure required fields
        if not event.get('title'):
            return json.dumps({"status": "error", "error": "timeline_event.title is required"})

        # Add date if not present
        if not event.get('date'):
            event['date'] = datetime.now().isoformat()

        # Load and update timeline
        timeline = self._get_timeline(user_guid)
        timeline.append(event)
        timeline.sort(key=lambda x: x.get('date', ''), reverse=True)

        directory = self._get_user_directory(user_guid)
        self.storage_manager.write_file(directory, 'timeline.json', json.dumps(timeline, indent=2))

        return json.dumps({
            "status": "success",
            "message": "Timeline event added",
            "event": event
        })

    def _list_agents_catalog(self, user_guid):
        """List the agents catalog."""
        directory = self._get_user_directory(user_guid)
        catalog_content = self.storage_manager.read_file(directory, 'agents_catalog.json')

        if catalog_content:
            try:
                catalog = json.loads(catalog_content)
                return json.dumps({
                    "status": "success",
                    "catalog": catalog,
                    "builtin_count": len(catalog.get("builtin", [])),
                    "custom_count": len(catalog.get("custom", []))
                })
            except json.JSONDecodeError:
                pass

        return json.dumps({
            "status": "success",
            "catalog": {"builtin": [], "custom": []},
            "builtin_count": 0,
            "custom_count": 0
        })

    def _update_agents_catalog(self, kwargs, user_guid):
        """Update the agents catalog."""
        catalog = kwargs.get('agents_catalog')
        if not catalog:
            return json.dumps({"status": "error", "error": "agents_catalog is required"})

        if isinstance(catalog, str):
            try:
                catalog = json.loads(catalog)
            except json.JSONDecodeError:
                return json.dumps({"status": "error", "error": "Invalid JSON in agents_catalog"})

        directory = self._get_user_directory(user_guid)
        self.storage_manager.write_file(directory, 'agents_catalog.json', json.dumps(catalog, indent=2))

        return json.dumps({
            "status": "success",
            "message": "Agents catalog updated",
            "builtin_count": len(catalog.get("builtin", [])),
            "custom_count": len(catalog.get("custom", []))
        })


# Usage example
if __name__ == "__main__":
    agent = ProjectTrackerAgent()

    # Example AIdeate import
    sample_import = {
        "projects": [
            {
                "id": "test-123",
                "customerName": "Acme Corp",
                "status": "active",
                "type": "customer-service",
                "description": "AI-powered customer service transformation",
                "stakeholders": "CTO, VP Engineering",
                "competingSolution": "Salesforce",
                "contractDetails": "$500k ACV",
                "agents": ["CustomerServiceAgent", "EmailToCaseAgent"],
                "notes": "High priority engagement",
                "mvpUseCase": "Email Automation",
                "mvpDescription": "Automated email categorization and routing",
                "mvpTimeline": "6 weeks",
                "createdDate": "2025-01-01T00:00:00Z",
                "updatedDate": "2025-01-06T00:00:00Z"
            }
        ],
        "agents": {
            "builtin": [{"name": "SharePointDocumentExtractor", "description": "Extract from SharePoint", "category": "integration", "status": "existing"}],
            "custom": [{"name": "CustomerServiceAgent", "description": "Custom CS agent", "category": "workflow", "status": "new"}]
        },
        "timeline": [
            {"date": "2025-01-01T00:00:00Z", "title": "Project Kickoff", "description": "Initial engagement started"}
        ]
    }

    result = agent.perform(
        action="import",
        import_data=sample_import,
        user_guid="test-user-123"
    )
    print("Import result:", result)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
