---
name: "rar-discreetrappers-copilot-studio-transpiler"
description: "Converts RAPP Python agents to fully native Copilot Studio solutions without Function App dependency."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/copilot_studio_transpiler_agent", "rar_sha256": "ee87bb1000f7f33a408097d912f3cd41946d0feb5ce40e7abe37f1938c8acefb", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Bill Whalen", "tags": ["pipeline", "transpiler", "copilot-studio", "native", "no-code"]}
---

Copilot Studio Transpiler Agent
Converts RAPP Python agents to fully native Copilot Studio solutions.

This transpiler generates STANDALONE Copilot Studio agents that do NOT require
the RAPP Function App backend. Instead, it maps RAPP capabilities to:
- Native Copilot Studio Topics
- Power Automate Flows (for complex logic)
- Native Connectors (Salesforce, SharePoint, Dataverse, etc.)
- Generative AI capabilities (replaces Azure OpenAI direct calls)

Usage:
    transpiler = CopilotStudioTranspilerAgent()
    result = transpiler.perform(
        action="transpile",
        agent_name="FabrikamCaseTriageOrchestrator",
        output_format="solution"  # or "yaml" for individual files
    )

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Transpilation action to perform",
      "enum": [
        "transpile",
        "analyze",
        "preview",
        "validate",
        "list_connectors",
        "batch_transpile",
        "package",
        "deploy",
        "deploy_status",
        "configure_deployment"
      ],
      "type": "string"
    },
    "agent_file": {
      "description": "Path to the agent Python file (optional, will search if not provided)",
      "type": "string"
    },
    "agent_list": {
      "description": "List of agent names for batch_transpile",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "agent_name": {
      "description": "Name of the RAPP agent to transpile (e.g., 'FabrikamCaseTriageOrchestrator')",
      "type": "string"
    },
    "client_id": {
      "description": "Azure AD app registration client ID",
      "type": "string"
    },
    "dataverse_alternative": {
      "default": true,
      "description": "Use Dataverse instead of Cosmos DB where possible",
      "type": "boolean"
    },
    "environment_url": {
      "description": "Dataverse environment URL for deployment (e.g., https://org.crm.dynamics.com)",
      "type": "string"
    },
    "include_flows": {
      "default": true,
      "description": "Generate Power Automate flows for complex actions",
      "type": "boolean"
    },
    "output_format": {
      "default": "solution",
      "description": "Output format - 'solution' for importable package",
      "enum": [
        "solution",
        "yaml",
        "json"
      ],
      "type": "string"
    },
    "pattern": {
      "description": "Pattern to match agent names for batch_transpile (e.g., 'contoso')",
      "type": "string"
    },
    "tenant_id": {
      "description": "Azure AD tenant ID for deployment authentication",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_transpiler_agent.py` and embedded as the fenced Python below (sha256 ee87bb1000f7f33a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_transpiler_agent.py` first:

```bash
python3 copilot_studio_transpiler_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_transpiler_agent.py   # or on stdin
python3 copilot_studio_transpiler_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/copilot_studio_transpiler_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_transpiler_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/copilot_studio_transpiler_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Transpiler Agent
Converts RAPP Python agents to fully native Copilot Studio solutions.

This transpiler generates STANDALONE Copilot Studio agents that do NOT require
the RAPP Function App backend. Instead, it maps RAPP capabilities to:
- Native Copilot Studio Topics
- Power Automate Flows (for complex logic)
- Native Connectors (Salesforce, SharePoint, Dataverse, etc.)
- Generative AI capabilities (replaces Azure OpenAI direct calls)

Usage:
    transpiler = CopilotStudioTranspilerAgent()
    result = transpiler.perform(
        action="transpile",
        agent_name="FabrikamCaseTriageOrchestrator",
        output_format="solution"  # or "yaml" for individual files
    )
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/copilot_studio_transpiler_agent",
    "version": "1.0.0",
    "display_name": "CopilotStudioTranspiler",
    "description": "Transpiles RAPP Python agents to fully native Copilot Studio solutions without Azure Function dependency.",
    "author": "Bill Whalen",
    "tags": ["pipeline", "transpiler", "copilot-studio", "native", "no-code"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": ["AZURE_TENANT_ID", "COPILOT_STUDIO_CLIENT_ID", "DATAVERSE_ENVIRONMENT_URL"],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import os
import re
import ast
import logging
from datetime import datetime
from typing import Optional, List, Dict, Any
from agents.basic_agent import BasicAgent

logger = logging.getLogger(__name__)

# =============================================================================
# COPILOT STUDIO MAPPING CONFIGURATION
# =============================================================================

# Maps RAPP external dependencies to Copilot Studio connectors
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

# Topic templates for common patterns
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


class CopilotStudioTranspilerAgent(BasicAgent):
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
    
    def perform(self, **kwargs) -> str:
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
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
