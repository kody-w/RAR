---
name: "rar-discreetrappers-agent-transpiler"
description: "Converts RAPP agent definitions to M365 Copilot, Copilot Studio, or Azure AI Foundry formats."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/agent_transpiler_agent", "rar_sha256": "312593bc75ba9d3314aa20c8745986b1fe9d99569fbd35ea0a2723d2815e3ec5", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["pipeline", "transpiler", "m365", "copilot-studio", "multi-platform"]}
---

Agent Transpiler - Multi-Platform Agent Factory

Converts RAPP agent definitions to multiple target platforms:
1. M365 Copilot Declarative Agents
2. Copilot Studio Agents
3. Azure AI Foundry Agents

This enables RAPP to be a universal agent builder that can deploy to any platform.

Usage:
    transpiler = AgentTranspilerAgent()
    result = transpiler.perform(
        action="transpile",
        agent_name="FabrikamCaseTriageOrchestrator",
        target_platform="copilot_studio"
    )

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The transpilation action to perform",
      "enum": [
        "transpile",
        "analyze",
        "generate_openapi",
        "preview",
        "list_platforms",
        "batch_transpile"
      ],
      "type": "string"
    },
    "agent_json": {
      "description": "Optional: Direct agent JSON instead of loading by name",
      "type": "object"
    },
    "agent_name": {
      "description": "Name of the RAPP agent to transpile",
      "type": "string"
    },
    "function_app_url": {
      "description": "URL of the RAPP Function App for API connections",
      "type": "string"
    },
    "output_path": {
      "description": "Path to save generated files",
      "type": "string"
    },
    "save_files": {
      "default": false,
      "description": "Whether to save generated files to disk",
      "type": "boolean"
    },
    "target_platform": {
      "description": "Target platform for transpilation",
      "enum": [
        "m365_copilot",
        "copilot_studio",
        "azure_foundry",
        "all"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_transpiler_agent.py` and embedded as the fenced Python below (sha256 312593bc75ba9d33…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_transpiler_agent.py` first:

```bash
python3 agent_transpiler_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_transpiler_agent.py   # or on stdin
python3 agent_transpiler_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/agent_transpiler_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_transpiler_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/agent_transpiler_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Transpiler - Multi-Platform Agent Factory

Converts RAPP agent definitions to multiple target platforms:
1. M365 Copilot Declarative Agents
2. Copilot Studio Agents
3. Azure AI Foundry Agents

This enables RAPP to be a universal agent builder that can deploy to any platform.

Usage:
    transpiler = AgentTranspilerAgent()
    result = transpiler.perform(
        action="transpile",
        agent_name="FabrikamCaseTriageOrchestrator",
        target_platform="copilot_studio"
    )
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/agent_transpiler_agent",
    "version": "1.0.1",
    "display_name": "AgentTranspiler",
    "description": "Converts RAPP agent definitions into M365 declarative, Copilot Studio, and Azure AI Foundry formats, with optional Foundry deployment.",
    "author": "Bill Whalen",
    "tags": ["pipeline", "transpiler", "m365", "copilot-studio", "multi-platform"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": ["AI_PROJECT_CONNECTION_STRING"],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import os
import re
import logging
from datetime import datetime
from typing import Optional, List, Dict, Any
from agents.basic_agent import BasicAgent

logger = logging.getLogger(__name__)

# =============================================================================
# PLATFORM CONFIGURATIONS
# =============================================================================

SUPPORTED_PLATFORMS = {
    "m365_copilot": {
        "name": "M365 Copilot Declarative Agent",
        "description": "Declarative agents for Microsoft 365 Copilot with API plugins",
        "output_files": ["declarativeAgent.json", "plugin.json", "openapi.yaml"],
        "best_for": ["Teams integration", "Outlook integration", "SharePoint integration"]
    },
    "copilot_studio": {
        "name": "Copilot Studio Agent",
        "description": "Low-code agents with Power Platform connectors",
        "output_files": ["agent.yaml", "topics/*.yaml", "connector.json"],
        "best_for": ["Power Platform", "Low-code", "Business users"]
    },
    "azure_foundry": {
        "name": "Azure AI Foundry Agent",
        "description": "Full Python agents with Azure AI Agent Service",
        "output_files": ["agent.py", "tools.py", "config.yaml"],
        "best_for": ["Complex logic", "Custom integrations", "Full control"]
    }
}

# M365 Copilot manifest version
M365_MANIFEST_VERSION = "v1.6"

# =============================================================================
# AGENT TRANSPILER
# =============================================================================

class AgentTranspilerAgent(BasicAgent):
    """
    Multi-Platform Agent Factory - Transpiles RAPP agents to various platforms.
    
    Capabilities:
    - transpile: Convert agent to target platform format
    - analyze: Recommend best platform for an agent
    - generate_openapi: Create OpenAPI spec for RAPP Function App
    - preview: Show what would be generated without saving
    - list_platforms: Show supported target platforms
    """
    
    def __init__(self):
        self.name = "AgentTranspiler"
        self.metadata = {
            "name": self.name,
            "description": "Converts RAPP agent definitions to M365 Copilot, Copilot Studio, or Azure AI Foundry formats.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": [
                            "transpile",
                            "analyze",
                            "generate_openapi",
                            "preview",
                            "list_platforms",
                            "batch_transpile"
                        ],
                        "description": "The transpilation action to perform"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name of the RAPP agent to transpile"
                    },
                    "target_platform": {
                        "type": "string",
                        "enum": ["m365_copilot", "copilot_studio", "azure_foundry", "all"],
                        "description": "Target platform for transpilation"
                    },
                    "agent_json": {
                        "type": "object",
                        "description": "Optional: Direct agent JSON instead of loading by name"
                    },
                    "function_app_url": {
                        "type": "string",
                        "description": "URL of the RAPP Function App for API connections"
                    },
                    "save_files": {
                        "type": "boolean",
                        "description": "Whether to save generated files to disk",
                        "default": False
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Path to save generated files"
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)
        
        # Paths
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.demos_path = os.path.join(self.base_path, "demos")
        self.agents_path = os.path.join(self.base_path, "agents")
        self.output_path = os.path.join(self.base_path, "transpiled")
    
    def perform(self, **kwargs) -> str:
        """Route to appropriate action handler."""
        action = kwargs.get("action", "list_platforms")
        
        actions = {
            "transpile": self._transpile,
            "analyze": self._analyze,
            "generate_openapi": self._generate_openapi,
            "preview": self._preview,
            "list_platforms": self._list_platforms,
            "batch_transpile": self._batch_transpile,
        }
        
        if action not in actions:
            return json.dumps({
                "status": "error",
                "error": f"Unknown action: {action}",
                "available_actions": list(actions.keys())
            })
        
        try:
            return actions[action](**kwargs)
        except Exception as e:
            logger.error(f"Error in AgentTranspiler.{action}: {e}")
            return json.dumps({
                "status": "error",
                "error": str(e)
            })
    
    # =========================================================================
    # ACTION HANDLERS
    # =========================================================================
    
    def _list_platforms(self, **kwargs) -> str:
        """List all supported target platforms."""
        return json.dumps({
            "status": "success",
            "platforms": SUPPORTED_PLATFORMS,
            "usage": "Use action='transpile' with target_platform to convert an agent"
        }, indent=2)
    
    def _analyze(self, **kwargs) -> str:
        """Analyze an agent and recommend the best target platform."""
        agent_name = kwargs.get("agent_name")
        agent_json = kwargs.get("agent_json")
        
        if not agent_name and not agent_json:
            return json.dumps({
                "status": "error",
                "error": "Provide either agent_name or agent_json"
            })
        
        # Load agent definition
        agent_def = agent_json or self._load_agent_definition(agent_name)
        if not agent_def:
            return json.dumps({
                "status": "error",
                "error": f"Could not load agent: {agent_name}"
            })
        
        # Analyze complexity
        analysis = self._analyze_agent_complexity(agent_def)
        
        return json.dumps({
            "status": "success",
            "agent_name": agent_def.get("agent", {}).get("name", agent_name),
            "analysis": analysis,
            "recommendations": self._generate_platform_recommendations(analysis)
        }, indent=2)
    
    def _preview(self, **kwargs) -> str:
        """Preview transpilation without saving files."""
        kwargs["save_files"] = False
        return self._transpile(**kwargs)
    
    def _transpile(self, **kwargs) -> str:
        """Transpile an agent to the target platform."""
        agent_name = kwargs.get("agent_name")
        agent_json = kwargs.get("agent_json")
        target_platform = kwargs.get("target_platform", "m365_copilot")
        save_files = kwargs.get("save_files", False)
        function_app_url = kwargs.get("function_app_url", "https://your-function-app.azurewebsites.net")
        
        if not agent_name and not agent_json:
            return json.dumps({
                "status": "error",
                "error": "Provide either agent_name or agent_json"
            })
        
        # Load agent definition
        agent_def = agent_json or self._load_agent_definition(agent_name)
        if not agent_def:
            return json.dumps({
                "status": "error",
                "error": f"Could not load agent: {agent_name}"
            })
        
        results = {}
        platforms_to_generate = (
            list(SUPPORTED_PLATFORMS.keys()) 
            if target_platform == "all" 
            else [target_platform]
        )
        
        for platform in platforms_to_generate:
            if platform == "m365_copilot":
                results[platform] = self._transpile_to_m365(agent_def, function_app_url)
            elif platform == "copilot_studio":
                results[platform] = self._transpile_to_copilot_studio(agent_def, function_app_url)
            elif platform == "azure_foundry":
                results[platform] = self._transpile_to_azure_foundry(agent_def, function_app_url)
        
        # Save files if requested
        if save_files:
            saved_paths = self._save_transpiled_files(agent_name or "agent", results)
            
            # Create a preview by truncating long string values
            def truncate_value(v):
                if isinstance(v, str) and len(v) > 500:
                    return v[:500] + "..."
                return str(v)[:500] + "..." if len(str(v)) > 500 else v
            
            preview = {}
            for platform, files in results.items():
                preview[platform] = {fk: truncate_value(fv) for fk, fv in files.items()}
            
            return json.dumps({
                "status": "success",
                "message": "Files generated and saved",
                "saved_paths": saved_paths,
                "preview": preview
            }, indent=2)
        
        return json.dumps({
            "status": "success",
            "transpiled": results
        }, indent=2)
    
    def _batch_transpile(self, **kwargs) -> str:
        """Transpile multiple agents at once."""
        agent_names = kwargs.get("agent_names", [])
        target_platform = kwargs.get("target_platform", "all")
        
        if not agent_names:
            # Get all agents from demos folder
            agent_names = self._list_available_agents()
        
        results = {}
        for name in agent_names:
            result = json.loads(self._transpile(
                agent_name=name,
                target_platform=target_platform,
                save_files=kwargs.get("save_files", False),
                function_app_url=kwargs.get("function_app_url")
            ))
            results[name] = result.get("status")
        
        return json.dumps({
            "status": "success",
            "processed": len(results),
            "results": results
        }, indent=2)
    
    def _generate_openapi(self, **kwargs) -> str:
        """Generate OpenAPI spec for the RAPP Function App."""
        function_app_url = kwargs.get("function_app_url", "https://your-function-app.azurewebsites.net")
        include_agents = kwargs.get("include_agents", None)
        
        # Get all agents or filter
        agents = []
        if include_agents:
            for name in include_agents:
                agent_def = self._load_agent_definition(name)
                if agent_def:
                    agents.append(agent_def)
        else:
            for name in self._list_available_agents():
                agent_def = self._load_agent_definition(name)
                if agent_def:
                    agents.append(agent_def)
        
        openapi_spec = self._build_openapi_spec(agents, function_app_url)
        
        return json.dumps({
            "status": "success",
            "openapi_spec": openapi_spec,
            "agents_included": len(agents)
        }, indent=2)
    
    # =========================================================================
    # PLATFORM-SPECIFIC TRANSPILERS
    # =========================================================================
    
    def _transpile_to_m365(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to M365 Copilot Declarative Agent format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        description = agent_info.get("description", "RAPP Agent")
        
        # Build instructions from system_prompt or description
        instructions = agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))
        if not instructions:
            instructions = f"You are {agent_name}. {description}"
        
        # Get actions/capabilities
        actions = agent_def.get("actions", [])
        metadata = agent_def.get("metadata", {})
        
        # Build conversation starters from demo_conversation
        conversation_starters = []
        demo_conv = agent_def.get("demo_conversation", agent_def.get("demoConversation", []))
        for msg in demo_conv:
            if msg.get("role") == "user":
                conversation_starters.append({
                    "title": msg.get("content", "")[:50],
                    "text": msg.get("content", "")
                })
        
        # Limit to 6 starters
        conversation_starters = conversation_starters[:6]
        
        # Build declarative agent manifest
        declarative_agent = {
            "$schema": f"https://developer.microsoft.com/json-schemas/copilot/declarative-agent/{M365_MANIFEST_VERSION}/schema.json",
            "version": M365_MANIFEST_VERSION,
            "name": agent_name,
            "description": description[:1000],
            "instructions": instructions[:8000],
            "conversation_starters": conversation_starters,
            "actions": [
                {
                    "id": f"{self._to_snake_case(agent_name)}_plugin",
                    "file": f"{self._to_snake_case(agent_name)}-plugin.json"
                }
            ]
        }
        
        # Build API plugin manifest
        plugin_manifest = self._build_plugin_manifest(agent_def, function_app_url)
        
        # Build OpenAPI spec for this specific agent
        openapi_spec = self._build_agent_openapi(agent_def, function_app_url)
        
        return {
            "declarativeAgent.json": declarative_agent,
            "plugin.json": plugin_manifest,
            "openapi.yaml": openapi_spec
        }
    
    def _transpile_to_copilot_studio(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to Copilot Studio format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        description = agent_info.get("description", "RAPP Agent")
        
        # Build system topic with instructions
        instructions = agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))
        
        # Build topics from actions
        topics = {}
        actions = agent_def.get("actions", [])
        
        for i, action in enumerate(actions):
            action_name = action.get("name", f"action_{i}")
            topic_name = self._to_title_case(action_name)
            
            # Get trigger phrases
            trigger_phrases = [action_name.replace("_", " ")]
            if action.get("description"):
                trigger_phrases.append(action["description"][:50])
            
            # Build topic YAML
            topics[f"topic_{action_name}.yaml"] = {
                "kind": "AdaptiveDialog",
                "name": topic_name,
                "triggerQueries": trigger_phrases,
                "actions": [
                    {
                        "kind": "InvokeFlowAction",
                        "flowId": f"/flows/rapp-{self._to_snake_case(agent_name)}",
                        "inputs": {
                            "action": action_name,
                            "parameters": action.get("parameters", [])
                        }
                    },
                    {
                        "kind": "SendMessage",
                        "message": f"I've completed the {topic_name} action. Is there anything else you'd like me to do?"
                    }
                ]
            }
        
        # Build main agent configuration
        agent_config = {
            "schemaVersion": "1.0",
            "kind": "Bot",
            "metadata": {
                "name": agent_name,
                "description": description,
                "icon": agent_info.get("icon", "fa-robot"),
                "category": agent_info.get("category", "productivity")
            },
            "language": {
                "primaryLanguage": "en-us"
            },
            "systemTopic": {
                "kind": "SystemTopic",
                "name": "System",
                "instructions": instructions[:4000] if instructions else description
            },
            "topics": list(topics.keys()),
            "connectors": [
                {
                    "id": f"rapp-{self._to_snake_case(agent_name)}-connector",
                    "type": "CustomConnector",
                    "apiDefinitionUrl": f"{function_app_url}/api/openapi"
                }
            ]
        }
        
        # Build Power Automate flow template
        flow_template = self._build_power_automate_flow(agent_def, function_app_url)
        
        result = {
            "agent.yaml": agent_config,
            "flow_template.json": flow_template
        }
        result.update(topics)
        
        return result
    
    def _transpile_to_azure_foundry(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Transpile to Azure AI Foundry Agent format."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        class_name = self._to_pascal_case(agent_name)
        snake_name = self._to_snake_case(agent_name)
        description = agent_info.get("description", "RAPP Agent")
        
        # Get actions
        actions = agent_def.get("actions", [])
        
        # Build tools.py with function definitions
        tools_code = self._generate_foundry_tools(agent_def)
        
        # Build agent.py
        agent_code = f'''"""
Azure AI Foundry Agent: {agent_name}
Auto-generated from RAPP agent definition

Description: {description}
"""

import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.projects.models import (
    AgentThread,
    MessageRole,
    FunctionTool,
    ToolSet
)
from {snake_name}_tools import get_tools, execute_tool


class {class_name}Agent:
    """
    {description}
    
    This agent was transpiled from RAPP format for Azure AI Foundry.
    """
    
    def __init__(self, project_connection_string: str = None):
        self.project_connection_string = project_connection_string or os.environ.get("AI_PROJECT_CONNECTION_STRING")
        self.credential = DefaultAzureCredential()
        self.client = AIProjectClient.from_connection_string(
            credential=self.credential,
            conn_str=self.project_connection_string
        )
        self.agent = None
        self.thread = None
        
    def create_agent(self):
        """Create the AI agent with tools."""
        tools = get_tools()
        
        self.agent = self.client.agents.create_agent(
            model="gpt-4o",
            name="{agent_name}",
            instructions="""{description}

{agent_def.get("system_prompt", agent_def.get("systemPrompt", ""))}""",
            tools=tools
        )
        
        self.thread = self.client.agents.create_thread()
        return self.agent.id
    
    def chat(self, user_message: str) -> str:
        """Send a message and get a response."""
        if not self.agent or not self.thread:
            self.create_agent()
        
        # Create message
        self.client.agents.create_message(
            thread_id=self.thread.id,
            role=MessageRole.USER,
            content=user_message
        )
        
        # Run the agent
        run = self.client.agents.create_run(
            thread_id=self.thread.id,
            agent_id=self.agent.id
        )
        
        # Poll for completion and handle tool calls
        while run.status in ["queued", "in_progress", "requires_action"]:
            if run.status == "requires_action":
                tool_outputs = []
                for tool_call in run.required_action.submit_tool_outputs.tool_calls:
                    result = execute_tool(
                        tool_call.function.name,
                        tool_call.function.arguments
                    )
                    tool_outputs.append({{
                        "tool_call_id": tool_call.id,
                        "output": result
                    }})
                
                run = self.client.agents.submit_tool_outputs(
                    thread_id=self.thread.id,
                    run_id=run.id,
                    tool_outputs=tool_outputs
                )
            else:
                import time
                time.sleep(1)
                run = self.client.agents.get_run(
                    thread_id=self.thread.id,
                    run_id=run.id
                )
        
        # Get the response
        messages = self.client.agents.list_messages(thread_id=self.thread.id)
        return messages.data[0].content[0].text.value
    
    def cleanup(self):
        """Clean up resources."""
        if self.agent:
            self.client.agents.delete_agent(self.agent.id)
        if self.thread:
            self.client.agents.delete_thread(self.thread.id)


# Usage example
if __name__ == "__main__":
    agent = {class_name}Agent()
    agent.create_agent()
    
    response = agent.chat("What can you help me with?")
    print(response)
    
    agent.cleanup()
'''
        
        # Build config.yaml
        config = {
            "agent": {
                "name": agent_name,
                "description": description,
                "model": "gpt-4o",
                "version": "1.0.0"
            },
            "rapp_backend": {
                "url": function_app_url,
                "enabled": True
            },
            "tools": [a.get("name") for a in actions],
            "environment": {
                "AI_PROJECT_CONNECTION_STRING": "${AI_PROJECT_CONNECTION_STRING}",
                "RAPP_FUNCTION_APP_URL": function_app_url
            }
        }
        
        return {
            f"{snake_name}_agent.py": agent_code,
            f"{snake_name}_tools.py": tools_code,
            "config.yaml": config,
            "requirements.txt": "azure-ai-projects>=1.0.0\nazure-identity>=1.15.0\nrequests>=2.31.0"
        }
    
    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    
    def _load_agent_definition(self, agent_name: str) -> Optional[Dict]:
        """Load agent definition from demos folder."""
        # Try different naming patterns
        patterns = [
            f"{agent_name}.json",
            f"{self._to_snake_case(agent_name)}.json",
            f"{self._to_snake_case(agent_name)}_agent.json",
        ]
        
        for pattern in patterns:
            path = os.path.join(self.demos_path, pattern)
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        
        return None
    
    def _list_available_agents(self) -> List[str]:
        """List all available agent definitions."""
        agents = []
        if os.path.exists(self.demos_path):
            for f in os.listdir(self.demos_path):
                if f.endswith('.json') and 'agent' in f.lower():
                    agents.append(f.replace('.json', ''))
        return agents
    
    def _analyze_agent_complexity(self, agent_def: Dict) -> Dict:
        """Analyze agent complexity for platform recommendations."""
        actions = agent_def.get("actions", [])
        has_swarm = "swarm_agents" in agent_def
        has_external_api = any("api" in str(a).lower() or "http" in str(a).lower() for a in actions)
        
        return {
            "action_count": len(actions),
            "has_swarm_orchestration": has_swarm,
            "has_external_api_calls": has_external_api,
            "complexity_score": len(actions) + (10 if has_swarm else 0) + (5 if has_external_api else 0),
            "has_system_prompt": bool(agent_def.get("system_prompt") or agent_def.get("systemPrompt")),
            "has_demo_conversation": bool(agent_def.get("demo_conversation") or agent_def.get("demoConversation"))
        }
    
    def _generate_platform_recommendations(self, analysis: Dict) -> List[Dict]:
        """Generate platform recommendations based on analysis."""
        recs = []
        
        complexity = analysis.get("complexity_score", 0)
        
        # M365 Copilot - good for moderate complexity with M365 integration
        recs.append({
            "platform": "m365_copilot",
            "score": 80 if complexity < 20 else 60,
            "reason": "Best for Teams/Outlook integration with moderate complexity",
            "pros": ["Native M365 integration", "Declarative approach", "Easy deployment"],
            "cons": ["Limited to API plugin actions", "8K instruction limit"]
        })
        
        # Copilot Studio - good for low-code scenarios
        recs.append({
            "platform": "copilot_studio",
            "score": 90 if complexity < 10 else 50,
            "reason": "Best for low-code scenarios and Power Platform integration",
            "pros": ["Visual designer", "Power Automate flows", "Easy for business users"],
            "cons": ["Less flexibility", "May need multiple flows for complex logic"]
        })
        
        # Azure Foundry - good for complex scenarios
        recs.append({
            "platform": "azure_foundry",
            "score": 90 if complexity >= 15 else 70,
            "reason": "Best for complex orchestration and custom logic",
            "pros": ["Full Python control", "Complex tool chains", "Swarm support"],
            "cons": ["Requires coding", "More setup"]
        })
        
        # Sort by score
        recs.sort(key=lambda x: x["score"], reverse=True)
        return recs
    
    def _build_plugin_manifest(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Build API plugin manifest for M365 Copilot."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        
        return {
            "$schema": "https://developer.microsoft.com/json-schemas/copilot/plugin/v2.2/schema.json",
            "schema_version": "v2.2",
            "name_for_human": agent_name,
            "description_for_human": agent_info.get("description", "")[:100],
            "description_for_model": agent_info.get("description", "")[:500],
            "api": {
                "type": "openapi",
                "url": f"{function_app_url}/api/openapi/{self._to_snake_case(agent_name)}"
            },
            "auth": {
                "type": "none"
            },
            "capabilities": {
                "conversation_starters": True
            }
        }
    
    def _build_agent_openapi(self, agent_def: Dict, function_app_url: str) -> str:
        """Build OpenAPI spec for a single agent."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        snake_name = self._to_snake_case(agent_name)
        
        actions = agent_def.get("actions", [])
        metadata = agent_def.get("metadata", {})
        
        paths = {}
        
        # Main agent endpoint
        paths[f"/api/{snake_name}"] = {
            "post": {
                "operationId": f"{snake_name}_invoke",
                "summary": f"Invoke {agent_name}",
                "description": agent_info.get("description", ""),
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "action": {
                                        "type": "string",
                                        "description": "The action to perform",
                                        "enum": [a.get("name") for a in actions] if actions else ["default"]
                                    },
                                    "parameters": {
                                        "type": "object",
                                        "description": "Action-specific parameters"
                                    }
                                },
                                "required": ["action"]
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Successful response",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object"
                                }
                            }
                        }
                    }
                }
            }
        }
        
        spec = {
            "openapi": "3.0.3",
            "info": {
                "title": f"{agent_name} API",
                "description": agent_info.get("description", ""),
                "version": agent_info.get("version", "1.0.0")
            },
            "servers": [
                {"url": function_app_url}
            ],
            "paths": paths
        }
        
        # Return as YAML-like string (simplified)
        return json.dumps(spec, indent=2)
    
    def _build_openapi_spec(self, agents: List[Dict], function_app_url: str) -> Dict:
        """Build complete OpenAPI spec for all agents."""
        paths = {}
        
        for agent_def in agents:
            agent_info = agent_def.get("agent", agent_def)
            agent_name = agent_info.get("name", agent_info.get("agent_name", "Agent"))
            snake_name = self._to_snake_case(agent_name)
            
            paths[f"/api/{snake_name}"] = {
                "post": {
                    "operationId": f"{snake_name}_invoke",
                    "summary": f"Invoke {agent_name}",
                    "description": agent_info.get("description", ""),
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "action": {"type": "string"},
                                        "parameters": {"type": "object"}
                                    }
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Success",
                            "content": {
                                "application/json": {"schema": {"type": "object"}}
                            }
                        }
                    }
                }
            }
        
        return {
            "openapi": "3.0.3",
            "info": {
                "title": "RAPP Agent API",
                "description": "Multi-agent platform API",
                "version": "1.0.0"
            },
            "servers": [{"url": function_app_url}],
            "paths": paths
        }
    
    def _build_power_automate_flow(self, agent_def: Dict, function_app_url: str) -> Dict:
        """Build Power Automate flow template for Copilot Studio."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        
        return {
            "name": f"RAPP-{agent_name}-Flow",
            "description": f"Power Automate flow for {agent_name}",
            "trigger": {
                "type": "Request",
                "kind": "Http",
                "inputs": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "action": {"type": "string"},
                            "parameters": {"type": "object"}
                        }
                    }
                }
            },
            "actions": {
                "Call_RAPP_Function": {
                    "type": "Http",
                    "inputs": {
                        "method": "POST",
                        "uri": f"{function_app_url}/api/{self._to_snake_case(agent_name)}",
                        "headers": {
                            "Content-Type": "application/json"
                        },
                        "body": "@triggerBody()"
                    }
                },
                "Response": {
                    "type": "Response",
                    "inputs": {
                        "statusCode": 200,
                        "body": "@body('Call_RAPP_Function')"
                    },
                    "runAfter": {"Call_RAPP_Function": ["Succeeded"]}
                }
            }
        }
    
    def _generate_foundry_tools(self, agent_def: Dict) -> str:
        """Generate tools.py for Azure AI Foundry."""
        agent_info = agent_def.get("agent", agent_def)
        agent_name = agent_info.get("name", agent_info.get("agent_name", "RAPPAgent"))
        snake_name = self._to_snake_case(agent_name)
        actions = agent_def.get("actions", [])
        
        tools_code = f'''"""
Tools for {agent_name} Azure AI Foundry Agent
Auto-generated from RAPP agent definition
"""

import json
import requests
from typing import Dict, Any, List
from azure.ai.projects.models import FunctionTool


RAPP_FUNCTION_APP_URL = "https://your-function-app.azurewebsites.net"


def get_tools() -> List[FunctionTool]:
    """Get all tools for this agent."""
    tools = []
    
'''
        
        # Add tool definitions for each action
        for action in actions:
            action_name = action.get("name", "unknown")
            description = action.get("description", f"Execute {action_name}")
            params = action.get("parameters", [])
            
            # Build parameters schema
            param_props = {}
            for p in params:
                if isinstance(p, str):
                    param_props[p] = {"type": "string", "description": f"The {p} parameter"}
                elif isinstance(p, dict):
                    param_props[p.get("name", "param")] = {
                        "type": p.get("type", "string"),
                        "description": p.get("description", "")
                    }
            
            tools_code += f'''    tools.append(FunctionTool(
        name="{action_name}",
        description="{description}",
        parameters={{
            "type": "object",
            "properties": {json.dumps(param_props, indent=12)},
            "required": []
        }}
    ))
    
'''
        
        tools_code += '''    return tools


def execute_tool(tool_name: str, arguments: str) -> str:
    """Execute a tool by calling the RAPP Function App."""
    try:
        args = json.loads(arguments) if arguments else {}
        
        response = requests.post(
            f"{RAPP_FUNCTION_APP_URL}/api/''' + snake_name + '''",
            json={
                "action": tool_name,
                **args
            },
            timeout=60
        )
        
        if response.status_code == 200:
            return json.dumps(response.json())
        else:
            return json.dumps({"error": f"API returned {response.status_code}"})
            
    except Exception as e:
        return json.dumps({"error": str(e)})
'''
        
        return tools_code
    
    def _save_transpiled_files(self, agent_name: str, results: Dict) -> Dict:
        """Save transpiled files to disk."""
        saved = {}
        base_output = os.path.join(self.output_path, self._to_snake_case(agent_name))
        
        for platform, files in results.items():
            platform_path = os.path.join(base_output, platform)
            os.makedirs(platform_path, exist_ok=True)
            saved[platform] = []
            
            for filename, content in files.items():
                filepath = os.path.join(platform_path, filename)
                
                # Create subdirectories if needed
                os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) != platform_path else None
                
                with open(filepath, 'w') as f:
                    if isinstance(content, (dict, list)):
                        json.dump(content, f, indent=2)
                    else:
                        f.write(str(content))
                
                saved[platform].append(filepath)
        
        return saved
    
    # String utilities
    def _to_snake_case(self, name: str) -> str:
        """Convert to snake_case."""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower().replace(' ', '_').replace('-', '_')
    
    def _to_pascal_case(self, name: str) -> str:
        """Convert to PascalCase."""
        return ''.join(word.capitalize() for word in re.split(r'[_\s-]', name))
    
    def _to_title_case(self, name: str) -> str:
        """Convert to Title Case."""
        return ' '.join(word.capitalize() for word in re.split(r'[_\s-]', name))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
